import json,pathlib,re
R=pathlib.Path(__file__).parent;p=R/'translations.json';D=json.loads(p.read_text())
def norm(s):return ' '.join(s.replace('{807C}',' ').split())
index={norm(k):v for k,v in D.items()}
for n in (1,2):
 c=json.loads((R/f'catalog{n}.json').read_text())
 for key in ('stage','codec'):
  for g in c[key]:
   for e in g['entries']:
    if e['flag']==128 and e['text'] not in D and norm(e['text']) in index:D[e['text']]=index[norm(e['text'])]
 for e in c['demo']:
  if e['text'] not in D and norm(e['text']) in index:D[e['text']]=index[norm(e['text'])]
p.write_text(json.dumps(D,ensure_ascii=False,indent=2)+'\n');print('After aliases',len(D))
