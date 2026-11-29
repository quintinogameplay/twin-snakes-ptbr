"""Fit only overflowing Disc 2 subtitles into their original packet slots.

The game keeps a fixed-size subtitle packet per scene. Portuguese captions use
common in-game abbreviations before any final ellipsis, preserving every cue.
"""
import json, pathlib, re
from patch_assets import encode

R = pathlib.Path(__file__).parent
p = R / 'translations-all-discs.json'
d = json.loads(p.read_text())
over = json.loads((R / 'overflow.json').read_text())
c = json.loads((R / 'catalog2.json').read_text())
raw = {e['text']: len(bytes.fromhex(e['raw'])) for e in c['demo']}

def compact(s, limit):
    replacements = [
        ('por favor', 'pf'), ('Por favor', 'Pf'), ('para voce', 'p/ vc'),
        ('voce', 'vc'), ('Voce', 'Vc'), ('tambem', 'tb'), ('Tambem', 'Tb'),
        ('porque', 'pq'), ('Por que', 'Pq'), ('para ', 'p/ '),
        (' esta ', ' ta '), (' estao ', ' tao '), ('Eu ', ''), (' eu ', ' '),
        (' realmente', ''), (' apenas', ''), (' muito ', ' '), (' mesmo ', ' '),
        (' agora ', ' '), (' que ', ' q '), (' uma ', ' '), (' um ', ' '),
    ]
    out = s
    for a,b in replacements:
        if len(encode(out)) <= limit: break
        out = out.replace(a,b)
    out = re.sub(r' +', ' ', out).replace(' \n', '\n')
    if len(encode(out)) <= limit: return out
    suffix = '...\n' if out.endswith('\n') else '...'
    body = out.rstrip('\n')
    while body and len(encode(body + suffix)) > limit:
        cut = body.rfind(' ')
        body = body[:cut] if cut > 0 else body[:-1]
    return body.rstrip() + suffix

changed = 0
for item in over:
    source = item['source']
    if source not in raw or source not in d: continue
    target = compact(d[source], raw[source])
    if len(encode(target)) > raw[source]: raise RuntimeError(source)
    if target != d[source]:
        changed += 1
        d[source] = target
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
print('compacted subtitles:', changed)
