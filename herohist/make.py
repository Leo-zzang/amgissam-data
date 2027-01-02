# 첫 화면 그림 만들기: p=PC 그대로, m=휴대폰 900x1700 (그림은 작게, 위는 흐린 하늘, 아래는 흐림 없이 남색)
from PIL import Image,ImageFilter,ImageEnhance,ImageOps
import numpy as np,os
S='/mnt/project-files/hanguksa1/songs_v2/썸네일원본_글자없음/'
O=os.path.dirname(os.path.abspath(__file__))+'/'
# 번호, 잘라낼 폭, 가운데 x, 위 여백(900x1700 기준)
L=[('01',820,1270,100),('09',880,1080,150),('14',880,1240,100),('03',840,1200,100),('06',840,1290,90),('04',860,1340,80),('05',900,1200,90),('07',840,1420,80)]
W,H=900,1700
for i,(n,w,cx,y) in enumerate(L,1):
    im=Image.open(S+n+'.jpg').convert('RGB'); im.save(O+f'p{i}.webp',quality=84)
    l=max(0,min(1920-w,cx-w//2)); c=im.crop((l,0,l+w,1080)); h=round(1080*W/w); c=c.resize((W,h),Image.LANCZOS)
    bg=Image.new('RGB',(W,H)); f=ImageOps.flip(c)
    bg.paste(f,(0,y-h)); bg.paste(c,(0,y)); bg.paste(f,(0,y+h))
    bg=bg.filter(ImageFilter.GaussianBlur(38))
    r=np.arange(H); a=np.clip((r-y)/90,0,1); a=a*a*(3-2*a)            # 위: 흐린 하늘에서 그림으로
    b=np.clip((y+h-r)/190,0,1); b=b*b*(3-2*b)                           # 아래: 선명한 그림이 바로 짙은 남색으로
    fg=Image.new('RGB',(W,H)); fg.paste(c,(0,y)); fg=np.asarray(fg,np.float32); up=np.asarray(bg,np.float32)
    A=fg*a[:,None,None]+up*(1-a)[:,None,None]; A=A*b[:,None,None]+np.array([11,15,28],np.float32)*(1-b)[:,None,None]
    Image.fromarray(A.astype(np.uint8)).save(O+f'm{i}.webp',quality=86)
