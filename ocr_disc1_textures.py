from pathlib import Path
from PIL import Image,ImageOps
import subprocess,csv,io,json,concurrent.futures,tempfile,collections,os
R=Path(__file__).parent;P=R/'disc1-textures';cache=R/'disc1-texture-ocr.json';out=json.loads(cache.read_text()) if cache.exists() else {}
def process(path):
 try:
  im=Image.open(path).convert('RGBA');w,h=im.size
  if w<20 or h<6 or w>1024 or h>1024:return None
  # Text labels, text panels and monochrome terminal/briefing panels.
  rgba=im.getdata();sample=list(rgba)[::max(1,w*h//2048)]
  mono=sum(max(r,g,b)-min(r,g,b)<30 for r,g,b,a in sample if a>20)/max(1,sum(a>20 for r,g,b,a in sample))
  if not (h<=96 and w/h>=1.5) and not (mono>.9 and w>=100 and h>=40):return None
  bg=Image.new('RGB',im.size,(0,0,0));bg.paste(im,mask=im.getchannel('A'))
  scale=min(4,max(1,40//h)) if h<80 else 2
  gray=ImageOps.grayscale(bg).resize((w*scale,h*scale),Image.Resampling.LANCZOS)
  # Tesseract prefers dark text on light paper.
  gray=ImageOps.invert(gray)
  with tempfile.NamedTemporaryFile(suffix='.png',dir=R/'.ocr-tmp') as tmp:
   gray.save(tmp.name)
   r=subprocess.run(['tesseract',tmp.name,'stdout','--psm','6','-l','eng','tsv'],capture_output=True,text=True,timeout=20)
  groups=collections.defaultdict(list);confidence=[]
  for row in csv.DictReader(io.StringIO(r.stdout),delimiter='\t'):
   t=row.get('text','').strip();conf=float(row.get('conf','-1'))
   if conf<35 or not t:continue
   key=(row['block_num'],row['par_num'],row['line_num'])
   groups[key].append({'text':t,'confidence':conf,'x':int(row['left'])/scale,'y':int(row['top'])/scale,'w':int(row['width'])/scale,'h':int(row['height'])/scale});confidence.append(conf)
  text='\n'.join(' '.join(x['text'] for x in words) for words in groups.values())
  if len(''.join(x for x in text if x.isalpha()))<3:return None
  return path.stem,{'text':text,'confidence':sum(confidence)/len(confidence),'w':w,'h':h,'monochrome':mono,'lines':list(groups.values())}
 except Exception as e:return None
if __name__=='__main__':
 (R/'.ocr-tmp').mkdir(exist_ok=True)
 paths=[p for p in P.glob('*.png') if p.stem not in out];print('OCR candidates',len(paths),flush=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
  for i,result in enumerate(ex.map(process,paths)):
   if result:out[result[0]]=result[1]
   if i%200==0:
    cache.write_text(json.dumps(out,ensure_ascii=False,indent=2));print('scanned',i,'text',len(out),flush=True)
 cache.write_text(json.dumps(out,ensure_ascii=False,indent=2));print('OCR finished',len(out),flush=True)
