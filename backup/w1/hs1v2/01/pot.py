# 06 장면: MJ 그림(06b_0)의 항아리 자리에 실제 빗살무늬 토기 사진(국립중앙박물관, 공공누리 1유형)을 합성해 모양을 정확히 맞춤
import cv2,numpy as np
im=cv2.imread('/tmp/w/mj/06b_0.png');H,W=im.shape[:2];s=W/800
# 1) 배경: 오른쪽 빈 배경(710~798)을 거울처럼 이어 붙여 항아리 자리를 메움
x0,x1=int(270*s),int(712*s);src=im[:,int(712*s):W-2]
w=src.shape[1];t=[]
while sum(a.shape[1] for a in t)<x1-x0: t.append(src[:,::-1] if len(t)%2==0 else src)
fill=np.hstack(t[::-1])[:,-(x1-x0):]
bg=im.copy();bg[:,x0:x1]=fill
# 하늘은 줄마다 좌우 색을 이어 매끈하게
L=cv2.GaussianBlur(im,(0,0),6).astype(float);yy0=int(236*s)
l=L[:yy0,int(338*s)];r=L[:yy0,int(740*s)];l[int(130*s):]=l[int(125*s):int(130*s)].mean(0)+(r[int(130*s):]-r[int(125*s):int(130*s)].mean(0))
tx=np.linspace(0,1,int(712*s)-int(330*s))[None,:,None];sky=l[:,None]*(1-tx)+r[:,None]*tx+np.random.default_rng(1).normal(0,1.2,(yy0,tx.shape[1],1))
f=np.clip((yy0-np.arange(yy0))/40.,0,1)[:,None,None]
xa,xb=int(330*s),int(712*s);bg[:yy0,xa:xb]=np.clip(sky*f+bg[:yy0,xa:xb]*(1-f),0,255).astype(np.uint8)
# 2) 원래 항아리 두 개의 마스크(타원 + 목)
m=np.zeros((H,W),np.uint8);p=lambda x,y:(int(x*s),int(y*s))
cv2.ellipse(m,p(422,287),p(141,136),0,0,360,255,-1);cv2.rectangle(m,p(350,130),p(494,190),255,-1)
cv2.ellipse(m,p(622,292),p(90,88),0,0,360,255,-1);cv2.rectangle(m,p(534,205),p(660,250),255,-1);cv2.rectangle(m,p(520,340),p(800,384),255,-1);cv2.rectangle(m,p(330,395),p(520,424),255,-1)
hand=np.zeros_like(m);cv2.fillPoly(hand,[np.array([p(200,235),p(262,228),p(296,226),p(300,240),p(314,246),p(313,272),p(302,288),p(262,284),p(200,275)])],255)
arm=np.zeros_like(m);cv2.fillPoly(arm,[np.array([p(200,90),p(300,120),p(314,180),p(306,214),p(296,228),p(200,235)])],255)
m=cv2.dilate(m,np.ones((9,9)));m[(hand>0)|(arm>0)]=0
a=cv2.GaussianBlur(m,(0,0),5)[...,None]/255.
out=(im*(1-a)+bg*a)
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
out=put(out,628,254,205,2.2,.95)
out=put(out,418,186,352)
A=cv2.GaussianBlur(hand,(0,0),1.5)[...,None]/255.;out=out*(1-A)+im*A
cv2.imwrite('/tmp/w/mj/06r_0.png',np.clip(out,0,255).astype(np.uint8))
