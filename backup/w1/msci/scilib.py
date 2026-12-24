# 중등 과학(2022 개정) 문제·요점정리용 그림 모음
# socfig(ethfig+htmlfig) 위에 과학 그림(그래프·비커·온도계·입자 모형·세포 등)을 더한다.
# 폰 폭 360px에서 글씨가 14px 이상 되도록 viewBox 폭은 400~480, 글씨 15~17.
import os, sys, math
_B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _B + '/../soc'); sys.path.insert(0, _B + '/../eth')
from socfig import *

WATER = '#cfe6fb'; WATERS = '#6aa6dc'; GLASS = '#5b6b82'; FIRE = '#f08a24'; LEAF = '#7cc36b'
PINK = '#f7c6c0'; SAND = '#e9d29b'; ROCK = '#b9a58a'; PURP = '#8a5cc8'
CL = [BLU, RED, GRN, PURP, '#c47f00']


def S(W, H, body):
    """과학 그림용 svg (글씨 크게)"""
    return svg(W, H, body)


def TT(x, y, s, size=16, c=INK, a='middle', w='700'):
    return T(x, y, esc(str(s)), size, c, a, w)


def tag(x, y, s, c=NAVY, size=16, fill='#fff'):
    """동그라미 안 기호 (A, B, (가) …)"""
    r = 13 if len(str(s)) <= 1 else 17
    return C(x, y, r, fill, c, 1.8) + T(x, y + 1, esc(str(s)), size - 1, c, w='800')


def lab(x1, y1, x2, y2, s, a='start', size=15, c=INK):
    """지시선 + 이름표"""
    dx = 4 if a == 'start' else -4
    return L(x1, y1, x2, y2, '#555', 1.3) + T(x2 + dx, y2, esc(str(s)), size, c, a, '700')


def arrow(x1, y1, x2, y2, c=INK, sw=2.4):
    return L(x1, y1, x2, y2, c, sw, 'r' if c == RED else 'k')


# ---------- 그래프 ----------
def lgraph(series, xlab='시간(분)', ylab='온도(℃)', xmax=10, ymax=100, xt=None, yt=None, W=440, H=300,
           ymin=0, xmin=0, names=None, marks=(), hlines=(), vlines=(), ytl=None, xtl=None, dots=False, legend=True, colors=None, area=None):
    """꺾은선 그래프. series=[[(x,y),...], ...] names=['A','B'] → 선 끝에 이름.
    marks=[(x,y,'글')] 점과 글, hlines=[(y,'글')] 점선, vlines=[(x,'글')] 점선"""
    l, r, t, b = 62, 22, 18, 50
    pw, ph = W - l - r, H - t - b
    X = lambda x: l + (x - xmin) / (xmax - xmin) * pw
    Y = lambda y: t + ph - (y - ymin) / (ymax - ymin) * ph
    o = R(l, t, pw, ph, '#fff', '#c5cdd9', 1, 0)
    xt = xt if xt is not None else [xmin + (xmax - xmin) * i / 5 for i in range(6)]
    yt = yt if yt is not None else [ymin + (ymax - ymin) * i / 5 for i in range(6)]
    for i, v in enumerate(yt):
        o += L(l, Y(v), l + pw, Y(v), '#e3e8ef', 1) + T(l - 7, Y(v), esc(ytl[i] if ytl else _n(v)), 14, '#333', 'end', '600')
    for i, v in enumerate(xt):
        o += L(X(v), t, X(v), t + ph, '#e3e8ef', 1) + T(X(v), t + ph + 15, esc(xtl[i] if xtl else _n(v)), 14, '#333', w='600')
    o += L(l, t + ph, l + pw + 4, t + ph, INK, 2) + L(l, t + ph, l, t - 4, INK, 2)
    o += T(l + pw / 2, H - 9, esc(xlab), 15, INK, w='700')
    o += f"<text x='16' y='{t + ph / 2:.1f}' font-size='15' fill='{INK}' text-anchor='middle' font-weight='700' transform='rotate(-90 16 {t + ph / 2:.1f})'>{esc(ylab)}</text>"
    if area:
        pts = area
        o += f"<polygon points='{' '.join(f'{X(x):.1f},{Y(y):.1f}' for x, y in pts)}' fill='#dbe8fb' stroke='none'/>"
    for y, s in hlines:
        o += L(l, Y(y), l + pw, Y(y), GRY, 1.4, dash='5 4') + (T(l + pw - 4, Y(y) - 10, esc(s), 14, '#555', 'end', '700') if s else '')
    for x, s in vlines:
        o += L(X(x), t, X(x), t + ph, GRY, 1.4, dash='5 4') + (T(X(x), t - 6, esc(s), 14, '#555', w='700') if s else '')
    colors = colors or CL; _used = []
    for i, sr in enumerate(series):
        c = colors[i % len(colors)]
        o += f"<polyline points='{' '.join(f'{X(x):.1f},{Y(y):.1f}' for x, y in sr)}' fill='none' stroke='{c}' stroke-width='3' stroke-linejoin='round' stroke-linecap='round'/>"
        if dots:
            o += ''.join(C(X(x), Y(y), 3.5, c, c, 1) for x, y in sr)
        if names and legend:
            x, y = sr[-1]; yy = Y(y) - 12
            for py in _used:
                if abs(py - yy) < 17: yy = py + 18 if yy >= py else py - 18
            _used.append(yy)
            o += T(min(X(x) + 6, W - 4), yy, esc(names[i]), 15, c, 'end' if X(x) > W - 40 else 'start', '800')
    for m in marks:
        x, y, s = m[:3]
        o += C(X(x), Y(y), 5, '#fff', RED, 2.2) + T(X(x) + 8, Y(y) - 13, esc(s), 15, RED, 'start', '800')
    return svg(W, H, o)


def _n(v):
    return str(int(v)) if abs(v - round(v)) < 1e-9 else f'{v:g}'


def bargraph(cats, vals, ylab='', ymax=None, W=440, H=280, colors=None, unit=''):
    l, r, t, b = 56, 16, 22, 46
    pw, ph = W - l - r, H - t - b; ymax = ymax or max(vals) * 1.2
    o = L(l, t + ph, l + pw, t + ph, INK, 2) + L(l, t + ph, l, t - 4, INK, 2)
    for i in range(6):
        v = ymax * i / 5; y = t + ph - ph * i / 5
        o += L(l, y, l + pw, y, '#e3e8ef', 1) + T(l - 7, y, _n(round(v, 2)), 14, '#333', 'end', '600')
    n = len(cats); bw = pw / n * 0.55
    for i, (c, v) in enumerate(zip(cats, vals)):
        x = l + pw / n * (i + 0.5); h = v / ymax * ph
        o += R(x - bw / 2, t + ph - h, bw, h, (colors or CL)[i % 5], 'none', 0, 2)
        o += T(x, t + ph - h - 11, f'{_n(v)}{unit}', 14, INK, w='700') + T(x, t + ph + 16, esc(c), 15, INK, w='700')
    if ylab:
        o += f"<text x='15' y='{t + ph / 2:.1f}' font-size='15' fill='{INK}' text-anchor='middle' font-weight='700' transform='rotate(-90 15 {t + ph / 2:.1f})'>{esc(ylab)}</text>"
    return svg(W, H, o)


# ---------- 실험 기구 ----------
def beaker(x, y, w=90, h=110, lv=0.6, liq=WATER, label=None, stroke=GLASS):
    """(x,y)=왼쪽 위. lv=물 높이 비율"""
    o = ''
    if lv > 0:
        o += R(x + 2, y + h * (1 - lv), w - 4, h * lv - 2, liq, 'none', 0, 3)
    o += P(f'M{x - 6},{y} L{x},{y + 6} L{x},{y + h - 6} Q{x},{y + h} {x + 6},{y + h} L{x + w - 6},{y + h} Q{x + w},{y + h} {x + w},{y + h - 6} L{x + w},{y}', stroke, 2.4)
    if label:
        o += T(x + w / 2, y + h + 18, esc(label), 15, INK, w='700')
    return o


def tube(x, y, w=30, h=120, lv=0.5, liq=WATER, label=None):
    o = ''
    if lv > 0:
        yy = y + h * (1 - lv)
        o += P(f'M{x + 2},{yy} L{x + 2},{y + h - w / 2} A{w / 2 - 2},{w / 2 - 2} 0 0 0 {x + w - 2},{y + h - w / 2} L{x + w - 2},{yy} Z', 'none', 0, liq)
    o += P(f'M{x},{y} L{x},{y + h - w / 2} A{w / 2},{w / 2} 0 0 0 {x + w},{y + h - w / 2} L{x + w},{y}', GLASS, 2.2)
    if label:
        o += T(x + w / 2, y + h + 16, esc(label), 15, INK, w='700')
    return o


def flask(x, y, w=110, h=130, lv=0.35, liq=WATER):
    """삼각 플라스크 (x,y)=입구 왼쪽"""
    nw = w * 0.28; cx = x + nw / 2
    bx0 = cx - w / 2; bx1 = cx + w / 2; ny = y + h * 0.3
    o = ''
    if lv > 0:
        ly = y + h - h * 0.7 * lv
        f = (ly - ny) / (y + h - ny)
        o += P(f'M{cx - nw / 2 - (w / 2 - nw / 2) * f},{ly} L{bx0 + 3},{y + h - 2} L{bx1 - 3},{y + h - 2} L{cx + nw / 2 + (w / 2 - nw / 2) * f},{ly} Z', 'none', 0, liq)
    o += P(f'M{cx - nw / 2},{y} L{cx - nw / 2},{ny} L{bx0},{y + h} L{bx1},{y + h} L{cx + nw / 2},{ny} L{cx + nw / 2},{y}', GLASS, 2.4)
    return o


def thermo(x, y, h=130, lv=0.5, label=None, c=RED):
    """온도계 (x,y)=맨 위 가운데"""
    o = R(x - 6, y, 12, h, '#fff', GLASS, 1.6, 6) + C(x, y + h + 6, 10, c, GLASS, 1.6)
    o += R(x - 2.5, y + h - (h - 8) * lv, 5, (h - 8) * lv + 6, c, 'none', 0, 2)
    for i in range(1, 6):
        o += L(x + 6, y + h * i / 6, x + 11, y + h * i / 6, GLASS, 1)
    if label:
        o += T(x, y - 12, esc(label), 15, INK, w='700')
    return o


def burner(x, y, s=1.0):
    """알코올램프 (x,y)=불꽃 끝"""
    o = P(f'M{x},{y} Q{x + 10 * s},{y + 16 * s} {x + 6 * s},{y + 28 * s} Q{x},{y + 34 * s} {x - 6 * s},{y + 28 * s} Q{x - 10 * s},{y + 16 * s} {x},{y}', '#e06a10', 1.5, FIRE)
    o += R(x - 3 * s, y + 30 * s, 6 * s, 10 * s, '#ddd', GLASS, 1.4, 1)
    o += P(f'M{x - 26 * s},{y + 72 * s} Q{x - 30 * s},{y + 44 * s} {x - 10 * s},{y + 40 * s} L{x + 10 * s},{y + 40 * s} Q{x + 30 * s},{y + 44 * s} {x + 26 * s},{y + 72 * s} Z', GLASS, 2, '#eaf3fb')
    return o


def stand(x, y, h=200):
    return R(x - 40, y + h, 110, 10, '#ccc', GLASS, 1.6, 2) + L(x, y, x, y + h, GLASS, 4)


# ---------- 입자 모형 ----------
def pbox(x, y, w=110, h=110, kind='solid', n=None, c=BLU, frame=True, r=8, seed=1, label=None, move=False):
    """kind: solid(규칙 배열), liquid(가까이·불규칙), gas(멀리·드문드문)"""
    import random
    rnd = random.Random(seed)
    o = R(x, y, w, h, '#fff', GLASS, 2, 4) if frame else ''
    pts = []
    if kind == 'solid':
        cols = int((w - 6) // (2 * r + 2)); rows = int((h - 6) // (2 * r + 2))
        for i in range(rows):
            for j in range(cols):
                pts.append((x + 4 + r + j * (2 * r + 2) + ((w - 8) - cols * (2 * r + 2)) / 2 + 1, y + h - 4 - r - i * (2 * r + 2)))
    elif kind == 'liquid':
        n = n or int(w * h / ((2 * r + 3) ** 2) * 0.62)
        tries = 0
        while len(pts) < n and tries < 4000:
            tries += 1
            px = x + r + 3 + rnd.random() * (w - 2 * r - 6); py = y + h * 0.3 + r + rnd.random() * (h * 0.7 - 2 * r - 4)
            if all((px - a) ** 2 + (py - b) ** 2 >= (2 * r + 1) ** 2 for a, b in pts):
                pts.append((px, py))
    else:
        n = n or 7
        tries = 0
        while len(pts) < n and tries < 4000:
            tries += 1
            px = x + r + 4 + rnd.random() * (w - 2 * r - 8); py = y + r + 4 + rnd.random() * (h - 2 * r - 8)
            if all((px - a) ** 2 + (py - b) ** 2 >= (5 * r) ** 2 for a, b in pts):
                pts.append((px, py))
    for px, py in pts:
        o += C(px, py, r, c, '#1d3f7a' if c == BLU else INK, 1.2)
        if move and kind == 'gas':
            a = rnd.random() * 6.28
            o += L(px + math.cos(a) * (r + 2), py + math.sin(a) * (r + 2), px + math.cos(a) * (r + 16), py + math.sin(a) * (r + 16), INK, 1.6, 'k')
    if label:
        o += T(x + w / 2, y + h + 18, esc(label), 15, INK, w='700')
    return o


def states3(labels=('고체', '액체', '기체'), W=460, tags=None):
    o = ''
    for i, k in enumerate(['solid', 'liquid', 'gas']):
        x = 18 + i * 150
        o += pbox(x, 20, 120, 110, k, seed=i + 3, label=(tags[i] if tags else labels[i]), move=True)
    return svg(W, 160, o)


def cycle6(names=('융해', '응고', '기화', '액화', '승화(고→기)', '승화(기→고)'), W=460, hide=(), mono=False):
    """상태 변화 삼각형: 고체(아래 왼쪽)·액체(아래 오른쪽)·기체(위). names 순서: 고→액, 액→고, 액→기, 기→액, 고→기, 기→고"""
    H = 300
    G_ = (W / 2, 46); So = (80, 250); Li = (W - 80, 250)
    o = ''
    for (x, y), s, f in ((G_, '기체', '#eef6ff'), (So, '고체', '#f3efe6'), (Li, '액체', '#e8f4ff')):
        o += C(x, y, 34, f, NAVY, 2) + T(x, y + 1, s, 17, NAVY, w='800')
    def arr(a, b, off, s, i):
        ax, ay = a; bx_, by = b
        dx, dy = bx_ - ax, by - ay; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d; nx, ny = -uy * off, ux * off
        x1, y1 = ax + ux * 42 + nx, ay + uy * 42 + ny; x2, y2 = bx_ - ux * 42 + nx, by - uy * 42 + ny
        mx, my = (x1 + x2) / 2 + nx * 1.9, (y1 + y2) / 2 + ny * 1.9
        lbl = '?' if i in hide else s
        return L(x1, y1, x2, y2, INK if mono else (RED if i % 2 == 0 else BLU), 2.4, 'k' if mono else ('r' if i % 2 == 0 else 'k')) + T(mx, my, esc(lbl), 15, INK, w='800')
    o += arr(So, Li, 12, names[0], 0) + arr(Li, So, 12, names[1], 1)
    o += arr(Li, G_, 12, names[2], 2) + arr(G_, Li, 12, names[3], 3)
    o += arr(So, G_, -12, names[4], 4) + arr(G_, So, -12, names[5], 5)
    return svg(W, H, o)


# ---------- 공통 그림 도우미 ----------
def legend_note(s):
    return f'<div style="font-size:14px;color:#555;text-align:center;margin-top:2px">{esc(s)}</div>'


def two(a, b, la='(가)', lb='(나)', mw=170):
    """그림 두 개 나란히(HTML)"""
    cell = lambda s, l: f'<div style="flex:1;min-width:{mw}px;text-align:center"><div style="font-weight:800;color:{NAVY}">{l}</div>{s}</div>'
    return f'<div style="display:flex;gap:6px;flex-wrap:wrap;align-items:flex-end">{cell(a, la)}{cell(b, lb)}</div>'


def row(items, labs=None, mw=280):
    cell = lambda s, l: f'<div style="flex:1;min-width:{mw}px;text-align:center">' + (f'<div style="font-weight:800;color:{NAVY}">{l}</div>' if l else '') + f'{s}</div>'
    return '<div style="display:flex;gap:6px;flex-wrap:wrap;align-items:flex-end">' + ''.join(cell(s, (labs[i] if labs else '')) for i, s in enumerate(items)) + '</div>'


# ---------- 세포 ----------
def _lbl(o, pos, tags, names):
    for k, (x1, y1, x2, y2) in pos.items():
        if tags is not None and k not in tags: continue
        s = k if names or tags is None else tags.get(k)
        if not s: continue
        a = 'end' if x2 < x1 else 'start'
        o += L(x1, y1, x2, y2, '#555', 1.3)
        short = len(s) <= 3 and (s[0].isascii() or s.startswith('('))
        o += tag(x2 + (-14 if a == 'end' else 14), y2, s) if short else T(x2 + (-4 if a == 'end' else 4), y2, esc(s), 15, INK, a, '800')
    return o


def cell(kind='plant', tags=None, W=460, names=False):
    """동물 세포(kind='animal') / 식물 세포('plant'). tags={'핵':'A',…} 기호 붙이기, names=True 또는 tags=None이면 이름"""
    o = ''
    if kind == 'plant':
        o += R(120, 20, 210, 190, '#e9f5dc', '#5a8f3c', 6, 18)
        o += R(130, 30, 190, 170, '#f4fbec', '#7fb05f', 2, 14)
        o += f"<ellipse cx='250' cy='120' rx='55' ry='55' fill='#e3f1fb' stroke='#7aa7cc' stroke-width='1.8'/>"
        o += C(170, 75, 24, '#c9b6e8', PURP, 2) + C(170, 75, 8, '#7a5cb8', PURP, 1)
        for x, y in ((160, 160), (200, 185), (295, 45), (300, 185)):
            o += f"<ellipse cx='{x}' cy='{y}' rx='14' ry='8' fill='{LEAF}' stroke='#3b7a2a' stroke-width='1.5'/>"
        for x, y in ((235, 45), (150, 120)):
            o += f"<ellipse cx='{x}' cy='{y}' rx='10' ry='6' fill='#f6b08e' stroke='#c2643a' stroke-width='1.4'/>"
        pos = {'핵': (170, 75, 95, 40), '세포벽': (120, 110, 95, 110), '세포막': (131, 175, 95, 190), '액포': (260, 120, 345, 115),
               '엽록체': (295, 45, 345, 35), '미토콘드리아': (235, 45, 345, 75), '세포질': (290, 160, 345, 160)}
        H = 230
    else:
        o += f"<ellipse cx='230' cy='115' rx='115' ry='88' fill='#fdeee8' stroke='#c98a7a' stroke-width='2.4'/>"
        o += C(215, 110, 28, '#c9b6e8', PURP, 2) + C(215, 110, 9, '#7a5cb8', PURP, 1)
        for x, y in ((285, 75), (170, 165), (290, 160)):
            o += f"<ellipse cx='{x}' cy='{y}' rx='12' ry='7' fill='#f6b08e' stroke='#c2643a' stroke-width='1.4'/>"
        pos = {'핵': (200, 100, 95, 60), '세포막': (130, 160, 95, 180), '미토콘드리아': (285, 75, 345, 40), '세포질': (310, 120, 360, 120)}
        H = 215
    return svg(W, H, _lbl(o, pos, tags, names))


def scope(tags=None, W=440, names=False):
    """광학 현미경: 접안렌즈·대물렌즈·재물대·조동 나사·미동 나사·조명"""
    o = R(190, 20, 30, 60, '#ddd', GLASS, 2, 4) + P('M205,80 L220,150', GLASS, 16) + R(170, 150, 110, 14, '#bbb', GLASS, 2, 3)
    o += R(198, 120, 18, 30, '#999', GLASS, 1.5, 3) + P('M250,40 Q320,80 300,200 L300,240', GLASS, 14) + R(150, 240, 190, 18, '#aaa', GLASS, 2, 4)
    o += C(302, 140, 14, '#ccc', GLASS, 2) + C(302, 180, 9, '#ccc', GLASS, 2) + C(220, 205, 12, '#ffe58a', '#c9a227', 2)
    pos = {'접안렌즈': (205, 30, 110, 25), '대물렌즈': (207, 140, 110, 120), '재물대': (180, 157, 110, 165), '조동 나사': (310, 140, 340, 120),
           '미동 나사': (308, 182, 340, 185), '조명': (220, 205, 110, 210)}
    return svg(W, 270, _lbl(o, pos, tags, names))


def chain(items, W=460, color=NAVY, hide=()):
    """구성 단계 같은 가로 흐름(그림 아님, 짧은 글자 상자)"""
    n = len(items); bw = (W - 20 - (n - 1) * 18) / n
    o = ''
    for i, s in enumerate(items):
        x = 10 + i * (bw + 18)
        o += R(x, 14, bw, 44, '#eef2fa' if i not in hide else '#fff', color, 1.8, 8) + T(x + bw / 2, 37, '?' if i in hide else esc(s), 15 if len(s) <= 4 else 13.5, color, w='800')
        if i < n - 1: o += L(x + bw + 2, 36, x + bw + 15, 36, INK, 2, 'k')
    return svg(W, 72, o)


# ---------- 열 ----------
def rod_wax(n=5, heated='left', W=440, lab='금속 막대'):
    """전도: 막대에 촛농(성냥) 붙이고 한쪽 가열"""
    o = R(40, 70, 340, 18, '#c9ced6', GLASS, 2, 4) + T(210, 60, lab, 15, INK, w='700')
    for i in range(n):
        x = 90 + i * 60
        o += R(x - 4, 88, 8, 34, '#f5e6b8', '#b39a4a', 1.4, 2) + T(x, 138, 'ABCDEFG'[i], 15, NAVY, w='800')
    o += burner(55 if heated == 'left' else 365, 96, 0.75)
    return svg(W, 200, o)


def convect(W=420, color=True):
    """비커 물을 한쪽 아래에서 가열 → 대류 순환 화살표"""
    o = beaker(110, 40, 200, 140, 0.85, WATER)
    o += P('M160,165 L160,80 Q160,62 180,62 L250,62 Q270,62 270,80 L270,150 Q270,165 250,165 L180,165', RED if color else INK, 2.6)
    o += L(160, 120, 160, 100, RED, 2.6, 'r') + L(270, 100, 270, 125, BLU, 2.6, 'k') + L(205, 62, 225, 62, RED, 2.6, 'r') + L(235, 165, 215, 165, BLU, 2.6, 'k')
    o += burner(160, 186, 0.6)
    o += T(120, 100, '따뜻한 물↑', 14, RED, 'end', '800') + T(300, 110, '차가운 물↓', 14, BLU, 'start', '800')
    return svg(W, 240, o)


def room(heater='bottom', ac='top', W=440):
    """방 안 난방기·에어컨 위치"""
    o = R(30, 20, 380, 190, '#fdfcf6', INK, 2.5, 4)
    if heater:
        hy = 170 if heater == 'bottom' else 40
        o += R(45, hy - 15, 60, 30, '#f7b9a0', RED, 2, 4) + T(75, hy, '난로', 14, INK, w='800')
        o += P(f'M110,{hy} Q200,{hy - 140 if heater == "bottom" else hy + 10} 300,{60}', RED, 2.2, arrow='r') if heater == 'bottom' else ''
    if ac:
        ay = 40 if ac == 'top' else 170
        o += R(335, ay - 15, 60, 30, '#cfe6fb', BLU, 2, 4) + T(365, ay, '에어컨', 13.5, INK, w='800')
        if ac == 'top':
            o += P(f'M330,{ay + 10} Q260,{ay + 100} 200,{180}', BLU, 2.2, arrow='k')
    return svg(W, 225, o)


def thermos(tags=None, W=420):
    """보온병 단면: 마개·이중벽(진공)·은도금"""
    o = R(150, 40, 120, 170, '#e6e9ef', GLASS, 3, 14) + R(165, 55, 90, 140, '#fff', '#9aa3b2', 2.5, 10)
    o += R(160, 50, 100, 150, 'none', '#c0c6d0', 1.5, 12, '4 3') + R(175, 20, 70, 30, '#8a6d3b', '#5a4524', 2, 6)
    o += R(170, 80, 80, 110, WATER, 'none', 0, 6)
    pos = {'마개': (210, 30, 300, 25), '진공 공간': (158, 120, 130, 120), '은도금 벽': (166, 170, 130, 190), '바깥 통': (268, 160, 300, 170)}
    return svg(W, 225, _lbl(o, pos, tags, tags is None))


def bimetal(state='bend', top='A', bot='B', W=420):
    """바이메탈: state='flat' 또는 'bend'(가열 시 B쪽으로 휨)"""
    if state == 'flat':
        o = R(60, 80, 300, 14, '#f0b27a', INK, 1.5, 2) + R(60, 94, 300, 14, '#b9c6d6', INK, 1.5, 2)
        o += T(380, 87, top, 15, NAVY, 'start', '800') + T(380, 101, bot, 15, NAVY, 'start', '800')
    else:
        o = P('M60,80 Q230,80 350,150', '#c87830', 14) + P('M60,95 Q225,95 342,162', '#8aa0bb', 14)
        o += T(370, 140, top, 15, NAVY, 'start', '800') + T(360, 175, bot, 15, NAVY, 'start', '800') + burner(200, 130, 0.55)
    o += R(40, 70, 22, 50, '#777', INK, 1.5, 2)
    return svg(W, 205, o)


# ---------- 중2 물질 ----------
def pmix(x, y, w=120, h=110, groups=((BLU, 8, 1),), seed=1, label=None, r=7):
    """입자 모형 상자. groups=[(색, 개수, 원자수(1: 원자, 2: 두 원자 분자, 3: 세 원자 분자), 둘째 색)]"""
    import random
    rnd = random.Random(seed)
    o = R(x, y, w, h, '#fff', GLASS, 2, 4); pts = []
    for g in groups:
        c, n, k = g[:3]; c2 = g[3] if len(g) > 3 else c
        for _ in range(n):
            ok = False
            for t in range(3000):
                px = x + 6 + 2 * r + rnd.random() * (w - 12 - 4 * r); py = y + 6 + 2 * r + rnd.random() * (h - 12 - 4 * r)
                if all((px - a) ** 2 + (py - b) ** 2 >= (4.4 * r) ** 2 for a, b in pts): ok = True; break
            if not ok: continue
            pts.append((px, py))
            if k == 1: o += C(px, py, r, c, INK, 1.1)
            elif k == 2: o += C(px - r * 0.8, py, r, c, INK, 1.1) + C(px + r * 0.8, py, r, c2, INK, 1.1)
            else: o += C(px, py - r * 0.4, r * 1.1, c, INK, 1.1) + C(px - r * 1.2, py + r * 0.6, r * 0.75, c2, INK, 1.1) + C(px + r * 1.2, py + r * 0.6, r * 0.75, c2, INK, 1.1)
    if label: o += T(x + w / 2, y + h + 18, esc(label), 15, INK, w='800')
    return o


def mvgraph(lines, xmax=40, ymax=80, names=None, xlab='부피(cm³)', ylab='질량(g)', W=420, H=300, marks=()):
    """질량-부피 그래프. lines=[밀도,...] → 원점을 지나는 직선"""
    ser = []
    for d in lines:
        x2 = min(xmax, ymax / d); ser.append([(0, 0), (x2, d * x2)])
    return lgraph(ser, xlab, ylab, xmax, ymax, names=names, W=W, H=H, marks=marks)


def cylinder(x, y, w=44, h=170, lv=0.5, liq=WATER, label=None, ticks=True, obj=None):
    """눈금실린더 (x,y)=왼쪽 위"""
    o = ''
    ly = y + h * (1 - lv)
    if lv > 0: o += R(x + 2, ly, w - 4, h * lv - 2, liq, 'none', 0, 0)
    if obj: o += obj
    o += P(f'M{x - 4},{y} L{x},{y + 4} L{x},{y + h} M{x + w},{y + 4} L{x + w},{y + h}', GLASS, 2.2)
    o += R(x - 14, y + h, w + 28, 8, '#dfe6ee', GLASS, 1.8, 2)
    if ticks:
        for i in range(1, 10):
            yy = y + h * i / 10; o += L(x, yy, x + (14 if i % 2 == 0 else 8), yy, GLASS, 1)
    if lv > 0: o += P(f'M{x + 2},{ly} Q{x + w / 2},{ly + 6} {x + w - 2},{ly}', '#3a6ea8', 1.6)
    if label: o += T(x + w / 2, y + h + 26, esc(label), 15, INK, w='800')
    return o
