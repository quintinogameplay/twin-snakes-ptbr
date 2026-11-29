import json,pathlib,sys,unicodedata
r=pathlib.Path(__file__).parent;p=r/'translations.json';d=json.loads(p.read_text());c=json.loads((r/f'catalog{sys.argv[1]}.json').read_text())
for line in pathlib.Path(sys.argv[2]).read_text().splitlines():
 if not line:continue
 i,t=line.split('|',1);t=''.join(x for x in unicodedata.normalize('NFD',t) if unicodedata.category(x)!='Mn');d[c['demo'][int(i)]['text']]=t
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');print('unique',len(d))
