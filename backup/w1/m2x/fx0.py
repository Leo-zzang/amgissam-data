# 새 그림 도구 (2026-12-10, 기출 그림 거의 똑같이 새로 그림)
import sys,math
sys.path.insert(0,'/home/claude/w1/m2');sys.path.insert(0,'/home/claude/w1/m2n')
from figlib import *
from figs import v
from gfig import G, X, two
def fit(d,w=330,h=220,pad=30,top=None):
    """수학 좌표(y 위로) → 그림 좌표. d={이름:(x,y)}"""
    xs=[p[0] for p in d.values()];ys=[p[1] for p in d.values()]
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys);k=min((w-2*pad)/((x1-x0) or 1),(h-2*pad)/((y1-y0) or 1))
    ox=(w-(x1-x0)*k)/2;oy=(h-(y1-y0)*k)/2
    return {n:(ox+(x-x0)*k,h-oy-(y-y0)*k) for n,(x,y) in d.items()}
def L2(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def foot(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy);return (a[0]+dx*t,a[1]+dy*t)
def refl(p,a,b):
    f=foot(p,a,b);return (2*f[0]-p[0],2*f[1]-p[1])
def tri_sss(a,b,c):
    """BC=a, CA=b, AB=c → A,B,C 수학좌표 (B 원점, C 오른쪽)"""
    x=(c*c-b*b+a*a)/(2*a);y=math.sqrt(max(c*c-x*x,0));return (x,y),(0,0),(a,0)
def fig(sol,pts,poly=(),seg=(),dash=(),lab=(),ra=(),ang=(),tick=(),par=(),shade=(),dots=(),disp=None,w=330,h=220,pad=30,hide=(),off=None,red=(),circ=(),arcs=(),txt=(),solseg=()):
    """pts: 수학 좌표. 선분 이름은 공백으로 구분한 점 이름 리스트 예: ('A','B')"""
    disp=disp or {};off=off or {}
    Q=fit(pts,w,h,pad);f=F(w,h,sol);f.center(*Q.values())
    for s in shade:
        names,c=(s if isinstance(s,tuple) and isinstance(s[0],(list,tuple)) else (s,B))
        f.shade([Q[n] for n in names],c,.2)
    for s in poly: f.poly([Q[n] for n in s])
    for s in seg: f.L(Q[s[0]],Q[s[1]],c=R if (sol and tuple(s) in red) else K,w=2.4 if (sol and tuple(s) in red) else 1.7)
    if sol:
        for s in solseg: f.L(Q[s[0]],Q[s[1]],c=R,w=1.6,dash=True)
    for s in dash: f.L(Q[s[0]],Q[s[1]],dash=True,w=1.3)
    for c,r in circ:
        k=fit_scale(pts,w,h,pad);f.circ(Q[c],r*k)
    for s in par: f.par(Q[s[0]],Q[s[1]],s[2] if len(s)>2 else 1)
    for s in tick: f.tick(Q[s[0]],Q[s[1]],s[2] if len(s)>2 else 1)
    for q,a,b in ra: f.ra(Q[q],Q[a],Q[b])
    for q,a,b,t in ang:
        u=lambda p:((p[0]-Q[q][0])/math.hypot(p[0]-Q[q][0],p[1]-Q[q][1]),(p[1]-Q[q][1])/math.hypot(p[0]-Q[q][0],p[1]-Q[q][1]))
        u1,u2=u(Q[a]),u(Q[b]);m=(u1[0]+u2[0],u1[1]+u2[1]);n=math.hypot(*m) or 1
        a1=math.atan2(u1[1],u1[0]);a2=math.atan2(u2[1],u2[0]);r0=13
        da=(a2-a1+math.pi)%(2*math.pi)-math.pi
        pts_=[(Q[q][0]+r0*math.cos(a1+da*i/12),Q[q][1]+r0*math.sin(a1+da*i/12)) for i in range(13)]
        f.el.append('<polyline points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts_)+f'" fill="none" stroke="{K}" stroke-width="1.2"/>')
        tt=v(t,sol);col=R if (sol and isinstance(t,tuple)) else (B if t in ('x','y','?') else K)
        f.T((Q[q][0]+m[0]/n*28,Q[q][1]+m[1]/n*28),str(tt).lstrip('='),size=12,c=col,bold=isinstance(t,tuple) and sol)
    for p in dots: f.dot(Q[p])
    for n in Q:
        if n in hide or n.startswith('_'): continue
        f.pt(Q[n],disp.get(n,n),off.get(n))
    for a,b,t in lab:
        rf=None
        if isinstance(t,list): t,rf=t[0],Q[t[1]]
        f.lab(Q[a],Q[b],v(t,sol),ref=rf)
    for x,y,t,c in txt: f.T((x,y),t,c=c,size=13,bold=True)
    return f.out()
def fit_scale(d,w,h,pad):
    xs=[p[0] for p in d.values()];ys=[p[1] for p in d.values()]
    return min((w-2*pad)/((max(xs)-min(xs)) or 1),(h-2*pad)/((max(ys)-min(ys)) or 1))
