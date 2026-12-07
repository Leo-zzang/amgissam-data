# 간단한 SVG 도형 그리기 도구 (시험지 스타일: 검정 선, 풀이용 빨강·파랑)
import math
R='#d0302f'; B='#1f5fbf'; K='#222'
def P(x,y): return (float(x),float(y))
def lerp(a,b,t): return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
def mid(a,b): return lerp(a,b,.5)
def esc(s): return str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

class F:
    def __init__(s,w=320,h=220,sol=False):
        s.w,s.h,s.sol=w,h,sol; s.el=[]; s.top=[]; s.cx=None
    def center(s,*pts):
        s.cx=(sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts)); return s
    def poly(s,pts,fill='none',stroke=K,w=1.7,dash=False,op=1):
        d=' stroke-dasharray="5 4"' if dash else ''
        s.el.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{w}"{d} stroke-linejoin="round"/>'); return s
    def shade(s,pts,c=B,op=.18): return s.poly(pts,fill=c,stroke='none',w=0,op=op)
    def L(s,a,b,c=K,w=1.7,dash=False):
        d=' stroke-dasharray="5 4"' if dash else ''
        s.el.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{c}" stroke-width="{w}"{d} stroke-linecap="round"/>'); return s
    def path(s,d,c=K,w=1.7,fill='none',dash=False):
        dd=' stroke-dasharray="5 4"' if dash else ''
        s.el.append(f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}"{dd}/>'); return s
    def circ(s,c,r,stroke=K,fill='none',w=1.7,dash=False):
        d=' stroke-dasharray="5 4"' if dash else ''
        s.el.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" stroke="{stroke}" fill="{fill}" stroke-width="{w}"{d}/>'); return s
    def ell(s,c,rx,ry,stroke=K,fill='none',w=1.7,dash=False,op=1):
        d=' stroke-dasharray="5 4"' if dash else ''
        s.el.append(f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="{rx}" ry="{ry}" stroke="{stroke}" fill="{fill}" fill-opacity="{op}" stroke-width="{w}"{d}/>'); return s
    def dot(s,p,c=K,r=2.6): s.top.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c}"/>'); return s
    def T(s,p,t,c=K,size=15,anchor='middle',bold=False,it=False):
        st=(' font-weight="700"' if bold else '')+(' font-style="italic"' if it else '')
        s.top.append(f'<text x="{p[0]:.1f}" y="{p[1]+size*.36:.1f}" fill="{c}" font-size="{size}" text-anchor="{anchor}"{st}>{esc(t)}</text>'); return s
    def pt(s,p,name,d=None,c=K):
        if d is None:
            cx=s.cx or (s.w/2,s.h/2); vx,vy=p[0]-cx[0],p[1]-cx[1]; n=math.hypot(vx,vy) or 1; d=(vx/n*14,vy/n*14)
        return s.T((p[0]+d[0],p[1]+d[1]),name,c=c,size=15,it=True)
    def lab(s,a,b,t,ref=None,off=13,c=None,size=14):
        if t is None or t=='': return s
        m=mid(a,b); dx,dy=b[0]-a[0],b[1]-a[1]; n=math.hypot(dx,dy) or 1; nx,ny=-dy/n,dx/n
        ref=ref or s.cx or (s.w/2,s.h/2)
        if (m[0]+nx-ref[0])**2+(m[1]+ny-ref[1])**2 < (m[0]-nx-ref[0])**2+(m[1]-ny-ref[1])**2: nx,ny=-nx,-ny
        col=c or (R if (s.sol and str(t).startswith('=')) else K)
        tt=str(t)[1:] if str(t).startswith('=') else t
        if str(t)=='x' or str(t)=='?': col=c or B
        return s.T((m[0]+nx*off,m[1]+ny*off),tt,c=col,size=size,bold=str(t).startswith('='))
    def dim(s,a,b,t,off=24,c=None):
        if t is None or t=='': return s
        dx,dy=b[0]-a[0],b[1]-a[1]; n=math.hypot(dx,dy); nx,ny=-dy/n,dx/n; m=mid(a,b); ref=s.cx or (s.w/2,s.h/2)
        if (m[0]+nx-ref[0])**2+(m[1]+ny-ref[1])**2 < (m[0]-nx-ref[0])**2+(m[1]-ny-ref[1])**2: nx,ny=-nx,-ny
        a2=(a[0]+nx*off,a[1]+ny*off);b2=(b[0]+nx*off,b[1]+ny*off);col=c or ('#666')
        s.L(a2,b2,c=col,w=1);s.L((a2[0]-nx*5,a2[1]-ny*5),(a2[0]+nx*5,a2[1]+ny*5),c=col,w=1);s.L((b2[0]-nx*5,b2[1]-ny*5),(b2[0]+nx*5,b2[1]+ny*5),c=col,w=1)
        tc=R if (s.sol and str(t).startswith('=')) else (B if str(t) in ('x','?') else K)
        tt=str(t)[1:] if str(t).startswith('=') else t
        s.top.append(f'<rect x="{m[0]+nx*off-11:.1f}" y="{m[1]+ny*off-9:.1f}" width="22" height="18" fill="#fff"/>')
        return s.T((m[0]+nx*off,m[1]+ny*off),tt,c=tc,size=14,bold=str(t).startswith('='))
    def par(s,a,b,n=1,c=K,at=.5):
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; m=lerp(a,b,at)
        for k in range(n):
            q=(m[0]+ux*5*k,m[1]+uy*5*k)
            p1=(q[0]-ux*6-uy*4,q[1]-uy*6+ux*4); p2=(q[0]-ux*6+uy*4,q[1]-uy*6-ux*4)
            s.el.append(f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {q[0]:.1f},{q[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{c}" stroke-width="1.6"/>')
        return s
    def tick(s,a,b,n=1,c=K):
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; m=mid(a,b)
        for k in range(n):
            q=(m[0]+ux*4*(k-(n-1)/2),m[1]+uy*4*(k-(n-1)/2))
            s.L((q[0]-uy*5,q[1]+ux*5),(q[0]+uy*5,q[1]-ux*5),c=c,w=1.5)
        return s
    def ra(s,q,a,b,sz=10,c=K):
        def u(p):
            dx,dy=p[0]-q[0],p[1]-q[1]; n=math.hypot(dx,dy); return dx/n,dy/n
        u1,u2=u(a),u(b); p1=(q[0]+u1[0]*sz,q[1]+u1[1]*sz); p2=(q[0]+u2[0]*sz,q[1]+u2[1]*sz); p3=(p1[0]+u2[0]*sz,p1[1]+u2[1]*sz)
        s.el.append(f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p3[0]:.1f},{p3[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{c}" stroke-width="1.3"/>'); return s
    def note(s,lines,c=R,x=None,y=None,size=13,anchor='start'):
        x=8 if x is None else x; y=(s.h-8-16*(len(lines)-1)) if y is None else y
        for i,t in enumerate(lines): s.T((x,y+16*i),t,c=c,size=size,anchor=anchor,bold=True)
        return s
    def out(s):
        return (f'<svg viewBox="0 0 {s.w} {s.h}" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:{int(s.w*1.15)}px;height:auto;display:block;margin:6px auto;font-family:\'Nanum Myeongjo\',serif">'
                +''.join(s.el)+''.join(s.top)+'</svg>')
