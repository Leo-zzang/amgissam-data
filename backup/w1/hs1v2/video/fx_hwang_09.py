# 09곡 27장면(불타는 황룡사 목탑)을 그림 한 장에서 움직이는 장면으로: 불길 일렁임, 연기, 불티, 물에 비친 빛, 앞으로 다가가는 카메라. python3 fx_hwang_09.py 0~3(나눠 돌리기) → clip09/27/NNNN.jpg (24fps)
import cv2,numpy as np,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));O='clip09/27/';os.makedirs(O,exist_ok=True)
W,H,N=1920,1080,110;rng=np.random.default_rng(5)
im=cv2.resize(cv2.imread('img09/27_2.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
fire=cv2.GaussianBlur(((hsv[...,2]>205)).astype(np.float32),(0,0),14);fire=np.clip(fire*2.2,0,1);box=np.zeros((H,W),np.float32);box[:int(H*.66)]=1;R=(im[...,2].astype(np.float32)-im[...,0]);sky=cv2.GaussianBlur(((R>95)&(yy<H*.62)).astype(np.float32),(0,0),20);pag=np.zeros((H,W),np.float32);pag[int(H*.07):int(H*.66),int(W*.36):int(W*.66)]=1;pag=cv2.GaussianBlur(pag,(0,0),30);fire=np.clip(sky*1.3,0,1)*(1-pag*.93)*cv2.GaussianBlur(box,(0,0),18)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
men=np.zeros((H,W),np.float32)
sp=[(rng.uniform(.2*W,W),rng.uniform(0,H),rng.uniform(5,12),rng.uniform(-3,2),rng.uniform(1.2,3.4),rng.uniform(0,6)) for _ in range(170)]
import sys
for f in range(int(sys.argv[1]),N,4):
    t=f/24
    fx=8*np.sin(yy/47+t*5+xx/90)+4*np.sin(yy/19+t*9);fy=10*np.sin(yy/60+t*6+xx/75)+4*np.sin(xx/29-t*5)
    ph=cv2.GaussianBlur(np.floor(xx/190)*2.1,(0,0),25)
    my=5*np.sin(t*9+ph);mx=2.5*np.sin(t*4.5+ph)
    z=1+.17*f/N;cx,cy=W*.5,H*.45
    X=(xx-cx)/z+cx+fire*fx*(1-men)+men*mx;Y=(yy-cy)/z+cy+fire*fy*(1-men)+men*my
    F=cv2.remap(im,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    F=cv2.convertScaleAbs(F,alpha=1.04+.06*np.sin(t*13)+.04*np.sin(t*23+1))
    L=np.zeros((H,W,3),np.uint8)
    for x,y,v,d,r,p in sp:
        yy0=(y-v*f)%(H+40)-20;xx0=(x+d*f+18*np.sin(t*2+p))%W
        cv2.circle(L,(int(xx0),int(yy0)),int(round(r)),(60,150,255) if p<3 else (90,200,255),-1,cv2.LINE_AA)
    F=cv2.add(cv2.add(F,L),cv2.GaussianBlur(L,(0,0),7))
    cv2.imwrite(f'{O}{f+1:04d}.jpg',F,[1,92])
