import cv2,numpy as np
from swap import swap
from PIL import Image
k=.7;b=(790,60);s=(740,140)
f=lambda o,p,k=k:[(o[0]+x*k,o[1]+y*k) for x,y in p]
S=f(s,[(156,154),(250,149),(213,328)])
def soft(fn,out,lines,z,off):
  D=cv2.imread(fn);D=cv2.resize(D,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);m=np.zeros(D.shape[:2],np.uint8)
  for w,*p in lines: cv2.polylines(m,[np.int32([(off[0]+x*z,off[1]+y*z) for x,y in p])],False,255,int(w*z))
  I=cv2.inpaint(D,m,9,cv2.INPAINT_TELEA);I=np.where(m[...,None]>0,cv2.GaussianBlur(I,(0,0),5),I)
  a=cv2.GaussianBlur(m,(0,0),3)[...,None]/255.
  cv2.imwrite(out,(I*a+D*(1-a)).astype(np.uint8))
soft('y1_3.png','d1.png',[(34,(195,725),(222,790),(255,855),(275,885)),(34,(578,720),(560,790),(535,860)),(16,(196,565),(192,605)),(26,(562,545),(585,600))],.7,(1580,120))
two=lambda p:[(x*2,y*2) for x,y in p]
import swap as W
swap('d1.png','f2_1.png',two(f(b,[(147,281),(238,277),(196,474)])),S,'n1.png')
im=cv2.imread('n1.png');cv2.imwrite('n1.png',cv2.resize(im,(2912,1632),interpolation=cv2.INTER_AREA))
G=cv2.imread('f2_1.png');cv2.imwrite('f2f.png',G[:,::-1]);w=G.shape[1]-1
SF=[(w-S[1][0],S[1][1]),(w-S[0][0],S[0][1]),(w-S[2][0],S[2][1])]
for MX,sr,sp in ((.8,'f2f.png',SF),(1,'f2f.png',SF),(.8,'f2_1.png',S)):
  swap('y2_0.png',sr,[(402.5,661),(481,660),(444,804)],sp,'n2_%s_%s.png'%(MX,sr[:3]),slim=.04,mix=MX)

o=Image.new('RGB',(2400,1000));c=Image.open('n1.png').convert('RGB');o.paste(c.crop((1580,120,2140,820)).resize((800,1000)),(0,0))
for i,n in enumerate(('0.8_f2f','1_f2f','0.8_f2_')):
  c=Image.open('n2_%s.png'%n).convert('RGB');o.paste(c.crop((660,1100,1100,1750)).resize((533,787)),(800+533*i,0))
o.save('/tmp/w/o.jpg')