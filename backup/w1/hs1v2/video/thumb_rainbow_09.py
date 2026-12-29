from PIL import Image,ImageFilter
import numpy as np
W,H=1920,1080
im=Image.open('/tmp/w/fl10r/H3_2.webp').convert('RGB');w,h=im.size
n=1130;s=n/w;off=20
a=np.asarray(im.resize((n,int(h*s)),Image.LANCZOS).crop((0,off,n,off+H))).astype(float);px=W-n
A=np.pad(a,((0,0),(px,0),(0,0)),'edge')
top=np.median(a[10:120,20:200],axis=(0,1));bot=np.array([222,233,242.]);t=(np.arange(H)/H)[:,None,None]
b=np.broadcast_to(top*(1-t)+bot*t,(H,W,3))
x=np.clip((np.arange(W)-px-5)/210,0,1);x=(x*x*(3-2*x))[None,:,None]
Image.fromarray((b*(1-x)+A*x).astype('uint8')).save('/tmp/w/rb_l.jpg',quality=95)
im=Image.open('/tmp/w/fl10r/H2_1.webp').convert('RGB');w,h=im.size
a=np.asarray(im.resize((1080,int(h*1080/w)),Image.LANCZOS)).astype(float);p=250
A=np.pad(a,((p,0),(0,0),(0,0)),'reflect')[:1920];b=np.asarray(Image.fromarray(A.astype('uint8')).filter(ImageFilter.GaussianBlur(45))).astype(float)
y=np.clip((np.arange(1920)-p+95)/90,0,1)[:,None,None];Image.fromarray((b*(1-y)+A*y).astype('uint8')).save('/tmp/w/rb_s.jpg',quality=95)
