"""고1 공통수학1(CM1·CM2) 그림 도구. hxlib(그래프·확률 그림) + 행렬·조립제법·지도 색칠·도로망·상자 접기 그림.
단원 모듈 형식은 hx와 같음: U, TIP, TRAP, NOTE, NF, P,a=mk().  빌드: python3 build.py CM1"""
import math
from hxlib import *


def mat(sol, items, w=None, h=None):
    """행렬 그림: items = [('A =', [[1,2],[3,4]]), '+', ('B', [[..]]), ...]  문자열은 연산 기호, 튜플은 (이름, 행렬)
    성분은 숫자/글자 모두 가능. 해설에서 빨강으로 하려면 성분 앞에 '='를 붙임"""
    cw, rh = 34, 28
    parts = []; W = 12
    for it in items:
        if isinstance(it, str):
            ww = 14 + 9 * len(it); parts.append(('op', it, ww)); W += ww
        else:
            name, M = it; r, c = len(M), len(M[0])
            colw = [max(cw, 10 * max(len(str(M[i][j]).lstrip('=')) for i in range(r)) + 14) for j in range(c)]
            nw = (10 * len(name) + 10) if name else 0
            ww = nw + sum(colw) + 18; parts.append(('m', (name, M, colw, nw), ww)); W += ww
    rmax = max(len(it[1]) for it in items if not isinstance(it, str))
    H = h or rmax * rh + 24
    f = F(int(w or W + 6), int(H), sol); x = 10; cy = H / 2
    for kind, val, ww in parts:
        if kind == 'op':
            f.T((x + ww / 2, cy), val, size=16); x += ww; continue
        name, M, colw, nw = val; r = len(M)
        if name: f.T((x + nw - 6, cy), name, size=16, anchor='end', it=len(name.split()[0]) == 1)
        x0 = x + nw; ht = r * rh; y0 = cy - ht / 2; x1 = x0 + sum(colw) + 10
        f.path('M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f' % (x0 + 6, y0, x0 - 3, cy, x0 + 6, y0 + ht), w=1.5)
        f.path('M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f' % (x1 - 2, y0, x1 + 7, cy, x1 - 2, y0 + ht), w=1.5)
        xx = x0 + 5
        for j, cwid in enumerate(colw):
            for i in range(r):
                t = str(M[i][j]).replace('-', '−'); red = t.startswith('=')
                f.T((xx + cwid / 2, y0 + rh * i + rh / 2), t.lstrip('='), size=15, c=R if (sol and red) else K,
                    it=t.lstrip('=').isalpha() and len(t.lstrip('=')) == 1)
            xx += cwid
        x += ww
    return f.out()


def synth(sol, coef, k, mid=None, bot=None, hide=None, red=(), lead=None):
    """조립제법 표. coef 나누어지는 식의 계수, k 나누는 수, mid 둘째 줄(첫 칸 비움), bot 셋째 줄(마지막=나머지).
    hide = {(줄,칸): '(가)'} 빈칸, red = [(줄,칸)] 해설 강조. lead = 왼쪽에 쓸 글자(기본 k)"""
    hide = hide or {}; n = len(coef); s = 46; W = n * s + 76; H = 112
    if mid is None or bot is None:
        bot = [coef[0]]; mid = ['']
        for c in coef[1:]:
            mid.append(bot[-1] * k); bot.append(c + bot[-1] * k)
    f = F(W, H, sol); x0 = 56
    rows = [coef, mid, bot]
    f.T((26, 22), str(lead if lead is not None else k).replace('-', '−'), size=15)
    f.L((44, 6), (44, 64), w=1.4); f.L((44, 64), (x0 + n * s, 64), w=1.4)
    for r, row in enumerate(rows):
        y = 22 + r * 30 + (8 if r == 2 else 0)
        for c, v in enumerate(row):
            t = hide.get((r, c), v) if not (sol and (r, c) in hide) else v
            t = str(t).replace('-', '−') if isinstance(t, int) else str(t)
            f.T((x0 + c * s + s / 2, y), t, size=15, c=R if (sol and ((r, c) in red or (r, c) in hide)) else (B if (r, c) in hide else K))
    xr = x0 + (n - 1) * s + 4
    f.L((xr, 66), (xr, 104), w=1.2); f.L((xr, 104), (x0 + n * s, 104), w=1.2)
    return f.out()


def towns(sol, names, roads, w=None, h=120, extra=(), hl=()):
    """도시와 도로: names=['A','B','C'] 일렬, roads=[개수,...] 이웃한 도시 사이 도로 수, extra=[(i,j,개수)] 건너뛰는 도로(위로 크게 돎)"""
    n = len(names); gap = 110; W = w or 40 + gap * (n - 1) + 40; f = F(W, h, sol); y = h - 40
    P = [(40 + gap * i, y) for i in range(n)]
    for i, k in enumerate(roads):
        a, b = P[i], P[i + 1]
        for t in range(k):
            off = (t - (k - 1) / 2) * 16
            c = R if (sol and (i, t) in hl) else K
            f.path('M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f' % (a[0] + 14, a[1], (a[0] + b[0]) / 2, a[1] + off * 2.2, b[0] - 14, b[1]), w=1.4, c=c)
    for i, j, k in extra:
        a, b = P[i], P[j]
        for t in range(k):
            top = y - 62 - 14 * t
            f.path('M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f' % (a[0], a[1] - 14, a[0] + 20, top, b[0] - 20, top, b[0], b[1] - 14), w=1.4, dash=True)
    for p, t in zip(P, names):
        f.circ(p, 14, fill='#fff', w=1.6); f.T(p, t, size=15, bold=True)
    return f.out()


def regions(sol, kind, labs='ABCDE', w=260, h=170, fill=None):
    """색칠하는 영역 그림. kind: 'strip4'(가로 4칸), 'cross5'(가운데+4방향), 'ring4'(가운데 원+바깥 3조각), 'grid22'(2×2), 'tri4'(삼각형 4조각)
    fill={이름: 글자} 해설용 색 표시"""
    f = F(w, h, sol); fill = fill or {}
    def lab(p, t):
        f.T(p, t, size=17, bold=True, it=True)
        if sol and t in fill: f.T((p[0], p[1] + 18), fill[t], size=12, c=R)
    if kind == 'strip4':
        x0 = 20; cw = (w - 40) / 4
        for i in range(4):
            f.poly([(x0 + i * cw, 30), (x0 + (i + 1) * cw, 30), (x0 + (i + 1) * cw, h - 30), (x0 + i * cw, h - 30)], fill='#fff', w=1.6)
            lab((x0 + i * cw + cw / 2, h / 2 - 6), labs[i])
    elif kind == 'cross5':
        x0, y0, x1, y1 = 30, 14, w - 30, h - 14; mx_, my = (x0 + x1) / 2, (y0 + y1) / 2
        f.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill='#fff', w=1.6)
        f.L((x0, y0), (x1, y1), w=1.6); f.L((x1, y0), (x0, y1), w=1.6)
        f.circ((mx_, my), 36, fill='#fff', w=1.6)
        lab((mx_, my - 6), labs[0]); lab((mx_, y0 + 20), labs[1]); lab((x1 - 24, my - 6), labs[2]); lab((mx_, y1 - 26), labs[3]); lab((x0 + 24, my - 6), labs[4])
    elif kind == 'ring4':
        c = (w / 2, h / 2); R0 = min(w, h) / 2 - 10
        f.circ(c, R0, fill='#fff', w=1.6); f.circ(c, R0 * .42, fill='#fff', w=1.6)
        for ang in (90, 210, 330):
            a = math.radians(ang); f.L((c[0] + R0 * .42 * math.cos(a), c[1] - R0 * .42 * math.sin(a)), (c[0] + R0 * math.cos(a), c[1] - R0 * math.sin(a)), w=1.6)
        lab((c[0], c[1] - 6), labs[0])
        for i, ang in enumerate((150, 30, 270)):
            a = math.radians(ang); lab((c[0] + R0 * .72 * math.cos(a), c[1] - R0 * .72 * math.sin(a) - 6), labs[i + 1])
    elif kind == 'grid22':
        x0, y0 = (w - 160) / 2, (h - 130) / 2
        for i in range(2):
            for j in range(2):
                f.poly([(x0 + 80 * j, y0 + 65 * i), (x0 + 80 * j + 80, y0 + 65 * i), (x0 + 80 * j + 80, y0 + 65 * i + 65), (x0 + 80 * j, y0 + 65 * i + 65)], fill='#fff', w=1.6)
                lab((x0 + 80 * j + 40, y0 + 65 * i + 26), labs[2 * i + j])
    elif kind == 'tri4':
        A, Bp, C = (w / 2, 10), (20, h - 10), (w - 20, h - 10)
        M1, M2, M3 = mid(A, Bp), mid(Bp, C), mid(A, C)
        f.poly([A, Bp, C], fill='#fff', w=1.6); f.poly([M1, M2, M3], fill='#fff', w=1.6)
        lab(((A[0]), A[1] + 42), labs[0]); lab(((M1[0] + Bp[0] + M2[0]) / 3, (M1[1] + Bp[1] + M2[1]) / 3 - 4), labs[1])
        lab(((M1[0] + M2[0] + M3[0]) / 3, (M1[1] + M2[1] + M3[1]) / 3 - 4), labs[2]); lab(((M3[0] + C[0] + M2[0]) / 3, (M3[1] + C[1] + M2[1]) / 3 - 4), labs[3])
    return f.out()


def netg(sol, pos, edges, w=260, h=180, directed=False, loops=(), hl=()):
    """점과 연결선: pos={'P':(x,y) 0~1 비율}, edges=[('P','Q')] (directed면 화살표), loops=['P'] 자기 자신으로 가는 길"""
    f = F(w, h, sol); m = lambda p: (24 + p[0] * (w - 48), 20 + p[1] * (h - 40))
    for a, b in edges:
        A, Bq = m(pos[a]), m(pos[b]); dx, dy = Bq[0] - A[0], Bq[1] - A[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        c = R if (sol and (a, b) in hl) else K
        if directed:
            # 양방향이 다 있으면 조금 비켜서 그림
            off = 5 if (b, a) in edges else 0
            nx, ny = -uy * off, ux * off
            p1 = (A[0] + ux * 15 + nx, A[1] + uy * 15 + ny); p2 = (Bq[0] - ux * 15 + nx, Bq[1] - uy * 15 + ny)
            f.L(p1, p2, w=1.4, c=c)
            f.path('M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z' % (p2[0], p2[1], p2[0] - ux * 9 - uy * 4, p2[1] - uy * 9 + ux * 4, p2[0] - ux * 9 + uy * 4, p2[1] - uy * 9 - ux * 4), fill=c, c=c, w=1)
        else:
            f.L((A[0] + ux * 14, A[1] + uy * 14), (Bq[0] - ux * 14, Bq[1] - uy * 14), w=1.5, c=c)
    for a in loops:
        A = m(pos[a]); f.circ((A[0], A[1] - 22), 10, w=1.3)
    for k, p in pos.items():
        q = m(p); f.circ(q, 13, fill='#fff', w=1.6); f.T(q, k, size=15, bold=True, it=True)
    return f.out()


def sheet(sol, W='30 cm', H='20 cm', cut='x', w=280, h=200, box=False):
    """직사각형 종이 네 귀퉁이에서 한 변이 x인 정사각형을 잘라 뚜껑 없는 상자 만들기"""
    f = F(w, h, sol); x0, y0, x1, y1 = 40, 22, w - 30, h - 34; s = 30
    f.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill='#eef3fb', w=1.6)
    for cx, cy in ((x0, y0), (x1 - s, y0), (x0, y1 - s), (x1 - s, y1 - s)):
        f.poly([(cx, cy), (cx + s, cy), (cx + s, cy + s), (cx, cy + s)], fill='#fff', w=1.3, dash=True)
    f.L((x0 + s, y0 + s), (x1 - s, y0 + s), w=1, dash=True); f.L((x0 + s, y1 - s), (x1 - s, y1 - s), w=1, dash=True)
    f.L((x0 + s, y0 + s), (x0 + s, y1 - s), w=1, dash=True); f.L((x1 - s, y0 + s), (x1 - s, y1 - s), w=1, dash=True)
    f.T(((x0 + x1) / 2, y1 + 18), W, size=13); f.T((x0 - 6, (y0 + y1) / 2), H, size=13, anchor='end')
    f.T((x0 + s / 2, y0 - 9), cut, size=13, c=B, it=True); f.T((x0 - 8, y0 + s / 2), cut, size=13, c=B, it=True, anchor='end')
    return f.out()


def stair(sol, n, w=None, h=None):
    """계단 n칸 (한 번에 1칸 또는 2칸 오르기)"""
    s = 30; W = w or n * s + 60; H = h or n * 22 + 40; f = F(W, H, sol)
    pts = [(20, H - 14)]
    for i in range(n):
        x, y = pts[-1]; pts += [(x, y - 22), (x + s, y - 22)]
    pts += [(pts[-1][0], H - 14)]
    f.poly(pts, fill='#eef3fb', w=1.5)
    for i in range(n): f.T((20 + s * i + s / 2, H - 14 - 22 * (i + 1) - 10), str(i + 1), size=12, c='#555')
    return f.out()


def box_lines(sol, vals, title='', w=300, h=60, hl=()):
    """숫자 카드 줄 (빈칸 '□'도 가능)"""
    return chips(sol, vals, w=w, h=h, hl=hl)


def rtri(sol, a='a', b='b', c='c', w=240, h=170, inner=None):
    """직각삼각형: 밑변 a, 높이 b, 빗변 c (글자)"""
    f = F(w, h, sol); A, Bq, C = (40, h - 30), (w - 40, h - 30), (40, 20)
    f.poly([A, Bq, C], fill='#eef3fb', w=1.7); f.poly([(A[0], A[1] - 12), (A[0] + 12, A[1] - 12), (A[0] + 12, A[1])], w=1.1)
    f.T(((A[0] + Bq[0]) / 2, A[1] + 18), a, size=14, it=len(a) == 1); f.T((A[0] - 8, (A[1] + C[1]) / 2), b, size=14, anchor='end', it=len(b) == 1)
    f.T(((Bq[0] + C[0]) / 2 + 12, (Bq[1] + C[1]) / 2 - 10), c, size=14, anchor='start', it=len(c) == 1)
    if inner: f.T((A[0] + 46, A[1] - 30), inner, size=12, c=B)
    return f.out()


def field(sol, W='a m', H='b m', road='x m', w=280, h=190, kind='cross'):
    """직사각형 땅에 폭이 같은 길(가로·세로 한 줄씩). 남은 땅 색칠"""
    f = F(w, h, sol); x0, y0, x1, y1 = 40, 18, w - 24, h - 34; rw = 18
    f.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill='#cfe3f7', w=1.6)
    mx_ = x0 + (x1 - x0) * .58; my = y0 + (y1 - y0) * .4
    f.poly([(mx_, y0), (mx_ + rw, y0), (mx_ + rw, y1), (mx_, y1)], fill='#fff', w=1.2)
    if kind == 'cross': f.poly([(x0, my), (x1, my), (x1, my + rw), (x0, my + rw)], fill='#fff', w=1.2); f.poly([(mx_, my), (mx_ + rw, my), (mx_ + rw, my + rw), (mx_, my + rw)], fill='#fff', stroke='none', w=0)
    f.T(((x0 + x1) / 2, y1 + 18), W, size=13); f.T((x0 - 6, (y0 + y1) / 2), H, size=13, anchor='end')
    f.T((mx_ + rw / 2, y0 - 7), road, size=12, c=B)
    return f.out()


def synth_chain(sol, coef, k, n=None, hide=None):
    """연속 조립제법: coef를 x − k로 n번 나눔. 각 단계 나머지에 네모. hide={(단계, 칸): '(가)'} 각 단계 셋째 줄 빈칸"""
    hide = hide or {}; m = len(coef); n = n or m - 1; s = 44; W = m * s + 80
    stages = []; cur = list(coef)
    for t in range(n):
        bot = [cur[0]]; mid = ['']
        for c in cur[1:]: mid.append(bot[-1] * k); bot.append(c + bot[-1] * k)
        stages.append((mid, bot)); cur = bot[:-1]
    H = 30 + n * 62 + 10; f = F(W, H, sol); x0 = 56
    fmt = lambda v: str(v).replace('-', '−')
    f.T((26, 20), fmt(k), size=15)
    for c, v in enumerate(coef): f.T((x0 + c * s + s / 2, 20), fmt(v), size=15)
    y = 20
    for t, (mid, bot) in enumerate(stages):
        if t > 0: f.T((26, y + 30), fmt(k), size=15)
        f.L((44, y - 14), (44, y + 42), w=1.3)
        for c, v in enumerate(mid):
            if v != '': f.T((x0 + c * s + s / 2, y + 30), fmt(v), size=14, c='#555')
        f.L((44, y + 42), (x0 + len(bot) * s, y + 42), w=1.3)
        for c, v in enumerate(bot):
            lab = hide.get((t, c)); red = sol and lab is not None
            f.T((x0 + c * s + s / 2, y + 56), fmt(v) if (lab is None or sol) else lab, size=15, c=R if red else (B if lab else K))
        xr = x0 + (len(bot) - 1) * s + 4
        f.poly([(xr, y + 44), (xr + s - 6, y + 44), (xr + s - 6, y + 68), (xr, y + 68)], w=1.1)
        y += 62
    return f.out()


def icycle(sol, hl=None, w=230, h=200):
    """i의 거듭제곱 순환: i → −1 → −i → 1 → i (× i 화살표). hl = 강조할 값 문자열"""
    f = F(w, h, sol); c = (w / 2, h / 2 + 4); r = 66
    f.circ(c, r, w=1.2, dash=True)
    P_ = [('i¹ = i', 90), ('i² = −1', 180), ('i³ = −i', 270), ('i⁴ = 1', 0)]
    for t, ang in P_:
        a_ = math.radians(ang); p = (c[0] + r * math.cos(a_), c[1] - r * math.sin(a_))
        on = sol and hl and t.endswith(hl)
        f.circ(p, 5, fill=R if on else '#fff', w=1.4)
        dx = {90: 0, 180: -10, 270: 0, 0: 10}[ang]; dy = {90: -16, 180: 0, 270: 18, 0: 0}[ang]; an = {90: 'middle', 180: 'end', 270: 'middle', 0: 'start'}[ang]
        f.T((p[0] + dx, p[1] + dy), t, size=14, anchor=an, c=R if on else K)
    for ang in (135, 225, 315, 45):
        a_ = math.radians(ang); p = (c[0] + (r + 2) * math.cos(a_), c[1] - (r + 2) * math.sin(a_))
        f.T(((c[0] + (r * .55) * math.cos(a_)), c[1] - (r * .55) * math.sin(a_)), '× i', size=11, c=B)
    f.T(c, '4개마다 반복', size=11, c='#666')
    return f.out()


def ocycle(sol, w=230, h=190):
    """x³ = 1의 허근 ω의 거듭제곱: ω → ω² → ω³ = 1 → ω (3개마다 반복)"""
    f = F(w, h, sol); c = (w / 2, h / 2 + 6); r = 62
    f.circ(c, r, w=1.2, dash=True)
    for t, ang, an, dx, dy in (('ω', 90, 'middle', 0, -16), ('ω²', 210, 'end', -8, 8), ('ω³ = 1', 330, 'start', 8, 8)):
        a_ = math.radians(ang); p = (c[0] + r * math.cos(a_), c[1] - r * math.sin(a_))
        f.circ(p, 5, fill='#fff', w=1.4); f.T((p[0] + dx, p[1] + dy), t, size=15, anchor=an)
    f.T((c[0], c[1] - 8), 'ω² + ω + 1 = 0', size=12, c=B); f.T((c[0], c[1] + 12), '3개마다 반복', size=11, c='#666')
    return f.out()
