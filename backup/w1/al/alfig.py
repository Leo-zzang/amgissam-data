"""고2 대수 그림 도구 (2026-12-20). mxlib(F, tb 등) 위에 함수 그래프·단위원·삼각형·수열 그림.
교과서풍: 검은 선, 점선 점근선, 회색 색칠, 해설 그림(sol=True)에서는 답·보조선을 빨간색."""
import sys, math
sys.path.insert(0, '/home/claude/w1/mx')
from mxlib import *

GR = '#888'


def _fx(v):
    if abs(v - round(v)) < 1e-9: return str(int(round(v)))
    return f'{v:.2f}'.rstrip('0').rstrip('.')


def plot(sol, curves=(), rng=(-4, 4, -3, 5), w=300, h=260, pts=(), asym=(), hasym=(), xt=None, yt=None,
         fills=(), segs=(), dash=(), texts=(), grid=False, red=(), lab_curves=(), axes=True, sx=None, sy=None, xl='x', yl='y'):
    """함수 그래프.
    curves=[(f, 색|None, 이름표, (x0,x1) 정의역 or None)], pts=[(이름,x,y,dx,dy)] (이름 앞 '!'는 해설에서만, '*'는 빨강),
    asym=[x] 세로 점근선, hasym=[y] 가로 점근선, xt/yt=[(값,글자)] 눈금, fills=[[(x,y)..]] 색칠,
    segs/dash=[((x,y),(x,y))] 실선/점선, texts=[(x,y,글자)], red=해설에서 빨강으로 칠할 곡선 번호"""
    xa, xb, ya, yb = rng
    pad = 20; pl = 20 + (max(len(t) for v, t in yt) * 6 if (yt and xa >= -0.05 * (xb - xa)) else 0)
    kx = (w - pl - pad) / (xb - xa) if sx is None else sx
    ky = (h - 2 * pad) / (yb - ya) if sy is None else sy
    ox = pl - xa * kx; oy = h - pad + ya * ky
    m = lambda x, y: (ox + x * kx, oy - y * ky)
    f = F(w, h, sol)
    if grid:
        for x in range(math.ceil(xa), math.floor(xb) + 1): f.L(m(x, ya), m(x, yb), c='#eeeeee', w=.8)
        for y in range(math.ceil(ya), math.floor(yb) + 1): f.L(m(xa, y), m(xb, y), c='#eeeeee', w=.8)
    for poly in fills:
        f.poly([m(*p) for p in poly], fill='#9e9e9e', stroke='none', w=0, op=.28)
    if axes:
        if ya <= 0 <= yb:
            f.L(m(xa, 0), m(xb, 0), w=1.2); X = m(xb, 0); f.path(f'M{X[0]+6:.1f},{X[1]:.1f} l-8,-4 l0,8 z', fill=K, w=0)
            f.T((X[0] + 2, X[1] + 15), xl, it=len(xl) == 1, size=14)
        if xa <= 0 <= xb:
            f.L(m(0, ya), m(0, yb), w=1.2); Y = m(0, yb); f.path(f'M{Y[0]:.1f},{Y[1]-6:.1f} l-4,8 l8,0 z', fill=K, w=0)
            f.T((Y[0] + 12, Y[1] + 2), yl, it=len(yl) == 1, size=14, anchor='start' if len(yl) > 1 else 'middle')
        if ya <= 0 <= yb and xa <= 0 <= xb:
            O = m(0, 0); f.T((O[0] - 10, O[1] + 13), 'O', it=True, size=13)
    for x in asym: f.L(m(x, ya), m(x, yb), c=GR, w=1.1, dash=True)
    for y in hasym: f.L(m(xa, y), m(xb, y), c=GR, w=1.1, dash=True)
    for a, b in dash: f.L(m(*a), m(*b), c=GR, w=1.1, dash=True)
    for a, b in segs: f.L(m(*a), m(*b), w=1.4)
    for i, cv in enumerate(curves):
        fn, col, name, dom = (list(cv) + [None, None, None])[:4]
        col = col or K
        if sol and i in red: col = R
        x0, x1 = dom if dom else (xa, xb)
        x0 = max(x0, xa); x1 = min(x1, xb)
        ps = []; N = 400; last = None
        def flush():
            if len(ps) > 1:
                f.el.append('<polyline points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in ps) + f'" fill="none" stroke="{col}" stroke-width="1.9"/>')
        for k in range(N + 1):
            x = x0 + (x1 - x0) * k / N
            try: y = fn(x)
            except (ValueError, ZeroDivisionError, OverflowError): y = None
            if y is None or y < ya - .02 or y > yb + .02 or (isinstance(y, complex)):
                flush(); ps = []; continue
            ps.append(m(x, y)); last = (x, y)
        flush()
        if name:
            # 이름표: 오른쪽 끝(또는 지정 위치) 근처
            if isinstance(name, tuple): nm, (lx, ly) = name; f.T(m(lx, ly), nm, size=12, c=col, it=False)
            elif last: P = m(*last); f.T((min(P[0] - 4, w - 6), max(P[1] - 8, 12)), name, size=12, c=col, anchor='end')
    if xt:
        for v, t in xt:
            P = m(v, 0); f.L((P[0], P[1] - 3), (P[0], P[1] + 3), w=1); f.T((P[0], P[1] + 14), t, size=12, c='#333')
    if yt:
        for v, t in yt:
            P = m(0, v); f.L((P[0] - 3, P[1]), (P[0] + 3, P[1]), w=1); f.T((P[0] - 6, P[1] + 1), t, size=12, c='#333', anchor='end')
    for item in pts:
        n, x, y = item[:3]; dx, dy = (item[3], item[4]) if len(item) > 4 else (8, -10)
        hide = n.startswith('!'); redp = n.startswith('*'); n = n.lstrip('!*')
        if hide and not sol: continue
        c = R if (sol and (hide or redp)) else K
        P = m(x, y); f.dot(P, c=c, r=3)
        if n: f.T((P[0] + dx, P[1] + dy), n, size=13, c=c, it=len(n) == 1, anchor='middle')
    for item in texts:
        x, y, t = item[:3]; hide = t.startswith('!'); t = t.lstrip('!')
        if hide and not sol: continue
        f.T(m(x, y), t, size=12, c=R if hide else '#333')
    return f.out()


def ucircle(sol, angs=(), w=240, h=240, pts=(), tri=None, labs_axis=True, arcs=(), r=None, quad=False):
    """단위원(또는 반지름 r 원)과 동경. angs=[(각(도), 이름, 색 or None, 동경 표시여부)], pts=[(이름, 각, dx, dy)] 원 위 점,
    tri=각: 점에서 x축으로 수선, arcs=[(시작각, 끝각, 글자)]"""
    f = F(w, h, sol); c = (w / 2, h / 2); R0 = min(w, h) / 2 - 34
    f.L((12, c[1]), (w - 12, c[1]), w=1.2); f.L((c[0], h - 12), (c[0], 12), w=1.2)
    f.T((w - 12, c[1] + 15), 'x', it=True, size=14); f.T((c[0] + 12, 16), 'y', it=True, size=14); f.T((c[0] - 10, c[1] + 13), 'O', it=True, size=13)
    f.circ(c, R0, w=1.5)
    if labs_axis and r is None:
        f.T((c[0] + R0 + 8, c[1] + 14), '1', size=12); f.T((c[0] - R0 - 10, c[1] + 14), '-1', size=12)
        f.T((c[0] - 10, c[1] - R0 - 4), '1', size=12); f.T((c[0] - 12, c[1] + R0 + 12), '-1', size=12)
    pt = lambda a: (c[0] + R0 * math.cos(math.radians(a)), c[1] - R0 * math.sin(math.radians(a)))
    for a0, a1, t in arcs:
        rr = 22; s = (c[0] + rr * math.cos(math.radians(a0)), c[1] - rr * math.sin(math.radians(a0)))
        e = (c[0] + rr * math.cos(math.radians(a1)), c[1] - rr * math.sin(math.radians(a1)))
        large = 1 if abs(a1 - a0) > 180 else 0; sw = 0 if a1 > a0 else 1
        f.path(f'M{s[0]:.1f},{s[1]:.1f} A{rr},{rr} 0 {large} {sw} {e[0]:.1f},{e[1]:.1f}', w=1.2)
        mid_ = math.radians((a0 + a1) / 2); f.T((c[0] + 36 * math.cos(mid_), c[1] - 36 * math.sin(mid_)), t, size=13, it=True)
    for item in angs:
        a, n = item[0], item[1]; col = item[2] if len(item) > 2 and item[2] else K
        P = pt(a); f.L(c, P, w=1.6, c=col)
        if n: f.T((c[0] + (R0 + 16) * math.cos(math.radians(a)), c[1] - (R0 + 16) * math.sin(math.radians(a))), n, size=13, c=col, it=True)
    for item in pts:
        n, a = item[0], item[1]; P = pt(a); f.dot(P, r=3)
        dx, dy = (item[2], item[3]) if len(item) > 3 else (math.cos(math.radians(a)) * 14, -math.sin(math.radians(a)) * 14)
        f.T((P[0] + dx, P[1] + dy), n, size=13, it=True)
    if tri is not None:
        P = pt(tri); Q = (P[0], c[1]); f.L(P, Q, w=1.2, dash=True, c=GR)
    return f.out()


def unitpt(a_deg, R0=1.0):
    return (R0 * math.cos(math.radians(a_deg)), R0 * math.sin(math.radians(a_deg)))


def tri(sol, A, Bp, C, names=('A', 'B', 'C'), sides=('', '', ''), angs=(), w=280, h=200, circ=False, extra=(), hl=(), fill=False):
    """삼각형 ABC(실제 좌표). sides=(BC,CA,AB 글자), angs=[(꼭짓점번호, 글자)], circ=True면 외접원."""
    xs = [A[0], Bp[0], C[0]]; ys = [A[1], Bp[1], C[1]]
    if circ:
        O = cc(A, Bp, C); Rr = math.dist(O, A)
        xs += [O[0] - Rr, O[0] + Rr]; ys += [O[1] - Rr, O[1] + Rr]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    s = min((w - 60) / (x1 - x0 or 1), (h - 50) / (y1 - y0 or 1))
    m = lambda p: (30 + (p[0] - x0) * s + ((w - 60) - (x1 - x0) * s) / 2, h - 25 - (p[1] - y0) * s - ((h - 50) - (y1 - y0) * s) / 2)
    f = F(w, h, sol); P = [m(A), m(Bp), m(C)]; f.center(*P)
    if circ: f.circ(m(O), Rr * s, w=1.3)
    if fill: f.poly(P, fill='#9e9e9e', stroke='none', w=0, op=.25)
    f.poly(P, w=1.6)
    for i, nm in enumerate(names):
        if nm: f.pt(P[i], nm)
    opp = [(1, 2), (2, 0), (0, 1)]
    for i, t in enumerate(sides):
        if t: a, b = opp[i]; f.lab(P[a], P[b], t, c=R if (sol and t in hl) else None)
    for i, t in angs:
        V = P[i]; p1 = P[(i + 1) % 3]; p2 = P[(i + 2) % 3]
        if t == 'R': f.ra(V, p1, p2); continue
        angmark(f, V, p1, p2, t, sol=sol, hlt=t in hl)
    for kind, *args in extra:
        if kind == 'seg': f.L(m(args[0]), m(args[1]), w=1.4, c=R if sol and len(args) > 2 and args[2] else K)
        elif kind == 'dash': f.L(m(args[0]), m(args[1]), w=1.1, dash=True, c=GR)
        elif kind == 'pt': f.dot(m(args[1]), r=2.8); f.pt(m(args[1]), args[0])
        elif kind == 'txt': f.T(m(args[0]), args[1], size=13, c=R if sol and len(args) > 2 and args[2] else K)
    return f.out()


def seqbox(sol, items, hl=(), w=None, h=64, gap=None):
    """수열 카드: items=['a₁','3','?',...]"""
    n = len(items); cw = 52; w = w or (cw + 10) * n + 20
    f = F(w, h, sol)
    for i, t in enumerate(items):
        x = 14 + i * (cw + 10); c = R if (sol and i in hl) else K
        f.poly([(x, 12), (x + cw, 12), (x + cw, h - 12), (x, h - 12)], fill='#ffffff', w=1.3)
        f.T((x + cw / 2, h / 2), t, size=15, c=c, bold=sol and i in hl)
    return f.out()


def dots(sol, stages, w=None, h=None, cell=12, labels=None):
    """도형 패턴(바둑돌): stages=[[(col,row)...], ...] 단계별 점 좌표, labels=['1단계',...]"""
    W = [max(c for c, r in st) + 1 for st in stages]; H = max(max(r for c, r in st) + 1 for st in stages)
    w = w or sum(W) * cell + 40 * len(stages) + 20; h = h or H * cell + 40
    f = F(w, h, sol); x = 20
    for i, st in enumerate(stages):
        for c_, r_ in st: f.circ((x + c_ * cell + cell / 2, h - 28 - r_ * cell - cell / 2), cell * .4, fill='#444', stroke='none', w=0)
        f.T((x + W[i] * cell / 2, h - 10), (labels or [f'[{k+1}단계]' for k in range(len(stages))])[i], size=12)
        x += W[i] * cell + 40
    return f.out()


def boxes(sol, rows, cw=None, rh=30):
    return table(sol, rows, cw=cw, rh=rh)


def sector2(sol, r_lab, ang_lab, w=230, h=190, deg=70, shade=True, arc_lab=None):
    return sector(sol, deg, rl=r_lab, inner=ang_lab, w=w, h=h, arcl=arc_lab, shade=shade)


def bars2(sol, labels, vals, **k): return bars(sol, labels, vals, **k)
