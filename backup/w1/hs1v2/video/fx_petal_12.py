# 12곡 장원 급제: 그림 한 장(img12/y1_1.jpg)에 꽃비가 날리고 카메라가 천천히 다가가는 장면. python3 fx_petal_12.py 0~3 → clip12/36/NNNN.jpg (24fps)
import cv2,numpy as np,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));O='clip12/36/';os.makedirs(O,exist_ok=True)
W,H,N=1920,1080,84;rng=np.random.default_rng(7)
im=cv2.resize(cv2.imread('img12/y1_1.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
crowd=np.zeros((H,W),np.float32);crowd[int(H*.55):int(H*.97),:int(W*.2)]=1;crowd[int(H*.5):int(H*.8),int(W*.66):]=1;crowd=cv2.GaussianBlur(crowd,(0,0),40)
P=[dict(x=rng.uniform(-200,W),y=rng.uniform(-H*.3,H),z=z,vx=rng.uniform(2,5)*z,vy=rng.uniform(4,7)*z,a=rng.uniform(0,6.3),w=rng.uniform(-.2,.2),s=rng.uniform(7,11)*z,p=rng.uniform(0,6.3),c=rng.integers(0,3)) for z in rng.choice([.8,1.2,1.9,3.4],150,p=[.4,.35,.2,.05])]
C=[(214,190,255),(190,160,246),(232,214,255)]
for f in range(int(sys.argv[1]),N,4):
    t=f/24;z=1+.09*f/N;cx,cy=W*.47,H*.35
    dx=crowd*5*np.sin(t*8+xx/90);dy=crowd*7*np.sin(t*9+xx/70)
    F=cv2.remap(im,((xx-cx)/z+cx+dx).astype(np.float32),((yy-cy)/z+cy+dy).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    for big in (0,1):
        L=np.zeros((H,W,3),np.float32);A=np.zeros((H,W),np.float32)
        for q in P:
            if (q['z']>3)!=bool(big): continue
            x=(q['x']+q['vx']*f+26*np.sin(t*2.2+q['p'])+200)%(W+400)-200;y=(q['y']+q['vy']*f+60)%(H+120)-60
            ax=(max(1,int(q['s'])),max(1,int(q['s']*(.25+.45*abs(np.sin(t*3+q['p']))))))
            if big and W*.3<x<W*.62 and y<H*.5: continue   # 얼굴 앞은 비움
            e=((int(x),int(y)),ax,np.degrees(q['a']+q['w']*f),0,360);cv2.ellipse(L,*e,C[q['c']],-1,cv2.LINE_AA);cv2.ellipse(A,*e,1.,-1,cv2.LINE_AA)
        if big: L=cv2.GaussianBlur(L,(0,0),6);A=cv2.GaussianBlur(A,(0,0),6)
        F=F*(1-A[...,None]*.93)+L*.93
    cv2.imwrite(f'{O}{f+1:04d}.jpg',np.clip(F,0,255).astype(np.uint8),[1,92])
