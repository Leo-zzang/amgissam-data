import sys; sys.path.insert(0,'/home/claude/w1/m2')
from figlib import *
from figs import v
import math
def X(p,q,t=None):  # 교점
    (x1,y1),(x2,y2)=p;(x3,y3),(x4,y4)=q
    d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4);t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d
    return (x1+t*(x2-x1),y1+t*(y2-y1))
def G(sol,P,poly=(),seg=(),dash=(),lab=None,par=(),ra=(),tick=(),shade=(),ang=(),dots=(),red=(),w=330,h=230,txt=(),names=None,circ=(),off=None):
    lab=lab or {};off=off or {}
    f=F(w,h,sol);f.center(*[P[k] for k in P if not k.startswith('_')])
    for i,s in enumerate(shade):
        if sol: f.shade([P[c] for c in s],[R,B,'#2a9d4b'][i%3],.16)
    for s in poly: f.poly([P[c] for c in s])
    for s in seg: f.L(P[s[0]],P[s[1]],c=R if (sol and s in red) else K,w=2.4 if (sol and s in red) else 1.7)
    for s in dash: f.L(P[s[0]],P[s[1]],dash=True,c=R if (sol and s in red) else K)
    for c,r in circ: f.circ(P[c],r)
    for s in par: f.par(P[s[0]],P[s[1]])
    for s,n in tick: f.tick(P[s[0]],P[s[1]],n)
    for q,a,b in ra: f.ra(P[q],P[a],P[b])
    for q,a,b,t in ang:
        u=lambda p:((p[0]-P[q][0])/math.hypot(p[0]-P[q][0],p[1]-P[q][1]),(p[1]-P[q][1])/math.hypot(p[0]-P[q][0],p[1]-P[q][1]))
        u1,u2=u(P[a]),u(P[b]);m=(u1[0]+u2[0],u1[1]+u2[1]);n=math.hypot(*m) or 1
        f.T((P[q][0]+m[0]/n*24,P[q][1]+m[1]/n*24),v(t,sol) if not isinstance(t,tuple) else (t[1] if sol else t[0]),size=12,c=(R if sol and isinstance(t,tuple) else K))
    for k in (names if names is not None else [k for k in P if not k.startswith('_')]):
        f.dot(P[k]) if k in dots else None
        f.pt(P[k],k,off.get(k))
    for s,t in lab.items():
        a,b=P[s[0]],P[s[1]]; f.lab(a,b,v(t,sol))
    for p,t,c in txt: f.T(p,t,c=c,size=13,bold=True)
    return f.out()
def two(sol,kind,a,b,la='',lb='',ta='',tb=''):
    """닮은 두 도형 나란히: kind=tri/circ/cone/cyl/sph/cube/sq/rect"""
    f=F(330,200,sol);s1,s2=a/max(a,b),b/max(a,b);bx=[(85,s1),(240,s2)]
    for (cx,s),lt,tt in zip(bx,(la,lb),(ta,tb)):
        H=130*s;W=110*s;by=170
        if kind=='tri': f.poly([P(cx,by-H),P(cx-W/2,by),P(cx+W/2,by)]);f.T((cx,by+15),lt,size=13)
        if kind=='sq': f.poly([P(cx-W/2,by-W),P(cx+W/2,by-W),P(cx+W/2,by),P(cx-W/2,by)]);f.T((cx,by+15),lt,size=13)
        if kind=='rect': f.poly([P(cx-W/2,by-W*.7),P(cx+W/2,by-W*.7),P(cx+W/2,by),P(cx-W/2,by)]);f.T((cx,by+15),lt,size=13)
        if kind=='circ': f.circ(P(cx,by-W/2),W/2);f.dot(P(cx,by-W/2));f.L(P(cx,by-W/2),P(cx+W/2,by-W/2));f.T((cx+W/4,by-W/2-9),lt,size=13)
        if kind=='sph': f.circ(P(cx,by-W/2),W/2);f.ell(P(cx,by-W/2),W/2,W/8,dash=True);f.T((cx,by+15),lt,size=13)
        if kind=='cone': f.L(P(cx,by-H),P(cx-W/2,by));f.L(P(cx,by-H),P(cx+W/2,by));f.ell(P(cx,by),W/2,W/8);f.T((cx,by+18),lt,size=13)
        if kind=='cyl': f.ell(P(cx,by-H*.8),W/2,W/8);f.ell(P(cx,by),W/2,W/8);f.L(P(cx-W/2,by-H*.8),P(cx-W/2,by));f.L(P(cx+W/2,by-H*.8),P(cx+W/2,by));f.T((cx,by+18),lt,size=13)
        if kind=='cube':
            d=W*.35;f.poly([P(cx-W/2,by-W),P(cx+W/2-d,by-W),P(cx+W/2-d,by),P(cx-W/2,by)]);f.poly([P(cx-W/2,by-W),P(cx-W/2+d,by-W-d),P(cx+W/2,by-W-d),P(cx+W/2-d,by-W)]);f.poly([P(cx+W/2-d,by-W),P(cx+W/2,by-W-d),P(cx+W/2,by-d),P(cx+W/2-d,by)]);f.T((cx,by+15),lt,size=13)
        if kind=='prism':
            d=W*.3;f.poly([P(cx-W/2,by),P(cx+W/2-d,by),P(cx-W/2+W*.3,by-H*.35)]);f.L(P(cx-W/2,by),P(cx-W/2+d*.6,by-H));f.L(P(cx+W/2-d,by),P(cx+W/2,by-H));f.L(P(cx-W/2+W*.3,by-H*.35),P(cx-W/2+W*.3+d*.5,by-H*1.3+H*.3))
            f.T((cx,by+15),lt,size=13)
        if tt: f.T((cx,30),tt,c=B,size=14,bold=True)
    return f.out()
def grid_xy(sol,pts,segs=(),polys=(),rng=(-2,8,-2,10),u=None):
    xa,xb,ya,yb=rng;W,H=300,215;k=min((W-30)/(xb-xa),(H-25)/(yb-ya));ox=20-xa*k;oy=H-15+ya*k
    f=F(W+20,H+10,sol);m=lambda x,y:P(ox+x*k,oy-y*k)
    for x in range(xa,xb+1): f.L(m(x,ya),m(x,yb),c='#ddd',w=.8)
    for y in range(ya,yb+1): f.L(m(xa,y),m(xb,y),c='#ddd',w=.8)
    f.L(m(xa,0),m(xb,0),w=1.3);f.L(m(0,ya),m(0,yb),w=1.3);f.T(m(xb,0)[0:1]+(m(xb,0)[1]+12,),'x',it=True,size=13);f.T((m(0,yb)[0]+10,m(0,yb)[1]),'y',it=True,size=13);f.T((m(0,0)[0]-9,m(0,0)[1]+11),'O',it=True,size=12)
    for p in polys: f.poly([m(*pts[c]) for c in p])
    for s in segs: f.L(m(*pts[s[0]]),m(*pts[s[1]]),c=R if sol else K,w=2)
    for n,(x,y) in pts.items(): f.dot(m(x,y));f.T((m(x,y)[0]+8,m(x,y)[1]-10),f'{n}({x}, {y})',size=12,anchor='start')
    if sol and segs:
        for s in segs:
            a,b=pts[s[0]],pts[s[1]];c=(b[0],a[1]);f.L(m(*a),m(*c),c=B,dash=True);f.L(m(*c),m(*b),c=B,dash=True)
            f.T(((m(*a)[0]+m(*c)[0])/2,m(*a)[1]+13),str(abs(b[0]-a[0])),c=B,size=13,bold=True);f.T((m(*c)[0]+12,(m(*c)[1]+m(*b)[1])/2),str(abs(b[1]-a[1])),c=B,size=13,bold=True)
    return f.out()
