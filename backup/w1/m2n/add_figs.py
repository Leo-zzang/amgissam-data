# 그림 보강 (2026-12-07 형님: "그림이 너무 없다") — 문제 앞부분으로 찾아 붙인다
from gfig import *
from fx import triDE, trap, cone_cut, rt, rect, par3, cen
import math
def tri3(a,b,c,B=(30,200),k=20):
    """BC=a, CA=b, AB=c → A,B,C (B 왼쪽, C 오른쪽)"""
    Bx,By=B;C=(Bx+a*k,By);x=(c*c-b*b+a*a)/(2*a);y=math.sqrt(max(c*c-x*x,0))
    return (Bx+x*k,By-y*k),B,C
def inc(A,Bp,C):
    a=math.dist(Bp,C);b=math.dist(A,C);c=math.dist(A,Bp);s=a+b+c
    return ((a*A[0]+b*Bp[0]+c*C[0])/s,(a*A[1]+b*Bp[1]+c*C[1])/s)
def cent(*p): return (sum(x for x,y in p)/len(p),sum(y for x,y in p)/len(p))
def T0(): return (150,20),(30,200),(300,200)
FIG={}
def fg(key):
    def d(fn): FIG[key]=fn; return fn
    return d
# ───────── M01 ─────────
FIG['△ABC에서 점 D, E가 각각 AB, AC 위에 있을 때']=lambda s:triDE(s,t=.6,par=False,shade=False)
@fg('두 선분 BD와 CE가 점 A에서 만나고 BC // ED')
def _(s):
    A=(165,85);E=(125,30);D=(215,30);C=(A[0]+2*(A[0]-E[0]),A[1]+2*(A[1]-E[1]));Bp=(A[0]+2*(A[0]-D[0]),A[1]+2*(A[1]-D[1]))
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E),seg=['BD','CE','BC','ED'],par=['ED','BC'],lab={'AE':'4','AC':'8','AD':'5','AB':('x','10'),'ED':'6','BC':('y','12')},shade=['AED','ABC'],h=215)
@fg('△ABC에서 점 D는 AB 위, 점 E는 AC 위, 점 F는 AC의 연장선 위')
def _(s):
    A,Bp,C=(120,15),(30,150),(220,150);F=(270,217.5);D=lerp(A,Bp,2/3);E=lerp(A,C,2/3)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=F),poly=['ABC'],seg=['DE','DC','BF','CF'],par=['DE','BC'],lab={'CF':'5'},txt=[((250,120),'AC = 10','#222')],h=235)
@fg('점 I는 △ABC의 내심이고 AI의 연장선이 BC와 만나는 점을 D')
def _(s):
    A,Bp,C=tri3(7,8,6,(45,200),33);I=inc(A,Bp,C);D=lerp(Bp,C,3/7)
    return G(s,dict(A=A,B=Bp,C=C,I=I,D=D),poly=['ABC'],seg=['AD','BI'],dots=['I'],lab={'AB':'6','BC':'7','CA':'8'},red=['AD'],off={'I':(14,-4),'D':(0,15)})
@fg('세 직선 l, m, n이 평행하고 세 직선 p, q, r가')
def _(s):
    f=F(330,220,s);ys=[30,95,200]
    for y,n in zip(ys,'lmn'): f.L(P(10,y),P(305,y));f.T((318,y),n,it=True,size=14)
    for (x0,x1),nm,(a,b) in zip([(40,90),(150,170),(290,230)],'pqr',[('3','5'),('x','10'),('6','y')]):
        p=[P(x0+(x1-x0)*(y-ys[0])/(ys[2]-ys[0]),y) for y in ys];f.L(P(p[0][0]-(x1-x0)*.1,12),P(p[2][0]+(x1-x0)*.1,215))
        for q in p: f.dot(q)
        f.lab(p[0],p[1],v((a,{'x':'6','y':'10'}.get(a,a)) if a in 'xy' else a,s),ref=(400,100));f.lab(p[1],p[2],v((b,{'x':'6','y':'10'}.get(b,b)) if b in 'xy' else b,s),ref=(400,100));f.T((p[0][0]-6,8),nm,it=True,size=13)
    return f.out()
@fg('AB // EF // DC이고 점 E는 AC와 BD의 교점')
def _(s):
    Bp,C=(40,200),(300,200);A=(40,100);D=(300,50);E=X((A,C),(Bp,D));Fp=(E[0],200)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp),seg=['AB','DC','BC','AC','BD','EF'],par=['AB','EF','DC'],lab={'AB':'10','DC':'15','EF':('x','6')},red=['EF'],off={'E':(0,-14)})
@fg('△ABC에서 DE // BC이고, 점 A와 BC 위의 점 G를 이은 선분이 DE와 F')
def _(s):
    A,Bp,C=T0();Gp=lerp(Bp,C,.4);D=lerp(A,Bp,.6);E=lerp(A,C,.6);Fp=X((D,E),(A,Gp))
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp,G=Gp),poly=['ABC'],seg=['DE','AG'],par=['DE','BC'],lab={'DF':'6','BG':'10','GC':'15','FE':('?','9')},off={'F':(8,-12),'G':(0,15)})
@fg('사다리꼴 ABCD(AD // BC)에서 AD // EF // BC, AE : EB = 2 : 1이다. EF가 대각선')
def _(s):
    A,D,Bp,C=(114,40),(226,40),(30,200),(310,200);E=lerp(A,Bp,2/3);Fp=lerp(D,C,2/3);Pp=X((E,Fp),(Bp,D));Q=X((E,Fp),(A,C))
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp,P=Pp,Q=Q),poly=['ABCD'],seg=['EF','BD','AC'],red=['PQ'],par=['AD','BC'],lab={'AD':'6','BC':'15'},off={'P':(-4,-14),'Q':(4,-14)})
@fg('△ABC에서 AD는 ∠A의 이등분선이고, 점 C를 지나 AD에 평행한 직선')
def _(s):
    A,Bp,C=tri3(10,6,9,(30,235),13);D=lerp(Bp,C,.6);E=X((Bp,A),(C,(C[0]+D[0]-A[0],C[1]+D[1]-A[1])))
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E),poly=['ABC'],seg=['AD','AE','EC'],par=['AD','EC'],lab={'AB':'9','AC':'6','AE':('?','6')},shade=['AEC'],off={'D':(0,15)},h=250)
def bx(s,ab,ac,bc,ans=None,k=18):
    A,Bp,C=tri3(bc,ac,ab,(25,190),k);d=bc*ab/(ab+ac);D=lerp(Bp,C,d/bc);ce=bc*ac/(ab-ac);E=(C[0]+ce*k,190)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E),poly=['ABC'],seg=['AD','AE','CE'],lab={'AB':str(ab),'AC':str(ac),'BC':str(bc)},red=['AD','AE'],w=max(330,E[0]+25),off={'D':(0,15),'E':(0,15),'C':(0,15)})
FIG['△ABC에서 AD는 ∠A의 이등분선, AE는 ∠A의 외각의 이등분선이고 D, E는']=lambda s:bx(s,6,4,5,k=20)
FIG['△ABC에서 AD는 ∠A의 이등분선, AE는 ∠A의 외각의 이등분선(E는']=lambda s:bx(s,10,6,8,k=13)
def trapm(s,ad,bc,mn,tk=True,diag=False,ex=None,r=None):
    num=lambda t:float(t[1] if isinstance(t,tuple) else t) if t else None
    w=280*(r or num(ad)/num(bc));A,D,Bp,C=(170-w/2,40),(170+w/2,40),(30,200),(310,200);M,N=mid(A,Bp),mid(D,C)
    lab={'AD':ad,'BC':bc,'MN':mn};lab={k:v for k,v in lab.items() if v}
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=M,F=N) if ex=='EF' else dict(A=A,B=Bp,C=C,D=D,M=M,N=N),poly=['ABCD'],seg=['EF' if ex=='EF' else 'MN'],tick=[('A'+('E' if ex=='EF' else 'M'),1),(('E' if ex=='EF' else 'M')+'B',1),('D'+('F' if ex=='EF' else 'N'),2),(('F' if ex=='EF' else 'N')+'C',2)],par=['AD','BC'],lab={(k.replace('MN','EF') if ex=='EF' else k):v for k,v in lab.items()})
FIG['사다리꼴 ABCD(AD // BC)에서 AB, DC의 중점 E, F를 이은 선분이 EF이다. AD = 7']=lambda s:trapm(s,'7',('x','13'),'10',ex='EF')
FIG['사다리꼴 ABCD에서 AD // EF // BC이고 2AE = EB이다.']=lambda s:trap(s,4,10,1,2,6,lab_m='1',lab_n='2',bc_lab=('x','10'),ef_lab='6')
@fg('△ABC에서 BE, CD는 각각 ∠B, ∠C의 이등분선')
def _(s):
    A,Bp,C=tri3(12,8,12,(40,200),20);E=mid(A,C);D=lerp(A,Bp,.4)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E),poly=['ABC'],seg=['BE','CD'],tick=[('AE',1),('EC',1)],lab={'AE':'4','BC':'12','AD':('x','4.8')})
FIG['세 평행선 l, m, n이 두 직선과 만난다. 한 직선 위의 두 선분의 길이가 4, 6']=lambda s:par3(s,'4','6','?','?')
@fg('△ABC에서 AD : DB = 3 : 2인 점 D를 AB 위에 잡고')
def _(s):
    A,Bp,C=T0();D=lerp(A,Bp,.6);E=lerp(A,C,.6);Fp=lerp(Bp,C,.6)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp),poly=['ABC'],seg=['DE','EF'],par=['DE','BC'],lab={'BC':'20','FC':('?','8')},shade=['DBFE'],off={'F':(0,15)})
@fg('△ABC에서 AD는 ∠A의 이등분선이고, D를 지나 AC에 평행한 직선이 AB와')
def _(s):
    A,Bp,C=tri3(6,4,6,(30,200),45);D=lerp(Bp,C,.6);E=lerp(Bp,A,.6)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E),poly=['ABC'],seg=['AD','DE'],par=['DE','AC'],lab={'AB':'6','AC':'4'},shade=['BDE','ADC'],off={'D':(0,15)})
@fg('AD // BC인 사다리꼴 ABCD의 두 대각선의 교점을 O라 하자. AD = 4, BC = 10')
def _(s):
    A,D,Bp,C=(114,40),(226,40),(30,200),(310,200);O=X((A,C),(Bp,D))
    return G(s,dict(A=A,B=Bp,C=C,D=D,O=O),poly=['ABCD'],seg=['AC','BD'],par=['AD','BC'],shade=['AOD','ABO','BCO'],lab={'AD':'4','BC':'10'},off={'O':(0,-14)})
FIG['사다리꼴 ABCD에서 AD // EF // BC이고 AE : EB = 3 : 1이다.']=lambda s:trap(s,6,14,3,1,12,lab_m='3',lab_n='1')
@fg('△ABC에서 AB를 삼등분하는 점 D, F')
def _(s):
    A,Bp,C=T0();D,Fp=lerp(A,Bp,1/3),lerp(A,Bp,2/3);E,Gp=lerp(A,C,1/3),lerp(A,C,2/3)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp,G=Gp),poly=['ABC'],seg=['DE','FG'],par=['DE','FG','BC'],tick=[('AD',1),('DF',1),('FB',1)],shade=['DFGE'])
FIG['사다리꼴 ABCD에서 AD // EF // BC이고 AE : EB = 3 : 2이다.']=lambda s:trap(s,8,13,3,2,11,lab_m='3',lab_n='2',bc_lab=('x','13'),ef_lab='11')
# ───────── M02 ─────────
@fg('△ABC의 세 변의 중점을 D, E, F라 하자. DE = 7')
def _(s):
    A,Bp,C=(140,22),(40,198),(300,198);D,E,Fp=mid(A,Bp),mid(Bp,C),mid(C,A)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp),poly=['ABC','DEF'],tick=[('AD',1),('DB',1),('BE',2),('EC',2),('CF',3),('FA',3)],lab={'DE':'7','EF':'8','FD':'10'},off={'E':(0,15)})
FIG['AD // BC인 사다리꼴 ABCD에서 AB, DC의 중점을 M, N이라 하자. AD = 8']=lambda s:trapm(s,'8','14',('x','11'))
def rtc(s,hyp,ans):
    C,A,Bp=(50,200),(50,40),(300,200);M=mid(A,Bp);Gp=cent(A,Bp,C)
    return G(s,dict(A=A,B=Bp,C=C,M=M,G=Gp),poly=['ABC'],seg=['CM'],ra=[('C','A','B')],dots=['G'],lab={'AB':hyp,'CG':('x',ans)},tick=[('AM',1),('MB',1)],off={'G':(12,10),'M':(12,-6)})
FIG['∠C = 90°인 직각삼각형 ABC에서 AB = 12이고 점 G는 무게중심']=lambda s:rtc(s,'12','4')
FIG['∠C = 90°인 직각삼각형 ABC에서 AB = 10이고 점 G는 무게중심']=lambda s:rtc(s,'10','10/3')
@fg('△ABC와 △DBC가 BC를 공유한다')
def _(s):
    Bp,C,A,D=(40,120),(300,120),(140,20),(200,222);E,Fp,Gp,H=mid(A,Bp),mid(A,C),mid(D,Bp),mid(D,C)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp,G=Gp,H=H),poly=['ABC','DBC'],seg=['EF','GH'],red=['EF','GH'],lab={'BC':'14'},h=240)
def tris(s,lab):
    A,Bp,C=T0();E,Fp=lerp(A,Bp,1/3),lerp(A,Bp,2/3);D=mid(Bp,C);Pp=X((C,E),(A,D))
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp,P=Pp),poly=['ABC'],seg=['CE','AD'],dash=['FD'],red=['FD'],tick=[('AE',1),('EF',1),('FB',1),('BD',2),('DC',2)],lab=lab,off={'P':(12,-8),'D':(0,15)})
FIG['△ABC에서 두 점 E, F는 AB의 삼등분점']=lambda s:tris(s,{'EP':'3'})
FIG['△ABC에서 AB의 삼등분점을 A에 가까운 쪽부터 E, F라 하고 BC의 중점을 D라 하자. CE와 AD의 교점을 P라 하고 CP = 9']=lambda s:tris(s,{'CP':'9'})
@fg('△ABC에서 D는 AB의 중점이고 DE // BC, DF // AC')
def _(s):
    A,Bp,C=T0();D,E,Fp=mid(A,Bp),mid(A,C),mid(Bp,C)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp),poly=['ABC'],seg=['DE','DF'],par=['DE','BC'],tick=[('AD',1),('DB',1)],lab={'DE':'6','EC':''},txt=[((262,110),'AC = 14','#222')],off={'F':(0,15)})
@fg('AD // BC인 등변사다리꼴 ABCD에서 네 변의 중점을 이은 사각형을 EFGH')
def _(s):
    A,D,Bp,C=(110,40),(230,40),(40,200),(300,200);E,Fp,Gp,H=mid(A,Bp),mid(Bp,C),mid(C,D),mid(D,A)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp,G=Gp,H=H),poly=['ABCD','EFGH'],dash=['AC','BD'],par=['AD','BC'],off={'F':(0,15),'H':(0,-14)})
FIG['AD // BC인 사다리꼴 ABCD에서 AB, DC의 중점을 M, N이라 하자. MN = 17']=lambda s:trapm(s,('x','10'),'24','17')
@fg('AD // BC인 사다리꼴 ABCD에서 두 대각선 BD, AC의 중점')
def _(s):
    A,D,Bp,C=(110,40),(230,40),(30,200),(310,200);M,N=mid(Bp,D),mid(A,C)
    return G(s,dict(A=A,B=Bp,C=C,D=D,M=M,N=N),poly=['ABCD'],seg=['AC','BD','MN'],red=['MN'],par=['AD','BC'],lab={'AD':'10','MN':'6','BC':('x','22')},off={'M':(-8,14),'N':(8,14)})
FIG['AD // BC인 사다리꼴 ABCD에서 AB, CD의 중점을 E, F라 하자. BC : EF = 4 : 3']=lambda s:trapm(s,'6','','',ex='EF',r=.5)
@fg('□ABCD의 네 변의 중점을 P, Q, R, S라 하자. □PQRS의 둘레의 길이가 30')
def _(s):
    A,Bp,C,D=(110,25),(25,150),(205,205),(305,70);Pp,Q,Rr,S=mid(A,Bp),mid(Bp,C),mid(C,D),mid(D,A)
    return G(s,dict(A=A,B=Bp,C=C,D=D,P=Pp,Q=Q,R=Rr,S=S),poly=['ABCD','PQRS'],dash=['AC','BD'],red=['AC','BD'])
@fg('점 G는 △ABC의 무게중심이고 CE는 중선')
def _(s):
    A,Bp,C=T0();E=mid(A,Bp);Gp=cent(A,Bp,C)
    return G(s,dict(A=A,B=Bp,C=C,E=E,G=Gp),poly=['ABC'],seg=['CE'],dots=['G'],tick=[('AE',1),('EB',1)],lab={'CG':'6','GE':('?','3')},off={'G':(4,-14)})
@fg('∠B = 90°인 직각삼각형 ABC에서 AC = 18')
def _(s):
    Bp,A,C=(50,200),(50,40),(300,200);D=mid(A,C);Gp=cent(A,Bp,C)
    return G(s,dict(A=A,B=Bp,C=C,D=D,G=Gp),poly=['ABC'],seg=['BD'],dots=['G'],ra=[('B','A','C')],lab={'AC':'18','GD':('x','3')},tick=[('AD',1),('DC',1)],off={'G':(12,10)})
FIG['점 G는 △ABC의 무게중심이고 세 중선 AD, BE, CF 중 AD = 18']=lambda s:cen(s,'ABC',all3=True,lab={'AD':'18'})
def gg(s,shade):
    A,Bp,C=T0();M=mid(Bp,C);Gp=cent(A,Bp,C);G2=cent(Gp,Bp,C)
    return G(s,{'A':A,'B':Bp,'C':C,'M':M,'G':Gp,"G′":G2},poly=['ABC'],seg=['AM','GB','GC'],dots=['G',"G′"],shade=[shade],off={'G':(12,-6),"G′":(14,4),'M':(0,15)})
FIG['점 G는 △ABC의 무게중심, 점 G′은 △GBC의 무게중심이다. △BGG′의 넓이가 2']=lambda s:gg(s,['B','G',"G′"])
FIG['점 G는 △ABC의 무게중심, 점 G′은 △GBC의 무게중심이다. △ABC의 넓이가 54']=lambda s:gg(s,["G′",'B','C'])
def pg(): return (80,40),(30,200),(250,200),(300,40)
@fg('평행사변형 ABCD에서 BC의 중점을 E라 하고 AE와 BD의 교점을 F')
def _(s):
    A,Bp,C,D=pg();E=mid(Bp,C);Fp=X((A,E),(Bp,D));O=mid(Bp,D)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp,O=O),poly=['ABCD'],seg=['AE','BD'],dash=['AC'],tick=[('BE',1),('EC',1)],red=['BF'],lab={'BD':'18'},off={'F':(-14,-4),'O':(0,-14),'E':(0,15)})
def pgmn(s,shade,lab=None):
    A,Bp,C,D=pg();M,N=mid(Bp,C),mid(C,D);Pp=X((A,M),(Bp,D));Q=X((A,N),(Bp,D))
    return G(s,dict(A=A,B=Bp,C=C,D=D,M=M,N=N,P=Pp,Q=Q),poly=['ABCD'],seg=['AM','AN','BD'],tick=[('BM',1),('MC',1),('CN',2),('ND',2)],shade=[shade],lab=lab,off={'P':(-6,-14),'Q':(10,-10),'M':(0,15)})
FIG['평행사변형 ABCD에서 BC, CD의 중점을 M, N이라 하고 대각선 BD가 AM, AN과 만나는 점을 P, Q라 하자. △APQ']=lambda s:pgmn(s,'APQ')
FIG['평행사변형 ABCD의 넓이가 30이다.']=lambda s:pgmn(s,'PMCNQ')
@fg('점 G는 △ABC의 무게중심이고 BE는 중선, D는 BC의 중점이다. D를 지나 BE에 평행한')
def _(s):
    A,Bp,C=T0();E=mid(A,C);D=mid(Bp,C);Fp=mid(E,C);Gp=cent(A,Bp,C)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp,G=Gp),poly=['ABC'],seg=['BE','DF','AD'],par=['BE','DF'],dots=['G'],lab={'DF':'9'},off={'G':(-4,-14),'D':(0,15)})
@fg('점 G는 △ABC의 무게중심이고 E, F는 각각 CA, AB의 중점이다. △ABC의 넓이가 120')
def _(s):
    A,Bp,C=T0();E,Fp=mid(C,A),mid(A,Bp);Gp=cent(A,Bp,C)
    return G(s,dict(A=A,B=Bp,C=C,E=E,F=Fp,G=Gp),poly=['ABC'],seg=['BE','CF','EF'],shade=['GEF','GBC'],tick=[('AF',1),('FB',1),('CE',2),('EA',2)],off={'G':(0,14)})
@fg('점 G는 △ABC의 무게중심이고 점 F는 △GBC의 무게중심이다. 중선 AM')
def _(s):
    A,Bp,C=T0();M=mid(Bp,C);Gp=cent(A,Bp,C);Fp=cent(Gp,Bp,C)
    return G(s,dict(A=A,B=Bp,C=C,M=M,G=Gp,F=Fp),poly=['ABC'],seg=['AM','GB','GC'],dots=['G','F'],red=['GF'],lab={'AM':'27'},off={'G':(12,-6),'F':(13,2),'M':(0,15)})
@fg('평행사변형 ABCD에서 AD, BC의 중점을 각각 M, N이라 하자. 대각선 AC가 BM, DN')
def _(s):
    A,Bp,C,D=pg();M,N=mid(A,D),mid(Bp,C);Pp=X((Bp,M),(A,C));Q=X((D,N),(A,C))
    return G(s,dict(A=A,B=Bp,C=C,D=D,M=M,N=N,P=Pp,Q=Q),poly=['ABCD'],seg=['BM','DN','AC'],red=['PQ'],tick=[('AM',1),('MD',1),('BN',2),('NC',2)],lab={'AC':''},off={'P':(-12,6),'Q':(12,-6),'N':(0,15),'M':(0,-14)})
@fg('∠A = 90°인 직각삼각형 ABC에서 AB = 6, AC = 8이고 점 G는 무게중심이다. G에서')
def _(s):
    A,Bp,C=(40,200),(172,200),(40,24);Gp=cent(A,Bp,C);M=mid(Bp,C);H=(Gp[0],200)
    return G(s,dict(A=A,B=Bp,C=C,G=Gp,M=M,H=H),poly=['ABC'],seg=['AM'],dash=['GH'],ra=[('A','B','C'),('H','G','B')],dots=['G'],lab={'AB':'6','AC':'8','HB':('x','4')},off={'G':(12,-6),'H':(0,15)})
FIG['점 G는 △ABC의 무게중심이고 G를 지나 BC에 평행한 직선이 AB, AC와 만나는 점을 E, F라 하자. △ABC의 넓이가 72']=lambda s:(lambda A,Bp,C:(lambda Gp,D:G(s,dict(A=A,B=Bp,C=C,D=D,G=Gp,E=lerp(A,Bp,2/3),F=lerp(A,C,2/3)),poly=['ABC'],seg=['AD','EF'],par=['EF','BC'],dots=['G'],shade=['AEF'],off={'G':(10,-12),'D':(0,15)}))(cent(A,Bp,C),mid(Bp,C)))(*T0())
@fg('△ABC의 세 변의 중점을 이어 △DEF를 만들고')
def _(s):
    A,Bp,C=(140,22),(40,198),(300,198);D,E,Fp=mid(A,Bp),mid(Bp,C),mid(C,A);Pp,Q,Rr=mid(D,E),mid(E,Fp),mid(Fp,D)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp,P=Pp,Q=Q,R=Rr),poly=['ABC','DEF','PQR'],shade=['PQR'],off={'E':(0,15)})
# ───────── M03 ─────────
FIG['닮음비가 2 : 3인 두 삼각형에서 작은 삼각형의 넓이가 8']=lambda s:two(s,'tri',2,3,'8 cm²','? cm²','2','3')
FIG['반지름의 길이가 각각 3 cm, 5 cm인 두 원']=lambda s:two(s,'circ',3,5,'3 cm','5 cm')
FIG['서로 닮은 두 원뿔 A, B의 닮음비가 4 : 5']=lambda s:two(s,'cone',4,5,'A','B','4','5')
FIG['두 정사면체의 겉넓이의 비가 4 : 9']=lambda s:two(s,'tri',2,3,'겉넓이 4','겉넓이 9')
FIG['서로 닮은 두 직육면체의 부피의 비가 8 : 27']=lambda s:two(s,'cube',2,3,'겉넓이 40 cm²','겉넓이 ?','부피 8','부피 27')
FIG['닮음비가 3 : 4인 두 사각형']=lambda s:two(s,'rect',3,4,'둘레 18','둘레 ?')
FIG['서로 닮은 두 삼각형의 넓이의 비가 9 : 16']=lambda s:two(s,'tri',3,4,'넓이 9','넓이 16')
FIG['두 정사각형 ABCD, AEGF의 넓이의 비가 9 : 4']=lambda s:two(s,'sq',3,2,'넓이 9','넓이 4')
FIG['반지름의 길이가 1 cm인 쇠구슬 여러 개를 녹여']=lambda s:two(s,'sph',1,3,'1 cm','3 cm')
FIG['서로 닮은 두 원기둥의 부피가 54 cm³, 128 cm³']=lambda s:two(s,'cyl',3,4,'54 cm³','128 cm³')
FIG['서로 닮은 두 원뿔 A, B의 겉넓이의 비가 16 : 25이다. A의 부피가 128']=lambda s:two(s,'cone',4,5,'A 128 cm³','B ?','겉넓이 16','겉넓이 25')
def mapf(s,a,b):
    f=F(330,180,s);f.poly([P(20,20),P(310,20),P(310,160),P(20,160)],fill='#eef6e8',op=1);f.path('M30,120 C90,60 170,150 300,70',c='#4aa3df',w=6)
    f.poly([P(130,60),P(190,60),P(190,100),P(130,100)],fill='#f3d77a',op=.8);f.T((160,80),a,size=13,bold=True);f.T((250,145),b,size=13,bold=True);return f.out()
FIG['축척이 1 : 50000인 지도에서 두 지점 사이의 거리가 3 cm']=lambda s:mapf(s,'3 cm','축척 1 : 50000')
FIG['축척이 1 : 25000인 지도에서 넓이가 4 cm²']=lambda s:mapf(s,'4 cm²','축척 1 : 25000')
FIG['축척이 1 : 20000인 지도에서 실제 넓이가 0.8 km²']=lambda s:mapf(s,'?','축척 1 : 20000')
@fg('강의 폭 AB를 재기 위해')
def _(s):
    A,Bp=(60,30),(60,200);C=(230,130);D=(C[0]+(C[0]-Bp[0])*.2,C[1]+(C[1]-Bp[1])*.2);E=(C[0]+(C[0]-A[0])*.2,C[1]+(C[1]-A[1])*.2)
    f_=G(s,dict(A=A,B=Bp,C=C,D=D,E=E),seg=['AB','BD','AE','DE'],par=['BA','DE'],lab={'BC':'30 m','CD':'6 m','DE':'4 m','AB':('?','20 m')},shade=['ABC','EDC'],off={'A':(-14,0),'B':(-14,0)})
    return f_.replace('<polygon','<rect x="10" y="20" width="40" height="190" fill="#4aa3df" fill-opacity=".25"/><polygon',1)
def alt(s,bd,dc,lab):
    Bp,C=(30,200),(300,200);k=270/(bd+dc);D=(30+bd*k,200);A=(D[0],200-math.sqrt(bd*dc)*k)
    return G(s,dict(A=A,B=Bp,C=C,D=D),poly=['ABC'],seg=['AD'],ra=[('D','A','C'),('A','B','C')],lab=lab,off={'D':(0,15)})
FIG['∠A = 90°인 직각삼각형 ABC에서 AD ⊥ BC이고 BD = 4, DC = 9']=lambda s:alt(s,4,9,{'BD':'4','DC':'9','AD':('x','6')})
FIG['∠A = 90°인 직각삼각형 ABC에서 AD ⊥ BC이고 BD = 3, BC = 12']=lambda s:alt(s,3,9,{'BD':'3','AB':('x','6'),'DC':''})
FIG['∠A = 90°인 직각삼각형 ABC에서 AB = 6, AC = 8, BC = 10이고 AD ⊥ BC']=lambda s:alt(s,3.6,6.4,{'AB':'6','AC':'8','AD':('x','4.8')})
FIG['∠A = 90°인 직각삼각형 ABC에서 AD ⊥ BC이고 BD = 9, DC = 16']=lambda s:alt(s,9,16,{'BD':'9','DC':'16','AD':('','12')})
FIG['서로 닮은 두 사각형의 넓이의 비가 4 : 9이다. 큰 사각형의 둘레']=lambda s:two(s,'rect',2,3,'둘레 ?','둘레 36','넓이 4','넓이 9')
FIG['지름이 20 cm인 피자']=lambda s:two(s,'circ',2,3,'10 cm','15 cm','10000원','?')
FIG['서로 닮은 두 구의 겉넓이의 비가 1 : 4']=lambda s:two(s,'sph',1,2,'겉넓이 1','겉넓이 4')
FIG['정육면체의 모든 모서리의 길이를 3배']=lambda s:two(s,'cube',1,3,'a','3a')
FIG['서로 닮은 두 삼각기둥의 높이가 각각 6 cm, 9 cm']=lambda s:two(s,'cube',2,3,'높이 6 cm','높이 9 cm','48 cm³','?')
FIG['△ABC에서 DE // BC이고 △ADE와 □DBCE의 넓이의 비가 4 : 5']=lambda s:triDE(s,t=2/3)
FIG['원뿔을 밑면에 평행한 평면으로 높이를 삼등분하였다.']=lambda s:cone_cut(s,9,3,three=True)
FIG['높이가 12 cm이고 부피가 432 cm³인 원뿔 모양 그릇']=lambda s:cone_cut(s,12,6,water=True)
FIG['서로 닮은 두 원기둥의 겉넓이의 비가 9 : 25']=lambda s:two(s,'cyl',3,5,'54π cm³','?','겉넓이 9','겉넓이 25')
FIG['반지름의 길이가 4 cm인 쇠구슬 한 개를 녹여']=lambda s:two(s,'sph',4,1,'4 cm','1 cm')
FIG['서로 닮은 두 컵의 높이의 비가 2 : 3']=lambda s:two(s,'cyl',2,3,'작은 컵','큰 컵','2','3')
FIG['서로 닮은 두 원뿔 A, B의 겉넓이의 비가 16 : 25이고 A의 부피가 64π']=lambda s:two(s,'cone',4,5,'A 64π cm³','B ?','겉넓이 16','겉넓이 25')
# ───────── M04 ─────────
FIG['좌표평면 위의 두 점 A(1, 2), B(4, 6)']=lambda s:grid_xy(s,{'A':(1,2),'B':(4,6)},segs=['AB'],rng=(-1,6,-1,7))
FIG['좌표평면 위의 두 점 A(−1, 1), B(5, 9)']=lambda s:grid_xy(s,{'A':(-1,1),'B':(5,9)},segs=['AB'],rng=(-2,7,-1,10))
FIG['빗변의 길이가 17이고 한 변의 길이가 8']=lambda s:rt(s,'8',('?','15'),'17')
def iso(s,lg,base,hh):
    k=min(260/base,170/hh);Bp,C=(165-base*k/2,205),(165+base*k/2,205);A=(165,205-hh*k);H=(165,205)
    return G(s,dict(A=A,B=Bp,C=C,H=H),poly=['ABC'],dash=['AH'],ra=[('H','A','C')],tick=[('BH',1),('HC',1)],lab={'AB':lg,'AC':lg,'BC':'','AH':('h',str(hh))},off={'H':(0,15)})
FIG['AB = AC = 13, BC = 10인 이등변삼각형']=lambda s:iso(s,'13',10,12)
FIG['세 변의 길이가 13, 13, 24인 이등변삼각형']=lambda s:iso(s,'13',24,5)
def tri_s(s,a,b,c,la,lb,lc,k=None):
    A,Bp,C=tri3(a,b,c,(40,200),k or 250/a)
    return G(s,dict(A=A,B=Bp,C=C),poly=['ABC'],lab={'BC':la,'CA':lb,'AB':lc})
FIG['세 변의 길이가 4, 5, 6인 삼각형']=lambda s:tri_s(s,6,5,4,'6','5','4')
FIG['세 변의 길이가 5, 12, x인 삼각형이 둔각']=lambda s:tri_s(s,15,12,5,'x','12','5',16)
FIG['세 변의 길이가 6, 8, x인 삼각형이 예각']=lambda s:tri_s(s,9,8,6,'x','8','6',26)
@fg('∠C = 90°인 직각삼각형 ABC에서 점 D는 BC 위의 점이다. AC = 12')
def _(s):
    C,A,Bp=(300,200),(300,50),(60,200);D=(300-9*15,200)
    return G(s,dict(A=A,B=Bp,C=C,D=D),poly=['ABC'],seg=['AD'],ra=[('C','A','B')],lab={'AC':'12','DC':'9','BD':'7','AB':('x','20')},off={'D':(0,15)})
@fg('두 대각선이 서로 수직인 □ABCD에서')
def _(s):
    O=(160,120);A,Bp,C,D=(160,30),(60,120),(160,205),(290,120)
    return G(s,dict(A=A,B=Bp,C=C,D=D,O=O),poly=['ABCD'],seg=['AC','BD'],ra=[('O','A','D')],lab={'AB':'6','CD':'8','AD':'5','BC':('?','')},off={'O':(-10,12)})
@fg('∠A = 90°인 직각삼각형 ABC에서 AB = 8, AC = 6이고 점 D, E는')
def _(s):
    A,Bp,C=(40,200),(290,200),(40,40);D=(160,200);E=(40,110)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E),poly=['ABC'],seg=['DE','BE','CD'],ra=[('A','B','C')],lab={'AB':'','DE':'5'},txt=[((230,60),'AB = 8, AC = 6','#222')],off={'D':(0,15)})
def bhas(s,n,a,b,inner):
    f=F(260,240,s);k=200/n;o=(30,20);pt=lambda x,y:P(o[0]+x*k,o[1]+y*k)
    Q=[pt(0,0),pt(n,0),pt(n,n),pt(0,n)]
    if inner=='out':  # 바깥 정사각형 한 변 a+b, 안쪽 기울어진 정사각형
        I=[pt(a,0),pt(n,a),pt(n-a,n),pt(0,n-a)]
        if s: f.shade(I,R,.2)
        f.poly(Q);f.poly(I);f.T(pt(a/2,-0.5),str(a),size=12);f.T(pt(a+b/2,-0.5),str(b),size=12)
    else:
        f.poly(Q);c=n;import math as m
        # 빗변이 정사각형의 변: 안쪽 정사각형 한 변 b-a
        I=[pt(a*b/c*0+ (b*b)/c*0,0)]
        Pp=[pt(0,0),pt(n,0),pt(n,n),pt(0,n)];x=a*a/c;y=a*b/c
        R1=[pt(x,y),pt(n-y,x),pt(n-x,n-y),pt(y,n-x)]
        for i in range(4): f.L(Pp[i],R1[i]);
        f.poly(R1)
        if s: f.shade(R1,R,.2)
    return f.out()
FIG['한 변의 길이가 7인 정사각형 안에 세 변의 길이가 3, 4, 5']=lambda s:bhas(s,7,3,4,'out')
FIG['한 변의 길이가 13인 정사각형 안에 세 변의 길이가 5, 12, 13']=lambda s:bhas(s,13,5,12,'in')
def semis(s,la,lb,lc):
    f=F(330,250,s);C,A,Bp=(110,190),(110,90),(260,190)
    f.poly([A,Bp,C]);f.ra(C,A,Bp)
    def semi(p,q,out):
        m=mid(p,q);r=math.dist(p,q)/2
        f.path(f'M{p[0]:.1f},{p[1]:.1f} A{r:.1f},{r:.1f} 0 0 {1 if out else 0} {q[0]:.1f},{q[1]:.1f}',fill='#9cc6ef' if s else 'none')
        return m
    m1=semi(C,A,True);m2=semi(Bp,C,True);m3=semi(A,Bp,True)
    f.T((m1[0]-30,m1[1]),la,size=12,bold=True);f.T((m2[0],m2[1]+32),lb,size=12,bold=True);f.T((m3[0]+18,m3[1]-18),lc,size=12,bold=True)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n,{'A':(0,-12),'B':(12,4),'C':(-10,10)}[n])
    return f.out()
@fg('∠A = 90°인 직각삼각형 ABC에서 AB = 6, AC = 8이다. 세 변을 지름으로')
def _(s):
    f=F(330,275,s);A,Bp,C=(120,170),(120,80),(240,170)
    def arc(p,q,sw,fill):
        r=math.dist(p,q)/2;f.path(f'M{p[0]:.1f},{p[1]:.1f} A{r:.1f},{r:.1f} 0 0 {sw} {q[0]:.1f},{q[1]:.1f}',fill=fill)
    arc(Bp,A,0,'#f3d77a');arc(A,C,0,'#f3d77a');arc(Bp,C,1,'#fff')
    f.poly([A,Bp,C],fill='#9cc6ef' if s else 'none',op=.5);f.ra(A,Bp,C)
    f.lab(A,Bp,'6');f.lab(A,C,'8')
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n,{'A':(-8,12),'B':(-4,-12),'C':(12,8)}[n])
    return f.out()
def cone1(s,l,r,hans):
    f=F(300,230,s);ap=(150,25);by=190;R_=95;f.L(ap,P(150-R_,by));f.L(ap,P(150+R_,by));f.ell(P(150,by),R_,20);f.L(ap,P(150,by),dash=True,c=R if s else K);f.L(P(150,by),P(150+R_,by),dash=True)
    f.ra(P(150,by),ap,P(150+R_,by),8);f.lab(ap,P(150+R_,by),l+' cm');f.T((150+R_/2,by+12),r+' cm',size=13);f.T((138,110),hans if s else 'h',c=R if s else B,size=14,bold=s,anchor='end');return f.out()
FIG['모선의 길이가 13 cm, 밑면의 반지름의 길이가 5 cm']=lambda s:cone1(s,'13','5','12')
FIG['모선의 길이가 10 cm, 밑면의 반지름의 길이가 6 cm']=lambda s:cone1(s,'10','6','8')
def fold(s,ans):
    A,D,Bp,C=(40,40),(290,40),(40,190),(290,190);E=(240,190);Fp=(290,40+250/3*1.0)
    return G(s,dict(A=A,B=Bp,C=C,D=D,E=E,F=Fp),poly=['ABCD'],seg=['AE','AF','EF'],dash=['DF'],shade=['AEF','ECF'],lab={'AB':'6','AD':'10','EC':ans[0] if not s else ans[1]} if True else {},off={'E':(0,15)})
FIG['직사각형 ABCD에서 AB = 6, AD = 10이다. AF(F는 CD 위)를 접는 선으로 하여 꼭짓점 D가']=lambda s:fold(s,('x','=2'))
FIG['직사각형 ABCD에서 AB = 6, AD = 10이다. AF(F는 CD 위)를 접는 선으로 하여 D가']=lambda s:G(s,dict(A=(40,40),B=(40,190),C=(290,190),D=(290,40),E=(240,190),F=(290,123.3)),poly=['ABCD'],seg=['AE','AF','EF'],shade=['ECF'],lab={'AB':'6','AD':'10','FD':('x','10/3')},off={'E':(0,15)})
FIG['가로 12 m, 세로 9 m인 직사각형 모양 땅']=lambda s:rect(s,12,9,('?','15'))
@fg('두 대각선의 길이가 12, 16인 마름모')
def _(s):
    O=(165,115);A,Bp,C,D=(165,25),(45,115),(165,205),(285,115)
    return G(s,dict(A=A,B=Bp,C=C,D=D,O=O),poly=['ABCD'],dash=['AC','BD'],ra=[('O','A','D')],lab={'AO':'6','OD':'8','AD':('?','10')},off={'O':(-10,12)})
@fg('두 변의 길이가 9, 12인 직각삼각형에서 빗변에 내린 수선')
def _(s):
    Bp,C=(30,200),(300,200);k=270/15;D=(30+5.4*k,200);A=(D[0],200-7.2*k)
    return G(s,dict(A=A,B=Bp,C=C,D=D),poly=['ABC'],dash=['AD'],ra=[('D','A','C'),('A','B','C')],lab={'AB':'9','AC':'12','AD':('h','7.2')},off={'D':(0,15)})
FIG['둘레의 길이가 30이고 빗변의 길이가 13']=lambda s:rt(s,('?','12'),('?','5'),'13')
def t131415(s,lab):
    A,Bp,C=tri3(14,15,13,(40,200),18);D=(A[0],200)
    return G(s,dict(A=A,B=Bp,C=C,D=D),poly=['ABC'],dash=['AD'],ra=[('D','A','C')],lab=lab,off={'D':(0,15)})
FIG['△ABC에서 AB = 13, AC = 15, BC = 14이고 AD ⊥ BC']=lambda s:t131415(s,{'AB':'13','AC':'15','BC':'14','AD':('x','12')})
FIG['△ABC에서 AB = 13, AC = 15, BC = 14일 때 △ABC의 넓이']=lambda s:t131415(s,{'AB':'13','AC':'15','BC':'14'})
@fg('직사각형 ABCD의 내부의 한 점 P에 대하여')
def _(s):
    A,Bp,C,D=(40,30),(40,200),(290,200),(290,30);Pp=(130,110)
    return G(s,dict(A=A,B=Bp,C=C,D=D,P=Pp),poly=['ABCD'],seg=['PA','PB','PC'],dash=['PD'],red=['PD'],lab={'PA':'3','PB':'4','PC':'5','PD':('?','')},dots=['P'],off={'P':(-4,16)})
@fg('세 변의 길이가 8, 15, 17인 삼각형의 외접원')
def _(s):
    C,A,Bp=(90,175),(90,55),(315,175);O=mid(A,Bp);r=math.dist(O,A)
    f_=G(s,dict(A=A,B=Bp,C=C,O=O),poly=['ABC'],ra=[('C','A','B')],dots=['O'],lab={'CA':'8','CB':'15','AB':'17'},circ=[('O',round(r,1))],w=400,h=245)
    return f_.replace('viewBox="0 0 400 245"','viewBox="-10 -15 410 255"',1)
FIG['좌표평면 위의 세 점 A(1, 1), B(7, 1), C(4, 5)']=lambda s:grid_xy(s,{'A':(1,1),'B':(7,1),'C':(4,5)},polys=['ABC'],rng=(-1,8,-1,6))
@fg('AD // BC인 등변사다리꼴 ABCD에서 AD = 6, BC = 16, AB = 13')
def _(s):
    k=17;A,D,Bp,C=(165-3*k,30),(165+3*k,30),(165-8*k,234-30),(165+8*k,234-30)
    H=(A[0],204)
    return G(s,dict(A=A,B=Bp,C=C,D=D,H=H),poly=['ABCD'],dash=['AH'],ra=[('H','A','C')],par=['AD','BC'],lab={'AD':'6','BC':'16','AB':'13','BH':('','5')},off={'H':(0,15)},h=240)
@fg('가로 3, 세로 5, 높이 15인 직육면체의 겉면')
def _(s):
    f=F(330,250,s);k=13;o=(40,225)
    def pp(x,y): return P(o[0]+x*k,o[1]-y*k)
    f.poly([pp(0,0),pp(3,0),pp(3,15),pp(0,15)]);f.poly([pp(3,0),pp(8,0),pp(8,15),pp(3,15)])
    f.L(pp(0,0),pp(8,15),c=R if s else K,w=2.2,dash=not s);f.pt(pp(0,0),'A',(-10,8));f.pt(pp(8,15),'G',(10,-6))
    f.T(pp(1.5,-1),'3',size=12);f.T(pp(5.5,-1),'5',size=12);f.T(pp(-1,7.5),'15',size=12)
    if s: f.T(pp(10.5,7.5),'17',c=R,size=16,bold=True)
    f.T(pp(15,13),'(옆면 두 개를 펼친 그림)',size=11,anchor='middle');return f.out()
