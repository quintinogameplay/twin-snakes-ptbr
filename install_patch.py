import pathlib,sys,importlib.util,json,gzip,base64,hashlib,shutil
root=pathlib.Path(__file__).parent
spec=importlib.util.spec_from_file_location('rvz',root/'rvz-tools-ptbr.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
with gzip.open(root/'ptbr-patch.json.gz','rt') as f:patch=json.load(f)
for n in (1,2):
 src=root/f'Metal Gear Solid - The Twin Snakes (USA) (Disc {n}).rvz'
 out=root/f'Twin Snakes PT-BR (Disc {n}).iso'
 if out.exists():raise RuntimeError(f'Não sobrescrevendo arquivo existente: {out}')
 temp=out.with_suffix('.iso.tmp');d=mod.Disc(str(src))
 with temp.open('wb') as f:
  for off in range(0,d.iso_size,4*1024*1024):
   f.write(d.read(off,min(4*1024*1024,d.iso_size-off)))
  for off,old_hash,encoded in patch['discs'][str(n)]:
   new=base64.b64decode(encoded);old=d.read(off,len(new))
   assert hashlib.sha256(old).hexdigest()==old_hash,(n,off,'original mismatch')
   f.seek(off);f.write(new)
 with temp.open('rb') as f:
  for off,_,encoded in patch['discs'][str(n)]:
   new=base64.b64decode(encoded);f.seek(off);assert f.read(len(new))==new
 temp.rename(out);print('Criado e verificado:',out,flush=True)
settings=pathlib.Path('/home/deck/.local/share/Twin Snakes Recomp/settings.ini')
backup=settings.with_name('settings.before-ptbr.ini')
if not backup.exists():shutil.copy2(settings,backup)
lines=settings.read_text().splitlines()
values={'disc_path':str(root/'Twin Snakes PT-BR (Disc 1).iso'),'disc2_path':str(root/'Twin Snakes PT-BR (Disc 2).iso')}
for k,v in values.items():
 lines=[x for x in lines if not x.startswith(k+'=')];lines.append(k+'='+v)
settings.write_text('\n'.join(lines)+'\n');print('Patch parcial PT-BR ativado.',flush=True)
