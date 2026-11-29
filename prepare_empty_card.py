"""Initialize only the all-FF, unused card created by the port.
Layout/checksums follow the port's src/runtime/card_image.cpp.
"""
from pathlib import Path
import struct,time,shutil
p=Path('/home/deck/.local/share/Twin Snakes Recomp/saves/GGSEA4_A.raw')
old=p.read_bytes()
if set(old)!={255}:raise SystemExit('Card has data; refusing to initialize it.')
backup=p.with_name('GGSEA4_A.before-setup.raw')
if not backup.exists():shutil.copy2(p,backup)
b=bytearray(old);tick=int((time.time()-946684800)*40500000);rnd=tick

def step(x):
 x=(x*1103515245+12345)&((1<<64)-1)
 if x>=(1<<63):x-=1<<64
 return x>>16

def word(off,v):struct.pack_into('>H',b,off,v)
def checksum(start,length,dest):
 ws=struct.unpack_from('>'+str(length//2)+'H',b,start)
 s=sum(ws)&65535;i=sum(x^65535 for x in ws)&65535
 word(dest,0 if s==65535 else s);word(dest+2,0 if i==65535 else i)
for i in range(12):
 rnd=step(rnd);b[i]=rnd&255;rnd=step(rnd)&32767
struct.pack_into('>Q',b,12,tick)
b[20:32]=bytes(12);word(32,0);word(34,len(b)*8//1048576);word(36,0);checksum(0,508,508)
for i in range(2):
 d=(1+i)*8192;word(d+0x1ffa,i);checksum(d,0x1ffc,d+0x1ffc)
 f=(3+i)*8192;b[f:f+8192]=bytes(8192);word(f+4,i);word(f+6,len(b)//8192-5);word(f+8,4);checksum(f+4,8188,f)
p.write_bytes(b);print('Cartão vazio inicializado; original preservado em',backup)
