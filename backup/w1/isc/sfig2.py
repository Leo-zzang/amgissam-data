# 고1 통합과학2 그림 도우미 — 자이스토리 통합과학2 문제 구도를 참고해 새로 그림 (sfig 확장)
from sfig import *  # noqa
from sfig import _ID  # noqa


def timebar(segs, W=560, H=120, title=None, unit='억 년 전', prop=False):
    """지질 시대 띠: segs=[(이름, 시작, 끝, 색)] (시작>끝, 억 년 전). prop=True면 길이 비례, 아니면 같은 폭."""
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    t0 = max(s[1] for s in segs); t1 = min(s[2] for s in segs)
    x0, x1, y = 20, W - 20, 44 if title else 30
    if prop: sx = lambda t: x0 + (t0 - t) / (t0 - t1) * (x1 - x0)
    else:
        pts = [s_[1] for s_ in segs] + [t1]; sx = lambda t: x0 + pts.index(t) * (x1 - x0) / (len(pts) - 1)
    for nm, a, z, c in segs:
        xa, xz = sx(a), sx(z)
        b += R(xa, y, max(xz - xa, 2), 32, c, '#fff', 1.2, 2)
        if xz - xa > 46: b += T((xa + xz) / 2, y + 16, esc(nm), 12, '#fff' if c not in ('#ffe9a8',) else INK, w='800')
        else: b += T((xa + xz) / 2, y + 48, esc(nm), 11, NAVY, w='800')
    for nm, a, z, c in segs:
        b += T(sx(a), y - 8, f'{a:g}', 10.5, GRY, w='700')
    b += T(sx(t1), y - 8, f'{t1:g}', 10.5, GRY, w='700') + T(W - 20, H - 10, unit, 10.5, GRY, 'end', '700')
    return svg(W, H, b)


def ranges(items, axis, W=520, H=None, title=None, xlabel='', marks=None):
    """생존 기간 막대: items=[(이름, 시작, 끝, 색)] / axis=[(값, 라벨)] 가로축(왼쪽이 오래됨)."""
    n = len(items); H = H or 70 + n * 30 + (18 if title else 0)
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    x0, x1 = 110, W - 24; y0 = 34 if title else 18
    lo = min(a for a, _ in axis); hi = max(a for a, _ in axis)
    sx = lambda v: x0 + (hi - v) / (hi - lo) * (x1 - x0)
    for i, (nm, a, z, c) in enumerate(items):
        y = y0 + i * 30 + 10
        b += T(x0 - 10, y + 6, esc(nm), 12.5, NAVY, 'end', '800') + R(sx(a), y, max(sx(z) - sx(a), 4), 12, c, 'none', 0, 6)
    ya = y0 + n * 30 + 14
    b += L(x0, ya, x1, ya, INK, 1.4)
    for v, lab in axis: b += L(sx(v), ya, sx(v), ya + 5, INK, 1.2) + T(sx(v), ya + 17, esc(lab), 11, INK, w='700')
    for v, s in (marks or []): b += L(sx(v), y0, sx(v), ya, RED, 1.4, dash='4 3') + T(sx(v), y0 - 2, esc(s), 11, RED, w='800')
    if xlabel: b += T(x1, ya + 32, esc(xlabel), 11, GRY, 'end', '700')
    return svg(W, H, b)


def web(nodes, edges, W=520, H=260, title=None, colors=None):
    """먹이그물/관계도: nodes={이름:(x,y)}, edges=[(먹이, 포식자)] → 먹히는 쪽에서 먹는 쪽으로 화살표."""
    b = frame(W, H, '#fbfdf7') + (cap(W, 16, title) if title else '')
    col = colors or {}
    for a, z in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[z]
        d = math.hypot(x2 - x1, y2 - y1) or 1; ux, uy = (x2 - x1) / d, (y2 - y1) / d
        b += L(x1 + ux * 26, y1 + uy * 15, x2 - ux * 28, y2 - uy * 17, '#c0582a', 1.6, 'r')
    for nm, (x, y) in nodes.items():
        w = max(46, len(nm) * 13 + 16)
        b += R(x - w / 2, y - 13, w, 26, col.get(nm, '#fff'), '#7a8a6a', 1.3, 13) + T(x, y, esc(nm), 12.5, NAVY, w='800')
    return svg(W, H, b)


def pyramid(levels, W=300, H=220, title=None, vals=None, shape='pyr'):
    """생태피라미드: levels 아래(생산자)→위 순 [(이름, 값)] 폭은 값의 상대 크기(log 완화)."""
    n = len(levels); b = frame(W, H) + (cap(W, 16, title) if title else '')
    top = 28 if title else 12; hh = (H - top - 14) / n
    mx = max(v for _, v in levels)
    for i, (nm, v) in enumerate(levels):
        mw = W - 170
        w = 24 + mw * (n - i) / n if shape == 'pyr' else 24 + mw * v / mx
        y = H - 14 - (i + 1) * hh; cx = 86 + mw / 2 + 12
        b += R(cx - w / 2, y + 2, w, hh - 4, PAL[i % 6], '#fff', 1, 3)
        b += T(80, y + hh / 2, esc(nm), 11.5, NAVY, 'end', '800') + T(W - 10, y + hh / 2, esc(vals[i] if vals else f'{v:g}'), 11.5, NAVY, 'end', '800')
    return svg(W, H, b, W)


def ionbeaker(groups, W=560, H=190, title=None):
    """이온 모형 비커들: groups=[(라벨, [(기호, 개수, 색)], 아래 글)]."""
    n = len(groups); cw = W / n; b = frame(W, H) + (cap(W, 16, title) if title else '')
    top = 30 if title else 14
    for i, (lab, ions, sub) in enumerate(groups):
        cx = cw * i + cw / 2; bw = min(cw - 24, 130); x = cx - bw / 2; y = top + 12; bh = H - top - 52
        b += P(f'M{x},{y} L{x+4},{y+bh} L{x+bw-4},{y+bh} L{x+bw},{y}', INK, 2) + R(x + 4, y + 14, bw - 8, bh - 15, '#e3f1ff', 'none', 0, 2)
        k = 0; cols = max(3, int((bw - 16) / 24))
        for sym, cnt, c in ions:
            for _ in range(cnt):
                px = x + 16 + (k % cols) * ((bw - 26) / (cols - 1 if cols > 1 else 1)); py = y + 30 + (k // cols) * 26
                b += C(px, py, 10.5, c, '#555', 1) + T(px, py + 0.5, esc(sym), 9 if len(sym) > 2 else 10, '#fff' if c not in ('#fff', '#ffe08a') else INK, w='800')
                k += 1
        b += T(cx, top, esc(lab), 13, NAVY, w='800')
        if sub: b += T(cx, H - 14, esc(sub), 11.5, INK, w='700')
    return svg(W, H, b)


def coil(pole='N', move='down', W=200, H=220, label=None, g=True):
    """전자기 유도: 위에서 막대자석이 코일로 접근(down)/멀어짐(up). pole=코일 쪽 극."""
    b = frame(W, H); cx = W / 2
    top, bot = ('N', 'S') if pole == 'S' else ('S', 'N')
    my = 30
    b += R(cx - 14, my, 28, 26, BLU if top == 'S' else RED, 'none', 0, 2) + R(cx - 14, my + 26, 28, 26, RED if bot == 'N' else BLU, 'none', 0, 2)
    b += T(cx, my + 13, top, 13, '#fff', w='800') + T(cx, my + 39, bot, 13, '#fff', w='800')
    ax = cx + 30
    b += L(ax, my + 6, ax, my + 46, RED, 2.4, 'r') if move == 'down' else L(ax, my + 46, ax, my + 6, RED, 2.4, 'r')
    cy0 = 104
    for k in range(7): b += f"<ellipse cx='{cx}' cy='{cy0 + k * 11}' rx='34' ry='7' fill='none' stroke='#b0712c' stroke-width='3'/>"
    b += L(cx - 34, cy0 + 66, cx - 34, H - 34, INK, 1.4) + L(cx + 34, cy0 + 66, cx + 34, H - 34, INK, 1.4) + L(cx - 34, H - 34, cx - 12, H - 34, INK, 1.4) + L(cx + 12, H - 34, cx + 34, H - 34, INK, 1.4)
    if g: b += C(cx, H - 34, 12, '#fff', INK, 1.6) + T(cx, H - 33, 'G', 12, INK, w='800')
    if label: b += T(cx, H - 10, esc(label), 12, NAVY, w='800')
    return svg(W, H, b, W)


def coils(items, W=560, H=220):
    """coil 여러 개 나란히: items=[(pole, move, label)]."""
    n = len(items); cw = W / n
    s = ''.join(f"<div style='flex:1'>{coil(p, m, int(cw) - 6, H, lab)}</div>" for p, m, lab in items)
    return f"<div style='display:flex;gap:6px;max-width:{W}px;margin:0 auto'>{s}</div>"


def engine(q1='Q₁', w='W', q2='Q₂', W=300, H=230, title=None):
    """열기관 모식도: 고열원 → 열기관 → 저열원, 옆으로 일 W."""
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    cx = W / 2 - 30
    b += R(cx - 60, 24, 120, 30, '#ffd6cc', '#c0392b', 1.4, 8) + T(cx, 39, '고열원', 13, '#c0392b', w='800')
    b += C(cx, H / 2 + 6, 38, '#fff4d6', '#e0a800', 2) + T(cx, H / 2 + 6, '열기관', 12.5, INK, w='800')
    b += R(cx - 60, H - 52, 120, 30, '#d6e8ff', '#2f6fd1', 1.4, 8) + T(cx, H - 37, '저열원', 13, '#2f6fd1', w='800')
    b += L(cx, 56, cx, H / 2 - 34, RED, 3, 'r') + T(cx + 14, 74, esc(q1), 13, RED, 'start', '800')
    b += L(cx, H / 2 + 46, cx, H - 56, BLU, 3, 'r') + T(cx + 14, H - 64, esc(q2), 13, BLU, 'start', '800')
    b += L(cx + 40, H / 2 + 6, cx + 110, H / 2 + 6, '#2e9d5b', 3, 'r') + T(cx + 116, H / 2 + 6, esc(w), 13, '#2e9d5b', 'start', '800')
    return svg(W, H, b, W)


def plate(cells, W=520, H=150):
    """홈판 실험: cells=[(번호, 색, 글)]."""
    n = len(cells); cw = (W - 40) / n; b = frame(W, H) + R(14, 24, W - 28, 70, '#eef1f5', '#99a', 1.4, 14)
    for i, (k, c, s) in enumerate(cells):
        x = 20 + cw * i + cw / 2
        b += C(x, 59, 24, c, '#667', 1.6) + T(x, 59, esc(k), 13, INK, w='800') + T(x, 112, esc(s), 11.5, NAVY, w='700')
    return svg(W, H, b)


def virus(W=260, H=210, a='A', bb='B'):
    """바이러스 모식도: 단백질 껍질(A) + 핵산(B), 표면 돌기."""
    b = frame(W, H); cx, cy = W / 2 - 20, H / 2
    for k in range(16):
        t = k * math.pi / 8
        b += L(cx + 56 * math.cos(t), cy + 56 * math.sin(t), cx + 72 * math.cos(t), cy + 72 * math.sin(t), '#c0392b', 3) + C(cx + 74 * math.cos(t), cy + 74 * math.sin(t), 4.5, '#e57373', 'none', 0)
    b += C(cx, cy, 56, '#cfe2ff', '#2f6fd1', 3) + C(cx, cy, 44, '#fff8e8', 'none', 0)
    b += P(f'M{cx-28},{cy-10} q10,-22 20,0 t20,0 t14,8 M{cx-26},{cy+14} q10,-18 20,0 t20,0', '#e0a800', 3)
    b += L(cx + 50, cy - 30, W - 36, 34, INK, 1.2) + tag(W - 26, 30, a) + L(cx + 18, cy + 4, W - 36, H - 46, INK, 1.2) + tag(W - 26, H - 46, bb)
    return svg(W, H, b, W)


def solar(W=260, H=230, marks=None):
    """태양 내부 단면: 중심핵·복사층·대류층."""
    m = marks or {}; b = frame(W, H, '#fffaf0'); cx, cy = W / 2 - 10, H / 2 + 4
    b += C(cx, cy, 92, '#f6a04d', '#d35400', 2) + C(cx, cy, 62, '#f8c471', 'none', 0) + C(cx, cy, 28, '#fff3b0', '#e0a800', 1.5)
    for k in range(10):
        t = k * math.pi / 5; b += P(f'M{cx+68*math.cos(t):.1f},{cy+68*math.sin(t):.1f} a10,10 0 1 1 {14*math.cos(t+1.2):.1f},{14*math.sin(t+1.2):.1f}', '#c0392b', 1.2)
    pos = {'중심핵': (cx, cy), '복사층': (cx, cy - 46), '대류층': (cx, cy - 78)}
    for nm, (x, y) in pos.items():
        b += tag(x, y, m[nm]) if nm in m else T(x, y, nm, 11.5, NAVY, w='800')
    return svg(W, H, b, W)


def fusion(W=420, H=150, labels=True):
    """수소 핵융합: 수소 원자핵 4개 → 헬륨 원자핵 1개 + 에너지."""
    b = frame(W, H)
    for k, (dx, dy) in enumerate(((0, 0), (26, 0), (0, 26), (26, 26))): b += C(46 + dx, 52 + dy, 13, '#e57373', '#b03a2e', 1.4) + T(46 + dx, 52 + dy, 'H', 11, '#fff', w='800')
    b += L(110, 65, 190, 65, INK, 2.4, 'k') + T(150, 52, '핵융합', 11.5, RED, w='800')
    b += C(236, 65, 26, '#f0b27a', '#b9770e', 1.6) + T(236, 65, 'He', 14, '#5d3200', w='800') + T(296, 65, '+', 18, INK, w='800')
    for k in range(12):
        t = k * math.pi / 6; b += L(352 + 16 * math.cos(t), 65 + 16 * math.sin(t), 352 + 28 * math.cos(t), 65 + 28 * math.sin(t), '#f5a623', 2.4)
    b += C(352, 65, 14, '#fff3a0', '#e0a800', 1.4)
    if labels: b += T(59, 120, '수소 원자핵 4개', 11.5, NAVY, w='800') + T(236, 120, '헬륨 원자핵 1개', 11.5, NAVY, w='800') + T(352, 120, '에너지', 11.5, NAVY, w='800')
    return svg(W, H, b)


def pacific(kind='normal', W=520, H=220):
    """적도 태평양 단면: 평상시 / 엘니뇨 / 라니냐 (무역풍·따뜻한 해수·용승·상승 기류)."""
    b = frame(W, H, '#f4f9ff')
    wk = {'normal': (0.62, 1.0, 1.0), 'elnino': (0.4, 0.35, 0.3), 'lanina': (0.72, 1.6, 1.5)}[kind]
    sea = 110; xw = 30 + (W - 60) * wk[0]
    b += R(30, sea, W - 60, H - sea - 26, '#5b9bd5', 'none', 0, 0)
    b += P(f'M30,{sea} L{xw},{sea} Q{xw+40},{sea} {xw+80},{sea+6} L{W-30},{sea+6} L{W-30},{sea+26} Q{xw},{sea+70} 30,{sea+60} Z', 'none', 0, '#e8574b')
    b += T(30 + (xw - 30) / 2, sea + 26, '따뜻한 해수', 12, '#fff', w='800')
    b += R(10, sea - 10, 20, H - sea - 16, '#a7865a', 'none', 0, 2) + R(W - 30, sea - 10, 20, H - sea - 16, '#a7865a', 'none', 0, 2)
    b += T(20, H - 10, '서', 12, INK, w='800') + T(W - 20, H - 10, '동', 12, INK, w='800')
    cx = 30 + (xw - 30) * (0.5 if kind != 'elnino' else 1.25)
    b += C(cx, 36, 16, '#fff', '#99a', 1) + C(cx + 16, 40, 13, '#fff', '#99a', 1) + C(cx - 16, 40, 13, '#fff', '#99a', 1) + L(cx, 60, cx, 92, '#555', 2, 'k') + T(cx + 6, 80, '상승 기류', 11, INK, 'start', '700')
    tw = wk[1]
    b += L(W - 60, sea - 18, W - 60 - 150 * tw, sea - 18, '#2e7d32', 2 + 1.5 * tw, 'k') + T(W - 60 - 75 * tw, sea - 30, '무역풍' + (' 약화' if kind == 'elnino' else ' 강화' if kind == 'lanina' else ''), 11.5, '#2e7d32', w='800')
    up = wk[2]
    b += L(W - 70, H - 34, W - 70, sea + 30 - 6 * up, '#1a4f8b', 1.6 + 1.4 * up, 'k') + T(W - 78, H - 40, '용승' + (' 약화' if kind == 'elnino' else ''), 11, '#fff', 'end', '800')
    b += T(W / 2, 16, {'normal': '평상시', 'elnino': '엘니뇨 시기', 'lanina': '라니냐 시기'}[kind], 13, NAVY, w='800')
    return svg(W, H, b)


def budget(W=560, H=230, vals=None, hide=()):
    """지구 열수지(복사 평형) 모식도. hide=('반사',...)이면 ㉠㉡…로 가림."""
    v = dict(반사=30, 대기흡수=25, 지표흡수=45, 지구복사=70, 지표복사=104, 재복사=88, 숨은열=29)
    v.update(vals or {})
    lab = lambda k: '㉠㉡㉢㉣㉤'[list(hide).index(k)] if k in hide else f'{v[k]:g}'
    b = R(1, 1, W - 2, 50, '#0e2a47', 'none', 0, 10) + T(W - 14, 16, '우주', 12, '#fff', 'end', '800')
    b += R(1, 50, W - 2, 120, '#e8f3ff', 'none', 0, 0) + T(W - 14, 64, '대기', 12, NAVY, 'end', '800')
    b += R(1, 170, W - 2, H - 171, '#e9dcc0', 'none', 0, 10) + T(W - 14, H - 12, '지표', 12, '#6b4f2a', 'end', '800')
    b += L(46, 14, 46, 176, '#f5a623', 5, 'r') + T(56, 18, '태양 복사 100', 12, '#ffd84d', 'start', '800')
    b += L(60, 160, 128, 30, '#f5a623', 3, 'r') + T(136, 36, '반사 ' + lab('반사'), 12, '#ffd84d', 'start', '800')
    b += L(48, 92, 150, 118, '#e67e22', 3, 'r') + T(156, 122, '대기 흡수 ' + lab('대기흡수'), 12, '#b9601a', 'start', '800')
    b += T(60, 196, '지표 흡수 ' + lab('지표흡수'), 12, '#7a4f00', 'start', '800')
    b += L(250, 168, 250, 122, '#2e9d5b', 3, 'r') + T(250, 196, '대류·숨은열 ' + lab('숨은열'), 12, '#1f6e40', w='800')
    b += L(330, 168, 330, 60, RED, 3.5, 'r') + T(338, 140, '지표 복사 ' + lab('지표복사'), 12, RED, 'start', '800')
    b += L(440, 60, 440, 166, '#8e44ad', 3.5, 'r') + T(448, 140, '재복사 ' + lab('재복사'), 12, '#8e44ad', 'start', '800')
    b += L(400, 92, 400, 10, RED, 3.5, 'r') + T(408, 36, '지구 복사 ' + lab('지구복사'), 12, '#ffb3a7', 'start', '800')
    return svg(W, H, b)


def beetles(stage, W=180, H=130, bg='#8d6e63', n_dark=5, n_light=5, label=None):
    """나무껍질 위 딱정벌레(어두운·밝은) 개체 그림."""
    b = R(1, 1, W - 2, H - 2, bg, '#5d4037', 1.2, 10)
    k = 0
    for i in range(n_dark + n_light):
        x = 24 + (i % 5) * ((W - 48) / 4); y = 30 + (i // 5) * 40
        c = '#3e2723' if i < n_dark else '#e8d6a8'
        b += f"<ellipse cx='{x}' cy='{y}' rx='9' ry='12' fill='{c}' stroke='#222' stroke-width='1'/>" + L(x, y - 12, x, y + 12, '#222', 0.8)
    if label: b += R(W / 2 - 40, H - 22, 80, 18, '#fff', 'none', 0, 6) + T(W / 2, H - 13, esc(label), 11.5, NAVY, w='800')
    return svg(W, H, b, W)


def row(*svgs, gap=6):
    return "<div style='display:flex;gap:%dpx;justify-content:center;flex-wrap:wrap'>%s</div>" % (gap, ''.join(svgs))


def gen(W=360, H=200):
    """발전기 원리: 자석 N·S 사이 회전 코일 + 전구."""
    b = frame(W, H)
    b += R(30, 60, 80, 80, RED, 'none', 0, 4) + T(70, 100, 'N', 22, '#fff', w='800') + R(W - 150, 60, 80, 80, BLU, 'none', 0, 4) + T(W - 110, 100, 'S', 22, '#fff', w='800')
    cx = (110 + W - 150) / 2
    b += P(f'M{cx-30},{70} L{cx+30},{60} L{cx+30},{140} L{cx-30},{130} Z', '#b0712c', 3)
    for k in range(5): b += L(110, 80 + k * 10, W - 150, 80 + k * 10, '#2e9d5b', 1, 'k', dash='4 3')
    b += L(cx, 140, cx, 172, INK, 1.6) + L(cx, 172, W - 40, 172, INK, 1.6) + L(W - 40, 172, W - 40, 120, INK, 1.6)
    b += C(W - 40, 108, 13, '#fff3a0', '#888', 1.4) + T(W - 40, 84, '전구', 11.5, NAVY, w='800')
    b += P(f'M{cx-24},{40} a26,10 0 0 1 48,0', RED, 2, 'none', 'r') + T(cx, 24, '회전', 11.5, RED, w='800')
    return svg(W, H, b)


def rxn(reac, prod, ox=None, red=None, W=520, H=120, title=None):
    """반응식 + 산화(위)·환원(아래) 꺾쇠: reac=['2CuO','C'], prod=['2Cu','CO₂'], ox=(반응물 i, 생성물 j)."""
    b = frame(W, H) + (cap(W, 14, title) if title else '')
    items = []
    for i, s in enumerate(reac): items.append(('r', i, s))
    items.append(('a', 0, '→'))
    for j, s in enumerate(prod): items.append(('p', j, s))
    plus = []
    seq = []
    for k, it in enumerate(items):
        seq.append(it)
        if it[0] in 'rp' and k + 1 < len(items) and items[k + 1][0] == it[0]: seq.append(('+', 0, '+'))
    n = len(seq); cw = (W - 40) / n; y = H / 2 + (6 if title else 0); pos = {}
    for k, (t, i, s) in enumerate(seq):
        x = 20 + cw * k + cw / 2; pos[(t, i)] = x
        b += T(x, y, esc(s), 17 if t in 'rp' else 16, NAVY if t in 'rp' else INK, w='800')
    def br(a, z, up, lab, c):
        x1, x2 = pos[('r', a)], pos[('p', z)]; yy = y - 16 if up else y + 16; ye = y - 34 if up else y + 34
        return P(f'M{x1},{yy} L{x1},{ye} L{x2},{ye} L{x2},{yy}', c, 1.8, 'none', 'r') + T((x1 + x2) / 2, ye + (-9 if up else 11), lab, 12, c, w='800')
    if ox: b += br(ox[0], ox[1], True, '산화', RED)
    if red: b += br(red[0], red[1], False, '환원', BLU)
    return svg(W, H, b)


def tubeheat(left='산화 구리(Ⅱ) + 탄소 가루', right='석회수', W=420, H=180, result=None):
    """시험관 가열 + 기체를 석회수로 통과시키는 장치."""
    b = frame(W, H)
    b += P(f'M40,70 L190,50 Q200,49 200,58 L200,68 Q200,77 190,78 L40,98 Z', INK, 2, '#f7f7f7') + R(60, 78, 90, 14, '#3a3a3a', 'none', 0, 3)
    b += T(36, 40, esc(left), 11.5, NAVY, 'start', '800')
    b += P('M90,140 L80,170 L120,170 L110,140 Z', '#888', 1.4, '#ddd') + P('M100,140 q-8,-14 0,-26 q8,12 0,26', '#e67e22', 1.6, '#f5b041') + T(100, 178, '', 10)
    b += P(f'M200,63 L280,63 L280,110', INK, 2)
    b += P(f'M262,90 L266,160 L300,160 L304,90', INK, 2) + R(266, 118, 37, 41, '#e8e8e8' if not result else '#f2f2f2', 'none', 0, 2)
    for k in range(4): b += C(280 + (k % 2) * 6, 140 - k * 7, 2.5, '#fff', '#999', 1)
    b += T(330, 140, esc(right), 12, NAVY, 'start', '800')
    if result: b += T(W - 12, 22, esc(result), 12, RED, 'end', '800')
    return svg(W, H, b)


def metalbeaker(items, W=560, H=200):
    """금속판을 수용액에 넣은 비커: items=[(라벨, 금속, 수용액, 금속판 표면 석출 글, 수용액 색)]."""
    n = len(items); cw = W / n; b = frame(W, H)
    for i, (lab, m, sol, dep, col) in enumerate(items):
        cx = cw * i + cw / 2; bw = min(cw - 30, 120); x = cx - bw / 2; y = 40; bh = 110
        b += P(f'M{x},{y} L{x+4},{y+bh} L{x+bw-4},{y+bh} L{x+bw},{y}', INK, 2) + R(x + 4, y + 30, bw - 8, bh - 31, col, 'none', 0, 2)
        b += R(cx - 8, y - 22, 16, bh, '#b0b8c4', '#6b7685', 1.4, 2) + T(cx, y - 30, esc(m), 12, NAVY, w='800')
        if dep:
            for k in range(6): b += C(cx + (-11 if k % 2 else 11), y + 50 + k * 9, 3.5, '#c0392b' if 'Cu' in dep or '구리' in dep else '#bbb', 'none', 0)
        b += T(cx, H - 30, esc(sol), 11.5, INK, w='700') + T(cx, H - 12, esc(lab), 12.5, NAVY, w='800')
    return svg(W, H, b)
