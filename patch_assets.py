"""Lossless-size GCX rebuild and per-entry movie patches for user's own discs.
The source RVZs and extracted assets are never modified.
"""
import json,struct,zlib,pathlib,hashlib,re,textwrap,os
from inspect_assets import gcx,stage,movies,ACCENTS
ROOT=pathlib.Path(__file__).parent
D=json.loads((ROOT/os.environ.get('PTBR_DICTIONARY','translations.json')).read_text())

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

def rebuild_gcx(data,compact=False):
 g=gcx(data);pool=bytearray();seen={};out=bytearray(data);changed=0
 raws=[]
 for e in g['entries']:
  raw=bytes.fromhex(e['raw']);text=e['text']
  if text in D:raw=encode(D[text]);changed+=1
  raws.append(raw if e['flag']==128 else None)
 # All strings are NUL terminated. A shorter string can share the exact suffix
 # of a longer one, without touching any script or font data.
 ordered=sorted(set(x for x in raws if x is not None),key=len,reverse=True) if compact else dict.fromkeys(x for x in raws if x is not None)
 for raw in ordered:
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
 groups={};total=0;out=bytearray(data)
 for g in catalog:
  if not any(e['text'] in D for e in g['entries']):continue
  groups.setdefault(g['group']['compressed_pos'],[]).append(g)
 for pos,gs in groups.items():
  meta=gs[0]['group'];size=meta['compressed_size'];raw=bytearray(zlib.decompress(data[pos:pos+size]));changed=0
  for g in gs:
   a=g['asset_offset'];b=a+g['asset_size'];new,n=rebuild_gcx(bytes(raw[a:b]));raw[a:b]=new;changed+=n
  if not changed:continue
  comp=zlib.compress(raw,9)
  if len(comp)>size:raise ValueError(('compressed stage overflow',meta['stage'],len(comp),size))
  # The original descriptor is also used by the game's archive loader. Keep
  # it and every archive offset intact; zlib accepts the trailing slot padding.
  out[pos:pos+size]=comp+bytes(size-len(comp));total+=changed
  assert zlib.decompress(out[pos:pos+size])==raw
 assert len(out)==len(data)
 return bytes(out),total

def patch_codec(data,blocks):
 out=bytearray(data);total=0
 for g in blocks:
  a=g['offset'];b=a+g['size'];new,n=rebuild_gcx(data[a:b],compact=True);out[a:b]=new;total+=n
 return bytes(out),total

def patch_demo(data,entries):
 out=bytearray(data);total=0;overflow=[];packets={}
 for e in entries:packets.setdefault(e['packet'],[]).append(e)
 for packet,items in packets.items():
  if not any(e['text'] in D for e in items):continue
  old_length=struct.unpack_from('<I',data,packet+16)[0]
  old_font=packet+20+old_length;font_length=struct.unpack_from('<I',data,old_font)[0]
  font=data[old_font:old_font+4+font_length]
  records=bytearray()
  for e in items:
   raw=encode(D[e['text']]) if e['text'] in D else bytes.fromhex(e['raw'])
   size=16+(len(raw)+1+3)//4*4
   header=bytearray(data[e['offset']-16:e['offset']]);struct.pack_into('<H',header,12,size)
   records.extend(header);records.extend(raw+b'\0'+bytes(size-16-len(raw)-1))
   total+=int(e['text'] in D)
  available=items[0]['packet_size']-20
  if len(records)+len(font)>available:
   for e in items:
    if e['text'] in D:overflow.append(dict(source=e['text'],translation=D[e['text']],need=len(encode(D[e['text']]))+1,capacity=e['capacity'],packet_extra=len(records)+len(font)-available))
   continue
  struct.pack_into('<I',out,packet+16,len(records))
  payload=bytes(records)+font
  out[packet+20:packet+items[0]['packet_size']]=payload+bytes(available-len(payload))
 if overflow:
  (ROOT/'overflow.json').write_text(json.dumps(overflow,ensure_ascii=False,indent=2))
  raise ValueError(('movie overflow',len(overflow)))
 check=movies(out);assert len(check)==len(entries)
 for before,after in zip(entries,check):
  assert before['start']==after['start'] and before['end']==after['end']
  expected=encode(D[before['text']]) if before['text'] in D else bytes.fromhex(before['raw'])
  assert bytes.fromhex(after['raw'])==expected
 return bytes(out),total

if __name__=='__main__':
 report={}
 for disc in (2,):
  c=json.loads((ROOT/f'catalog{disc}.json').read_text());src=ROOT/f'disc{disc}';dst=ROOT/f'patched{disc}';dst.mkdir(exist_ok=True)
  for name,key,fn in [('stage.dat','stage',patch_stage),('shared/codec.dat','codec',patch_codec),('demo.dat','demo',patch_demo)]:
   data=(src/name).read_bytes();out,n=fn(data,c[key]);p=dst/name;p.parent.mkdir(exist_ok=True);p.write_bytes(out)
   report[f'disc{disc}/{name}']=dict(replaced=n,original_bytes=len(data),patched_bytes=len(out),sha256=hashlib.sha256(out).hexdigest())
   print(disc,name,n,len(data),len(out),flush=True)
 (ROOT/'patch-report.json').write_text(json.dumps(report,indent=2))
