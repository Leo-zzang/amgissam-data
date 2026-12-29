# 11곡 12장면(왕자의 난)을 그림 한 장에서 움직이는 장면으로: 횃불 일렁임, 불티, 말 걸음, 앞으로 다가가는 카메라. python3 fx_wangja_11.py 0~3(나눠 돌리기) → clip11/12/NNNN.jpg (24fps)
import cv2,numpy as np,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));O='clip11/12/';os.makedirs(O,exist_ok=True)
W,H,N=1920,1080,110;rng=np.random.default_rng(5)
im=cv2.resize(cv2.imread('img11/12_1.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
fire=cv2.GaussianBlur(((hsv[...,2]>205)).astype(np.float32),(0,0),14);fire=np.clip(fire*2.2,0,1);box=np.zeros((H,W),np.float32);box[int(H*.2):int(H*.8),int(W*.37):int(W*.82)]=1;fire*=cv2.GaussianBlur(box,(0,0),18)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
men=np.zeros((H,W),np.float32);men[int(H*.19):,int(W*.26):int(W*.72)]=1;men*=(g<105);men=cv2.GaussianBlur(cv2.dilate(men,np.ones((9,9))),(0,0),22)
sp=[(rng.uniform(.2*W,W),rng.uniform(0,H),rng.uniform(5,12),rng.uniform(-3,2),rng.uniform(1.2,3.4),rng.uniform(0,6)) for _ in range(170)]
import sys
for f in range(int(sys.argv[1]),N,4):
    t=f/24
    fx=9*np.sin(yy/23+t*11+xx/61)+5*np.sin(yy/11+t*17);fy=11*np.sin(yy/31+t*13+xx/47)+5*np.sin(xx/17-t*9)
    ph=cv2.GaussianBlur(np.floor(xx/190)*2.1,(0,0),25)
    my=5*np.sin(t*9+ph);mx=2.5*np.sin(t*4.5+ph)
    z=1+.17*f/N;cx,cy=W*.5,H*.42
    X=(xx-cx)/z+cx+fire*fx*(1-men)+men*mx;Y=(yy-cy)/z+cy+fire*fy*(1-men)+men*my
    F=cv2.remap(im,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    F=cv2.convertScaleAbs(F,alpha=1.04+.06*np.sin(t*13)+.04*np.sin(t*23+1))
    L=np.zeros((H,W,3),np.uint8)
    for x,y,v,d,r,p in sp:
        yy0=(y-v*f)%(H+40)-20;xx0=(x+d*f+18*np.sin(t*2+p))%W
        cv2.circle(L,(int(xx0),int(yy0)),int(round(r)),(60,150,255) if p<3 else (90,200,255),-1,cv2.LINE_AA)
    F=cv2.add(cv2.add(F,L),cv2.GaussianBlur(L,(0,0),7))
    cv2.imwrite(f'{O}{f+1:04d}.jpg',F,[1,92])
