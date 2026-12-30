# 17곡 21장면(홍경래의 난, 46_0)을 그림 한 장에서 움직이는 장면으로: 눈발, 횃불 일렁임, 불티, 다가가는 카메라. python3 fx_17.py 0~3 → clip17/21/NNNN.jpg (24fps)
import cv2,numpy as np,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));O='clip17/21/';os.makedirs(O,exist_ok=True)
W,H,N=1920,1080,130;rng=np.random.default_rng(17)
im=cv2.resize(cv2.imread('img17/46_0.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
R=im[...,2].astype(np.float32)-im[...,0]
fire=np.clip(cv2.GaussianBlur(((R>70)&(im[...,2]>190)).astype(np.float32),(0,0),7)*2,0,1);glow=cv2.GaussianBlur(fire,(0,0),50)[...,None]
s=cv2.GaussianBlur(rng.random((H//4+1,W//4+500)).astype(np.float32),(0,0),30);s=(s-s.min())/(s.max()-s.min())
LY=[(300,1.6,-2.2,2.6,.75,.6),(150,3,-4.5,5,.85,1.1),(24,8,-9,11,.6,5)]
P=[[(rng.uniform(0,W+200),rng.uniform(0,H+60),rng.uniform(.6,1.3),rng.uniform(0,6)) for _ in range(l[0])] for l in LY]
sp=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(3,8),rng.uniform(-3,1),rng.uniform(1,2.6),rng.uniform(0,6)) for _ in range(110)]
for f in range(int(sys.argv[1]),N,4):
    t=f/24;z=1+.17*f/N;cx,cy=W*.6,H*.42
    X=(xx-cx)/z+cx+fire*(5*np.sin(yy/13+t*10+xx/70)+2*np.sin(yy/7+t*16));Y=(yy-cy)/z+cy+fire*(7*np.sin(xx/19+t*12+yy/40))
    F=cv2.remap(im,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    F*=1+glow*(.28*np.sin(t*11)+.16*np.sin(t*19+1))
    m=cv2.resize(s[:,int(3.1*f):][:,:W//4],(W,H));F+=(np.clip(m-.5,0,1)*120)[...,None]
    for (n,r,vx,vy,a,b),p in zip(LY,P):
        L=np.zeros((H,W),np.float32)
        for x,y,k,q in p: cv2.circle(L,(int((x+vx*k*f+14*np.sin(t*1.7+q))%(W+200)-100),int((y+vy*k*f)%(H+60)-30)),max(1,int(round(r*k))),a,-1,cv2.LINE_AA)
        F+=cv2.GaussianBlur(L,(0,0),b)[...,None]*215
    L=np.zeros((H,W,3),np.uint8)
    for x,y,v,d,r,q in sp: cv2.circle(L,(int((x+d*f+16*np.sin(t*2+q))%W),int((y-v*f)%(H+40)-20)),int(round(r)),(60,150,255) if q<3 else (90,200,255),-1,cv2.LINE_AA)
    F=cv2.add(np.clip(F,0,255).astype(np.uint8),L);F=cv2.add(F,cv2.GaussianBlur(L,(0,0),6));cv2.imwrite(f'{O}{f+1:04d}.jpg',F,[1,92])
