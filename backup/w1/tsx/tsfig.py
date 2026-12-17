# 고1 통합사회1 (자이스토리 기준 새로 만들기) 그림 도우미
# - 글자 그림(제시문·표·대화·신문·노트·흐름도)은 htmlfig/hs2fig의 HTML 16px 명조
# - 세계 지도: Natural Earth 50m 국가 경계(/tmp/geo/countries50.geojson) 단순화, 캐시 tsx/wm_cache
# - 기후 그래프(월평균 기온 선 + 강수량 막대), 도시화 곡선, 산점도, 인구 피라미드 등은 새로 그림
import os, sys, json, math, html, zlib
HD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HD, '../hs2'))
from hs2fig import *   # socfig/ethfig/htmlfig + flow, saryo, poster, card, kmapf, eamap, timeline, chart
import hs2fig
E = html.escape
MJQ = MJ.replace("'", '&quot;')
CACHE = os.path.join(HD, 'wm_cache'); os.makedirs(CACHE, exist_ok=True)
WB = {'world': (-170, 180, -56, 76), 'africa': (-20, 55, -36, 38), 'asia': (25, 150, -11, 55), 'europe': (-12, 45, 34, 66),
      'latam': (-118, -32, -56, 33), 'namer': (-130, -60, 15, 55), 'seasia': (90, 135, -11, 28), 'westasia': (25, 75, 10, 45), 'eastasia': (100, 150, 5, 50), 'nordic': (-25, 35, 52, 72), 'korea': (124.5, 131, 33, 39),
      'eurasia': (-12, 150, 0, 66)}
_GEO = None


def _wproj(bb, W):
    x0, x1, y0, y1 = bb
    c = math.cos(math.radians((y0 + y1) / 2)) if bb != WB['world'] else 0.8
    k = W / ((x1 - x0) * c)
    return (lambda lon, lat: ((lon - x0) * c * k, (y1 - lat) * k)), round((y1 - y0) * k)


def _wpaths(name, W):
    global _GEO
    f = os.path.join(CACHE, f'{name}_{W}.json')
    if os.path.exists(f): return json.load(open(f))
    if _GEO is None: _GEO = json.load(open('/tmp/geo/countries50.geojson'))['features']
    bb = WB[name]; Pj, Hh = _wproj(bb, W); out = {}
    tol = 4.2 if name == 'world' else 2.4
    for ft in _GEO:
        a3 = ft['properties'].get('ADM0_A3'); g = ft['geometry']
        if a3 == 'ATA': continue
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        ds = []
        for poly in polys:
            ring = poly[0]
            if not any(bb[0] - 2 < x < bb[1] + 2 and bb[2] - 2 < y < bb[3] + 2 for x, y in ring): continue
            pts = []; last = None
            for x, y in ring:
                x = min(max(x, bb[0] - 1), bb[1] + 1); y = min(max(y, bb[2] - 1), bb[3] + 1)
                p = Pj(x, y)
                if last is None or abs(p[0] - last[0]) + abs(p[1] - last[1]) > tol: pts.append(p); last = p
            if len(pts) < 4: continue
            xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
            if max(xs) - min(xs) < 3.5 and max(ys) - min(ys) < 3.5: continue
            ip = [(round(x), round(y)) for x, y in pts]
            rel = ''.join((f' {b[0] - a[0]}' if b[0] - a[0] >= 0 else f'{b[0] - a[0]}') + (f' {b[1] - a[1]}' if b[1] - a[1] >= 0 else f'{b[1] - a[1]}') for a, b in zip(ip, ip[1:]) if b != a)
            ds.append(f'M{ip[0][0]} {ip[0][1]}l' + rel.strip() + 'z')
        if ds: out[a3] = ''.join(ds)
    json.dump(out, open(f, 'w')); return out


def wmap(name='world', dots=(), labels=(), arrows=(), groups=None, title='', W=520, legend=None, lat_lines=False, zones=None, base='#eee8da', lines=()):
    """lines: [(점 목록[(lon,lat)..], 색, 굵기, 화살표 여부, 점선 여부)]
    세계·대륙 지도. dots: (lon,lat,글자[,dx,dy]) / labels: (lon,lat,글자[,크기]) / arrows: ((lon,lat),(lon,lat)[,색])
    groups: {색: [ADM0_A3...]} 나라 칠하기 / legend: [(색, 이름)] / lat_lines: 적도·회귀선 점선 / zones: [(lat0,lat1,색)] 위도대 띠"""
    bb = WB[name]; Pj, Hh = _wproj(bb, W); paths = _wpaths(name, W)
    uid = str(zlib.crc32(repr((name, dots, labels, title, arrows, lines)).encode()) % 10 ** 6)
    col = {}
    for c, lst in (groups or {}).items():
        for a in lst: col[a] = c
    s = [f'<svg viewBox="0 0 {W} {Hh}" width="100%" style="max-width:{W}px;display:block;margin:6px auto;background:#dcecf7;border-radius:8px;font-family:{MJQ}" xmlns="http://www.w3.org/2000/svg">',
         f'<defs><marker id="wm{uid}" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#c0392b"/></marker></defs>']
    for lat0, lat1, c in (zones or ()):
        y0 = Pj(0, lat1)[1]; y1 = Pj(0, lat0)[1]
        s.append(f'<rect x="0" y="{y0:.0f}" width="{W}" height="{y1 - y0:.0f}" fill="{c}" opacity="0.5"/>')
    for a3, d in paths.items():
        s.append(f'<path d="{d}" fill="{col.get(a3, base)}" stroke="#8a8270" stroke-width="0.5"/>')
    if lat_lines:
        for lat, nm in ((23.4, '북회귀선'), (0, '적도'), (-23.4, '남회귀선'), (66.5, '북극권')):
            if not (bb[2] < lat < bb[3]): continue
            y = Pj(0, lat)[1]
            s.append(f'<line x1="0" y1="{y:.0f}" x2="{W}" y2="{y:.0f}" stroke="#4a6fa5" stroke-width="1" stroke-dasharray="5 4"/>'
                     f'<text x="{W - 4}" y="{y - 3:.0f}" font-size="12.5" text-anchor="end" fill="#2c4f7a" font-weight="700">{nm}</text>')
    for ln in lines:
        pts = [Pj(*p) for p in ln[0]]; c = ln[1] if len(ln) > 1 else '#c0392b'; w = ln[2] if len(ln) > 2 else 3
        arr = ln[3] if len(ln) > 3 else False; dash = ' stroke-dasharray="7 4"' if len(ln) > 4 and ln[4] else ''
        dd = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts)
        s.append(f'<path d="{dd}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" opacity="0.85"{dash}' + (f' marker-end="url(#wm{uid})"' if arr else '') + '/>')
    for a in arrows:
        p0 = Pj(*a[0]); p1 = Pj(*a[1]); c = a[2] if len(a) > 2 else '#c0392b'
        mid = ((p0[0] + p1[0]) / 2 + (p1[1] - p0[1]) * 0.12, (p0[1] + p1[1]) / 2 - (p1[0] - p0[0]) * 0.12)
        s.append(f'<path d="M{p0[0]:.0f},{p0[1]:.0f} Q{mid[0]:.0f},{mid[1]:.0f} {p1[0]:.0f},{p1[1]:.0f}" fill="none" stroke="{c}" stroke-width="2.6" marker-end="url(#wm{uid})"/>')
    for lb in labels:
        lon, lat, t = lb[:3]; fs = lb[3] if len(lb) > 3 else 15
        x, y = Pj(lon, lat)
        s.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{fs}" font-weight="800" text-anchor="middle" fill="#3a2f1c" stroke="#fff" stroke-width="3" paint-order="stroke">{E(t)}</text>')
    for d in dots:
        lon, lat, t = d[:3]; dx, dy = (d[3], d[4]) if len(d) > 4 else (6, 5)
        x, y = Pj(lon, lat)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4.2" fill="#c0392b" stroke="#fff" stroke-width="1.3"/>')
        if t: s.append(f'<text x="{x + dx:.0f}" y="{y + dy:.0f}" font-size="16" font-weight="800" text-anchor="{"start" if dx >= 0 else "end"}" fill="#111" stroke="#fff" stroke-width="3.2" paint-order="stroke">{E(t)}</text>')
    s.append('</svg>')
    lg = ''
    if legend:
        lg = '<div style="display:flex;flex-wrap:wrap;gap:4px 14px;justify-content:center;font-size:15px;margin-top:4px">' + ''.join(
            f'<span style="white-space:nowrap"><i style="display:inline-block;width:14px;height:13px;margin-right:5px;vertical-align:-1px;background:{c};border:1px solid #777"></i>{E(t)}</span>' for c, t in legend) + '</div>'
    out = ''.join(s)
    return hw(cap(title) + out + lg, W) if (title or legend) else out


def climo(temps, rains, title='', W=300, tmin=-30, tmax=40, pmax=700, name=None):
    """기후 그래프: 월평균 기온(선, 왼쪽 ℃) + 월 강수량(막대, 오른쪽 mm)"""
    H = 230; l, r, t, b = 40, 46, 26, 30; pw = W - l - r; ph = H - t - b
    gx = lambda i: l + pw * (i + 0.5) / 12
    gy = lambda v: t + ph * (tmax - v) / (tmax - tmin)
    gp = lambda v: t + ph * (1 - v / pmax)
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:4px auto;background:#fff;font-family:{MJQ}" xmlns="http://www.w3.org/2000/svg">']
    s.append(f'<rect x="{l}" y="{t}" width="{pw}" height="{ph}" fill="none" stroke="#555" stroke-width="1"/>')
    step = 10
    v = tmin
    while v <= tmax:
        y = gy(v); s.append(f'<line x1="{l}" y1="{y:.1f}" x2="{l + pw}" y2="{y:.1f}" stroke="#ddd" stroke-width="0.8"/><text x="{l - 4}" y="{y + 4:.1f}" font-size="12" text-anchor="end" fill="#c0392b">{v}</text>')
        pv = pmax * (v - tmin) / (tmax - tmin)
        s.append(f'<text x="{l + pw + 4}" y="{y + 4:.1f}" font-size="12" fill="#1f5fa8">{pv:.0f}</text>')
        v += step
    bw = pw / 12 * 0.62
    for i, p in enumerate(rains):
        y = gp(min(p, pmax)); s.append(f'<rect x="{gx(i) - bw / 2:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{t + ph - y:.1f}" fill="#7fb2e5" stroke="#1f5fa8" stroke-width="0.6"/>')
    pts = ' '.join(f'{gx(i):.1f},{gy(v):.1f}' for i, v in enumerate(temps))
    s.append(f'<polyline points="{pts}" fill="none" stroke="#c0392b" stroke-width="2.4"/>')
    for i, v in enumerate(temps): s.append(f'<circle cx="{gx(i):.1f}" cy="{gy(v):.1f}" r="2.4" fill="#c0392b"/>')
    for i in range(12):
        if i % 2 == 0 or W >= 340: s.append(f'<text x="{gx(i):.1f}" y="{t + ph + 16}" font-size="12" text-anchor="middle" fill="#333">{i + 1}</text>')
    s.append(f'<text x="{l - 4}" y="{t - 8}" font-size="12.5" text-anchor="end" fill="#c0392b" font-weight="700">(℃)</text>')
    s.append(f'<text x="{l + pw + 2}" y="{t - 8}" font-size="12.5" fill="#1f5fa8" font-weight="700">(mm)</text>')
    s.append(f'<text x="{l + pw / 2:.0f}" y="{H - 2}" font-size="12.5" text-anchor="middle" fill="#333">(월)</text>')
    if name: s.append(f'<text x="{l + 8}" y="{t + 18}" font-size="17" font-weight="900" fill="#111" stroke="#fff" stroke-width="3" paint-order="stroke">{E(name)}</text>')
    s.append('</svg>')
    return hw(cap(title) + ''.join(s), W) if title else ''.join(s)


def climos(items, W=560):
    """기후 그래프 여러 개 나란히: items=[(이름, temps, rains), ...] (폰에서는 두 줄)"""
    cells = ''.join(f'<div style="flex:1 1 250px;max-width:280px">{climo(t, r, W=270, name=n)}</div>' for n, t, r in items)
    return hw(f'<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:4px">{cells}</div>', W)


def ucurve(marks=(), W=460, title='', stage_names=('초기 단계', '가속화 단계', '종착 단계')):
    """도시화 곡선(S자): marks=[(x 0~1, 글자)] 곡선 위 점"""
    H = 250; l, r, t, b = 46, 16, 20, 44; pw = W - l - r; ph = H - t - b
    f = lambda x: 0.08 + 0.8 / (1 + math.exp(-11 * (x - 0.5)))
    P = lambda x: (l + pw * x, t + ph * (1 - f(x)))
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:4px auto;background:#fff;font-family:{MJQ}" xmlns="http://www.w3.org/2000/svg">']
    s.append(f'<line x1="{l}" y1="{t + ph}" x2="{l + pw}" y2="{t + ph}" stroke="#333" stroke-width="1.4"/><line x1="{l}" y1="{t}" x2="{l}" y2="{t + ph}" stroke="#333" stroke-width="1.4"/>')
    for x in (1 / 3, 2 / 3):
        s.append(f'<line x1="{l + pw * x:.0f}" y1="{t}" x2="{l + pw * x:.0f}" y2="{t + ph}" stroke="#999" stroke-dasharray="4 3"/>')
    for i, nm in enumerate(stage_names):
        s.append(f'<text x="{l + pw * (i + 0.5) / 3:.0f}" y="{t + ph + 18}" font-size="14" text-anchor="middle" font-weight="700" fill="#1f3b73">{E(nm)}</text>')
    pts = ' '.join('%.1f,%.1f' % P(i / 60) for i in range(61))
    s.append(f'<polyline points="{pts}" fill="none" stroke="#c0392b" stroke-width="2.6"/>')
    s.append(f'<text x="{l - 6}" y="{t + 8}" font-size="12.5" text-anchor="end">(%)</text><text x="{l - 6}" y="{t + ph * 0.2 + 4:.0f}" font-size="12.5" text-anchor="end">80</text><text x="{l - 6}" y="{t + ph * 0.8 + 4:.0f}" font-size="12.5" text-anchor="end">20</text>')
    s.append(f'<text x="{l + 4}" y="{t + 10}" font-size="13" fill="#333">도시화율</text><text x="{l + pw}" y="{H - 4}" font-size="13" text-anchor="end">시간</text>')
    for x, lab in marks:
        px, py = P(x); s.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="5" fill="#1f3b73"/><text x="{px + 8:.0f}" y="{py - 6:.0f}" font-size="16" font-weight="800" stroke="#fff" stroke-width="3" paint-order="stroke">{E(lab)}</text>')
    s.append('</svg>')
    return hw(cap(title) + ''.join(s), W) if title else ''.join(s)


def _ticks(a, b):
    span = b - a; st = 10 ** math.floor(math.log10(span / 4)); st = st * (5 if span / st > 25 else 2 if span / st > 10 else 1)
    v = math.ceil(a / st) * st; out = []
    while v <= b + 1e-9: out.append(round(v, 6)); v += st
    return out


def scatter(points, xlabel, ylabel, W=420, H=280, xmax=None, ymax=None, title='', xmin=0, ymin=0):
    """산점도: points=[(x,y,글자)]"""
    l, r, t, b = 52, 18, 22, 42; pw = W - l - r; ph = H - t - b
    xmax = xmax or max(p[0] for p in points) * 1.15; ymax = ymax or max(p[1] for p in points) * 1.15
    gx = lambda v: l + pw * (v - xmin) / (xmax - xmin); gy = lambda v: t + ph * (1 - (v - ymin) / (ymax - ymin))
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:4px auto;background:#fff;font-family:{MJQ}" xmlns="http://www.w3.org/2000/svg">']
    s.append(f'<line x1="{l}" y1="{t + ph}" x2="{l + pw}" y2="{t + ph}" stroke="#333" stroke-width="1.4"/><line x1="{l}" y1="{t}" x2="{l}" y2="{t + ph}" stroke="#333" stroke-width="1.4"/>')
    s.append(f'<text x="{l + pw}" y="{H - 6}" font-size="13" text-anchor="end">{E(xlabel)}</text><text x="{l + 4}" y="{t - 6}" font-size="13">{E(ylabel)}</text>')
    for v in _ticks(xmin, xmax): s.append(f'<line x1="{gx(v):.0f}" y1="{t + ph}" x2="{gx(v):.0f}" y2="{t + ph + 4}" stroke="#333"/><text x="{gx(v):.0f}" y="{t + ph + 17}" font-size="12" text-anchor="middle">{v:g}</text>')
    for v in _ticks(ymin, ymax): s.append(f'<line x1="{l - 4}" y1="{gy(v):.0f}" x2="{l}" y2="{gy(v):.0f}" stroke="#333"/><text x="{l - 6}" y="{gy(v) + 4:.0f}" font-size="12" text-anchor="end">{v:g}</text>')
    for x, y, lab in points:
        s.append(f'<circle cx="{gx(x):.0f}" cy="{gy(y):.0f}" r="5" fill="#1f5fa8"/><text x="{gx(x) + 8:.0f}" y="{gy(y) + 5:.0f}" font-size="15" font-weight="800" stroke="#fff" stroke-width="3" paint-order="stroke">{E(lab)}</text>')
    s.append('</svg>')
    return hw(cap(title) + ''.join(s), W) if title else ''.join(s)


def pyramid(male, female, W=300, title='', name=None, groups=None, unit='%'):
    """인구 피라미드: male/female = 연령층 아래→위 비율 목록(같은 길이)"""
    n = len(male); H = 40 + n * 14; c = W / 2; mx = max(max(male), max(female)) * 1.1; hw_ = W / 2 - 34
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:4px auto;background:#fff;font-family:{MJQ}" xmlns="http://www.w3.org/2000/svg">']
    for i in range(n):
        y = H - 24 - (i + 1) * 14
        wm = hw_ * male[i] / mx; wf = hw_ * female[i] / mx
        s.append(f'<rect x="{c - 12 - wm:.1f}" y="{y:.1f}" width="{wm:.1f}" height="12.5" fill="#7fb2e5" stroke="#1f5fa8" stroke-width="0.5"/>')
        s.append(f'<rect x="{c + 12:.1f}" y="{y:.1f}" width="{wf:.1f}" height="12.5" fill="#f2a7a0" stroke="#b03a2e" stroke-width="0.5"/>')
        if i % 2 == 0: s.append(f'<text x="{c}" y="{y + 10:.1f}" font-size="9.5" text-anchor="middle" fill="#444">{(groups[i] if groups else i * 5)}</text>')
    s.append(f'<text x="{c - 40}" y="{H - 6}" font-size="13" text-anchor="middle" font-weight="700" fill="#1f5fa8">남</text><text x="{c + 40}" y="{H - 6}" font-size="13" text-anchor="middle" font-weight="700" fill="#b03a2e">여</text>')
    if name: s.append(f'<text x="8" y="20" font-size="17" font-weight="900">{E(name)}</text>')
    s.append('</svg>')
    return hw(cap(title) + ''.join(s), W) if title else ''.join(s)


def pyramids(items, W=560):
    """items=[(이름, male, female)] 나란히"""
    cells = ''.join(f'<div style="flex:1 1 240px;max-width:270px">{pyramid(m, f, W=260, name=n)}</div>' for n, m, f in items)
    return hw(f'<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:4px">{cells}</div>', W)


def side(*figs, W=560):
    """작은 그림 여러 개 나란히(폰에서는 줄바꿈): figs=[(라벨, html)]"""
    cells = ''.join(f'<div style="flex:1 1 240px;max-width:280px;text-align:center"><div style="font-weight:800;font-size:16px">{E(a)}</div>{b}</div>' for a, b in figs)
    return hw(f'<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">{cells}</div>', W)


# ── 기후 지역 지도(쾨펜 기후 구분 5그룹) ─────────────────
# 자료: Kottek et al.(2006) 쾨펜-가이거 기후 구분(FlightGear fgdata Geodata/koppen-geiger.png 빨간 채널) → data/kg_groups.png (0.25°, 값/40 = 1열대 2건조 3온대 4냉대 5한대)
CLC = {1: '#f08a7e', 2: '#f6d36b', 3: '#9fd18b', 4: '#8fb3e6', 5: '#c9c9d9'}
CLN = {1: '열대 기후', 2: '건조 기후', 3: '온대 기후', 4: '냉대 기후', 5: '한대 기후'}
_KG = None


def climap(name='world', dots=(), labels=(), title='', W=520, legend=True, lat_lines=True, show=(1, 2, 3, 4, 5), hide_names=False, letters=None):
    """세계 기후 지역 지도. show: 칠할 기후 그룹, letters: {그룹: '(가)'} 범례에 기후 이름 대신 기호"""
    global _KG
    import base64, io
    import numpy as np
    from PIL import Image
    if _KG is None: _KG = np.array(Image.open(os.path.join(HD, 'data/kg_groups.png'))) // 40
    bb = WB[name]; Pj, Hh = _wproj(bb, W)
    x0, x1, y0, y1 = bb; c = math.cos(math.radians((y0 + y1) / 2)) if bb != WB['world'] else 0.8
    k = W / ((x1 - x0) * c)
    S = 1.5  # 1.5배 해상도
    xs = (np.arange(W * S) + 0.5) / S; ys = (np.arange(Hh * S) + 0.5) / S
    lon = x0 + xs / (c * k); lat = y1 - ys / k
    ci = np.clip(((lon + 180) * 4).astype(int), 0, 1439); ri = np.clip(((90 - lat) * 4).astype(int), 0, 719)
    gg = _KG[ri[:, None], ci[None, :]]
    rgba = np.zeros(gg.shape + (4,), np.uint8)
    for g, col in CLC.items():
        if g not in show: continue
        rr, gr, bl = int(col[1:3], 16), int(col[3:5], 16), int(col[5:7], 16)
        rgba[gg == g] = (rr, gr, bl, 255)
    buf = io.BytesIO(); Image.fromarray(rgba, 'RGBA').quantize(colors=8, method=Image.Quantize.FASTOCTREE).save(buf, 'PNG', optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode()
    paths = _wpaths(name, W)
    uid = str(zlib.crc32(repr((name, dots, labels, title)).encode()) % 10 ** 6)
    s = [f'<svg viewBox="0 0 {W} {Hh}" width="100%" style="max-width:{W}px;display:block;margin:6px auto;background:#dcecf7;border-radius:8px;font-family:{MJQ}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">']
    s.append(''.join(f'<path d="{d}" fill="#f3efe4" stroke="none"/>' for d in paths.values()))
    s.append(f'<image x="0" y="0" width="{W}" height="{Hh}" preserveAspectRatio="none" href="data:image/png;base64,{b64}"/>')
    s.append(''.join(f'<path d="{d}" fill="none" stroke="#6d6655" stroke-width="0.45"/>' for d in paths.values()))
    if lat_lines:
        for la, nm in ((23.4, '북회귀선'), (0, '적도'), (-23.4, '남회귀선')):
            if not (bb[2] < la < bb[3]): continue
            y = Pj(0, la)[1]
            s.append(f'<line x1="0" y1="{y:.0f}" x2="{W}" y2="{y:.0f}" stroke="#2c4f7a" stroke-width="0.9" stroke-dasharray="5 4"/>'
                     f'<text x="{W - 4}" y="{y - 3:.0f}" font-size="12.5" text-anchor="end" fill="#1f3b73" font-weight="700">{nm}</text>')
    for lb in labels:
        lon_, lat_, t = lb[:3]; fs = lb[3] if len(lb) > 3 else 15
        x, y = Pj(lon_, lat_)
        s.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{fs}" font-weight="800" text-anchor="middle" fill="#222" stroke="#fff" stroke-width="3" paint-order="stroke">{E(t)}</text>')
    for d in dots:
        lon_, lat_, t = d[:3]; dx, dy = (d[3], d[4]) if len(d) > 4 else (6, 5)
        x, y = Pj(lon_, lat_)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4.2" fill="#c0392b" stroke="#fff" stroke-width="1.3"/>')
        if t: s.append(f'<text x="{x + dx:.0f}" y="{y + dy:.0f}" font-size="16" font-weight="900" text-anchor="{"start" if dx >= 0 else "end"}" fill="#111" stroke="#fff" stroke-width="3.2" paint-order="stroke">{E(t)}</text>')
    s.append('</svg>')
    lg = ''
    if legend:
        items = [(CLC[g], (letters or {}).get(g, CLN[g])) for g in show]
        lg = '<div style="display:flex;flex-wrap:wrap;gap:4px 14px;justify-content:center;font-size:15px;margin-top:4px">' + ''.join(
            f'<span style="white-space:nowrap"><i style="display:inline-block;width:14px;height:13px;margin-right:5px;vertical-align:-1px;background:{c_};border:1px solid #777"></i>{E(t)}</span>' for c_, t in items) + '</div>'
    return hw(cap(title) + ''.join(s) + lg, W)


def pie(items, title='', W=300, r=88, center=None, unit='%'):
    """원그래프: items=[(이름, 값, 색)]"""
    H = 2 * r + 40; cx = W / 2; cy = r + 20; tot = sum(v for _, v, _ in items); a = -math.pi / 2
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:4px auto;background:#fff;font-family:{MJQ}" xmlns="http://www.w3.org/2000/svg">']
    lab = []; small = []
    for nm, v, col in items:
        da = 2 * math.pi * v / tot; b = a + da
        x0_, y0_ = cx + r * math.cos(a), cy + r * math.sin(a); x1_, y1_ = cx + r * math.cos(b), cy + r * math.sin(b)
        s.append(f'<path d="M{cx},{cy} L{x0_:.1f},{y0_:.1f} A{r},{r} 0 {1 if da > math.pi else 0} 1 {x1_:.1f},{y1_:.1f} Z" fill="{col}" stroke="#fff" stroke-width="1.5"/>')
        m = (a + b) / 2; big = v / tot > 0.08; rr = r * (0.62 if big else 1.0)
        if not big:
            small.append((math.cos(m) >= -0.6, cy + (r + 8) * math.sin(m), cx + r * math.cos(m), cy + r * math.sin(m), f'{E(nm)} {v:g}{unit}'))
            a = b; continue
        lab.append(f'<text x="{cx + rr * math.cos(m):.0f}" y="{cy + rr * math.sin(m) - 2:.0f}" font-size="13.5" font-weight="800" text-anchor="middle" fill="#111" stroke="#fff" stroke-width="2.6" paint-order="stroke">{E(nm)}</text>'
                   f'<text x="{cx + rr * math.cos(m):.0f}" y="{cy + rr * math.sin(m) + 13:.0f}" font-size="12.5" text-anchor="middle" fill="#111" stroke="#fff" stroke-width="2.6" paint-order="stroke">{v:g}{unit}</text>')
        a = b
    for side in (True, False):
        ls = sorted([x for x in small if x[0] == side], key=lambda x: x[1]); last = -99
        for _, ly, px, py, t in ls:
            ly = max(ly, last + 16); last = ly; lx = cx + (r + 14) * (1 if side else -1)
            lab.append(f'<path d="M{px:.0f},{py:.0f} L{lx:.0f},{ly:.0f}" stroke="#777" stroke-width="0.8" fill="none"/><text x="{lx + (3 if side else -3):.0f}" y="{ly + 4:.0f}" font-size="12.5" font-weight="700" text-anchor="{"start" if side else "end"}" fill="#111">{t}</text>')
    s += lab
    if center: s.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.34:.0f}" fill="#fff"/><text x="{cx}" y="{cy + 5}" font-size="14" font-weight="800" text-anchor="middle">{E(center)}</text>')
    s.append('</svg>')
    return hw(cap(title) + ''.join(s), W) if title else ''.join(s)


def pies(items, W=560):
    """원그래프 나란히: items=[(라벨, [(이름,값,색)...])]"""
    cells = ''.join(f'<div style="flex:1 1 240px;max-width:280px;text-align:center"><div style="font-weight:800;font-size:16px">{E(a)}</div>{pie(b, W=270, r=80)}</div>' for a, b in items)
    return hw(f'<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">{cells}</div>', W)


# ── 문화권·종교 지도: 나라 칠하기 ─────────────────
CUL = {
 '동아시아': 'CHN KOR PRK JPN MNG TWN'.split(),
 '동남아시아': 'VNM LAO KHM THA MMR MYS SGP IDN PHL BRN TLS'.split(),
 '남부 아시아': 'IND PAK BGD NPL BTN LKA'.split(),
 '건조': 'SAU YEM OMN ARE QAT BHR KWT IRQ IRN SYR JOR ISR PSE LBN TUR AFG EGY LBY TUN DZA MAR SAH MRT MLI NER TCD SDN KAZ UZB TKM KGZ TJK AZE'.split(),
 '유럽': 'GBR IRL FRA DEU NLD BEL LUX CHE AUT ITA ESP PRT GRC NOR SWE FIN DNK ISL POL CZE SVK HUN SVN HRV BIH SRB MNE MKD ALB BGR ROU MDA UKR BLR LTU LVA EST RUS GEO ARM CYP KOS'.split(),
 '아프리카': 'NGA GHA CIV SEN GIN SLE LBR BFA TGO BEN CMR CAF COD COG GAB GNQ AGO ZMB ZWE MOZ MWI TZA KEN UGA RWA BDI ETH ERI DJI SOM SSD NAM BWA ZAF LSO SWZ MDG GMB GNB'.split(),
 '앵글로아메리카': 'USA CAN'.split(),
 '라틴 아메리카': 'MEX GTM BLZ HND SLV NIC CRI PAN CUB DOM HTI JAM COL VEN GUY SUR ECU PER BOL BRA PRY URY ARG CHL PRI'.split(),
 '오세아니아': 'AUS NZL PNG FJI SLB VUT NCL'.split(),
 '북극': ['GRL'],
}
CULC = {'동아시아': '#f7c4a5', '동남아시아': '#f3a6b5', '남부 아시아': '#e6b3e0', '건조': '#f4dc8c', '유럽': '#a9c8ef', '아프리카': '#c5a88a',
        '앵글로아메리카': '#a7dfd0', '라틴 아메리카': '#b9e39b', '오세아니아': '#d7c9f2', '북극': '#e3e8ee'}


def culmap(letters=None, title='', W=520, legend=True, show=None, dots=(), labels=()):
    """세계 문화권 지도. letters: {문화권: 'A'} 이면 이름 대신 기호를 지도 위에 표시"""
    POS = {'동아시아': (110, 36), '동남아시아': (108, 8), '남부 아시아': (79, 22), '건조': (30, 26), '유럽': (20, 52), '아프리카': (22, -6),
           '앵글로아메리카': (-100, 48), '라틴 아메리카': (-60, -12), '오세아니아': (135, -25), '북극': (-42, 68)}
    sh = show or list(CUL)
    groups = {CULC[k]: CUL[k] for k in sh}
    lab = list(labels)
    for k in sh:
        t = (letters or {}).get(k, k if not letters else None)
        if t: lab.append((*POS[k], t, 15 if not letters else 18))
    lg = [(CULC[k], k) for k in sh] if (legend and not letters) else None
    return wmap('world', groups=groups, labels=lab, dots=dots, title=title, W=W, legend=lg)


REL = {'크리스트교': ('#a9c8ef', 'USA CAN MEX GTM BLZ HND SLV NIC CRI PAN CUB DOM HTI JAM COL VEN GUY SUR ECU PER BOL BRA PRY URY ARG CHL GBR IRL FRA DEU NLD BEL LUX CHE AUT ITA ESP PRT GRC NOR SWE FIN DNK ISL POL CZE SVK HUN SVN HRV SRB MNE MKD BGR ROU MDA UKR BLR LTU LVA EST RUS GEO ARM CYP AUS NZL PNG PHL COD COG AGO ZMB ZWE MOZ MWI KEN UGA RWA BDI NAM BWA ZAF LSO SWZ MDG GAB CAF CMR GHA SSD GRL'.split()),
       '이슬람교': ('#9fd18b', 'SAU YEM OMN ARE QAT BHR KWT IRQ IRN SYR JOR LBN TUR AFG PAK BGD IDN MYS BRN EGY LBY TUN DZA MAR SAH MRT MLI NER TCD SDN SOM DJI KAZ UZB TKM KGZ TJK AZE SEN GIN GMB SLE BFA ALB KOS BIH'.split()),
       '힌두교': ('#f4a6a0', 'IND NPL'.split()),
       '불교': ('#f6d36b', 'THA MMR LAO KHM LKA BTN MNG'.split())}


def relmap(letters=None, title='', W=520, legend=True, dots=(), labels=()):
    """세계 주요 종교 분포(나라별 주된 종교, 단순화). letters: {종교: 'A'}"""
    groups = {c: l for c, l in REL.values()}
    lg = [(c, (letters or {}).get(k, k)) for k, (c, l) in REL.items()] if legend else None
    if lg is not None: lg.append(('#eee8da', '기타'))
    return wmap('world', groups=groups, labels=labels, dots=dots, title=title, W=W, legend=lg)


def lchart(series, xs, ymax=None, ymin=0, unit='', title='', W=440, H=250, kind='line', vals=True, legend=None):
    """꺾은선/막대 그래프: series=[(이름, 색, [값...])], kind='line'|'bar'|'mix'(첫 계열 막대, 나머지 선)"""
    l, r, t, b = 46, 14, 26, 34; pw = W - l - r; ph = H - t - b
    allv = [v for _, _, vs in series for v in vs if v is not None]
    ymax = ymax if ymax is not None else max(allv) * 1.15
    gx = lambda i: l + pw * (i + 0.5) / len(xs); gy = lambda v: t + ph * (1 - (v - ymin) / (ymax - ymin))
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:4px auto;background:#fff;font-family:{MJQ}" xmlns="http://www.w3.org/2000/svg">']
    for v in _ticks(ymin, ymax):
        y = gy(v); s.append(f'<line x1="{l}" y1="{y:.1f}" x2="{l + pw}" y2="{y:.1f}" stroke="#e2e2e2"/><text x="{l - 5}" y="{y + 4:.1f}" font-size="12.5" text-anchor="end" fill="#333">{v:g}</text>')
    s.append(f'<line x1="{l}" y1="{t + ph}" x2="{l + pw}" y2="{t + ph}" stroke="#333" stroke-width="1.3"/><line x1="{l}" y1="{t}" x2="{l}" y2="{t + ph}" stroke="#333" stroke-width="1.3"/>')
    for i, x in enumerate(xs): s.append(f'<text x="{gx(i):.1f}" y="{t + ph + 17}" font-size="12.5" text-anchor="middle" fill="#333">{E(str(x))}</text>')
    if unit: s.append(f'<text x="{l - 4}" y="{t - 9}" font-size="12.5" text-anchor="end" fill="#333">({E(unit)})</text>')
    nb = sum(1 for si in range(len(series)) if kind == 'bar' or (kind == 'mix' and si == 0))
    bw = pw / len(xs) * 0.7 / max(1, nb); bi = 0
    for si, (nm, col, vs) in enumerate(series):
        if kind == 'bar' or (kind == 'mix' and si == 0):
            for i, v in enumerate(vs):
                if v is None: continue
                x = gx(i) - bw * nb / 2 + bw * bi; y = gy(v)
                s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{gy(ymin) - y:.1f}" fill="{col}" stroke="#444" stroke-width="0.5"/>')
                if vals: s.append(f'<text x="{x + bw / 2:.1f}" y="{y - 3:.1f}" font-size="11.5" text-anchor="middle" fill="#222">{v:g}</text>')
            bi += 1
        else:
            pts = ' '.join(f'{gx(i):.1f},{gy(v):.1f}' for i, v in enumerate(vs) if v is not None)
            s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.4"/>')
            for i, v in enumerate(vs):
                if v is None: continue
                s.append(f'<circle cx="{gx(i):.1f}" cy="{gy(v):.1f}" r="3" fill="{col}"/>')
                if vals: s.append(f'<text x="{gx(i):.1f}" y="{gy(v) - 7:.1f}" font-size="11.5" text-anchor="middle" fill="#222" stroke="#fff" stroke-width="2.5" paint-order="stroke">{v:g}</text>')
    s.append('</svg>')
    lg = ''
    if len(series) > 1 or legend:
        lg = '<div style="display:flex;flex-wrap:wrap;gap:4px 14px;justify-content:center;font-size:14.5px">' + ''.join(
            f'<span style="white-space:nowrap"><i style="display:inline-block;width:14px;height:10px;margin-right:5px;background:{c};border:1px solid #777"></i>{E(n)}</span>' for n, c, _ in series) + '</div>'
    return hw(cap(title) + ''.join(s) + lg, W)


def house(kind, label=None, W=170):
    """전통 가옥 그림: stilt(고상 가옥) mud(흙벽돌 평지붕) igloo(이글루) log(통나무집) white(지중해 흰 벽 집) ger(게르) steep(급경사 지붕 집) yurt=ger"""
    H = 130; g = []
    sky = '<rect width="170" height="130" fill="#eaf4fb"/>'
    if kind == 'stilt':
        g = [sky, '<rect y="112" width="170" height="18" fill="#7fb07a"/>', '<path d="M0,118 Q40,112 85,118 T170,118 V130 H0Z" fill="#6aa6c9"/>',
             *[f'<rect x="{x}" y="70" width="5" height="50" fill="#6b4a2b"/>' for x in (40, 70, 100, 125)],
             '<rect x="32" y="62" width="104" height="10" fill="#8a6239"/>', '<rect x="40" y="40" width="88" height="24" fill="#c69c6d" stroke="#6b4a2b"/>',
             '<path d="M22,44 L84,8 L146,44Z" fill="#b8a05a" stroke="#6b5a2a"/>', *[f'<line x1="{x}" y1="44" x2="{84 + (x - 84) * 0.1:.0f}" y2="10" stroke="#8b7a3a" stroke-width="0.8"/>' for x in range(30, 146, 10)],
             '<rect x="76" y="48" width="14" height="16" fill="#5a3a1a"/>', '<path d="M136,72 L150,112" stroke="#6b4a2b" stroke-width="3"/>', *[f'<line x1="{136 + i * 3}" y1="{80 + i * 8}" x2="{142 + i * 3}" y2="{80 + i * 8}" stroke="#6b4a2b" stroke-width="2"/>' for i in range(4)],
             '<path d="M150,30 q8,-12 16,0 M156,30 v30" stroke="#2f7a3a" stroke-width="3" fill="none"/>']
    elif kind == 'mud':
        g = ['<rect width="170" height="130" fill="#fbeccd"/>', '<circle cx="145" cy="22" r="12" fill="#f5b120"/>', '<rect y="108" width="170" height="22" fill="#e2c084"/>',
             '<rect x="20" y="58" width="80" height="52" fill="#c98f55" stroke="#8a5a2a"/>', '<rect x="90" y="72" width="62" height="38" fill="#d2a066" stroke="#8a5a2a"/>',
             '<rect x="16" y="54" width="88" height="6" fill="#a8703c"/>', '<rect x="86" y="68" width="70" height="6" fill="#a8703c"/>',
             '<rect x="35" y="70" width="10" height="8" fill="#5a3a1a"/>', '<rect x="70" y="70" width="10" height="8" fill="#5a3a1a"/>', '<path d="M52,110 v-20 a8,8 0 0 1 16,0 v20Z" fill="#5a3a1a"/>',
             *[f'<line x1="20" y1="{y}" x2="100" y2="{y}" stroke="#b07a45" stroke-width="0.6"/>' for y in range(64, 108, 8)]]
    elif kind == 'igloo':
        g = ['<rect width="170" height="130" fill="#dde9f5"/>', '<rect y="100" width="170" height="30" fill="#ffffff"/>',
             '<path d="M25,105 A60,60 0 0 1 145,105Z" fill="#f8fbff" stroke="#9bb3cc" stroke-width="1.5"/>',
             *[f'<path d="M{85 - r},105 A{r},{r} 0 0 1 {85 + r},105" fill="none" stroke="#b5c8dc" stroke-width="1"/>' for r in (45, 30)],
             '<path d="M30,90 H140 M40,72 H130 M58,58 H112" stroke="#b5c8dc"/>', '<path d="M112,105 v-18 a14,14 0 0 1 28,0 v18Z" fill="#f8fbff" stroke="#9bb3cc"/>', '<path d="M118,105 v-14 a8,8 0 0 1 16,0 v14Z" fill="#3a4a5a"/>']
    elif kind == 'log':
        g = [sky, '<rect y="108" width="170" height="22" fill="#e9eef2"/>', *[f'<path d="M{x},108 l10,-40 l10,40Z" fill="#2f5d3a"/>' for x in (2, 140, 150)],
             *[f'<rect x="30" y="{y}" width="110" height="8" rx="4" fill="{c}" stroke="#5a3a1a" stroke-width="0.6"/>' for y, c in zip(range(60, 108, 8), ['#9a6a3a', '#8a5a2a'] * 4)],
             '<path d="M20,62 L85,22 L150,62Z" fill="#5a3a2a" stroke="#3a2a1a"/>', '<path d="M20,62 L85,22 L150,62" fill="none" stroke="#fff" stroke-width="4" opacity="0.8"/>', '<rect x="60" y="74" width="16" height="14" fill="#f3d27a" stroke="#5a3a1a"/>', '<rect x="95" y="78" width="16" height="30" fill="#4a2a1a"/>', '<rect x="115" y="30" width="10" height="20" fill="#6a4a3a"/>']
    elif kind == 'white':
        g = ['<rect width="170" height="130" fill="#d6ecff"/>', '<rect y="100" width="170" height="30" fill="#2a7fc0"/>', '<circle cx="148" cy="20" r="11" fill="#f5c020"/>',
             '<rect x="18" y="52" width="70" height="50" fill="#fff" stroke="#b8c4cc"/>', '<rect x="80" y="64" width="64" height="38" fill="#fff" stroke="#b8c4cc"/>', '<path d="M90,64 A22,22 0 0 1 134,64Z" fill="#1f5fa8"/>',
             '<rect x="32" y="64" width="10" height="12" fill="#1f5fa8"/>', '<rect x="62" y="64" width="10" height="12" fill="#1f5fa8"/>', '<rect x="105" y="80" width="14" height="22" fill="#1f5fa8"/>', '<rect x="44" y="84" width="14" height="18" fill="#1f5fa8"/>']
    elif kind in ('ger', 'yurt'):
        g = [sky, '<rect y="100" width="170" height="30" fill="#a9c97a"/>', '<rect x="35" y="66" width="100" height="40" fill="#f4f0e4" stroke="#8a7a5a"/>',
             '<path d="M30,68 Q85,20 140,68Z" fill="#f8f5ea" stroke="#8a7a5a"/>', '<path d="M35,80 H135 M35,94 H135" stroke="#c0392b" stroke-width="2"/>', '<rect x="76" y="80" width="18" height="26" fill="#c0392b" stroke="#7a1a1a"/>', '<circle cx="85" cy="38" r="5" fill="#8a7a5a"/>',
             '<ellipse cx="150" cy="108" rx="10" ry="5" fill="#fff"/><circle cx="160" cy="104" r="3" fill="#fff"/>']
    elif kind == 'steep':
        g = [sky, '<rect y="108" width="170" height="22" fill="#fff"/>', '<rect x="40" y="70" width="90" height="40" fill="#d8b98a" stroke="#6b4a2b"/>', '<path d="M30,72 L85,10 L140,72Z" fill="#6b4a2b"/>', '<path d="M38,66 L85,14 L132,66" fill="none" stroke="#fff" stroke-width="5"/>', '<rect x="78" y="86" width="14" height="24" fill="#4a2a1a"/>']
    svg = f'<svg viewBox="0 0 170 {H}" width="100%" style="max-width:{W}px;display:block;margin:2px auto;border-radius:6px;border:1px solid #bbb" xmlns="http://www.w3.org/2000/svg">' + ''.join(g) + '</svg>'
    lab = f'<div style="text-align:center;font-weight:800;font-size:15px;margin-top:2px">{E(label)}</div>' if label else ''
    return f'<div style="display:inline-block;width:{W}px;max-width:100%;vertical-align:top">{svg}{lab}</div>'


def houses(items, W=560):
    """가옥 그림 여러 개: items=[(kind, 라벨)]"""
    cells = ''.join(f'<div style="flex:0 1 150px">{house(k, l, W=150)}</div>' for k, l in items)
    return hw(f'<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:8px">{cells}</div>', W)


def stackbar(rows, cats, title='', W=520, unit='', total=None):
    """가로 누적 막대: rows=[(라벨, [값...])], cats=[(이름, 색)] — 칸 안에 값 표시"""
    l, r = 70, 12; bh = 26; gap = 10; t = 8; H = t + len(rows) * (bh + gap) + 4; pw = W - l - r
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:4px auto;background:#fff;font-family:{MJQ}" xmlns="http://www.w3.org/2000/svg">']
    for i, (lab, vs) in enumerate(rows):
        y = t + i * (bh + gap); tot = total or sum(vs); x = l
        s.append(f'<text x="{l - 6}" y="{y + bh / 2 + 5:.0f}" font-size="13.5" font-weight="700" text-anchor="end">{E(lab)}</text>')
        for v, (nm, c) in zip(vs, cats):
            w = pw * v / tot
            s.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{bh}" fill="{c}" stroke="#fff" stroke-width="1"/>')
            if w > 22: s.append(f'<text x="{x + w / 2:.1f}" y="{y + bh / 2 + 5:.0f}" font-size="12.5" text-anchor="middle" fill="#111">{v:g}</text>')
            x += w
    s.append('</svg>')
    lg = '<div style="display:flex;flex-wrap:wrap;gap:4px 14px;justify-content:center;font-size:14.5px">' + ''.join(
        f'<span style="white-space:nowrap"><i style="display:inline-block;width:14px;height:10px;margin-right:5px;background:{c};border:1px solid #777"></i>{E(n)}</span>' for n, c in cats) + (f'<span>(단위: {E(unit)})</span>' if unit else '') + '</div>'
    return hw(cap(title) + ''.join(s) + lg, W)


def clock(h, m, title='', W=260, zones=True, label=None):
    """환경 위기 시계 같은 시계 그림"""
    R = 100; cx = cy = 120; s = [f'<svg viewBox="0 0 240 240" width="100%" style="max-width:{W}px;display:block;margin:4px auto;font-family:{MJQ}" xmlns="http://www.w3.org/2000/svg">']
    if zones:
        for a0, a1, c in ((0, 90, '#cfe8c4'), (90, 180, '#fff0b3'), (180, 270, '#ffd2a6'), (270, 360, '#f5a3a3')):
            p0 = (cx + R * math.sin(math.radians(a0)), cy - R * math.cos(math.radians(a0))); p1 = (cx + R * math.sin(math.radians(a1)), cy - R * math.cos(math.radians(a1)))
            s.append(f'<path d="M{cx},{cy} L{p0[0]:.1f},{p0[1]:.1f} A{R},{R} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}Z" fill="{c}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#333" stroke-width="3"/>')
    for k in range(12):
        a = math.radians(k * 30); s.append(f'<text x="{cx + 84 * math.sin(a):.1f}" y="{cy - 84 * math.cos(a) + 5:.1f}" font-size="14" font-weight="700" text-anchor="middle">{k or 12}</text>')
    ha = math.radians((h % 12 + m / 60) * 30); ma = math.radians(m * 6)
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 50 * math.sin(ha):.1f}" y2="{cy - 50 * math.cos(ha):.1f}" stroke="#222" stroke-width="6" stroke-linecap="round"/>')
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 74 * math.sin(ma):.1f}" y2="{cy - 74 * math.cos(ma):.1f}" stroke="#c0392b" stroke-width="3.5" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="5" fill="#222"/>')
    if label: s.append(f'<text x="{cx}" y="{cy + 40}" font-size="15" font-weight="800" text-anchor="middle" fill="#7a1a1a">{E(label)}</text>')
    s.append('</svg>')
    return hw(cap(title) + ''.join(s), W) if title else ''.join(s)
