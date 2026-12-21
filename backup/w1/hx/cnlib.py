"""고1 공통수학2(CN1·CN2) 그림 도구: 좌표평면(점·선분·직선·원·함수), 벤다이어그램(영역 색칠), 수직선 구간.
단원 모듈 형식은 hx와 같음: U, TIP, TRAP, NOTE, NF, P,a=mk().  빌드: python3 build.py CN1"""
import math, random
from cmlib import *

_id = [0]


def _uid(p):
    _id[0] += 1
    return '%s%d%d' % (p, random.randint(1000, 9999), _id[0])


def cp(sol, items, rng=(-1, 5, -1, 5), w=300, h=None, grid=False, xt=None, yt=None, O=True, ticks=True, xl='x', yl='y', axes=True):
    """좌표평면(가로·세로 같은 비율).
    items: ('pt',(x,y),'A'[,dx,dy]) 점, ('lab',(x,y),'A'[,dx,dy]) 이름만,
           ('seg',p,q[,opt]) 선분, ('line',a,b,c[,opt]) 직선 ax+by+c=0, ('circ',(cx,cy),r[,opt]) 원,
           ('poly',[pts][,opt]) 다각형, ('fn',f,x0,x1[,opt]) 함수, ('t',(x,y),'글자'[,opt]) 글자
    opt: dict(dash=, c=, w=, fill=, op=, sol=True(해설에서만), red=True(해설에서 빨강), size=, anchor=)"""
    xa, xb, ya, yb = rng
    k = (w - 34) / (xb - xa)
    if h is None: h = int((yb - ya) * k + 30)
    k = min(k, (h - 30) / (yb - ya))
    W = (xb - xa) * k + 34; H = (yb - ya) * k + 30
    f = F(int(W), int(H), sol)
    ox = 17 - xa * k; oy = H - 15 + ya * k
    m = lambda x, y: (ox + x * k, oy - y * k)
    if grid:
        for x in range(math.ceil(xa), math.floor(xb) + 1): f.L(m(x, ya), m(x, yb), c='#eeeeee', w=.8)
        for y in range(math.ceil(ya), math.floor(yb) + 1): f.L(m(xa, y), m(xb, y), c='#eeeeee', w=.8)
    if axes:
        f.L(m(xa, 0), m(xb, 0), w=1.2); f.L(m(0, ya), m(0, yb), w=1.2)
        X1 = m(xb, 0); Y1 = m(0, yb)
        f.path('M%.1f,%.1f l-8,-4 l0,8 z' % X1, fill=K, w=0); f.path('M%.1f,%.1f l-4,8 l8,0 z' % Y1, fill=K, w=0)
        f.T((X1[0] - 4, X1[1] + 14), xl, size=14, it=True); f.T((Y1[0] + 12, Y1[1] + 4), yl, size=14, it=True)
        if O: f.T((m(0, 0)[0] - 9, m(0, 0)[1] + 12), 'O', size=13, it=True)
        if ticks:
            for x, t in (xt if xt is not None else [(v, str(v).replace('-', '−')) for v in range(math.ceil(xa), math.floor(xb) + 1) if v != 0 and v < xb - 0.45]):
                p = m(x, 0); f.L((p[0], p[1] - 3), (p[0], p[1] + 3), w=1); f.T((p[0], p[1] + 13), t, size=11)
            for y, t in (yt if yt is not None else [(v, str(v).replace('-', '−')) for v in range(math.ceil(ya), math.floor(yb) + 1) if v != 0 and v < yb - 0.45]):
                p = m(0, y); f.L((p[0] - 3, p[1]), (p[0] + 3, p[1]), w=1); f.T((p[0] - 7, p[1]), t, size=11, anchor='end')

    def st(o):
        o = o or {}
        c = o.get('c', K)
        if o.get('red') and sol: c = R
        return c, o.get('w', 1.7), o.get('dash', False)

    def clipline(a, b, c):
        pts = []
        if abs(b) > 1e-12:
            for x in (xa, xb):
                y = -(a * x + c) / b
                if ya - 1e-9 <= y <= yb + 1e-9: pts.append((x, y))
        if abs(a) > 1e-12:
            for y in (ya, yb):
                x = -(b * y + c) / a
                if xa - 1e-9 <= x <= xb + 1e-9: pts.append((x, y))
        pts = sorted(set((round(p[0], 6), round(p[1], 6)) for p in pts))
        return (pts[0], pts[-1]) if len(pts) >= 2 else None

    for it in items:
        kind = it[0]
        o = it[-1] if isinstance(it[-1], dict) else {}
        if o.get('sol') and not sol: continue
        c, ww, dash = st(o)
        if kind == 'pt' or kind == 'lab':
            p = m(*it[1])
            if kind == 'pt': f.dot(p, r=3.2, c=c)
            dx = it[3] if len(it) > 3 and not isinstance(it[3], dict) else 9
            dy = it[4] if len(it) > 4 and not isinstance(it[4], dict) else -10
            if it[2]: f.T((p[0] + dx, p[1] + dy), it[2], size=o.get('size', 14), it=o.get('it', True), c=c)
        elif kind == 'seg':
            f.L(m(*it[1]), m(*it[2]), c=c, w=o.get('w', 1.6), dash=dash)
        elif kind == 'line':
            r = clipline(it[1], it[2], it[3])
            if r: f.L(m(*r[0]), m(*r[1]), c=c, w=o.get('w', 1.6), dash=dash)
        elif kind == 'circ':
            (cx, cy), r = it[1], it[2]
            f.circ(m(cx, cy), r * k, stroke=c, fill=o.get('fill', 'none'), w=o.get('w', 1.6), dash=dash)
        elif kind == 'poly':
            f.poly([m(*p) for p in it[1]], fill=o.get('fill', 'none'), op=o.get('op', 1), stroke=c if o.get('stroke', True) else 'none', w=o.get('w', 1.5), dash=dash)
        elif kind == 'fn':
            fn, x0, x1 = it[1], it[2], it[3]; N = 160; pts = []
            for i in range(N + 1):
                x = x0 + (x1 - x0) * i / N
                try: y = fn(x)
                except Exception: y = None
                if y is None or y != y or y < ya - 0.5 or y > yb + 0.5:
                    if len(pts) > 1: f.path('M' + ' L'.join('%.1f,%.1f' % m(*q) for q in pts), c=c, w=o.get('w', 1.8), dash=dash)
                    pts = []; continue
                pts.append((x, y))
            if len(pts) > 1: f.path('M' + ' L'.join('%.1f,%.1f' % m(*q) for q in pts), c=c, w=o.get('w', 1.8), dash=dash)
        elif kind == 't':
            p = m(*it[1]); f.T(p, it[2], size=o.get('size', 13), c=c, anchor=o.get('anchor', 'middle'), it=o.get('it', False))
    return f.out()


def _circle_el(c, r, fill):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (c[0], c[1], r, fill)


def venn(sol, n=2, shade=(), labs='ABC', items=None, w=300, h=200, U='U', title=None, shade_sol_only=False):
    """벤다이어그램(전체집합 U 안에 n = 2 또는 3개의 원).
    shade: 색칠할 영역 코드 모음. 영역 코드는 각 집합에 속하면 '1', 아니면 '0' (예: n=2에서 '10' = A−B, '00' = 원 밖)
    items: {영역코드: ['원소', ...]} 영역 안에 쓸 글자"""
    f = F(w, h, sol)
    if n == 2:
        C = [((w / 2 - 42, h / 2 + 4), 62), ((w / 2 + 42, h / 2 + 4), 62)]
    else:
        C = [((w / 2 - 32, h / 2 - 16), 46), ((w / 2 + 32, h / 2 - 16), 46), ((w / 2, h / 2 + 36), 46)]
    rect = (10, 10, w - 20, h - 20)
    if shade and (sol or not shade_sol_only):
        col = '#f3b0b0' if sol else '#bdbdbd'
        for code in shade:
            mid_ = ''; ins = [i for i, ch in enumerate(code) if ch == '1']; outs = [i for i, ch in enumerate(code) if ch == '0']
            defs = ''
            g_open = ''; g_close = ''
            for i in ins:
                cid = _uid('c'); defs += '<clipPath id="%s">%s</clipPath>' % (cid, _circle_el(C[i][0], C[i][1], '#000'))
                g_open += '<g clip-path="url(#%s)">' % cid; g_close += '</g>'
            if outs:
                mid_m = _uid('m')
                defs += '<mask id="%s"><rect x="0" y="0" width="%d" height="%d" fill="#fff"/>%s</mask>' % (mid_m, w, h, ''.join(_circle_el(C[i][0], C[i][1], '#000') for i in outs))
                g_open += '<g mask="url(#%s)">' % mid_m; g_close += '</g>'
            f.el.append('<defs>%s</defs>%s<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity=".55"/>%s' % (defs, g_open, rect[0], rect[1], rect[2], rect[3], col, g_close))
    f.poly([(rect[0], rect[1]), (rect[0] + rect[2], rect[1]), (rect[0] + rect[2], rect[1] + rect[3]), (rect[0], rect[1] + rect[3])], w=1.3)
    if U: f.T((rect[0] + 12, rect[1] + 12), U, size=14, it=True)
    for i, (c, r) in enumerate(C):
        f.circ(c, r, w=1.5)
    if n == 2:
        f.T((C[0][0][0] - 52, C[0][0][1] - 52), labs[0], size=15, it=True); f.T((C[1][0][0] + 52, C[1][0][1] - 52), labs[1], size=15, it=True)
        pos = {'10': (C[0][0][0] - 24, C[0][0][1]), '11': (w / 2, C[0][0][1]), '01': (C[1][0][0] + 24, C[1][0][1]), '00': (w - 34, h - 26)}
    else:
        f.T((C[0][0][0] - 44, C[0][0][1] - 38), labs[0], size=15, it=True); f.T((C[1][0][0] + 44, C[1][0][1] - 38), labs[1], size=15, it=True)
        f.T((C[2][0][0] + 54, C[2][0][1] + 26), labs[2], size=15, it=True)
        cx = w / 2; cy = h / 2
        pos = {'100': (cx - 52, cy - 24), '010': (cx + 52, cy - 24), '001': (cx, cy + 56), '110': (cx, cy - 40),
               '101': (cx - 30, cy + 16), '011': (cx + 30, cy + 16), '111': (cx, cy + 2), '000': (w - 30, h - 24)}
    for code, el in (items or {}).items():
        x, y = pos[code]
        for j, t in enumerate(el):
            f.T((x, y + (j - (len(el) - 1) / 2) * 16), str(t), size=13)
    if title: f.T((w / 2, h - 2), title, size=12)
    return f.out()


def nline(sol, segs, rng=(-4, 6), marks=None, w=320, h=None):
    """수직선 위 구간(진리집합). segs = [(a, b, a닫힘, b닫힘, '이름')] a 또는 b가 None이면 무한.
    층마다 높이를 달리해 그림. marks = [(값, '글자')] 눈금"""
    lv = len(segs); h = h or 40 + 26 * lv
    a0, b0 = rng; f = F(w, h, sol); x0, x1 = 24, w - 24; y = h - 26
    m = lambda v: x0 + (v - a0) * (x1 - x0) / (b0 - a0)
    f.L((x0 - 10, y), (x1 + 12, y), w=1.4); f.path('M%.1f,%.1f l-8,-4 l0,8 z' % (x1 + 12, y), fill=K, w=0)
    for v, t in (marks or []):
        f.L((m(v), y - 4), (m(v), y + 4), w=1); f.T((m(v), y + 14), t, size=12)
    cols = ['#1f5fbf', '#d0302f', '#2e8b57', '#8e44ad']
    for i, (a, b, ca, cb, nm) in enumerate(segs):
        yy = y - 18 - 22 * i; c = cols[i % 4]
        xa = m(a) if a is not None else x0 - 6; xb = m(b) if b is not None else x1 + 6
        f.L((xa, yy), (xb, yy), c=c, w=2.2)
        if a is not None:
            f.L((xa, yy), (xa, y), c=c, w=1, dash=True)
            f.circ((xa, yy), 4, stroke=c, fill=c if ca else '#fff', w=1.6)
        if b is not None:
            f.L((xb, yy), (xb, y), c=c, w=1, dash=True)
            f.circ((xb, yy), 4, stroke=c, fill=c if cb else '#fff', w=1.6)
        if nm: f.T((((xa + xb) / 2), yy - 9), nm, size=13, it=True, c=c)
    return f.out()
