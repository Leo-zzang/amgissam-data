import sys
from PIL import Image,ImageDraw,ImageFont
jf,name=sys.argv[1],sys.argv[2]
keys=[l.split()[0] for l in open(jf) if l.strip()]
W,H=360,202;f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
for pi in range(0,len(keys),11):
    ks=keys[pi:pi+11];sh=Image.new('RGB',(W*4+60,H*len(ks)),'white');d=ImageDraw.Draw(sh)
    for r,k in enumerate(ks):
        d.text((2,r*H+90),k[3:],fill='black',font=f)
        for m in range(4):
            try:im=Image.open(f'mjraw/{k}_{m}.png').convert('RGB').resize((W,H));sh.paste(im,(60+m*W,r*H))
            except Exception:pass
    sh.save(f'sheets/sheet_{name}{"ab"[pi//11]}.jpg',quality=80)
