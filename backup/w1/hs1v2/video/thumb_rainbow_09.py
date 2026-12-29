from PIL import Image,ImageFilter,ImageDraw
import numpy as np
def face(im,cx,cy,rx,ry,g=.62):
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=255);m=np.asarray(m.filter(ImageFilter.GaussianBlur(rx*.35)))[...,None]/255.
    a=np.asarray(im)/255.;return Image.fromarray(((a**g*m+a*(1-m))*255).astype('uint8'))
im=Image.open('/tmp/w/fl10r/rD_1.webp').convert('RGB');w,h=im.size;print(w,h)
im=face(im,w*.515,h*.18,w*.036,h*.10)
W,H=1920,1080;s=1080/h;im=im.resize((int(w*s),int(h*s)),Image.LANCZOS);a=np.asarray(im).astype(float)
px,py=300,0
A=np.pad(a,((py,0),(px,0),(0,0)),'edge')[:H,:W]
b=np.asarray(Image.fromarray(A.astype('uint8')).filter(ImageFilter.GaussianBlur(40))).astype(float)
x=np.clip((np.arange(W)-px)/60,0,1)[None,:,None];A=b*(1-x)+A*x
Image.fromarray(A.astype('uint8')).save('/tmp/w/rb_l.jpg',quality=95)
im=Image.open('/tmp/w/fl10r/rE_2.webp').convert('RGB');w,h=im.size;print(w,h)
im=face(im,w*.49,h*.2,w*.065,h*.05);
im=im.crop((int(w*.08),0,int(w*.94),1104));k=1080/im.size[0];im=im.resize((1080,int(1104*k)),Image.LANCZOS)
a=np.asarray(im).astype(float);p=230;A=np.pad(a,((p,0),(0,0),(0,0)),'edge')[:1920];print(A.shape)
b=np.asarray(Image.fromarray(A.astype('uint8')).filter(ImageFilter.GaussianBlur(40))).astype(float)
y=np.clip((np.arange(len(A))-p)/50,0,1)[:,None,None];Image.fromarray((b*(1-y)+A*y).astype('uint8')).save('/tmp/w/rb_s.jpg',quality=95)
