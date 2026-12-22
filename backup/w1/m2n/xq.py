# 자이스토리 유형 그림 문제 공통 도구 (2026-12-12)
import sys,math; sys.path.insert(0,'/home/claude/w1/m2x'); sys.path.insert(0,'/home/claude/w1/m2')
from fx0 import fig, tri_sss, L2, foot, refl, fit
from gfig import two, grid_xy, X as XX
def mk():
    XP=[]
    def a(t,q,o,st,fg=None,wr=None,ans=None,xs=3,k=None):
        d=dict(t=t,q=q,st=st,xs=xs)
        if ans is None: d['o']=o
        else: d['ans']=ans
        if fg: d['fig']=fg
        if wr: d['wr']=wr
        if k: d['k']=k
        XP.append(d)
    return XP,a
def on(p,q,d):
    """p에서 q 방향으로 거리 d인 점"""
    L=math.dist(p,q);return (p[0]+(q[0]-p[0])*d/L,p[1]+(q[1]-p[1])*d/L)
def inter(p1,p2,p3,p4): return XX((p1,p2),(p3,p4))
sys.path.insert(0,'/home/claude/w1/m2x')
import pfig as pf
from figlib import F, P, R, B, K
def tree(sol,root,br,w=330,h=230,hl=()):
    """root 글자, br=[(가지글자, 확률글자, [(가지,확률),...]), ...] 2단 나뭇가지 그림. hl: 해설에서 빨갛게 할 (i,j)"""
    f=F(w,h,sol);x0,x1,x2=30,150,280;n1=len(br);f.T((x0-4,h/2+5),root,size=14,bold=True)
    leaves=sum(len(b[2]) or 1 for b in br);k=0;step=(h-30)/max(leaves,1)
    for i,(t1,p1,sub) in enumerate(br):
        ys=[15+step*(k+j+.5) for j in range(len(sub) or 1)];y1=sum(ys)/len(ys);k+=len(sub) or 1
        hot=any(i==a for a,_ in hl) and sol
        f.L((x0+10,h/2),(x1-14,y1),c=R if hot else K);f.T((x1,y1+5),t1,size=14,bold=True);f.T(((x0+x1)/2,(h/2+y1)/2-6),p1,size=12,c=B)
        for j,(t2,p2) in enumerate(sub):
            hot2=(i,j) in hl and sol
            f.L((x1+14,y1),(x2-14,ys[j]),c=R if hot2 else K);f.T((x2,ys[j]+5),t2,size=14,bold=True,c=R if hot2 else K);f.T(((x1+x2)/2,(y1+ys[j])/2-6),p2,size=12,c=B)
    return f.out()
