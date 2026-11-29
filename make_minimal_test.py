import json,zlib,pathlib,struct,gzip,base64
from patch_assets import encode
r=pathlib.Path(__file__).parent;c=json.load(open(r/'catalog1.json'));data=(r/'disc1/stage.dat').read_bytes()
g=next(g for g in c['stage'] if g['group']['stage']=='n_title');m=g['group'];pos=m['compressed_pos'];size=m['compressed_size']
raw=bytearray(zlib.decompress(data[pos:pos+size]));e=g['entries'][0];s=encode('Vibração ativada.');off=g['asset_offset']+e['offset'];raw[off:off+len(bytes.fromhex(e['raw']))]=s+bytes(len(bytes.fromhex(e['raw']))-len(s))
comp=zlib.compress(raw,9);assert len(comp)<=size
print(size,len(comp))
with gzip.open(r/'minimal-stage-test.json.gz','wt') as f:json.dump({'offset':pos,'data':base64.b64encode(comp+bytes(size-len(comp))).decode()},f)
