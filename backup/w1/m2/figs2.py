# 고난도·중상 문제용 추가 그림
from figs import *
import math

def tri(f,A,Bp,C,names='ABC'):
    f.poly([A,Bp,C])
    for p,n in zip((A,Bp,C),names): f.pt(p,n)

def xshape(sol,AO,OC,AB,CD,par_lab=('AB','CD')):
    f=F(330,220,sol);A,Bp=P(40,40),P(40,190);O=P(140,115)
    k=float(OC)/float(AO)
    C=lerp(O,A,-k*.6);D=lerp(O,Bp,-k*.6);f.center(A,Bp,C,D)
    if sol: f.shade([A,Bp,O],B,.15);f.shade([C,D,O],R,.15)
    f.poly([A,Bp,O]);f.poly([C,D,O]);f.par(A,Bp);f.par(D,C)
    f.pt(A,'A',(-10,-8));f.pt(Bp,'B',(-10,10));f.pt(O,'O',(0,-15));f.pt(C,'C',(12,10));f.pt(D,'D',(12,-8))
    f.lab(A,O,AO,ref=(140,300));f.lab(O,C,OC,ref=(140,0));f.lab(A,Bp,AB,ref=(330,115));f.lab(C,D,v(CD,sol),ref=(0,115))
    return f.out()

def poles(sol,a,b,d=None,ef=None,bf=None):
    f=F(330,240,sol);g=200;k=150/max(a,b);xB,xD=60,280
    A=P(xB,g-a*k);Bp=P(xB,g);C=P(xD,g-b*k);D=P(xD,g)
    E=lerp(Bp,C,a/(a+b));E=( xB+(xD-xB)*a/(a+b), g-a*b/(a+b)*k);Fp=P(E[0],g)
    f.L(P(20,g),P(310,g),w=2);f.L(A,Bp,w=3,c='#8a5a2b');f.L(C,D,w=3,c='#8a5a2b');f.L(A,D);f.L(Bp,C)
    if sol: f.shade([Bp,E,Fp],R,.18);f.shade([Bp,C,D],B,.08)
    f.L(E,Fp,dash=True,c=R if sol else K);f.ra(Fp,E,D,8)
    f.pt(A,'A',(-12,0));f.pt(Bp,'B',(-6,14));f.pt(C,'C',(12,0));f.pt(D,'D',(6,14));f.pt(E,'E',(0,-14));f.pt(Fp,'F',(0,14))
    f.T((xB-24,(g+A[1])/2),f'{a} m',size=13);f.T((xD+26,(g+C[1])/2),f'{b} m',size=13)
    if d: f.T(((xB+xD)/2,g+28),f'BD = {d} m',size=13)
    if sol and ef: f.T((E[0]+16,(E[1]+g)/2),ef,c=R,bold=True,anchor='start',size=13)
    if sol and bf: f.T(((xB+E[0])/2,g+14),bf,c=B,bold=True,size=13)
    return f.out()

def trapO(sol,AD,BC,ans):
    f=F(340,225,sol);Bp,C=P(30,200),P(310,200);w=280*AD/BC;A,D=P(170-w/2,40),P(170+w/2,40);f.center(A,Bp,C,D)
    O=inter(A,C,Bp,D);t=(O[1]-40)/160;E=lerp(A,Bp,t);Fp=lerp(D,C,t)
    if sol: f.shade([O,A,D],R,.15);f.shade([O,Bp,C],B,.1)
    f.poly([A,Bp,C,D]);f.L(A,C);f.L(Bp,D);f.L(E,Fp,c=R if sol else K,w=2);f.par(A,D);f.par(Bp,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n)
    f.pt(E,'E',(-13,0));f.pt(Fp,'F',(13,0));f.dot(O);f.pt(O,'O',(0,-13))
    f.lab(A,D,str(AD),ref=(170,200));f.lab(Bp,C,str(BC),ref=(170,0))
    if sol: f.T((mid(E,O)[0],O[1]+14),ans,c=R,bold=True,size=13);f.T((mid(O,Fp)[0],O[1]+14),ans,c=R,bold=True,size=13)
    else: f.T((mid(E,O)[0],O[1]+14),'',size=13)
    return f.out()

def inter(p1,p2,p3,p4):
    (x1,y1),(x2,y2),(x3,y3),(x4,y4)=p1,p2,p3,p4
    d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4);t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d
    return (x1+t*(x2-x1),y1+t*(y2-y1))

def trapGH(sol,AD,BC,m,n,labs=None):
    f=F(340,225,sol);Bp,C=P(30,200),P(310,200);w=280*AD/BC;A,D=P(170-w/2,40),P(170+w/2,40);f.center(A,Bp,C,D)
    t=m/(m+n);E=lerp(A,Bp,t);Fp=lerp(D,C,t);Gp=inter(E,Fp,Bp,D);Hh=inter(E,Fp,A,C)
    f.poly([A,Bp,C,D]);f.L(A,C,dash=True,w=1.2);f.L(Bp,D,dash=True,w=1.2);f.L(E,Fp);f.par(A,D);f.par(Bp,C)
    if sol: f.L(E,Gp,c=B,w=3);f.L(Gp,Hh,c=R,w=3)
    for p,nm in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,nm)
    f.pt(E,'E',(-13,0));f.pt(Fp,'F',(13,0));f.dot(Gp);f.dot(Hh);f.pt(Gp,'G',(-2,-13));f.pt(Hh,'H',(4,-13))
    f.lab(A,D,str(AD),ref=(170,200));f.lab(Bp,C,str(BC),ref=(170,0));f.lab(A,E,str(m));f.lab(E,Bp,str(n))
    if sol and labs: f.T((mid(E,Gp)[0],E[1]+15),labs[0],c=B,bold=True,size=12);f.T((mid(Gp,Hh)[0],E[1]+15),labs[1],c=R,bold=True,size=12)
    return f.out()

def trapMid(sol,AD,BC,ask='PQ',ans=''):
    f=F(340,225,sol);Bp,C=P(30,200),P(310,200);w=280*AD/BC;A,D=P(170-w/2,40),P(170+w/2,40);f.center(A,Bp,C,D)
    M,N=mid(A,Bp),mid(D,C);Pp=inter(M,N,Bp,D);Q=inter(M,N,A,C)
    f.poly([A,Bp,C,D]);f.L(A,C,dash=True,w=1.2);f.L(Bp,D,dash=True,w=1.2);f.L(M,N);f.par(A,D);f.par(Bp,C)
    f.tick(A,M);f.tick(M,Bp);f.tick(D,N,2);f.tick(N,C,2)
    if sol:
        if ask=='PQ': f.L(Pp,Q,c=R,w=3);f.L(M,Pp,c=B,w=2)
        else: f.L(Pp,N,c=R,w=3)
    for p,nm in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,nm)
    f.pt(M,'M',(-14,0));f.pt(N,'N',(14,0));f.dot(Pp);f.dot(Q);f.pt(Pp,'P',(0,-13));f.pt(Q,'Q',(0,-13))
    f.lab(A,D,str(AD),ref=(170,200));f.lab(Bp,C,str(BC),ref=(170,0))
    if sol and ans: f.T(((Pp[0]+(Q[0] if ask=='PQ' else N[0]))/2,M[1]+15),ans,c=R,bold=True,size=13)
    return f.out()

def triEF(sol):
    f=F(330,235,sol);A,Bp,C=P(150,22),P(35,200),P(300,200);f.center(A,Bp,C);t=.4
    D,E=lerp(A,Bp,t),lerp(A,C,t);Fp=lerp(Bp,C,t)
    if sol: f.shade([E,Fp,C],R,.15)
    tri(f,A,Bp,C);f.L(D,E);f.L(E,Fp);f.par(D,E);f.par(Bp,C,at=.75);f.par(A,Bp,2,at=.75);f.par(E,Fp,2)
    f.pt(D,'D',(-13,0));f.pt(E,'E',(13,0));f.pt(Fp,'F',(0,14))
    f.lab(A,D,'4');f.lab(D,Bp,'6');f.dim(Bp,C,'15',off=30)
    if sol: f.lab(Bp,Fp,'=6',ref=A,c=R)
    return f.out()

def pgE(sol):
    f=F(340,210,sol);A,Bp,C,D=P(90,30),P(30,180),P(260,180),P(320,30);f.center(A,Bp,C,D);E=lerp(A,D,2/3)
    Fp=inter(Bp,E,A,C)
    if sol: f.shade([A,E,Fp],R,.18);f.shade([C,Bp,Fp],B,.12)
    f.poly([A,Bp,C,D]);f.L(Bp,E);f.L(A,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n)
    f.dot(E);f.pt(E,'E',(0,-13));f.dot(Fp);f.pt(Fp,'F',(0,15))
    f.lab(A,E,'2',ref=(170,200));f.lab(E,D,'1',ref=(170,200))
    if sol: f.T((mid(A,Fp)[0]-10,mid(A,Fp)[1]+4),'2',c=R,bold=True);f.T((mid(Fp,C)[0]+10,mid(Fp,C)[1]-6),'3',c=B,bold=True)
    return f.out()

def menel(sol):
    f=F(365,230,sol);A,Bp,C=P(110,25),P(30,195),P(185,195);f.center(A,Bp,C)
    D=lerp(A,Bp,1/3);E=mid(A,C);Fp=P(340-0,195);Fp=inter(D,E,Bp,C)
    if sol:
        G=inter(C,(C[0]+(A[0]-Bp[0]),C[1]+(A[1]-Bp[1])),D,Fp);f.L(C,G,c=R,dash=True);f.shade([A,D,E],B,.15);f.shade([C,G,E],B,.15);f.pt(G,'G',(10,-6),c=R)
    tri(f,A,Bp,C);f.L(C,Fp,dash=True);f.L(D,Fp)
    f.pt(D,'D',(-13,0));f.pt(E,'E',(6,-13));f.dot(Fp);f.pt(Fp,'F',(0,14))
    f.lab(A,D,'1');f.lab(D,Bp,'2');f.tick(A,E);f.tick(E,C);f.lab(Bp,C,'12',ref=A)
    if sol: f.lab(C,Fp,'=12',ref=A,c=R)
    return f.out()

def cevian(sol,bd,dc,ac,mode='E'):
    f=F(340,230,sol);A,Bp,C=P(150,22),P(30,200),P(310,200);f.center(A,Bp,C)
    D=lerp(Bp,C,bd/(bd+dc));E=mid(A,D);Fp=inter(Bp,E,A,C)
    tri(f,A,Bp,C);f.L(A,D);f.L(Bp,Fp);f.tick(A,E);f.tick(E,D)
    if sol:
        H=inter(D,(D[0]+Fp[0]-Bp[0],D[1]+Fp[1]-Bp[1]),A,C);f.L(D,H,c=R,dash=True);f.dot(H,R);f.pt(H,'H',(13,0),c=R)
    f.dot(D);f.pt(D,'D',(0,14));f.dot(E);f.pt(E,'E',(-12,-6));f.dot(Fp);f.pt(Fp,'F',(13,-2))
    f.lab(Bp,D,str(bd),ref=A);f.lab(D,C,str(dc),ref=A);f.dim(A,C,str(ac),off=30)
    return f.out()

def perpQuad(sol,d1,d2):
    f=F(330,230,sol);O=P(160,115);A,C=P(160,115-d2*6),P(160,115+d2*6*.9);Bp,D=P(160-d1*9,115-10),P(160+d1*9*1.2,115-10)
    A,C=P(150,20),P(150,210);Bp,D=P(40,110),P(290,110)
    f.center(A,Bp,C,D);Pm,Q,Rm,S=mid(A,Bp),mid(Bp,C),mid(C,D),mid(D,A)
    f.poly([A,Bp,C,D]);f.L(A,C,dash=True);f.L(Bp,D,dash=True);f.ra(P(150,110),A,D,9)
    f.poly([Pm,Q,Rm,S],fill=R if sol else 'none',op=.12 if sol else 1,w=2.2,stroke=R if sol else K)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n)
    f.T((160,190),f'AC = {d2}',size=12,anchor='start');f.T((235,124),f'BD = {d1}',size=12)
    if sol: f.lab(Pm,S,'=5',c=R,ref=(150,110));f.lab(S,Rm,'=8',c=R,ref=(150,110))
    return f.out()

def strips(sol,n=4,k=3):
    f=F(330,235,sol);A,Bp,C=P(165,20),P(40,205),P(290,205);f.center(A,Bp,C)
    pts=[(lerp(A,Bp,i/n),lerp(A,C,i/n)) for i in range(n+1)]
    for i in range(1,n+1):
        if sol or i==k: pass
    a,b=pts[k-1],pts[k]
    f.shade([a[0],b[0],b[1],a[1]],R,.25)
    tri(f,A,Bp,C)
    for i in range(1,n): f.L(*pts[i]);f.tick(pts[i-1][0],pts[i][0])
    f.tick(pts[n-1][0],Bp)
    f.T((165,(a[0][1]+b[0][1])/2+4),'25',c=R,bold=True)
    if sol:
        for i,t in zip(range(1,n+1),'1357'):
            if i!=k: f.T((165,(pts[i-1][0][1]+pts[i][0][1])/2+4),t+'k',c=B,bold=True,size=12)
    return f.out()

def lamp(sol,H,h,d,dd=None):
    f=F(340,220,sol);g=195;x0=40;far=(d+(dd or 0));k=min(160/H,22,270/(far+far*h/(H-h)))
    top=P(x0,g-H*k);f.L(P(10,g),P(335,g),w=2);f.L(P(x0,g),top,w=4,c='#555');f.circ(top,6,stroke='#c90',fill='#ffd75e')
    def stu(dist,col):
        x=x0+dist*k;s=dist*h/(H-h);hd=P(x,g-h*k);f.L(P(x,g),hd,w=3,c=col);f.circ(P(x,hd[1]-4),4,stroke=col,fill='#fff')
        f.L(top,P(x+s*k,g),dash=True,c='#c90',w=1.2);return x,s
    x1,s1=stu(d,'#2a5ea8')
    f.T((x0-10,(g+top[1])/2),f'{H} m',anchor='end',size=12);f.T((x1+10,g-h*k/2),f'{h} m',anchor='start',size=12);f.T(((x0+x1)/2,g+13),f'{d} m',size=12)
    if dd:
        x2,s2=stu(d+dd,'#7a4fbf');f.T(((x1+x2)/2,g+13),f'{dd} m',size=12)
        if sol: f.L(P(x1,g+24),P(x1+s1*k,g+24),c=R,w=2.5);f.T((x1+s1*k/2,g+36),'8/3',c=R,bold=True,size=11);f.L(P(x2,g+24),P(x2+s2*k,g+24),c=R,w=2.5);f.T((x2+s2*k/2,g+36),'14/3',c=R,bold=True,size=11)
    elif sol: f.L(P(x1,g+24),P(x1+s1*k,g+24),c=R,w=2.5);f.T((x1+s1*k/2,g+36),f'{fmt(s1)} m',c=R,bold=True,size=12)
    f.h=235 if dd or sol else 220
    return f.out()

def quadRR(sol,ab,bc,ad,cd_ans):
    f=F(330,230,sol);Bp=P(40,200);A=P(40,200-ab*6.5);C=P(40+bc*10,200)
    ac=math.hypot(ab,bc);ux,uy=(C[0]-A[0]),(C[1]-A[1]);L_=math.hypot(ux,uy)
    # D: AD = ad, ∠ADC=90 → D on circle with diameter AC, above AC
    t=(ad/ac)**2;foot=lerp(A,C,t);h=math.sqrt(t*(1-t))*L_;D=P(foot[0]+uy/L_*h,foot[1]-ux/L_*h)
    f.center(A,Bp,C,D)
    if sol: f.L(A,C,c=R,dash=True)
    f.poly([A,Bp,C,D]);f.ra(Bp,A,C);f.ra(D,A,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n)
    f.lab(A,Bp,str(ab));f.lab(Bp,C,str(bc));f.lab(A,D,str(ad));f.lab(C,D,v(('?',cd_ans),sol))
    if sol: f.T((mid(A,C)[0]+10,mid(A,C)[1]+14),f'AC = {fmt(ac)}',c=R,bold=True,size=12)
    return f.out()

def fold2(sol):
    f=F(330,215,sol);k=24;A=P(45,20);Bp=P(45,20+6*k);C=P(45+10*k,20+6*k);D=P(45+10*k,20);Fp=P(45+8*k,20+6*k);E=P(45+10*k,20+6*k-(8/3)*k)
    if sol: f.shade([E,Fp,C],R,.18);f.shade([A,Bp,Fp],B,.12)
    f.poly([A,Bp,C,D]);f.L(A,E,dash=True);f.L(A,Fp);f.L(Fp,E)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n,(-12,-8) if n=='A' else (-12,10) if n=='B' else (12,10) if n=='C' else (12,-8))
    f.dot(E);f.pt(E,'E',(13,0));f.dot(Fp);f.pt(Fp,'F',(0,14))
    f.lab(A,D,'10',ref=(170,200));f.lab(A,Bp,'6',ref=(300,100))
    f.lab(E,C,v(('?','8/3'),sol),ref=(0,100))
    if sol: f.lab(A,Fp,'=10',c=R,ref=(330,0));f.lab(Bp,Fp,'=8',c=B,ref=(170,0));f.lab(Fp,C,'=2',c=B,ref=(170,0));f.lab(Fp,E,'=x',c=R,ref=(0,0))
    return f.out()

def boxNet(sol,a,b,c):
    f=F(340,240,sol);k=16;o=P(30,210);dx,dy=b*k*.6,-b*k*.5
    pts=[o,P(o[0]+a*k,o[1]),P(o[0]+a*k+dx,o[1]+dy),P(o[0]+dx,o[1]+dy)];up=[P(p[0],p[1]-c*k) for p in pts]
    for i in range(4): f.L(up[i],up[(i+1)%4])
    for i,j in [(0,1),(1,2)]: f.L(pts[i],pts[j])
    for i in [0,1,2]: f.L(pts[i],up[i])
    f.L(pts[3],pts[0],dash=True,w=1.1);f.L(pts[3],pts[2],dash=True,w=1.1);f.L(pts[3],up[3],dash=True,w=1.1)
    f.dot(pts[0]);f.pt(pts[0],'P',(-10,8));f.dot(up[2]);f.pt(up[2],'Q',(10,-8))
    f.lab(pts[0],pts[1],str(a),ref=(100,0));f.lab(pts[1],pts[2],str(b),ref=(0,0));f.lab(pts[0],up[0],str(c),ref=(300,100))
    if sol:
        ox,oy,s=190,215,13
        f.poly([P(ox,oy),P(ox+a*s,oy),P(ox+a*s,oy-c*s),P(ox,oy-c*s)],w=1.3);f.poly([P(ox+a*s,oy),P(ox+(a+b)*s,oy),P(ox+(a+b)*s,oy-c*s),P(ox+a*s,oy-c*s)],w=1.3)
        f.L(P(ox,oy),P(ox+(a+b)*s,oy-c*s),c=R,w=2.4);f.T((ox+(a+b)*s/2,oy+13),str(a+b),size=13);f.T((ox-10,oy-c*s/2),str(c),size=13)
        f.T((ox+(a+b)*s/2,oy-c*s-12),'펼치면 직선',c=R,size=12,bold=True)
    return f.out()

def reflect(sol):
    return coord(sol,{'A':(1,3),'B':(7,5),**({"A'":(1,-3)} if sol else {})},rng=(-1,8,-4,6),
        extra=lambda f,M:(f.L(M((0,0)),M((8,0)),w=1.3),
            f.L(M((1,3)),M((2.5,0)),c=K,dash=not sol) if not sol else (f.L(M((1,-3)),M((7,5)),c=R,w=2),f.L(M((1,3)),M((13/4,0)),c=B),f.L(M((1,3)),M((1,-3)),c='#888',dash=True)),
            f.L(M((2.5,0)) if not sol else M((13/4,0)),M((7,5)),c=K if not sol else B,dash=not sol),
            f.dot(M((2.5,0)) if not sol else M((13/4,0))),f.T(((M((2.5,0)) if not sol else M((13/4,0)))[0],M((0,0))[1]+13),'P',it=True,size=13)))

def tri131415(sol):
    f=F(330,220,sol);k=14;Bp=P(65,195);C=P(65+14*k,195);A=P(65+5*k,195-12*k);H=P(A[0],195);f.center(A,Bp,C)
    if sol: f.shade([A,Bp,H],R,.12);f.shade([A,H,C],B,.12)
    tri(f,A,Bp,C);f.L(A,H,dash=True,c=R if sol else K);f.ra(H,A,C,8)
    f.lab(A,Bp,'13');f.lab(A,C,'15');f.lab(Bp,C,'14',ref=A,off=26)
    f.pt(H,'H',(0,14))
    if sol: f.lab(Bp,H,'=5',ref=A,c=R);f.lab(H,C,'=9',ref=A,c=B);f.T((A[0]+14,(A[1]+195)/2),'12',c=R,bold=True)
    return f.out()

def rtH(sol,lab):
    """∠C=90 위 꼭짓점, H는 AB 위 수선의 발. lab: dict AH,BH,AC,BC,CH"""
    f=F(330,215,sol);A=P(30,190);Bp=P(300,190);ah=9 if 'AH' in lab or 'BH' in lab else 9;bh=16
    t=ah/(ah+bh);H=P(30+270*t,190);hh=270*math.sqrt(t*(1-t));C=P(H[0],190-hh);f.center(A,Bp,C)
    if sol: f.shade([A,H,C],R,.14);f.shade([C,H,Bp],B,.12)
    tri(f,C,A,Bp,'CAB');f.L(C,H,dash=True);f.ra(C,A,Bp,9);f.ra(H,C,Bp,8);f.pt(H,'H',(0,14))
    for k,t_ in lab.items():
        pts={'A':A,'B':Bp,'C':C,'H':H};f.lab(pts[k[0]],pts[k[1]],v(t_,sol),ref=C if k in('AH','BH') else (165,300) if k!='CH' else (400,0))
    return f.out()

def isoTrap(sol):
    f=F(330,210,sol);k=13;Bp=P(35,185);C=P(35+20*k,185);A=P(35+6*k,185-8*k);D=P(35+14*k,185-8*k);H=P(A[0],185)
    if sol: f.shade([A,Bp,H],R,.15);f.L(A,H,c=R,dash=True);f.ra(H,A,C,8)
    f.poly([A,Bp,C,D]);f.par(A,D);f.par(Bp,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n,(-10,-8) if n=='A' else (-10,10) if n=='B' else (10,10) if n=='C' else (10,-8))
    f.lab(A,D,'8',ref=(170,300));f.lab(Bp,C,'20',ref=(170,0),off=22 if sol else 13);f.lab(A,Bp,'10');f.lab(D,C,'10')
    if sol: f.lab(Bp,H,'=6',ref=(170,0),c=R);f.T((A[0]+12,(A[1]+185)/2),'8',c=R,bold=True)
    return f.out()

def ladder2(sol):
    f=F(330,235,sol);k=7.5;W=P(260,215);t1=P(260,215-24*k);b1=P(260-7*k,215);t2=P(260,215-20*k);b2=P(260-15*k,215)
    f.L(P(260,20),P(260,220),w=3);f.L(P(30,215),P(310,215),w=2)
    f.L(t1,b1,w=3,c='#8a5a2b');f.L(t2,b2,w=3,c='#c9a26b',dash=True)
    f.T((b1[0]+26,226),'7 m',size=12);f.T((285,(t1[1]+t2[1])/2),'4 m',size=12);f.T((175,110),'25 m',size=12)
    if sol: f.L(b2,b1,c=R,w=3);f.T(((b1[0]+b2[0])/2,230),'8 m',c=R,bold=True,size=13);f.T((285,120),'24',c=B,bold=True,size=12);f.T((285,170),'20',c=B,bold=True,size=12)
    else: f.T(((b1[0]+b2[0])/2,230),'?',c=B,size=13)
    return f.out()

def gridBlock(sol,m,n,bp):
    f=F(330,225,sol);k=min(250/m,170/n);o=P(40,205)
    for i in range(m+1): f.L(P(o[0]+i*k,o[1]),P(o[0]+i*k,o[1]-n*k))
    for j in range(n+1): f.L(P(o[0],o[1]-j*k),P(o[0]+m*k,o[1]-j*k))
    f.dot(o,K,4);f.pt(o,'A',(-12,8));Bq=P(o[0]+m*k,o[1]-n*k);f.dot(Bq,K,4);f.pt(Bq,'B',(14,-8))
    Pp=P(o[0]+bp[0]*k,o[1]-bp[1]*k);f.circ(Pp,6,stroke=R,fill='#fff',w=2.2);f.pt(Pp,'P',(12,12),c=R)
    if sol:
        from functools import lru_cache
        @lru_cache(None)
        def g(i,j):
            if (i,j)==bp: return 0
            if i==0 and j==0: return 1
            return (g(i-1,j) if i else 0)+(g(i,j-1) if j else 0)
        for i in range(m+1):
            for j in range(n+1): f.T((o[0]+i*k+9,o[1]-j*k-9),str(g(i,j)),c=B,size=11,bold=True)
    return f.out()

def mapColor(sol):
    f=F(330,200,sol)
    f.path('M20,20 H310 V180 H20 Z',w=2)
    f.L(P(117,20),P(117,180),w=2);f.L(P(213,20),P(213,180),w=2)
    f.path('M165,60 C215,60 235,100 235,100 C235,140 205,150 165,150 C120,150 95,140 95,105 C95,70 120,60 165,60 Z',fill='#fff',w=2.2)
    for x,n in((60,'B'),(165,'C'),(270,'D')): f.T((x,40 if n=='C' else 100),n,size=20,bold=True)
    f.T((165,108),'A',size=22,bold=True)
    if sol: f.T((165,128),'4가지',c=R,size=12,bold=True);f.T((165,170),'3가지',c=R,size=12,bold=True);f.T((60,125),'2가지',c=R,size=12,bold=True);f.T((270,125),'2가지',c=R,size=12,bold=True)
    return f.out()

def rhombus(sol):
    f=F(330,215,sol);O=P(165,107);A,C=P(165,10),P(165,205);Bp,D=P(35,107),P(295,107);f.center(A,Bp,C,D)
    if sol: f.shade([O,A,D],R,.18)
    f.poly([A,Bp,C,D]);f.L(A,C,dash=True);f.L(Bp,D,dash=True);f.ra(O,A,D,9)
    f.T((150,160),'16',size=13);f.T((90,95),'12',size=13)
    if sol: f.T((178,60),'8',c=R,bold=True);f.T((230,120),'6',c=R,bold=True);f.lab(A,D,'=10',c=R)
    return f.out()

def foldRT(sol):
    f=F(330,215,sol);C=P(40,195);A=P(40,195-6*24);Bp=P(40+8*24,195);D=P(40+(7/4)*24,195);M=mid(A,Bp)
    if sol: f.shade([A,C,D],R,.18)
    f.poly([A,Bp,C]);f.ra(C,A,Bp);f.L(D,M,c=K,dash=True);f.L(A,D,c=R if sol else K,dash=not sol)
    f.pt(A,'A');f.pt(Bp,'B');f.pt(C,'C');f.dot(D);f.pt(D,'D',(0,14));f.pt(M,'M',(8,-10))
    f.lab(A,C,'6',ref=(300,100));f.lab(C,Bp,'8',ref=(165,0),off=26);f.lab(C,D,v(('?','7/4'),sol),ref=(165,0))
    if sol: f.lab(A,D,'=25/4',c=R,ref=(0,300));f.lab(D,Bp,'=25/4',c=B,ref=(165,0))
    return f.out()

def innerSq(sol):
    f=F(330,235,sol);k=30;o=P(60,15)
    A=o;Bq=P(o[0]+7*k,o[1]);C=P(o[0]+7*k,o[1]+7*k);D=P(o[0],o[1]+7*k)
    p1=P(o[0]+3*k,o[1]);p2=P(o[0]+7*k,o[1]+3*k);p3=P(o[0]+4*k,o[1]+7*k);p4=P(o[0],o[1]+4*k)
    if sol: f.shade([p1,p2,p3,p4],R,.2)
    f.poly([A,Bq,C,D]);f.poly([p1,p2,p3,p4],w=2.2)
    f.lab(A,p1,'3',ref=(165,120));f.lab(p1,Bq,'4',ref=(165,120));f.lab(Bq,p2,'3',ref=(165,120));f.lab(p2,C,'4',ref=(165,120))
    f.T((165,125),'?' if not sol else '25',c=B if not sol else R,bold=True,size=16)
    if sol: f.lab(p1,p2,'=5',c=R,ref=(165,120))
    return f.out()

def poleFig(sol): return poles(sol,10,15,20,'6','8')
