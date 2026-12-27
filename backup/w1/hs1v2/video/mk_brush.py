# 진짜 붓으로 한 번 그은 빨간 붓칠(12-27 형님: 더 붓으로 한 것 같은 모습). 붓털 하나하나를 그려 굵기·농도·마른 끝 갈라짐·비침을 만든다.
# python3 mk_brush.py 출력.png [씨앗]
import sys,numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter,gaussian_filter1d
r=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 7)
W,H=1500,330;x=np.arange(W)
def ns(n,s,a=1): v=gaussian_filter1d(r.standard_normal(n+int(s*8)),s)[int(s*4):int(s*4)+n];return v/ (v.std()+1e-9)*a
A=np.zeros((H,W));S=np.zeros((H,W));Y=np.arange(H)[:,None]
cy=H/2+ -10*np.sin(np.linspace(0,np.pi,W))+ns(W,260,4)          # 살짝 휜 한 획
half=(118+ns(W,170,7))*np.clip(.80+.20*np.minimum(1,x/170),0,1)*(1-.10*np.clip((x-1150)/350,0,1))  # 누르는 힘에 따라 굵기 변화
N=230
clump=ns(N,3.2,1);wet=ns(N,9,1)                                   # 붓털 뭉치
for i in range(N):
    u=(i+r.uniform(-.4,.4))/(N-1)*2-1
    e=abs(u)
    s0=52+70*(1-np.sqrt(max(0,1-u*u*.92)))+abs(r.normal(0,7))+10*max(0,clump[i])
    dry=.55*e**2+.30*max(0,clump[i])+r.uniform(0,.22)             # 마른 정도
    e0=1440-430*dry*r.uniform(.45,1)-60*e
    y=cy+half*u+ns(W,120,1.6)
    th=1.5+1.1*r.random()
    ink=1.02-(x/W)**2.3*(.35+1.5*dry)+ns(W,16,.13)+ns(W,70,.15)+.10*wet[i]  # 갈수록 먹이 마름
    ink=np.where(x<s0,0,ink)*np.clip((x-s0)/7,0,1)*np.clip((e0-x)/r.uniform(10,55),0,1)
    ink=np.clip((ink-.30)*3.2,0,1)
    d=np.exp(-((Y-y[None,:])/th)**2)
    A=np.maximum(A,d*ink[None,:]);S+=d*ink[None,:]*(.5+.5*r.random())
A=np.clip(A*1.12,0,1)
# 종이 결: 마른 쪽에서만 점점이 비침
g=gaussian_filter(r.standard_normal((H,W)),(.8,2.2));g/=g.std();t=np.clip((x/W-.45)/.55,0,1)[None,:]
A*=1-np.clip((g-1.35+0*t)*1.4,0,1)*(.10+.75*t)
# 튄 물감 방울
for _ in range(5):
    px,py,q=r.uniform(1150,1480),H/2+r.normal(0,95),r.uniform(1,2.6)
    A=np.maximum(A,np.clip(q+.6-np.hypot((x[None,:]-px)/1.5,Y-py),0,1))
S=gaussian_filter(S,(.8,5));S/=np.percentile(S,97)+1e-9;b=gaussian_filter(r.standard_normal((H,W)),(26,90));b/=b.std();L=np.clip(.86+.13*S+.075*b+gaussian_filter(r.standard_normal((H,W)),(1.6,70))*1.3,.6,1.1)  # 먹이 번진 얼룩+약한 결
edge=np.clip(np.abs(Y-cy[None,:])/half[None,:],0,1)**6;L*=1-.16*edge  # 가장자리에 물감이 고여 진함
A=gaussian_filter(A,(.9,1.3));A=np.clip(A*1.08,0,1)*(.93+.03*np.clip(b,-2,2))
C=np.stack([np.clip(172*L,0,255),np.clip(16*L,0,255),np.clip(24*L,0,255),A*255],-1).astype('uint8')
Image.fromarray(C).save(sys.argv[1])
