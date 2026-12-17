"""고2 생명과학·지구과학 새 그림(교과서풍). 모든 함수는 svg 문자열."""
import math
from ethfig import svg, T, L, C, R, P, esc, INK, RED, BLU, GRY, GRN, NAVY

def LG(id_, c1, c2, vert=True):
    x2, y2 = ('0', '1') if vert else ('1', '0')
    return f"<linearGradient id='{id_}' x1='0' y1='0' x2='{x2}' y2='{y2}'><stop offset='0' stop-color='{c1}'/><stop offset='1' stop-color='{c2}'/></linearGradient>"
def RG(id_, c1, c2):
    return f"<radialGradient id='{id_}' cx='40%' cy='35%' r='70%'><stop offset='0' stop-color='{c1}'/><stop offset='1' stop-color='{c2}'/></radialGradient>"
_n = [0]
def uid(p='g'):
    _n[0] += 1; return f'{p}{_n[0]}'
def frame(W, H, fill='#fff'):
    return R(1, 1, W - 2, H - 2, fill, '#d9d2c0', 1.2, 10)
def tag(x, y, s, c='#7a3fd1', size=14):
    w = max(22, len(s) * size * 0.62 + 10)
    return R(x - w / 2, y - 11, w, 22, '#fff', c, 1.6, 11) + T(x, y + 1, esc(s), size, c, w='800')
def lead(x1, y1, x2, y2, s, a='start', c=INK, size=12.5):
    dx = 4 if a == 'start' else -4
    return L(x1, y1, x2, y2, '#555', 1) + C(x1, y1, 1.8, '#555', '#555', 0) + T(x2 + dx, y2, esc(s), size, c, a, '700')
def arrow(x1, y1, x2, y2, c=INK, sw=2, dash=''):
    return L(x1, y1, x2, y2, c, sw, 'k' if c == INK else 'r', dash)

# ---------- 세포·바이러스 아이콘 ----------
def animal_cell(cx, cy, r=46, label=None):
    g = uid('ac'); d = f"<defs>{RG(g, '#fff3e6', '#f6c9a0')}</defs>"
    b = d + P(f'M{cx-r},{cy} C{cx-r},{cy-r*0.9} {cx-r*0.3},{cy-r*1.05} {cx+r*0.2},{cy-r} C{cx+r},{cy-r*0.9} {cx+r*1.05},{cy-r*0.2} {cx+r*0.95},{cy+r*0.3} C{cx+r*0.8},{cy+r} {cx-r*0.2},{cy+r*1.02} {cx-r*0.7},{cy+r*0.7} C{cx-r},{cy+r*0.45} {cx-r},{cy+r*0.2} {cx-r},{cy} Z', '#c0763b', 2, f'url(#{g})')
    b += C(cx + r * 0.05, cy - r * 0.05, r * 0.33, '#c9a7e8', '#7b4fb0', 1.6) + C(cx + r * 0.12, cy - r * 0.1, r * 0.1, '#7b4fb0', 'none', 0)
    for (dx, dy, a) in [(-0.55, 0.35, 20), (0.5, 0.45, -30), (0.55, -0.45, 60)]:
        x, y = cx + dx * r, cy + dy * r
        b += f"<ellipse cx='{x:.1f}' cy='{y:.1f}' rx='{r*0.2:.1f}' ry='{r*0.09:.1f}' transform='rotate({a} {x:.1f} {y:.1f})' fill='#f4a6a6' stroke='#b94a48' stroke-width='1.2'/>"
    for (dx, dy) in [(-0.4, -0.5), (-0.2, 0.6), (0.3, 0.15), (-0.62, -0.05)]:
        b += C(cx + dx * r, cy + dy * r, 2.2, '#5d4037', 'none', 0)
    if label: b += T(cx, cy + r + 16, esc(label), 13, NAVY, w='800')
    return b
def plant_cell(cx, cy, w=96, h=76, label=None):
    g = uid('pc'); b = f"<defs>{LG(g, '#effbe8', '#cfeec0')}</defs>"
    b += R(cx - w / 2, cy - h / 2, w, h, '#a5d68a', '#3f7d2a', 3, 8) + R(cx - w / 2 + 4, cy - h / 2 + 4, w - 8, h - 8, f'url(#{g})', '#6aa84f', 1.2, 6)
    b += R(cx - w * 0.18, cy - h * 0.28, w * 0.5, h * 0.55, '#e6f4ff', '#7fb3d5', 1.2, 14)
    b += C(cx - w * 0.3, cy - h * 0.1, h * 0.14, '#c9a7e8', '#7b4fb0', 1.4)
    for (dx, dy) in [(-0.33, 0.28), (0.38, -0.3), (0.38, 0.3), (-0.05, 0.36)]:
        x, y = cx + dx * w, cy + dy * h
        b += f"<ellipse cx='{x:.1f}' cy='{y:.1f}' rx='{w*0.07:.1f}' ry='{h*0.06:.1f}' fill='#4caf50' stroke='#2e7d32' stroke-width='1'/>"
    if label: b += T(cx, cy + h / 2 + 16, esc(label), 13, NAVY, w='800')
    return b
def phage(cx, cy, s=1.0, label=None, dna=True):
    """박테리오파지: 정이십면체 머리(단백질 껍질) + 핵산 + 꼬리 + 꼬리 섬유."""
    hx, hy = cx, cy - 26 * s; r = 20 * s
    pts = ' '.join(f'{hx + r*math.cos(math.pi/6 + k*math.pi/3):.1f},{hy + r*math.sin(math.pi/6 + k*math.pi/3):.1f}' for k in range(6))
    b = f"<polygon points='{pts}' fill='#dbe9ff' stroke='#2f6fd1' stroke-width='{2*s:.1f}'/>"
    b += L(hx - r * 0.86, hy, hx + r * 0.86, hy, '#2f6fd1', 1 * s) + L(hx, hy - r, hx - r * 0.86, hy + r / 2, '#9bb8e8', 0.8) + L(hx, hy - r, hx + r * 0.86, hy + r / 2, '#9bb8e8', 0.8)
    if dna: b += P(f'M{hx-10*s},{hy-6*s} q5,-8 10,0 t10,0 M{hx-9*s},{hy+6*s} q5,-7 9,0 t9,0', '#e0a800', 2.2 * s)
    b += R(hx - 4 * s, hy + r, 8 * s, 26 * s, '#bcd0ee', '#2f6fd1', 1.5 * s, 2)
    for k in range(4): b += L(hx - 5 * s, hy + r + 5 * s + k * 6 * s, hx + 5 * s, hy + r + 5 * s + k * 6 * s, '#2f6fd1', 1)
    by = hy + r + 26 * s; b += R(hx - 11 * s, by, 22 * s, 4 * s, '#2f6fd1', '#2f6fd1', 1, 1)
    for sx in (-1, 1):
        b += P(f'M{hx+sx*9*s},{by+3*s} L{hx+sx*20*s},{by+12*s} L{hx+sx*26*s},{by+24*s}', '#2f6fd1', 1.6 * s)
        b += P(f'M{hx+sx*4*s},{by+4*s} L{hx+sx*10*s},{by+16*s} L{hx+sx*12*s},{by+28*s}', '#2f6fd1', 1.4 * s)
    if label: b += T(cx, by + 44 * s, esc(label), 13, NAVY, w='800')
    return b
def bacterium(cx, cy, s=1.0, label=None, flag=True):
    g = uid('bc'); b = f"<defs>{LG(g, '#e8f6e8', '#b9e2b9')}</defs>"
    b += R(cx - 38 * s, cy - 16 * s, 76 * s, 32 * s, f'url(#{g})', '#2e7d32', 1.8 * s, 16 * s)
    b += P(f'M{cx-22*s},{cy} q6,-9 12,0 t12,0 t12,0', '#c0392b', 1.6 * s) + C(cx + 22 * s, cy + 4 * s, 4 * s, 'none', '#c0392b', 1.2)
    for k in range(5): b += C(cx - 28 * s + k * 9 * s, cy + 9 * s, 1.6 * s, '#5d4037', 'none', 0)
    if flag: b += P(f'M{cx+38*s},{cy} q10,-8 18,0 t18,0', '#2e7d32', 1.5 * s)
    if label: b += T(cx, cy + 34 * s, esc(label), 13, NAVY, w='800')
    return b

def venn_arrows(left, right, feats, W=520, H=230, titles=('(가)', '(나)'), legend=True):
    """세포·바이러스 비교: 가운데 특징 상자 A·B·C, 왼쪽 그림→(가), 오른쪽→(나).
    feats=[(이름, 왼쪽 있음?, 오른쪽 있음?)], left/right= 'animal'|'plant'|'phage'|'bac'"""
    b = frame(W, H); n = len(feats); y0 = 40; gap = (H - 90) / max(n - 1, 1) if n > 1 else 0
    icon = {'animal': lambda x, y: animal_cell(x, y, 42), 'plant': lambda x, y: plant_cell(x, y), 'phage': lambda x, y: phage(x, y + 10, 1.05), 'bac': lambda x, y: bacterium(x, y)}
    lx, rx, cx = 80, W - 80, W / 2
    b += icon[left](lx, H / 2 - 12) + icon[right](rx, H / 2 - 12)
    b += T(lx, H - 30, titles[0], 14, NAVY, w='800') + T(rx, H - 30, titles[1], 14, NAVY, w='800')
    for i, (nm, a, c) in enumerate(feats):
        y = y0 + i * gap if n > 1 else H / 2
        b += R(cx - 22, y - 15, 44, 30, '#fff', INK, 1.6, 4) + T(cx, y + 1, esc(nm), 15, INK, w='800')
        b += L(cx - 24, y, lx + 50, H / 2 - 12 + (i - 1) * 14, INK, 1.6, 'k', '' if a else '4 4')
        b += L(cx + 24, y, rx - 46, H / 2 - 12 + (i - 1) * 14, INK, 1.6, 'k', '' if c else '4 4')
    if legend: b += T(cx, H - 12, '( ──▶ : 있음, ‥‥▶ : 없음 )', 12, '#444', w='600')
    return svg(W, H, b)

def phage_cycle(W=560, H=200, hide=(), marks=None):
    """파지 증식 과정: 흡착 → 핵산 주입 → 복제·합성 → 조립 → 세포 파괴(방출)."""
    marks = marks or {}; b = frame(W, H)
    steps = ['흡착', '핵산 주입', '핵산 복제·단백질 합성', '조립', '방출']
    cw = W / 5
    for i, nm in enumerate(steps):
        cx = cw * i + cw / 2; cy = 96
        b += R(cx - 46, cy - 26, 92, 52, '#eaf7ea', '#2e7d32', 1.6, 24)
        b += C(cx - 20, cy + 6, 2, '#2e7d32', 'none', 0)
        if i == 0: b += phage(cx, cy - 68, 0.62, dna=True)
        if i == 1: b += phage(cx, cy - 60, 0.62, dna=False) + P(f'M{cx-6},{cy-6} q4,-6 8,0 t8,0', '#e0a800', 2)
        if i == 2:
            for k in range(3): b += P(f'M{cx-26+k*18},{cy-8+k*6} q4,-6 8,0 t8,0', '#e0a800', 2) + R(cx - 30 + k * 20, cy + 6, 9, 9, '#dbe9ff', '#2f6fd1', 1, 1)
        if i == 3:
            for k in range(3): b += phage(cx - 26 + k * 26, cy + 4, 0.32)
        if i == 4:
            b = b + R(cx - 46, cy - 26, 92, 52, '#fff', '#fff', 0, 24) + P(f'M{cx-46},{cy} q10,-30 30,-24 M{cx+46},{cy} q-10,30 -30,24 M{cx-30},{cy+24} q-14,-6 -16,-22 M{cx+30},{cy-24} q14,6 16,22', '#2e7d32', 1.6)
            for k in range(4): b += phage(cx - 40 + k * 26, cy + 4 + (k % 2) * 30 - 18, 0.3)
        lab = marks.get(nm, nm)
        b += T(cx, H - 22, esc(lab), 12.5, NAVY if nm not in marks else '#7a3fd1', w='800')
        if i < 4: b += L(cx + 48, cy, cx + cw - 50, cy, INK, 1.6, 'k')
    return svg(W, H, b)

def ladder(levels, W=560, H=130, hide=None, icons=True, title=None):
    """구성 단계 사다리: levels=['세포','조직',...]; hide={'기관계':'㉠'}"""
    hide = hide or {}; b = frame(W, H); n = len(levels); cw = (W - 20) / n
    col = ['#fde2e4', '#fff1cc', '#e2f0cb', '#cde7f0', '#e4dcf5', '#ffe0c2', '#d8f3dc', '#d0e2ff']
    if title: b += T(W / 2, 16, esc(title), 13, NAVY, w='800')
    y = H / 2 + (8 if title else 0)
    for i, nm in enumerate(levels):
        x = 10 + cw * i + cw / 2; s = hide.get(nm, nm)
        b += R(x - cw / 2 + 6, y - 22, cw - 12, 44, col[i % 8], '#8a7f6a', 1.3, 10)
        b += T(x, y + 1, esc(s), 14 if len(s) < 4 else 12.5, '#7a3fd1' if nm in hide else INK, w='800')
        if i < n - 1: b += T(10 + cw * (i + 1), y + 1, '›', 22, '#8a7f6a', w='800')
    return svg(W, H, b)

def atp_cycle(W=520, H=230, left='(가)', uses=('근육 수축', '물질 합성', '체온 유지'), hide=None):
    """ATP ⇄ ADP + Pi 순환: 왼쪽 세포 호흡(에너지 저장), 오른쪽 생명 활동(에너지 사용)."""
    hide = hide or {}; b = frame(W, H); cx, cy = W / 2, H / 2 + 6
    b += f"<ellipse cx='{cx}' cy='{cy}' rx='70' ry='62' fill='none' stroke='#c9a227' stroke-width='2' stroke-dasharray='5 4'/>"
    b += R(cx - 40, cy - 86, 80, 32, '#ffe08a', '#c9a227', 2, 16) + T(cx, cy - 69, hide.get('ATP', 'ATP'), 16, '#7a5200', w='900')
    b += R(cx - 58, cy + 54, 116, 32, '#e3f2fd', '#5c8fd6', 2, 16) + T(cx, cy + 71, hide.get('ADP', 'ADP + Pi'), 15, NAVY, w='900')
    b += P(f'M{cx+44},{cy-58} Q{cx+92},{cy} {cx+46},{cy+52}', RED, 2.6, 'none', 'r') + P(f'M{cx-46},{cy+52} Q{cx-92},{cy} {cx-44},{cy-58}', '#2f6fd1', 2.6, 'none', 'k')
    b += R(14, cy - 26, 120, 52, '#fff4d6', '#c9a227', 1.6, 10) + T(74, cy - 8, esc(left), 14, '#7a3fd1', w='900') + T(74, cy + 12, '에너지 흡수', 12, '#555', w='700')
    b += L(134, cy, cx - 84, cy, '#c9a227', 2, 'k')
    b += L(cx + 84, cy, W - 150, cy, RED, 2, 'r')
    for i, u in enumerate(uses):
        y = cy - 46 + i * 46
        b += R(W - 146, y - 17, 134, 34, '#ffecec', '#d64545', 1.4, 10) + T(W - 79, y, esc(u), 13, '#a12d2d', w='800')
    b += T(cx + 92, cy - 70, '에너지 방출', 12, RED, 'start', '800')
    return svg(W, H, b)

def energy_path(kind='ana', W=300, H=210, title=None):
    """반응 경로에 따른 에너지: ana(동화, 생성물 에너지↑) / cat(이화, 생성물 에너지↓)."""
    b = frame(W, H); x0, y0, x1, y1 = 46, 26, W - 16, H - 36
    b += L(x0, y1, x1, y1, INK, 1.6, 'k') + L(x0, y1, x0, y0, INK, 1.6, 'k')
    b += T(18, (y0 + y1) / 2, '에너지', 12, INK, w='700').replace("dominant-baseline='middle'", f"dominant-baseline='middle' transform='rotate(-90 18 {(y0+y1)/2})'") + T((x0 + x1) / 2, H - 14, '반응 경로', 12, INK, w='700')
    lo, hi = y1 - 40, y0 + 40
    a, c = (lo, hi) if kind == 'ana' else (hi, lo)
    b += P(f'M{x0+10},{a} L{x0+60},{a} C{x0+100},{a} {x0+100},{y0+12} {x0+130},{y0+12} C{x0+160},{y0+12} {x0+160},{c} {x0+200},{c} L{x1-10},{c}', '#2f6fd1', 2.4)
    b += T(x0 + 34, a - 12, '반응물', 12, NAVY, w='800') + T(x1 - 34, c - 12, '생성물', 12, NAVY, w='800')
    b += L(x1 - 20, a, x1 - 20, c, RED, 1.8, 'r') + L(x0 + 200, a, x1 - 14, a, '#999', 1, '', '3 3')
    if title: b += T(W / 2 + 10, 14, esc(title), 13, '#7a3fd1', w='900')
    return svg(W, H, b)

def body_sys(W=560, H=300, names=('(가)', '(나)', '(다)', '(라)'), subs=None):
    """기관계 통합 작용 모식도: 가운데 순환계(심장·혈관) + 소화계·호흡계·배설계 + 조직 세포.
    names: (소화계, 호흡계, 배설계, 순환계) 자리에 쓸 이름. subs: 화살표 물질 이름 사전."""
    s = {'in_food': '음식물', 'out_feces': '대변', 'in_air': 'O₂', 'out_air': 'CO₂', 'urine': '오줌', 'a': '영양소', 'b': 'O₂', 'c': 'CO₂', 'd': '요소'}
    s.update(subs or {})
    b = frame(W, H); cx, cy = W / 2, H / 2 + 10
    b += R(cx - 70, cy - 40, 140, 80, '#ffe3e3', '#c0392b', 2, 18)
    b += P(f'M{cx-10},{cy-14} c-10,-14 -30,-4 -22,12 c6,12 22,20 32,28 c10,-8 26,-16 32,-28 c8,-16 -12,-26 -22,-12 z', '#c0392b', 1.6, '#f28b82')
    b += T(cx, cy + 28, esc(names[3]), 15, '#7a1c1c', w='900')
    boxes = [(cx - 250, 30, names[0], '#fff4d6', '#c9a227'), (cx + 110, 30, names[1], '#e3f2fd', '#2f6fd1'), (cx - 250, H - 80, names[2], '#efe7fb', '#7b4fb0'), (cx + 110, H - 80, '조직 세포', '#e9f7ef', '#2e7d32')]
    for (x, y, nm, f, c) in boxes:
        b += R(x, y, 140, 50, f, c, 1.8, 12) + T(x + 70, y + 25, esc(nm), 15, NAVY, w='900')
    b += L(cx - 110, 80, cx - 62, cy - 40, '#c9a227', 2.2, 'k') + T(cx - 108, cy - 40, esc(s['a']), 12, '#7a5200', 'end', '800')
    b += L(cx + 110, 80, cx + 62, cy - 40, '#2f6fd1', 2.2, 'k') + T(cx + 104, cy - 46, esc(s['b']), 12, '#2f6fd1', 'start', '800')
    b += L(cx + 54, cy - 40, cx + 104, 82, '#888', 1.6, 'k', '5 3') + T(cx + 46, 96, esc(s['c']), 12, '#555', 'end', '800')
    b += L(cx - 62, cy + 40, cx - 110, H - 80, '#7b4fb0', 2.2, 'k') + T(cx - 100, cy + 70, esc(s['d']), 12, '#7b4fb0', 'end', '800')
    b += L(cx + 70, cy + 20, cx + 110, H - 70, '#2e7d32', 2, 'k') + L(cx + 110, H - 50, cx + 70, cy + 32, '#2e7d32', 1.6, 'k', '4 3')
    b += L(cx - 180, 30, cx - 180, 8, '#c9a227', 1.6) + T(cx - 170, 14, esc(s['in_food']), 11.5, '#7a5200', 'start', '700')
    b += L(cx - 220, 80, cx - 220, 104, '#c9a227', 1.6, 'k') + T(cx - 210, 100, esc(s['out_feces']), 11.5, '#7a5200', 'start', '700')
    b += L(cx + 160, 8, cx + 160, 30, '#2f6fd1', 1.6, 'k') + T(cx + 168, 14, esc(s['in_air']), 11.5, '#2f6fd1', 'start', '700')
    b += L(cx + 220, 30, cx + 220, 8, '#2f6fd1', 1.6, 'k') + T(cx + 228, 14, esc(s['out_air']), 11.5, '#2f6fd1', 'start', '700')
    b += L(cx - 180, H - 30, cx - 180, H - 8, '#7b4fb0', 1.6, 'k') + T(cx - 170, H - 14, esc(s['urine']), 11.5, '#7b4fb0', 'start', '700')
    return svg(W, H, b)

def curve_plot(series, xr, yr, xlabel, ylabel, W=420, H=240, marks=(), hlines=(), vlines=(), title=None, xt=None, yt=None):
    """일반 곡선 그래프. series=[(이름, 색, [(x,y)...], dash?)], hlines=[(y, 라벨)], vlines=[(x, 라벨)], marks=[(x, y, 글자)]"""
    b = frame(W, H); x0, y0, x1, y1 = 52, 26 if title else 14, W - 18, H - 40
    fx = lambda x: x0 + (x - xr[0]) / (xr[1] - xr[0]) * (x1 - x0); fy = lambda y: y1 - (y - yr[0]) / (yr[1] - yr[0]) * (y1 - y0)
    if title: b += T(W / 2, 13, esc(title), 13, NAVY, w='800')
    b += L(x0, y1, x1 + 4, y1, INK, 1.6, 'k') + L(x0, y1, x0, y0 - 4, INK, 1.6, 'k')
    b += T((x0 + x1) / 2, H - 12, esc(xlabel), 12, INK, w='700')
    b += f"<text x='16' y='{(y0+y1)/2:.0f}' font-size='12' font-weight='700' fill='{INK}' text-anchor='middle' transform='rotate(-90 16 {(y0+y1)/2:.0f})'>{esc(ylabel)}</text>"
    for v in (xt or []): b += T(fx(v), y1 + 12, str(v), 11, '#444', w='600')
    for v in (yt or []): b += T(x0 - 8, fy(v), str(v), 11, '#444', 'end', '600')
    for (y, s) in hlines: b += L(x0, fy(y), x1, fy(y), '#999', 1.2, '', '5 4') + T(x1 - 2, fy(y) - 9, esc(s), 11.5, '#555', 'end', '800')
    for (x, s) in vlines: b += L(fx(x), y1, fx(x), y0, '#bbb', 1, '', '3 3') + T(fx(x), y1 + 12, esc(s), 11.5, '#555', w='800')
    for sr in series:
        nm, c, pts = sr[0], sr[1], sr[2]; dash = sr[3] if len(sr) > 3 else ''
        d = 'M' + ' L'.join(f'{fx(x):.1f},{fy(y):.1f}' for x, y in pts)
        b += f"<path d='{d}' fill='none' stroke='{c}' stroke-width='2.6' stroke-linejoin='round' {('stroke-dasharray=\"6 4\"' if dash else '')}/>"
        if nm:
            if len(sr) > 4 and sr[4]: lx, ly = sr[4]; b += T(fx(lx), fy(ly), esc(nm), 12, c, 'middle', '800')
            else: lx, ly = pts[-1]; b += T(fx(lx) - 2, fy(ly) - 11, esc(nm), 12, c, 'end', '800')
    for (x, y, s) in marks: b += C(fx(x), fy(y), 3.5, INK, 'none', 0) + T(fx(x) + 6, fy(y) - 10, esc(s), 12, '#7a3fd1', 'start', '900')
    return svg(W, H, b)

def logistic(K=1, r=1.0, t0=5, a=0, b_=10, n=40):
    return [(a + (b_ - a) * i / n, K / (1 + math.exp(-r * (a + (b_ - a) * i / n - t0)))) for i in range(n + 1)]

AP_PTS = [(0, -70), (1, -60), (2, 30), (3, -80), (4, -70), (5, -70)]
def ap_val(t):
    if t <= 0: return -70
    for (a, va), (b_, vb) in zip(AP_PTS, AP_PTS[1:]):
        if a <= t <= b_:
            u = (t - a) / (b_ - a); u = (1 - math.cos(math.pi * u)) / 2
            return va + (vb - va) * u
    return -70
def ap2(W=380, H=220, marks=(), title='한 지점의 막전위 변화'):
    pts = []
    for i in range(101):
        t = i * 0.05
        # 부드럽게: 구간 보간 + 스무딩
        pts.append((t, ap_val(t)))
    return curve_plot([('', '#2f6fd1', pts)], (0, 5), (-90, 45), '자극이 도달한 뒤 지난 시간(ms)', '막전위(mV)', W, H, marks=marks, hlines=[(-70, '-70'), (30, '+30')], xt=[0, 1, 2, 3, 4, 5], yt=[-80, 0], title=title)

def axon_pts(points, W=520, H=120, stim=0, myelin=False, name='A', synapse_at=None):
    """축삭 위 지점: points=[(이름, cm)], stim=자극 cm, synapse_at=cm(그 위치에서 두 뉴런 연결)."""
    mx = max(p[1] for p in points) or 1; x0, x1 = 50, W - 30
    sx = lambda v: x0 + v / mx * (x1 - x0)
    b = frame(W, H); y = 52
    b += T(22, y, esc(name), 15, NAVY, w='900')
    if synapse_at is None:
        b += C(x0 - 6, y, 10, '#fde2c4', '#c0763b', 1.6)
        b += R(x0 + 4, y - 5, x1 - x0, 10, '#ffe9d6', '#c0763b', 1.4, 5)
    else:
        xs = sx(synapse_at)
        b += C(x0 - 6, y, 10, '#fde2c4', '#c0763b', 1.6) + R(x0 + 4, y - 5, xs - x0 - 14, 10, '#ffe9d6', '#c0763b', 1.4, 5) + C(xs - 8, y, 6, '#ffe9d6', '#c0763b', 1.4)
        b += C(xs + 10, y, 9, '#e3f0ff', '#2f6fd1', 1.6) + R(xs + 18, y - 5, x1 - xs - 18, 10, '#e3f0ff', '#2f6fd1', 1.4, 5)
    if myelin:
        k = 0; v = 0.0
        while sx(v) < x1 - 20:
            b += R(sx(v) + 6, y - 9, 24, 18, '#fff7c2', '#c9a227', 1.2, 8); v += mx / 14
    for nm, v in points:
        b += L(sx(v), y + 10, sx(v), y + 22, INK, 1.4) + T(sx(v), y + 34, esc(nm), 12.5, NAVY, w='800') + T(sx(v), y + 52, f'{v:g}', 11, '#555', w='600')
    b += T(x1 + 12, y + 52, 'cm', 11, '#555', 'start', '600')
    if stim is not None: b += L(sx(stim), 14, sx(stim), y - 12, RED, 2.2, 'r') + T(sx(stim) + 6, 14, '자극', 11.5, RED, 'start', '800')
    return svg(W, H, b)
