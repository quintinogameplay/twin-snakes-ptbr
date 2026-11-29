import json,pathlib,re,textwrap
R=pathlib.Path(__file__).parent
P=R/'translations-local-draft.json';draft=json.loads(P.read_text());labels=json.loads((R/'disc1-resource-languages.json').read_text());rejected={};accepted={};formatted={}
strong=re.compile(r"\b(?:you|your|yours|don't|doesn't|isn't|can't|won't|should|would|why|what|where|when|how|they|their|that's|this|these|those|it's|we're|he's|she's)\b",re.I)
common={'cute.','Colonel!','Colonel...','Master?','Master!','Snake!','Snake?','Fine.','Perfect.','Beautiful.','Damn!','Damn...','Oh, great.','Great job.','Last option?','on the left.'}
for src,meta in draft.items():
 stripped=src.strip()
 if '&' in src and re.search(r'&(?:h\d|s\d|ml\d|mr\d|[clre])',src):formatted[src]=meta;continue
 clean=src.replace('MGS THE TWIN SNAKES','').replace('METAL GEAR SOLID THE TWIN SNAKES','')
 if labels.get(src) not in (None,'ENGLISH') and not strong.search(clean) and stripped not in common:
  rejected[src]={'language':labels.get(src),'reason':'Not the English locale'};continue
 tr=meta['translation']
 if 'START' in src:tr=re.sub(r'COME(?:<unk>|C|Ç)AR|INICIAR|INICIO','START',tr,flags=re.I)
 if 'Control Stick' in src:tr=re.sub(r'(?:bastao|vara|stick|alavanca) de (?:controle|controlo)','direcional',tr,flags=re.I)
 def shorten(m):
  word=m.group(1);return word[0].upper()+word[1:] if m.group()[0].isupper() else word
 tr=re.sub(r'\b[Vv]oce\s+(pode|deve|precisa|quer|tem|consegue)\b',shorten,tr)
 for a,b in [('a fim de','para'),('a qualquer momento','a qualquer hora'),('neste momento','agora'),('Eu acho que','Acho que'),('eu acho que','acho que'),('O que voce','O que'),('o que voce','o que')]:tr=tr.replace(a,b)
 if '\n' in src:
  width=min(39,max(26,max(len(x) for x in src.splitlines())));tr=textwrap.fill(' '.join(tr.split()),width=width,break_long_words=False,break_on_hyphens=False)+ ('\n' if src.endswith('\n') else '')
 accepted[src]={**meta,'translation':tr}
(R/'translations-local-accepted.json').write_text(json.dumps(accepted,ensure_ascii=False,indent=2)+'\n')
(R/'disc1-local-rejected-foreign.json').write_text(json.dumps(rejected,ensure_ascii=False,indent=2))
(R/'disc1-formatted-texts.json').write_text(json.dumps(formatted,ensure_ascii=False,indent=2))
print('accepted',len(accepted),'foreign rejected',len(rejected),'formatted resources',len(formatted))
for src,meta in accepted.items():
 if '<unk>' in meta['translation'] or '\u2047' in meta['translation']:print('BAD',repr(src),'=>',repr(meta['translation']))
