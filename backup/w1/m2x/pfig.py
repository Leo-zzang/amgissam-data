# 경우의 수·확률 그림 (기출 그림 구도로 새로 그림)
import sys,math
sys.path.insert(0,'/home/claude/w1/m2')
from figlib import *
def grid_road(sol,nx,ny,pts,w=330,h=200,counts=None):
    f=F(w,h,sol);k=min((w-60)/nx,(h-50)/ny);ox=(w-nx*k)/2;oy=(h+ny*k)/2
    m=lambda i,j:(ox+i*k,oy-j*k)
    for i in range(nx+1): f.L(m(i,0),m(i,ny),w=2)
    for j in range(ny+1): f.L(m(0,j),m(nx,j),w=2)
    for n,(i,j) in pts.items(): f.dot(m(i,j),r=4);f.T((m(i,j)[0]-12 if i==0 else m(i,j)[0]+12,m(i,j)[1]+(14 if j==0 else -12)),n,size=15,it=True)
    if sol and counts:
        for (i,j),c in counts.items(): f.T((m(i,j)[0]+9,m(i,j)[1]-9),str(c),c=R,size=12,bold=True)
    return f.out()
def graph(sol,nodes,edges,w=330,h=200,hl=()):
    """nodes {이름:(x,y)} 픽셀, edges [(a,b,굽힘,색)]"""
    f=F(w,h,sol)
    for a,b,bend,c in edges:
        A,Bp=nodes[a],nodes[b];mx,my=(A[0]+Bp[0])/2,(A[1]+Bp[1])/2;dx,dy=Bp[0]-A[0],Bp[1]-A[1];L=math.hypot(dx,dy);nx,ny=-dy/L,dx/L
        cx,cy=mx+nx*bend,my+ny*bend;f.path(f'M{A[0]:.1f},{A[1]:.1f} Q{cx:.1f},{cy:.1f} {Bp[0]:.1f},{Bp[1]:.1f}',c=c,w=2)
    for n,p in nodes.items(): f.dot(p,r=4.5);f.T((p[0],p[1]-15),n,size=16,it=True)
    return f.out()
def cards(sol,labels,w=330,h=110,hl=(),back=()):
    f=F(w,h,sol);n=len(labels);cw=min(48,(w-20)/n-8);gap=8;x0=(w-(n*cw+(n-1)*gap))/2
    for i,t in enumerate(labels):
        x=x0+i*(cw+gap);fill='#d9d9d9' if i in back else ('#fff3c4' if (sol and i in hl) else '#fff')
        f.el.append(f'<rect x="{x:.1f}" y="20" width="{cw:.1f}" height="{cw*1.35:.1f}" rx="5" fill="{fill}" stroke="{K}" stroke-width="2"/>')
        f.T((x+cw/2,20+cw*.68),t,size=22,bold=True)
    return f.out()
def regions(sol,w=330,h=180,names=('A','B','C','D')):
    f=F(w,h,sol);x0,y0,W,H=40,20,250,140
    f.poly([(x0,y0),(x0+W,y0),(x0+W,y0+H),(x0,y0+H)],w=2)
    f.L((x0+W*.62,y0),(x0+W*.72,y0+H),w=2)
    def xs(y): return x0+W*.62+(y-y0)/H*W*.1
    f.L((x0,y0+H/3),(xs(y0+H/3),y0+H/3),w=2);f.L((x0,y0+2*H/3),(xs(y0+2*H/3),y0+2*H/3),w=2)
    for i,n in enumerate(names[:3]): f.T((x0+W*.32,y0+H/6+i*H/3),n,size=18,it=True)
    f.T((x0+W*.86,y0+H/2),names[3],size=18,it=True)
    return f.out()
def circ_pts(sol,n,names=None,w=260,h=210,chords=()):
    f=F(w,h,sol);c=(w/2,h/2);r=80;f.circ(c,r)
    P_=[(c[0]+r*math.sin(2*math.pi*i/n),c[1]-r*math.cos(2*math.pi*i/n)) for i in range(n)]
    for a,b in chords: f.L(P_[a],P_[b],c=R if sol else K)
    for i,p in enumerate(P_):
        f.dot(p,r=4)
        if names: f.T((c[0]+(r+16)*math.sin(2*math.pi*i/n),c[1]-(r+16)*math.cos(2*math.pi*i/n)),names[i],size=15,it=True)
    return f.out()
def circ_spots(sol,names,w=260,h=210):
    f=F(w,h,sol);c=(w/2,h/2);r=75;f.circ(c,r,w=2)
    for i,n in enumerate(names):
        p=(c[0]+r*math.sin(2*math.pi*i/len(names)),c[1]-r*math.cos(2*math.pi*i/len(names)))
        f.circ(p,11,fill='#ddd',w=1.6);f.T((c[0]+(r+26)*math.sin(2*math.pi*i/len(names)),c[1]-(r+26)*math.cos(2*math.pi*i/len(names))),n,size=15)
    return f.out()
def lattice(sol,n,pts=(),w=250,h=250):
    f=F(w,h,sol);k=(w-40)/(2*n+2);c=(w/2,h/2);m=lambda x,y:(c[0]+x*k,c[1]-y*k)
    for i in range(-n-1,n+2): f.L(m(i,-n-1),m(i,n+1),c='#ddd',w=.8);f.L(m(-n-1,i),m(n+1,i),c='#ddd',w=.8)
    f.L(m(-n-1,0),m(n+1,0),w=1.4);f.L(m(0,-n-1),m(0,n+1),w=1.4);f.T(m(n+1,-.6),'x',it=True,size=13);f.T(m(.5,n+1),'y',it=True,size=13);f.T(m(-.5,-.6),'O',it=True,size=12)
    f.poly([m(n,0),m(0,n),m(-n,0),m(0,-n)],stroke=B,w=1.4,dash=True)
    if sol:
        for x,y in pts: f.dot(m(x,y),c=R,r=4)
    return f.out()
def pentagon(sol,names='ABCDE',w=260,h=230,start=0,arrow=True):
    f=F(w,h,sol);c=(w/2,h/2+10);r=85
    P_=[(c[0]-r*math.sin(2*math.pi*i/5),c[1]-r*math.cos(2*math.pi*i/5)) for i in range(5)]
    f.poly(P_,w=2)
    for i,p in enumerate(P_): f.T((c[0]-(r+16)*math.sin(2*math.pi*i/5),c[1]-(r+16)*math.cos(2*math.pi*i/5)),names[i],size=15,it=True)
    f.dot(P_[start],r=5);f.T((P_[start][0]+14,P_[start][1]+14),'P',size=14,it=True)
    if arrow:
        a,b=P_[0],P_[1];m1=(a[0]+(b[0]-a[0])*.25-12,a[1]+(b[1]-a[1])*.25-6);m2=(a[0]+(b[0]-a[0])*.6-12,a[1]+(b[1]-a[1])*.6-6)
        f.L(m1,m2,c=B,w=1.6);f.el.append(f'<circle cx="{m2[0]:.1f}" cy="{m2[1]:.1f}" r="2.5" fill="{B}"/>')
    f.lab(P_[0],P_[1],'1')
    return f.out()
def spinner(sol,secs,w=330,h=190,titles=('A','B')):
    f=F(w,h,sol)
    for j,(sec,tt) in enumerate(zip(secs,titles)):
        c=(85+j*160,90);r=62;n=len(sec);f.circ(c,r,w=2)
        for i in range(n):
            a=2*math.pi*i/n;f.L(c,(c[0]+r*math.sin(a),c[1]-r*math.cos(a)))
            am=2*math.pi*(i+.5)/n;f.T((c[0]+r*.6*math.sin(am),c[1]-r*.6*math.cos(am)),str(sec[i]),size=17,bold=True)
        f.poly([(c[0]-6,c[1]-r-12),(c[0]+6,c[1]-r-12),(c[0],c[1]-r+4)],fill=K);f.T((c[0],c[1]+r+18),f'원판 {tt}',size=14)
    return f.out()
def stairs(sol,labels=('(가)','(나)','(다)','(라)','(마)'),w=330,h=180):
    f=F(w,h,sol);x=60;y=150;f.L((30,30),(30,150),w=3);f.T((22,140),'벽',size=12,anchor='end');f.L((30,150),(x+20,150),w=2);f.T((45,165),'지면',size=12)
    x=x+20
    for i,t in enumerate(labels):
        f.L((x,y),(x,y-22),w=2);f.L((x,y-22),(x+44,y-22),w=2);f.T((x+22,y-34),t,size=12);x+=44;y-=22
    f.el.insert(0,f'<polygon points="30,150 80,150 '+' '.join(f'{80+44*i},{150-22*(i+1)} {80+44*(i+1)},{150-22*(i+1)}' for i in range(5))+f' {80+44*5},150" fill="#eee" stroke="none"/>')
    return f.out()
def yut(sol,w=340,h=150):
    f=F(w,h,sol);names=['도','개','걸','윷','모']
    for j,n in enumerate(names):
        x=20+j*64;f.T((x+26,14),n,size=15,bold=True)
        for i in range(4):
            flat=i<[1,2,3,4,0][j];y=34+i*26
            f.el.append(f'<rect x="{x}" y="{y}" width="52" height="16" rx="8" fill="{"#7a5a3a" if flat else "#f3e6cf"}" stroke="{K}" stroke-width="1.3" transform="rotate(-18 {x+26} {y+8})"/>')
            if not flat: f.T((x+26,y+8),'× ×',size=9)
    f.T((w/2,h-6),'(진한 색: 평평한 면 / 연한 색: 둥근 면)',size=11)
    return f.out()
def bags(sol,a,b,w=330,h=170,ca='#fff',cb='#fff'):
    f=F(w,h,sol)
    for j,(nums,tt) in enumerate(((a,'A'),(b,'B'))):
        cx=90+j*150;f.path(f'M{cx-55},60 Q{cx-70},150 {cx},150 Q{cx+70},150 {cx+55},60 Z',fill='#f6ecd9',w=2);f.L((cx-35,48),(cx+35,48),w=3);f.path(f'M{cx-35},48 L{cx-55},60 M{cx+35},48 L{cx+55},60',w=2)
        for i,nm in enumerate(nums):
            r_,c_=divmod(i,3);p=(cx-28+c_*28,82+r_*26);f.circ(p,12,fill='#fff',w=1.5);f.T(p,str(nm),size=13,bold=True)
        f.T((cx,165),f'주머니 {tt}',size=13)
    return f.out()
def cube3(sol,n=3,w=260,h=240):
    f=F(w,h,sol);S=150;s=S/n;dx,dy=S*.42,-S*.32;o=(35,220)
    fr=lambda u,v:(o[0]+u*s,o[1]-v*s)              # 앞면 (u: 가로, v: 세로)
    tp=lambda u,t:(o[0]+u*s+t*dx/n,o[1]-S+t*dy/n)    # 윗면 (t: 깊이)
    rt=lambda t,v:(o[0]+S+t*dx/n,o[1]-v*s+t*dy/n)    # 오른쪽 면
    f.poly([fr(0,0),fr(n,0),rt(n,0),rt(n,n),tp(0,n),fr(0,n)],fill='#f4f4f4',w=0.1)
    for i in range(n+1):
        f.L(fr(i,0),fr(i,n));f.L(fr(0,i),fr(n,i))
        f.L(tp(i,0),tp(i,n));f.L(tp(0,i),tp(n,i))
        f.L(rt(i,0),rt(i,n));f.L(rt(0,i),rt(n,i))
    return f.out()
def tetra_net(sol,nums=(1,2,3,4),w=250,h=190):
    f=F(w,h,sol);A,Bp,C=(125,15),(25,180),(225,180);ab,bc,ca=((A[0]+Bp[0])/2,(A[1]+Bp[1])/2),((Bp[0]+C[0])/2,(Bp[1]+C[1])/2),((C[0]+A[0])/2,(C[1]+A[1])/2)
    f.poly([A,Bp,C],w=2);f.poly([ab,bc,ca],dash=True,w=1.4)
    for p,t in zip([(125,70),(75,150),(175,150),(125,125)],nums): f.T(p,str(t),size=18,bold=True)
    return f.out()
def numline(sol,a=-4,b=4,w=330,h=90,mark=None):
    f=F(w,h,sol);k=(w-40)/(b-a);m=lambda x:(20+(x-a)*k,45);f.L(m(a-.3),m(b+.3),w=1.6)
    for x in range(a,b+1): f.L((m(x)[0],40),(m(x)[0],50));f.T((m(x)[0],65),str(x),size=13)
    f.dot(m(0),r=5);f.T((m(0)[0],27),'P',size=14,it=True)
    if sol and mark is not None: f.dot(m(mark),c=R,r=5)
    return f.out()
def dice_tab(sol,cells=(),w=300,h=280,title='a＼b'):
    f=F(w,h,sol);s=36;x0,y0=50,40
    for i in range(7): f.L((x0,y0+i*s),(x0+6*s,y0+i*s),w=1);f.L((x0+i*s,y0),(x0+i*s,y0+6*s),w=1)
    for i in range(6): f.T((x0+i*s+s/2,y0-12),str(i+1),size=13,bold=True);f.T((x0-14,y0+i*s+s/2),str(i+1),size=13,bold=True)
    f.T((x0-18,y0-14),title,size=11)
    if sol:
        for a_,b_ in cells: f.el.append(f'<rect x="{x0+(b_-1)*s+3}" y="{y0+(a_-1)*s+3}" width="{s-6}" height="{s-6}" fill="{R}" fill-opacity=".25"/>');f.T((x0+(b_-1)*s+s/2,y0+(a_-1)*s+s/2),'○',c=R,size=14)
    return f.out()
def tri_target(sol,w=260,h=230):
    f=F(w,h,sol);A,Bp,C=(130,15),(15,215),(245,215)
    def sub(a,b,c,d):
        if d==0: f.poly([a,b,c],fill='#f2f2f2',w=1.2);return
        ab,bc,ca=((a[0]+b[0])/2,(a[1]+b[1])/2),((b[0]+c[0])/2,(b[1]+c[1])/2),((c[0]+a[0])/2,(c[1]+a[1])/2)
        f.poly([ab,bc,ca],fill='#9a9a9a',w=1.2)
        for t in ((a,ab,ca),(ab,b,bc),(ca,bc,c)): sub(*t,d-1)
    sub(A,Bp,C,2);f.poly([A,Bp,C],w=2)
    return f.out()
def right_tree(sol,w=330,h=260):
    """피타고라스 나무: 빗변 5인 3-4-5 직각삼각형을 두 번 이어 그림"""
    f=F(w,h,sol)
    def sq(p,q,lvl):
        # p→q 변 위에 바깥쪽 정사각형
        dx,dy=q[0]-p[0],q[1]-p[1];r_=(p[0]+dy,p[1]-dx);s_=(q[0]+dy,q[1]-dx)
        f.poly([p,q,s_,r_],fill='#cfd8e6' if lvl>0 else '#fff',w=1.6)
        if lvl>=2: return
        # 정사각형 윗변 r_→s_ 위에 직각삼각형 (3:4)
        t=.36;ux,uy=s_[0]-r_[0],s_[1]-r_[1];L=math.hypot(ux,uy);h_=L*.48
        apex=(r_[0]+ux*t+uy/L*h_,r_[1]+uy*t-ux/L*h_)
        f.poly([r_,s_,apex],fill='#fff',w=1.6)
        sq(r_,apex,lvl+1);sq(apex,s_,lvl+1)
    sq((130,250),(200,250),0)
    return f.out()
