# 첫 화면 그림 만들기: p=PC 그대로, m=휴대폰 900x1700 (그림은 작게, 위아래는 가장자리를 뒤집어 흐리게 이어 붙임)
from PIL import Image,ImageFilter,ImageEnhance,ImageOps
import numpy as np,os
S='/mnt/project-files/hanguksa1/songs_v2/썸네일원본_글자없음/'
O=os.path.dirname(os.path.abspath(__file__))+'/'
# 번호, 잘라낼 폭, 가운데 x, 위 여백(900x1700 기준)
L=[('01',1020,1230,170),('09',1100,1080,200),('14',1120,1250,170),('03',1020,1190,150),('06',1020,1290,150),('04',1060,1330,130),('05',1100,1230,150),('07',1000,1420,120)]
W,H=900,1700
for i,(n,w,cx,y) in enumerate(L,1):
    im=Image.open(S+n+'.jpg').convert('RGB'); im.save(O+f'p{i}.webp',quality=84)
    l=max(0,min(1920-w,cx-w//2)); c=im.crop((l,0,l+w,1080)); h=round(1080*W/w); c=c.resize((W,h),Image.LANCZOS)
    bg=Image.new('RGB',(W,H)); f=ImageOps.flip(c)
    bg.paste(f,(0,y-h)); bg.paste(c,(0,y)); bg.paste(f,(0,y+h))
    bg=bg.filter(ImageFilter.GaussianBlur(38))
    m=np.zeros((H,W),np.float32); r=np.arange(H)
    a=np.clip((r-y)/90,0,1) if y else np.ones(H); b=np.clip((y+h-r)/170,0,1); a=a*a*(3-2*a); b=b*b*(3-2*b)
    m[:]=(a*b)[:,None]*255
    fg=Image.new("RGB",(W,H)); fg.paste(c,(0,y))
    o=Image.composite(fg,bg,Image.fromarray(m.astype(np.uint8)))
    k=np.clip((r-(y+h-200))/520,0,1)*0.72; A=np.asarray(o,np.float32)*(1-k)[:,None,None]+np.array([11,17,40],np.float32)*k[:,None,None]; o=Image.fromarray(A.astype(np.uint8))
    o.save(O+f'm{i}.webp',quality=84)
