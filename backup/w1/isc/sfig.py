# 고1 통합과학1 문제·요점정리용 과학 그림(SVG) 모음 — 자이스토리 문제의 구도를 참고해 새로 그림
# 기본 도구(svg, T, L, C, R, P, textblock, fig, bogi, bx, compare, flow, concept, dialog, classroom ...)는 ethfig에서 가져온다.
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'eth'))
from ethfig import *  # noqa
from ethfig import _ID

LBL = '#7a3fd1'
SKY = '#e8f3ff'; SEA = '#cfe6fb'; LAND = '#e9dcc0'; MANT = '#f3b37a'
PAL = ['#5b8def', '#ef7b6b', '#4dbb8a', '#b07be0', '#f0a83a', '#4aa8c9', '#8a94a6']


def tag(x, y, s, c=LBL, size=15):
    """A, B, ㉠ 같은 표시 글자(흰 원 바탕)."""
    r = size * 0.72 if len(s) <= 1 else size * 0.55 * len(s)
    return f"<ellipse cx='{x:.1f}' cy='{y:.1f}' rx='{r:.1f}' ry='{size*0.72:.1f}' fill='#fff' stroke='{c}' stroke-width='1.6'/>" + T(x, y + 0.5, esc(s), size, c, w='800')


def frame(W, H, fill='#fff'):
    return R(1, 1, W - 2, H - 2, fill, '#d5dde9', 1.2, 10)


def cap(W, y, s, size=13):
    return T(W / 2, y, esc(s), size, NAVY, w='800')


# ---------------- 그래프 ----------------
def graph(series=(), xr=(0, 10), yr=(0, 10), xlabel='', ylabel='', W=420, H=260, xt=None, yt=None, marks=(), areas=(),
          bars=None, grid=False, hl=(), vl=(), title=None, xtl=None, ytl=None, legend=True, labpos='end'):
    """좌표 그래프. series=[(이름, 색, [(x,y),...], 'solid'|'dash'|'step')], marks=[(x,y,글자)], areas=[(색,[(x,y)...])]
    bars=[(라벨, 값, 색)] 막대그래프, hl/vl=점선 보조선 값, xt/yt 눈금값, xtl/ytl 눈금 라벨 대체."""
    top = 38 if title else 14
    x0, y0, x1, y1 = 58, H - 42, W - 22, top + 12
    sx = lambda v: x0 + (x1 - x0) * (v - xr[0]) / (xr[1] - xr[0])
    sy = lambda v: y0 - (y0 - y1) * (v - yr[0]) / (yr[1] - yr[0])
    b = frame(W, H)
    if title: b += cap(W, 16, title)
    if grid:
        for v in (xt or []): b += L(sx(v), y0, sx(v), y1, '#e3e8f0', 1)
        for v in (yt or []): b += L(x0, sy(v), x1, sy(v), '#e3e8f0', 1)
    for c, pts in areas:
        d = 'M' + ' L'.join(f'{sx(x):.1f},{sy(y):.1f}' for x, y in pts) + ' Z'
        b += f"<path d='{d}' fill='{c}' fill-opacity='.28' stroke='none'/>"
    b += L(x0, y0, x1 + 10, y0, INK, 2, 'k') + L(x0, y0, x0, y1 - 10, INK, 2, 'k')
    b += T(x1 + 4, y0 + 30, esc(xlabel), 12.5, INK, 'end', '700')
    b += T(x0 - 4, y1 - 16, esc(ylabel), 12.5, INK, 'start', '700')
    for i, v in enumerate(xt or []):
        b += L(sx(v), y0, sx(v), y0 + 4, INK, 1.5) + T(sx(v), y0 + 13, esc(str(xtl[i] if xtl else v)), 12, INK, w='500')
    for i, v in enumerate(yt or []):
        b += L(x0 - 4, sy(v), x0, sy(v), INK, 1.5) + T(x0 - 7, sy(v), esc(str(ytl[i] if ytl else v)), 12, INK, 'end', '500')
    for v in hl: b += L(x0, sy(v), x1, sy(v), GRY, 1.3, dash='4 4')
    for v in vl: b += L(sx(v), y0, sx(v), y1, GRY, 1.3, dash='4 4')
    if bars:
        n = len(bars); bw = (x1 - x0) / n
        for i, (lab, v, c) in enumerate(bars):
            bx_ = x0 + bw * i + bw * 0.18
            b += R(bx_, sy(v), bw * 0.64, y0 - sy(v), c, c, 1, 2)
            b += T(bx_ + bw * 0.32, y0 + 14, esc(lab), 12.5, INK, w='700')
            b += T(bx_ + bw * 0.32, sy(v) - 9, esc(str(v)), 11.5, INK, w='600')
    for s in series:
        nm, c, pts = s[0], s[1], s[2]; st = s[3] if len(s) > 3 else 'solid'
        if st == 'dot':
            b += ''.join(C(sx(x), sy(y), 4.5, c, '#fff', 1.5) for x, y in pts)
            continue
        if st == 'step':
            d = f'M{sx(pts[0][0]):.1f},{sy(pts[0][1]):.1f}'
            for (xa, ya), (xb, yb) in zip(pts, pts[1:]): d += f' L{sx(xb):.1f},{sy(ya):.1f} L{sx(xb):.1f},{sy(yb):.1f}'
        else:
            d = 'M' + ' L'.join(f'{sx(x):.1f},{sy(y):.1f}' for x, y in pts)
        b += P(d, c, 2.8) if st != 'dash' else f"<path d='{d}' stroke='{c}' stroke-width='2.6' fill='none' stroke-dasharray='7 5'/>"
        if nm and legend:
            lx, ly = pts[-1] if labpos == 'end' else max(pts, key=lambda p: p[1])
            b += T(sx(lx) - 2 if labpos == 'end' else sx(lx) + 8, sy(ly) - 11, esc(nm), 13, c, 'end' if labpos == 'end' else 'start', '800')
    for x, y, s in marks:
        b += tag(sx(x), sy(y), s, LBL, 13)
    return svg(W, H, b, W)


def curve(f, a, b_, n=40):
    return [(a + (b_ - a) * i / n, f(a + (b_ - a) * i / n)) for i in range(n + 1)]


def logscale(items, lo, hi, W=560, title='', unit='m'):
    """규모 수직선(10의 거듭제곱): items=[(지수, 이름)]."""
    H = 120; x0, x1 = 30, W - 30; y = 70
    sx = lambda e: x0 + (x1 - x0) * (e - lo) / (hi - lo)
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    b += L(x0, y, x1 + 6, y, INK, 2.2, 'k')
    for e in range(lo, hi + 1, max(1, (hi - lo) // 10)):
        b += L(sx(e), y - 4, sx(e), y + 4, INK, 1.5) + T(sx(e), y + 16, f'10{sup(e)}', 11.5, INK, w='500')
    b += T(x1 + 2, y + 30, unit, 12, INK, 'end', '700')
    for i, (e, nm) in enumerate(items):
        yy = y - 22 - (i % 2) * 18
        b += C(sx(e), y, 5, GOLD, '#b77b00', 1.5) + L(sx(e), y - 5, sx(e), yy + 7, GRY, 1) + T(sx(e), yy, esc(nm), 12.5, NAVY, w='800')
    return svg(W, H, b)


def sup(e):
    m = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')
    return str(e).translate(m)


# ---------------- 측정 ----------------
def cylinder(level, lo=70, hi=80, W=240, H=300, unit='mL', label=None):
    """눈금실린더(눈금 lo~hi, 메니스커스 level)."""
    cx = W / 2; top, bot = 40, H - 40; w = 60
    sy = lambda v: bot - (bot - top) * (v - lo) / (hi - lo)
    b = frame(W, H)
    b += R(cx - w / 2, top - 20, w, bot - top + 30, '#f4f9ff', INK, 2, 4)
    yl = sy(level)
    b += P(f'M{cx-w/2+2},{yl-5} Q{cx},{yl+7} {cx+w/2-2},{yl-5} L{cx+w/2-2},{bot+8} L{cx-w/2+2},{bot+8} Z', '#5b8def', 0, '#bcd6fb')
    for v in range(lo, hi + 1):
        x2 = cx - w / 2 + (18 if v % 5 == 0 else 10)
        b += L(cx - w / 2, sy(v), x2, sy(v), INK, 1.3)
        if v % 5 == 0: b += T(cx + w / 2 + 6, sy(v), str(v), 12, INK, 'start', '600')
    b += T(cx + w / 2 + 6, top - 18, unit, 12, INK, 'start', '700')
    b += L(cx - w / 2 - 40, yl + 1, cx - w / 2 - 4, yl + 1, RED, 1.8, 'r') + T(cx - w / 2 - 42, yl - 10, '눈높이', 11.5, RED, 'start', '700')
    if label: b += cap(W, H - 14, label)
    return svg(W, H, b, W)


def ruler(lo, hi, mark, minor=1, W=520, unit='cm', label=None):
    H = 110; x0, x1 = 30, W - 30
    sx = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    b = frame(W, H) + R(x0 - 6, 40, x1 - x0 + 12, 40, '#fff6d6', '#b98d2a', 1.5, 3)
    v = lo; k = 0
    while v <= hi + 1e-9:
        big = abs(round(v) - v) < 1e-9
        b += L(sx(v), 40, sx(v), 40 + (16 if big else 8), INK, 1.2)
        if big: b += T(sx(v), 66, f'{v:g}', 12, INK, w='600')
        v = round(v + minor, 6); k += 1
    b += R(x0 - 6, 22, sx(mark) - x0 + 6, 16, '#8ec5ff', '#2f6fd1', 1.4, 3) + T(x1 + 2, 96, unit, 12, INK, 'end', '700')
    if label: b += T(W / 2, 96, esc(label), 12.5, NAVY, w='800')
    return svg(W, H, b)


def signal(kind='analog', W=420, H=200, title=None, samples=None, ylab='전압', xlab='시간'):
    """아날로그(연속) / 디지털(0·1 계단) 신호 그래프."""
    if kind == 'analog':
        pts = curve(lambda t: 5 + 3.2 * math.sin(t * 1.3) + 1.2 * math.sin(t * 3.1), 0, 9.5, 80)
        s = [('', BLU, pts)]
    else:
        bits = samples or [1, 0, 1, 1, 0, 0, 0, 1, 1, 0]
        pts = [(i, 2 + 6 * v) for i, v in enumerate(bits)] + [(len(bits), 2 + 6 * bits[-1])]
        s = [('', RED, pts, 'step')]
    return graph(s, (0, 10), (0, 10), xlab, ylab, W, H, title=title)


# ---------------- 우주·원소 ----------------
def horn(labels, W=560, H=270, marks=()):
    """빅뱅 우주 팽창 나팔꽃 그림 + 시간 축 단계 라벨(labels=[(0~1 위치, 위글, 아래글)])."""
    b = frame(W, H, '#0f1b33')
    x0, x1, cy = 40, W - 30, 118
    up = lambda t: cy - 8 - 92 * (t ** 0.75)
    d = f'M{x0},{cy} ' + ' '.join(f'L{x0+(x1-x0)*t:.1f},{up(t):.1f}' for t in [i / 30 for i in range(1, 31)])
    d += ' ' + ' '.join(f'L{x0+(x1-x0)*t:.1f},{2*cy-up(t):.1f}' for t in [i / 30 for i in range(30, 0, -1)]) + ' Z'
    b += f"<path d='{d}' fill='#3a4f86' fill-opacity='.55' stroke='#9db5ff' stroke-width='1.5'/>"
    b += C(x0, cy, 7, '#fff3a0', '#ffd23a', 2) + T(x0, cy + 22, '빅뱅', 12, '#ffe58a', w='800')
    for i in range(70):
        t = (i * 0.137) % 1; s = (i * 0.61) % 1 - 0.5
        if t < 0.06: continue
        yy = cy + s * 2 * (cy - up(t)) * 0.9
        b += C(x0 + (x1 - x0) * t, yy, 1.4 + 1.2 * ((i * 7) % 3 == 0), '#fff', 'none', 0)
    for li, (t, u, dn) in enumerate(labels):
        x = x0 + (x1 - x0) * t
        b += L(x, 22, x, H - 52 + (li % 2) * 26, '#c9d6ff', 1, dash='3 4')
        if u: b += T(x, 16, esc(u), 11.5, '#fff', w='700')
        for k, l in enumerate(wrap(dn, 96, 11.5)[:2]): b += T(x, H - 42 + (li % 2) * 26 + k * 13, esc(l), 11.5, '#ffe58a', w='700')
    for t, s in marks:
        b += tag(x0 + (x1 - x0) * t, cy, s, '#ff8a3a', 14)
    return svg(W, H, b)


def model_balls(stages, W=560, H=170):
    """빅뱅/정상 우주론 모형: stages=[(반지름0~1, 점 개수, 아래글)] — 원 안의 점."""
    n = len(stages); cw = W / n
    b = frame(W, H)
    for i, (r, k, s) in enumerate(stages):
        cx = cw * i + cw / 2; cy = 72; rr = 18 + 46 * r
        b += C(cx, cy, rr, '#eef4ff', BLU, 1.8)
        for j in range(k):
            a = j * 2.4; d = rr * 0.82 * math.sqrt((j + 0.5) / k)
            b += C(cx + d * math.cos(a), cy + d * math.sin(a), 3, RED, RED, 0)
        b += T(cx, H - 20, esc(s), 12.5, NAVY, w='800')
        if i < n - 1: b += L(cx + cw * 0.36, cy, cx + cw * 0.62, cy, INK, 2, 'k')
    return svg(W, H, b)


def particles(groups, W=560, H=150, title=None):
    """양성자(빨강 p)·중성자(회색 n)·전자 모음 그림: groups=[(라벨, [('p'|'n'|'e'|'He', 개수)])]."""
    n = len(groups); cw = W / n
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    col = {'p': ('#ef6b6b', '+'), 'n': ('#b9c0cc', ''), 'e': ('#5b8def', '−')}
    for i, (lab, items) in enumerate(groups):
        cx = cw * i + cw / 2; k = 0
        for kind, cnt in items:
            for _ in range(cnt):
                sp = 32 if kind == 'He' else 19; x = cx - 2.5 * sp + (k % 6) * sp; y = 44 + (k // 6) * (32 if kind == 'He' else 22)
                if kind == 'He':
                    b += C(x - 5, y - 5, 7, '#ef6b6b', '#c33', 1) + C(x + 5, y - 5, 7, '#b9c0cc', '#667', 1) + C(x - 5, y + 5, 7, '#b9c0cc', '#667', 1) + C(x + 5, y + 5, 7, '#ef6b6b', '#c33', 1) + T(x - 5, y - 4.5, '+', 9, '#fff', w='800') + T(x + 5, y + 5.5, '+', 9, '#fff', w='800')
                else:
                    c, s = col[kind]; b += C(x, y, 7.5, c, '#556', 1) + T(x, y + 0.5, s, 11, '#fff', w='800')
                k += 1
        b += T(cx, H - 16, esc(lab), 13, NAVY, w='800')
    return svg(W, H, b)


def spectrum(rows, W=520, lo=400, hi=700, ticks=(400, 500, 600, 700)):
    """스펙트럼 줄들: rows=[(이름, 'em'|'ab'|'co', [파장들])]."""
    RH = 30; H = 30 + RH * len(rows) + 26
    x0, x1 = 110, W - 20
    sx = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    _ID[0] += 1; gid = f'rb{_ID[0]}'
    b = f"<defs><linearGradient id='{gid}' x1='0' x2='1'><stop offset='0' stop-color='#7a3cff'/><stop offset='.22' stop-color='#3a6bff'/><stop offset='.42' stop-color='#22c4c4'/><stop offset='.55' stop-color='#3cc43c'/><stop offset='.7' stop-color='#f5e23a'/><stop offset='.84' stop-color='#ff9a2a'/><stop offset='1' stop-color='#e8262a'/></linearGradient></defs>"
    b += frame(W, H)
    for i, (nm, k, lines) in enumerate(rows):
        y = 18 + i * RH
        b += T(x0 - 10, y + 11, esc(nm), 12.5, NAVY, 'end', '800')
        if k in ('co', 'ab'):
            b += f"<rect x='{x0}' y='{y}' width='{x1-x0}' height='22' fill='url(#{gid})'/>"
            for v in lines: b += L(sx(v), y, sx(v), y + 22, '#111', 2.6)
        else:
            b += R(x0, y, x1 - x0, 22, '#111', '#111', 0, 0)
            for v in lines:
                hue = 270 - 270 * (v - lo) / (hi - lo)
                b += L(sx(v), y, sx(v), y + 22, f'hsl({hue:.0f},95%,60%)', 3)
    yb = 18 + len(rows) * RH + 2
    for v in ticks: b += L(sx(v), yb - 4, sx(v), yb, INK, 1.2) + T(sx(v), yb + 10, str(v), 11.5, INK, w='500')
    b += T(x1, yb + 22, '파장(nm)', 11.5, INK, 'end', '700')
    return svg(W, H, b)


def onion(layers, W=300, H=230, title=None, core_lab=None):
    """별 내부 양파 구조(반원 동심원): layers=[(글, 색)] 바깥→안."""
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    cx, cy = W / 2, H - 30; R0 = min(W / 2 - 20, H - 50)
    n = len(layers)
    for i, (s, c) in enumerate(layers):
        r = R0 * (n - i) / n
        b += P(f'M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy} Z', '#555', 1.2, c)
        b += T(cx, cy - r + R0 / n / 2 + 2, esc(s), 12.5 if len(s) < 6 else 11, INK, w='800')
    b += L(14, cy, W - 14, cy, INK, 1.4)
    if core_lab: b += T(cx, cy + 16, esc(core_lab), 12, NAVY, w='800')
    return svg(W, H, b, W)


def evo(steps, W=560, H=150, title=None):
    """별의 진화 흐름: steps=[(크기 0~1, 색, 이름)]."""
    n = len(steps); cw = (W - 20) / n
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    for i, (s, c, nm) in enumerate(steps):
        cx = 10 + cw * i + cw / 2; cy = 66
        r = 6 + 30 * s
        if c == 'neb':
            for k in range(9): b += C(cx + 16 * math.cos(k * 0.7) * (k % 3) / 2, cy + 10 * math.sin(k * 1.3) * (k % 2), 12 + k % 4 * 3, '#b9a3ff', 'none', 0).replace("fill='#b9a3ff'", "fill='#b9a3ff' fill-opacity='.35'")
        elif c == 'ring':
            b += C(cx, cy, 26, 'none', '#4aa8c9', 6) + C(cx, cy, 4, '#fff', '#333', 1)
        elif c == 'sn':
            for k in range(12):
                a = k * math.pi / 6; b += L(cx, cy, cx + 30 * math.cos(a), cy + 30 * math.sin(a), '#ff9a2a', 3)
            b += C(cx, cy, 12, '#fff3a0', '#f5a623', 2)
        elif c == 'bh':
            b += C(cx, cy, 16, '#000', '#7a3fd1', 3)
        else:
            b += C(cx, cy, r, c, '#555', 1.2)
        for k, l in enumerate(wrap(nm, cw - 6, 12)[:2]): b += T(cx, 112 + k * 15, esc(l), 12, NAVY, w='800')
        if i < n - 1: b += L(cx + cw * 0.36, cy, cx + cw * 0.62, cy, INK, 2, 'k')
    return svg(W, H, b)


def pie(parts, W=280, H=230, title=None):
    """원그래프: parts=[(이름, %, 색)]. 작은 조각(<8%)은 아래 범례로."""
    small = [p_ for p_ in parts if p_[1] < 8]
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    cx, cy, r = W / 2, (H + (20 if title else 0) - (18 if small else 0)) / 2 + 2, min(W, H) / 2 - (40 if small else 34)
    a = -math.pi / 2; tot = sum(p for _, p, _ in parts)
    for nm, p, c in parts:
        da = 2 * math.pi * p / tot; a2 = a + da
        big = 1 if da > math.pi else 0
        b += P(f'M{cx},{cy} L{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f} A{r},{r} 0 {big} 1 {cx+r*math.cos(a2):.1f},{cy+r*math.sin(a2):.1f} Z', '#fff', 1.5, c)
        m = a + da / 2; tx, ty = cx + r * 0.62 * math.cos(m), cy + r * 0.62 * math.sin(m)
        if p >= 8: b += T(tx, ty - 7, esc(nm), 11.5, '#fff', w='800') + T(tx, ty + 7, f'{p:g}%', 11, '#fff', w='700')
        a = a2
    if small:
        iw = min(112, (W - 16) / len(small)); x = W / 2 - iw * len(small) / 2 + 4
        for nm, p, c in small:
            b += R(x, H - 22, 10, 10, c, 'none', 0, 2) + T(x + 13, H - 17, esc(f'{nm} {p:g}%'), 10.5, INK, 'start', '700'); x += iw
    return svg(W, H, b, W)


def pies(items, W=560, H=240):
    """여러 원그래프 나란히: items=[(제목, parts)]."""
    n = len(items); cw = W / n; b = frame(W, H)
    for i, (tt, parts) in enumerate(items):
        cx, cy, r = cw * i + cw / 2, H / 2 + 6, min(cw, H) / 2 - 34
        b += T(cx, 16, esc(tt), 13, NAVY, w='800'); sm = [q for q in parts if q[1] < 10]
        cy -= 8 if sm else 0
        for k, (nm, p, c) in enumerate(sm): b += R(cx - cw / 2 + 12 + (k % 2) * (cw / 2 - 6), H - 30 + (k // 2) * 14, 9, 9, c, 'none', 0, 2) + T(cx - cw / 2 + 25 + (k % 2) * (cw / 2 - 6), H - 25 + (k // 2) * 14, esc(f'{nm} {p:g}'), 10.5, INK, 'start', '700')
        a = -math.pi / 2; tot = sum(p for _, p, _ in parts)
        for nm, p, c in parts:
            da = 2 * math.pi * p / tot; a2 = a + da; big = 1 if da > math.pi else 0
            b += P(f'M{cx},{cy} L{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f} A{r},{r} 0 {big} 1 {cx+r*math.cos(a2):.1f},{cy+r*math.sin(a2):.1f} Z', '#fff', 1.5, c)
            m = a + da / 2; rr = r * (0.6 if p >= 10 else 1.18)
            if p >= 10: b += T(cx + rr * math.cos(m), cy + rr * math.sin(m) - 6, esc(nm), 11, INK if p < 10 else '#fff', w='800') + T(cx + rr * math.cos(m), cy + rr * math.sin(m) + 7, f'{p:g}', 10.5, INK if p < 10 else '#fff', w='700')
            a = a2
    return svg(W, H, b)


# ---------------- 원자·결합 ----------------
ELEM = ['', 'H', 'He', 'Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne', 'Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar', 'K', 'Ca']


def shells_of(n):
    out = []
    for cap_ in (2, 8, 8, 2):
        if n <= 0: break
        out.append(min(cap_, n)); n -= cap_
    return out


def atom(cx, cy, z, charge=0, label=None, sc=1.0, sym=True, nuc_txt=None):
    """보어 모형 원자/이온 (z=원자 번호, charge=이온 전하)."""
    e = z - charge; sh = shells_of(e); b = ''
    b += C(cx, cy, 11 * sc, '#ef6b6b', '#b33', 1.2) + T(cx, cy + 0.5, nuc_txt or (f'+{z}' if not sym else f'+{z}'), 10.5 * sc, '#fff', w='800')
    for i, k in enumerate(sh):
        r = (22 + 15 * i) * sc
        b += C(cx, cy, r, 'none', '#7a869c', 1.3)
        for j in range(k):
            a = -math.pi / 2 + 2 * math.pi * j / k + (0.3 if i % 2 else 0)
            b += C(cx + r * math.cos(a), cy + r * math.sin(a), 3.6 * sc, '#2f6fd1', '#fff', 0.8)
    if label is not None:
        rr = (22 + 15 * (len(sh) - 1)) * sc if sh else 22 * sc
        b += T(cx, cy + rr + 16, esc(label), 13, NAVY, w='800')
    if charge:
        rr = (22 + 15 * (len(sh) - 1)) * sc if sh else 22 * sc
        b += T(cx + rr + 4, cy - rr, ('+' if charge > 0 else '−') if abs(charge) == 1 else (f'{abs(charge)}+' if charge > 0 else f'{abs(charge)}−'), 14, RED, 'start', '800')
    return b


def atoms(lst, W=None, H=None, arrows=None, title=None):
    """원자 모형 나란히: lst=[(z, charge, 라벨)] (z=0 → 빈칸 '?'), arrows=[(i,'→ 글')]."""
    n = len(lst)
    mx = max(len(shells_of(z - c)) for z, c, _ in lst if z) if any(z for z, _, _ in lst) else 1
    cell = 60 + 30 * mx
    W = W or max(300, cell * n + 20); H = H or (2 * (22 + 15 * (mx - 1)) + 70 + (20 if title else 0))
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    cw = W / n
    for i, (z, ch, lab) in enumerate(lst):
        cx = cw * i + cw / 2; cy = (H - 22 + (20 if title else 0)) / 2
        if z: b += atom(cx, cy, z, ch, lab, sc=min(1.0, (cw - 16) / (2 * (22 + 15 * (mx - 1)) + 16)))
        else: b += T(cx, cy, '?', 26, GRY, w='800')
    for i, s in (arrows or []):
        x = cw * (i + 1); b += L(x - 16, H / 2 - 10, x + 16, H / 2 - 10, INK, 2, 'k') + T(x, H / 2 + 8, esc(s), 11.5, INK, w='700')
    return svg(W, H, b)


def ptable(cells, groups=(1, 2, 13, 14, 15, 16, 17, 18), periods=(1, 2, 3), W=560, shade=(), title=None, show_sym=False):
    """주기율표 일부 격자: cells={(주기,족): 글자}, shade=[((주기,족) 목록, 색, 라벨)]."""
    ng = len(groups); npr = len(periods)
    cw = (W - 60) / ng; ch = 38; H = 34 + ch * npr + (24 if title else 6) + (24 if shade else 0)
    top = 30 + (20 if title else 0)
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    for j, g in enumerate(groups): b += T(48 + cw * j + cw / 2, top - 10, f'{g}족' if g else '', 12, INK, w='700')
    for i, p in enumerate(periods):
        b += T(28, top + ch * i + ch / 2, f'{p}', 12.5, INK, w='700')
        for j, g in enumerate(groups):
            x = 48 + cw * j; y = top + ch * i
            fill = '#fff'
            for lst, c, _ in shade:
                if (p, g) in lst: fill = c
            if p == 1 and g not in (1, 18):
                continue
            b += R(x, y, cw, ch, fill, '#7a869c', 1.2, 0)
            s = cells.get((p, g))
            if s is None and show_sym:
                z = {1: 0, 2: 2, 3: 10}[p] + ({1: 1, 2: 2}.get(g, g - 10 if g >= 13 else 0))
                if p == 1: z = 1 if g == 1 else 2
                s = ELEM[z] if z < len(ELEM) else ''
                if s: b += T(x + cw / 2, y + ch / 2, s, 13, GRY, w='700')
            elif s:
                b += T(x + cw / 2, y + ch / 2, esc(s), 15, NAVY if (s not in 'ABCDEFG' or any(len(v) > 1 for v in cells.values())) else LBL, w='800')
    b += T(12, top - 10, '주기', 11.5, INK, 'start', '700')
    yy = top + ch * npr + 16
    for k, (_, c, lab) in enumerate(shade):
        b += R(60 + k * 150, yy - 8, 18, 14, c, '#7a869c', 1, 2) + T(84 + k * 150, yy, esc(lab), 12, INK, 'start', '700')
    return svg(W, H, b)


def ionic(z1, z2, n1=1, n2=1, W=560, labels=('', ''), show_result=True):
    """이온 결합 형성: 원자 z1(금속)이 전자를 잃고 z2(비금속)가 얻는 과정 + 결과 이온."""
    v1 = shells_of(z1)[-1]; v2 = 8 - shells_of(z2)[-1]
    H = 200; b = frame(W, H)
    b += atom(80, 90, z1, 0, labels[0], 0.75) + atom(225, 90, z2, 0, labels[1], 0.75)
    b += P('M118,52 Q155,22 190,52', RED, 2, 'none', 'r') + T(155, 22, '전자 이동', 11.5, RED, w='800')
    if show_result:
        b += L(285, 90, 320, 90, INK, 2.5, 'k')
        b += atom(380, 90, z1, v1, '', 0.75) + atom(495, 90, z2, -v2, '', 0.75)
    return svg(W, H, b)


def covalent(kind='H2O', W=300, H=190, labels=None, title=None):
    """공유 결합 겹친 원 모형(전자쌍 표시): H2, O2, N2, H2O, CO2, NH3, CH4, F2."""
    D = {'H2': [('H', 1, 0, 0), ('H', 1, 1, 0)], 'F2': [('F', 7, 0, 0), ('F', 7, 1, 0)], 'O2': [('O', 6, 0, 0), ('O', 6, 1, 0)],
         'N2': [('N', 5, 0, 0), ('N', 5, 1, 0)], 'H2O': [('H', 1, -0.85, 0.55), ('O', 6, 0, 0), ('H', 1, 0.85, 0.55)],
         'CO2': [('O', 6, -1, 0), ('C', 4, 0, 0), ('O', 6, 1, 0)], 'NH3': [('H', 1, -0.9, 0.4), ('N', 5, 0, 0), ('H', 1, 0.9, 0.4), ('H', 1, 0, 1)],
         'CH4': [('H', 1, 0, -1), ('H', 1, -1, 0), ('C', 4, 0, 0), ('H', 1, 1, 0), ('H', 1, 0, 1)], 'HF': [('H', 1, 0, 0), ('F', 7, 1, 0)]}
    at = D[kind]; s = 62
    xs = [a[2] for a in at]; ys = [a[3] for a in at]
    W = max(W, int((max(xs) - min(xs)) * s + 150)); H = max(H, int((max(ys) - min(ys)) * s + 150))
    ox = W / 2 - (max(xs) + min(xs)) / 2 * s; oy = H / 2 - (max(ys) + min(ys)) / 2 * s - 8
    b = frame(W, H)
    for i, (el, v, x, y) in enumerate(at):
        cx, cy = ox + x * s, oy + y * s
        rr = 34 if el == 'H' else 44
        b += f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{rr}' fill='{PAL[i%6]}' fill-opacity='.12' stroke='{PAL[i%6]}' stroke-width='1.8'/>"
        lab = labels[i] if labels else el
        b += T(cx, cy, esc(lab), 18, NAVY, w='800')
    # 전자쌍 점: 공유 전자쌍(겹친 곳) + 비공유 전자쌍
    P_ = [(ox + a[2] * s, oy + a[3] * s) for a in at]
    if len(at) == 2: bonds = [(0, 1, {'O': 2, 'N': 3}.get(at[1][0], 1))]
    else:
        c0 = next(i for i, a in enumerate(at) if a[0] != 'H' and (len(at) != 3 or i == 1))
        bonds = [(c0, j, 2 if at[j][0] == 'O' else 1) for j in range(len(at)) if j != c0]
    dot = lambda x, y: f"<circle cx='{x:.1f}' cy='{y:.1f}' r='3.6' fill='#222'/>"
    used = [0] * len(at); dirs = [[] for _ in at]
    for i, j, p in bonds:
        (x1, y1), (x2, y2) = P_[i], P_[j]; dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d
        ri = 34 if at[i][0] == 'H' else 44; rj = 34 if at[j][0] == 'H' else 44
        t = (ri + (d - rj)) / 2 / d; mx, my = x1 + dx * t, y1 + dy * t
        for k in range(p):
            o = (k - (p - 1) / 2) * 10
            px, py = mx - uy * o, my + ux * o
            b += dot(px - ux * 4, py - uy * 4) + dot(px + ux * 4, py + uy * 4)
        used[i] += p; used[j] += p
        dirs[i].append(math.atan2(dy, dx)); dirs[j].append(math.atan2(-dy, -dx))
    for i, (el, v, x, y) in enumerate(at):
        lone = v - used[i]
        if lone <= 0: continue
        cx, cy = P_[i]; rr = 30 if el == 'H' else 30
        cand = [math.radians(a) for a in (270, 90, 180, 0, 225, 315, 135, 45)]
        good = [a for a in cand if all(abs((a - d0 + math.pi) % (2 * math.pi) - math.pi) > 1.0 for d0 in dirs[i])]
        n2 = lone // 2
        for k in range(n2 + lone % 2):
            a = good[k % len(good)]; px, py = cx + rr * math.cos(a), cy + rr * math.sin(a)
            vx, vy = -math.sin(a) * 4, math.cos(a) * 4
            b += dot(px - vx, py - vy) + (dot(px + vx, py + vy) if k < n2 else '')
    if labels is None or title: b += T(W / 2, H - 14, title or kind.replace('2', '₂').replace('3', '₃').replace('4', '₄'), 13, NAVY, w='800')
    return svg(W, H, b, W)


def nacl(W=260, H=230, n=4, labels=('Na⁺', 'Cl⁻')):
    """염화 나트륨 결정 격자(평면): 양이온·음이온 번갈아."""
    b = frame(W, H); s = (min(W, H) - 78) / (n - 1); ox = (W - s * (n - 1)) / 2; oy = 24
    for i in range(n):
        for j in range(n):
            x, y = ox + s * j, oy + s * i
            if j < n - 1: b += L(x, y, x + s, y, '#aab', 1.4)
            if i < n - 1: b += L(x, y, x, y + s, '#aab', 1.4)
    for i in range(n):
        for j in range(n):
            x, y = ox + s * j, oy + s * i
            if (i + j) % 2: b += C(x, y, 15, '#9fd58f', '#3a8a2a', 1.4) + T(x, y, '−', 13, '#1d5a12', w='800')
            else: b += C(x, y, 9, '#c9b2ff', '#6a3fd1', 1.4) + T(x, y, '+', 11, '#3a1d8a', w='800')
    b += C(30, H - 13, 6, '#c9b2ff', '#6a3fd1', 1) + T(40, H - 13, labels[0], 12, INK, 'start', '700') + C(110, H - 13, 8, '#9fd58f', '#3a8a2a', 1) + T(122, H - 13, labels[1], 12, INK, 'start', '700')
    return svg(W, H, b, W)


def beaker_test(items, W=560, H=210, kind='bulb'):
    """전기 전도성 실험: items=[(물질 라벨, 상태 'solid'|'liquid', 불 켜짐 True/False/None)]."""
    n = len(items); cw = W / n; b = frame(W, H)
    for i, (lab, st, on) in enumerate(items):
        cx = cw * i + cw / 2
        bx_ = cx - 40; by = 92
        b += P(f'M{bx_},{by} L{bx_+4},{by+76} L{bx_+76},{by+76} L{bx_+80},{by}', INK, 2)
        if st == 'liquid': b += R(bx_ + 5, by + 26, 70, 48, '#cfe6fb', 'none', 0, 2)
        else:
            for k in range(7): b += R(bx_ + 10 + (k % 4) * 15, by + 56 - (k // 4) * 12, 12, 11, '#f2efe6', '#999', 1, 1)
        b += L(cx - 16, by - 20, cx - 16, by + 66, '#555', 4) + L(cx + 16, by - 20, cx + 16, by + 66, '#555', 4)
        b += P(f'M{cx-16},{by-20} L{cx-16},{by-50} L{cx-12},{by-50}', INK, 1.6) + P(f'M{cx+16},{by-20} L{cx+16},{by-50} L{cx+12},{by-50}', INK, 1.6)
        lit = on is True
        b += C(cx, by - 52, 11, '#fff3a0' if lit else '#eee', '#888', 1.5)
        if lit:
            for k in range(8):
                a = k * math.pi / 4; b += L(cx + 14 * math.cos(a), by - 52 + 14 * math.sin(a), cx + 20 * math.cos(a), by - 52 + 20 * math.sin(a), '#f5a623', 2)
        b += R(cx - 28, 14, 56, 18, '#eef2fa', '#7a869c', 1, 3) + T(cx, 23, '전원', 11, INK, w='700')
        b += L(cx - 28, 23, cx - 40, 23, INK, 1.4) + L(cx - 40, 23, cx - 40, by - 52, INK, 1.4) + L(cx - 40, by - 52, cx - 11, by - 52, INK, 1.4)
        b += L(cx + 28, 23, cx + 40, 23, INK, 1.4) + L(cx + 40, 23, cx + 40, by - 52, INK, 1.4) + L(cx + 40, by - 52, cx + 11, by - 52, INK, 1.4)
        b += T(cx, H - 14, esc(lab), 12.5, NAVY, w='800')
    return svg(W, H, b)


# ---------------- 지각·생명 물질 ----------------
def tetra(cx, cy, s=1.0, c='#4aa8c9'):
    """규산염 사면체(위에서 본 모양): 가운데 Si, 꼭짓점 O 4개(위 1개는 가운데 겹침)."""
    pts = [(cx, cy - 26 * s), (cx - 23 * s, cy + 14 * s), (cx + 23 * s, cy + 14 * s)]
    b = P(f'M{pts[0][0]:.1f},{pts[0][1]:.1f} L{pts[1][0]:.1f},{pts[1][1]:.1f} L{pts[2][0]:.1f},{pts[2][1]:.1f} Z', '#3a6b80', 1.5, '#dff2f8')
    for x, y in pts: b += L(cx, cy, x, y, '#3a6b80', 1)
    for x, y in pts: b += C(x, y, 7 * s, '#ef6b6b', '#a33', 1)
    b += C(cx, cy, 5 * s, '#2f6fd1', '#123', 1)
    return b


def silicates(kinds=('독립형', '단사슬', '복사슬', '판상', '망상'), W=560, H=170, names=None):
    """규산염 광물 결합 구조 모식도."""
    n = len(kinds); cw = W / n; b = frame(W, H); f = min(1.0, cw / 148)
    for i, k in enumerate(kinds):
        cx = cw * i + cw / 2; cy = 70
        if k == '독립형': b += tetra(cx, cy, 1.0 * f)
        elif k == '단사슬':
            for j in range(3): b += tetra(cx + (-40 + 40 * j) * f, cy, 0.8 * f)
        elif k == '복사슬':
            for j in range(3): b += tetra(cx + (-40 + 40 * j) * f, cy - 18, 0.7 * f) + tetra(cx + (-40 + 40 * j) * f, cy + 22, 0.7 * f)
        elif k == '판상':
            for r_ in range(3):
                for j in range(3): b += tetra(cx + (-38 + 38 * j + (r_ % 2) * 12 - 6) * f, cy + (-30 + 30 * r_) * f, 0.6 * f)
        else:
            for r_ in range(3):
                for j in range(3): b += tetra(cx + (-38 + 38 * j) * f, cy + (-30 + 30 * r_) * f, 0.6 * f)
            b += R(cx - 52 * f, cy - 52 * f, 104 * f, 104 * f, 'none', '#3a6b80', 1.2, 6, '3 3')
        b += T(cx, H - 36, esc(k), 13, NAVY, w='800')
        if names: b += T(cx, H - 18, esc(names[i]), 12, INK, w='600')
    return svg(W, H, b)


def carbon(kind='chain', W=260, H=150, label=None, n=5):
    """탄소 골격: chain 사슬, branch 가지, ring 고리, double 2중 결합, triple 3중 결합."""
    b = frame(W, H); cs = []
    if kind == 'ring':
        cx, cy, r = W / 2, H / 2 - 6, 44
        cs = [(cx + r * math.cos(math.pi / 6 + k * math.pi / 3), cy + r * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
        for k in range(6): b += L(*cs[k], *cs[(k + 1) % 6], INK, 3)
    else:
        sp = min(44 if n > 2 else 70, (W - 44) / (n - 1)); x0 = W / 2 - (n - 1) * sp / 2; cs = [(x0 + sp * k, H / 2 - 6 + ((10 if k % 2 else -10) if n > 2 else 0)) for k in range(n)]
        for k in range(n - 1):
            b += L(*cs[k], *cs[k + 1], INK, 3)
            if kind == 'double' and k == min(1, n - 2):
                dx, dy = 0, 6; b += L(cs[k][0] + dx, cs[k][1] + dy, cs[k + 1][0] + dx, cs[k + 1][1] + dy, INK, 3)
            if kind == 'triple' and k == min(1, n - 2):
                b += L(cs[k][0], cs[k][1] + 6, cs[k + 1][0], cs[k + 1][1] + 6, INK, 3) + L(cs[k][0], cs[k][1] - 6, cs[k + 1][0], cs[k + 1][1] - 6, INK, 3)
        if kind == 'branch':
            x, y = cs[2]; cs.append((x, y + 40)); b += L(x, y, x, y + 40, INK, 3)
    for x, y in cs: b += C(x, y, 11, '#444', '#000', 1) + T(x, y + 0.5, 'C', 11, '#fff', w='800')
    if label: b += T(W / 2, H - 12, esc(label), 13, NAVY, w='800')
    return svg(W, H, b, W)


def chain(units, W=560, H=110, shapes=None, title=None, water=False):
    """단위체 사슬: units=['●','▲','■'...] 도형이 줄지어 결합(펩타이드 결합 등)."""
    n = len(units); s = min(46, (W - 40) / n); b = frame(W, H) + (cap(W, 14, title) if title else '')
    x0 = W / 2 - s * (n - 1) / 2; y = H / 2 + (6 if title else 0)
    cols = {'●': '#ef7b6b', '▲': '#5b8def', '■': '#4dbb8a', '◆': '#f0a83a', '★': '#b07be0', '⬟': '#4aa8c9'}
    for i, u in enumerate(units):
        x = x0 + s * i
        if i < n - 1: b += L(x, y, x + s, y, INK, 2.4) + (T(x + s / 2, y + 26, 'H₂O', 10.5, BLU, w='700') + L(x + s / 2, y + 4, x + s / 2, y + 17, BLU, 1.2, 'k') if water else '')
        c = cols.get(u, '#aaa')
        if u == '●': b += C(x, y, 14, c, '#555', 1.2)
        elif u == '▲': b += P(f'M{x},{y-15} L{x-15},{y+12} L{x+15},{y+12} Z', '#555', 1.2, c)
        elif u == '■': b += R(x - 13, y - 13, 26, 26, c, '#555', 1.2, 2)
        elif u == '◆': b += P(f'M{x},{y-16} L{x+15},{y} L{x},{y+16} L{x-15},{y} Z', '#555', 1.2, c)
        elif u == '★': b += C(x, y, 14, c, '#555', 1.2) + T(x, y, '★', 12, '#fff', w='800')
        else: b += P(f'M{x},{y-15} L{x+14},{y-4} L{x+9},{y+13} L{x-9},{y+13} L{x-14},{y-4} Z', '#555', 1.2, c)
    return svg(W, H, b)


def nucleotide(W=240, H=150, labels=('인산', '당', '염기'), base='A'):
    b = frame(W, H); cx, cy = W / 2, H / 2 - 4
    b += C(cx - 70, cy, 18, '#f0a83a', '#a66', 1.4) + T(cx - 70, cy, 'P', 13, '#fff', w='800')
    b += L(cx - 52, cy, cx - 28, cy, INK, 2)
    b += P(f'M{cx},{cy-22} L{cx+21},{cy-7} L{cx+13},{cy+18} L{cx-13},{cy+18} L{cx-21},{cy-7} Z', '#555', 1.4, '#ffd7a0')
    b += L(cx + 21, cy - 7, cx + 46, cy - 7, INK, 2) + R(cx + 46, cy - 24, 40, 34, '#9fd58f', '#3a8a2a', 1.4, 4) + T(cx + 66, cy - 7, base, 14, '#1d5a12', w='800')
    for x, s in ((cx - 70, labels[0]), (cx, labels[1]), (cx + 66, labels[2])): b += T(x, H - 18, esc(s), 12.5, NAVY, w='800')
    return svg(W, H, b, W)


PAIR = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G', 'U': 'A'}
BCOL = {'A': '#ef7b6b', 'T': '#5b8def', 'G': '#4dbb8a', 'C': '#f0a83a', 'U': '#b07be0', '?': '#ddd'}


def dna(seq, W=None, H=170, other=None, labels=('가닥 Ⅰ', '가닥 Ⅱ'), hide=(), title=None, rna=False):
    """DNA 사다리(평면) 모형: seq 위 가닥 염기, other 아래 가닥(없으면 상보). hide=숨길 칸 번호(→ ㉠㉡…)."""
    n = len(seq); W = W or max(360, 40 * n + 100)
    other = other or ''.join(PAIR[c] if c in PAIR else '?' for c in seq)
    if rna: other = None
    b = frame(W, H) + (cap(W, 14, title) if title else '')
    x0 = 80; s = (W - 110) / n; yt, yb = 46, H - 46
    b += L(x0 - 8, yt - 16, x0 + s * n, yt - 16, '#8a6d3b', 5)
    if other: b += L(x0 - 8, yb + 16, x0 + s * n, yb + 16, '#8a6d3b', 5)
    b += T(x0 - 14, yt - 2, esc(labels[0]), 12, NAVY, 'end', '800')
    if other: b += T(x0 - 14, yb + 2, esc(labels[1]), 12, NAVY, 'end', '800')
    marks = '㉠㉡㉢㉣㉤㉥'; k = 0
    for i, c in enumerate(seq):
        x = x0 + s * i + s / 2
        hid = i in hide
        b += R(x - s * 0.38, yt - 12, s * 0.76, 30, BCOL.get('?' if hid else c, '#ddd'), '#555', 1, 3)
        b += T(x, yt + 3, marks[k] if hid else c, 14, '#222', w='800')
        if hid: k += 1
        if other:
            o = other[i]
            b += L(x, yt + 18, x, yb - 18, '#aaa', 1.4, dash='3 3')
            b += R(x - s * 0.38, yb - 18, s * 0.76, 30, BCOL.get(o, '#ddd'), '#555', 1, 3) + T(x, yb - 3, o, 14, '#222', w='800')
    return svg(W, H, b)


def central(dna_seq, W=560, H=230, show=('dna', 'rna', 'aa'), aa=None, hide_rna=False, labels=('(가)', '(나)')):
    """유전 정보 흐름: DNA 주형 가닥 → (전사) RNA → (번역) 아미노산(3염기씩)."""
    n = len(dna_seq); b = frame(W, H); x0 = 90; s = (W - 110) / n
    rna = ''.join({'A': 'U', 'T': 'A', 'G': 'C', 'C': 'G'}[c] for c in dna_seq)
    rows = [('DNA', dna_seq, 36), ('RNA', '?' * n if hide_rna else rna, 112)]
    for nm, sq, y in rows:
        b += T(x0 - 12, y, nm, 13, NAVY, 'end', '800')
        for i, c in enumerate(sq):
            x = x0 + s * i + s / 2
            b += R(x - s * 0.42, y - 13, s * 0.84, 26, BCOL.get(c, '#eee'), '#555', 1, 3) + T(x, y, c, 13, '#222', w='800')
    b += L(W / 2, 54, W / 2, 92, INK, 2, 'k') + T(W / 2 + 10, 73, f'{labels[0]} 전사', 12, RED, 'start', '800')
    b += L(W / 2, 130, W / 2, 164, INK, 2, 'k') + T(W / 2 + 10, 147, f'{labels[1]} 번역', 12, RED, 'start', '800')
    for j in range(n // 3):
        x = x0 + s * (3 * j + 1.5)
        b += R(x - s * 1.4, 99, s * 2.8, 26, 'none', LBL, 1.6, 4)
        nm = aa[j] if aa else f'아미노산 {j+1}'
        b += C(x, 190, 16, PAL[j % 6], '#555', 1.2) + T(x, 216, esc(nm), 11.5, NAVY, w='800')
        if j: b += L(x - s * 3 + 16, 190, x - 16, 190, INK, 2.4)
    b += T(x0 - 12, 190, '단백질', 12.5, NAVY, 'end', '800')
    return svg(W, H, b)


def lattice(n=5, impurity=None, W=300, H=260, extra=None, label=None):
    """반도체 결정(평면 모형): 규소 Si 격자 + 가운데 불순물(P 전자 남음 / B 양공)."""
    b = frame(W, H); s = (min(W, H) - 70) / (n - 1); ox = (W - s * (n - 1)) / 2; oy = 28
    for i in range(n):
        for j in range(n):
            x, y = ox + s * j, oy + s * i
            if j < n - 1: b += L(x + 10, y - 3, x + s - 10, y - 3, '#889', 1.2) + L(x + 10, y + 3, x + s - 10, y + 3, '#889', 1.2)
            if i < n - 1: b += L(x - 3, y + 10, x - 3, y + s - 10, '#889', 1.2) + L(x + 3, y + 10, x + 3, y + s - 10, '#889', 1.2)
    for i in range(n):
        for j in range(n):
            x, y = ox + s * j, oy + s * i
            mid = (i == n // 2 and j == n // 2)
            sym = impurity if (mid and impurity) else 'Si'
            fill = '#ffd7a0' if mid and impurity else '#dfe6f2'
            b += C(x, y, 13, fill, '#556', 1.2) + T(x, y + 0.5, sym, 11, NAVY, w='800')
    if impurity:
        x, y = ox + s * (n // 2), oy + s * (n // 2)
        if extra == 'e':
            b += C(x + s * 0.45, y - s * 0.4, 6, '#2f6fd1', '#123', 1) + T(x + s * 0.45, y - s * 0.4, '−', 9, '#fff', w='800') + T(x + s * 0.45 + 12, y - s * 0.4 - 10, '남는 전자', 11, BLU, 'start', '800')
        elif extra == 'h':
            b += C(x + s * 0.5, y - 3, 6, '#fff', RED, 2) + T(x + s * 0.5 + 10, y - 16, '양공', 11, RED, 'start', '800')
    if label: b += T(W / 2, H - 12, esc(label), 12.5, NAVY, w='800')
    return svg(W, H, b, W)


# ---------------- 지구시스템 ----------------
def earth_layers(depths=(35, 2900, 5100, 6400), labels=('지각', '맨틀', '외핵', '내핵'), W=320, H=230, letters=None):
    """지구 내부 층(사분원): 깊이(km)."""
    b = frame(W, H); cx, cy = 30, H - 26; R0 = min(W - 80, H - 50)
    cols = ['#c7a36b', '#f3b37a', '#f5d36b', '#f08a5a']
    rs = [R0, R0 * (1 - 0.06), R0 * (1 - 2900 / 6400), R0 * (1 - 5100 / 6400)]
    for i in range(4):
        r = rs[i]; b += P(f'M{cx},{cy} L{cx+r},{cy} A{r},{r} 0 0 0 {cx},{cy-r} Z', '#555', 1.2, cols[i])
    names = letters or labels
    pos = [(R0 * 0.97, 0.78), (R0 * 0.72, 0.6), (R0 * 0.4, 0.55), (R0 * 0.12, 0.55)]
    for (r, a), nm in zip(pos, names): b += T(cx + r * math.cos(a), cy - r * math.sin(a), esc(nm), 12.5, NAVY, w='800')
    for r, d in zip(rs + [0], (0,) + tuple(depths)):
        b += L(cx + r, cy, cx + r, cy + 4, INK, 1.2) + T(cx + r, cy + 14, str(d), 10.5, INK, 'middle', '600')
    b += T(W - 10, cy + 14, '(km)', 10.5, INK, 'end', '600')
    return svg(W, H, b, W)


def atmos(W=360, H=280, letters=('A', 'B', 'C', 'D'), named=False):
    """기권의 높이에 따른 기온 분포(대류권·성층권·중간권·열권)."""
    pts = [(15, 0), (-56, 11), (-56, 20), (0, 50), (-90, 80), (40, 100)]
    nm = ['대류권', '성층권', '중간권', '열권'] if named else letters
    return graph([('', RED, pts)], (-100, 60), (0, 100), '기온(℃)', '높이(km)', W, H, xt=[-80, -40, 0, 40], yt=[11, 50, 80],
                 hl=[11, 50, 80], marks=[(30, 5, nm[0]), (30, 33, nm[1]), (30, 66, nm[2]), (-50, 92, nm[3])])


def ocean(W=360, H=260, letters=('A', 'B', 'C'), named=False, series2=None):
    """해수의 연직 수온 분포(혼합층·수온 약층·심해층) — 깊이는 아래로."""
    f = lambda d: 22 if d < 80 else (22 - 17 * (d - 80) / 820 if d < 900 else 5 - (d - 900) / 1100 * 2)
    pts = [(f(d), -d) for d in range(0, 2001, 50)]
    nm = ['혼합층', '수온 약층', '심해층'] if named else letters
    ser = [('', BLU, pts)] + ([('', RED, series2, 'dash')] if series2 else [])
    return graph(ser, (0, 30), (-2000, 0), '수온(℃)', '깊이(m)', W, H, xt=[0, 10, 20, 30], yt=[0, -500, -1000, -1500, -2000], ytl=[0, 500, 1000, 1500, 2000],
                 hl=[-80, -900], marks=[(26, -40, nm[0]), (26, -480, nm[1]), (26, -1450, nm[2])])


def spheres(arrows, W=360, H=300, center='생물권', five=False, table=None):
    """지구시스템 구성 요소 상호작용 삼각형(기권·수권·지권 + 가운데 생물권): arrows=[(시작,끝,글자)]."""
    pos = {'기권': (W / 2, 46), '수권': (W - 62, H - 70), '지권': (62, H - 70), '생물권': (W / 2, H / 2 + 14), '외권': (W - 50, 46)}
    b = frame(W, H)
    for k in ('기권', '수권', '지권', '생물권') + (('외권',) if five else ()):
        x, y = pos[k]; c = {'기권': '#cfe6fb', '수권': '#a8d1f7', '지권': '#e9dcc0', '생물권': '#c9efcf', '외권': '#e3d6ff'}[k]
        b += C(x, y, 30, c, '#556', 1.5) + T(x, y, k, 13, NAVY, w='800')
    for a, z, s in arrows:
        (x1, y1), (x2, y2) = pos[a], pos[z]
        dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d
        off = 7 if (a, z) > (z, a) else -7
        sx_, sy_ = x1 + ux * 34 - uy * off, y1 + uy * 34 + ux * off
        ex, ey = x2 - ux * 36 - uy * off, y2 - uy * 36 + ux * off
        b += L(sx_, sy_, ex, ey, INK, 1.8, 'k')
        if s: b += tag((sx_ + ex) / 2 - uy * off * 2.2, (sy_ + ey) / 2 + ux * off * 2.2, s, LBL, 13)
    return svg(W, H, b, W)


def watercycle(vals, W=560, H=250, unit='단위: ×10³ km³/년'):
    """물의 순환(육지·바다): vals = dict(ls=육지 강수, le=육지 증발산, ss=바다 강수, se=바다 증발, run=유출) — 값이 '?'면 ㉠."""
    b = frame(W, H, '#f5fbff')
    b += P(f'M0,{H-70} L{W*0.42},{H-70} Q{W*0.46},{H-58} {W*0.5},{H-55} L{W},{H-55} L{W},{H} L0,{H} Z', '#555', 0, '#e9dcc0')
    b += R(W * 0.5, H - 55, W * 0.5 - 2, 53, SEA, 'none', 0, 0) + T(W * 0.75, H - 24, '바다', 14, NAVY, w='800') + T(W * 0.2, H - 32, '육지', 14, '#6b4a2b', w='800')
    for cx in (W * 0.22, W * 0.72):
        b += f"<ellipse cx='{cx:.0f}' cy='44' rx='60' ry='20' fill='#fff' stroke='#9ab' stroke-width='1.5'/>"
    def arr(x, y1, y2, s, c):
        return L(x, y1, x, y2, c, 3, 'k') + T(x + 8, (y1 + y2) / 2, esc(str(s)), 13, c, 'start', '800')
    b += arr(W * 0.15, 66, H - 78, f"강수 {vals['ls']}", BLU) + arr(W * 0.3, H - 78, 70, f"증발산 {vals['le']}", RED)
    b += arr(W * 0.65, 66, H - 62, f"강수 {vals['ss']}", BLU) + arr(W * 0.82, H - 62, 70, f"증발 {vals['se']}", RED)
    b += L(W * 0.36, H - 64, W * 0.52, H - 56, '#2e9d5b', 3, 'k') + T(W * 0.44, H - 86, f"유출 {vals['run']}", 12.5, '#2e9d5b', w='800')
    b += L(W * 0.5, 30, W * 0.38, 30, GRY, 2.2, 'k') + T(W * 0.47, 16, f"수증기 이동 {vals.get('mv', '')}", 11.5, GRY, w='700')
    b += T(W - 8, H - 6, unit, 10.5, INK, 'end', '600')
    return svg(W, H, b)


def carboncycle(W=560, H=250, marks=None):
    """탄소 순환 모식도: 대기 CO₂ ↔ 생물(광합성·호흡) ↔ 해양(용해) ↔ 지권(석회암·화석 연료)."""
    m = marks or {}
    b = frame(W, H, '#f8fbff')
    box = {'기권': (W / 2, 36, '대기 CO₂'), '생물권': (110, 130, '식물·동물'), '수권': (W - 110, 130, '해양 (탄산 이온)'), '지권': (W / 2, H - 34, '석회암·화석 연료')}
    for k, (x, y, s) in box.items():
        b += R(x - 70, y - 20, 140, 40, {'기권': '#cfe6fb', '생물권': '#c9efcf', '수권': '#a8d1f7', '지권': '#e9dcc0'}[k], '#556', 1.4, 10) + T(x, y - 4, esc(k), 12, NAVY, w='800') + T(x, y + 10, esc(s), 11.5, INK, w='600')
    def ar(a, z, s, off):
        x1, y1, _ = box[a]; x2, y2, _ = box[z]
        dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d
        p1 = (x1 + ux * 60 - uy * off, y1 + uy * 28 + ux * off); p2 = (x2 - ux * 60 - uy * off, y2 - uy * 28 + ux * off)
        o = L(*p1, *p2, INK, 1.8, 'k')
        lab = m.get(s, s)
        o += T((p1[0] + p2[0]) / 2 - uy * 30, (p1[1] + p2[1]) / 2 + ux * 18, esc(lab), 11.5, RED if lab != s else INK, w='800')
        return o
    b += ar('기권', '생물권', '광합성', 8) + ar('생물권', '기권', '호흡', 8) + ar('기권', '수권', '용해', 8) + ar('수권', '기권', '방출', 8)
    b += ar('지권', '기권', '화석 연료 연소·화산', 0) + ar('수권', '지권', '석회암 생성', 0) + ar('생물권', '지권', '화석 연료 생성', 0)
    return svg(W, H, b)


def boundary(kind, W=280, H=190, labels=None, title=None):
    """판 경계 단면/블록: ridge(해령), rift(열곡대), sub_oc(해양-대륙 섭입), sub_oo(해양-해양 섭입·호상 열도), collide(대륙-대륙 충돌), transform(보존: 위에서 본)."""
    b = frame(W, H, '#fbfdff') + (cap(W, 15, title) if title else '')
    sea = 78; y2 = 118; bot = H - 30
    def plate(x1, x2, top, thick, c):
        return R(x1, top, x2 - x1, thick, c, '#666', 1.2, 0)
    if kind in ('ridge', 'rift'):
        if kind == 'ridge': b += R(4, 40, W - 8, sea - 40, SEA, 'none', 0, 0)
        c = '#b9c4d6' if kind == 'ridge' else LAND
        b += P(f'M4,{sea+6} L{W/2-30},{sea} L{W/2-8},{sea-18} L{W/2},{sea-6} L{W/2+8},{sea-18} L{W/2+30},{sea} L{W-4},{sea+6} L{W-4},{y2} L4,{y2} Z', '#666', 1.2, c)
        b += R(4, y2, W - 8, bot - y2, MANT, '#666', 1, 0)
        b += P(f'M{W/2},{bot-6} L{W/2},{y2-10}', RED, 3, 'none', 'r')
        b += L(W / 2 - 20, y2 + 18, 30, y2 + 18, INK, 2.4, 'k') + L(W / 2 + 20, y2 + 18, W - 30, y2 + 18, INK, 2.4, 'k')
        b += T(W / 2, 34 if kind == 'ridge' else 50, '해령' if kind == 'ridge' else '열곡대', 13, RED, w='800')
    elif kind in ('sub_oc', 'sub_oo'):
        b += R(4, 40, W / 2 + 10, sea - 40, SEA, 'none', 0, 0)
        b += P(f'M4,{sea} L{W/2},{sea+6} L{W/2+40},{bot} L{W/2+10},{bot} L{W/2-20},{sea+30} L4,{sea+26} Z', '#666', 1.2, '#b9c4d6')
        cont = LAND if kind == 'sub_oc' else '#b9c4d6'
        b += P(f'M{W/2+6},{sea+2} L{W/2+30},{sea-10} L{W/2+60},{sea-36 if kind=="sub_oc" else sea-6} L{W/2+80},{sea-14} L{W-4},{sea-14} L{W-4},{sea+30} L{W/2+30},{sea+30} Z', '#666', 1.2, cont)
        if kind == 'sub_oo': b += R(W / 2 + 10, 40, W / 2 - 14, sea - 54, SEA, 'none', 0, 0) + P(f'M{W/2+48},{sea-14} L{W/2+60},{sea-36} L{W/2+72},{sea-14} Z', '#555', 1, '#8a6d3b')
        else: b += P(f'M{W/2+52},{sea-28} L{W/2+62},{sea-48} L{W/2+72},{sea-28}', RED, 2)
        b += L(60, sea + 14, W / 2 - 30, sea + 14, INK, 2.4, 'k')
        b += T(W / 2 - 4, sea + 22, '해구', 12, RED, w='800')
        b += T(W / 2 + 66, 32, '습곡 산맥' if kind == 'sub_oc' else '호상 열도', 12, RED, w='800')
        for k in range(5): b += C(W / 2 + 6 + k * 8, sea + 18 + k * 18, 3, '#d64545', 'none', 0)
    elif kind == 'collide':
        b += P(f'M4,{sea} L{W/2-20},{sea} L{W/2-6},{sea-40} L{W/2},{sea-52} L{W/2+6},{sea-40} L{W/2+20},{sea} L{W-4},{sea} L{W-4},{y2} L4,{y2} Z', '#666', 1.2, LAND)
        b += R(4, y2, W - 8, bot - y2, MANT, '#666', 1, 0)
        b += L(30, sea + 20, W / 2 - 24, sea + 20, INK, 2.4, 'k') + L(W - 30, sea + 20, W / 2 + 24, sea + 20, INK, 2.4, 'k')
        b += T(W / 2 + 50, 40 if title else 22, '습곡 산맥', 12.5, RED, w='800')
    elif kind == 'transform':
        b += R(20, 30, W - 40, H - 66, '#b9c4d6', '#666', 1.2, 0)
        b += P(f'M{W/2-50},30 L{W/2-50},{H/2} L{W/2+50},{H/2} L{W/2+50},{H-36}', RED, 3)
        b += L(W / 2 - 40, H / 2 - 22, W / 2 + 20, H / 2 - 22, INK, 2.4, 'k') + L(W / 2 + 40, H / 2 + 22, W / 2 - 20, H / 2 + 22, INK, 2.4, 'k')
        b += T(W / 2, H - 22, '변환 단층(위에서 본 모습)', 12, RED, w='800')
    if labels:
        for x, y, s in labels: b += tag(x, y, s, LBL, 13)
    return svg(W, H, b, W)


def platemap(W=560, H=300, marks=(), title=None):
    """세계 판 경계 모식 지도(대륙 윤곽 단순화 + 판 경계선)."""
    b = frame(W, H, SEA) + (cap(W, 14, title) if title else '')
    sx = lambda lon: 10 + (W - 20) * (lon + 180) / 360
    sy = lambda lat: 24 + (H - 40) * (80 - lat) / 140
    conts = [[(-165, 65), (-100, 72), (-60, 60), (-80, 30), (-97, 18), (-80, 8), (-118, 32), (-125, 48)],
             [(-80, 10), (-35, -5), (-40, -22), (-70, -55), (-75, -15)],
             [(-15, 35), (30, 32), (50, 12), (40, -15), (20, -35), (10, -5), (-17, 15)],
             [(-10, 36), (30, 70), (100, 75), (170, 66), (140, 45), (120, 22), (100, 5), (77, 8), (55, 25), (35, 30)],
             [(115, -20), (150, -12), (153, -28), (140, -38), (115, -33)],
             [(-180, -70), (180, -70), (180, -80), (-180, -80)]]
    for c in conts:
        b += P('M' + ' L'.join(f'{sx(a):.1f},{sy(o):.1f}' for a, o in c) + ' Z', '#9a8a6a', 1, LAND)
    lines = {'r': [[(-30, 70), (-20, 40), (-45, 20), (-15, -5), (-15, -50)], [(-105, -55), (-110, -20), (-100, 5), (-108, 20)], [(35, 15), (36, -5), (32, -15)], [(60, 12), (68, -30), (80, -50), (140, -60)]],
             't': [[(-125, 50), (-150, 58), (-180, 52)], [(180, 52), (150, 45), (142, 35), (145, 15), (128, 0), (100, -8), (120, -12)], [(-78, 5), (-72, -30), (-75, -50)], [(-105, 18), (-85, 12)], [(10, 40), (45, 35), (75, 30), (95, 25)]],
             'f': [[(-125, 40), (-115, 30)], [(-62, -55), (-30, -58)]]}
    st = {'r': (RED, ''), 't': ('#2f3f6a', '6 3'), 'f': ('#2e9d5b', '2 3')}
    for k, ls in lines.items():
        for ln in ls:
            d = 'M' + ' L'.join(f'{sx(a):.1f},{sy(o):.1f}' for a, o in ln)
            b += f"<path d='{d}' stroke='{st[k][0]}' stroke-width='3' fill='none' stroke-dasharray='{st[k][1]}'/>"
    yy = H - 12
    b += L(20, yy, 44, yy, RED, 3) + T(48, yy, '발산형', 11, INK, 'start', '700') + f"<line x1='110' y1='{yy}' x2='134' y2='{yy}' stroke='#2f3f6a' stroke-width='3' stroke-dasharray='6 3'/>" + T(138, yy, '수렴형', 11, INK, 'start', '700')
    b += f"<line x1='200' y1='{yy}' x2='224' y2='{yy}' stroke='#2e9d5b' stroke-width='3' stroke-dasharray='2 3'/>" + T(228, yy, '보존형', 11, INK, 'start', '700')
    for lon, lat, s in marks: b += tag(sx(lon), sy(lat), s, LBL, 13)
    return svg(W, H, b)


# ---------------- 역학 ----------------
def strobe(series, W=360, H=300, ground=True, grid=True, nx=8, ny=8, labels=True):
    """다중 섬광 사진(격자): series=[(이름, 색, [(x,y) 격자 좌표, y는 아래로 증가])]."""
    b = frame(W, H, '#fbfcff'); g = min((W - 40) / nx, (H - 40) / ny); ox, oy = 26, 18
    if grid:
        for i in range(nx + 1): b += L(ox + g * i, oy, ox + g * i, oy + g * ny, '#dde3ee', 1)
        for j in range(ny + 1): b += L(ox, oy + g * j, ox + g * nx, oy + g * j, '#dde3ee', 1)
    if ground: b += L(ox - 6, oy + g * ny, ox + g * nx + 6, oy + g * ny, INK, 3) + T(ox + g * nx, oy + g * ny + 12, '지면', 11, INK, 'end', '700')
    for si, (nm, c, pts) in enumerate(series):
        for k, (x, y) in enumerate(pts): b += C(ox + g * x, oy + g * y, 6.5, c, '#333', 1)
        if labels and nm: b += T(ox + g * pts[0][0] - 8 + si * 16, oy + g * pts[0][1] - 13, esc(nm), 13, c, w='800')
    return svg(W, H, b, W)


def block(forces=(), W=420, H=150, mass='2 kg', label=None, floor=True, v=None):
    """수평면 위 물체와 힘 화살표: forces=[('r'|'l', 크기 글, 길이 0~1)], v=속도 표시."""
    b = frame(W, H); cx, cy = W / 2, 80
    if floor: b += L(20, cy + 26, W - 20, cy + 26, INK, 2.5) + ''.join(L(30 + 18 * k, cy + 26, 20 + 18 * k, cy + 36, GRY, 1) for k in range((W - 40) // 18))
    b += R(cx - 36, cy - 26, 72, 52, '#f3e3c3', '#8a6d3b', 1.8, 4) + T(cx, cy, esc(mass), 14, '#5a4520', w='800')
    for d, s, ln in forces:
        lnp = 40 + 120 * ln
        if d == 'r': b += L(cx + 36, cy, cx + 36 + lnp, cy, RED, 3.5, 'r') + T(cx + 36 + lnp / 2, cy - 14, esc(s), 13, RED, w='800')
        elif d == 'l': b += L(cx - 36, cy, cx - 36 - lnp, cy, RED, 3.5, 'r') + T(cx - 36 - lnp / 2, cy - 14, esc(s), 13, RED, w='800')
    if v: b += L(cx - 30, cy - 40, cx + 30, cy - 40, BLU, 2.2, 'k') + T(cx, cy - 52, esc(v), 12.5, BLU, w='800')
    if label: b += T(W / 2, H - 10, esc(label), 12.5, NAVY, w='800')
    return svg(W, H, b)


def cars(items, W=560, H=150, dist=None):
    """일직선 도로 위 물체(자동차)들: items=[(x 0~1, 이름, 속도 글, 방향 'r'|'l')], dist=(x1,x2,글)."""
    b = frame(W, H); y = 86
    b += R(10, y + 18, W - 20, 24, '#d9dde4', 'none', 0, 0) + L(10, y + 30, W - 10, y + 30, '#fff', 2, dash='14 10')
    for x, nm, v, d in items:
        px = 30 + (W - 60) * x
        b += R(px - 26, y - 10, 52, 24, '#5b8def', '#244', 1.4, 7) + R(px - 14, y - 22, 28, 14, '#a9c6f6', '#244', 1.2, 4)
        b += C(px - 15, y + 15, 6, '#333', '#000', 0) + C(px + 15, y + 15, 6, '#333', '#000', 0) + T(px, y + 1, esc(nm), 12, '#fff', w='800')
        if v:
            dx = 34 if d == 'r' else -34
            b += L(px, y - 34, px + dx, y - 34, RED, 2.4, 'r') + T(px + dx / 2, y - 46, esc(v), 12, RED, w='800')
    if dist:
        x1, x2, s = dist; a1 = 30 + (W - 60) * x1; a2 = 30 + (W - 60) * x2
        b += L(a1, H - 14, a2, H - 14, INK, 1.4, 'k') + L(a2, H - 14, a1, H - 14, INK, 1.4, 'k') + T((a1 + a2) / 2, H - 24, esc(s), 12, INK, w='800')
    return svg(W, H, b)


def orbit(W=320, H=280, labels=('A', 'B', 'C')):
    """뉴턴의 사고 실험: 높은 산에서 수평 발사 → A·B 땅에 떨어짐, C 원 궤도."""
    b = frame(W, H, '#0f1b33'); cx, cy, r = W / 2, H / 2 + 20, 78
    b += C(cx, cy, r, '#3a6bd1', '#9db5ff', 1.5) + P(f'M{cx-8},{cy-r} L{cx},{cy-r-22} L{cx+8},{cy-r}', '#fff', 1.4, '#8a6d3b')
    top = (cx, cy - r - 22)
    b += P(f'M{top[0]},{top[1]} Q{cx+38},{top[1]-2} {cx+44},{cy-r+18}', '#ffd23a', 2.2, 'none', 'k') + T(cx + 54, cy - r + 6, labels[0], 13, '#ffd23a', 'start', '800')
    b += P(f'M{top[0]},{top[1]} Q{cx+90},{top[1]+8} {cx+r-4},{cy-20}', '#ff9a6a', 2.2, 'none', 'k') + T(cx + r + 6, cy - 34, labels[1], 13, '#ff9a6a', 'start', '800')
    b += C(cx, cy, r + 22, 'none', '#9dffb0', 2) + T(cx - r - 34, cy, labels[2], 13, '#9dffb0', w='800')
    return svg(W, H, b, W)


def ft_graph(curves, W=420, H=240, xmax=None, ymax=None, labels=True, xlabel='시간', ylabel='힘'):
    """힘-시간 곡선(충돌): curves=[(이름, 색, 시작, 폭, 높이)] 종 모양."""
    ser = []; areas = []
    for nm, c, t0, w, h in curves:
        pts = curve(lambda t: h * math.exp(-((t - t0 - w / 2) / (w / 4)) ** 2), t0, t0 + w, 50)
        ser.append((nm if labels else '', c, pts)); areas.append((c, pts))
    xm = xmax or max(t0 + w for _, _, t0, w, _ in curves) * 1.1
    ym = ymax or max(h for *_, h in curves) * 1.2
    return graph(ser, (0, xm), (0, ym), xlabel, ylabel, W, H, areas=areas, labpos='max')


# ---------------- 세포 ----------------
def cell(kind='animal', W=300, H=230, marks=None, named=False):
    """동물·식물 세포 모식도. marks={'핵':'A',...} 이면 해당 위치에 A 표시, named=True면 이름 표시."""
    b = frame(W, H); cx, cy = W / 2, H / 2 - 4
    if kind == 'plant':
        b += R(cx - 118, cy - 88, 236, 176, '#dff3d8', '#2e9d5b', 5, 18) + R(cx - 110, cy - 80, 220, 160, '#f4fbf1', '#7a9', 1.6, 14)
        b += R(cx - 20, cy - 50, 100, 90, '#d6ecff', '#6a9ad1', 1.5, 30)
        pos = {'세포벽': (cx + 40, cy - 88), '세포막': (cx - 110, cy + 40), '핵': (cx - 62, cy - 30), '엽록체': (cx - 70, cy + 44), '미토콘드리아': (cx + 86, cy + 62), '액포': (cx + 30, cy - 5), '리보솜': (cx - 30, cy + 60), '소포체': (cx - 30, cy - 62)}
        for (x, y) in ((cx - 70, cy + 44), (cx + 96, cy - 60), (cx - 92, cy - 64)):
            b += f"<ellipse cx='{x}' cy='{y}' rx='16' ry='9' fill='#7ccf6a' stroke='#2e7d32' stroke-width='1.2'/>"
    else:
        b += f"<ellipse cx='{cx}' cy='{cy}' rx='126' ry='92' fill='#fff4ec' stroke='#d08a5a' stroke-width='2'/>"
        pos = {'세포막': (cx - 124, cy + 6), '핵': (cx - 20, cy - 8), '미토콘드리아': (cx + 70, cy + 44), '리보솜': (cx + 40, cy - 52), '소포체': (cx - 70, cy - 46), '골지체': (cx + 82, cy - 14)}
    # 공통 소기관
    hx, hy = pos['핵']
    b += C(hx, hy, 30, '#e7d9ff', '#7a3fd1', 1.8) + C(hx + 6, hy + 4, 9, '#b79bf0', 'none', 0)
    mx, my = pos['미토콘드리아']
    b += f"<ellipse cx='{mx}' cy='{my}' rx='20' ry='10' fill='#ffb48a' stroke='#c0582a' stroke-width='1.4'/>" + P(f'M{mx-14},{my} q4,-7 8,0 t8,0 t8,0', '#c0582a', 1)
    ex, ey = pos['소포체']
    for k in range(3): b += P(f'M{ex-24},{ey+k*7} q8,-6 16,0 t16,0 t16,0', '#5b8def', 1.6)
    rx_, ry_ = pos['리보솜']
    for k in range(6): b += C(rx_ + (k % 3) * 8, ry_ + (k // 3) * 7, 2.2, '#333', 'none', 0)
    if '골지체' in pos:
        gx, gy = pos['골지체']
        for k in range(4): b += P(f'M{gx-16+k*2},{gy-12+k*7} q16,-8 32,0', '#f0a83a', 2.4)
    for nm, (x, y) in pos.items():
        if marks and nm in marks: b += tag(x, y, marks[nm], LBL, 13)
        elif named: b += T(x, y + (0 if nm in ('액포',) else 0), nm, 11, NAVY, w='800').replace("dominant-baseline='middle'", "dominant-baseline='middle' paint-order='stroke' stroke='#fff' stroke-width='3'")
    b += T(W / 2, H - 10, '식물 세포' if kind == 'plant' else '동물 세포', 12, INK, w='800') if not marks else ''
    return svg(W, H, b, W)


def membrane(W=420, H=210, marks=(), named=True, arrows=()):
    """세포막: 인지질 2중층 + 막단백질(통로). arrows=[(x위치, 'down'|'up', 글, 통과 'lipid'|'protein')]."""
    b = frame(W, H); y1, y2 = 70, 130
    for x in range(26, W - 20, 16):
        if W / 2 - 30 < x < W / 2 + 30 or W * 0.78 - 18 < x < W * 0.78 + 18: continue
        b += C(x, y1, 6, '#ffb48a', '#c0582a', 1) + L(x - 2, y1 + 6, x - 2, y1 + 26, '#c0582a', 1.3) + L(x + 2, y1 + 6, x + 2, y1 + 26, '#c0582a', 1.3)
        b += C(x, y2, 6, '#ffb48a', '#c0582a', 1) + L(x - 2, y2 - 6, x - 2, y2 - 26, '#c0582a', 1.3) + L(x + 2, y2 - 6, x + 2, y2 - 26, '#c0582a', 1.3)
    b += R(W / 2 - 28, y1 - 16, 22, 92, '#8fb7f2', '#2f6fd1', 1.4, 9) + R(W / 2 + 6, y1 - 16, 22, 92, '#8fb7f2', '#2f6fd1', 1.4, 9)
    b += f"<ellipse cx='{W*0.78}' cy='{(y1+y2)/2}' rx='18' ry='44' fill='#9fd58f' stroke='#2e7d32' stroke-width='1.4'/>"
    b += T(14, 26, '세포 밖', 12, INK, 'start', '700') + T(14, H - 16, '세포 안', 12, INK, 'start', '700')
    if named:
        b += T(70, y1 - 22, '인지질 2중층', 12, '#c0582a', w='800') + T(W / 2, y1 - 26, '막단백질(통로)', 12, BLU, w='800') + T(W * 0.78, y1 - 36, '막단백질', 12, '#2e7d32', w='800')
        b += T(W - 14, H - 16, '머리: 친수성 / 꼬리: 소수성', 11, '#c0582a', 'end', '700')
    for x, y, s in marks: b += tag(x, y, s, LBL, 13)
    for x, d, s, via in arrows:
        xx = W / 2 if via == 'protein' else x
        if d == 'down': b += L(xx, 20, xx, H - 30, RED, 2.4, 'r')
        else: b += L(xx, H - 30, xx, 20, RED, 2.4, 'r')
        b += T(xx + 8, 26, esc(s), 12, RED, 'start', '800')
    return svg(W, H, b)


def rbc(states, W=560, H=150):
    """적혈구/식물 세포가 용액에서 변하는 모습: states=[(모양 'normal'|'shrink'|'swell'|'burst'|'plasmo'|'turgid', 라벨)]."""
    n = len(states); cw = W / n; b = frame(W, H)
    for i, (st, lab) in enumerate(states):
        cx, cy = cw * i + cw / 2, 64
        if st == 'normal': b += f"<ellipse cx='{cx}' cy='{cy}' rx='38' ry='30' fill='#f27a7a' stroke='#a33' stroke-width='1.6'/><ellipse cx='{cx}' cy='{cy}' rx='16' ry='11' fill='#e05a5a'/>"
        elif st == 'shrink': b += P(f'M{cx-30},{cy} l8,-14 l8,8 l8,-16 l8,12 l8,-8 l8,18 l-6,14 l-10,-4 l-8,12 l-10,-10 l-8,8 l-6,-14 Z', '#a33', 1.6, '#e06060')
        elif st == 'swell': b += C(cx, cy, 40, '#f59a9a', '#a33', 1.6)
        elif st == 'burst':
            for k in range(8):
                a = k * math.pi / 4; b += P(f'M{cx+20*math.cos(a):.1f},{cy+20*math.sin(a):.1f} l{12*math.cos(a+0.4):.1f},{12*math.sin(a+0.4):.1f}', '#a33', 2)
            b += T(cx, cy, '터짐(용혈)', 11, '#a33', w='800')
        elif st in ('plasmo', 'turgid', 'plant'):
            b += R(cx - 42, cy - 34, 84, 68, '#e7f6e2', '#2e9d5b', 4, 4)
            if st == 'plasmo': b += f"<ellipse cx='{cx}' cy='{cy}' rx='24' ry='18' fill='#9fd58f' stroke='#2e7d32' stroke-width='1.4'/>"
            else: b += R(cx - 38, cy - 30, 76, 60, '#9fd58f', '#2e7d32', 1.4, 3) if st == 'turgid' else R(cx - 37, cy - 29, 74, 58, '#bfe3b2', '#2e7d32', 1.4, 3)
        b += T(cx, H - 16, esc(lab), 12.5, NAVY, w='800')
    return svg(W, H, b)


def utube(W=300, H=230, left='물', right='설탕물', after=False):
    """U자관 삼투 실험(가운데 반투과성 막)."""
    b = frame(W, H); cx = W / 2; lw = 34
    hl, hr = (70, 70) if not after else (100, 46)
    b += P(f'M{cx-70},{40} L{cx-70},{170} Q{cx-70},{200} {cx-40},{200} L{cx+40},{200} Q{cx+70},{200} {cx+70},{170} L{cx+70},40', INK, 2)
    b += P(f'M{cx-36},{40} L{cx-36},{160} Q{cx-36},{166} {cx-30},{166} L{cx+30},{166} Q{cx+36},{166} {cx+36},{160} L{cx+36},40', INK, 2)
    b += P(f'M{cx-69},{hl} L{cx-37},{hl} L{cx-37},{161} Q{cx-36},{167} {cx-30},{167} L{cx},{167} L{cx},{199} L{cx-40},{199} Q{cx-69},{199} {cx-69},{170} Z', 'none', 0, '#cfe6fb')
    b += P(f'M{cx+69},{hr} L{cx+37},{hr} L{cx+37},{161} Q{cx+36},{167} {cx+30},{167} L{cx},{167} L{cx},{199} L{cx+40},{199} Q{cx+69},{199} {cx+69},{170} Z', 'none', 0, '#f6d9b0')
    b += L(cx, 166, cx, 200, RED, 3, dash='3 2') + T(cx, 214, '반투과성 막', 11.5, RED, w='800')
    b += T(cx - 53, 30, esc(left), 12, NAVY, w='800') + T(cx + 53, 30, esc(right), 12, NAVY, w='800')
    return svg(W, H, b, W)


def energy(W=420, H=250, ea=(6, 3.5), react=3, prod=1, labels=True, kind='exo'):
    """반응 경로-에너지 그래프: 효소 없을 때(실선)·있을 때(점선) 활성화 에너지."""
    r, p = (react, prod) if kind == 'exo' else (prod, react)
    def path(h):
        return [(0, r), (2, r)] + curve(lambda t: r + (h) * math.sin(math.pi * (t - 2) / 4) ** 2 if t < 4 else p + (r + h - p) * math.sin(math.pi * (t - 2) / 4) ** 2, 2, 6, 40) + [(8, p)]
    s = [('효소 없음' if labels else '', RED, path(ea[0])), ('효소 있음' if labels else '', BLU, path(ea[1]), 'dash')]
    g = graph(s, (0, 8.5), (0, 10.5), '반응 경로', '에너지', W, H, hl=[r, p], labpos='max')
    return g


def tubes(items, W=560, H=210):
    """시험관 실험: items=[(라벨, 내용 글, 거품 0~3, 액 색)]."""
    n = len(items); cw = W / n; b = frame(W, H)
    for i, (lab, txt, bub, col) in enumerate(items):
        cx = cw * i + cw / 2
        b += P(f'M{cx-16},30 L{cx-16},140 Q{cx-16},158 {cx},158 Q{cx+16},158 {cx+16},140 L{cx+16},30', INK, 2)
        b += P(f'M{cx-15},90 L{cx-15},140 Q{cx-15},157 {cx},157 Q{cx+15},157 {cx+15},140 L{cx+15},90 Z', 'none', 0, col or '#cfe6fb')
        for k in range(int(bub * 6)): b += C(cx - 9 + (k * 7) % 18, 84 - (k * 9) % 46, 3 + k % 3, '#fff', '#7a9bc6', 1)
        b += T(cx, 18, esc(lab), 13, NAVY, w='800')
        for k, l in enumerate(wrap(txt, cw - 10, 11.5)[:3]): b += T(cx, 176 + k * 14, esc(l), 11.5, INK, w='600')
    return svg(W, H, b)


def lockkey(W=520, H=170, names=('효소', '기질', '효소·기질 복합체', '생성물')):
    """효소 작용(자물쇠-열쇠): 효소 + 기질 → 복합체 → 효소 + 생성물."""
    b = frame(W, H); y = 80
    def enz(x):
        return P(f'M{x-40},{y-26} L{x+40},{y-26} L{x+40},{y+30} L{x-40},{y+30} L{x-40},{y-26} M{x-14},{y-26} L{x-14},{y-6} L{x+14},{y-6} L{x+14},{y-26}', '#b8536b', 2, '#f6b5c5')
    b += enz(70) + P(f'M{70-12},{y-60} L{70+12},{y-60} L{70+12},{y-40} L{70-12},{y-40} Z', '#2f6fd1', 1.6, '#8fb7f2')
    b += L(120, y, 160, y, INK, 2, 'k')
    b += enz(220) + R(220 - 12, y - 26, 24, 20, '#8fb7f2', '#2f6fd1', 1.6, 0)
    b += L(270, y, 310, y, INK, 2, 'k')
    b += enz(370) + R(430, y - 60, 14, 20, '#8fb7f2', '#2f6fd1', 1.4, 0) + R(452, y - 50, 14, 20, '#8fb7f2', '#2f6fd1', 1.4, 0)
    for x, s in ((70, names[0] + ' + ' + names[1]), (220, names[2]), (400, names[0] + ' + ' + names[3])): b += T(x, H - 20, esc(s), 12, NAVY, w='800')
    return svg(W, H, b)


def cylinder_pair(*a, **k):
    return cylinder(*a, **k)
