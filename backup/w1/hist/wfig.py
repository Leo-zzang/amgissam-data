"""세계사 그림(SVG) 생성기: 세계 지도·흐름도·연표·인물 카드·삼각 무역·그래프
지도 원본: Natural Earth 50m 국가 경계(/tmp/geo/countries50.geojson) → 영역별 경로는 wmap_cache/에 저장해 재사용"""
import json, math, os, html, re
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'wmap_cache'); os.makedirs(CACHE, exist_ok=True)
GEO = '/tmp/geo/countries50.geojson'
MJ = "'Nanum Myeongjo','NanumMyeongjo','HY신명조','바탕',Batang,serif"  # 시험지 글씨체(명조)
FONT = "font-family:" + MJ.replace("'", '&quot;')
PW = 360  # 폰에서 그림이 실제로 보이는 폭(px): 글자 크기를 이 폭 기준으로 16px 안팎이 되게 맞춤
def _k(W): return max(1.0, W / PW)
def _hw(inner, mw=560):
    return f'<div class="hfig" style="max-width:{mw}px;margin:6px auto;text-align:left;font-size:16px;line-height:1.55;color:#222;font-family:{MJ}">{inner}</div>'
def _cap(t):
    return f'<div style="text-align:center;font-weight:800;color:#1f3b73;font-size:17px;margin:2px 0 4px">{E(t)}</div>' if t else ''
E = html.escape

# ── 지도 ─────────────────────────────────────────
BBOX = {
    'africa': (-20, 55, -36, 38), 'asia': (25, 150, -11, 55), 'seasia': (88, 135, -11, 28),
    'china': (98, 132, 17, 45), 'eastasia': (105, 150, 22, 50), 'japan': (128, 146, 30, 46),
    'westasia': (20, 75, 10, 45), 'india': (64, 98, 5, 36), 'europe': (-11, 45, 34, 61),
    'italy': (5, 19.5, 36, 47.5), 'germany': (3, 25, 45, 56), 'latam': (-120, -30, -56, 33),
    'usa': (-125, -66, 24, 50), 'world': (-170, 180, -58, 80), 'britain': (-8, 3, 49.8, 59),
    'balkan': (12, 45, 34, 50), 'pacific': (95, 180, -15, 40),
}
_geo = None
def _g():
    global _geo
    if _geo is None: _geo = json.load(open(GEO))['features']
    return _geo

def _proj(bb, W):
    x0, x1, y0, y1 = bb; c = math.cos(math.radians((y0 + y1) / 2)); k = W / ((x1 - x0) * c); H = round((y1 - y0) * k)
    return (lambda lon, lat: ((lon - x0) * c * k, (y1 - lat) * k)), H

def _paths(name, W):
    f = os.path.join(CACHE, f'{name}_{W}.json')
    if os.path.exists(f): return json.load(open(f))
    bb = BBOX[name]; P, H = _proj(bb, W); out = {}
    tol = 2.4 if name in ('world', 'asia', 'europe', 'latam', 'africa', 'pacific') else 1.4
    for ft in _g():
        a3 = ft['properties']['ADM0_A3']; gm = ft['geometry']
        polys = gm['coordinates'] if gm['type'] == 'MultiPolygon' else [gm['coordinates']]
        ds = []
        for poly in polys:
            ring = poly[0]
            if not any(bb[0] - 2 < x < bb[1] + 2 and bb[2] - 2 < y < bb[3] + 2 for x, y in ring): continue
            pts = []; last = None
            for x, y in ring:
                x = min(max(x, bb[0] - 3), bb[1] + 3); y = min(max(y, bb[2] - 3), bb[3] + 3)
                p = P(x, y)
                if last is None or abs(p[0] - last[0]) + abs(p[1] - last[1]) > tol: pts.append(p); last = p
            if len(pts) < 3: continue
            xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
            if max(xs) - min(xs) < 1.5 and max(ys) - min(ys) < 1.5: continue
            ds.append('M' + ' '.join('%.0f,%.0f' % p for p in pts) + 'Z')
        if ds: out[a3] = ''.join(ds)
    json.dump(out, open(f, 'w')); return out

PAL = {'영': '#f4a6a6', '프': '#9cc3f0', '독': '#c9b3e6', '이': '#a8d8a0', '벨': '#f6d27a', '포': '#f2b880', '에': '#e8c4a0', '네': '#ffb3d1', '미': '#9ee0d8', '러': '#d9b38c', '일': '#ffd0a0', '청': '#f7e39c', '오': '#b8e0f0', '독립': '#ffffff', '기타': '#e9e4d8'}

BM = {}
def wmap(name, groups=None, labels=(), arrows=(), dots=(), lines=(), W=420, title='', legend=None, base='#eee8da', sea='#dcecf7'):
    """groups: {색 또는 PAL키: [ADM0_A3,...]}, labels: [(lon,lat,글자,크기,굵게)], arrows: [((lon,lat),(lon,lat),색)], dots: [(lon,lat,글자)]"""
    bb = BBOX[name]; P, H = _proj(bb, W); paths = _paths(name, W); k = _k(W)
    col = {}
    for g, lst in (groups or {}).items():
        for a in lst: col[a] = PAL.get(g, g)
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:6px auto;background:{sea};border-radius:8px;{FONT}" xmlns="http://www.w3.org/2000/svg">']
    s.append('<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#c0392b"/></marker></defs>')
    key = f'{name}_{W}'
    if key not in BM: BM[key] = ''.join(f'<path d="{d}" fill="{base}" stroke="#8a8270" stroke-width="0.5"/>' for d in paths.values())
    s.append(f'<g class="bm" data-k="{key}"></g>')
    for a3, d in paths.items():
        if a3 in col: s.append(f'<path d="{d}" fill="{col[a3]}" stroke="#8a8270" stroke-width="0.5"/>')
    for (x0, y0), (x1, y1), *c in lines:
        p0 = P(x0, y0); p1 = P(x1, y1); cc = c[0] if c else '#555'
        s.append(f'<line x1="{p0[0]:.0f}" y1="{p0[1]:.0f}" x2="{p1[0]:.0f}" y2="{p1[1]:.0f}" stroke="{cc}" stroke-width="2" stroke-dasharray="5 3"/>')
    for (x0, y0), (x1, y1), *c in arrows:
        p0 = P(x0, y0); p1 = P(x1, y1); cc = c[0] if c else '#c0392b'
        mid = ((p0[0] + p1[0]) / 2 + (p1[1] - p0[1]) * 0.12, (p0[1] + p1[1]) / 2 - (p1[0] - p0[0]) * 0.12)
        s.append(f'<path d="M{p0[0]:.0f},{p0[1]:.0f} Q{mid[0]:.0f},{mid[1]:.0f} {p1[0]:.0f},{p1[1]:.0f}" fill="none" stroke="{cc}" stroke-width="2.6" marker-end="url(#ah)"/>')
    for d in dots:
        lon, lat, t = d[:3]; dx, dy = (d[3], d[4]) if len(d) > 4 else (6, 4)
        p = P(lon, lat)
        s.append(f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="3.6" fill="#c0392b" stroke="#fff" stroke-width="1.2"/>')
        if t: s.append(_txt(*_cl(p[0] + dx * k, p[1] + dy * k, t, 14.5 * k, 'start' if dx >= 0 else 'end', W, H), t, 14.5 * k, True, anchor='start' if dx >= 0 else 'end'))
    for lb in labels:
        lon, lat, t = lb[:3]; fs = lb[3] if len(lb) > 3 else 12; b = lb[4] if len(lb) > 4 else True
        fs = (max(fs, 15) if fs < 16 else fs * 1.15) * k
        p = P(lon, lat); s.append(_txt(*_cl(p[0], p[1] + fs * 0.35, t, fs, 'middle', W, H), t, fs, b))
    s.append('</svg>')
    if not (title or legend): return ''.join(s)
    lg = ''
    if legend:
        lg = '<div style="display:flex;flex-wrap:wrap;gap:4px 14px;justify-content:center;font-size:15px;margin-top:4px">' + ''.join(
            f'<span style="white-space:nowrap"><i style="display:inline-block;width:14px;height:13px;margin-right:5px;vertical-align:-1px;background:{PAL.get(c, c)};border:1px solid #777"></i>{E(t)}</span>' for c, t in legend) + '</div>'
    return _hw(_cap(title) + ''.join(s) + lg, W)

def _cl(x, y, t, fs, anchor, W, H):
    w = sum(fs * (0.55 if ord(ch) < 128 else 1.0) for ch in t)
    x0 = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
    x += max(0, 3 - x0) - max(0, x0 + w - (W - 3))
    y = min(max(y, fs * 0.9 + 2), H - 4)
    return x, y
def _txt(x, y, t, fs=12, b=True, anchor='middle', fill='#222'):
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-size="{fs:.1f}" font-weight="{700 if b else 400}" text-anchor="{anchor}" fill="{fill}" '
            f'stroke="#fff" stroke-width="3" paint-order="stroke">{E(t)}</text>')

# ── 흐름도 ───────────────────────────────────────
def _wrap(t, n):
    words = t.replace('\n', ' \n ').split(' '); lines = []; cur = ''
    for w in words:
        if w == '\n': lines.append(cur); cur = ''; continue
        if cur and len(cur) + len(w) + 1 > n: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: lines.append(cur)
    return lines

def flow(items, W=460, color='#2c5f8a', title='', wrap=None):
    """items: 글자 목록 → 화살표로 이어진 상자('*'로 시작하면 강조)"""
    wrap = wrap or (len(items) if len(items) <= 5 else 4)
    rows = [items[i:i + wrap] for i in range(0, len(items), wrap)]
    bw = (W - 20 - (wrap - 1) * 22) / wrap; n = max(4, int((bw - 8) / 12.5))
    bh = max(40, max(len(_wrap(t.lstrip('*'), n)) for t in items) * 14 + 14); top = 26 if title else 8
    H = top + len(rows) * (bh + 22)
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:6px auto;{FONT}" xmlns="http://www.w3.org/2000/svg">',
         f'<defs><marker id="fa" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{color}"/></marker></defs>']
    if title: s.append(f'<text x="{W/2}" y="17" font-size="13" font-weight="700" text-anchor="middle" fill="#333">{E(title)}</text>')
    for r, row in enumerate(rows):
        y = top + r * (bh + 22)
        for i, t in enumerate(row):
            x = 10 + i * (bw + 22)
            hl = t.startswith('*'); t = t.lstrip('*')
            s.append(f'<rect x="{x:.0f}" y="{y}" width="{bw:.0f}" height="{bh}" rx="9" fill="{"#fff3c4" if hl else "#f4f8fc"}" stroke="{color}" stroke-width="1.6"/>')
            s += _multiline(x + bw / 2, y + bh / 2, t, 12, n)
            if i < len(row) - 1:
                s.append(f'<line x1="{x+bw+2:.0f}" y1="{y+bh/2}" x2="{x+bw+18:.0f}" y2="{y+bh/2}" stroke="{color}" stroke-width="2" marker-end="url(#fa)"/>')
        if r < len(rows) - 1:
            xe = 10 + (len(row) - 1) * (bw + 22) + bw / 2
            s.append(f'<path d="M{xe:.0f},{y+bh+2} L{xe:.0f},{y+bh+10} L{10+bw/2:.0f},{y+bh+10} L{10+bw/2:.0f},{y+bh+20}" fill="none" stroke="{color}" stroke-width="2" marker-end="url(#fa)"/>')
    s.append('</svg>'); return ''.join(s)

def _multiline(cx, cy, t, fs, n):
    lines = _wrap(t, n)
    y0 = cy - (len(lines) - 1) * (fs + 2) / 2 + fs * 0.35
    return [f'<text x="{cx:.0f}" y="{y0+i*(fs+2):.0f}" font-size="{fs}" font-weight="700" text-anchor="middle" fill="#222">{E(l)}</text>' for i, l in enumerate(lines)]

# ── 연표 ─────────────────────────────────────────
def timeline(events, segs=None, W=480, title=''):
    """events: [(글자, 연도글자)] 순서대로 / segs: 사건 사이 구간 이름 목록 (길이 len(events)+1, '' 허용)"""
    n = len(events); top = 26 if title else 10; y = top + 30; H = y + 58
    xs = [40 + i * (W - 80) / max(n - 1, 1) for i in range(n)]
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:6px auto;{FONT}" xmlns="http://www.w3.org/2000/svg">']
    if title: s.append(f'<text x="{W/2}" y="17" font-size="13" font-weight="700" text-anchor="middle" fill="#333">{E(title)}</text>')
    s.append(f'<line x1="8" y1="{y}" x2="{W-8}" y2="{y}" stroke="#555" stroke-width="2.4"/>')
    if segs:
        bounds = [8] + xs + [W - 8]
        for i, sg in enumerate(segs):
            if not sg: continue
            cx = (bounds[i] + bounds[i + 1]) / 2
            s.append(f'<rect x="{cx-17:.0f}" y="{y-27}" width="34" height="20" rx="6" fill="#fff3c4" stroke="#c9a227"/>')
            s.append(f'<text x="{cx:.0f}" y="{y-12}" font-size="12" font-weight="700" text-anchor="middle" fill="#7a5a00">{E(sg)}</text>')
    for x, (t, yr) in zip(xs, events):
        s.append(f'<circle cx="{x:.0f}" cy="{y}" r="5" fill="#2c5f8a"/>')
        s += _multiline(x, y + 22, t, 11, 8)
        if yr: s.append(f'<text x="{x:.0f}" y="{y+48}" font-size="10" text-anchor="middle" fill="#666">{E(yr)}</text>')
    s.append('</svg>'); return ''.join(s)

# ── 인물 카드(말풍선) ─────────────────────────────
HATS = {'관모': '#333', '터번': '#e8d9b0', '모자': '#5a4630', '없음': None, '군모': '#3d5a3d', '왕관': '#e0b400', '변발': None}
def person(say, name='', hat='없음', W=440, beard=False, coat='#4a6fa5'):
    H = 150
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:6px auto;{FONT}" xmlns="http://www.w3.org/2000/svg">']
    cx = 62
    s.append(f'<path d="M{cx-38},{H} Q{cx-36},{H-44} {cx},{H-48} Q{cx+36},{H-44} {cx+38},{H} Z" fill="{coat}"/>')
    s.append(f'<circle cx="{cx}" cy="58" r="30" fill="#f6d7b8" stroke="#8a6a4a" stroke-width="1.2"/>')
    s.append(f'<circle cx="{cx-10}" cy="56" r="2.6" fill="#333"/><circle cx="{cx+10}" cy="56" r="2.6" fill="#333"/><path d="M{cx-8},71 Q{cx},76 {cx+8},71" stroke="#8a4a3a" stroke-width="2" fill="none"/>')
    if beard: s.append(f'<path d="M{cx-22},66 Q{cx},104 {cx+22},66 Q{cx},84 {cx-22},66Z" fill="#555"/>')
    hc = HATS.get(hat)
    if hat == '터번': s.append(f'<ellipse cx="{cx}" cy="34" rx="33" ry="15" fill="{hc}" stroke="#a89060"/>')
    elif hat == '왕관': s.append(f'<path d="M{cx-24},34 L{cx-24},16 L{cx-12},28 L{cx},12 L{cx+12},28 L{cx+24},16 L{cx+24},34Z" fill="{hc}" stroke="#a07800"/>')
    elif hat == '변발': s.append(f'<path d="M{cx-30},50 Q{cx},14 {cx+30},50 Q{cx},34 {cx-30},50Z" fill="#222"/><path d="M{cx+26},60 Q{cx+40},95 {cx+30},120" stroke="#222" stroke-width="5" fill="none"/>')
    elif hc: s.append(f'<path d="M{cx-32},40 Q{cx},4 {cx+32},40Z" fill="{hc}"/><rect x="{cx-38}" y="38" width="76" height="6" rx="3" fill="{hc}"/>')
    else: s.append(f'<path d="M{cx-30},50 Q{cx-28},20 {cx},22 Q{cx+28},20 {cx+30},50 Q{cx+18},34 {cx},36 Q{cx-18},34 {cx-30},50Z" fill="#3a2a1a"/>')
    if name: s.append(f'<text x="{cx}" y="{H-8}" font-size="12" font-weight="700" text-anchor="middle" fill="#fff">{E(name)}</text>')
    bx = 118; bw = W - bx - 8
    s.append(f'<path d="M{bx},14 h{bw} a10,10 0 0 1 10,10 v{H-48} a10,10 0 0 1 -10,10 h-{bw-12} l-14,14 l2,-14 a10,10 0 0 1 -10,-10 v-{H-48} a10,10 0 0 1 10,-10z" transform="translate(-6,0)" fill="#fff" stroke="#2c5f8a" stroke-width="1.6"/>')
    s += _para(bx + 6, 34, say, 13, int((bw - 8) / 13.2), H - 44)
    s.append('</svg>'); return ''.join(s)

def _para(x, y, t, fs, n, maxh):
    lines = []; cur = ''
    for w in t.split(' '):
        if cur and len(cur) + len(w) + 1 > n: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: lines.append(cur)
    return [f'<text x="{x}" y="{y+i*(fs+5)}" font-size="{fs}" fill="#222">{E(l)}</text>' for i, l in enumerate(lines)]

# ── 삼각 무역·관계도 ───────────────────────────────
def triangle(nodes, edges, W=360, H=250):
    """nodes: [(이름, x, y)], edges: [(i, j, 글자)]"""
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:6px auto;{FONT}" xmlns="http://www.w3.org/2000/svg">',
         '<defs><marker id="ta" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#8a3b12"/></marker></defs>']
    for i, j, t in edges:
        (_, x0, y0), (_, x1, y1) = nodes[i], nodes[j]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        ox, oy = -uy * 9, ux * 9
        a = (x0 + ux * 36 + ox, y0 + uy * 36 + oy); b = (x1 - ux * 40 + ox, y1 - uy * 40 + oy)
        s.append(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="#8a3b12" stroke-width="2.2" marker-end="url(#ta)"/>')
        mx, my = (a[0] + b[0]) / 2 + ox * 1.9, (a[1] + b[1]) / 2 + oy * 1.9
        s.append(_txt(mx, my + 5, t, 16, True, fill='#8a3b12'))
    for t, x, y in nodes:
        s.append(f'<circle cx="{x}" cy="{y}" r="32" fill="#fff8e6" stroke="#c9a227" stroke-width="2"/>')
        s.append(f'<text x="{x}" y="{y+5}" font-size="17" font-weight="700" text-anchor="middle" fill="#333">{E(t)}</text>')
    s.append('</svg>'); return ''.join(s)

# ── 꺾은선·막대 그래프 ──────────────────────────────
def chart(series, xs, W=440, H=220, ymax=None, unit='', title='', kind='line', ymin=0):
    """series: [(이름, 색, [값...])], xs: x축 글자 / ymin: 음수 값이 있을 때 아래 끝"""
    W, H = 360, 236; L, R, T, B = 44, 10, 30, 30
    ymax = ymax or max(max(v) for _, _, v in series) * 1.15
    gx = lambda i: L + (W - L - R) * (i + .5) / len(xs); gy = lambda v: T + (H - T - B) * (1 - (v - ymin) / (ymax - ymin))
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:6px auto;background:#fff;{FONT}" xmlns="http://www.w3.org/2000/svg">']
    for k in range(5):
        v = ymin + (ymax - ymin) * k / 4; y = gy(v)
        s.append(f'<line x1="{L}" y1="{y:.0f}" x2="{W-R}" y2="{y:.0f}" stroke="#e3e3e3"/><text x="{L-4}" y="{y+4:.0f}" font-size="13" text-anchor="end" fill="#555">{v:.0f}</text>')
    s.append(f'<text x="{L-4}" y="{T-7}" font-size="13" text-anchor="end" fill="#666">{E(unit)}</text>')
    for i, x in enumerate(xs): s.append(f'<text x="{gx(i):.0f}" y="{H-9}" font-size="15" font-weight="700" text-anchor="middle" fill="#333">{E(x)}</text>')
    nb = len(series)
    for si, (nm, c, vals) in enumerate(series):
        if kind == 'bar':
            bw = (W - L - R) / len(xs) * .7 / nb
            for i, v in enumerate(vals):
                x = gx(i) - bw * nb / 2 + bw * si
                s.append(f'<rect x="{x:.0f}" y="{gy(v):.0f}" width="{bw:.0f}" height="{gy(0)-gy(v):.0f}" fill="{c}"/>')
        else:
            pts = ' '.join(f'{gx(i):.0f},{gy(v):.0f}' for i, v in enumerate(vals))
            s.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.4"/>')
            for i, v in enumerate(vals): s.append(f'<circle cx="{gx(i):.0f}" cy="{gy(v):.0f}" r="2.8" fill="{c}"/>')
        if nb > 1: s.append(f'<rect x="{W-R-110}" y="{T+4+si*19}" width="12" height="12" fill="{c}"/><text x="{W-R-94}" y="{T+15+si*19}" font-size="14" fill="#333">{E(nm)}</text>')
    s.append('</svg>'); return _hw(_cap(title) + ''.join(s), 380) if title else ''.join(s)

def fillbm(x):
    import re
    return re.sub(r'<g class="bm" data-k="([^"]+)"></g>', lambda m: '<g class="bm">' + BM.get(m.group(1), '') + '</g>', x)
def page(svgs):
    svgs = [fillbm(x) for x in svgs]
    return '<html><meta charset="utf-8"><body style="font-family:WenQuanYi Zen Hei">' + ''.join(f'<div style="width:480px;display:inline-block;vertical-align:top;margin:6px;border:1px solid #ccc">{x}</div>' for x in svgs) + '</body></html>'


# ── 폰용 HTML 판(16px 명조): 흐름도·연표·인물 말풍선은 SVG 대신 실제 글자로 ──
def flow(items, W=460, color='#2c5f8a', title='', wrap=None):
    h = _cap(title) + '<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px 4px">'
    for i, t in enumerate(items):
        hl = t.startswith('*'); t = t.lstrip('*')
        if i: h += f'<span style="color:{color};font-size:18px;font-weight:900">➜</span>'
        h += (f'<span style="display:inline-block;border:1.6px solid {color};border-radius:9px;padding:5px 10px;font-weight:700;'
              f'background:{"#fff3c4" if hl else "#f4f8fc"};text-align:center;max-width:15em">{E(t)}</span>')
    return _hw(h + '</div>', max(W, 360))

def timeline(events, segs=None, W=480, title=''):
    n = len(events)
    if n > 5:  # 사건이 많으면 세로 연표
        h = _cap(title) + '<div style="border-left:3px solid #555;margin-left:58px;padding-left:0">'
        for i, (t, yr) in enumerate(events):
            if segs and segs[i]: h += f'<div style="margin:2px 0 2px -2px;padding-left:14px"><b style="background:#fff3c4;border:1px solid #c9a227;border-radius:6px;padding:0 6px;color:#7a5a00">{E(segs[i])}</b></div>'
            h += (f'<div style="position:relative;padding:3px 0 3px 16px"><span style="position:absolute;left:-64px;width:52px;text-align:right;color:#666;font-size:15px">{E(yr)}</span>'
                  f'<i style="position:absolute;left:-8px;top:10px;width:11px;height:11px;border-radius:50%;background:#2c5f8a"></i><b>{E(t)}</b></div>')
        if segs and len(segs) > n and segs[n]: h += f'<div style="padding-left:14px"><b style="background:#fff3c4;border:1px solid #c9a227;border-radius:6px;padding:0 6px;color:#7a5a00">{E(segs[n])}</b></div>'
        return _hw(h + '</div>', 420)
    segs = segs or [''] * (n + 1)
    cols = ' '.join(['auto'] + ['minmax(0,1fr) auto'] * n)
    tag = lambda t: f'<b style="display:inline-block;background:#fff3c4;border:1px solid #c9a227;border-radius:6px;padding:0 5px;color:#7a5a00;white-space:nowrap">{E(t)}</b>' if t else ''
    h = _cap(title) + f'<div style="display:grid;grid-template-columns:{cols};align-items:center;text-align:center;row-gap:3px">'
    for i in range(n + 1):  # 1행: 구간 이름(사건 사이)
        h += f'<div style="grid-row:1;grid-column:{2*i+1};padding:0 2px">{tag(segs[i] if i < len(segs) else "")}</div>'
    h += f'<div style="grid-row:2;grid-column:1/-1;height:3px;background:#555"></div>'
    for i, (t, yr) in enumerate(events):
        c = 2 * i + 2
        h += f'<div style="grid-row:2;grid-column:{c};justify-self:center;width:12px;height:12px;border-radius:50%;background:#2c5f8a"></div>'
        h += f'<div style="grid-row:3;grid-column:{c};font-weight:700;line-height:1.3;word-break:keep-all;padding:0 1px">{E(t)}</div>'
        h += f'<div style="grid-row:4;grid-column:{c};color:#666;font-size:15px">{E(yr)}</div>'
    return _hw(h + '</div>', max(W, 360))

_person_svg = person
def person(say, name='', hat='없음', W=440, beard=False, coat='#4a6fa5'):
    sv = _person_svg('', '', hat, W=124, beard=beard, coat=coat)
    sv = sv.replace('viewBox="0 0 124 150"', 'viewBox="0 0 124 150"').replace('max-width:124px;display:block;margin:6px auto;', 'width:84px;display:block;margin:0;')
    sv = re.sub(r'<path d="M118,14.*?</svg>', '</svg>', sv, flags=re.S)
    sv = sv.replace('font-size="12" font-weight="700" text-anchor="middle" fill="#fff"', 'font-size="17" font-weight="700" text-anchor="middle" fill="#fff"')
    bub = ('<div style="position:relative;flex:1;background:#fff;border:1.6px solid #2c5f8a;border-radius:12px;padding:8px 11px;margin-left:10px">'
           '<i style="position:absolute;left:-8px;top:22px;width:13px;height:13px;background:#fff;border-left:1.6px solid #2c5f8a;border-bottom:1.6px solid #2c5f8a;transform:rotate(45deg)"></i>'
           f'{E(say)}</div>')
    return _hw(f'<div style="display:flex;align-items:flex-start">{sv.replace(chr(60)+"svg ", chr(60)+"svg style=\"flex:none\" ", 1) if False else sv}{bub}</div>', max(W, 360))
