import json,pathlib,sys,unicodedata
R=pathlib.Path(__file__).parent
# Text batch: disc number, first subtitle index, one Portuguese subtitle per line.
def add(disc,start,lines):
 d=json.loads((R/'translations.json').read_text());c=json.loads((R/f'catalog{disc}.json').read_text())
 lines=lines.splitlines()
 for i,t in enumerate(lines,start):
  source=c['demo'][i]['text']
  if not source:continue
  t=''.join(x for x in unicodedata.normalize('NFD',t) if unicodedata.category(x)!='Mn')
  d[source]=t
 (R/'translations.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
 print('batch',disc,start,len(lines),'unique',len(d))
if __name__=='__main__':add(int(sys.argv[1]),int(sys.argv[2]),pathlib.Path(sys.argv[3]).read_text().rstrip('\n'))
