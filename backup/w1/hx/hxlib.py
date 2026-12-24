"""고등 수학(미적분Ⅰ·확률과 통계) 그림 도구. mxlib(중등 수학)을 그대로 쓰고, 그래프·확률 그림만 더함.
단원 모듈 형식은 mx와 같음: U, TIP, TRAP, NOTE, NF, P,a=mk().  빌드: python3 build.py KEY"""
import sys, math
sys.path.insert(0, '/home/claude/w1/mx')
from mxlib import *          # mk, table, cards, venn, coord, tb, build, F, R, B, K ...
from mxlib import build as _mxbuild

G = '#888'


def _frac_lab(v):
    if isinstance(v, str): return v
    if abs(v - round(v)) < 1e-9: return str(int(round(v))) if v >= 0 else '−' + str(int(round(-v)))
    return ('%.2f' % v).rstrip('0').rstrip('.').replace('-', '−')


def gr(sol, segs=(), rng=(-3, 3, -3, 3), w=300, h=260, od=(), cd=(), xt=None, yt=None, guide=(), lab=(),
       fill=(), grid=False, names=(), hl=(), vlines=(), O=True, xl='x', yl='y', arrows=True, sw=2, eq=False):
    """함수 그래프.
    segs  : [(함수, x0, x1)] 또는 [(함수, x0, x1, 색)] 또는 [('seg',(x0,y0),(x1,y1))] 직선 조각
    od/cd : 열린 점 / 닫힌 점 [(x,y)]
    xt/yt : 눈금 [(값, '라벨')] (None이면 정수 눈금 자동)
    guide : 점선 안내 [(x,y)] → x축·y축까지 점선
    lab   : 글자 [((x,y),'글자', 'start'|'middle'|'end')]
    fill  : 넓이 색칠 [(f,g,x0,x1)]  f 위, g 아래 (g=None이면 x축)
    hl    : 해설 그림(sol)에서만 빨강으로 그릴 조각 [(함수,x0,x1)]
    names : 점 이름 [((x,y),'P', dx, dy)]"""
    xa, xb, ya, yb = rng
    kx = (w - 34) / (xb - xa); ky = (h - 30) / (yb - ya)
    if eq: kx = ky = min(kx, ky)
    W = (xb - xa) * kx + 34; H = (yb - ya) * ky + 30
    f = F(int(W), int(H), sol)
    ox = 17 - xa * kx; oy = H - 15 + ya * ky
    m = lambda x, y: (ox + x * kx, oy - y * ky)
    if grid:
        for x in range(math.ceil(xa), math.floor(xb) + 1): f.L(m(x, ya), m(x, yb), c='#eeeeee', w=.8)
        for y in range(math.ceil(ya), math.floor(yb) + 1): f.L(m(xa, y), m(xb, y), c='#eeeeee', w=.8)
    for ff, gg, x0, x1 in fill:
        N = 80; up = [m(x0 + (x1 - x0) * i / N, ff(x0 + (x1 - x0) * i / N)) for i in range(N + 1)]
        dn = [m(x0 + (x1 - x0) * i / N, (gg(x0 + (x1 - x0) * i / N) if gg else 0)) for i in range(N, -1, -1)]
        f.poly(up + dn, fill='#9e9e9e' if not sol else '#f3b0b0', stroke='none', w=0, op=.35)
    # 축
    if O:
        f.L(m(xa, 0), m(xb, 0), w=1.2); f.L(m(0, ya), m(0, yb), w=1.2)
        if arrows:
            a = m(xb, 0); f.poly([(a[0] + 6, a[1]), (a[0] - 2, a[1] - 4), (a[0] - 2, a[1] + 4)], fill=K, w=0)
            a = m(0, yb); f.poly([(a[0], a[1] - 6), (a[0] - 4, a[1] + 2), (a[0] + 4, a[1] + 2)], fill=K, w=0)
        f.T((m(xb, 0)[0] - 2, m(xb, 0)[1] + 13), xl, it=True, size=14)
        f.T((m(0, yb)[0] + 11, m(0, yb)[1] + 4), yl, it=True, size=14)
        f.T((m(0, 0)[0] - 9, m(0, 0)[1] + 12), 'O', it=True, size=13)
    stx = max(1, math.ceil((xb - xa) / 9)); sty = max(1, math.ceil((yb - ya) / 9))
    if xt is None: xt = [(x, _frac_lab(x)) for x in range(math.ceil(xa), math.floor(xb) + 1) if x and x < xb - .01 and x % stx == 0]
    if yt is None: yt = [(y, _frac_lab(y)) for y in range(math.ceil(ya), math.floor(yb) + 1) if y and y < yb - .01 and y % sty == 0]
    for x, t in xt:
        p = m(x, 0); f.L((p[0], p[1] - 3), (p[0], p[1] + 3), w=1); f.T((p[0], p[1] + 13), t, size=12, c='#333')
    for y, t in yt:
        p = m(0, y); f.L((p[0] - 3, p[1]), (p[0] + 3, p[1]), w=1); f.T((p[0] - 6, p[1]), t, size=12, c='#333', anchor='end')
    for x, y in guide:
        f.L(m(x, y), m(x, 0), c=G, w=1, dash=True); f.L(m(x, y), m(0, y), c=G, w=1, dash=True)
    for x in vlines: f.L(m(x, ya), m(x, yb), c=G, w=1, dash=True)

    def curve(fn, x0, x1, c, ww, dash=False):
        ps = []; N = 240; out = []
        for i in range(N + 1):
            x = x0 + (x1 - x0) * i / N
            try: y = fn(x)
            except Exception: y = None
            if y is None or y < ya - .05 or y > yb + .05:
                if len(ps) > 1: out.append(ps)
                ps = []; continue
            ps.append(m(x, y))
        if len(ps) > 1: out.append(ps)
        for ps in out:
            d = ' stroke-dasharray="5 4"' if dash else ''
            f.el.append('<polyline points="' + ' '.join('%.1f,%.1f' % p for p in ps) + '" fill="none" stroke="%s" stroke-width="%s"%s stroke-linejoin="round"/>' % (c, ww, d))
    for s in segs:
        if s[0] == 'seg':
            f.L(m(*s[1]), m(*s[2]), w=sw, c=s[3] if len(s) > 3 else K)
        elif s[0] == 'dash':
            f.L(m(*s[1]), m(*s[2]), w=1.2, c=s[3] if len(s) > 3 else G, dash=True)
        else:
            curve(s[0], s[1], s[2], s[3] if len(s) > 3 else K, sw)
    if sol:
        for s in hl: curve(s[0], s[1], s[2], R, 2.4)
    for x, y in cd: f.dot(m(x, y), r=3.4)
    for x, y in od: f.top.append('<circle cx="%.1f" cy="%.1f" r="3.4" fill="#fff" stroke="%s" stroke-width="1.5"/>' % (m(x, y)[0], m(x, y)[1], K))
    for (x, y), t, *an in lab:
        anc = an[0] if an else 'start'
        p = m(x, y); tw = len(t) * 7.2
        if anc == 'start' and p[0] + tw > W - 2: p = (W - 2, p[1]); anc = 'end'
        if anc == 'end' and p[0] - tw < 2: p = (2, p[1]); anc = 'start'
        f.T(p, t, size=13, anchor=anc, it=t.startswith('y') or len(t) <= 2)
    for (x, y), t, dx, dy in names:
        p = m(x, y); f.T((p[0] + dx, p[1] + dy), t, size=14, it=True)
    return f.out()


def poly_fn(*c):
    """poly_fn(1,0,-3,2) = x³ − 3x + 2 (높은 차수부터)"""
    return lambda x: sum(a * x ** (len(c) - 1 - i) for i, a in enumerate(c))


def signtab(sol, xs, rows, w=None, hl=()):
    """증감표: xs=['…','−1','…','1','…'], rows=[('f′(x)',['+','0','−','0','+']),('f(x)',['↗','극대','↘','극소','↗'])]"""
    data = [['x'] + xs] + [[n] + v for n, v in rows]
    return table(sol, data, cw=[62] + [46] * len(xs), hl=hl)


def grid_path(sol, cols, rows, A='A', B_='B', block=(), via=(), cut=(), w=None, h=None, s=34, hl=()):
    """최단 경로 바둑판: cols×rows 칸. block=[(x,y,'h'|'v')] 끊긴 길, via=[(x,y,'P')] 지나는 점, cut=[(x,y)] 지날 수 없는 점(×)"""
    W = cols * s + 50; H = rows * s + 44
    f = F(W, H, sol); m = lambda x, y: (25 + x * s, H - 22 - y * s)
    bl = set((a, b, c) for a, b, c in block)
    for y in range(rows + 1):
        for x in range(cols):
            if (x, y, 'h') in bl: f.L(m(x, y), m(x + .3, y), w=1.4); f.L(m(x + .7, y), m(x + 1, y), w=1.4); continue
            f.L(m(x, y), m(x + 1, y), w=1.4)
    for x in range(cols + 1):
        for y in range(rows):
            if (x, y, 'v') in bl: f.L(m(x, y), m(x, y + .3), w=1.4); f.L(m(x, y + .7), m(x, y + 1), w=1.4); continue
            f.L(m(x, y), m(x, y + 1), w=1.4)
    f.dot(m(0, 0), r=3.6); f.dot(m(cols, rows), r=3.6)
    f.T((m(0, 0)[0] - 10, m(0, 0)[1] + 12), A, size=15, it=True); f.T((m(cols, rows)[0] + 10, m(cols, rows)[1] - 10), B_, size=15, it=True)
    for x, y, t in via: f.dot(m(x, y), r=3.6); f.T((m(x, y)[0] + 9, m(x, y)[1] - 9), t, size=15, it=True)
    for x, y in cut:
        p = m(x, y); f.L((p[0] - 6, p[1] - 6), (p[0] + 6, p[1] + 6), c=R, w=2); f.L((p[0] - 6, p[1] + 6), (p[0] + 6, p[1] - 6), c=R, w=2)
    if sol and hl:
        pts = [m(*p) for p in hl]
        f.el.append('<polyline points="' + ' '.join('%.1f,%.1f' % p for p in pts) + '" fill="none" stroke="%s" stroke-width="3"/>' % R)
    return f.out()


def pascal(sol, n, hl=(), show=None, w=None, mark=None):
    """파스칼의 삼각형 n줄(0~n). hl=[(줄,칸)] 강조, show=None이면 수, 'C'면 ₙCᵣ 기호"""
    s = 40; W = (n + 1) * s + 30; H = (n + 1) * 30 + 16
    f = F(W, H, sol); SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
    for r in range(n + 1):
        for c in range(r + 1):
            x = W / 2 + (c - r / 2) * s; y = 20 + r * 30
            t = str(math.comb(r, c)) if show != 'C' else (str(r).translate(SUB) + 'C' + str(c).translate(SUB))
            if mark and (r, c) in mark and not (sol and show != 'C'): t = mark[(r, c)]
            if (r, c) in hl:
                f.el.append('<rect x="%.1f" y="%.1f" width="%d" height="22" rx="6" fill="%s" fill-opacity=".25"/>' % (x - 17, y - 11, 34, R if sol else '#999'))
            f.T((x, y), t, size=14 if show != 'C' else 12)
    return f.out()


def urns(sol, boxes, w=None, h=130, names=None):
    """상자(주머니) 그림: boxes=[[('흰',3),('검',2)], ...]  색: 흰/검/빨/파/노 또는 숫자 공 ('1',...) """
    COL = {'흰': '#fff', '검': '#333', '빨': '#e06060', '파': '#5b8fd9', '노': '#f2cf4a', '초': '#6dbb6d'}
    bw = []
    for bx in boxes:
        n = sum(c for _, c in bx); bw.append(max(90, min(5, n) * 26 + 24))
    W0 = sum(bw) + 30 * len(boxes) + 10; H = h; W = max(W0, 300)
    f = F(int(W), H, sol); x0 = 20 + (W - W0) / 2
    for i, bx in enumerate(boxes):
        bww = bw[i]; f.path('M%.1f,%d L%.1f,%d L%.1f,%d L%.1f,%d' % (x0, 18, x0 + 8, H - 28, x0 + bww - 8, H - 28, x0 + bww, 18), w=1.6)
        balls = [b for b, c in bx for _ in range(c)]
        per = min(5, len(balls)) or 1
        for j, b in enumerate(balls):
            r, c = divmod(j, per)
            cx = x0 + 18 + c * 26 + (bww - 24 - per * 26) / 2 + 6; cy = H - 42 - r * 24
            fill = COL.get(b, '#fff')
            f.circ((cx, cy), 10.5, fill=fill, w=1.3)
            if b not in COL: f.T((cx, cy), b, size=12)
        if names: f.T((x0 + bww / 2, H - 12), names[i], size=13)
        x0 += bww + 30
    return f.out()


def seats(sol, n, labels=(), w=None, row2=None, title=None, fill=()):
    """일렬 의자/자리 n개 (row2가 있으면 두 줄). labels: 자리 아래 글자"""
    s = 46; W = n * s + 30; H = 70 if not row2 else 130
    f = F(W, H, sol)
    for r in range(2 if row2 else 1):
        for i in range(n if r == 0 else row2):
            x = 15 + i * s; y = 14 + r * 60
            f.el.append('<rect x="%.1f" y="%.1f" width="38" height="32" rx="5" fill="%s" stroke="%s" stroke-width="1.4"/>' % (x, y, '#eee' if (r, i) in fill else '#fff', K))
            t = labels[i + (n if r else 0)] if len(labels) > i + (n if r else 0) else ''
            if t: f.T((x + 19, y + 16), t, size=14)
    return f.out()


def bars_p(sol, xs, ps, ymax=None, yl='P(X = x)', w=300, h=200, ylabs=None, hl=()):
    """확률분포 막대: xs 값, ps 높이(실수), ylabs 눈금 라벨 [(값,'1/4')]"""
    ymax = ymax or max(ps) * 1.25
    W = w; H = h; f = F(W, H, sol)
    x0, y0 = 50, H - 26; gw = (W - 70) / len(xs); k = (H - 50) / ymax
    f.L((x0, y0), (W - 10, y0), w=1.2); f.L((x0, y0), (x0, 14), w=1.2)
    f.T((x0 + 4, 10), yl, size=12, anchor='start', it=True)
    for i, (x, p) in enumerate(zip(xs, ps)):
        cx = x0 + gw * (i + .5)
        f.L((cx, y0), (cx, y0 - p * k), w=5, c=R if (sol and i in hl) else '#666')
        f.T((cx, y0 + 13), str(x), size=12)
    for v, t in (ylabs or []):
        f.L((x0 - 3, y0 - v * k), (x0 + 3, y0 - v * k), w=1); f.T((x0 - 6, y0 - v * k), t, size=11, anchor='end')
        f.L((x0, y0 - v * k), (W - 10, y0 - v * k), c='#ddd', w=.8, dash=True)
    return f.out()


def normal(sol, curves=((0, 1),), shade=(), xt=(), w=320, h=170, rng=(-3.5, 3.5), lab=(), hpeak=None, mean_lines=True):
    """정규분포 곡선: curves=[(m,σ)], shade=[(m,σ,a,b)] (a,b는 실제 값, None=끝까지), xt=[(값,'라벨')]"""
    xa, xb = rng; W = w; H = h; f = F(W, H, sol)
    pk = hpeak or max(1 / (s * math.sqrt(2 * math.pi)) for _, s in curves)
    kx = (W - 30) / (xb - xa); ky = (H - 46) / pk
    m = lambda x, y: (15 + (x - xa) * kx, H - 24 - y * ky)
    phi = lambda x, mu, s: math.exp(-((x - mu) / s) ** 2 / 2) / (s * math.sqrt(2 * math.pi))
    for mu, s, a, b in shade:
        a = xa if a is None else a; b = xb if b is None else b; N = 60
        pts = [m(a + (b - a) * i / N, phi(a + (b - a) * i / N, mu, s)) for i in range(N + 1)]
        f.poly([m(a, 0)] + pts + [m(b, 0)], fill=R if sol else '#9e9e9e', stroke='none', w=0, op=.3)
    f.L(m(xa, 0), m(xb, 0), w=1.2)
    for j, (mu, s) in enumerate(curves):
        N = 200; pts = [m(xa + (xb - xa) * i / N, phi(xa + (xb - xa) * i / N, mu, s)) for i in range(N + 1)]
        f.el.append('<polyline points="' + ' '.join('%.1f,%.1f' % p for p in pts) + '" fill="none" stroke="%s" stroke-width="2"/>' % K)
        if mean_lines: f.L(m(mu, 0), m(mu, phi(mu, mu, s)), c=G, w=1, dash=True)
    for v, t in xt:
        p = m(v, 0); f.L((p[0], p[1] - 3), (p[0], p[1] + 3), w=1); f.T((p[0], p[1] + 13), t, size=12)
    for (x, y), t in lab: f.T(m(x, y), t, size=13, it=True)
    return f.out()


def ztab(sol, rows=((0.5, .1915), (1.0, .3413), (1.5, .4332), (2.0, .4772)), hl=()):
    """표준정규분포표 일부"""
    hl2 = [(c, r) for r, c in hl]  # 가로 배치: (행,열) → (열,행)
    return table(sol, [['z'] + ['%.1f' % z for z, p in rows], ['P(0 ≤ Z ≤ z)'] + ['%.4f' % p for z, p in rows]], cw=[100] + [56] * len(rows), hl=hl2)


def ptable(sol, xs, ps, name='X', tot=True, hl=()):
    """확률분포표: xs, ps(문자열)"""
    r1 = [name] + [str(x) for x in xs] + (['합계'] if tot else [])
    r2 = ['P(%s = x)' % name] + list(ps) + (['1'] if tot else [])
    return table(sol, [r1, r2], cw=[78] + [50] * len(xs) + ([46] if tot else []), hl=hl)


def numline_motion(sol, pts, rng=(-4, 6), w=320, h=80, names=None):
    """수직선 위의 점 이동: pts=[(값,'라벨')]"""
    return numline(sol, pts, rng=rng, w=w, h=h)


def dice(sol, faces, w=None, h=70):
    """주사위 눈 그림 faces=[1..6]"""
    W0 = len(faces) * 62 + 14; W = max(W0, 300); ox = (W - W0) / 2; f = F(W, h, sol)
    D = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
         5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}
    for i, v in enumerate(faces):
        x = ox + 12 + i * 62; y = (h - 48) / 2
        f.el.append('<rect x="%.1f" y="%.1f" width="48" height="48" rx="8" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (x, y, K))
        for dx, dy in D.get(v, []): f.dot((x + 24 + dx * 12, y + 24 + dy * 12), r=4.2, c=R if (v == 1) else K)
    return f.out()


def coins(sol, faces, w=None, h=70):
    """동전: faces=['앞','뒤',...]"""
    W0 = len(faces) * 60 + 14; W = max(W0, 300); ox = (W - W0) / 2; f = F(W, h, sol)
    for i, t in enumerate(faces):
        c = (ox + 36 + i * 60, h / 2); f.circ(c, 24, fill='#f3e3b0', w=1.6); f.circ(c, 19, w=.8); f.T((c[0], c[1] + 5), t, size=14)
    return f.out()


def chips(sol, items, w=300, h=64, hl=()):
    """종류 카드(가운데 정렬)"""
    ws = [max(46, 11 * len(str(t)) + 16) for t in items]; tot = sum(ws) + 10 * (len(items) - 1)
    W = max(w, tot + 20); f = F(W, h, sol); x = (W - tot) / 2
    for i, t in enumerate(items):
        b = ws[i]; f.poly([(x, 10), (x + b, 10), (x + b, 52), (x, 52)], fill='#fffdf3', w=1.4)
        f.T((x + b / 2, 37), str(t), size=15, bold=True, c=R if (sol and i in hl) else K); x += b + 10
    return f.out()


def ftable(sol, rows, cw=None, hl=()):
    return table(sol, rows, cw=cw, hl=hl)


def build(KEY, mods, out_dir):
    return _mxbuild(KEY, mods, out_dir)


def starbar(sol, groups, w=300, h=70, names=None):
    """○ 와 막대 나열: groups=[2,3,1] → ○○|○○○|○"""
    n = sum(groups) + len(groups) - 1; step = min(30, (w - 30) / max(1, n)); W = max(w, step * n + 30)
    f = F(int(W), h, sol); x = (W - step * n) / 2 + step / 2
    for i, g in enumerate(groups):
        for _ in range(g):
            f.circ((x, 30), 11, fill='#fff', w=1.6); x += step
        if names: f.T((x - step * (g + 1) / 2 if g else x - step / 2, 60), names[i], size=12)
        if i < len(groups) - 1:
            f.L((x, 14), (x, 46), c=R if sol else K, w=2.4); x += step
    return f.out()


def arrows_map(sol, X, Y, pairs=(), w=300, h=None, nx='X', ny='Y'):
    """함수 대응 그림: X, Y 원소 목록, pairs=[(x, y)]"""
    n = max(len(X), len(Y)); h = h or 56 + 30 * n; f = F(w, h, sol)
    cx1, cx2 = 80, w - 80
    f.ell((cx1, h / 2 + 10), 30, 15 * n + 10); f.ell((cx2, h / 2 + 10), 30, 15 * n + 10)
    f.T((cx1, 16), nx, size=14, bold=True); f.T((cx2, 16), ny, size=14, bold=True)
    def py(i, m): return h / 2 + 10 + (i - (m - 1) / 2) * 28
    P1 = {x: (cx1, py(i, len(X))) for i, x in enumerate(X)}; P2 = {y: (cx2, py(i, len(Y))) for i, y in enumerate(Y)}
    for x, p in P1.items(): f.T((p[0], p[1] + 5), str(x), size=14)
    for y, p in P2.items(): f.T((p[0], p[1] + 5), str(y), size=14)
    for x, y in pairs:
        a, b = P1[x], P2[y]; f.L((a[0] + 12, a[1]), (b[0] - 14, b[1]), w=1.3)
        f.path('M%.1f,%.1f l-8,-4 l0,8 z' % (b[0] - 12, b[1]), fill=K, w=0.8)
    return f.out()


def venn_disjoint(sol, la='A', lb='B', title='배반사건 A ∩ B = ∅', w=320, h=170):
    """서로 만나지 않는 두 집합"""
    f = F(w, h, sol); f.poly([(6, 6), (w - 6, 6), (w - 6, h - 26), (6, h - 26)], w=1.2)
    f.ell((95, 74), 62, 48, stroke='#3a6fc4', fill='#e6eefb'); f.ell((225, 74), 62, 48, stroke='#c44', fill='#fbecec')
    f.T((95, 80), la, size=16, it=True); f.T((225, 80), lb, size=16, it=True); f.T((22, 24), 'S', size=13, it=True)
    f.T((w / 2, h - 8), title, size=13)
    return f.out()


def _bl(f, a, b, t):
    if not t: return
    px, py = a[0] + (b[0] - a[0]) * .5, a[1] + (b[1] - a[1]) * .5
    up = b[1] <= a[1]
    f.T((px - (8 if up else -8) * 0 , py + (-7 if up else 15)), t, size=12, c='#2a5db0')


def ptree(sol, br, w=320, h=None, root='', hl=()):
    """확률 나무: br=[(이름, 확률, [(이름2, 확률2), ...]), ...]  hl=[(i, j)] 강조 경로"""
    leaves = sum(max(1, len(c)) for _, _, c in br); h = h or max(120, 34 * leaves + 20)
    f = F(w, h, sol); x0, x1, x2 = 22, 140, 262; y = 20; P0 = (x0, h / 2)
    if root: f.T((x0, h / 2 - 12), root, size=12)
    f.dot(P0, r=3)
    for i, (n1, p1, ch) in enumerate(br):
        ys = [y + 34 * k for k in range(max(1, len(ch)))]; y += 34 * max(1, len(ch)); y1 = sum(ys) / len(ys)
        on = sol and any(a == i for a, _ in hl); c = R if on else K
        f.L(P0, (x1 - 24, y1), c=c, w=1.4); f.T((x1, y1 + 5), n1, size=13, bold=True, c=c)
        _bl(f, P0, (x1 - 24, y1), p1)
        for j, (n2, p2) in enumerate(ch):
            c2 = R if (sol and (i, j) in hl) else K
            f.L((x1 + 24, y1), (x2 - 22, ys[j]), c=c2, w=1.4); f.T((x2, ys[j] + 5), n2, size=13, c=c2)
            _bl(f, (x1 + 24, y1), (x2 - 22, ys[j]), p2)
    return f.out()
