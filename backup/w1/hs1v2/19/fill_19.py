# 미드저니로 못 그린 줄을 채운다: 28·29는 17곡 그림, 34·40은 옛 그림을 흐린 배경 위에 크게.
import json,shutil,os
from PIL import Image,ImageFilter,ImageEnhance,ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F='/tmp/w/fl19/';C=json.load(open('../17/candidates.json'))
for a,b in (('28','41'),('29','43')):
    for i,x in enumerate(C[b][:2]):
        s=next(f'/tmp/w/fl17/{x}{e}' for e in('.webp','.jpg','.png') if os.path.exists(f'/tmp/w/fl17/{x}{e}'))
        Image.open(s).convert('RGB').save(f'{F}{a}_{i}.webp',quality=92)
def full(src,out,tint,cx=960,h=900):
    p=Image.open(src).convert('RGB')
    if tint: p=ImageOps.colorize(ImageOps.grayscale(p),'#2a1a0c','#fff3da')
    b=ImageOps.fit(p,(480,270)).filter(ImageFilter.GaussianBlur(9)).resize((1920,1080),Image.BICUBIC);b=ImageEnhance.Brightness(b).enhance(.55)
    k=min(h/p.height,1500/p.width);p=p.resize((round(p.width*k),round(p.height*k)),Image.LANCZOS)
    p=ImageOps.expand(p,10,'#f6e7c4');b.paste(p,(cx-p.width//2,40));b.save(out,quality=92)
full('relics/fr.jpg',F+'34_0.webp',1)
full('relics/opp.jpg',F+'40_0.webp',1)
