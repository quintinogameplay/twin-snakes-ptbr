import json,pathlib,struct,zlib,ctypes,ctypes.util,hashlib,re
from PIL import Image
from inspect_assets import stage
R=pathlib.Path(__file__).parent;OUT=R/'disc1-textures';OUT.mkdir(exist_ok=True)
lib=ctypes.CDLL(str(R/'gx_decode.so'));lib.decode_rgba.argtypes=[ctypes.c_uint32]*3+[ctypes.c_void_p,ctypes.c_uint32,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_void_p]
xx=ctypes.CDLL(ctypes.util.find_library('xxhash'));xx.XXH64.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_uint64];xx.XXH64.restype=ctypes.c_uint64
be=lambda b,o:struct.unpack_from('>I',b,o)[0]
def hash64(b):return f'{xx.XXH64(b,len(b),0):016x}'
def size(fmt,w,h):
 bw,bh,bs={0:(8,8,32),1:(8,4,32),2:(8,4,32),3:(4,4,32),4:(4,4,32),5:(4,4,32),6:(4,4,64),8:(8,8,32),9:(8,4,32),10:(4,4,32),14:(8,8,32)}[fmt]
 return ((w+bw-1)//bw)*((h+bh-1)//bh)*bs
seen=set();manifest={};bad=[];containers=0
for group in stage((R/'disc1/stage.dat').read_bytes()):
 raw=group.pop('raw');pos=0
 while True:
  pos=raw.find(b'\x00\x20\xaf\x30',pos)
  if pos<0:break
  tp=pos;pos+=4
  try:
   count=be(raw,tp+4);table=be(raw,tp+8)
   if not 0<count<2048 or not 12<=table<65536 or tp+table+8*count>len(raw):continue
   ident=hashlib.sha256(raw[tp:tp+table+8*count]).hexdigest()
   # Header duplicates still can point to different pixels, so dedup per texture.
   containers+=1
   for i in range(count):
    ih,ph=struct.unpack_from('>II',raw,tp+table+8*i);ih+=tp
    h,w,fmt,offset=struct.unpack_from('>HHII',raw,ih)
    if not 0<w<=2048 or not 0<h<=2048:raise ValueError(('dimension',w,h))
    n=size(fmt,w,h);pixels=raw[tp+offset:tp+offset+n]
    if len(pixels)!=n:raise ValueError('pixel bounds')
    maxlod=raw[ih+34];mips=maxlod>0
    palette=b'';palformat=0;pc=0;palette_hash=''
    if ph:
     pc=struct.unpack_from('>H',raw,tp+ph)[0];palformat,po=struct.unpack_from('>II',raw,tp+ph+4);palette=raw[tp+po:tp+po+pc*2]
     if fmt==8:
      lo=min(min(v&15,v>>4) for v in pixels);hi=max(max(v&15,v>>4) for v in pixels)
     elif fmt==9:lo=min(pixels);hi=max(pixels)
     elif fmt==10:
      values=[v&0x3fff for v in struct.unpack('>'+str(n//2)+'H',pixels)];lo=min(values);hi=max(values)
     else:lo=hi=0
     palette_hash='_'+hash64(palette[2*lo:2*(hi+1)]) if hi<pc else '_0000000000000000'
    name=f'tex1_{w}x{h}'+('_m' if mips else '')+'_'+hash64(pixels)+palette_hash+f'_{fmt}'
    ref={'stage':group['stage'],'group':group['group'],'tpl':tp,'index':i,'w':w,'h':h,'format':fmt,'image_offset':tp+offset,'compressed_pos':group['compressed_pos'],'palette_format':palformat}
    if name in manifest:manifest[name]['references'].append(ref);continue
    buf=ctypes.create_string_buffer(w*h*4)
    if not lib.decode_rgba(fmt,w,h,pixels,palformat,palette or None,pc,buf):raise ValueError('decode')
    im=Image.frombytes('RGBA',(w,h),buf.raw);im.save(OUT/(name+'.png'))
    manifest[name]={'references':[ref],'w':w,'h':h,'format':fmt}
  except Exception as e:bad.append({'stage':group['stage'],'offset':tp,'error':str(e)})
 if len(manifest)%100<10:print(group['stage'],len(manifest),flush=True)
(R/'disc1-texture-manifest.json').write_text(json.dumps(manifest,indent=2));(R/'disc1-texture-extraction-errors.json').write_text(json.dumps(bad,indent=2))
print('Extracted',len(manifest),'containers',containers,'errors',len(bad),flush=True)
