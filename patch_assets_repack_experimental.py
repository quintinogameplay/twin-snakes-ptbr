"""Lossless-size GCX rebuild and per-entry movie patches for user's own discs.
The source RVZs and extracted assets are never modified.
"""
import json,struct,zlib,pathlib,hashlib,re,textwrap
from inspect_assets import gcx,stage,movies,ACCENTS
ROOT=pathlib.Path(__file__).parent
D=json.loads((ROOT/'translations.json').read_text())

def encode(s):
 out=bytearray();i=0
 while i<len(s):
  if s[i]=='{' and re.match(r'\{[0-9A-F]{4}\}',s[i:]):
   out.extend(bytes.fromhex(s[i+1:i+5]));i+=6;continue
  ch=s[i];i+=1
  if ord(ch)<128:out.append(ord(ch))
  elif ch in ACCENTS:out.extend((31,ACCENTS.index(ch)+1))
  else:raise ValueError(('unencodable',ch))
 return bytes(out)

def rebuild_gcx(data):
 g=gcx(data);pool=bytearray();seen={};out=bytearray(data);changed=0
 raws=[]
 for e in g['entries']:
  raw=bytes.fromhex(e['raw']);text=e['text']
  if text in D:raw=encode(D[text]);changed+=1
  raws.append(raw if e['flag']==128 else None)
 # All strings are NUL terminated. A shorter string can share the exact suffix
 # of a longer one, without touching any script or font data.
 for raw in dict.fromkeys(x for x in raws if x is not None):
  offset=pool.find(raw+b'\0')
  if offset<0:offset=len(pool);pool.extend(raw+b'\0')
  seen[raw]=offset
 for e,raw in zip(g['entries'],raws):
  if raw is None:continue
  value=e['flag']<<24|seen[raw]
  struct.pack_into('<I',out,e['ptr'],value)
 if not changed:return data,0
 text_end=min([g['font']]+[e['offset'] for e in g['entries'] if e['flag']!=128])
 capacity=text_end-g['text']
 if len(pool)>capacity:raise ValueError(('GCX overflow',len(pool),capacity))
 out[g['text']:text_end]=pool+bytes(capacity-len(pool))
 check=gcx(out)
 assert len(check['entries'])==len(g['entries'])
 for e,old in zip(check['entries'],g['entries']):
  assert bytes.fromhex(e['raw'])==(encode(D[old['text']]) if old['text'] in D else bytes.fromhex(old['raw']))
 assert out[text_end:]==data[text_end:]
 return bytes(out),changed

def patch_stage(data,catalog):
 # Patch GCX inside its decompressed group, retaining every asset offset.
 groups={};total=0
 for g in catalog:
  if not any(e['text'] in D for e in g['entries']):continue
  key=g['group']['compressed_pos'];groups.setdefault(key,[]).append(g)
 replacements={}
 for pos,gs in groups.items():
  meta=gs[0]['group'];n=meta['compressed_size'];raw=bytearray(zlib.decompress(data[pos:pos+n]));changed=0
  for g in gs:
   a=g['asset_offset'];b=a+g['asset_size'];new,nc=rebuild_gcx(bytes(raw[a:b]));raw[a:b]=new;changed+=nc
  if changed:
   comp=zlib.compress(raw,9);replacements[pos]=(meta,comp);total+=changed
 # Each stage retains its original content. New compressed blobs are appended
 # only when they cannot fit in the original compressed slot.
 count=struct.unpack_from('>H',data,8)[0];header=bytearray(data[:2048]);output=bytearray(header)
 for i in range(count):
  hp=16+i*12;off=struct.unpack_from('>I',data,hp+8)[0]*2048
  end=struct.unpack_from('>I',data,hp+20)[0]*2048 if i+1<count else len(data)
  chunk=bytearray(data[off:end])
  for pos,(meta,comp) in replacements.items():
   if meta['stage_offset']!=off:continue
   relative=pos-off
   if len(comp)<=meta['compressed_size']:
    chunk[relative:relative+meta['compressed_size']]=comp+bytes(meta['compressed_size']-len(comp))
   else:
    relative=(len(chunk)+31)//32*32;chunk.extend(bytes(relative-len(chunk)));chunk.extend(comp)
    struct.pack_into('>I',chunk,meta['entry_ptr']-off+4,relative-2048)
   struct.pack_into('>I',chunk,meta['entry_ptr']-off,(126<<24)|len(comp))
  struct.pack_into('>I',output,hp+8,len(output)//2048)
  output.extend(chunk);output.extend(bytes((-len(output))%2048))
 # Verify every compressed group in the rebuilt archive decompresses.
 rebuilt=stage(output)
 assert len(rebuilt)==len(stage(data))
 return bytes(output),total

def patch_codec(data,blocks):
 out=bytearray(data);total=0
 for g in blocks:
  a=g['offset'];b=a+g['size'];new,n=rebuild_gcx(data[a:b]);out[a:b]=new;total+=n
 return bytes(out),total

def patch_demo(data,entries):
 out=bytearray(data);total=0;overflow=[]
 for e in entries:
  if e['text'] not in D:continue
  raw=encode(D[e['text']])+b'\0'
  if len(raw)>e['capacity']:
   overflow.append(dict(source=e['text'],translation=D[e['text']],need=len(raw),capacity=e['capacity']));continue
  a=e['offset'];out[a:a+e['capacity']]=raw+bytes(e['capacity']-len(raw));total+=1
 if overflow:
  (ROOT/'overflow.json').write_text(json.dumps(overflow,ensure_ascii=False,indent=2))
  raise ValueError(('movie overflow',len(overflow)))
 check=movies(out);assert len(check)==len(entries)
 for before,after in zip(entries,check):
  assert before['start']==after['start'] and before['end']==after['end']
 return bytes(out),total

if __name__=='__main__':
 report={}
 for disc in (1,2):
  c=json.loads((ROOT/f'catalog{disc}.json').read_text());src=ROOT/f'disc{disc}';dst=ROOT/f'patched{disc}';dst.mkdir(exist_ok=True)
  for name,key,fn in [('stage.dat','stage',patch_stage),('shared/codec.dat','codec',patch_codec),('demo.dat','demo',patch_demo)]:
   data=(src/name).read_bytes();out,n=fn(data,c[key]);p=dst/name;p.parent.mkdir(exist_ok=True);p.write_bytes(out)
   report[f'disc{disc}/{name}']=dict(replaced=n,original_bytes=len(data),patched_bytes=len(out),sha256=hashlib.sha256(out).hexdigest())
   print(disc,name,n,len(data),len(out),flush=True)
 (ROOT/'patch-report.json').write_text(json.dumps(report,indent=2))
