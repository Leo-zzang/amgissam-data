# 06 장면(2차): 강가에서 도토리를 담는 그림(06e_0)의 항아리를 실제 빗살무늬 토기 사진(국립중앙박물관, 공공누리 1유형)으로 바꿈. 크기는 실제 높이 약 38cm에 맞춤
import cv2,numpy as np,sys
im=cv2.imread('/tmp/w/mj/06e_0.png');H,W=im.shape[:2];s=W/800
p=lambda x,y:(int(x*s),int(y*s))
# 색은 장면에 맞게 조금 차분하게
# 1) 원래 항아리 지우기: 위는 같은 높이의 물결(왼쪽 0~130), 아래는 자갈(700~800)을 옮겨 덮음
m=np.zeros((H,W),np.uint8)
cv2.ellipse(m,p(202,338),p(76,80),0,0,360,255,-1);cv2.rectangle(m,p(158,256),p(254,300),255,-1)
cv2.ellipse(m,p(326,358),p(46,52),0,0,360,255,-1);cv2.ellipse(m,p(269,398),p(46,50),0,0,360,255,-1)
cv2.rectangle(m,p(376,300),p(480,460),0,-1)
bg=im.copy();dx=int(262*s)
for x0,x1 in((126,256),(256,378)):
    w=int((x1-x0)*s);src=im[:int(392*s),2:2+w];bg[:int(392*s),int(x0*s):int(x0*s)+w]=src[:,::-1] if x0==126 else src
g0=im[int(392*s):,int(0*s):int(130*s)];w=g0.shape[1];x=int(120*s)
for t in range(2): 
    q=g0[:,::-1] if t==0 else g0
    e=min(x+w,int(380*s));bg[int(392*s):,x:e]=q[:,:e-x];x=e
m=cv2.dilate(m,np.ones((9,9)));m[H-14:]=0;ys_,xs_=np.where(m>0);cen=((int(xs_.min())+int(xs_.max()))//2,(int(ys_.min())+int(ys_.max()))//2)
mix=cv2.seamlessClone(bg,im,m,cen,cv2.NORMAL_CLONE);out=mix.astype(float)
# 3) 실제 토기 오려 내기
ph=cv2.imread('relics/06_comb.jpg');g=np.full(ph.shape[:2],cv2.GC_BGD,np.uint8)
lab=np.zeros(ph.shape[:2],np.uint8);hsv=cv2.cvtColor(ph,cv2.COLOR_BGR2HSV);lab[118:165,700:790]=((hsv[118:165,700:790,2]>170)&(hsv[118:165,700:790,1]<90))*255
ph=cv2.inpaint(ph,cv2.dilate(lab,np.ones((7,7))),5,cv2.INPAINT_TELEA)
h0,w0=ph.shape[:2];poly=np.array([[425,112],[855,112],[850,420],[790,560],[700,655],[640,660],[570,640],[480,540],[440,420]])
q=np.zeros_like(g);cv2.fillPoly(q,[poly],1);g[q>0]=cv2.GC_PR_FGD
inn=np.zeros_like(g);cv2.fillPoly(inn,[np.array([[460,150],[820,150],[800,400],[740,540],[650,620],[560,540],[480,400]])],1);g[inn>0]=cv2.GC_FGD
cv2.grabCut(ph,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
k=((g==1)|(g==3)).astype(np.uint8)*255;ys,xs=np.where(k>0);b=(xs.min(),ys.min(),xs.max(),ys.max());print(ph.shape,b)
# 테두리는 타원으로 반듯하게, 흰 가장자리는 깎고, 번호 지운 자리는 반대쪽 안벽을 뒤집어 채움
ell=np.zeros_like(k);cv2.ellipse(ell,(638,143),(209,20),0,0,360,255,-1);low=np.zeros_like(k);low[143:]=255
k=cv2.erode(cv2.bitwise_and(cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((15,15))),cv2.bitwise_or(ell,low)),np.ones((5,5)))
ys2,xs2=np.mgrid[0:h0,0:w0];pm=np.zeros((h0,w0),np.float32);cv2.ellipse(pm,(638,141),(196,16),0,0,360,1,-1);pm[:,:680]=0;pm=cv2.GaussianBlur(pm,(0,0),2)[...,None]
mir=cv2.warpAffine(ph,np.float32([[-1,0,1276],[0,1,0]]),(w0,h0));ph=(ph*(1-pm)+mir*pm).astype(np.uint8)
gy=ph.mean(2,keepdims=True);ph=(ph*.62+gy*.38*np.array([.92,1.0,1.08])).clip(0,255).astype(np.uint8)
pot=ph[b[1]:b[3],b[0]:b[2]].astype(float);k=k[b[1]:b[3],b[0]:b[2]]
def put(out,cx,top,height,blur=0,dark=1):
    r=height*s/pot.shape[0];P=cv2.resize(pot,None,fx=r,fy=r,interpolation=cv2.INTER_AREA if r<1 else cv2.INTER_CUBIC);K=cv2.resize(k,(P.shape[1],P.shape[0]))
    K=cv2.GaussianBlur(K,(0,0),1.2+blur)/255.
    if blur: P=cv2.GaussianBlur(P,(0,0),blur)
    n=P.shape[1];sh=np.linspace(.72,1.12,n)[None,:,None]
    P=np.clip((P-128)*.98+122,0,255)*sh*dark*np.array([.95,.97,1.0])
    x=int(cx*s-n/2);y=int(top*s);bury=int(P.shape[0]*.625)
    # 바닥은 모래에 묻음
    yy=np.arange(P.shape[0])[:,None];xx=np.arange(n)[None,:];line=bury+np.sin(xx/19.)*3+np.sin(xx/7.)*1.5
    K=K*np.clip((line-yy)/3+.5,0,1)
    P=P[:bury+8];K=K[:bury+8]
    # 그림자
    S=np.zeros((H,W),np.float32);cv2.ellipse(S,(int(cx*s-n*.12),y+bury),(int(n*.42),int(9*s)),0,0,360,.55,-1);S=cv2.GaussianBlur(S,(0,0),9)[...,None]
    out=out*(1-S)
    out[y:y+P.shape[0],x:x+n]=out[y:y+P.shape[0],x:x+n]*(1-K[...,None])+P*K[...,None]
    return out
out=put(out,312,312,132,.6,.92)
out=put(out,214,296,180,.3,1.0)
cv2.imwrite('/tmp/w/mj/06r_0.png',np.clip(out,0,255).astype(np.uint8))
