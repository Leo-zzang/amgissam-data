# 9번 썸네일: 무지갯빛 고려 장수(하늘을 뺀 그림) 뒤에 대몽 항쟁 전투 배경 넣기(12-29 형님 '배경이 없어')
import sys;sys.path.insert(0,'/tmp/w')
from PIL import Image,ImageFilter,ImageEnhance,ImageOps
import numpy as np
F='/tmp/w/fl10r/'
def boost(im,b,c=1.12): return ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(b)).enhance(c)
def put(bg,cut,xy):
    a=cut.getchannel('A');sh=Image.new('L',bg.size,0);sh.paste(a,xy);g=sh.filter(ImageFilter.GaussianBlur(26)).point(lambda v:int(v*.45))
    bg.paste((18,22,34),mask=g);bg.paste(cut.convert('RGB'),xy,a);return bg
W,H=1920,1080
b=boost(Image.open(F+(sys.argv[1] if len(sys.argv)>1 else 'b3_0')+'.webp').convert('RGB').resize((1920,1076),Image.LANCZOS),1.12)
sky=b.crop((0,0,1920,200)).resize((1920,330),Image.LANCZOS);L=Image.new('RGB',(W,H));L.paste(sky,(0,0));L.paste(b.crop((0,200,1920,950)),(0,330))
# 오른쪽 돌탑이 서양 성처럼 보여서, 정자 있는 우리 산성 산(b1_3)으로 바꿈. 이음매는 장수 뒤에 숨는다
r=boost(Image.open(F+'b1_3.webp').convert('RGB'),1.12);k=1.25;r=r.resize((int(r.width*k),int(r.height*k)),Image.LANCZOS)
cx,cy=int(r.width*.792),int(r.height*.31);x0,y0=1790-cx,235-cy;R=Image.new('RGB',(W,H),r.getpixel((r.width-40,4)));R.paste(r,(x0,y0))
if y0>0: R.paste(r.crop((0,0,r.width,40)).resize((r.width,y0+4)),(x0,0))
if y0+r.height<H: q=ImageOps.flip(r).crop((0,0,r.width,H-y0-r.height));R.paste(q,(x0,y0+r.height))
mx=np.clip((np.arange(W)-1330)/200.,0,1);L=Image.composite(R,L,Image.fromarray(np.broadcast_to((mx*255).astype('uint8'),(H,W)).copy()))
L=L.filter(ImageFilter.GaussianBlur(1.6))
# 제목 뒤만 살짝 밝은 안개(글씨가 읽히게)
A=np.asarray(L).astype(float);Y,X=np.mgrid[0:H,0:W];m=.62*np.exp(-(((X-470)/560.)**4+((Y-575)/260.)**4))[...,None]
L=Image.fromarray((A*(1-m)+np.array([252,244,228.])*m).astype('uint8'))
c=Image.open('/tmp/w/H3_2_cut.png');n=1130;s=n/c.width;c=c.resize((n,int(c.height*s)),Image.LANCZOS).crop((0,20,n,20+H))
al=np.asarray(c.getchannel('A')).astype(float);x=np.clip(np.arange(n)/110.,0,1);c.putalpha(Image.fromarray((al*(x*x*(3-2*x))[None]).astype('uint8')))
put(L,c,(W-n+10,0)).save('/tmp/w/rb_l.jpg',quality=95)
b=boost(Image.open(F+'b2_2.webp').convert('RGB'),1.14);S=ImageOps.fit(b,(1080,1920),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6))
c=Image.open('/tmp/w/H2_1_cut.png');c=c.resize((1080,int(c.height*1080/c.width)),Image.LANCZOS);al=np.asarray(c.getchannel('A')).astype(float)
al*=np.clip((np.arange(c.height)-6)/80.,0,1)[:,None];c.putalpha(Image.fromarray(al.astype('uint8')))
put(S,c,(0,250)).save('/tmp/w/rb_s.jpg',quality=95)
