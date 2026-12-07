# 문제 문장 일부 → 그림 (sol=False 문제, True 해설)
from figs2 import *
X=lambda q,a:(q,a)
Q={
# M01
'AD = 6, DB = 4, AE = x, EC = x − 1':lambda s:triDE(s,t=.6,AD='6',DB='4',AE=X('x','3'),EC=X('x − 1','2')),
'AD = 4, AB = 10, DE = x + 1':lambda s:triDE(s,t=.4,AD='4',AB='10',DE=X('x + 1','4'),BC=X('2x + 4','10')),
'AD : DB = 3 : 2, DE = 9':lambda s:triDE(s,t=.6,AD='3k',DB='2k',DE='9',BC=X('x','15')),
'AE = 6, EC = 4, DE = 12':lambda s:triDE(s,t=.6,AE='6',EC='4',DE='12',BC=X('x','20')),
'AD = 4, AB = 12, DE = 5':lambda s:ext(s,r=1/3,AD='4',AB='12',DE='5',BC=X('x','15')),
'AO = 6, OC = 9, AB = 8':lambda s:xshape(s,'6','9','8',X('x','12')),
'AB = 6 m, CD = 12 m':lambda s:poles(s,6,12,None,'4 m',None),
'l과 m 사이가 x, m과 n 사이가 x + 4':lambda s:par3(s,X('x','6'),X('x + 4','10'),'3','5'),
'AD = 5, BC = 11이고 AE : EB = 1 : 2':lambda s:trap(s,5,11,1,2,7,lab_m='1',lab_n='2'),
'AD = 7, BC = 13이다. AB, DC의 중점':lambda s:trapMid(s,7,13,'PQ','3'),
'AD : DB = 1 : 2이다. △ADE의 넓이가 8':lambda s:triDE(s,t=1/3,AD='1',DB='2'),
'AD = x, DB = 6, DE = 4, BC = 10':lambda s:triDE(s,t=.4,AD=X('x','4'),DB='6',DE='4',BC='10'),
'AB = 9, BC = 15, CA = 12':lambda s:triDE(s,t=2/3,AD='6',AB='9',BC='15',AC='12'),
'AE : ED = 2 : 1이고 BE와 대각선 AC':lambda s:pgE(s),
'EF // AB(F는 BC 위)':lambda s:triEF(s),
'AD = 3, DB = x, AE = 4.5, EC = 6':lambda s:triDE(s,t=3/7,AD='3',DB=X('x','4'),AE='4.5',EC='6'),
'AD : DB = 2 : 1이고 BE와 CD의 교점':lambda s:cross2(s,False),
'△FDE의 넓이가 8일 때':lambda s:cross2(s,True),
'AE : EB = 3 : 2, AD = 8, EF = 11':lambda s:trap(s,8,13,3,2,11,lab_m='3',lab_n='2',bc_lab=('x','13'),ef_lab='11'),
'AD = 5, DE = 4, BC = 10, AC = 15':lambda s:triDE(s,t=.4,AD='5',DE='4',BC='10',AC='15',EC=X('x','9')),
# M02
'AB = 10, BC = 14, CA = 12이고 AB, AC의 중점':lambda s:midT(s,BC='14'),
'MN = 2x − 1, BC = 3x + 4':lambda s:midT(s,MN='2x − 1',BC='3x + 4'),
'AC = 12, BD = 16인 사각형':lambda s:midQuad(s,12,16),
'가로 6, 세로 8인 직사각형의 각 변의 중점':lambda s:rectMid(s),
'세 변의 중점을 이어 만든 삼각형의 넓이가 5':lambda s:midTri(s,'','','',inner=('','','')),
'AG = 3x, GD = x + 2':lambda s:cen(s,'A',lab={'AG':'3x','GD':'x + 2'}),
'넓이가 60인 △ABC의 무게중심 G와 BC, CA의 중점':lambda s:cen(s,all3=True,shade=('GDCE',True)),
'△GAB와 △GBD의 넓이의 합':lambda s:cen(s,all3=True,shade=('GAB',True),shade2='GBD'),
'BC = 15일 때 EF':lambda s:cen(s,'A',parG=True,lab={'EF':X('x','10')}),
'넓이가 36인 △ABC의 무게중심 G를 지나고':lambda s:cen(s,'A',parG=True,shade=('AE2F2',False)) if False else cen(s,'A',parG=True),
'A(a, 3), B(1, b), C(4, −1)':None,
'A(2, 5), B(−1, −2), C(5, 0)':lambda s:coord(s,{'A':(2,5),'B':(-1,-2),'C':(5,0),**({'G':(2,1)} if s else {})},polys=['ABC'],rng=(-2,6,-3,6)),
'빗변 AB = 18이고 G가 무게중심':lambda s:rtcen18(s),
'BD = 24일 때 PQ':lambda s:pgram(s,24),
'BE = 18일 때 BG':lambda s:cen(s,'B',lab={'BG':X('','12'),'GE':X('','6')}),
'넓이가 40인 △ABC에서 BC의 중점을 D, AD의 중점':lambda s:midAD(s),
'AB = 10, MN = 7일 때 사각형 MBLN':lambda s:mbln(s),
'AD = 8, BC = 14이고 AB, DC의 중점':lambda s:trapMid(s,8,14,'PN','7'),
'△GBC의 넓이가 12':lambda s:cen(s,'',lab={'GA':''},shade=('GBC',True),sixth=True),
'AD = 27이고 G는':lambda s:gpLen(s),
# M03
'높이가 15인 원뿔을 꼭짓점에서 5인 곳':lambda s:cone_cut(s,15,5),
'6 cm인 두 지점':None,
'길이 1.2 m인 막대':lambda s:shadow(s,1.2,0.9,6,ans=8),
'눈높이 1.6 m, 사람과 거울 사이 2 m':lambda s:mirror(s,1.6,2,10,8),
'높이 12 cm의 원뿔 그릇에 물을 높이 6 cm':lambda s:cone_cut(s,12,6,water=True),
'AD : DB = 3 : 2이다. △ABC의 넓이가 50':lambda s:triDE(s,t=.6,AD='3',DB='2'),
'높이의 중점을 지나고 밑면에 평행한':lambda s:cone_cut(s,2,1),
'높이 4 m인 가로등에서 3 m':lambda s:lamp(s,4,1.6,3),
'피라미드의 그림자':None,
# M04
'직각을 낀 두 변의 길이가 9, 12':lambda s:rt(s,'12','9',X('x','15'),ratio=9/12),
'빗변의 길이가 25이고 한 변의 길이가 7':lambda s:rt(s,X('','24'),'7','25',ratio=7/24,area=True),
'대각선의 길이가 13이고 가로가 12':lambda s:rect(s,12,5,'13') if False else rect13(s),
'A(−2, 1), B(4, 9)':lambda s:coord(s,{'A':(-2,1),'B':(4,9)},segs=[('A','B')],rng=(-3,5,-1,10),extra=lambda f,M:(f.L(M((-2,1)),M((4,1)),c=R if s else K,dash=True),f.L(M((4,1)),M((4,9)),c=R if s else K,dash=True),f.T((M((1,1))[0],M((1,1))[1]+12),'6' if s else '',c=R,bold=True),f.T((M((4,5))[0]+12,M((4,5))[1]),'8' if s else '',c=R,bold=True))),
'세 변의 길이가 10, 10, 12':lambda s:isos2(s,10,12,8),
'길이 13 m인 사다리':lambda s:ladder(s,13,5),
'가로 3, 세로 4, 높이 12인 직육면체':lambda s:cuboid(s,3,4,12),
'AC = 6, BC = 8이고 C에서 AB에 내린 수선':lambda s:altitude(s,6,8),
'AB = 3, BC = 4이고, ∠ACD = 90°':lambda s:twoRt(s),
'AD = 6, BC = 12, AB = 8일 때 CD':lambda s:rtrap2(s),
'AD = 4, BC = 10, 높이가 4':lambda s:isoTrap2(s),
'두 대각선의 길이가 12, 16인 마름모':lambda s:rhombus(s),
'모선의 길이가 10, 밑면의 반지름이 6':lambda s:cone2(s,10,6,8),
'한 변 3인 정사각형, 높이 8':lambda s:boxNet(s,3,3,8),
'세 변의 길이가 13, 13, 10':lambda s:isos(s,13,10),
'A(1, 1), B(4, 5), C(8, 2)를 꼭짓점':lambda s:coord(s,{'A':(1,1),'B':(4,5),'C':(8,2)},polys=['ABC'],rng=(-1,9,-1,7)),
'꼭짓점 B가 A에 오도록 접었더니':lambda s:foldRT(s),
'한 변이 7인 정사각형 안에':lambda s:innerSq(s),
# M05
'오른쪽으로 3칸, 위로 3칸':lambda s:grid(s,3,3),
'일렬로 붙은 세 부분 A, B, C를 5가지':lambda s:strip5(s),
'A에서 B로 가는 길 3가지':lambda s:roads(s),
}
Q={k:v for k,v in Q.items() if v}

H={
'AD = 6, BC = 14이다. 두 대각선의 교점 O':lambda s:trapO(s,6,14,'21/5'),
'높이가 각각 10 m, 15 m인 막대':lambda s:poles(s,10,15,20,'6','8'),
'AD : DB = 1 : 2, E는 AC의 중점':lambda s:menel(s),
'AE : EB = 1 : 2이고 E를 지나 BC에 평행한 직선이 BD, AC':lambda s:trapGH(s,4,10,1,2,('8/3','2/3')),
'△ABC의 넓이가 175':lambda s:cross2(s,True,t=.4,labs=('2','3')),
'삼등분하는 점을 A쪽부터':lambda s:thirds(s),
'△ABP의 넓이가 12일 때 평행사변형':lambda s:pgM(s),
'BD : DC = 2 : 1이고 AD의 중점':lambda s:cevian(s,2,1,20),
'AD = x, BC = 2x + 3':lambda s:trap(s,7,17,2,3,11,lab_m='2',lab_n='3',ad_lab=('x','7'),bc_lab=('2x + 3','17'),ef_lab='11'),
'AB = 8, BC = 12, CA = 10이다. DE // BC':lambda s:triDE(s,t=5/6,AB='8',BC='12',AC='10',AD=X('x','20/3')),
'넓이가 90인 △ABC의 무게중심 G':lambda s:cen(s,'A',parG=True,shade=('AE2F2',False)) if False else cen(s,'A',parG=True),
'두 대각선의 길이가 10, 16이고 서로 수직':lambda s:perpQuad(s,10,16),
'AD = 6, BC = 16일 때 PQ':lambda s:trapMid(s,6,16,'PQ','5'),
'AC = 6, BC = 8이고 G가 무게중심':lambda s:rtcen68(s),
'△GDE의 넓이가 3':lambda s:cen(s,'AB',lab={},shade=('GDE',True),shade2='GAB',de=True) if False else gde(s),
'AD = 54일 때 G₁G₂':lambda s:nested(s),
'AD의 중점을 E라 하고 BE의 연장선이 AC와 만나는 점을 F라 하자. AC = 15':lambda s:cevian(s,1,1,15),
'G를 지나고 BC에 평행한 직선이 AB와 만나는 점을 E라 할 때 △GEB':lambda s:geb(s),
'오각형 PMCNQ':lambda s:pgram(s,'') if False else pent(s),
'△AG′C의 넓이':lambda s:gprime(s),
'높이 6 m인 가로등에서 8 m':lambda s:lamp(s,6,1.5,8,6),
'높이 4 cm까지 넣었더니 10 mL':lambda s:cone_cut(s,12,4,water=True),
'높이를 삼등분하는 두 평면':lambda s:cone_cut(s,9,3,three=True),
'사등분하는 점을 지나고':lambda s:strips(s),
'수면의 높이가 처음의 2/3':lambda s:cone_cut(s,3,2,water=True),
'건물에서 12 m 떨어진 담장':lambda s:shadow(s,1,0.8,12,wall=2,ans=17),
'AB = 7, BC = 24, AD = 20':lambda s:quadRR(s,7,24,20,'15'),
'AB = 6, BC = 10인 직사각형 ABCD를 선분 AE':lambda s:fold2(s),
'한 변 4인 정사각형이고 높이가 6':lambda s:boxNet(s,4,4,6),
'A(1, 3), B(7, 5)':lambda s:reflect(s),
'13, 14, 15':lambda s:tri131415(s),
'AH = 9, BH = 16':lambda s:rtH(s,{'AH':'9','BH':'16','CH':X('','12')}),
'AC = 15, BC = 20이고 C에서':lambda s:rtH(s,{'AC':'15','BC':'20','AH':X('x','9')}),
'모선의 길이가 17':lambda s:cone2(s,17,8,15),
'AB = DC = 10인 등변사다리꼴':lambda s:isoTrap(s),
'길이 25 m인 사다리':lambda s:ladder2(s),
'P 지점을 지나지 않는':lambda s:gridBlock(s,4,3,(2,1)),
'가운데 영역 A를':lambda s:mapColor(s),
}

# ----- 보조 그림 -----
def cross2(s,area,t=2/3,labs=('2','1')):
    f=F(330,235,s);A,Bp,C=P(165,22),P(40,200),P(300,200);f.center(A,Bp,C)
    D=lerp(A,Bp,t);E=lerp(A,C,t);X_=inter(D,C,Bp,E)
    if s: f.shade([D,E,X_],R,.2);f.shade([Bp,C,X_],B,.12)
    f.poly([A,Bp,C]);f.L(D,E);f.L(Bp,E);f.L(C,D);f.par(D,E,at=.25);f.par(Bp,C,at=.2)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n)
    f.pt(D,'D',(-13,0));f.pt(E,'E',(13,0));f.pt(X_,'F',(0,15))
    f.lab(A,D,labs[0]);f.lab(D,Bp,labs[1])
    return f.out()
def rectMid(s):
    f=F(330,210,s);A,Bp,C,D=P(60,20),P(60,195),P(270,195),P(270,20);f.center(A,Bp,C,D)
    Pm,Q,Rm,S=mid(A,Bp),mid(Bp,C),mid(C,D),mid(D,A)
    f.poly([A,Bp,C,D]);f.poly([Pm,Q,Rm,S],w=2.2,stroke=R if s else K);f.L(A,C,dash=True,c=B if s else '#999',w=1.1)
    f.lab(Bp,C,'6');f.lab(A,Bp,'8')
    if s: f.T((mid(A,C)[0]+16,mid(A,C)[1]-4),'10',c=B,bold=True);f.lab(Pm,Q,'=5',c=R,ref=(165,107))
    return f.out()
def rtcen18(s):
    f=F(330,215,s);C=P(50,195);A=P(50,40);B_=P(290,195);M=mid(A,B_);G=lerp(C,M,2/3);f.center(A,B_,C)
    f.poly([A,B_,C]);f.ra(C,A,B_);f.L(C,M);f.dot(M);f.pt(M,'M',(8,-12));f.dot(G,R if s else K);f.pt(G,'G',(6,12))
    f.pt(A,'A',(-12,-4));f.pt(B_,'B',(10,10));f.pt(C,'C',(-12,10));f.dim(A,B_,'18',off=28)
    if s: f.L(C,G,c=R,w=3);f.T((112,186),'CG = 6',c=R,bold=True,size=12);f.T((235,178),'CM = 9',c=B,bold=True,size=12)
    return f.out()
def rtcen68(s):
    f=F(330,215,s);C=P(50,195);A=P(50,195-6*22);B_=P(50+8*22,195);M=mid(A,B_);G=lerp(C,M,2/3);f.center(A,B_,C)
    f.poly([A,B_,C]);f.ra(C,A,B_);f.L(C,M);f.dot(M);f.pt(M,'M',(8,-12));f.dot(G,R if s else K);f.pt(G,'G',(6,12))
    f.pt(A,'A',(-12,-4));f.pt(B_,'B',(10,10));f.pt(C,'C',(-12,10));f.lab(A,C,'6');f.lab(C,B_,'8')
    if s: f.L(C,G,c=R,w=3);f.lab(A,B_,'=10',c=B);f.T((260,60),'CM = 5, CG = 10/3',c=R,bold=True,size=12,anchor='end')
    return f.out()
def midAD(s):
    f=F(330,230,s);A,Bp,C=P(150,22),P(35,200),P(300,200);D=mid(Bp,C);E=mid(A,D);f.center(A,Bp,C)
    if s: f.shade([E,Bp,D],R,.2);f.shade([A,Bp,E],B,.1)
    f.poly([A,Bp,C]);f.L(A,D);f.L(Bp,E);f.tick(Bp,D);f.tick(D,C);f.tick(A,E,2);f.tick(E,D,2)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n)
    f.dot(D);f.pt(D,'D',(0,14));f.dot(E);f.pt(E,'E',(13,0))
    return f.out()
def mbln(s):
    f=F(330,230,s);A,Bp,C=P(150,22),P(35,200),P(300,200);f.center(A,Bp,C);M,N,Lp=mid(A,Bp),mid(A,C),mid(Bp,C)
    if s: f.shade([M,Bp,Lp,N],R,.15)
    f.poly([A,Bp,C]);f.L(M,N);f.L(N,Lp);f.par(M,N);f.par(Bp,C,at=.3);f.par(A,Bp,2,at=.3);f.par(N,Lp,2);f.tick(A,M);f.tick(M,Bp)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n)
    f.pt(M,'M',(-14,0));f.pt(N,'N',(14,0));f.pt(Lp,'L',(0,14));f.lab(M,N,'7',ref=(150,300));f.dim(A,Bp,'10',off=28)
    if s: f.lab(Bp,Lp,'=7',ref=A,c=R)
    return f.out()
def rect13(s):
    f=F(330,200,s);k=18;A,Bp,C,D=P(50,30),P(50,30+5*k),P(50+12*k,30+5*k),P(50+12*k,30);f.center(A,Bp,C,D)
    if s: f.shade([A,Bp,C],R,.14)
    f.poly([A,Bp,C,D]);f.L(A,C,w=2);f.ra(Bp,A,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n)
    f.lab(Bp,C,'12');f.lab(A,C,'13',ref=(400,0));f.lab(A,Bp,v(('?','5'),s))
    return f.out()
def isos2(s,side,base,h):
    f=F(330,230,s);A,Bp,C=P(165,25),P(55,195),P(275,195);H=mid(Bp,C);f.center(A,Bp,C)
    if s: f.shade([A,Bp,H],R,.15)
    f.poly([A,Bp,C]);f.L(A,H,dash=True,c=R if s else K);f.ra(H,A,C)
    f.pt(A,'A');f.pt(Bp,'B');f.pt(C,'C');f.pt(H,'H',(0,14));f.lab(A,Bp,str(side));f.lab(A,C,str(side));f.dim(Bp,C,str(base),off=30)
    if s: f.lab(Bp,H,f'={base//2}',c=R,ref=A,off=12);f.T((A[0]+14,(A[1]+H[1])/2),str(h),c=R,bold=True)
    return f.out()
def rtrap2(s):
    f=F(330,215,s);k=17;A=P(40,30);D=P(40+6*k,30);Bp=P(40,30+8*k);C=P(40+12*k,30+8*k);H=P(D[0],Bp[1])
    if s: f.shade([D,H,C],R,.15);f.L(D,H,c=R,dash=True);f.ra(H,D,C,8);f.pt(H,'H',(0,14),c=R);f.lab(H,C,'=6',c=R,ref=(0,0));f.lab(D,H,'=8',c=R,ref=(400,0))
    f.poly([A,Bp,C,D]);f.ra(Bp,A,C);f.ra(A,Bp,D)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n,(-12,-8) if n=='A' else (-12,10) if n=='B' else (12,10) if n=='C' else (10,-10))
    f.lab(A,D,'6',ref=(170,300));f.lab(Bp,C,'12',ref=(170,0),off=22 if s else 13);f.lab(A,Bp,'8',ref=(400,100));f.lab(D,C,v(('?','10'),s),ref=(0,300))
    return f.out()
def isoTrap2(s):
    f=F(330,200,s);k=24;Bp=P(45,170);C=P(45+10*k,170);A=P(45+3*k,170-4*k);D=P(45+7*k,170-4*k);H=P(A[0],170)
    if s: f.shade([A,Bp,H],R,.15);f.lab(Bp,H,'=3',c=R,ref=(170,0))
    f.L(A,H,c=R if s else K,dash=True);f.ra(H,A,C,7)
    f.poly([A,Bp,C,D]);f.par(A,D);f.par(Bp,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n,(-10,-8) if n=='A' else (-10,10) if n=='B' else (10,10) if n=='C' else (10,-8))
    f.lab(A,D,'4',ref=(170,300));f.lab(Bp,C,'10',ref=(170,0),off=22 if s else 13);f.T((A[0]+12,(A[1]+170)/2),'4',c=R if s else K,bold=s)
    if s: f.lab(A,Bp,'=5',c=R);f.lab(D,C,'=5',c=R)
    return f.out()
def cone2(s,l,r,h):
    f=F(330,225,s);apex=P(165,20);bl,br=P(75,190),P(255,190);c=P(165,190)
    if s: f.shade([apex,c,br],R,.15)
    f.L(apex,bl);f.L(apex,br);f.ell(c,90,18);f.L(apex,c,dash=True,c=R if s else K);f.L(c,br,dash=True);f.ra(c,apex,br,8)
    f.lab(apex,br,str(l),ref=(0,300));f.lab(c,br,str(r),ref=(165,0),off=10);f.T((150,105),'h' if not s else str(h),c=B if not s else R,it=not s,bold=s)
    return f.out()
def strip5(s):
    f=F(330,120,s)
    for i,n in enumerate('ABC'):
        x=40+i*85;f.poly([P(x,25),P(x+85,25),P(x+85,85),P(x,85)],w=2);f.T((x+42,55),n,size=20,bold=True)
        if s: f.T((x+42,100),['5가지','4가지','4가지'][i],c=R,size=13,bold=True)
    return f.out()
def roads(s):
    f=F(330,170,s);A,Bq,C=P(40,110),P(165,40),P(290,110)
    for p,n in((A,'A'),(Bq,'B'),(C,'C')): f.circ(p,16,fill='#fff',w=2);f.T(p,n,size=16,bold=True)
    for d in (-14,0,14): f.path(f'M{A[0]+12},{A[1]-10} Q{(A[0]+Bq[0])/2+d},{(A[1]+Bq[1])/2+d-6} {Bq[0]-14},{Bq[1]+6}',c=B if s else K,w=1.6)
    for d in (-8,8): f.path(f'M{Bq[0]+14},{Bq[1]+6} Q{(Bq[0]+C[0])/2+d},{(Bq[1]+C[1])/2+d-6} {C[0]-12},{C[1]-10}',c=B if s else K,w=1.6)
    for d in (16,34): f.path(f'M{A[0]+14},{A[1]+8} Q165,{A[1]+d+20} {C[0]-14},{C[1]+8}',c=R if s else K,w=1.6)
    f.T((95,62),'3',size=13);f.T((240,62),'2',size=13);f.T((165,158),'2',size=13)
    if s: f.T((165,90),'3 × 2 + 2 = 8',c=R,bold=True,size=13)
    return f.out()
def pgM(s):
    f=F(340,210,s);A,Bp,C,D=P(90,30),P(30,180),P(260,180),P(320,30);f.center(A,Bp,C,D);M=mid(Bp,C);Pp=inter(A,M,Bp,D)
    if s: f.shade([A,Bp,Pp],R,.2);f.shade([A,Pp,D],B,.12)
    f.poly([A,Bp,C,D]);f.L(A,M);f.L(Bp,D);f.tick(Bp,M);f.tick(M,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n)
    f.dot(M);f.pt(M,'M',(0,14));f.dot(Pp);f.pt(Pp,'P',(-4,14))
    f.T((mid(A,Bp)[0]+30,mid(A,Bp)[1]+12),'12',c=R if s else K,bold=True,size=13)
    if s: f.T((lerp(Bp,D,.17)[0],lerp(Bp,D,.17)[1]-10),'1',c=R,bold=True);f.T((lerp(Bp,D,.66)[0],lerp(Bp,D,.66)[1]-10),'2',c=B,bold=True)
    return f.out()
def gde(s):
    f=F(330,235,s);A,Bp,C=P(150,22),P(35,200),P(300,200);D,E=mid(Bp,C),mid(C,A);G=((A[0]+Bp[0]+C[0])/3,(A[1]+Bp[1]+C[1])/3);f.center(A,Bp,C)
    f.shade([G,D,E],R,.3)
    if s: f.shade([G,A,Bp],B,.15)
    f.poly([A,Bp,C]);f.L(A,D);f.L(Bp,E);f.L(D,E,c=R if s else K);f.tick(Bp,D);f.tick(D,C);f.tick(C,E,2);f.tick(E,A,2)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n)
    f.dot(D);f.pt(D,'D',(0,14));f.dot(E);f.pt(E,'E',(13,0));f.dot(G);f.pt(G,'G',(-14,-2))
    if s: f.T((150,150),'12',c=B,bold=True);f.T((G[0]+30,G[1]+12),'3',c=R,bold=True)
    return f.out()
def nested(s):
    f=F(330,240,s);A,Bp,C=P(150,22),P(35,215),P(300,215);D=mid(Bp,C);G=lerp(A,D,2/3);G1=lerp(G,D,2/3);G2=lerp(G1,D,2/3)
    f.poly([A,Bp,C]);f.L(A,D);f.L(G,Bp,dash=True,w=1);f.L(G,C,dash=True,w=1);f.L(G1,Bp,dash=True,w=1,c='#999');f.L(G1,C,dash=True,w=1,c='#999');f.tick(Bp,D);f.tick(D,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n,(0,-13) if n=='A' else (-10,10) if n=='B' else (10,10))
    f.dot(D);f.pt(D,'D',(0,14));f.dot(G);f.pt(G,'G',(13,-2));f.dot(G1);f.pt(G1,'G₁',(16,0));f.dot(G2);f.pt(G2,'G₂',(16,4))
    f.T((A[0]-28,(A[1]+D[1])/2),'54',size=14)
    if s: f.L(G1,G2,c=R,w=3.5);f.T((G1[0]-22,(G1[1]+G2[1])/2),'4',c=R,bold=True);f.T((G[0]-24,(G[1]+G1[1])/2),'12',c=B,bold=True,size=12)
    return f.out()
def geb(s):
    f=F(330,235,s);A,Bp,C=P(150,22),P(35,200),P(300,200);D=mid(Bp,C);G=lerp(A,D,2/3);E=lerp(A,Bp,2/3);f.center(A,Bp,C)
    if s: f.shade([A,Bp,G],B,.12)
    f.shade([G,E,Bp],R,.28)
    f.poly([A,Bp,C]);f.L(A,D);f.L(G,Bp);f.L(E,G,c=R if s else K);f.par(E,G);f.par(Bp,C,at=.75);f.tick(Bp,D);f.tick(D,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n)
    f.dot(D);f.pt(D,'D',(0,14));f.dot(G);f.pt(G,'G',(13,-2));f.pt(E,'E',(-13,0))
    if s: f.lab(A,E,'=2',c=R);f.lab(E,Bp,'=1',c=R)
    return f.out()
def pent(s):
    f=F(340,215,s);A,Bp,C,D=P(90,30),P(30,190),P(260,190),P(320,30);f.center(A,Bp,C,D);M,N=mid(Bp,C),mid(C,D);Pp=lerp(Bp,D,1/3);Q=lerp(Bp,D,2/3)
    f.shade([Pp,M,C,N,Q],R,.22)
    if s: f.shade([A,Bp,Pp],B,.1);f.shade([A,Pp,Q],B,.18);f.shade([A,Q,D],B,.1)
    f.poly([A,Bp,C,D]);f.L(Bp,D);f.L(A,M);f.L(A,N);f.tick(Bp,M);f.tick(M,C);f.tick(C,N,2);f.tick(N,D,2)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n)
    f.dot(M);f.pt(M,'M',(0,14));f.dot(N);f.pt(N,'N',(14,0));f.dot(Pp);f.pt(Pp,'P',(-6,14));f.dot(Q);f.pt(Q,'Q',(8,14))
    if s: f.T((95,135),'8',c=B,bold=True);f.T((165,85),'8',c=B,bold=True);f.T((240,60),'8',c=B,bold=True);f.T((110,178),'4',c=B,bold=True);f.T((285,95),'4',c=B,bold=True)
    return f.out()
def thirds(s):
    f=F(330,235,s);A,Bp,C=P(165,22),P(40,198),P(300,198);f.center(A,Bp,C)
    D,Fm=lerp(A,Bp,1/3),lerp(A,Bp,2/3);E,G=lerp(A,C,1/3),lerp(A,C,2/3)
    f.shade([D,Fm,G,E],R,.25)
    if s: f.shade([A,D,E],B,.15)
    f.poly([A,Bp,C]);f.L(D,E);f.L(Fm,G);f.par(D,E,at=.8);f.par(Fm,G,at=.8);f.par(Bp,C,at=.8)
    f.tick(A,D);f.tick(D,Fm);f.tick(Fm,Bp)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n)
    f.pt(D,'D',(-13,0));f.pt(Fm,'F',(-13,0));f.pt(E,'E',(13,0));f.pt(G,'G',(13,0))
    if s: f.T((165,62),'9',c=B,bold=True);f.T((165,107),'27',c=R,bold=True);f.T((165,170),'45',c=K,bold=True)
    return f.out()
def gprime(s):
    f=F(330,235,s);A,Bp,C=P(150,22),P(35,205),P(300,205);D=mid(Bp,C);G=lerp(A,D,2/3);G2=lerp(G,D,2/3)
    if s: f.shade([A,G,C],B,.15);f.shade([G,G2,C],R,.25)
    f.poly([A,Bp,C]);f.L(A,D);f.L(G,Bp,dash=True);f.L(G,C,dash=True);f.L(G2,C,c=R if s else K);f.L(A,C);f.tick(Bp,D);f.tick(D,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n,(0,-13) if n=='A' else (-10,10) if n=='B' else (10,10))
    f.dot(D);f.pt(D,'D',(0,14));f.dot(G);f.pt(G,'G',(-14,0));f.dot(G2,R);f.pt(G2,'G′',(-16,4),c=R)
    return f.out()

def gpLen(s):
    f=F(330,240,s);A,Bp,C=P(150,22),P(35,215),P(300,215);D=mid(Bp,C);G=lerp(A,D,2/3);G1=lerp(G,D,2/3)
    f.poly([A,Bp,C]);f.L(A,D);f.L(G,Bp,dash=True,w=1);f.L(G,C,dash=True,w=1);f.tick(Bp,D);f.tick(D,C)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n,(0,-13) if n=='A' else (-10,10) if n=='B' else (10,10))
    f.dot(D);f.pt(D,'D',(0,14));f.dot(G);f.pt(G,'G',(13,-2));f.dot(G1,R if s else K);f.pt(G1,'G′',(16,0))
    f.T((A[0]-28,(A[1]+D[1])/2),'27',size=14)
    if s: f.L(A,G1,c=R,w=3);f.T((A[0]+26,(A[1]+G1[1])/2),'24',c=R,bold=True);f.T((G1[0]-14,(G1[1]+D[1])/2+2),'3',c=B,bold=True,size=12);f.T((G[0]-16,G[1]+2),'',size=1)
    return f.out()
