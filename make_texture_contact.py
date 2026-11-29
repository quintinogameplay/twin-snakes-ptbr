from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,math
r=Path(__file__).parent;d=json.loads((r/'disc1-texture-ocr.json').read_text());items=[(k,v) for k,v in d.items() if v['h']<=96];(r/'texture-contact-index.json').write_text(json.dumps(items,ensure_ascii=False,indent=2))
f=ImageFont.truetype('/usr/share/fonts/TTF/DejaVuSans.ttf',14) if Path('/usr/share/fonts/TTF/DejaVuSans.ttf').exists() else ImageFont.load_default()
for p in range(math.ceil(len(items)/36)):
 part=items[p*36:(p+1)*36];out=Image.new('RGB',(1200,12*95),(25,25,25));draw=ImageDraw.Draw(out)
 for j,(name,v) in enumerate(part):
  im=Image.open(r/'disc1-textures'/(name+'.png')).convert('RGBA');maxw,maxh=390,62;s=min(maxw/im.width,maxh/im.height);im=im.resize((int(im.width*s),int(im.height*s)),Image.Resampling.NEAREST)
  x=(j%3)*400;y=(j//3)*95;out.paste(im,(x+4,y+21),im);draw.text((x+4,y+2),str(p*36+j)+' '+v['text'].replace('\n',' / ')[:42],font=f,fill='yellow')
 out.save(r/f'texture-contact-{p}.jpg')
print('contacts',len(items))
