# 중2 수학 2회고사 공식·개념 정리용 그림 (2026-12-07 형님: "그림을 그려줘야 이해를 하지")
# 출력: MNFIG = {단원: [[소제목(▶ 뒤 앞부분), [svg, ...]], ...]} → mnfig.js
import sys, json, math, re
sys.path.insert(0, '/home/claude/w1/m2')
from figlib import *

G2 = '#2a9d4b'


def ang_mark(f, q, a, b, r=18, n=1, c=K):
    a1 = math.atan2(a[1]-q[1], a[0]-q[0]); a2 = math.atan2(b[1]-q[1], b[0]-q[0])
    if (a2-a1) % (2*math.pi) > math.pi: a1, a2 = a2, a1
    for k in range(n):
        rr = r+4*k
        p1 = (q[0]+rr*math.cos(a1), q[1]+rr*math.sin(a1)); p2 = (q[0]+rr*math.cos(a2), q[1]+rr*math.sin(a2))
        f.path(f'M{p1[0]:.1f},{p1[1]:.1f} A{rr},{rr} 0 0 1 {p2[0]:.1f},{p2[1]:.1f}', c=c, w=1.2)


def X(p1, p2, p3, p4):
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p1, p2, p3, p4
    d = (x1-x2)*(y3-y4)-(y1-y2)*(x3-x4); t = ((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d
    return (x1+t*(x2-x1), y1+t*(y2-y1))


FRX = re.compile(r'(\d+)/(\d+)')


def tw(t, size):
    def cw(ch):
        if ch == ' ': return .3
        if ord(ch) >= 0xAC00: return .9
        if ch in '→≤≥': return .9
        if ch in '×−=+': return .6
        return .52
    return sum(size*cw(ch) for ch in t)


def TF(f, p, t, c=K, size=15, bold=False, anchor='middle'):
    """분수(a/b)는 위아래 분수 모양으로 쓰는 글자"""
    parts = []; i = 0
    for m in FRX.finditer(t):
        if m.start() > i: parts.append(('t', t[i:m.start()]))
        parts.append(('f', m.group(1), m.group(2))); i = m.end()
    if i < len(t): parts.append(('t', t[i:]))
    fs = size*.82
    W = [tw(z[1], size) if z[0] == 't' else max(tw(z[1], fs), tw(z[2], fs))+4 for z in parts]
    x = p[0]-(sum(W)/2 if anchor == 'middle' else (sum(W) if anchor == 'end' else 0)); y = p[1]
    for z, w in zip(parts, W):
        if z[0] == 't':
            lead = len(z[1])-len(z[1].lstrip(' '))
            if z[1].strip(): f.T((x+lead*.3*size, y), z[1].strip(' '), c=c, size=size, bold=bold, anchor='start')
        else:
            cx = x+w/2; f.T((cx, y-fs*.62), z[1], c=c, size=fs, bold=bold); f.top[-1] = f.top[-1].replace('<text ', '<text data-f="n" ', 1)
            f.T((cx, y+fs*.68), z[2], c=c, size=fs, bold=bold); f.top[-1] = f.top[-1].replace('<text ', '<text data-f="d" ', 1)
            f.top.append(f'<line x1="{x+1:.1f}" y1="{y:.1f}" x2="{x+w-1:.1f}" y2="{y:.1f}" stroke="{c}" stroke-width="1.1"/>')
        x += w


def cap(f, t, y=None, c=R, size=15):
    """설명 글씨는 그림 밖(HTML)으로 → 크게 보이게"""
    if not hasattr(f, 'caps'): f.caps = []; f.capy = []
    f.caps.append(t); f.capy.append(f.h if y is None else y)


def WR(f):
    caps = getattr(f, 'caps', [])
    low = [y for y in getattr(f, 'capy', []) if y > f.h*.6]
    if low: f.h = int(min(low)-8)
    hi = [y for y in getattr(f, 'capy', []) if y < 40]
    svg = f.out()
    if hi:
        t = max(hi)+6; svg = svg.replace(f'viewBox="0 0 {f.w} {f.h}"', f'viewBox="0 {t} {f.w} {f.h-t}"', 1)
    return '<div class="amfg">'+svg+''.join(f'<div class="amcap">{esc(t)}</div>' for t in caps)+'</div>'



# ───────── M00 ─────────


def m00_sim():
    f = F(330, 210); A, Bp, C = P(60, 70), P(25, 160), P(120, 160)
    D, E, Fp = P(220, 25), P(167.5, 160), P(310, 160)
    f.shade([A, Bp, C], B, .1); f.shade([D, E, Fp], R, .1)
    f.poly([A, Bp, C]); f.poly([D, E, Fp])
    ang_mark(f, Bp, C, A, r=14, c=B); ang_mark(f, E, Fp, D, r=14, c=B)
    for p, n, o in ((A, 'A', (0, -14)), (Bp, 'B', (-12, 6)), (C, 'C', (12, 6)), (D, 'D', (0, -14)), (E, 'E', (-12, 6)), (Fp, 'F', (12, 6))): f.pt(p, n, o)
    f.lab(Bp, C, '2', c=B); f.lab(E, Fp, '3', c=R)
    cap(f, '△ABC ∽ △DEF, 닮음비 2 : 3', y=200, size=14)
    return WR(f)


def m00_cond():
    f = F(360, 150)
    def tri(x0, sc):
        return P(x0+25*sc, 105-62*sc), P(x0, 105), P(x0+62*sc, 105)
    for i, (nm, kind) in enumerate((('SSS', 'sss'), ('SAS', 'sas'), ('AA', 'aa'))):
        x0 = 8+i*120; A, Bp, C = tri(x0, .6); A2, B2, C2 = tri(x0+46, 1.0)
        f.poly([A, Bp, C]); f.poly([A2, B2, C2])
        if kind in ('sss', 'sas'):
            for (a, b), (a2, b2) in (((A, Bp), (A2, B2)), ((Bp, C), (B2, C2))): f.L(a, b, c=R, w=2.4); f.L(a2, b2, c=R, w=2.4)
        if kind == 'sss': f.L(C, A, c=R, w=2.4); f.L(C2, A2, c=R, w=2.4)
        if kind in ('sas', 'aa'): ang_mark(f, Bp, C, A, r=9, c=B); ang_mark(f, B2, C2, A2, r=12, c=B)
        if kind == 'aa': ang_mark(f, C, A, Bp, r=9, n=2, c=G2); ang_mark(f, C2, A2, B2, r=12, n=2, c=G2)
        f.T((x0+54, 128), nm, size=15, bold=True, c=R if kind != 'aa' else B)
    cap(f, '빨간 변: 길이의 비가 같다 · 호: 크기가 같은 각', y=148, size=13)
    return WR(f)


def m00_rt():
    f = F(330, 205); Bp, C = P(30, 160), P(300, 160); D = P(105, 160); A = P(105, 160-math.sqrt((105-30)*(300-105))); f.center(A, Bp, C)
    f.shade([A, Bp, D], R, .14); f.shade([A, D, C], B, .12)
    f.poly([A, Bp, C]); f.L(A, D, c=R, w=2); f.ra(A, Bp, C); f.ra(D, A, C, sz=8)
    ang_mark(f, Bp, C, A, r=16, c=G2); ang_mark(f, A, D, C, r=18, c=G2)
    for p, n in ((A, 'A'), (Bp, 'B'), (C, 'C')): f.pt(p, n)
    f.pt(D, 'D', (0, 15))
    cap(f, '△ABC ∽ △DBA ∽ △DAC', y=195, size=14)
    return WR(f)


def m00_fold():
    f = F(260, 200); A, Bp, C, D = P(40, 20), P(40, 164), P(220, 164), P(220, 20)
    Fp, E = P(148, 164), P(220, 110)
    f.shade([A, Bp, Fp], B, .12); f.shade([Fp, C, E], R, .14)
    f.poly([A, Bp, C, D]); f.L(A, E, c=K, w=1.6, dash=True); f.L(A, Fp, c=R, w=2); f.L(Fp, E, c=R, w=2)
    f.ra(Bp, A, C); f.ra(C, Bp, D); f.ra(Fp, A, E, sz=8)
    for p, n, o in ((A, 'A', (-12, -6)), (Bp, 'B', (-12, 8)), (C, 'C', (12, 8)), (D, 'D', (12, -6)), (E, 'E', (14, 0)), (Fp, 'F', (0, 15))): f.pt(p, n, o)
    cap(f, 'AE를 접는 선 → △ABF ∽ △FCE (AA 닮음)', y=195, size=13)
    return WR(f)


# ───────── M01 ─────────


def m01_tri():
    f = F(330, 250); A, Bp, C = P(165, 20), P(40, 200), P(300, 200); f.center(A, Bp, C)
    D, E = lerp(A, Bp, .45), lerp(A, C, .45)
    f.shade([A, D, E], R, .16); f.shade([D, Bp, C, E], B, .07)
    f.poly([A, Bp, C]); f.L(D, E, c=R, w=2); f.par(D, E, at=.7); f.par(Bp, C, at=.7)
    for p, n in ((A, 'A'), (Bp, 'B'), (C, 'C')): f.pt(p, n)
    f.pt(D, 'D', (-14, -2)); f.pt(E, 'E', (14, -2))
    f.lab(A, D, 'a', c=R); f.lab(D, Bp, 'b', c=B); f.lab(A, E, 'c', c=R); f.lab(E, C, 'd', c=B)
    cap(f, 'a : b = c : d   ·   작은 △ADE ∽ 큰 △ABC', y=232, size=13)
    return WR(f)


def m01_ext():
    f = F(300, 250); A = P(150, 95); Bp, C = P(70, 215), P(250, 215)
    r = .55; D = (A[0]+(A[0]-Bp[0])*r, A[1]+(A[1]-Bp[1])*r); E = (A[0]+(A[0]-C[0])*r, A[1]+(A[1]-C[1])*r); f.center(A, Bp, C, D, E)
    f.shade([A, D, E], R, .16); f.shade([A, Bp, C], B, .08)
    f.poly([A, Bp, C]); f.L(D, E); f.L(A, D); f.L(A, E); f.par(E, D); f.par(Bp, C)
    f.pt(A, 'A', (18, 2)); f.pt(Bp, 'B'); f.pt(C, 'C'); f.pt(D, 'D', (12, -8)); f.pt(E, 'E', (-12, -8))
    cap(f, '모래시계 모양도 같은 비', y=238, size=13)
    return WR(f)


def m01_bis():
    f = F(330, 245); A, Bp, C = P(120, 25), P(30, 195), P(300, 195); f.center(A, Bp, C)
    ab, ac = math.dist(A, Bp), math.dist(A, C); D = lerp(Bp, C, ab/(ab+ac))
    f.shade([A, Bp, D], R, .13); f.shade([A, D, C], B, .11)
    f.poly([A, Bp, C]); f.L(A, D, c=R, w=2)
    ang_mark(f, A, Bp, D, 22); ang_mark(f, A, D, C, 26)
    T1 = lerp(A, lerp(Bp, D, .5), .26); T2 = lerp(A, lerp(D, C, .5), .22)
    f.T(T1, '●', size=6); f.T(T2, '●', size=6)
    for p, n in ((A, 'A'), (Bp, 'B'), (C, 'C')): f.pt(p, n)
    f.pt(D, 'D', (0, 16))
    f.lab(A, Bp, 'a', c=R); f.lab(A, C, 'b', c=B); f.lab(Bp, D, 'x', ref=A, c=R); f.lab(D, C, 'y', ref=A, c=B)
    cap(f, 'x : y = a : b', y=232)
    return WR(f)


def m01_exbis():
    f = F(340, 230); Bp = P(20, 185); Dd = P(325, 185); C = lerp(Bp, Dd, .45); A = P(110, 45); f.center(A, Bp, C)
    E = lerp(Bp, A, 1.3)
    f.poly([A, Bp, C]); f.L(C, Dd, dash=True); f.L(A, Dd, c=R, w=2); f.L(A, E, dash=True)
    ang_mark(f, A, E, Dd, 18); ang_mark(f, A, Dd, C, 22)
    for p, n in ((A, 'A'), (Bp, 'B'), (C, 'C'), (E, '')): f.pt(p, n)
    f.pt(Dd, 'D', (0, 16))
    f.lab(A, Bp, 'a', c=R); f.lab(A, C, 'b', ref=Bp, c=B)
    cap(f, '외각의 이등분선: BD : CD = a : b', y=215, size=13)
    return WR(f)


def m01_par3():
    f = F(330, 230); ys = [35, 95, 185]
    for y, n in zip(ys, 'lmn'): f.L(P(15, y), P(300, y)); f.T((314, y), n, it=True, size=15)
    p = [P(60+20*(y-ys[0])/150, y) for y in ys]; q = [P(170+80*(y-ys[0])/150, y) for y in ys]
    f.L(P(57, 15), P(85, 210)); f.L(P(159, 15), P(275, 210))
    for z in p+q: f.dot(z)
    f.lab(p[0], p[1], 'a', ref=(400, 100), c=R); f.lab(p[1], p[2], 'b', ref=(400, 100), c=B)
    f.lab(q[0], q[1], "a′", ref=(0, 100), c=R); f.lab(q[1], q[2], "b′", ref=(0, 100), c=B)
    cap(f, "a : b = a′ : b′", y=215)
    return WR(f)


def m01_trap():
    f = F(330, 250); A, Dd, Bp, C = P(110, 30), P(220, 30), P(40, 190), P(300, 190); f.center(A, Bp, C, Dd)
    t = 2/3; E = lerp(A, Bp, t); Fp = lerp(Dd, C, t); G = lerp(A, C, t)
    f.shade([A, Bp, C], B, .06)
    f.poly([A, Bp, C, Dd]); f.L(E, Fp, c=R, w=2); f.L(A, C, dash=True, c=B)
    f.par(A, Dd); f.par(E, Fp); f.par(Bp, C)
    for p, n in ((A, 'A'), (Bp, 'B'), (C, 'C'), (Dd, 'D'), (E, 'E'), (Fp, 'F')): f.pt(p, n)
    f.pt(G, 'G', (-2, -13))
    f.lab(A, E, 'm', c=R); f.lab(E, Bp, 'n', c=B)
    cap(f, 'EF = EG + GF', y=232)
    return WR(f)


def m01_poles():
    f = F(330, 255); Bp, Dd = P(50, 195), P(290, 195); A, C = P(50, 75), P(290, 30); f.center(A, Bp, C, Dd)
    E = X(A, Dd, Bp, C); Fp = (E[0], 195)
    f.L(A, Bp, w=2.2); f.L(C, Dd, w=2.2); f.L(Bp, Dd); f.L(A, Dd); f.L(Bp, C); f.L(E, Fp, c=R, w=2)
    f.ra(Bp, A, Dd); f.ra(Dd, C, Bp); f.ra(Fp, E, Dd, sz=8)
    for p, n in ((A, 'A'), (Bp, 'B'), (C, 'C'), (Dd, 'D'), (Fp, 'F')): f.pt(p, n)
    f.pt(E, 'E', (0, -14))
    f.lab(A, Bp, 'a', c=K); f.lab(C, Dd, 'b', c=K); f.lab(E, Fp, 'EF', c=R, size=12)
    cap(f, 'EF = ab ÷ (a + b)', y=238)
    return WR(f)

# ───────── M02 ─────────


def m02_mid():
    f = F(330, 245); A, Bp, C = P(150, 22), P(40, 195), P(300, 195); f.center(A, Bp, C)
    M, N = mid(A, Bp), mid(A, C)
    f.shade([A, M, N], R, .14)
    f.poly([A, Bp, C]); f.L(M, N, c=R, w=2); f.par(M, N, at=.65); f.par(Bp, C, at=.65)
    f.tick(A, M); f.tick(M, Bp); f.tick(A, N, 2); f.tick(N, C, 2)
    for p, n in ((A, 'A'), (Bp, 'B'), (C, 'C')): f.pt(p, n)
    f.pt(M, 'M', (-15, 0)); f.pt(N, 'N', (15, 0))
    f.lab(Bp, C, '2k', ref=A); f.lab(M, N, 'k', ref=(170, 400), c=R)
    cap(f, 'MN // BC,  MN = BC의 절반', y=230, size=13)
    return WR(f)


def m02_quad():
    f = F(300, 240); A, Bp, C, Dd = P(80, 30), P(25, 170), P(250, 205), P(270, 55); f.center(A, Bp, C, Dd)
    Ps = [mid(A, Bp), mid(Bp, C), mid(C, Dd), mid(Dd, A)]
    f.shade(Ps, R, .14); f.poly([A, Bp, C, Dd]); f.L(A, C, dash=True, c=B); f.L(Bp, Dd, dash=True, c=B); f.poly(Ps, stroke=R, w=2)
    for p, n in ((A, 'A'), (Bp, 'B'), (C, 'C'), (Dd, 'D')): f.pt(p, n)
    for z in Ps: f.dot(z)
    cap(f, '네 중점을 이으면 평행사변형', y=226, size=13)
    return WR(f)


def m02_trap():
    f = F(330, 225); A, Dd, Bp, C = P(110, 30), P(220, 30), P(40, 180), P(300, 180); f.center(A, Bp, C, Dd)
    M, N = mid(A, Bp), mid(Dd, C)
    f.poly([A, Bp, C, Dd]); f.L(M, N, c=R, w=2); f.par(A, Dd); f.par(M, N); f.par(Bp, C)
    f.tick(A, M); f.tick(M, Bp); f.tick(Dd, N, 2); f.tick(N, C, 2)
    for p, n in ((A, 'A'), (Bp, 'B'), (C, 'C'), (Dd, 'D')): f.pt(p, n)
    f.pt(M, 'M', (-15, 0)); f.pt(N, 'N', (15, 0))
    f.lab(A, Dd, 'a', ref=(165, 300)); f.lab(Bp, C, 'b', ref=(165, 0))
    cap(f, 'MN = (a + b) ÷ 2', y=212)
    return WR(f)


def m02_cen():
    f = F(330, 245); A, Bp, C = P(130, 20), P(30, 200), P(300, 200); f.center(A, Bp, C)
    D, E, Fp = mid(Bp, C), mid(C, A), mid(A, Bp); Gc = ((A[0]+Bp[0]+C[0])/3, (A[1]+Bp[1]+C[1])/3)
    f.poly([A, Bp, C]); f.L(A, D, c=R, w=2); f.L(Bp, E); f.L(C, Fp)
    f.tick(Bp, D); f.tick(D, C)
    f.dot(Gc, R, 3.2)
    for p, n in ((A, 'A'), (Bp, 'B'), (C, 'C')): f.pt(p, n)
    f.pt(D, 'D', (0, 15)); f.pt(Gc, 'G', (16, -2), c=R)
    f.lab(A, Gc, '2', c=R, size=15); f.lab(Gc, D, '1', c=R, size=15)
    cap(f, 'AG : GD = 2 : 1', y=232)
    return WR(f)


def m02_six():
    f = F(300, 240); A, Bp, C = P(130, 20), P(25, 195), P(275, 195); f.center(A, Bp, C)
    D, E, Fp = mid(Bp, C), mid(C, A), mid(A, Bp); Gc = ((A[0]+Bp[0]+C[0])/3, (A[1]+Bp[1]+C[1])/3)
    cols = [R, B, G2, R, B, G2]
    for i, (p, q) in enumerate([(A, Fp), (Fp, Bp), (Bp, D), (D, C), (C, E), (E, A)]):
        f.shade([p, q, Gc], cols[i], .10+.08*(i % 2))
    f.poly([A, Bp, C]); f.L(A, D); f.L(Bp, E); f.L(C, Fp); f.dot(Gc, R, 3)
    f.pt(Gc, 'G', (16, 4), c=R)
    cap(f, '6조각 넓이가 모두 같다 (각 1/6)', y=222, size=14)
    return WR(f)

# ───────── M03 ─────────


def m03_ratio():
    f = F(330, 185)
    for (x0, s, lb, cl) in ((30, 1, 'm', B), (175, 1.6, 'n', R)):
        a = 55*s; d = a*.35; y0 = 150
        f.poly([P(x0, y0-a), P(x0+a, y0-a), P(x0+a, y0), P(x0, y0)], fill=cl, op=.08, stroke=K)
        f.poly([P(x0, y0-a), P(x0+d, y0-a-d), P(x0+a+d, y0-a-d), P(x0+a, y0-a)])
        f.poly([P(x0+a, y0-a), P(x0+a+d, y0-a-d), P(x0+a+d, y0-d), P(x0+a, y0)])
        f.T((x0+a/2, y0+15), lb, c=cl, size=15, it=True, bold=True)
    cap(f, '길이의 비  m : n'); cap(f, '넓이의 비  m² : n²'); cap(f, '부피의 비  m³ : n³')
    return WR(f)


def m03_cone():
    f = F(240, 225); Ap = P(120, 20); by = 200; W = 95
    ys = [Ap[1]+(by-Ap[1])*k for k in (2/3, 1/3)]
    def half(y): return W*(y-Ap[1])/(by-Ap[1])
    cl = [R, B, G2]
    f.shade([Ap, P(Ap[0]-half(ys[1]), ys[1]), P(Ap[0]+half(ys[1]), ys[1])], R, .15)
    f.shade([P(Ap[0]-half(ys[1]), ys[1]), P(Ap[0]+half(ys[1]), ys[1]), P(Ap[0]+half(ys[0]), ys[0]), P(Ap[0]-half(ys[0]), ys[0])], B, .12)
    f.shade([P(Ap[0]-half(ys[0]), ys[0]), P(Ap[0]+half(ys[0]), ys[0]), P(Ap[0]+W, by), P(Ap[0]-W, by)], G2, .12)
    f.L(Ap, P(Ap[0]-W, by)); f.L(Ap, P(Ap[0]+W, by)); f.ell(P(Ap[0], by), W, W/6)
    for y in ys: f.ell(P(Ap[0], y), half(y), half(y)/6, dash=True)
    cap(f, '부피의 비  1 : 8 : 27'); cap(f, '나눈 세 부분  1 : 7 : 19')
    for y, t, c in ((ys[1]-18, '1', R), ((ys[0]+ys[1])/2, '7', B), ((ys[0]+by)/2, '19', G2)): f.T((Ap[0], y+6), t, c=c, size=14, bold=True)
    return WR(f)


def m03_rt():
    f = F(330, 195); Bp, C = P(30, 150), P(300, 150); D = P(105, 150); A = P(105, 150-math.sqrt((105-30)*(300-105))); f.center(A, Bp, C)
    f.shade([A, Bp, D], R, .14); f.shade([A, D, C], B, .1)
    f.poly([A, Bp, C]); f.L(A, D, c=R, w=2); f.ra(A, Bp, C); f.ra(D, A, C, sz=8)
    for p, n in ((A, 'A'), (Bp, 'B'), (C, 'C')): f.pt(p, n)
    f.pt(D, 'D', (0, 15))
    cap(f, 'AD² = BD × DC,  AB² = BD × BC', y=185, size=14)
    return WR(f)


def m03_shadow():
    f = F(330, 225); g = 180
    f.L(P(10, g), P(320, g), w=1.3)
    s0, s1 = P(40, g), P(40, g-50); f.L(s0, s1, w=2.6, c='#7a4b1e'); f.L(s1, P(90, g), dash=True, c='#c9a227')
    f.L(s0, P(90, g), c=R, w=2.2)
    t0, t1 = P(160, g), P(160, g-150); f.L(t0, t1, w=3.2, c='#7a4b1e'); f.circ(P(160, g-150), 18, fill=G2, stroke=G2)
    f.L(t1, P(310, g), dash=True, c='#c9a227'); f.L(t0, P(310, g), c=R, w=2.2)
    f.T((25, g-25), '막대', size=12); f.T((65, g+14), '그림자', size=12, c=R)
    f.T((140, g-75), '나무', size=12); f.T((235, g+14), '나무 그림자', size=12, c=R)
    cap(f, '막대 : 그림자 = 나무 : 나무 그림자', y=212)
    return WR(f)

# ───────── M04 ─────────


def m04_pyth():
    f = F(330, 300); C = P(130, 190); A = P(130, 120); Bp = P(225, 190); f.center(A, Bp, C)
    a = 70; b = 95
    f.poly([P(130-a, 120), P(130, 120), P(130, 190), P(130-a, 190)], fill=B, op=.12, stroke=B)
    f.poly([P(130, 190), P(225, 190), P(225, 285), P(130, 285)], fill=G2, op=.12, stroke=G2)
    vx, vy = Bp[0]-A[0], Bp[1]-A[1]
    q1 = (A[0]+vy, A[1]-vx); q2 = (Bp[0]+vy, Bp[1]-vx)
    f.poly([A, Bp, q2, q1], fill=R, op=.12, stroke=R)
    f.poly([A, Bp, C], w=2); f.ra(C, A, Bp)
    f.T((130-a/2, 155), 'a²', c=B, size=16, bold=True); f.T((177, 240), 'b²', c=G2, size=16, bold=True)
    f.T(((A[0]+Bp[0]+q1[0]+q2[0])/4, (A[1]+Bp[1]+q1[1]+q2[1])/4), 'c²', c=R, size=16, bold=True)
    f.T((122, 156), 'a', it=True, size=14); f.T((177, 200), 'b', it=True, size=14); f.T((185, 148), 'c', it=True, size=14)
    cap(f, 'a² + b² = c²', y=10)
    return WR(f)


def m04_kinds():
    f = F(340, 140)
    tris = [((15, 120), (105, 120), (70, 40), '예각', 'c² < a² + b²'), ((125, 120), (215, 120), (125, 40), '직각', 'c² = a² + b²'), ((235, 120), (330, 120), (250, 70), '둔각', 'c² > a² + b²')]
    for i, (p, q, r, nm, fm) in enumerate(tris):
        p, q, r = P(*p), P(*q), P(*r); f.poly([p, q, r])
        sides = [(p, q, r), (q, r, p), (r, p, q)]; a0, b0, o = max(sides, key=lambda z: math.dist(z[0], z[1]))
        f.L(a0, b0, c=R, w=2.2); f.lab(a0, b0, 'c', ref=o, c=R)
        if i == 1: f.ra(p, q, r)
        cx = (p[0]+q[0])/2
        f.T((cx, 18), nm+'삼각형', size=13, bold=True)
    cap(f, '예각: c² < a² + b²'); cap(f, '직각: c² = a² + b²'); cap(f, '둔각: c² > a² + b²')
    return WR(f)


def m04_xy():
    f = F(300, 230); O = P(40, 200); k = 26
    def m(x, y): return P(O[0]+x*k, O[1]-y*k)
    for x in range(0, 10): f.L(m(x, 0), m(x, 7), c='#e2e2e2', w=.8)
    for y in range(0, 8): f.L(m(0, y), m(9, y), c='#e2e2e2', w=.8)
    f.L(m(0, 0), m(9.6, 0), w=1.3); f.L(m(0, 0), m(0, 7.4), w=1.3)
    f.T((m(9.6, 0)[0], m(0, 0)[1]+12), 'x', it=True, size=13); f.T((m(0, 7.4)[0]+10, m(0, 7.4)[1]), 'y', it=True, size=13); f.T((O[0]-9, O[1]+11), 'O', it=True, size=12)
    A, Bp, H = m(1, 1), m(7, 6), m(7, 1)
    f.L(A, H, c=B, w=1.8, dash=True); f.L(H, Bp, c=B, w=1.8, dash=True); f.L(A, Bp, c=R, w=2.2); f.ra(H, A, Bp, sz=8)
    f.dot(A); f.dot(Bp)
    f.T((A[0]-4, A[1]-14), 'A(1, 1)', size=12); f.T((Bp[0]-30, Bp[1]-6), 'B(7, 6)', size=12)
    f.T(((A[0]+H[0])/2, A[1]+14), '6', c=B, size=13, bold=True); f.T((H[0]+12, (H[1]+Bp[1])/2), '5', c=B, size=13, bold=True)
    cap(f, 'AB² = 6² + 5²', y=10)
    return WR(f)


def m04_cuboid():
    f = F(300, 220); a, b, d = 150, 100, 60; x0, y0 = 40, 195
    A = P(x0, y0); Bp = P(x0+a, y0); C = P(x0+a+d, y0-d*.7); Dd = P(x0+d, y0-d*.7)
    up = lambda p: P(p[0], p[1]-b)
    f.L(Dd, A, dash=True, c='#888'); f.L(Dd, C, dash=True, c='#888'); f.L(Dd, up(Dd), dash=True, c='#888')
    f.L(A, Bp); f.L(Bp, C); f.L(A, up(A)); f.L(Bp, up(Bp)); f.L(C, up(C))
    f.poly([up(A), up(Bp), up(C), up(Dd)])
    f.L(A, C, c=B, w=1.8, dash=True); f.L(A, up(C), c=R, w=2.4)
    f.T(((A[0]+Bp[0])/2, y0+14), '가로', size=12); f.T((Bp[0]+d/2+12, (Bp[1]+C[1])/2+8), '세로', size=12); f.T((C[0]+18, C[1]-b/2), '높이', size=12)
    cap(f, '대각선² = 가로² + 세로² + 높이²', y=10)
    return WR(f)

# ───────── M05 ─────────


def m05_tree():
    f = F(330, 215)
    f.T((55, 15), '티셔츠 2', size=12, bold=True); f.T((200, 15), '바지 3', size=12, bold=True)
    roots = [P(55, 60), P(55, 150)]; names = ['흰', '검']
    for i, r in enumerate(roots):
        f.circ(r, 15, stroke=B); f.T(r, names[i], size=12, c=B)
        for j in range(3):
            q = P(200, r[1]-28+28*j); f.L(P(r[0]+15, r[1]), P(q[0]-12, q[1]), w=1.2); f.circ(q, 11, stroke=R); f.T(q, str(j+1), size=11, c=R)
    f.T((285, 92), '2 × 3', size=15, bold=True, c=R); f.T((285, 114), '= 6가지', size=13, bold=True, c=R)
    cap(f, '동시에(잇달아) 일어나면 → 곱하기', y=205)
    return WR(f)


def m05_line():
    f = F(330, 120); ws = ['4', '3', '2', '1']
    for i, t in enumerate(ws):
        x = 30+i*62; f.poly([P(x, 30), P(x+48, 30), P(x+48, 78), P(x, 78)]); f.T((x+24, 54), t, size=18, bold=True, c=R)
        f.T((x+24, 94), f'{i+1}번째', size=11)
        if i < 3: f.T((x+55, 54), '×', size=15)
    f.T((295, 54), '= 24', size=15, bold=True, c=R)
    cap(f, '4명을 한 줄로: 자리마다 남은 사람 수를 곱한다', y=10)
    return WR(f)


def m05_num():
    f = F(330, 130)
    for i, (nm, t, c) in enumerate([('십의 자리', '4', R), ('일의 자리', '4', B)]):
        x = 60+i*110; f.poly([P(x, 35), P(x+70, 35), P(x+70, 85), P(x, 85)]); f.T((x+35, 60), t, size=20, bold=True, c=c); f.T((x+35, 100), nm, size=12)
    f.T((150, 60), '×', size=16); f.T((280, 60), '= 16', size=16, bold=True, c=R)
    cap(f, '0, 1, 2, 3, 4 카드로 두 자리 수 만들기', y=10)
    cap(f, '십의 자리는 0 빼고 4장, 일의 자리는 남은 4장', y=120)
    return WR(f)


def m05_pick():
    f = F(220, 165); pts = {'A': P(60, 30), 'B': P(160, 30), 'C': P(160, 130), 'D': P(60, 130)}
    ks = list(pts)
    for i in range(4):
        for j in range(i+1, 4): f.L(pts[ks[i]], pts[ks[j]], c=R, w=1.6)
    for k, p in pts.items(): f.dot(p, r=4); f.pt(p, k, (0, -14) if p[1] < 80 else (0, 15))
    cap(f, '4명 중 2명 뽑기(같은 자격): 4 × 3 ÷ 2 = 6 → 선분 6개', y=10)
    return WR(f)

# ───────── M06 ─────────


def m06_line():
    f = F(330, 115); y = 55; x0, x1 = 60, 270
    f.L(P(x0, y), P(x1, y), w=2)
    for x, t, d in ((x0, '0', '절대 안 일어남'), ((x0+x1)/2, '1/2', '반반'), (x1, '1', '반드시 일어남')):
        f.L(P(x, y-8), P(x, y+8), w=2); TF(f, (x, y-22), t, size=15, bold=True, c=R); f.T((x, y+24), d, size=11.5, c=B)
    cap(f, '0 ≤ p ≤ 1', y=102)
    return WR(f)


def m06_not():
    f = F(330, 80); x0, x1, y = 20, 310, 22
    xp = x0+(x1-x0)*.35
    f.poly([P(x0, y), P(xp, y), P(xp, y+30), P(x0, y+30)], fill=R, op=.2, stroke=K)
    f.poly([P(xp, y), P(x1, y), P(x1, y+30), P(xp, y+30)], fill=B, op=.1, stroke=K)
    f.T(((x0+xp)/2, y+15), 'p', size=15, bold=True, c=R, it=True); f.T(((xp+x1)/2, y+15), '1 − p', size=15, bold=True, c=B)
    cap(f, '일어날 확률 + 일어나지 않을 확률 = 1', y=70)
    return WR(f)


def m06_tree():
    f = F(330, 215); r = P(25, 95)
    f.dot(r, r=3)
    for i, (a, pa) in enumerate((('앞', '1/2'), ('뒤', '1/2'))):
        q = P(115, 45+100*i); f.L(r, P(q[0]-12, q[1]), w=1.3); f.circ(q, 12, stroke=B); f.T(q, a, size=12, c=B); TF(f, ((r[0]+q[0])/2-6, (r[1]+q[1])/2-10+20*i), pa, size=12)
        for j, (b, pb) in enumerate((('앞', '1/2'), ('뒤', '1/2'))):
            s = P(210, q[1]-22+44*j); f.L(P(q[0]+12, q[1]), P(s[0]-11, s[1]), w=1.2); f.circ(s, 11, stroke=B); f.T(s, b, size=11, c=B)
            if i == 0 and j == 0: TF(f, (282, s[1]), '1/2 × 1/2 = 1/4', size=13, c=R, bold=True)
    cap(f, '동전 2번 다 앞면일 확률: 곱하기', y=205)
    return WR(f)


def m06_bag():
    f = F(340, 190)
    for k, (x, ttl, sec, c) in enumerate(((10, '다시 넣는다', '3/5 × 3/5', B), (178, '다시 넣지 않는다', '3/5 × 2/4', R))):
        f.T((x+76, 14), ttl, size=13, bold=True, c=c)
        f.path(f'M{x+20},40 Q{x+10},110 {x+40},120 L{x+112},120 Q{x+142},110 {x+132},40 Z', c=K, w=1.4)
        for i in range(5):
            col = R if i < 3 else '#fff'; px = x+42+(i % 3)*34; py = 68+(i//3)*30
            f.circ(P(px, py), 11, stroke=K, fill=col, w=1.2)
        f.T((x+76, 142), '빨강 2번 연속', size=12)
        TF(f, (x+76, 170), sec, size=15, bold=True, c=c)
    return WR(f)


def m06_dice():
    f = F(300, 265); x0, y0, s = 70, 50, 30
    f.T((x0+3*s, 16), '주사위 A', size=12, bold=True); f.T((22, y0+3*s), 'B', size=12, bold=True)
    for i in range(6):
        f.T((x0+s*i+s/2, y0-10), str(i+1), size=12, c=B); f.T((x0-12, y0+s*i+s/2), str(i+1), size=12, c=B)
        for j in range(6):
            sm = i+j+2; xx, yy = x0+s*i, y0+s*j
            f.poly([P(xx, yy), P(xx+s, yy), P(xx+s, yy+s), P(xx, yy+s)], fill=R if sm == 7 else 'none', op=.2, stroke='#999', w=.8)
            f.T((xx+s/2, yy+s/2), str(sm), size=11, c=R if sm == 7 else K, bold=sm == 7)
    cap(f, '모두 36가지, 합 7은 6가지 → 6/36 = 1/6', y=y0+6*s+25)
    return WR(f)


MNFIG = {
    'M00': [['닮음의 뜻', [m00_sim()]], ['삼각형의 닮음 조건', [m00_cond()]], ['직각삼각형의 닮음', [m00_rt()]], ['접기와 닮음', [m00_fold()]]],
    'M01': [['삼각형과 평행선', [m01_tri(), m01_ext()]], ['각의 이등분선', [m01_bis(), m01_exbis()]], ['평행선 사이', [m01_par3()]], ['사다리꼴', [m01_trap()]], ['두 기둥', [m01_poles()]]],
    'M02': [['두 변의 중점', [m02_mid(), m02_quad()]], ['사다리꼴', [m02_trap()]], ['무게중심', [m02_cen(), m02_six()]]],
    'M03': [['닮음비가', [m03_ratio()]], ['원뿔 자르기', [m03_cone()]], ['직각삼각형 속', [m03_rt()]], ['닮음의 활용', [m03_shadow()]]],
    'M04': [['피타고라스 정리', [m04_pyth()]], ['삼각형의 종류', [m04_kinds()]], ['활용', [m04_xy(), m04_cuboid()]]],
    'M05': [['기본 법칙', [m05_tree()]], ['한 줄로 세우기', [m05_line()]], ['자연수 만들기', [m05_num()]], ['대표 뽑기', [m05_pick()]]],
    'M06': [['확률의 뜻', [m06_line(), m06_not()]], ['확률의 계산', [m06_tree()]], ['연속하여 꺼내기', [m06_bag()]], ['자주 쓰는 값', [m06_dice()]]],
}

if __name__ == '__main__':
    js = 'window.MNFIG='+json.dumps(MNFIG, ensure_ascii=False)+';'
    js = js.replace('</', '<\\/')
    open(sys.argv[1] if len(sys.argv) > 1 else '/home/user/amgissam-data/mnfig.js', 'w').write(js)
    # 미리보기
    h = ['<html><head><meta charset="utf-8"><style>body{width:390px;margin:0;padding:8px;font-family:sans-serif}.amfg{width:100%;margin:4px auto}.amfg svg{width:58%!important;max-width:230px!important;margin:0 auto!important;display:block}.amcap{font-size:15.5px;font-weight:700;color:#c0392b;text-align:center;line-height:1.4}svg [stroke="#222"]{stroke-width:1.15}h4{margin:10px 0 2px}</style></head><body>']
    for u, L in MNFIG.items():
        for sec, svgs in L:
            h.append(f'<h4>{u} ▶ {sec}</h4>'+''.join(svgs))
    open('/tmp/mnfig_prev.html', 'w').write(''.join(h)+'</body></html>')
    print('size', len(js.encode()), 'figs', sum(len(s) for L in MNFIG.values() for _, s in L))
