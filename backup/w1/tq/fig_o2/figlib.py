"""통합사회2 2회 그림 문제용 SVG 그리기 도구 (모두 새로 그림)"""
C = ['#2d6cb5', '#d0473a', '#2f9e5a', '#e0a020', '#7b52ab', '#888']
def _t(x, y, s, size=11, anchor='middle', fill='#222', w=None):
    fw = f' font-weight="{w}"' if w else ''
    return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{fw}>{s}</text>'
def svg(w, h, body):
    return f'<svg viewBox="0 0 {w} {h}" class="fg" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
def axes(x0, y0, x1, y1, ymax, ystep, unit='', fmt='{:g}', ymin=0):
    s = f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#333"/>'
    v = ymin
    while v <= ymax + 1e-9:
        y = y0 - (y0 - y1) * (v - ymin) / (ymax - ymin)
        s += f'<line x1="{x0-3}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{"#333" if abs(v) < 1e-9 else "#ddd"}"/>'
        s += _t(x0 - 5, y + 4, fmt.format(v), 10, 'end', '#555')
        v += ystep
    if unit: s += _t(x0 - 4, y1 - 8, unit, 10, 'start', '#555')
    return s
def bars(cats, series, names=None, ymax=100, ystep=20, unit='', W=360, H=230, vals=True, colors=None):
    """묶음 막대그래프. series: [[값...], ...]"""
    colors = colors or C
    x0, y0, x1, y1 = 44, H - 34, W - 10, 28
    s = axes(x0, y0, x1, y1, ymax, ystep, unit)
    n = len(series); gw = (x1 - x0) / len(cats); bw = min(26, gw * 0.7 / n)
    for i, c in enumerate(cats):
        gx = x0 + gw * i + gw / 2 - bw * n / 2
        for j, ser in enumerate(series):
            v = ser[i]; h = (y0 - y1) * v / ymax; x = gx + bw * j
            s += f'<rect x="{x:.1f}" y="{y0-h:.1f}" width="{bw-2:.1f}" height="{h:.1f}" fill="{colors[j]}"/>'
            if vals: s += _t(x + bw / 2 - 1, y0 - h - 3, f'{v:g}', 9, fill='#333')
        s += _t(x0 + gw * i + gw / 2, y0 + 15, c, 11)
    if names: s += legend(names, colors, W)
    return svg(W, H, s)
def legend(names, colors, W, y=12):
    ws = [22 + 10.5 * len(nm) for nm in names]; s = ''; x = W - 8 - sum(ws)
    for j, nm in enumerate(names):
        s += f'<rect x="{x:.0f}" y="{y-8}" width="10" height="10" fill="{colors[j]}"/>' + _t(x + 14, y + 1, nm, 10, 'start'); x += ws[j]
    return s
def lines(xs, series, names=None, ymax=100, ystep=20, unit='', W=360, H=230, colors=None, dash=None, labels=True, ymin=0):
    colors = colors or C
    x0, y0, x1, y1 = 44, H - 34, W - 16, 28
    s = axes(x0, y0, x1, y1, ymax, ystep, unit, ymin=ymin)
    dx = (x1 - x0 - 20) / (len(xs) - 1)
    for i, x in enumerate(xs): s += _t(x0 + 10 + dx * i, y0 + 15, x, 10)
    for j, ser in enumerate(series):
        pts = [(x0 + 10 + dx * i, y0 - (y0 - y1) * (v - ymin) / (ymax - ymin)) for i, v in enumerate(ser) if v is not None]
        d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        da = f' stroke-dasharray="5 3"' if dash and dash[j] else ''
        s += f'<polyline points="{d}" fill="none" stroke="{colors[j]}" stroke-width="2"{da}/>'
        for x, y in pts: s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.5" fill="{colors[j]}"/>'
    if names: s += legend(names, colors, W)
    return svg(W, H, s)
def stack100(cats, parts, names, W=360, H=None, colors=None, vals=True):
    """가로 100% 띠그래프. parts: 각 범주별 [비율...]"""
    colors = colors or C
    H = H or 40 + 34 * len(cats)
    s = legend(names, colors, W); x0, x1 = 62, W - 12
    for i, c in enumerate(cats):
        y = 30 + 34 * i; x = x0
        s += _t(x0 - 6, y + 16, c, 11, 'end')
        for j, v in enumerate(parts[i]):
            w = (x1 - x0) * v / 100
            s += f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="22" fill="{colors[j]}" stroke="#fff"/>'
            if vals and w > 22: s += _t(x + w / 2, y + 15, f'{v:g}', 10, fill='#fff', w='700')
            x += w
    return svg(W, H, s)
def pie(vals, names, W=300, H=200, colors=None, title=''):
    import math
    colors = colors or C
    cx, cy, r = 100, 105, 78; a = -math.pi / 2; s = ''
    tot = sum(vals)
    for j, v in enumerate(vals):
        b = a + 2 * math.pi * v / tot
        x1, y1, x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a), cx + r * math.cos(b), cy + r * math.sin(b)
        lg = 1 if b - a > math.pi else 0
        s += f'<path d="M{cx},{cy} L{x1:.1f},{y1:.1f} A{r},{r} 0 {lg} 1 {x2:.1f},{y2:.1f} Z" fill="{colors[j]}" stroke="#fff"/>'
        m = (a + b) / 2
        if v / tot > .06: s += _t(cx + r * .62 * math.cos(m), cy + r * .62 * math.sin(m) + 4, f'{v:g}', 10, fill='#fff', w='700')
        s += f'<rect x="196" y="{40+22*j}" width="11" height="11" fill="{colors[j]}"/>' + _t(212, 50 + 22 * j, names[j], 11, 'start')
        a = b
    if title: s += _t(cx, 16, title, 11, w='700')
    return svg(W, H, s)
def pyramid(left, right, ages, W=340, H=220, title='', mx=None):
    """인구 피라미드: left 남, right 여 (비율 %)"""
    mx = mx or max(left + right)
    cx = W / 2; top = 28; bh = (H - top - 30) / len(ages); half = W / 2 - 40
    s = _t(cx - half / 2, 16, '남', 11, w='700') + _t(cx + half / 2, 16, '여', 11, w='700')
    if title: s += _t(cx, H - 6, title, 11, w='700')
    for i, a in enumerate(ages):
        y = H - 30 - bh * (i + 1)
        lw = half * left[i] / mx; rw = half * right[i] / mx
        s += f'<rect x="{cx-14-lw:.1f}" y="{y:.1f}" width="{lw:.1f}" height="{bh-1:.1f}" fill="#5b8fd0"/>'
        s += f'<rect x="{cx+14:.1f}" y="{y:.1f}" width="{rw:.1f}" height="{bh-1:.1f}" fill="#e07a6e"/>'
        if i % 2 == 0: s += _t(cx, y + bh * .75, a, 8)
    return svg(W, H, s)
def quad(xl, yl, pts, W=300, H=220, xlo='낮음', ylo='낮음'):
    """사분면/산점: pts=[(이름, x0~1, y0~1)]"""
    x0, y0, x1, y1 = 40, H - 30, W - 12, 18
    s = f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#333" marker-end=""/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#333"/>'
    s += _t(x1, y0 + 18, xl + ' →', 11, 'end') + _t(x0 + 4, y1 - 4, '↑ ' + yl, 11, 'start')
    for i, (n, px, py) in enumerate(pts):
        x = x0 + (x1 - x0) * px; y = y0 - (y0 - y1) * py
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{C[i%len(C)]}"/>' + _t(x + 10, y + 4, n, 12, 'start', w='700')
    return svg(W, H, s)
def flow(nodes, arrows, W=340, H=200):
    """간단한 도식: nodes=[(이름,x,y,w,h,색)], arrows=[(x1,y1,x2,y2,글)]"""
    s = '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#444"/></marker></defs>'
    for n, x, y, w, h, col in nodes:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}" stroke="#444"/>'
        ls = n.split('|')
        for k, l in enumerate(ls): s += _t(x + w / 2, y + h / 2 + 4 + (k - (len(ls) - 1) / 2) * 14, l, 12, w='700')
    for x1, y1, x2, y2, t in arrows:
        s += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#444" stroke-width="1.6" marker-end="url(#ah)"/>'
        if t:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            if x2 < x1 - 2: s += _t(mx - 7, my, t, 11, 'end', '#333', '700')
            elif x2 > x1 + 2: s += _t(mx + 7, my, t, 11, 'start', '#333', '700')
            else: s += _t(mx + 6, my + 4, t, 11, 'start', '#333', '700')
    return svg(W, H, s)
import json as _json, os as _os
_M = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'maps.json')))
def mapsvg(name, marks=(), circles=(), texts=(), extra=''):
    """marks=[(글, 경도, 위도)] 점+글, circles=[(글, 경도, 위도, 반지름px)] 영역 표시, texts=[(글, 경도, 위도)] 글만"""
    m = _M[name]; lon0, lon1, lat0, lat1 = m['box']; W, H = m['W'], m['H']
    P = lambda lo, la: ((lo - lon0) / (lon1 - lon0) * W, (lat1 - la) / (lat1 - lat0) * H)
    s = f'<rect width="{W}" height="{H}" fill="#e8f2fb"/><path d="{m["d"]}" fill="#f4efe2" stroke="#9a8f78" stroke-width=".6"/>'
    for t, lo, la, r in circles:
        x, y = P(lo, la)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="rgba(208,71,58,.18)" stroke="#d0473a" stroke-width="1.4" stroke-dasharray="3 2"/>' + _t(x, y - r - 3, t, 12, fill='#b0261a', w='800')
    for mk in marks:
        t, lo, la = mk[:3]; dx, dy = (mk[3], mk[4]) if len(mk) > 3 else (6, -4)
        x, y = P(lo, la)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="#d0473a" stroke="#fff"/>' + _t(x + dx, y + dy, t, 12, 'end' if dx < 0 else 'start', '#b0261a', '800')
    for t, lo, la in texts:
        x, y = P(lo, la); s += _t(x, y, t, 10, fill='#555')
    return svg(W, H, s + extra)
