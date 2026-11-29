// Decoder adapted from Twin Snakes Recomp (MIT); used for reading user-owned assets.
#include <cstdint>
#include <cstring>
#include <algorithm>
#include <vector>
using u8=uint8_t; using u16=uint16_t; using u32=uint32_t;
u16 be16(const u8* p) { return u16((p[0] << 8) | p[1]); }

struct Rgba {
    u8 r, g, b, a;
};

Rgba fromTlut(u16 v, u32 tlutFmt) {
    switch (tlutFmt) {
    case 0:  // IA8: alpha high byte, intensity low byte
        return {u8(v), u8(v), u8(v), u8(v >> 8)};
    case 1: {  // RGB565
        const u8 r = u8((v >> 11) & 31), g = u8((v >> 5) & 63), b = u8(v & 31);
        return {u8(r << 3 | r >> 2), u8(g << 2 | g >> 4), u8(b << 3 | b >> 2), 255};
    }
    default: {  // RGB5A3
        if (v & 0x8000) {
            const u8 r = u8((v >> 10) & 31), g = u8((v >> 5) & 31), b = u8(v & 31);
            return {u8(r << 3 | r >> 2), u8(g << 3 | g >> 2), u8(b << 3 | b >> 2), 255};
        }
        const u8 a = u8((v >> 12) & 7), r = u8((v >> 8) & 15), g = u8((v >> 4) & 15), b = u8(v & 15);
        return {u8(r * 17), u8(g * 17), u8(b * 17), u8(a << 5 | a << 2 | a >> 1)};
    }
    }
}

// level 0 to RGBA8 (row-major); false for formats it does not know
bool decode(u32 fmt, u32 w, u32 h, const u8* d, u32 tlutFmt, const u8* tlut, u32 tlutEntries, std::vector<Rgba>& out) {
    out.assign(size_t(w) * h, Rgba{0, 0, 0, 0});
    auto put = [&](u32 x, u32 y, Rgba c) {
        if (x < w && y < h) out[size_t(y) * w + x] = c;
    };
    auto pal = [&](u32 i) { return tlut && i < tlutEntries ? fromTlut(be16(tlut + 2 * i), tlutFmt) : Rgba{255, 0, 255, 255}; };
    u32 bw = 4, bh = 4;
    switch (fmt) {
    case 0: case 8: case 14: bw = 8; bh = 8; break;
    case 1: case 2: case 9: bw = 8; bh = 4; break;
    default: break;
    }
    const u32 bx = (w + bw - 1) / bw, by = (h + bh - 1) / bh;
    for (u32 ty = 0; ty < by; ty++)
        for (u32 tx = 0; tx < bx; tx++) {
            const u32 x0 = tx * bw, y0 = ty * bh;
            switch (fmt) {
            case 0:  // I4
            case 8:  // C4
                for (u32 y = 0; y < 8; y++)
                    for (u32 x = 0; x < 8; x++) {
                        const u8 v = d[y * 4 + x / 2];
                        const u32 n = x & 1 ? v & 15 : v >> 4;
                        put(x0 + x, y0 + y, fmt == 0 ? Rgba{u8(n * 17), u8(n * 17), u8(n * 17), u8(n * 17)} : pal(n));
                    }
                d += 32;
                break;
            case 1:  // I8
            case 9:  // C8
                for (u32 y = 0; y < 4; y++)
                    for (u32 x = 0; x < 8; x++) {
                        const u8 v = d[y * 8 + x];
                        put(x0 + x, y0 + y, fmt == 1 ? Rgba{v, v, v, v} : pal(v));
                    }
                d += 32;
                break;
            case 2:  // IA4
                for (u32 y = 0; y < 4; y++)
                    for (u32 x = 0; x < 8; x++) {
                        const u8 v = d[y * 8 + x], i = u8((v & 15) * 17), a = u8((v >> 4) * 17);
                        put(x0 + x, y0 + y, {i, i, i, a});
                    }
                d += 32;
                break;
            case 3:  // IA8
                for (u32 y = 0; y < 4; y++)
                    for (u32 x = 0; x < 4; x++) {
                        const u8 a = d[(y * 4 + x) * 2], i = d[(y * 4 + x) * 2 + 1];
                        put(x0 + x, y0 + y, {i, i, i, a});
                    }
                d += 32;
                break;
            case 4:  // RGB565
            case 5:  // RGB5A3
                for (u32 y = 0; y < 4; y++)
                    for (u32 x = 0; x < 4; x++) put(x0 + x, y0 + y, fromTlut(be16(d + (y * 4 + x) * 2), fmt == 4 ? 1 : 2));
                d += 32;
                break;
            case 6:  // RGBA8: AR pairs, then GB pairs
                for (u32 i = 0; i < 16; i++)
                    put(x0 + i % 4, y0 + i / 4, {d[i * 2 + 1], d[32 + i * 2], d[32 + i * 2 + 1], d[i * 2]});
                d += 64;
                break;
            case 10:  // C14X2
                for (u32 y = 0; y < 4; y++)
                    for (u32 x = 0; x < 4; x++) put(x0 + x, y0 + y, pal(be16(d + (y * 4 + x) * 2) & 0x3FFF));
                d += 32;
                break;
            case 14:  // CMPR: 2x2 DXT1 blocks per 8x8 tile
                for (u32 sb = 0; sb < 4; sb++) {
                    const u16 c0 = be16(d), c1 = be16(d + 2);
                    Rgba c[4] = {fromTlut(c0, 1), fromTlut(c1, 1)};
                    if (c0 > c1) {
                        c[2] = {u8((2 * c[0].r + c[1].r) / 3), u8((2 * c[0].g + c[1].g) / 3), u8((2 * c[0].b + c[1].b) / 3), 255};
                        c[3] = {u8((c[0].r + 2 * c[1].r) / 3), u8((c[0].g + 2 * c[1].g) / 3), u8((c[0].b + 2 * c[1].b) / 3), 255};
                    } else {
                        c[2] = {u8((c[0].r + c[1].r) / 2), u8((c[0].g + c[1].g) / 2), u8((c[0].b + c[1].b) / 2), 255};
                        c[3] = {0, 0, 0, 0};
                    }
                    for (u32 y = 0; y < 4; y++)
                        for (u32 x = 0; x < 4; x++)
                            put(x0 + (sb & 1) * 4 + x, y0 + (sb >> 1) * 4 + y, c[(d[4 + y] >> (6 - 2 * x)) & 3]);
                    d += 8;
                }
                break;
            default:
                return false;
            }
        }
    return true;
}


extern "C" int decode_rgba(u32 fmt,u32 w,u32 h,const u8* data,u32 pfmt,const u8* palette,u32 count,u8* output){std::vector<Rgba> pixels;if(!decode(fmt,w,h,data,pfmt,palette,count,pixels))return 0;memcpy(output,pixels.data(),pixels.size()*4);return 1;}
