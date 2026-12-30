# 15곡 26장면(남한산성의 겨울)을 그림 한 장에서 움직이는 장면으로: 눈보라 세 겹, 모닥불 일렁임, 앞으로 다가가는 카메라. python3 fx_snow_15.py 0~3 → clip15/26/NNNN.jpg (24fps)
import cv2,numpy as np,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));O='clip15/26/';os.makedirs(O,exist_ok=True)
W,H,N=1920,1080,150;rng=np.random.default_rng(7)
im=cv2.resize(cv2.imread('img15/26_0.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
R=im[...,2].astype(np.float32)-im[...,0];fire=np.clip(cv2.GaussianBlur(((R>60)&(im[...,2]>170)).astype(np.float32),(0,0),10)*3,0,1);glow=cv2.GaussianBlur(fire,(0,0),45)[...,None]
s=cv2.GaussianBlur(rng.random((H//4+1,W//4+500)).astype(np.float32),(0,0),30);s=(s-s.min())/(s.max()-s.min())
LY=[(420,1.6,2.2,2.6,.75,.6),(200,3.2,4.5,5,.9,1.1),(46,9,9,11,.8,5)]  # 개수, 크기, 가로, 세로 속도, 밝기, 흐림
P=[[(rng.uniform(0,W+200),rng.uniform(0,H+60),rng.uniform(.6,1.3),rng.uniform(0,6)) for _ in range(l[0])] for l in LY]
for f in range(int(sys.argv[1]),N,4):
    t=f/24;z=1+.16*f/N;cx,cy=W*.5,H*.5
    X=(xx-cx)/z+cx+fire*4*np.sin(yy/11+t*10);Y=(yy-cy)/z+cy+fire*5*np.sin(xx/13+t*12)
    F=cv2.remap(im,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    F*=1+glow*(.35*np.sin(t*11)+.2*np.sin(t*19+1))
    m=cv2.resize(s[:,480-int(3.1*f):][:,:W//4],(W,H));F+=(np.clip(m-.45,0,1)*150)[...,None]*np.array([1,.95,.9],np.float32)
    for (n,r,vx,vy,a,b),p in zip(LY,P):
        L=np.zeros((H,W),np.float32)
        for x,y,k,q in p: cv2.circle(L,(int((x+vx*k*f+14*np.sin(t*1.7+q))%(W+200)-100),int((y+vy*k*f)%(H+60)-30)),max(1,int(round(r*k))),a,-1,cv2.LINE_AA)
        F+=cv2.GaussianBlur(L,(0,0),b)[...,None]*235
    cv2.imwrite(f'{O}{f+1:04d}.jpg',np.clip(F,0,255).astype(np.uint8),[1,92])
