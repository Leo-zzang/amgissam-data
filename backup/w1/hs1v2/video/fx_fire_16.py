# 16곡 32장면(영조가 모진 형벌 도구를 태움)을 그림 한 장에서 움직이는 장면으로: 횃불 일렁임, 사람들 걷는 흔들림, 연기, 불티, 다가가는 카메라. python3 fx_fire_16.py 0~3 → clip16/32/NNNN.jpg (24fps)
import cv2,numpy as np,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));O='clip16/32/';os.makedirs(O,exist_ok=True)
W,H,N=1920,1080,150;rng=np.random.default_rng(3)
im=cv2.resize(cv2.imread('img16/32_1.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
R=im[...,2].astype(np.float32)-im[...,0]
bx=np.zeros((H,W),np.float32);bx[int(H*.28):int(H*.78),int(W*.27):int(W*.5)]=1;bx=cv2.GaussianBlur(bx,(0,0),25)
fire=bx*np.clip(cv2.GaussianBlur(((hsv[...,2]>200)&(R>70)).astype(np.float32),(0,0),7)*1.7,0,1)
men=0*cv2.GaussianBlur((yy>H*.62).astype(np.float32),(0,0),30)*(1-fire)
glow=cv2.GaussianBlur(fire,(0,0),60)[...,None]
s=[cv2.GaussianBlur(rng.random((H//4+1,W//4+400)).astype(np.float32),(0,0),k) for k in(28,14)]
s=[(q-q.min())/(q.max()-q.min()) for q in s]
sp=[(rng.normal(.4*W,.13*W),rng.uniform(0,H),rng.uniform(3,9),rng.uniform(-2,3),rng.uniform(1,3),rng.uniform(0,6)) for _ in range(150)]
for f in range(int(sys.argv[1]),N,4):
    t=f/24;ph=cv2.GaussianBlur(np.floor(xx/95)*2.1,(0,0),14)
    fx=5*np.sin(yy/21+t*9+xx/60)+3*np.sin(yy/9+t*15);fy=13*np.sin(xx/33+t*11+yy/40)*.5+6*np.sin(xx/14-t*13)
    z=1+.15*f/N;cx,cy=W*.4,H*.55
    X=(xx-cx)/z+cx+fire*fx+men*2.6*np.sin(t*4.2+ph);Y=(yy-cy)/z+cy+fire*fy+men*4.5*np.sin(t*8.4+ph)
    F=cv2.remap(im,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    F*=1+glow*(.10*np.sin(t*12)+.07*np.sin(t*21+1))
    sm=np.zeros((H,W),np.float32)
    for q,v in((s[0],1.6),(s[1],2.6)): sm+=cv2.resize(q[:,int(v*f)%380:][:,:W//4],(W,H))
    sm=np.clip(sm/2-.5,0,1)*1.1*np.clip(1-abs(yy/H-.42)*2.6,0,1);F+=sm[...,None]*np.array([40,70,120],np.float32)
    L=np.zeros((H,W,3),np.uint8)
    for x,y,v,d,r,p in sp:
        cv2.circle(L,(int((x+d*f+16*np.sin(t*2+p))%W),int((y-v*f)%(H+40)-20)),int(round(r)),(60,150,255) if p<3 else (90,200,255),-1,cv2.LINE_AA)
    F=cv2.add(np.clip(F,0,255).astype(np.uint8),L);F=cv2.add(F,cv2.GaussianBlur(L,(0,0),7))
    cv2.imwrite(f'{O}{f+1:04d}.jpg',F,[1,92])
