import json,re,pathlib,collections
from lingua import Language,LanguageDetectorBuilder
R=pathlib.Path(__file__).parent
c=json.loads((R/'catalog1.json').read_text());D=json.loads((R/'translations.json').read_text())
langs=[Language.ENGLISH,Language.FRENCH,Language.GERMAN,Language.ITALIAN,Language.SPANISH,Language.PORTUGUESE]
detector=LanguageDetectorBuilder.from_languages(*langs).build()
strings=json.loads((R/'disc1-unique-resources.json').read_text())
labels={};samples={};english={};candidates=[]
for text,refs in strings.items():
 cleaned=re.sub(r'\{[A-Fa-f0-9]{2,4}\}',' ',text).replace('\n',' ')
 if re.search(r'[\u3040-\u30ff\u3400-\u9fff]',cleaned) or len(re.findall('[A-Za-z]',cleaned))<3:continue
 # Unknown Japanese glyphs dominate these resources even after their escapes are stripped.
 if sum(len(x) for x in re.findall(r'\{[A-Fa-f0-9]{2,4}\}',text))>len(text)*.2:continue
 candidates.append((text,cleaned,refs))
print('Classifying',len(candidates),flush=True)
results=detector.detect_languages_in_parallel_of([x[1] for x in candidates])
for (text,clean,refs),lang in zip(candidates,results):
 labels[text]=lang.name if lang else None
 if lang==Language.ENGLISH:english[text]=refs
# Codecs: the English resources precede the French resources. Keep the boundary
# and ambiguous short strings in a separate audit, rather than inferring 1/6.
bounds=[]
for gi,g in enumerate(c['codec']):
 es=g['entries'];nominal=len(es)/6
 french=[i for i,e in enumerate(es) if labels.get(e['text'])=='FRENCH' and i>max(0,nominal*.5) and i<nominal*1.6]
 boundary=min(french) if french else None
 bounds.append({'block':gi,'offset':g['offset'],'entries':len(es),'nominal':nominal,'first_french':boundary,'around':[(e['index'],e['text'],labels.get(e['text'])) for e in es[max(0,(boundary or 0)-2):(boundary or 0)+2]]})
(R/'disc1-resource-languages.json').write_text(json.dumps(labels,ensure_ascii=False,indent=2))
(R/'disc1-english-resources.json').write_text(json.dumps(english,ensure_ascii=False,indent=2))
(R/'disc1-codec-boundaries.json').write_text(json.dumps(bounds,ensure_ascii=False,indent=2))
print('Detected English unique',len(english),'untranslated',sum(x not in D for x in english),flush=True)
print('Language counts',collections.Counter(labels.values()),flush=True)
