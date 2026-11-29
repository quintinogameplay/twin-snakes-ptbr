import json,pathlib,base64,hashlib,gzip
R=pathlib.Path(__file__).parent
manifest={'version':'0.2-discs1-2','unique_translations':len(json.loads((R/'translations-all-discs.json').read_text())),'discs':{}}
for n in (1,2):
 fst=json.loads((R/f'fst{n}.json').read_text());files={x[0]:(x[2],x[3]) for x in fst if not x[1]};deltas=[]
 for name in ('stage.dat','shared/codec.dat','demo.dat'):
  src=(R/f'disc{n}'/name).read_bytes();dst=(R/f'patched{n}'/name).read_bytes();assert len(src)==len(dst)
  base,size=files[name];count=0
  for off in range(0,len(src),4096):
   a=src[off:off+4096];b=dst[off:off+4096]
   if a!=b:deltas.append([base+off,hashlib.sha256(a).hexdigest(),base64.b64encode(b).decode()]);count+=1
  print(n,name,count)
 manifest['discs'][str(n)]=deltas
with gzip.open(R/'ptbr-patch.json.gz','wt') as f:json.dump(manifest,f,separators=(',',':'))
print((R/'ptbr-patch.json.gz').stat().st_size)
