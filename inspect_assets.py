import struct,zlib,json,pathlib,collections
ROOT=pathlib.Path(__file__).parent
be=lambda d,o:struct.unpack_from('>I',d,o)[0]
le=lambda d,o:struct.unpack_from('<I',d,o)[0]

def gcx(d):
 p=4; headers=[]
 while p+8<=len(d):
  a,b=struct.unpack_from('>II',d,p);p+=8
  if a==b==0:break
  headers.append((a,b))
  if len(headers)>100000:raise ValueError('headers')
 base=p
 length,endian,tx,ft=struct.unpack_from('<IIII',d,p)
 if endian!=0x10:raise ValueError(('endian',hex(endian)))
 text=base+tx;font=base+ft
 assert base+16<=text<=font<=len(d)
 es=[]
 for i in range(base+16,text,4):
  v=le(d,i);off=text+(v&0xffffff)
  assert text<=off<font
  s=d[off:d.index(b'\0',off)]
  es.append(dict(index=(i-base-16)//4,ptr=i,offset=off,flag=v>>24,raw=s.hex(),text=decode(s)))
 return dict(base=base,text=text,font=font,length=length,headers=headers,entries=es)
ACCENTS='ÄÅÇÉÑÖÜáàâäãåçéèêëíìîïñóòôöõúùûü†°¢£§•¶ß®©™´¨≠ÆØ∞±≤≥¥µ∂∑∏π∫ªºΩæø¿¡¬√ƒ≈∆«»…nÀÃÕŒœ–—“”‘’÷◊ÿŸ⁄€‹›ﬁﬂ‡·‚„‰ÂÊÁËÈÍÎÏÌÓÔ?ÒÚÛÙıˆ˜¯˘˙˚¸˝'

def decode(d):
 out='';i=0
 while i<len(d):
  a=d[i];i+=1
  if a in (10,13) or 32<=a<=126:out+=chr(a)
  elif i<len(d):
   b=d[i];i+=1
   if a==31 and 1<=b<=len(ACCENTS):out+=ACCENTS[b-1]
   elif a==128 and b!=124:out+=chr(b)
   else:out+=f'{{{a:02X}{b:02X}}}'
  else:out+=f'{{{a:02X}}}'
 return out

def codec(d):
 magic=d[:4]; starts=[i for i in range(0,len(d)-4,4) if d[i:i+4]==magic]+[len(d)]
 out=[]
 for a,b in zip(starts,starts[1:]):
  try:
   g=gcx(d[a:b]);g.update(offset=a,size=b-a);out.append(g)
  except (ValueError,AssertionError,struct.error) as e:print('bad codec',hex(a),e);raise
 return out

def stage(d):
 count=struct.unpack_from('>H',d,8)[0]
 out=[]
 for i in range(count):
  p=16+12*i;name=d[p:p+8].split(b'\0')[0].decode();off=be(d,p+8)*2048
  end=be(d,p+20)*2048 if i+1<count else len(d)
  entries=[struct.unpack_from('>II',d,off+4+j*8) for j in range(be(d,off))]
  group=None
  for j,(key,val) in enumerate(entries):
   typ=key>>24;h=key&0xffffff
   if typ==127:
    group=h;rawsize=val
   elif typ==126:
    pos=off+2048+val
    blob=zlib.decompress(d[pos:pos+h]);assert len(blob)==rawsize
    out.append(dict(stage=name,stage_offset=off,stage_end=end,group=group,compressed_pos=pos,compressed_size=h,entry_ptr=off+4+j*8,raw=blob,entries=entries,j=j))
 return out

def movies(d):
 out=[];p=0;seq=0
 while p+8<=len(d):
  lang,kind,size=struct.unpack_from('>HHI',d,p)
  if kind&255==240:
   # end markers are a single 16-byte packet
   p=(p+16+2047)//2048*2048;seq+=1;continue
  if size<8 or p+size>len(d):raise ValueError(('packet',hex(p),lang,kind,size))
  if kind&255==4 and lang==1:
   tlen=le(d,p+16);q=p+20
   while q<p+20+tlen:
    start,end,u,sz,u2=struct.unpack_from('<IIIHH',d,q)
    raw=d[q+16:q+sz].split(b'\0')[0]
    out.append(dict(seq=seq,packet=p,packet_size=size,offset=q+16,capacity=sz-16,start=start,end=end,raw=raw.hex(),text=decode(raw)))
    q+=sz
   assert q==p+20+tlen
  p+=size
 return out

if __name__=='__main__':
 for disc in (1,2):
  root=ROOT/f'disc{disc}';catalog={}
  c=codec((root/'shared/codec.dat').read_bytes());catalog['codec']=c
  print('codec',disc,'blocks',len(c),'entries',sum(len(x['entries']) for x in c),'english',sum(sum(e['flag']==128 for e in x['entries']) for x in c),flush=True)
  # language is indicated by the first byte of each GCX symbol; entries themselves have the same flag
  groups=stage((root/'stage.dat').read_bytes());print('groups',len(groups),flush=True)
  sc=[]
  for group in groups:
   blob=group.pop('raw');ep=group['entries'];j=group['j']+1
   while j<len(ep) and ep[j][0]>>24 not in (0,126,127):
    key,off=ep[j];end=ep[j+1][1];asset=blob[off:end]
    if asset[:4]==bytes.fromhex('c35c1c40'):
     try:
      g=gcx(asset);g.update(group=group,asset_offset=off,asset_size=end-off,key=key);sc.append(g)
     except Exception as e:print('bad stage gcx',group['stage'],hex(key),e)
    j+=1
  catalog['stage']=sc;print('gcx',len(sc),'texts',sum(len(x['entries']) for x in sc),flush=True)
  m=movies((root/'demo.dat').read_bytes());catalog['demo']=m;print('movie english',len(m),flush=True)
  (ROOT/f'catalog{disc}.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2))
