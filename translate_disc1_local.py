"""Local PT-BR drafts; keeps reviewed translations and records machine provenance.
OPUS-MT eng-por, Helsinki-NLP, CC-BY-4.0. Language control: >>pob<<.
No disc-2 catalog or asset is opened by this script.
"""
import pathlib,json,re,unicodedata,textwrap,time
import ctranslate2,sentencepiece as sp
R=pathlib.Path(__file__).parent
D=json.loads((R/'translations.json').read_text());E=json.loads((R/'disc1-english-resources.json').read_text());L=json.loads((R/'disc1-resource-languages.json').read_text());A=json.loads((R/'disc1-unique-resources.json').read_text())
strong=re.compile(r"\b(?:the|you|your|yours|don't|doesn't|isn't|can't|won't|should|would|why|what|where|when|how|they|their|that's|this|these|those)\b",re.I)
for text,refs in A.items():
 if text not in E and strong.search(text) and not re.search(r'\{[89AC][0-9A-F]{3}\}',text):
  # English sometimes appears in a mixed-language GCX and can be ambiguous in
  # the statistical detector. Keep the provenance for the later boundary audit.
  E[text]=refs
(R/'disc1-english-resources.json').write_text(json.dumps(E,ensure_ascii=False,indent=2))
path=R/'translations-local-draft.json';result=json.loads(path.read_text()) if path.exists() else {}
skipped={};pending=[]
for text in E:
 if text in D or text in result:continue
 if re.search(r'\{[0-9A-F]{2,4}\}',text) or re.search(r'%[-+0-9.]*[sdxfu]',text):skipped[text]='control codes: manual translation';continue
 clean=' '.join(text.split())
 if not clean:continue
 pending.append((text,clean))
pending.sort(key=lambda x:len(x[1]))
src=sp.SentencePieceProcessor(model_file=str(R/'opus-model/source.spm'));tgt=sp.SentencePieceProcessor(model_file=str(R/'opus-model/target.spm'))
model=ctranslate2.Translator(str(R/'opus-ct2-int8'),device='cpu',compute_type='int8',inter_threads=1,intra_threads=4)
print('pending',len(pending),'manual controls',len(skipped),flush=True);start=time.time()
def ascii(s):return ''.join(x for x in unicodedata.normalize('NFD',s) if unicodedata.category(x)!='Mn').replace('’',"'").replace('“','"').replace('”','"').replace('–','-').replace('—','-').replace('…','...')
for batch_start in range(0,len(pending),24):
 batch=pending[batch_start:batch_start+24]
 tokens=[['>>pob<<']+src.encode(x[1],out_type=str) for x in batch]
 outputs=model.translate_batch(tokens,beam_size=2,max_batch_size=24,max_decoding_length=512,repetition_penalty=1.05)
 for (original,clean),output in zip(batch,outputs):
  tr=ascii(''.join(output.hypotheses[0]).replace('▁',' ')).strip()
  for name,wrong in [('Snake',r'\b(?:cobra|serpente)\b'),('Wolf',r'\blobo\b'),('Raven',r'\bcorvo\b')]:
   if re.search(r'\b'+name+r'\b',clean):tr=re.sub(wrong,name,tr,flags=re.I)
  if 'Metal Gear' in clean:tr=re.sub(r'engrenagem (?:de )?metal','Metal Gear',tr,flags=re.I)
  if len(clean)>60 or '\n' in original:
   width=min(39,max(26,max(len(x) for x in original.splitlines())))
   tr=textwrap.fill(tr,width=width,break_long_words=False,break_on_hyphens=False)
   if original.endswith('\n'):tr+='\n'
  result[original]={'translation':tr,'method':'local-opus-mt-pob-draft','reviewed':False}
 if True:
  temp=path.with_suffix('.tmp');temp.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');temp.replace(path)
  print('translated',min(batch_start+24,len(pending)),'/',len(pending),'seconds',round(time.time()-start,1),flush=True)
(R/'disc1-local-manual-controls.json').write_text(json.dumps(skipped,ensure_ascii=False,indent=2))
print('Draft finished',len(result),flush=True)
