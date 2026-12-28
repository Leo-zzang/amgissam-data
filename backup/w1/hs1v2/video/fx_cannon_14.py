import cv2,numpy as np,sys
S='/home/user/amgissam-data/backup/w1/hs1v2/video/clip14/15/';O='/tmp/w/fx/';W,H=960,540
only=[int(a) for a in sys.argv[1:]];N=max(only)+1 if only else 160
fr=lambda i:cv2.imread(S+f'{i+1:04d}.jpg');rng=np.random.default_rng(5)
g0=cv2.cvtColor(cv2.resize(fr(0),(W,H)),cv2.COLOR_BGR2GRAY);hd=g0[132:235,300:395];hu=g0[300:375,420:660]
def tr(g,t,x,y):
    x0=max(0,x-60);y0=max(0,y-50);r=cv2.matchTemplate(g[y0:y0+t.shape[0]+100,x0:x0+t.shape[1]+120],t,cv2.TM_CCOEFF_NORMED);p=cv2.minMaxLoc(r)[3];return x0+p[0]-x,y0+p[1]-y
def fbm(n,o0=4):
    a=np.zeros((n,n),np.float32);k=1
    for o in range(6):
        s=o0*2**o
        if s>n: break
        a+=k*cv2.resize(rng.standard_normal((s,s)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC);k*=.62
    return a/a.std()
yy,xx=np.mgrid[-1:1:128j,-1:1:128j];rr=np.sqrt(xx*xx+yy*yy)
FT=[np.clip((1-rr*1.05)*1.3+.33*fbm(128),0,1).astype(np.float32)*np.clip((1-rr)*3,0,1).astype(np.float32) for _ in range(14)]   # 불 조각
ST=[np.clip((1-rr*1.1)*1.5+.28*fbm(128,3),0,1).astype(np.float32)*np.clip((1-rr)*3,0,1).astype(np.float32) for _ in range(14)]  # 연기 조각
LT=[np.clip(.80+.55*cv2.GaussianBlur(q-np.roll(q,(9,-7),(0,1)),(0,0),2.2)-.16*yy,.5,1.05).astype(np.float32)*q for q in ST]
MB=[]
CN=[(t,(300,181),(-1,-.03)) for t in(.38,1.33,2.33,3.28,4.40,5.36)]
F=[];K=[];done=set();sub=2;dt=1/24/sub
def spr(buf,tx,x,y,r,a,rot):
    n=max(3,int(r*2));s=tx
    if rot: s=np.rot90(tx,rot)
    s=cv2.resize(s,(n,n),interpolation=cv2.INTER_AREA if n<128 else cv2.INTER_LINEAR);x0,y0=int(x-r),int(y-r);X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W,x0+n),min(H,y0+n)
    if X1>X0 and Y1>Y0: buf[Y0:Y1,X0:X1]+=s[Y0-y0:Y1-y0,X0-x0:X1-x0]*a
for i in range(N):
    f=fr(i);g=cv2.cvtColor(cv2.resize(f,(W,H)),cv2.COLOR_BGR2GRAY);a=tr(g,hd,300,132);b=tr(g,hu,420,300);pos=[];fl=0
    for q in range(sub):
        t=(i+q/sub)/24
        for s,d in MB:
            if s<=t<s+d:
                e=min(1,(t-s)/.08)*min(1,(s+d-t)/.18);fl=max(fl,e)
                for _ in range(int(34*e)+4):
                    an=np.pi-.03+rng.normal(0,.085)+.05*np.sin(t*23);sp=(980+rng.normal(0,170))*(.55+.45*e)
                    F.append([314+a[0]+rng.normal(0,3),180+a[1]+rng.normal(0,4),np.cos(an)*sp,np.sin(an)*sp,0,rng.uniform(.28,.56),rng.uniform(.75,1.2),rng.integers(14),rng.integers(4)])
                if rng.random()<.7: K.append([250+a[0]-rng.uniform(0,130),170+a[1]+rng.normal(0,14),-170+rng.normal(0,40),-45+rng.normal(0,20),0,rng.uniform(1.2,2.),rng.uniform(15,24),rng.integers(14),rng.integers(4),.42])
        for j,(s,p,d) in enumerate(CN):
            x,y=p[0]+a[0],p[1]+a[1]
            if t>=s and j not in done:
                done.add(j)
                for _ in range(95):
                    sp=rng.beta(1.1,1.5)*1150;an=np.pi+.03+rng.normal(0,.13+.12*(1-sp/900));K.append([x,y,np.cos(an)*sp,np.sin(an)*sp,0,rng.uniform(1.3,2.9),rng.uniform(13,26),rng.integers(14),rng.integers(4),.8])
                for _ in range(110):
                    sp=rng.uniform(80,1500);an=np.pi+.03+rng.normal(0,.12);F.append([x+4,y,np.cos(an)*sp,np.sin(an)*sp,0,rng.uniform(.10,.36),rng.uniform(.9,1.45),rng.integers(14),rng.integers(4)])
            if s<=t<s+.14: pos.append((x,y,1-(t-s)/.14))
        for p in F:
            p[0]+=p[2]*dt;p[1]+=p[3]*dt;k=np.exp(-3.1*dt);p[2]*=k;p[3]=p[3]*k-(150*p[4]/p[5]*dt*4);p[2]+=rng.normal(0,22);p[3]+=rng.normal(0,22);p[4]+=dt
        for p in K:
            p[0]+=p[2]*dt;p[1]+=p[3]*dt;k=np.exp(-3.4*dt);p[2]=p[2]*k-22*dt*3;p[3]=p[3]*k-14*dt*3;p[4]+=dt
        F=[p for p in F if p[4]<p[5]];K=[p for p in K if p[4]<p[5]]
    if only and i not in only: continue
    D=np.zeros((H,W),np.float32);M=np.zeros((H,W),np.float32);Lm=M.copy()
    for p in F:
        z=p[4]/p[5];r=(4.5+34*z**.8)*p[6]
        spr(D,FT[p[7]],p[0],p[1],r,(1-z)**1.25*min(1,.42*14/r+.10)*1.0,p[8])
    for p in K:
        z=p[4]/p[5];r=p[6]*(.7+2.6*(1-np.exp(-2.6*p[4])));w_=(1-z)**1.4*min(1,p[4]/.05)*p[9]*.5;spr(M,ST[p[7]],p[0],p[1],r,w_,0);spr(Lm,LT[p[7]],p[0],p[1],r,w_,0)
    big=lambda z:cv2.resize(z,(1920,1080),interpolation=cv2.INTER_CUBIC)
    im=f.astype(np.float32)/255;m=np.maximum(0,big(M));al=(1-np.exp(-m*1.5))*.93
    lit=np.clip(big(Lm)/(m+.03),.5,1.05)[...,None]*np.array([.90,.95,.99],np.float32)
    h=1-np.exp(-np.maximum(0,D)*.42);gl=cv2.resize(cv2.GaussianBlur(h,(0,0),30),(1920,1080))[...,None];h=np.clip(big(h),0,1)
    lit=lit+gl*np.array([.08,.38,.8],np.float32)
    im=im*(1-al[...,None])+lit*al[...,None];im=im+gl*np.array([.10,.45,1.],np.float32)*(.18+im)*1.15
    r=np.clip(h*2.6,0,1.15);gg=np.clip((h-.10)*1.2,0,1.0);bb=np.clip((h-.62)*1.5,0,.7)
    gg=np.maximum(gg,r*.5);fa=np.clip(h*2.4,0,1)[...,None];im=im*(1-fa*.88)+np.stack([bb,gg,r],-1)
    tn=i/24
    for s_,p_,d_ in CN:
        z=tn-s_
        if .015<z<.30:   # 날아가는 포탄(움직임 번짐)
            x0=(p_[0]+a[0])*2-2700*z;y0=(p_[1]+a[1])*2-60*z+260*z*z;c=np.zeros((1080,1920),np.float32);cv2.line(c,(int(x0),int(y0)),(int(x0+22),int(y0+1)),1.,13,cv2.LINE_AA);c=cv2.GaussianBlur(c,(0,0),sigmaX=11,sigmaY=2.2)[...,None]*.95;im=im*(1-c)+np.array([.10,.10,.11],np.float32)*c
    for px,py,k in pos[-1:]:
        d2=(np.arange(1920)[None]-px*2)**2+(np.arange(1080)[:,None]-py*2)**2;im+=(np.exp(-d2/700)*k*.7+np.exp(-d2/14000)*k*.22)[...,None].astype(np.float32)*np.array([.45,.8,1.],np.float32)
    cv2.imwrite(O+f'{i+1:04d}.jpg',np.clip(im*255,0,255).astype(np.uint8),[1,93])
