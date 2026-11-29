import pathlib,importlib.util,json,gzip,base64,hashlib
root=pathlib.Path(__file__).parent
spec=importlib.util.spec_from_file_location('rvz',root/'rvz-tools-ptbr.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
with gzip.open(root/'ptbr-patch-first-test.json.gz','rt') as f:old=json.load(f)
with gzip.open(root/'ptbr-patch.json.gz','rt') as f:new=json.load(f)
for n in (1,2):
 d=m.Disc(str(root/f'Metal Gear Solid - The Twin Snakes (USA) (Disc {n}).rvz'))
 p=root/f'Twin Snakes PT-BR (Disc {n}).iso'
 with p.open('r+b') as f:
  for name,is_dir,offset,size in m.fst_entries(d):
   if name not in ('stage.dat','shared/codec.dat','demo.dat'):continue
   for rel in range(0,size,4*1024*1024):
    f.seek(offset+rel);f.write(d.read(offset+rel,min(4*1024*1024,size-rel)))
  for off,h,v in new['discs'][str(n)]:
   b=base64.b64decode(v);assert hashlib.sha256(d.read(off,len(b))).hexdigest()==h
   f.seek(off);f.write(b)
  f.flush()
  for off,h,v in new['discs'][str(n)]:
   b=base64.b64decode(v);f.seek(off);assert f.read(len(b))==b
 print('Cópia de teste corrigida e verificada:',n,flush=True)
