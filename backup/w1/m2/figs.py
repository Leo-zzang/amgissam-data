# 중2 수학 문제 그림 — 문제 그림(q)과 해설 그림(s: 보조선·닮은 삼각형 색칠·답 빨간색)
from figlib import *
import math

def v(x,sol):
    """('x','9') → 문제엔 x, 해설엔 빨간 9"""
    if isinstance(x,tuple): return ('='+x[1]) if sol else x[0]
    return x

# ---------- 기본 삼각형 + 평행선 DE ----------
def triDE(sol,t=.5,tE=None,par=True,AD=None,DB=None,AE=None,EC=None,DE=None,BC=None,AB=None,AC=None,steps=(),shade=True,sh=None):
    f=F(330,235,sol);A,Bp,C=P(165,22),P(40,198),P(300,198);f.center(A,Bp,C)
    D=lerp(A,Bp,t);E=lerp(A,C,tE if tE is not None else t)
    if sol and shade: f.shade([A,D,E],R,.16);f.shade([D,Bp,C,E],B,.07)
    f.poly([A,Bp,C]);f.L(D,E)
    if par: f.par(D,E,at=.78);f.par(Bp,C,at=.78)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n)
    f.pt(D,'D',(-13,-2));f.pt(E,'E',(13,-2))
    c=f.cx
    f.lab(A,D,v(AD,sol));f.lab(D,Bp,v(DB,sol));f.lab(A,E,v(AE,sol));f.lab(E,C,v(EC,sol))
    f.lab(D,E,v(DE,sol),ref=(165,300),off=11);f.lab(Bp,C,v(BC,sol),ref=A)
    if AB is not None: f.dim(A,Bp,v(AB,sol),off=30)
    if AC is not None: f.dim(A,C,v(AC,sol),off=30)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def ext(sol,r=1/3,AD=None,AB=None,BC=None,DE=None,AE=None,AC=None,steps=()):
    f=F(330,245,sol);A=P(165,92);Bp,C=P(80,222),P(270,222);r=max(r,.5)
    D=(A[0]+(A[0]-Bp[0])*r,A[1]+(A[1]-Bp[1])*r);E=(A[0]+(A[0]-C[0])*r,A[1]+(A[1]-C[1])*r);f.center(A,Bp,C,D,E)
    if sol: f.shade([A,D,E],R,.16);f.shade([A,Bp,C],B,.08)
    f.poly([A,Bp,C]);f.L(D,E);f.L(A,D);f.L(A,E);f.par(E,D);f.par(Bp,C)
    f.pt(A,'A',(16,2));f.pt(Bp,'B');f.pt(C,'C');f.pt(D,'D',(13,-6));f.pt(E,'E',(-13,-6))
    sc=((A[0]+D[0]+E[0])/3,(A[1]+D[1]+E[1])/3);bc=((A[0]+Bp[0]+C[0])/3,(A[1]+Bp[1]+C[1])/3)
    f.lab(A,D,v(AD,sol),ref=sc);f.lab(A,Bp,v(AB,sol),ref=bc);f.lab(Bp,C,v(BC,sol),ref=A);f.lab(D,E,v(DE,sol),ref=A)
    f.lab(A,E,v(AE,sol),ref=sc);f.lab(A,C,v(AC,sol),ref=bc)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def par3(sol,a,b,c,d,steps=()):
    f=F(330,215,sol);ys=[30,92,190]
    for y in ys: f.L(P(15,y),P(315,y))
    for y,n in zip(ys,'lmn'): f.T((322,y),n,it=True,size=14)
    p=[P(70,ys[0]),P(95,ys[1]),P(135,ys[2])];q=[P(250,ys[0]),P(225,ys[1]),P(185,ys[2])]
    f.L(P(62,8),P(142,212));f.L(P(258,8),P(178,212))
    for x in p+q: f.dot(x)
    f.lab(p[0],p[1],v(a,sol),ref=(400,100));f.lab(p[1],p[2],v(b,sol),ref=(400,100))
    f.lab(q[0],q[1],v(c,sol),ref=(0,100));f.lab(q[1],q[2],v(d,sol),ref=(0,100))
    if sol and steps: f.note(steps,y=120,x=165,anchor='middle')
    return f.out()

def trap(sol,AD,BC,m,n,EF,lab_m=None,lab_n=None,steps=(),AE=None,ad_lab=None,bc_lab=None,ef_lab=None):
    f=F(340,235,sol);top=60+200*0;wB=280;wA=wB*AD/BC
    Bp,C=P(30,200),P(310,200);A,D=P(170-wA/2,40),P(170+wA/2,40);f.center(A,Bp,C,D)
    t=m/(m+n);E=lerp(A,Bp,t);Fp=lerp(D,C,t)
    if sol:
        G=lerp(A,C,t);f.L(A,C,c=R,dash=True);f.L(E,G,c=R,w=2.6);f.L(G,Fp,c=B,w=2.6);f.pt(G,'G',(0,-12),c=R)
        f.lab(E,G,fs(BC*t),c=R,ref=(170,0),off=12);f.lab(G,Fp,fs(AD*(1-t)),c=B,ref=(170,0),off=12)
    f.poly([A,Bp,C,D]);f.L(E,Fp,dash=False);f.par(A,D);f.par(Bp,C);f.par(E,Fp)
    for p,nm in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,nm)
    f.pt(E,'E',(-13,0));f.pt(Fp,'F',(13,0))
    f.lab(A,D,v(ad_lab,sol) if ad_lab else str(fmt(AD)),ref=(170,200));f.lab(Bp,C,v(bc_lab,sol) if bc_lab else str(fmt(BC)),ref=(170,0),off=22 if sol else 13)
    if lab_m is not None: f.lab(A,E,lab_m);f.lab(E,Bp,lab_n)
    if not sol: f.lab(E,Fp,ef_lab or 'x',ref=(170,0),off=11)
    elif ef_lab: f.lab(E,Fp,ef_lab,ref=(170,300),off=11)
    if sol and steps: f.note(steps,y=222,x=170,anchor='middle')
    return f.out()

def fs(x):
    from fractions import Fraction
    if abs(x-round(x))<1e-9: return '='+str(int(round(x)))
    fr=Fraction(x).limit_denominator(12); return f'={fr.numerator}/{fr.denominator}'
def fmt(x):
    x=round(x,4);return int(x) if x==int(x) else x

def midT(sol,BC=None,MN=None,AN=None,AC=None,AM_tick=True,AN_tick=True,steps=(),par=True):
    f=F(330,235,sol);A,Bp,C=P(150,22),P(40,198),P(300,198);f.center(A,Bp,C)
    M,N=mid(A,Bp),mid(A,C)
    if sol: f.shade([A,M,N],R,.15)
    f.poly([A,Bp,C]);f.L(M,N)
    if AM_tick: f.tick(A,M);f.tick(M,Bp)
    if AN_tick: f.tick(A,N,2);f.tick(N,C,2)
    if par: f.par(M,N,at=.78);f.par(Bp,C,at=.78)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n)
    f.pt(M,'M',(-14,0));f.pt(N,'N',(14,0))
    f.lab(Bp,C,v(BC,sol),ref=A);f.lab(M,N,v(MN,sol),ref=(150,300),off=11);f.lab(A,N,v(AN,sol));f.dim(A,C,v(AC,sol),off=30)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def midTri(sol,a,b,c,inner=('','',''),steps=(),right=False):
    f=F(330,235,sol)
    if right: A,Bp,C=P(60,25),P(60,198),P(290,198)
    else: A,Bp,C=P(140,22),P(40,198),P(300,198)
    f.center(A,Bp,C);L_,M_,N_=mid(Bp,C),mid(C,A),mid(A,Bp)
    if sol: f.shade([L_,M_,N_],R,.18)
    f.poly([A,Bp,C]);f.poly([L_,M_,N_],stroke=R if sol else K)
    if right: f.ra(Bp,A,C)
    f.tick(A,N_);f.tick(N_,Bp);f.tick(Bp,L_,2);f.tick(L_,C,2);f.tick(C,M_,3);f.tick(M_,A,3)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n)
    f.lab(A,Bp,a,off=28);f.lab(Bp,C,b,off=24);f.lab(C,A,c,off=28)
    if sol:
        f.lab(M_,N_,'='+inner[1],ref=(170,400) if not right else (400,300),c=R,off=10);f.lab(N_,L_,'='+inner[2],ref=(400,0),c=R,off=10);f.lab(L_,M_,'='+inner[0],ref=(0,0),c=R,off=10)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def midQuad(sol,d1,d2,steps=()):
    f=F(330,225,sol);A,Bp,C,D=P(110,25),P(25,150),P(205,205),P(305,70);f.center(A,Bp,C,D)
    Pm,Q,Rm,S=mid(A,Bp),mid(Bp,C),mid(C,D),mid(D,A)
    f.poly([A,Bp,C,D]);f.L(A,C,dash=True,c=R if sol else K);f.L(Bp,D,dash=True,c=B if sol else K)
    f.poly([Pm,Q,Rm,S],stroke=K,w=2.2)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n)
    for p,n in((Pm,'P'),(Q,'Q'),(Rm,'R'),(S,'S')):f.dot(p);f.pt(p,n)
    f.T(lerp(A,C,.62),f'AC = {d1}',c=R if sol else K,size=13);f.T(lerp(Bp,D,.3),f'BD = {d2}',c=B if sol else K,size=13)
    if sol:
        f.T(mid(Pm,S),'',size=12)
        f.lab(Pm,S,fs(d2/2),c=B);f.lab(Q,Rm,fs(d2/2),c=B);f.lab(Pm,Q,fs(d1/2),c=R);f.lab(S,Rm,fs(d1/2),c=R)
    if sol and steps: f.note(steps,y=212,x=8)
    return f.out()

def cen(sol,med='A',all3=False,lab={},shade=None,shade2=None,steps=(),parG=False,sixth=False):
    f=F(330,235,sol);A,Bp,C=P(150,22),P(35,200),P(300,200);f.center(A,Bp,C)
    D,E,Fm=mid(Bp,C),mid(C,A),mid(A,Bp);G=((A[0]+Bp[0]+C[0])/3,(A[1]+Bp[1]+C[1])/3)
    pts={'A':A,'B':Bp,'C':C,'D':D,'E':E,'F':Fm,'G':G}
    if shade and (sol or shade[1]): f.shade([pts[k] for k in shade[0]],R if sol else B,.2)
    if shade2 and sol: f.shade([pts[k] for k in shade2],B,.15)
    f.poly([A,Bp,C])
    meds={'A':(A,D),'B':(Bp,E),'C':(C,Fm)}
    for k in (('A','B','C') if all3 else med):
        f.L(*meds[k])
    if sixth or all3:
        f.tick(Bp,D);f.tick(D,C);f.tick(C,E,2);f.tick(E,A,2);f.tick(A,Fm,3);f.tick(Fm,Bp,3)
    else:
        for k in med:
            a,b={'A':(Bp,C),'B':(C,A),'C':(A,Bp)}[k];m=mid(a,b);f.tick(a,m);f.tick(m,b)
    if 'GA' in lab or 'GB' in lab or 'GC' in lab: f.L(G,A);f.L(G,Bp);f.L(G,C)
    if parG:
        e2=lerp(A,Bp,2/3);f2=lerp(A,C,2/3);f.L(e2,f2,c=R if sol else K,w=2);f.par(e2,f2);f.par(Bp,C);f.pt(e2,'E',(-13,0));f.pt(f2,'F',(13,0))
        pts['E2'],pts['F2']=e2,f2
    for k in 'ABC':f.pt(pts[k],k)
    for k in (('D','E','F') if (all3 or sixth) else {'A':'D','B':'E','C':'F'}[med[0]] if med else ''):
        if k in pts and not (parG and k in 'EF' and not all3): f.dot(pts[k]);f.pt(pts[k],k)
    f.dot(G,R if sol else K,3);f.pt(G,'G',(13,-4),c=R if sol else K)
    for k,t in lab.items():
        if len(k)==2 and k[0] in pts and k[1] in pts: f.lab(pts[k[0]],pts[k[1]],v(t,sol),off=12)
        elif k=='EF': f.lab(pts['E2'],G,v(t,sol),ref=A,off=12)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def coord(sol,pts,polys=(),segs=(),rng=(-4,10,-2,8),u=None,steps=(),extra=None,dash=()):
    x0,x1,y0,y1=rng;W,H=330,240;uu=u or min((W-40)/(x1-x0),(H-40)/(y1-y0))
    ox=20-x0*uu;oy=H-20+y0*uu
    f=F(W,H,sol);M=lambda p:P(ox+p[0]*uu,oy-p[1]*uu)
    for x in range(x0,x1+1): f.L(M((x,y0)),M((x,y1)),c='#ddd',w=.8)
    for y in range(y0,y1+1): f.L(M((x0,y)),M((x1,y)),c='#ddd',w=.8)
    f.L(M((x0,0)),M((x1,0)),w=1.3);f.L(M((0,y0)),M((0,y1)),w=1.3);f.T(M((x1,0)),'x',it=True,size=13);f.T((M((0,y1))[0]+10,M((0,y1))[1]),'y',it=True,size=13)
    f.T((M((0,0))[0]-9,M((0,0))[1]+10),'O',it=True,size=13)
    for pl in polys: f.poly([M(pts[k]) for k in pl],fill=(R if sol else 'none'),op=.08 if sol else 1)
    for a,b in segs: f.L(M(pts[a]),M(pts[b]))
    for a,b in dash: f.L(M(pts[a]),M(pts[b]),c=R,dash=True)
    for k,p in pts.items():
        f.dot(M(p));f.T((M(p)[0]+4,M(p)[1]-12),f'{k}({fmt(p[0])}, {fmt(p[1])})' if k!='O' else '',size=12,anchor='start')
    if extra: extra(f,M)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def rt(sol,a,b,c,ratio=None,area=False,steps=(),names=('C','B','A')):
    """직각 C(왼쪽 아래), 밑변 a(C→B), 높이 b(C→A), 빗변 c"""
    f=F(330,225,sol);ra_=ratio or 1;w,h=(250,160) if ratio is None else (250,250*ratio)
    if h>175: w,h=w*175/h,175
    C=P(45,200);Bp=P(45+w,200);A=P(45,200-h);f.center(A,Bp,C)
    if sol and area: f.shade([A,Bp,C],R,.15)
    f.poly([A,Bp,C]);f.ra(C,A,Bp)
    f.pt(C,names[0]);f.pt(Bp,names[1]);f.pt(A,names[2])
    f.lab(C,Bp,v(a,sol));f.lab(C,A,v(b,sol));f.lab(A,Bp,v(c,sol))
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def rect(sol,w,h,d,sq=False,steps=()):
    f=F(330,215,sol);k=min(240/w,150/h);A,Bp,C,D=P(45,30),P(45,30+h*k),P(45+w*k,30+h*k),P(45+w*k,30);f.center(A,Bp,C,D)
    if sol: f.shade([A,Bp,C],R,.14)
    f.poly([A,Bp,C,D]);f.L(A,C,c=R if sol else K,w=2);f.ra(Bp,A,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n)
    f.lab(Bp,C,str(w));f.lab(A,Bp,str(h));f.lab(A,C,v(d,sol),ref=(400,0),off=12)
    if sol and steps: f.note(steps,y=200,x=322,anchor='end')
    return f.out()

def cuboid(sol,a,b,c,steps=()):
    f=F(330,235,sol);k=min(150/a,170/c,1e9);dx,dy=b*k*.45,-b*k*.35
    o=P(40,205);x=P(40+a*k,205);z=P(40,205-c*k)
    def S(p,q=(0,0)): return (p[0]+q[0],p[1]+q[1])
    pts=[o,x,S(x,(dx,dy)),S(o,(dx,dy)),z,S(z,(a*k,0)),S(z,(a*k+dx,dy)),S(z,(dx,dy))]
    for i,j in [(0,1),(1,5),(5,4),(4,0),(1,2),(2,6),(5,6),(4,7),(7,6)]: f.L(pts[i],pts[j])
    for i,j in [(0,3),(3,2),(3,7)]: f.L(pts[i],pts[j],dash=True,w=1.2)
    f.L(pts[0],pts[6],c=R,w=2.2)
    if sol: f.L(pts[0],pts[2],c=B,dash=True,w=1.8);f.T((pts[2][0]+40,pts[2][1]+4),'바닥 대각선 5',c=B,size=12,bold=True);f.T((pts[6][0]+30,lerp(pts[0],pts[6],.5)[1]),'13',c=R,size=16,bold=True)
    f.lab(o,x,str(a),ref=(150,0));f.lab(x,pts[2],str(b),ref=(0,0));f.lab(o,z,str(c),ref=(400,100))
    f.T((pts[6][0]+30,lerp(pts[0],pts[6],.5)[1]),'?' if not sol else '',c=B,size=16)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def ladder(sol,L_,d,steps=()):
    f=F(330,225,sol);k=min(36,170/math.sqrt(L_*L_-d*d));W=P(220,200);top=P(220,200-math.sqrt(L_*L_-d*d)*k);bot=P(220-d*k,200)
    f.L(P(220,20),P(220,205),w=3);f.L(P(40,200),P(300,200),w=2)
    if sol: f.shade([top,bot,W],R,.15)
    f.L(top,bot,w=3,c='#8a5a2b');f.ra(W,top,bot)
    f.lab(bot,W,f'{d} m',ref=(200,0));f.lab(top,bot,f'{L_} m',ref=(330,250));f.lab(W,top,v(('?',f'{fmt(math.sqrt(L_*L_-d*d))} m'),sol),ref=(0,250))
    f.T((260,40),'벽',size=13);f.T((80,212),'바닥',size=13)
    if sol and steps: f.note(steps,y=20,x=8)
    return f.out()

def eqtri(sol,a,steps=()):
    f=F(330,225,sol);A,Bp,C=P(165,25),P(55,200),P(275,200);H=mid(Bp,C);f.center(A,Bp,C)
    if sol: f.shade([A,Bp,H],R,.15)
    f.poly([A,Bp,C]);f.L(A,H,dash=True,c=R if sol else K);f.ra(H,A,C)
    f.pt(A,'A');f.pt(Bp,'B');f.pt(C,'C');f.pt(H,'H',(0,14))
    f.lab(A,Bp,str(a));f.lab(A,C,str(a));
    if sol: f.lab(Bp,H,fs(a/2),c=R,ref=A)
    f.T((A[0]+12,(A[1]+H[1])/2),'h' if not sol else '',c=B,it=True)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def squares(sol,s1,s2,s3,steps=()):
    f=F(330,330,sol);C=P(130,195);A=P(130,120);Bp=P(230,195)
    def sq(p,q,col='none'):
        dx,dy=q[0]-p[0],q[1]-p[1];r=(q[0]+dy,q[1]-dx);s=(p[0]+dy,p[1]-dx)
        return [p,q,r,s]
    s_a=sq(Bp,C);s_b=sq(C,A);s_c=sq(A,Bp)
    f.poly(s_a,fill=B if sol else 'none',op=.12);f.poly(s_b,fill=B if sol else 'none',op=.12);f.poly(s_c,fill=R if sol else 'none',op=.12)
    f.poly([A,Bp,C],w=2.2);f.ra(C,A,Bp)
    cen=lambda q:(sum(x for x,y in q)/4,sum(y for x,y in q)/4)
    f.T(cen(s_a),v(s1,sol) if not str(v(s1,sol)).startswith('=') else str(v(s1,sol))[1:],c=R if sol and isinstance(s1,tuple) else K,bold=True)
    f.T(cen(s_b),str(v(s2,sol)).lstrip('='),c=R if sol and isinstance(s2,tuple) else K,bold=True)
    f.T(cen(s_c),str(v(s3,sol)).lstrip('='),c=R if sol and isinstance(s3,tuple) else K,bold=True)
    
    return f.out()

def altitude(sol,AC,BC,steps=()):
    f=F(330,225,sol);C=P(110,40);k=1;A=P(30,200);Bp=P(300,200)
    # 직각 C: 위 꼭짓점. AB 빗변 아래. 점 C 위치를 AC:BC 비에 맞춤
    ab=math.hypot(AC,BC);sc=270/ab;ax=AC*AC/ab*sc;h=AC*BC/ab*sc
    A=P(30,200);Bp=P(300,200);H=P(30+ax,200);C=P(30+ax,200-h);f.center(A,Bp,C)
    if sol: f.shade([A,Bp,C],R,.10)
    f.poly([A,Bp,C]);f.L(C,H,c=R if sol else K,dash=True);f.ra(C,A,Bp);f.ra(H,C,Bp,sz=8)
    f.pt(A,'A');f.pt(Bp,'B');f.pt(C,'C');f.pt(H,'H',(0,14))
    f.lab(A,C,str(AC));f.lab(C,Bp,str(BC));f.lab(A,Bp,v(('',str(fmt(ab))),sol) if sol else '',ref=C)
    f.T((H[0]+16,(H[1]+C[1])/2),'?' if not sol else fs(AC*BC/ab)[1:],c=B if not sol else R,bold=sol)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def cone_cut(sol,H,h,steps=(),water=False,three=False,pyr=False):
    f=F(330,235,sol);top=P(165,20) if not water else P(165,210);bh=180;r=95
    if water:
        base_y=30;Ap=P(165,210);ell_c=P(165,30)
        f.ell(ell_c,r,16)
        L1,R1=P(165-r,30),P(165+r,30);f.L(Ap,L1);f.L(Ap,R1)
        t=h/H;wy=210-180*t;wr=r*t
        f.path(f'M{165-wr:.1f},{wy:.1f} L165,210 L{165+wr:.1f},{wy:.1f} Z',fill='#7fb3e6',c='none')
        f.ell(P(165,wy),wr,16*t,stroke=B,fill='#9cc6ef')
        f.L(P(285,210),P(285,30),w=1);f.T((300,120),f'{H}',size=14);f.L(P(40,210),P(40,wy),w=1,c=B);f.T((28,(210+wy)/2),f'{h}',c=B,size=14)
        if sol: f.T((165,(wy+210)/2+10),'물',c=B,bold=True,size=14)
        if sol and steps: f.note(steps,y=226,x=322,anchor='end',size=12)
        return f.out()
    apex=P(165,20);by=200
    def lvl(t):
        y=20+(by-20)*t;return y,r*t
    f.L(apex,P(165-r,by));f.L(apex,P(165+r,by));f.ell(P(165,by),r,18)
    cuts=[h/H] if not three else [1/3,2/3]
    cols=[R,B]
    for i,t in enumerate(cuts):
        y,rr=lvl(t);f.ell(P(165,y),rr,18*t,stroke=cols[i] if sol else K,dash=False)
    if sol:
        y,rr=lvl(cuts[0]);f.path(f'M{165-rr:.1f},{y:.1f} L165,20 L{165+rr:.1f},{y:.1f} Z',fill=R,c='none')
        f.el[-1]=f.el[-1].replace('fill="#d0302f"','fill="#d0302f" fill-opacity=".18"')
    f.L(P(270,20),P(270,by),w=1);f.T((290,110),str(H),size=14)
    y,rr=lvl(cuts[0]);f.L(P(60,20),P(60,y),w=1,c=B);f.T((45,(20+y)/2),str(h) if not three else str(fmt(H/3)),c=B,size=14)
    if three:
        y2,_=lvl(cuts[1]);f.L(P(70,20),P(70,y2),w=1,c=B);f.T((84,y2-8),str(fmt(2*H/3)),c=B,size=13)
    if sol and steps: f.note(steps,y=226,x=322,anchor='end',size=12)
    return f.out()

def shadow(sol,stick,sh,tree_sh,wall=0,ans=None,steps=()):
    f=F(340,230,sol);g=205
    th=tree_sh*stick/sh+wall;k=min(300/(sh+2+tree_sh+(1 if wall else 0)),160/th)
    f.L(P(5,g),P(335,g),w=2)
    sx=20;st=stick*k
    f.L(P(sx,g),P(sx,g-st),w=3,c='#8a5a2b');f.L(P(sx,g-st),P(sx+sh*k,g),dash=True,c='#c90')
    f.T((sx+12,g-st-8),f'{stick} m',size=12,anchor='start');f.T((sx+sh*k/2,g+13),f'{sh} m',size=12)
    tx=sx+(sh+2)*k;wx=tx+tree_sh*k;top=P(tx,g-th*k)
    f.L(P(tx,g),top,w=4,c='#3b7d3b');f.circ(P(tx,top[1]+4),9,stroke='#3b7d3b',fill='#bfe0bf')
    f.T(((tx+wx)/2,g+13),f'{tree_sh} m',size=12)
    if wall:
        wy=g-wall*k;f.L(P(wx,g),P(wx,g-wall*k-40),w=4);f.L(top,P(wx,wy),dash=True,c='#c90');f.L(P(wx+7,g),P(wx+7,wy),c=B,w=2.5);f.T((wx+12,(g+wy)/2),f'{wall} m',c=B,size=12,anchor='start');f.T((wx,g-wall*k-50),'벽',size=12)
        if sol:
            ty=g-(th-wall)*k;f.L(P(tx,ty),P(wx,wy),c=R,dash=True,w=1.2);f.L(P(tx-7,g),P(tx-7,ty),c=R,w=2.5);f.L(P(tx-7,ty),P(tx-7,top[1]),c=B,w=2.5)
            f.T((tx-12,(g+ty)/2),str(fmt(th-wall))+' m',c=R,bold=True,size=12,anchor='end');f.T((tx-12,(ty+top[1])/2),f'{wall} m',c=B,bold=True,size=12,anchor='end')
    else:
        f.L(top,P(wx,g),dash=True,c='#c90')
    f.T((tx+12,(g+top[1])/2),'?' if not sol else f'{ans} m',c=B if not sol else R,bold=sol,anchor='start',size=14)
    return f.out()

def mirror(sol,eye,d1,d2,ans,steps=()):
    f=F(340,230,sol);g=200;k=min(270/(d1+d2),170/ans);x0=50
    Pp=P(x0,g);M_=P(x0+d1*k,g);Bp=P(x0+(d1+d2)*k,g);E=P(x0,g-eye*k);T_=P(Bp[0],g-ans*k)
    f.L(P(10,g),P(335,g),w=2);f.L(Pp,E,w=3,c='#8a5a2b');f.L(Bp,T_,w=5)
    if sol: f.shade([Pp,E,M_],R,.25);f.shade([M_,Bp,T_],B,.12)
    f.L(E,M_,c='#c90',dash=True);f.L(M_,T_,c='#c90',dash=True)
    f.L(P(M_[0]-8,g),P(M_[0]+8,g),c='#4aa3df',w=5)
    f.T((x0-6,(g+E[1])/2),f'{eye} m',size=12,anchor='end');f.T(((Pp[0]+M_[0])/2,g+13),f'{d1} m',size=12);f.T(((M_[0]+Bp[0])/2,g+13),f'{d2} m',size=12)
    f.T((M_[0],g+27),'거울',size=11,c='#2a7fbf')
    f.T((T_[0]-10,(g+T_[1])/2),'?' if not sol else f'{ans} m',c=B if not sol else R,anchor='end',bold=sol,size=14)
    return f.out()

def grid(sol,m,n,steps=()):
    f=F(330,215,sol);k=min(260/m,160/n);o=P(35,195)
    for i in range(m+1): f.L(P(o[0]+i*k,o[1]),P(o[0]+i*k,o[1]-n*k))
    for j in range(n+1): f.L(P(o[0],o[1]-j*k),P(o[0]+m*k,o[1]-j*k))
    f.dot(o,K,4);f.pt(o,'A',(-12,8));Bq=P(o[0]+m*k,o[1]-n*k);f.dot(Bq,K,4);f.pt(Bq,'B',(16,8))
    if sol:
        from math import comb
        for i in range(m+1):
            for j in range(n+1):
                f.T((o[0]+i*k+9,o[1]-j*k-9),str(comb(i+j,i)),c=R,size=12,bold=True)
    if sol and steps: f.note(steps,y=208,x=322,anchor='end',size=12)
    return f.out()

def strip(sol,steps=()):
    f=F(330,120,sol)
    for i,n in enumerate('ABC'):
        x=40+i*85;f.poly([P(x,25),P(x+85,25),P(x+85,85),P(x,85)],w=2);f.T((x+42,55),n,size=20,bold=True)
        if sol: f.T((x+42,100),['4가지','3가지','3가지'][i],c=R,size=13,bold=True)
    if sol and steps: f.note(steps,y=114,x=322,anchor='end',size=12)
    return f.out()

def hourglass(sol,AC,CD,DE,steps=()):
    f=F(340,230,sol);A=P(60,30);Bp=P(60,200);C=P(220,145)
    D=lerp(C,A,-0.35);E=lerp(C,Bp,-0.35)
    f.shade([P(20,30),P(48,30),P(48,200),P(20,200)],'#4aa3df',.18);f.T((34,115),'강',c='#2a7fbf',size=14,bold=True)
    if sol: f.shade([A,Bp,C],B,.12);f.shade([D,E,C],R,.2)
    f.poly([A,Bp,C]);f.poly([C,D,E]);f.par(Bp,A);f.par(E,D)
    f.pt(A,'A',(-4,-13));f.pt(Bp,'B',(-4,14));f.pt(C,'C',(0,-15));f.pt(D,'D',(12,8));f.pt(E,'E',(12,-6))
    f.lab(A,C,f'{AC} m',ref=(60,200));f.lab(C,D,f'{CD} m',ref=(330,60));f.lab(D,E,f'{DE} m',ref=(0,0),off=16)
    f.T((84,115),'?' if not sol else '20 m',c=B if not sol else R,bold=sol,size=15)
    return f.out()

def cross(sol,steps=()):
    f=F(330,235,sol);A,Bp,C=P(165,22),P(40,200),P(300,200);f.center(A,Bp,C);t=.6
    D=lerp(A,Bp,t);E=lerp(A,C,t);X=lerp(D,C,3/8)
    if sol: f.shade([D,E,X],R,.2);f.shade([Bp,C,X],B,.12)
    f.poly([A,Bp,C]);f.L(D,E);f.L(Bp,E);f.L(C,D);f.par(D,E);f.par(Bp,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n)
    f.pt(D,'D',(-13,0));f.pt(E,'E',(13,0));f.pt(X,'F',(0,15))
    f.lab(A,D,'3');f.lab(D,Bp,'2')
    if sol: f.lab(D,E,'=3',ref=(165,300),off=10);f.lab(Bp,C,'=5',ref=A)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def pgram(sol,BD,steps=()):
    f=F(340,215,sol);A,Bp,C,D=P(90,30),P(30,190),P(250,190),P(310,30);f.center(A,Bp,C,D)
    M,N=mid(Bp,C),mid(C,D);O=mid(A,C)
    Pp=lerp(Bp,D,1/3);Q=lerp(Bp,D,2/3)
    f.poly([A,Bp,C,D]);f.L(Bp,D);f.L(A,M);f.L(A,N)
    if sol: f.L(A,C,c=R,dash=True);f.dot(O,R);f.pt(O,'O',(0,-13),c=R)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n)
    f.dot(M);f.pt(M,'M',(0,14));f.dot(N);f.pt(N,'N',(14,0));f.dot(Pp);f.pt(Pp,'P',(-6,14));f.dot(Q);f.pt(Q,'Q',(8,14))
    f.tick(Bp,M);f.tick(M,C);f.tick(C,N,2);f.tick(N,D,2)
    f.T((175,130),f'BD = {BD}',size=13)
    if sol:
        f.lab(Bp,Pp,'=6',c=R,ref=(0,0),off=11);f.lab(Pp,Q,'=6',c=R,ref=(0,0),off=11);f.lab(Q,D,'=6',c=R,ref=(0,0),off=11)
    if sol and steps: f.note(steps,y=208,x=8,size=12)
    return f.out()

def twoRt(sol,steps=()):
    f=F(330,235,sol);B_=P(60,200);A=P(60,200-3*30);C=P(60+4*30,200)
    # AC 빗변 5, 그 위에 CD ⟂ AC, CD = 12
    ux,uy=(C[0]-A[0])/150,(C[1]-A[1])/150;k=12*12.5/12
    D=P(C[0]+uy*12*12.5*.85,C[1]-ux*12*12.5*.85)
    if sol: f.shade([A,C,D],R,.12)
    f.poly([A,B_,C]);f.poly([A,C,D]);f.ra(B_,A,C);f.ra(C,A,D)
    f.pt(A,'A',(-12,-6));f.pt(B_,'B',(-12,8));f.pt(C,'C',(10,12));f.pt(D,'D',(10,-6))
    f.lab(A,B_,'3',ref=(300,0));f.lab(B_,C,'4',ref=(0,0));f.lab(C,D,'12',ref=(0,0));f.lab(A,D,v(('?','13'),sol),ref=(400,300))
    if sol: f.lab(A,C,'=5',ref=(0,300),c=B)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def fold(sol,steps=()):
    f=F(330,245,sol);k=24;A=P(40,25);Bp=P(40,25+8*k);C=P(40+10*k,25+8*k);D=P(40+10*k,25);E=P(40+6*k,25+8*k);Fp=P(40+10*k,25+5*k)
    if sol: f.shade([A,Bp,E],R,.15)
    f.poly([A,Bp,C,D]);f.L(A,E,c=R if sol else K,w=2);f.L(A,Fp,dash=True,c='#666');f.L(E,Fp,dash=True,c='#666')
    if sol: f.L(D,E,dash=True,c=B,w=1.2)
    f.ra(Bp,A,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n,(-12,-8) if n=='A' else (-12,10) if n=='B' else (12,10) if n=='C' else (12,-8))
    f.dot(E);f.pt(E,'E',(0,15));f.dot(Fp);f.pt(Fp,'F',(12,0))
    f.lab(A,D,'10',ref=(170,200));f.lab(A,Bp,'8',ref=(300,100));f.lab(Bp,E,v(('x','6'),sol),ref=(170,0))
    if sol: f.lab(A,E,'=10',ref=(330,0),c=R)
    f.T((200,95),'접는 선 AF',size=12,c='#666')
    return f.out()

def box_net(sol,steps=()):
    # 직육면체 4×3×5와 전개 경로
    f=F(330,235,sol);k=18;o=P(40,200);a,b,c=4,3,5
    dx,dy=b*k*.6,-b*k*.5
    pts=[o,P(o[0]+a*k,o[1]),P(o[0]+a*k+dx,o[1]+dy),P(o[0]+dx,o[1]+dy)]
    up=[P(p[0],p[1]-c*k) for p in pts]
    for i in range(4):
        f.L(up[i],up[(i+1)%4]);
    for i,j in [(0,1),(1,2)]: f.L(pts[i],pts[j])
    for i in [0,1,2]: f.L(pts[i],up[i])
    f.L(pts[3],pts[0],dash=True,w=1.1);f.L(pts[3],pts[2],dash=True,w=1.1);f.L(pts[3],up[3],dash=True,w=1.1)
    f.dot(pts[0]);f.pt(pts[0],'P',(-10,8));f.dot(up[2]);f.pt(up[2],'Q',(10,-8))
    f.lab(pts[0],pts[1],'4',ref=(100,0));f.lab(pts[1],pts[2],'3',ref=(0,0));f.lab(pts[0],up[0],'5',ref=(300,100))
    if sol:
        # 전개도: 앞면(4×5)+옆면(3×5) 펼침
        ox=190;oy=200;f.poly([P(ox,oy),P(ox+4*k*.8,oy),P(ox+4*k*.8,oy-5*k*.8),P(ox,oy-5*k*.8)],w=1.3)
        f.poly([P(ox+4*k*.8,oy),P(ox+7*k*.8,oy),P(ox+7*k*.8,oy-5*k*.8),P(ox+4*k*.8,oy-5*k*.8)],w=1.3)
        f.L(P(ox,oy),P(ox+7*k*.8,oy-5*k*.8),c=R,w=2.4);f.T((ox+3.5*k*.8,oy+14),'7',size=13);f.T((ox-10,oy-2.5*k*.8),'5',size=13)
        f.T((ox+40,oy-5*k*.8-14),'펼치면 직선',c=R,size=12,bold=True)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end',size=12)
    return f.out()

def isos(sol,s,b,steps=()):
    f=F(330,255,sol);A,Bp,C=P(165,25),P(65,195),P(265,195);H=mid(Bp,C);f.center(A,Bp,C)
    if sol: f.shade([A,Bp,H],R,.15)
    f.poly([A,Bp,C]);f.L(A,H,dash=True,c=R if sol else K);f.ra(H,A,C)
    f.pt(A,'A');f.pt(Bp,'B');f.pt(C,'C');f.pt(H,'H',(0,14))
    f.lab(A,Bp,str(s));f.lab(A,C,str(s));f.dim(Bp,C,str(b),off=32)
    if sol: f.lab(Bp,H,'=5',c=R,ref=A,off=12);f.T((A[0]+16,(A[1]+H[1])/2),'12',c=R,bold=True)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end')
    return f.out()

def rtrap(sol,steps=()):
    f=F(330,215,sol);k=20;A=P(40,25);D=P(40+5*k,25);Bp=P(40,30+8*k);C=P(40+11*k,30+8*k);H=P(D[0],Bp[1])
    if sol: f.shade([D,H,C],R,.15)
    f.poly([A,Bp,C,D]);f.ra(Bp,A,C);f.ra(A,Bp,D)
    if sol: f.L(D,H,c=R,dash=True);f.ra(H,D,C,8);f.pt(H,'H',(0,14),c=R);f.lab(H,C,'=6',c=R,ref=(0,0));f.lab(D,H,'=8',c=R,ref=(400,0))
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n,(-12,-8) if n=='A' else (-12,10) if n=='B' else (12,10) if n=='C' else (10,-10))
    f.lab(A,D,'5',ref=(170,300));f.lab(Bp,C,'11',ref=(170,0),off=20 if sol else 13);f.lab(D,C,'10',ref=(0,300));f.lab(A,Bp,'?' if not sol else '=8',ref=(400,100))
    if sol and steps: f.note(steps,y=20,x=322,anchor='end',size=12)
    return f.out()

def cone(sol,l,r,steps=()):
    f=F(330,225,sol);apex=P(165,20);bl,br=P(75,190),P(255,190);c=P(165,190)
    if sol: f.shade([apex,c,br],R,.15)
    f.L(apex,bl);f.L(apex,br);f.ell(c,90,18);f.L(apex,c,dash=True,c=R if sol else K);f.L(c,br,dash=True);f.ra(c,apex,br,8)
    f.lab(apex,br,str(l),ref=(0,300));f.lab(c,br,str(r),ref=(165,0),off=10);f.T((150,105),'h' if not sol else '12',c=B if not sol else R,it=not sol,bold=sol)
    if sol and steps: f.note(steps,y=20,x=322,anchor='end',size=12)
    return f.out()

def wall_shadow(sol,steps=()):
    return shadow(sol,2,3,12,wall=2,ans=10,steps=steps)

def pyr3(sol,steps=()):
    f=F(330,235,sol);ap=P(170,20);base=[P(70,205),P(230,205),P(280,170),P(120,170)]
    sec=lambda t:[lerp(ap,b,t) for b in base]
    for i,b in enumerate(base): f.L(ap,b,dash=(i==3),w=1.6 if i!=3 else 1.1)
    f.L(base[0],base[1]);f.L(base[1],base[2]);f.L(base[2],base[3],dash=True,w=1.1);f.L(base[3],base[0],dash=True,w=1.1)
    for t,c in ((1/3,R),(2/3,B)):
        s=sec(t)
        if sol and t<.5: f.shade([ap]+s[:3],R,.18)
        f.poly(s,stroke=c if sol else K,w=1.4)
    f.L(P(300,20),P(300,205),w=1);f.T((314,112),'12',size=14)
    f.T((40,20+185/3/2),'4',c=B,size=14);f.L(P(52,20),P(52,20+185/3),w=1,c=B)
    f.T((40,20+185/3*1.5),'8',c=B,size=14);f.L(P(52,20+185/3),P(52,20+185*2/3),w=1,c=B)
    if sol: f.T((170,215),'누적 부피 1 : 8 : 27',c=R,bold=True,size=13)
    return f.out()
