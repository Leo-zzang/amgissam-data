from PIL import Image,ImageFilter
import numpy as np
im=Image.open('/tmp/w/fl10r/G2_0.webp').convert('RGB');w,h=im.size;print(w,h)
W,H=1920,1080;s=1190/w;i2=im.resize((1190,int(h*s)),Image.LANCZOS).crop((0,0,1190,H))
a=np.asarray(i2).astype(float);px=W-1190
A=np.pad(a,((0,0),(px,0),(0,0)),'edge')
top=np.median(a[20:260,20:120],axis=(0,1));bot=np.array([214,226,236.]);t=(np.arange(H)/H)[:,None,None]
b=np.broadcast_to(top*(1-t)+bot*t,(H,W,3))
x=np.clip((np.arange(W)-px-5)/230,0,1);x=(x*x*(3-2*x))[None,:,None]
Image.fromarray((b*(1-x)+A*x).astype('uint8')).save('/tmp/w/rb_l.jpg',quality=95)
# 숏츠: 위에 하늘 조금 더
k=1080/w;i3=im.resize((1080,int(h*k)),Image.LANCZOS);a=np.asarray(i3).astype(float);p=285
A=np.pad(a,((p,0),(0,0),(0,0)),'reflect')[:1920];b=np.asarray(Image.fromarray(A.astype('uint8')).filter(ImageFilter.GaussianBlur(45))).astype(float)
y=np.clip((np.arange(1920)-p+95)/90,0,1)[:,None,None];Image.fromarray((b*(1-y)+A*y).astype('uint8')).save('/tmp/w/rb_s.jpg',quality=95)
