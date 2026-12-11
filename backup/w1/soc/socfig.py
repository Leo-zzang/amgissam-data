# 고2 사회와 문화 문제·요점정리용 SVG 그림 (eth/ethfig.py 위에 표·분류 나무·막대그래프·계층 구조 추가)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../eth')
from ethfig import *


def dtable(cols, rows, unit=None, title=None, note=None, W=520, fs=13.5, hl=None):
    """자료표: cols=['구분','갑국','을국'], rows=[['t년','20','30'],...]. unit='(단위: %)', note='* ...'
    hl=(행,열) 칸 강조(음영 '?' 칸 등)"""
    n = len(cols); w0 = max(80, min(170, max(tw(r[0], fs) for r in rows + [cols]) + 22)); wc = (W - 10 - w0) / (n - 1)
    hts = [max(len(wrap(c, (w0 if j == 0 else wc) - 10, fs)) for j, c in enumerate(r)) * fs * 1.35 + 14 for r in rows]
    hh = max(len(wrap(c, (w0 if j == 0 else wc) - 10, fs)) for j, c in enumerate(cols)) * fs * 1.35 + 12
    top = 4 + (22 if title else 0) + (18 if unit else 0)
    H = top + hh + sum(hts) + 4 + (len(wrap(note, W - 20, 12)) * 17 + 6 if note else 0)
    body = ''
    if title: body += T(W / 2, 14, esc(title), 14.5, NAVY, w='800')
    if unit: body += T(W - 8, top - 9, esc(unit), 12, '#5a6b85', 'end', '500')
    tb = top + hh + sum(hts)
    body += R(5, top, W - 10, tb - top, '#fff', '#8a97b0', 1.4, 4)
    body += R(5, top, W - 10, hh, '#eef2fa', '#8a97b0', 1.2, 4)
    def cellx(j): return 5 if j == 0 else 5 + w0 + wc * (j - 1)
    def cellw(j): return w0 if j == 0 else wc
    for j, c in enumerate(cols):
        ls = wrap(c, cellw(j) - 10, fs)
        for k, l in enumerate(ls):
            body += T(cellx(j) + cellw(j) / 2, top + (hh - len(ls) * fs * 1.35) / 2 + fs * 0.68 + k * fs * 1.35, esc(l), fs, NAVY, w='800')
    y = top + hh
    for i, r in enumerate(rows):
        body += L(5, y, W - 5, y, '#b8c2d6', 1)
        for j, c in enumerate(r):
            if hl and (i, j) in hl: body += R(cellx(j) + 2, y + 2, cellw(j) - 4, hts[i] - 4, '#d9dde5', 'none', 0, 2)
            ls = wrap(c, cellw(j) - 10, fs)
            for k, l in enumerate(ls):
                body += T(cellx(j) + cellw(j) / 2, y + (hts[i] - len(ls) * fs * 1.35) / 2 + fs * 0.68 + k * fs * 1.35, esc(l), fs, NAVY if j == 0 else INK, w='700' if j == 0 else '500')
        y += hts[i]
    for j in range(1, n):
        body += L(cellx(j), top, cellx(j), tb, '#b8c2d6', 1)
    if note:
        tb2, _ = textblock(10, tb + 6, note, W - 20, 12, c='#5a6b85')
        body += tb2
    return svg(W, H, body)


def _qbox(x, y, w, s, fs=13):
    ls = wrap(s, w - 16, fs); h = len(ls) * fs * 1.35 + 14
    b = R(x - w / 2, y, w, h, '#eaf1fb', NAVY, 1.6, 10)
    for k, l in enumerate(ls):
        b += T(x, y + 7 + fs * 0.68 + k * fs * 1.35, esc(l), fs, NAVY, w='700')
    return b, h


def ytree(node, W=400, fs=15.5, qw=None):
    """예/아니요 분류 그림. node = ('질문', 예쪽, 아니요쪽), 잎 = 문자열('A' 등).
    위에서 아래로 내려가며, 왼쪽 가지 = 예, 오른쪽 가지 = 아니요."""
    def leaves(n): return 1 if isinstance(n, str) else leaves(n[1]) + leaves(n[2])
    def depth(n): return 0 if isinstance(n, str) else 1 + max(depth(n[1]), depth(n[2]))
    nl = leaves(node); D = depth(node)
    qw = qw or min(250, (W - 20) / max(1, nl - 0.6))
    step = 104
    H = 16 + D * step + 46
    body = R(4, 3, W - 8, H - 6, '#fffdf6', '#c9b98a', 1.2, 12)
    pos = [0]
    def lay(n, d):
        if isinstance(n, str):
            i = pos[0]; pos[0] += 1
            return (20 + (W - 40) * (i + 0.5) / nl)
        xs = [lay(n[1], d + 1), lay(n[2], d + 1)]
        return sum(xs) / 2
    def draw(n, d, x):
        nonlocal body
        y = 14 + d * step
        if isinstance(n, str):
            body += R(x - 34, y, 68, 34, '#fff', INK, 1.8, 8) + T(x, y + 17, esc(n), 16, INK, w='800')
            return
        b, h = _qbox(x, y, qw, n[0], fs); body += b
        pos2 = []
        for k, ch in enumerate(n[1:3]):
            pos2.append(None)
        # 자식 위치 다시 계산
        cx = []
        for ch in n[1:3]:
            cx.append(_cx[id(ch)])
        for k, ch in enumerate(n[1:3]):
            x2 = cx[k]; y2 = 14 + (d + 1) * step
            body += L(x, y + h, x2, y2 - 3, INK, 1.8, 'k')
            mx, my = (x + x2) / 2, (y + h + y2) / 2
            body += R(mx - 30, my - 12, 60, 24, '#fff', 'none', 0, 6) + T(mx, my, '예' if k == 0 else '아니요', 15, BLU if k == 0 else RED, w='800')
            draw(ch, d + 1, x2)
    _cx = {}
    def calc(n):
        if isinstance(n, str):
            i = pos[0]; pos[0] += 1; x = 20 + (W - 40) * (i + 0.5) / nl; _cx[id(n)] = x; return x
        x = (calc(n[1]) + calc(n[2])) / 2; _cx[id(n)] = x; return x
    # 잎 문자열이 같으면 id 충돌 → 튜플로 감싸 고유화
    def uniq(n):
        if isinstance(n, str): return _Leaf(n)
        return (n[0], uniq(n[1]), uniq(n[2]))
    node = uniq(node)
    pos[0] = 0; x0 = calc(node)
    draw(node, 0, x0)
    return svg(W, H, body)


class _Leaf(str):
    pass


def bars(cats, series, unit=None, W=520, H=250, ymax=None, title=None, vals=True, colors=None):
    """묶음 막대그래프: cats=['t년','t+10년'], series=[('갑국',[20,30]),('을국',[..])]"""
    cl = colors or [BLU, RED, GRN, GOLD, '#8e5cc4']
    import math
    m_ = max(max(v for v in s[1] if v is not None) for s in series) * 1.12
    ymax = ymax or (math.ceil(m_ / 20) * 20 if m_ > 20 else math.ceil(m_ / 4) * 4)
    l, r, t, b = 46, 14, 34 if (title or unit) else 18, 44
    pw = W - l - r; ph = H - t - b
    body = R(3, 3, W - 6, H - 6, '#fff', '#c5cee0', 1.2, 8)
    if title: body += T(W / 2, 16, esc(title), 14, NAVY, w='800')
    if unit: body += T(W - 10, t - 10, esc(unit), 11.5, '#5a6b85', 'end', '500')
    body += L(l, t, l, t + ph, INK, 1.4) + L(l, t + ph, l + pw, t + ph, INK, 1.4)
    for k in range(5):
        v = ymax * k / 4; y = t + ph - ph * k / 4
        body += L(l - 4, y, l + pw, y, '#e3e8f1', 1) + T(l - 8, y, f'{v:.0f}', 11, '#5a6b85', 'end', '500')
    nc = len(cats); ns = len(series); gw = pw / nc; bw = min(34, gw * 0.7 / ns)
    for i, c in enumerate(cats):
        gx = l + gw * i + (gw - bw * ns) / 2
        for j, (nm, vs) in enumerate(series):
            v = vs[i]
            if v is None: continue
            h = ph * v / ymax; x = gx + bw * j
            body += R(x, t + ph - h, bw - 3, h, cl[j % len(cl)], 'none', 0, 2)
            if vals: body += T(x + (bw - 3) / 2, t + ph - h - 8, f'{v:g}', 11, INK, w='700')
        body += T(l + gw * i + gw / 2, t + ph + 15, esc(c), 12.5, INK, w='700')
    lx = l + 6
    for j, (nm, _) in enumerate(series):
        body += R(lx, H - 20, 12, 12, cl[j % len(cl)], 'none', 0, 2) + T(lx + 16, H - 14, esc(nm), 12, INK, 'start', '600')
        lx += 26 + tw(nm, 12)
    return svg(W, H, body)


def strata(kinds, W=540, labels=None, pct=None):
    """계층 구조 모양: kinds=['pyramid','diamond','hourglass'] 나란히. labels=['갑국','을국'] pct=[[상,중,하],...]"""
    n = len(kinds); cw_ = (W - 10) / n; H = 210
    body = R(3, 3, W - 6, H - 6, '#fffdf6', '#c9b98a', 1.2, 10)
    for i, k in enumerate(kinds):
        cx = 5 + cw_ * i + cw_ / 2; top, bot, half = 30, 165, min(80, cw_ / 2 - 14)
        wid = {'pyramid': [0.15, 0.55, 1.0], 'diamond': [0.35, 1.0, 0.35], 'hourglass': [1.0, 0.25, 1.0], 'oval': [0.5, 1.0, 0.5]}[k]
        ys = [top, top + 45, top + 90, bot]
        for j, lab in enumerate(['상층', '중층', '하층']):
            wt, wb = (wid[j], wid[j]) if k != 'pyramid' else ([0.0, 0.32, 0.66][j], [0.32, 0.66, 1.0][j])
            if k == 'diamond': wt, wb = [(0.1, 0.8), (0.8, 0.8), (0.8, 0.1)][j]
            if k == 'hourglass': wt, wb = [(1.0, 0.25), (0.25, 0.25), (0.25, 1.0)][j]
            y0, y1 = ys[j], ys[j + 1]
            pts = f'{cx-half*wt},{y0} {cx+half*wt},{y0} {cx+half*wb},{y1} {cx-half*wb},{y1}'
            fill = ['#f6d58e', '#cfe0f7', '#d8ecd9'][j]
            body += f"<polygon points='{pts}' fill='{fill}' stroke='{INK}' stroke-width='1.4'/>"
            t = lab + (f' {pct[i][j]}%' if pct else '')
            body += T(cx, (y0 + y1) / 2, esc(t), 12, INK, w='700')
        name = (labels[i] if labels else {'pyramid': '피라미드형', 'diamond': '다이아몬드형', 'hourglass': '모래시계형', 'oval': '타원형'}[k])
        body += T(cx, 188, esc(name), 14, NAVY, w='800')
    return svg(W, H, body)


def popyr(rows, W=520, title=None):
    """인구 구성 막대(가로 100% 막대): rows=[('t년',[유소년,부양,노년]),...]"""
    H = 40 + len(rows) * 40 + 30
    body = R(3, 3, W - 6, H - 6, '#fff', '#c5cee0', 1.2, 8)
    if title: body += T(W / 2, 18, esc(title), 14, NAVY, w='800')
    l = 80; pw = W - l - 20; cl = ['#9fc5f8', '#cfd8e6', '#f5b7a3']
    for i, (nm, v) in enumerate(rows):
        y = 36 + i * 40; x = l
        body += T(l - 10, y + 13, esc(nm), 13, INK, 'end', '700')
        for j, p in enumerate(v):
            w = pw * p / 100
            body += R(x, y, w, 26, cl[j], INK, 1, 0)
            if p: body += T(x + w / 2, y + 13, f'{p:g}', 12, INK, w='700')
            x += w
    lx = l
    for j, nm in enumerate(['유소년(0~14세)', '부양(15~64세)', '노년(65세 이상)']):
        body += R(lx, H - 22, 12, 12, cl[j], INK, 1, 0) + T(lx + 16, H - 16, nm, 11.5, INK, 'start', '600')
        lx += 22 + tw(nm, 11.5)
    return svg(W, H, body)


def survey(title, items, W=540, fs=13.5):
    """질문지 그림: items=[(질문, [선택지...])]"""
    blocks = []; H = 48
    for i, (q, ops) in enumerate(items):
        ql = wrap(f'{i+1}. {q}', W - 50, fs)
        ol = wrap('   '.join(f'{"①②③④⑤⑥"[j]} {o}' for j, o in enumerate(ops)), W - 64, fs - 0.5)
        blocks.append((ql, ol)); H += (len(ql) + len(ol)) * fs * 1.45 + 14
    body = R(6, 4, W - 12, H - 8, '#fff', '#8a97b0', 1.4, 4) + R(6, 4, W - 12, 34, '#eef2fa', '#8a97b0', 1.2, 4)
    body += T(W / 2, 21, esc(title), 14.5, NAVY, w='800')
    y = 50
    for ql, ol in blocks:
        for l in ql:
            body += T(22, y + fs * 0.6, esc(l), fs, INK, 'start', '700'); y += fs * 1.45
        for l in ol:
            body += T(36, y + fs * 0.6, esc(l), fs - 0.5, INK, 'start', '500'); y += fs * 1.45
        y += 14
    return svg(W, H, body)


def experiment(rows, W=540, fs=13):
    """실험 설계 그림: rows=[(집단 이름, [단계, 단계, ...])] 각 단계 상자를 화살표로 연결"""
    n = max(len(r[1]) for r in rows); lw = 92; bw = (W - lw - 20 - (n - 1) * 22) / n
    hts = [max(len(wrap(s, bw - 12, fs)) for s in st) * fs * 1.35 + 16 for _, st in rows]
    H = sum(hts) + 14 * (len(rows) + 1)
    body = R(4, 3, W - 8, H - 6, '#fffdf6', '#c9b98a', 1.2, 10); y = 14
    for (nm, st), h in zip(rows, hts):
        body += R(12, y, lw - 8, h, '#2b3a67', 'none', 0, 8) + T(12 + (lw - 8) / 2, y + h / 2, esc(nm), 13.5, '#fff', w='800')
        for j, s in enumerate(st):
            x = lw + 10 + j * (bw + 22)
            fill = '#fde8d8' if '처치' in s or '★' in s else '#eaf1fb'
            body += R(x, y, bw, h, fill, NAVY, 1.4, 8)
            ls = wrap(s.replace('★', ''), bw - 12, fs)
            for k, l in enumerate(ls):
                body += T(x + bw / 2, y + (h - len(ls) * fs * 1.35) / 2 + fs * 0.68 + k * fs * 1.35, esc(l), fs, INK, w='600')
            if j: body += L(x - 20, y + h / 2, x - 3, y + h / 2, INK, 1.6, 'k')
        y += h + 14
    return svg(W, H, body)


def hbars(items, title=None, unit='%', W=540, fs=12.5, vmax=None):
    """가로 막대그래프: items=[(항목 글, 값)]"""
    vmax = vmax or max(v for _, v in items) * 1.15
    lw = 250; pw = W - lw - 60
    hts = [max(len(wrap(t, lw - 16, fs)) * fs * 1.35 + 12, 30) for t, _ in items]
    top = 30 if title else 10
    H = top + sum(hts) + 12
    body = R(3, 3, W - 6, H - 6, '#fff', '#c5cee0', 1.2, 8)
    if title: body += T(W / 2, 17, esc(title), 14, NAVY, w='800')
    y = top
    for (t, v), h in zip(items, hts):
        tb, _ = textblock(12, y + (h - len(wrap(t, lw - 16, fs)) * fs * 1.35) / 2, t, lw - 16, fs)
        body += tb
        w = pw * v / vmax
        body += R(lw, y + h / 2 - 9, w, 18, BLU, 'none', 0, 3) + T(lw + w + 6, y + h / 2, f'{v:g}{unit}', 12.5, INK, 'start', '700')
        y += h
    body += L(lw, top, lw, H - 10, INK, 1.4)
    return svg(W, H, body)


def venn2(names, letters=('㉠', '㉡', '㉢'), title=None, W=520):
    """사회·문화용 2집합 벤다이어그램: 아래 '입장' 설명 문구를 소속 설명으로 바꿈."""
    s = venn(list(names), list(letters), W=W, title=title)
    a, b = esc(names[0]), esc(names[1])
    old = f'※ A는 {a}만의 입장, B는 {a}·{b}의 공통 입장, C는 {b}만의 입장임.'
    new = f'※ {letters[0]}은 {a}에만, {letters[1]}은 둘 다에, {letters[2]}은 {b}에만 해당함.'
    return s.replace(old, '')


_dialog0 = dialog


def dialog(items, kinds=None, **kw):
    """같은 이름은 같은 인물 그림으로, 교사는 교사 그림으로 그리는 대화 그림."""
    if kinds is None:
        seen = {}; kinds = []
        for lab, _ in items:
            if lab not in seen:
                n = len(seen)
                if lab in KINDS: seen[lab] = KINDS[lab]
                elif lab in ('교사', '선생님'): seen[lab] = ('t', n)
                else: seen[lab] = ('m' if n % 2 == 0 else 'f', n)
            kinds.append(seen[lab])
    return _dialog0(items, kinds, **kw)


def potbowl(W=540):
    """용광로(동화주의) vs 샐러드 볼(다문화주의) 그림."""
    H = 230; b = R(3, 3, W - 6, H - 6, '#fffdf6', '#c9b98a', 1.2, 10)
    cx = W * 0.27
    # 용광로: 쇳물 솥 + 불꽃 + 녹아드는 여러 색 조각
    b += P(f'M{cx-70},70 L{cx+70},70 L{cx+55},150 Q{cx},168 {cx-55},150 Z', '#5a4a3a', 2.5, '#7b6a58')
    b += f"<ellipse cx='{cx}' cy='72' rx='70' ry='12' fill='#ff8a1e' stroke='#c85a00' stroke-width='2'/>"
    for i, col in enumerate(['#5b8def', '#4dbb8a', '#ef7b6b', '#b07ce0']):
        x = cx - 45 + i * 30
        b += R(x - 8, 34 + (i % 2) * 8, 16, 16, col, '#333', 1.2, 3) + L(x, 52 + (i % 2) * 8, x, 64, '#999', 1.2, 'k')
    for i in range(5):
        x = cx - 40 + i * 20
        b += P(f'M{x},185 Q{x-8},170 {x},160 Q{x+8},170 {x},185 Z', '#e25a1c', 1, '#ffb020')
    b += T(cx, 210, '용광로 → 동화주의', 15, NAVY, w='800')
    b += T(cx, 112, '하나의 쇳물', 12, '#fff', w='700')
    # 샐러드 볼
    cx2 = W * 0.73
    b += P(f'M{cx2-80},100 Q{cx2},200 {cx2+80},100 Z', '#2f6f9f', 2.5, '#cfe6f5')
    items = [('#e74c3c', -45, 88), ('#27ae60', -15, 80), ('#f1c40f', 15, 86), ('#8e44ad', 45, 90), ('#e67e22', -30, 100), ('#2ecc71', 30, 100), ('#c0392b', 0, 96)]
    for col, dx, y in items:
        b += C(cx2 + dx, y, 12, col, '#333', 1.2)
    b += T(cx2, 140, '각자의 맛 유지', 12, NAVY, w='700')
    b += T(cx2, 210, '샐러드 볼 → 다문화주의', 15, NAVY, w='800')
    return svg(W, H, b)


def acc3(W=560, labels=('문화 동화', '문화 공존(병존)', '문화 융합'), notes=('A가 B에 흡수 → A 정체성 상실', 'A와 B가 나란히 존재', 'A+B → 새로운 제3의 문화 C')):
    """문화 접변의 결과 세 가지를 도형으로 나타낸 그림."""
    H = 200; cw_ = (W - 20) / 3; b = R(3, 3, W - 6, H - 6, '#fffdf6', '#c9b98a', 1.2, 10)
    for i in range(3):
        x0 = 10 + i * cw_; cx = x0 + cw_ / 2
        b += T(cx, 26, labels[i], 15, NAVY, w='800')
        if i == 0:
            b += C(cx - 40, 80, 18, '#5b8def', BLU) + T(cx - 40, 85, 'A', 13, '#fff', w='800')
            b += C(cx + 30, 80, 30, '#ef7b6b', RED) + T(cx + 30, 85, 'B', 14, '#fff', w='800')
            b += L(cx - 20, 80, cx - 2, 80, INK, 2, 'k')
            b += C(cx, 130, 30, '#ef7b6b', RED) + T(cx, 135, 'B', 14, '#fff', w='800')
        elif i == 1:
            b += C(cx - 30, 80, 22, '#5b8def', BLU) + T(cx - 30, 85, 'A', 13, '#fff', w='800')
            b += C(cx + 30, 80, 22, '#ef7b6b', RED) + T(cx + 30, 85, 'B', 13, '#fff', w='800')
            b += R(cx - 62, 112, 124, 40, 'none', '#888', 1.4, 8, '4 3')
            b += C(cx - 24, 132, 15, '#5b8def', BLU) + T(cx - 24, 137, 'A', 12, '#fff', w='800')
            b += C(cx + 24, 132, 15, '#ef7b6b', RED) + T(cx + 24, 137, 'B', 12, '#fff', w='800')
        else:
            b += C(cx - 30, 80, 22, '#5b8def', BLU) + T(cx - 30, 85, 'A', 13, '#fff', w='800')
            b += C(cx + 30, 80, 22, '#ef7b6b', RED) + T(cx + 30, 85, 'B', 13, '#fff', w='800')
            b += C(cx, 132, 24, '#a070d0', '#6b3fa0') + T(cx, 137, 'C', 14, '#fff', w='800')
        b += T(cx, 180, notes[i], 11.5, '#444', w='600')
    return svg(W, H, b)

from htmlfig import dtable, survey, experiment, bars, hbars  # 글자 그림은 HTML(폰에서 16px)
