# 고2 생활과 윤리 문제·요점정리용 SVG 그림 모음
# 모든 함수는 '<svg ...>...</svg>' 문자열을 돌려준다. 문제 box에 fig(...)로 넣는다.
import math, html, zlib

INK = '#24324a'; RED = '#d64545'; BLU = '#2f6fd1'; GRY = '#8a94a6'; GOLD = '#F5A623'; GRN = '#2e9d5b'
NAVY = '#2b3a67'; CREAM = '#fffaf0'; PAPER = '#fffdf6'
FONT = "font-family='Pretendard,Noto Sans KR,Malgun Gothic,sans-serif'"
_ID = [0]


def esc(s):
    return html.escape(s, quote=False)


def svg(w, h, body, maxw=None):
    mw = maxw or w
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' style='width:100%;max-width:{mw}px;height:auto;display:block;margin:6px auto' {FONT}>"
            f"<defs><marker id='eah' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0L10,5L0,10z' fill='{INK}'/></marker>"
            f"<marker id='eahr' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0L10,5L0,10z' fill='{RED}'/></marker></defs>"
            + body + '</svg>')


def T(x, y, s, size=14, c=INK, a='middle', w='600'):
    return f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{c}' text-anchor='{a}' font-weight='{w}' dominant-baseline='middle'>{s}</text>"


def L(x1, y1, x2, y2, c=INK, sw=2, arrow='', dash=''):
    m = {'': '', 'k': " marker-end='url(#eah)'", 'r': " marker-end='url(#eahr)'"}[arrow]
    d = f" stroke-dasharray='{dash}'" if dash else ''
    return f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{c}' stroke-width='{sw}' stroke-linecap='round'{d}{m}/>"


def C(x, y, r, fill='none', c=INK, sw=2):
    return f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='{fill}' stroke='{c}' stroke-width='{sw}'/>"


def R(x, y, w, h, fill='none', c=INK, sw=2, rx=6, dash=''):
    d = f" stroke-dasharray='{dash}'" if dash else ''
    return f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' rx='{rx}' fill='{fill}' stroke='{c}' stroke-width='{sw}'{d}/>"


def P(d, c=INK, sw=2, fill='none', arrow=''):
    m = {'': '', 'k': " marker-end='url(#eah)'", 'r': " marker-end='url(#eahr)'"}[arrow]
    return f"<path d='{d}' stroke='{c}' stroke-width='{sw}' fill='{fill}' stroke-linejoin='round' stroke-linecap='round'{m}/>"


# ---------- 글자 줄바꿈 ----------
def cw(ch, fs):
    o = ord(ch)
    if ch == ' ':
        return fs * 0.3
    if o < 128:
        return fs * 0.6
    return fs * 1.02


def tw(s, fs):
    return sum(cw(c, fs) for c in s)


def wrap(s, maxw, fs):
    out = []
    for para in s.split('\n'):
        words = para.split(' '); line = ''
        for w in words:
            cand = (line + ' ' + w) if line else w
            if tw(cand, fs) <= maxw:
                line = cand
            else:
                if line:
                    out.append(line)
                while tw(w, fs) > maxw:  # 아주 긴 단어
                    k = 1
                    while tw(w[:k + 1], fs) <= maxw:
                        k += 1
                    out.append(w[:k]); w = w[k:]
                line = w
        out.append(line)
    return out


def textblock(x, y, s, maxw, fs=14, lh=1.45, c=INK, a='start', w='500'):
    """여러 줄 글. (svg문자열, 높이) 반환. y = 첫 줄 위쪽."""
    ls = wrap(s, maxw, fs); body = ''
    for i, l in enumerate(ls):
        body += T(x, y + fs * 0.62 + i * fs * lh, esc(l), fs, c, a, w)
    return body, len(ls) * fs * lh


# ---------- 인물 ----------
SKIN = '#ffe0c2'
HAIR = ['#3b2a20', '#1f1f2e', '#6b4a2b', '#2a2a2a', '#8a5a3a']
SHIRT = ['#5b8def', '#ef7b6b', '#4dbb8a', '#b07be0', '#f0a83a', '#4aa8c9']


def person(x, y, s=1.0, kind='m', ci=0, label=None, face='smile'):
    """(x,y)=머리 중심. kind: m 남학생, f 여학생, t 선생님, w 서양 사상가(수염), e 동양 사상가(갓), n 승려, o 노인"""
    h = HAIR[ci % len(HAIR)]; sh = SHIRT[ci % len(SHIRT)]
    r = 17 * s; b = ''
    # 몸
    if kind in ('w',):
        b += P(f'M{x-22*s},{y+58*s} Q{x-20*s},{y+22*s} {x},{y+20*s} Q{x+20*s},{y+22*s} {x+22*s},{y+58*s} Z', '#7a6a4a', 1.5, '#efe6cf')
        b += P(f'M{x-8*s},{y+24*s} L{x+14*s},{y+56*s}', '#b9a878', 3)
    elif kind in ('e', 'o'):
        b += P(f'M{x-23*s},{y+58*s} Q{x-21*s},{y+22*s} {x},{y+20*s} Q{x+21*s},{y+22*s} {x+23*s},{y+58*s} Z', '#5d6b7a', 1.5, '#e9eef2' if kind == 'e' else '#d9cbb0')
        b += P(f'M{x-10*s},{y+22*s} L{x},{y+40*s} L{x+10*s},{y+22*s}', '#5d6b7a', 1.5)
    elif kind == 'n':
        b += P(f'M{x-23*s},{y+58*s} Q{x-21*s},{y+22*s} {x},{y+20*s} Q{x+21*s},{y+22*s} {x+23*s},{y+58*s} Z', '#8a5a2b', 1.5, '#d98c3a')
        b += P(f'M{x-12*s},{y+22*s} L{x+18*s},{y+58*s}', '#8a3a1b', 4)
    elif kind == 't':
        b += P(f'M{x-22*s},{y+58*s} Q{x-20*s},{y+22*s} {x},{y+20*s} Q{x+20*s},{y+22*s} {x+22*s},{y+58*s} Z', '#30405f', 1.5, '#3c5078')
        b += P(f'M{x-6*s},{y+21*s} L{x},{y+34*s} L{x+6*s},{y+21*s} Z', '#fff', 1, '#fff') + L(x, y + 26 * s, x, y + 44 * s, '#d64545', 3 * s)
    else:
        b += P(f'M{x-21*s},{y+58*s} Q{x-19*s},{y+22*s} {x},{y+20*s} Q{x+19*s},{y+22*s} {x+21*s},{y+58*s} Z', '#334', 1.2, sh)
        b += P(f'M{x-7*s},{y+20*s} L{x},{y+28*s} L{x+7*s},{y+20*s}', '#fff', 2)
    # 머리 뒤 (여학생 긴머리)
    if kind == 'f':
        b += P(f'M{x-r-2*s},{y-2*s} Q{x-r-4*s},{y+24*s} {x-r+6*s},{y+26*s} L{x+r-6*s},{y+26*s} Q{x+r+4*s},{y+24*s} {x+r+2*s},{y-2*s} Z', h, 1, h)
    b += C(x, y, r, SKIN, '#c98d68', 1.4)
    # 머리카락 / 모자
    if kind == 'e':
        b += P(f'M{x-r},{y-4*s} Q{x},{y-r-6*s} {x+r},{y-4*s} Z', '#222', 1, '#222')
        b += f"<ellipse cx='{x:.1f}' cy='{y-14*s:.1f}' rx='{32*s:.1f}' ry='{5*s:.1f}' fill='#2a2a2a' fill-opacity='.85'/>"
        b += R(x - 10 * s, y - 34 * s, 20 * s, 20 * s, '#2a2a2a', '#2a2a2a', 1, 5 * s)
        b += P(f'M{x-12*s},{y+6*s} Q{x},{y+30*s} {x+12*s},{y+6*s}', '#555', 1.2, '#666')  # 수염
    elif kind == 'w':
        b += P(f'M{x-r},{y-2*s} Q{x-r},{y-r-4*s} {x},{y-r-2*s} Q{x+r},{y-r-4*s} {x+r},{y-2*s} Q{x+r-4*s},{y-10*s} {x},{y-11*s} Q{x-r+4*s},{y-10*s} {x-r},{y-2*s} Z', '#9a9a9a', 1, '#cfcfcf')
        b += P(f'M{x-r+1*s},{y+2*s} Q{x-14*s},{y+34*s} {x},{y+36*s} Q{x+14*s},{y+34*s} {x+r-1*s},{y+2*s} Q{x},{y+14*s} {x-r+1*s},{y+2*s} Z', '#9a9a9a', 1, '#e4e4e4')
    elif kind == 'n':
        pass
    elif kind == 'o':
        b += P(f'M{x-r},{y-2*s} Q{x},{y-r-6*s} {x+r},{y-2*s} Q{x},{y-9*s} {x-r},{y-2*s} Z', '#aaa', 1, '#ddd')
    else:
        b += P(f'M{x-r-1*s},{y+2*s} Q{x-r},{y-r-5*s} {x+2*s},{y-r-2*s} Q{x+r+2*s},{y-r} {x+r+1*s},{y+2*s} Q{x+6*s},{y-8*s} {x-4*s},{y-6*s} Q{x-12*s},{y-5*s} {x-r-1*s},{y+2*s} Z', h, 1, h)
    if kind == 't':
        b += C(x - 7 * s, y + 1 * s, 5 * s, 'none', '#333', 1.3) + C(x + 7 * s, y + 1 * s, 5 * s, 'none', '#333', 1.3)
    # 얼굴
    ey = y + 1 * s
    b += C(x - 6 * s, ey, 1.7 * s, '#222', '#222', 0.5) + C(x + 6 * s, ey, 1.7 * s, '#222', '#222', 0.5)
    if kind not in ('w', 'e'):
        b += P(f'M{x-5*s},{y+8*s} Q{x},{y+12*s} {x+5*s},{y+8*s}', '#a0522d', 1.4)
        b += f"<ellipse cx='{x-10*s:.1f}' cy='{y+6*s:.1f}' rx='{3*s:.1f}' ry='{2*s:.1f}' fill='#ffb3b3' fill-opacity='.7'/><ellipse cx='{x+10*s:.1f}' cy='{y+6*s:.1f}' rx='{3*s:.1f}' ry='{2*s:.1f}' fill='#ffb3b3' fill-opacity='.7'/>"
    if label:
        b += R(x - 22 * s, y + 60 * s, 44 * s, 20 * s, '#fff', NAVY, 1.5, 10 * s) + T(x, y + 70.5 * s, esc(label), 12.5 * s, NAVY, w='800')
    return b


def bubble(x, y, w, h, tx, ty, fill='#fff', c=NAVY):
    """말풍선 사각형 + 꼬리(끝점 tx,ty)."""
    cx = min(max(tx, x + 18), x + w - 18); cy = min(max(ty, y + 14), y + h - 14)
    if tx < x:
        tail = f'M{x+1},{cy-8} L{tx},{ty} L{x+1},{cy+8}'
    elif tx > x + w:
        tail = f'M{x+w-1},{cy-8} L{tx},{ty} L{x+w-1},{cy+8}'
    elif ty > y + h:
        tail = f'M{cx-9},{y+h-1} L{tx},{ty} L{cx+9},{y+h-1}'
    else:
        tail = f'M{cx-9},{y+1} L{tx},{ty} L{cx+9},{y+1}'
    return R(x, y, w, h, fill, c, 1.8, 12) + P(tail + ' Z', c, 1.8, fill) + P(tail, fill, 3)


KINDS = {'갑': ('m', 0), '을': ('f', 1), '병': ('m', 2), '정': ('f', 3), '무': ('m', 4)}


def _kind(label, i, kinds):
    if kinds and i < len(kinds) and kinds[i]:
        k = kinds[i]
        return (k, i) if isinstance(k, str) else k
    return KINDS.get(label, ('m' if i % 2 == 0 else 'f', i))


def dialog(items, kinds=None, W=560, fs=14.5, title=None):
    """대화 그림. items=[(이름, 말)], 왼쪽·오른쪽 번갈아 배치."""
    y = 10; body = ''
    if title:
        body += T(W / 2, 18, esc(title), 15, NAVY, w='800'); y = 34
    for i, (lab, s) in enumerate(items):
        left = (i % 2 == 0)
        k, ci = _kind(lab, i, kinds)
        bw = W - 130
        tb, th = textblock(0, 0, s, bw - 28, fs)
        bh = max(th + 22, 64)
        px = 52 if left else W - 52
        bx = 108 if left else 22
        rowh = max(bh, 92) + 10
        py = y + 24
        body += person(px, py, 1.0, k, ci, lab)
        body += bubble(bx, y + 4, bw, bh, (bx - 12) if left else (bx + bw + 12), py + 4)
        tb, th = textblock(bx + 14, y + 4 + (bh - th) / 2, s, bw - 28, fs)
        body += tb
        y += rowh
    return svg(W, y + 6, R(1, 1, W - 2, y + 4, CREAM, '#e6dcc0', 1.2, 14) + body)


def lecture(s, label='강연자', kind='w', board=None, W=560, fs=14.5, ci=2):
    """강연하는 사상가 그림: 강연대 + 큰 말풍선 (+ 칠판 제목)."""
    bw = W - 150
    tb, th = textblock(0, 0, s, bw - 30, fs)
    top = 12 + (34 if board else 0)
    bh = max(th + 26, 80)
    H = top + max(bh + 20, 170) + 10
    body = R(1, 1, W - 2, H - 2, '#f4f7fb', '#cfd8e6', 1.2, 14)
    if board:
        body += R(W / 2 - 150, 8, 300, 28, '#2f5d50', '#7a5a2a', 3, 4) + T(W / 2, 22, esc(board), 14, '#fff', w='700')
    px, py = 66, top + 40
    body += person(px, py, 1.05, kind, ci)
    # 강연대
    body += P(f'M{px-34},{py+52} L{px+34},{py+52} L{px+28},{py+112} L{px-28},{py+112} Z', '#6b4a2b', 1.5, '#a87b4f')
    body += R(px - 38, py + 46, 76, 8, '#8a6239', '#6b4a2b', 1, 2)
    body += T(px, py + 84, esc(label), 13 if len(label) <= 4 else 11, '#fff', w='800')
    bx = 132
    body += bubble(bx, top + 4, bw, bh, bx - 14, py + 4)
    tb, th = textblock(bx + 15, top + 4 + (bh - th) / 2, s, bw - 30, fs)
    body += tb
    return svg(W, H, body)


def panel2(items, W=560, fs=14, kinds=None):
    """두(세) 사상가가 나란히 말하는 그림: 위에 말풍선, 아래에 인물."""
    n = len(items); cwid = (W - 20) / n
    tbs = []
    for lab, s in items:
        tb, th = textblock(0, 0, s, cwid - 36, fs); tbs.append(th)
    bh = max(tbs) + 30
    H = bh + 120
    body = R(1, 1, W - 2, H - 2, CREAM, '#e6dcc0', 1.2, 14)
    for i, (lab, s) in enumerate(items):
        x0 = 10 + i * cwid
        k, ci = _kind(lab, i, kinds)
        px = x0 + cwid / 2; py = bh + 34
        body += bubble(x0 + 6, 8, cwid - 12, bh - 8, px, py - 20)
        tb, th = textblock(x0 + 18, 8 + (bh - 8 - th) / 2, s, cwid - 36, fs)
        body += tb + person(px, py, 0.95, k, ci, lab)
    return svg(W, H, body)


def note(title, lines, W=540, fs=14.5, who='수업 노트'):
    """노트 필기 그림 (스프링 노트, 줄 공책)."""
    rows = []
    for l in lines:
        tb = wrap(l, W - 110, fs); rows.append(tb)
    nl = sum(len(r) for r in rows)
    lh = fs * 1.75; H = 70 + nl * lh + 16
    body = R(18, 6, W - 26, H - 12, '#fff', '#b8c4d6', 1.5, 8)
    body += R(18, 6, W - 26, 40, '#eaf1fb', '#b8c4d6', 1.5, 8)
    for k in range(int((H - 20) / 26)):
        body += C(18, 22 + k * 26, 5, '#fff', '#8a94a6', 1.6)
    body += T(44, 26, '📒 ' + esc(who), 12.5, '#5a6b85', 'start', '700') + T(W / 2 + 20, 26, esc(title), 15, NAVY, w='800')
    body += L(60, 46, 60, H - 8, '#f2a3a3', 1.2)
    y = 58
    for r in rows:
        for j, l in enumerate(r):
            body += L(30, y + lh - 4, W - 14, y + lh - 4, '#d6e2f2', 1)
            body += T(72 if j == 0 else 86, y + lh / 2, esc(l), fs, '#1f2d4d', 'start', '600' if j == 0 else '500')
            y += lh
    return svg(W, H, body)


def sheet(question, answer, W=560, fs=14, name='학생 답안', score=None):
    """서술형 평가 문제와 학생 답안 그림."""
    qb = wrap(question, W - 60, fs); ab = []
    for a in answer:
        ab += wrap(a, W - 70, fs)
    lh = fs * 1.6
    hq = len(qb) * lh + 20; ha = len(ab) * lh + 20
    H = 44 + hq + 30 + ha + 14
    body = R(1, 1, W - 2, H - 2, '#fff', '#9aa8c0', 1.5, 8)
    body += R(1, 1, W - 2, 32, NAVY, NAVY, 1, 8) + T(W / 2, 17, '서술형 평가', 15, '#fff', w='800')
    y = 44
    for l in qb:
        body += T(24, y + lh / 2, esc(l), fs, INK, 'start', '600'); y += lh
    y += 12
    body += R(16, y, W - 32, ha + 16, '#fbf7ea', '#c9a227', 1.4, 8, '5 4') + R(26, y - 10, 82, 20, '#fff', '#c9a227', 1.2, 10) + T(67, y, esc(name), 12, '#7a5a10', w='800')
    y += 14
    for l in ab:
        body += T(30, y + lh / 2, esc(l), fs, '#2a3a6a', 'start', '500'); y += lh
    if score:
        body += C(W - 50, 52, 22, 'none', RED, 2.5) + T(W - 50, 52, esc(score), 13, RED, w='800')
    return svg(W, H, body)


def interview(qas, W=560, fs=14, host='기자', guest='사상가', gk='w'):
    """가상 인터뷰: [(질문, 답)]."""
    body = ''; y = 10
    for i, (q, a) in enumerate(qas):
        tq, hq = textblock(0, 0, q, W - 170, fs); ta, ha = textblock(0, 0, a, W - 170, fs)
        hq += 20; ha += 20
        body += person(48, y + 22, 0.8, 'm' if i % 2 == 0 else 'f', 5, host if i == 0 else None)
        body += bubble(98, y, W - 140, hq, 86, y + 22, '#eaf3ff')
        body += textblock(112, y + 10, q, W - 170, fs, c='#1f3c80')[0]
        y += max(hq, 50) + 8
        body += person(W - 48, y + 22, 0.8, gk, 2, guest if i == 0 else None)
        body += bubble(40, y, W - 140, ha, W - 86, y + 22, '#fff8e6')
        body += textblock(54, y + 10, a, W - 170, fs)[0]
        y += max(ha, 64) + 24
    return svg(W, y + 4, R(1, 1, W - 2, y + 2, '#f7f9fc', '#d5dde9', 1.2, 14) + body)


def boxes(items, W=560, fs=14, cols=None, head_fill='#eef2fa'):
    """(가)(나)(다) 제시문 상자들: items=[(머리, 글)]."""
    n = len(items); cols = cols or (n if n <= 2 else 1)
    cwid = (W - 10 - 10 * (cols - 1)) / cols if cols > 1 else W - 10
    blocks = []
    for h, s in items:
        tb, th = textblock(0, 0, s, cwid - 28, fs); blocks.append(th)
    body = ''; y = 5
    rows = [items[i:i + cols] for i in range(0, n, cols)]
    bi = 0
    for row in rows:
        hh = max(blocks[bi:bi + len(row)]) + 44
        for j, (h, s) in enumerate(row):
            x = 5 + j * (cwid + 10)
            body += R(x, y, cwid, hh, '#fff', '#9aa8c0', 1.4, 8) + R(x, y, cwid, 26, head_fill, '#9aa8c0', 1.4, 8)
            body += T(x + cwid / 2, y + 13, esc(h), 14, NAVY, w='800')
            body += textblock(x + 14, y + 34, s, cwid - 28, fs)[0]
            bi += 1
        y += hh + 8
    return svg(W, y, body)


def venn(names, letters=None, W=520, title=None):
    """두(세) 입장 비교 벤다이어그램. names=['갑','을'] → A(갑만) B(공통) C(을만)."""
    body = ''; top = 30 if title else 6
    if title:
        body += T(W / 2, 16, esc(title), 14, NAVY, w='800')
    if len(names) == 2:
        top += 22; H = top + 190
        cx1, cx2, cy, r = W / 2 - 70, W / 2 + 70, top + 92, 110 * 0.82
        body += f"<circle cx='{cx1}' cy='{cy}' r='{r}' fill='#5b8def' fill-opacity='.16' stroke='{BLU}' stroke-width='2'/>"
        body += f"<circle cx='{cx2}' cy='{cy}' r='{r}' fill='#ef7b6b' fill-opacity='.16' stroke='{RED}' stroke-width='2'/>"
        body += T(cx1 - 60, top - 6, esc(names[0]), 15, BLU, w='800') + T(cx2 + 60, top - 6, esc(names[1]), 15, RED, w='800')
        lt = letters or ['A', 'B', 'C']
        for (x, l) in zip([cx1 - 40, W / 2, cx2 + 40], lt):
            body += C(x, cy, 15, '#fff', NAVY, 1.8) + T(x, cy + 1, l, 15, NAVY, w='800')
        body += T(W / 2, H - 8, f'※ A는 {names[0]}만의 입장, B는 {names[0]}·{names[1]}의 공통 입장, C는 {names[1]}만의 입장임.', 12, '#5a6b85', w='500')
        return svg(W, H, body)
    top += 16; H = top + 312
    r = 92; cs = [(W / 2 - 62, top + 100), (W / 2 + 62, top + 100), (W / 2, top + 185)]
    cols = [(BLU, '#5b8def'), (RED, '#ef7b6b'), (GRN, '#4dbb8a')]
    for (x, y), (c, f) in zip(cs, cols):
        body += f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' fill-opacity='.14' stroke='{c}' stroke-width='2'/>"
    body += T(cs[0][0] - 80, top - 4, esc(names[0]), 15, BLU, w='800') + T(cs[1][0] + 80, top - 4, esc(names[1]), 15, RED, w='800') + T(cs[2][0], cs[2][1] + r + 14, esc(names[2]), 15, GRN, w='800')
    lt = letters or list('ABCDEFG')
    pos = [(cs[0][0] - 42, top + 80), (W / 2, top + 72), (cs[1][0] + 42, top + 80), (W / 2 - 42, top + 150), (W / 2, top + 128), (W / 2 + 42, top + 150), (W / 2, top + 210)]
    for (x, y), l in zip(pos, lt):
        if l: body += C(x, y, 13, '#fff', NAVY, 1.6) + T(x, y + 1, l, 13.5, NAVY, w='800')
    return svg(W, H, body)


def qtable_svg(rows, cols, marks=None, W=560, fs=13.5, head='질문'):
    """질문표: rows=질문 목록, cols=['갑','을'], marks[i][j] = '예'/'아니요'/㉠ 등."""
    cw0 = W - 10 - 70 * len(cols)
    hts = [max(len(wrap(r, cw0 - 20, fs)) * fs * 1.45 + 14, 34) for r in rows]
    H = 34 + sum(hts) + 6
    body = R(5, 3, W - 10, H - 6, '#fff', '#9aa8c0', 1.4, 6) + R(5, 3, W - 10, 31, '#eef2fa', '#9aa8c0', 1.4, 6)
    body += T(5 + cw0 / 2, 19, esc(head), 14, NAVY, w='800')
    for j, c in enumerate(cols):
        x = 5 + cw0 + 70 * j
        body += L(x, 3, x, H - 3, '#9aa8c0', 1.2) + T(x + 35, 19, esc(c), 14, NAVY, w='800')
    y = 34
    for i, r in enumerate(rows):
        body += L(5, y, W - 5, y, '#c5cee0', 1)
        tb, th = textblock(16, y + (hts[i] - len(wrap(r, cw0 - 20, fs)) * fs * 1.45) / 2, r, cw0 - 20, fs)
        body += tb
        if marks:
            for j, m in enumerate(marks[i]):
                body += T(5 + cw0 + 70 * j + 35, y + hts[i] / 2, esc(m), 14, RED if m in ('예', '○') else INK, w='700')
        y += hts[i]
    return svg(W, H, body)


def search(query, results, W=560, fs=13.5):
    """검색 화면 그림."""
    rs = [wrap(r, W - 70, fs) for r in results]
    H = 84 + sum(len(r) * fs * 1.5 + 14 for r in rs) + 10
    body = R(2, 2, W - 4, H - 4, '#fff', '#9aa8c0', 1.5, 10) + R(2, 2, W - 4, 28, '#e9edf4', '#9aa8c0', 1.5, 10)
    for k, c in enumerate(['#ff6b6b', '#ffd43b', '#51cf66']):
        body += C(20 + k * 16, 16, 5, c, c, 1)
    body += R(30, 40, W - 60, 32, '#fff', BLU, 2, 16) + T(48, 56, '🔍', 14, INK, 'start') + T(72, 56, esc(query), 15, INK, 'start', '700')
    y = 84
    for r in rs:
        body += R(30, y, W - 60, len(r) * fs * 1.5 + 8, '#f7f9fc', '#e1e7f0', 1, 6)
        for j, l in enumerate(r):
            body += T(42, y + 4 + fs * 0.75 + j * fs * 1.5, esc(l), fs, INK, 'start', '500')
        y += len(r) * fs * 1.5 + 14
    return svg(W, H, body)


def chart_lines(series, xlabel='', ylabel='', W=520, H=240, labels=None, marks=None):
    """간단 선 그래프: series=[(이름, 색, [(x0..1,y0..1),...])]."""
    x0, y0, x1, y1 = 50, H - 40, W - 30, 24
    body = R(1, 1, W - 2, H - 2, '#fff', '#d5dde9', 1.2, 10)
    body += L(x0, y0, x1 + 8, y0, INK, 2, 'k') + L(x0, y0, x0, y1 - 8, INK, 2, 'k')
    body += T((x0 + x1) / 2, H - 16, esc(xlabel), 13, INK, w='700') + f"<text x='22' y='{(y0 + y1) / 2:.1f}' font-size='13' fill='{INK}' text-anchor='middle' font-weight='700' transform='rotate(-90 22 {(y0 + y1) / 2:.1f})'>{esc(ylabel)}</text>"
    for name, c, pts in series:
        d = 'M' + ' L'.join(f'{x0 + (x1 - x0) * px:.1f},{y0 - (y0 - y1) * py:.1f}' for px, py in pts)
        body += P(d, c, 3)
        lx, ly = pts[-1]
        body += T(x0 + (x1 - x0) * lx - 4, y0 - (y0 - y1) * ly - 14, esc(name), 13, c, 'end', '800')
    for (px, py, s) in (marks or []):
        body += T(x0 + (x1 - x0) * px, y0 - (y0 - y1) * py, esc(s), 13.5, RED, w='800')
    return svg(W, H, body)


def flow(steps, W=560, fs=13.5, colors=None):
    """가로 흐름도: steps=[글, ...] 화살표로 연결 (여러 줄 자동)."""
    n = len(steps); bw = (W - 20 - (n - 1) * 26) / n
    ths = [len(wrap(s, bw - 16, fs)) * fs * 1.4 for s in steps]
    bh = max(ths) + 22; H = bh + 16
    body = ''
    for i, s in enumerate(steps):
        x = 10 + i * (bw + 26)
        f = (colors[i] if colors else ['#eaf1fb', '#fdf1e2', '#e9f7ef', '#f4ecfb', '#fff4d6'][i % 5])
        body += R(x, 8, bw, bh, f, '#8a9ab5', 1.4, 10)
        tb, th = textblock(x + bw / 2, 8 + (bh - ths[i]) / 2, s, bw - 16, fs, a='middle', w='600')
        body += tb
        if i < n - 1:
            body += L(x + bw + 3, 8 + bh / 2, x + bw + 22, 8 + bh / 2, INK, 2.2, 'k')
    return svg(W, H, body)


def scale(left, right, points, W=560, title=None):
    """수직선(스펙트럼) 위 입장 위치: points=[(0~1, 라벨)]."""
    H = 110 if not title else 130; top = 0 if not title else 22
    body = ''
    if title:
        body += T(W / 2, 14, esc(title), 14, NAVY, w='800')
    y = top + 52
    body += L(40, y, W - 40, y, INK, 2.5, 'k') + L(W - 40, y, 40, y, INK, 2.5, 'k')
    body += T(40, y + 26, esc(left), 13, BLU, 'start', '700') + T(W - 40, y + 26, esc(right), 13, RED, 'end', '700')
    for p, lab in points:
        x = 50 + (W - 100) * p
        body += C(x, y, 7, GOLD, '#b77b00', 1.6) + R(x - 26, y - 40, 52, 24, '#fff', NAVY, 1.4, 12) + T(x, y - 28, esc(lab), 13, NAVY, w='800')
    return svg(W, H, body)


# ---------- 요점정리용: 이름표 달린 개념도 ----------
def concept(center, branches, W=520, fs=13):
    """가운데 개념 + 둘레 가지(이름, 설명). 이름을 모두 적은 참고서식 그림."""
    n = len(branches); cx = W / 2
    rows = (n + 1) // 2; bw = (W - 60) / 2 - 70
    bhs = [max(len(wrap(d, bw - 16, fs - 1)) * (fs - 1) * 1.4 + 34, 56) for _, d in branches]
    H = max(sum(bhs[0::2]), sum(bhs[1::2])) + 12 * rows + 30
    body = R(1, 1, W - 2, H - 2, '#fffdf7', '#e6dfcc', 1.2, 12)
    cy = H / 2
    yl = 15; yr = 15
    for i, (nm, d) in enumerate(branches):
        left = i % 2 == 0
        x = 14 if left else W - 14 - bw
        y = yl if left else yr
        h = bhs[i]
        col = ['#5b8def', '#ef7b6b', '#4dbb8a', '#b07be0', '#f0a83a', '#4aa8c9'][i % 6]
        body += L(x + bw if left else x, y + h / 2, cx + (-58 if left else 58), cy, col, 2)
        body += R(x, y, bw, h, '#fff', col, 2, 10) + R(x, y, bw, 24, col, col, 1, 10) + R(x, y + 12, bw, 12, col, col, 0, 0)
        body += T(x + bw / 2, y + 13, esc(nm), 13.5, '#fff', w='800')
        body += textblock(x + 8, y + 30, d, bw - 16, fs - 1, w='500')[0]
        if left:
            yl += h + 12
        else:
            yr += h + 12
    cl = wrap(center, 104, 15)
    ch = len(cl) * 21 + 22
    body += R(cx - 60, cy - ch / 2, 120, ch, NAVY, NAVY, 1, 14)
    for k, l in enumerate(cl):
        body += T(cx, cy - ch / 2 + 21 + k * 21, esc(l), 15, '#fff', w='800')
    return svg(W, H, body)


def compare_svg(cols, rows, W=520, fs=12.5, title=None):
    """비교표: cols=['구분','A','B'], rows=[[...],...]."""
    n = len(cols); w0 = 86; wc = (W - 10 - w0) / (n - 1)
    hts = []
    for r in rows:
        m = max(len(wrap(c, (w0 if j == 0 else wc) - 12, fs)) for j, c in enumerate(r))
        hts.append(m * fs * 1.4 + 14)
    top = 26 if title else 3
    H = top + 30 + sum(hts) + 6
    body = ''
    if title:
        body += T(W / 2, 13, esc(title), 14, NAVY, w='800')
    body += R(5, top, W - 10, H - top - 3, '#fff', '#9aa8c0', 1.4, 6)
    cl = ['#2b3a67', '#2f6fd1', '#d64545', '#2e9d5b', '#b07be0']
    for j, c in enumerate(cols):
        x = 5 if j == 0 else 5 + w0 + wc * (j - 1); w = w0 if j == 0 else wc
        body += R(x, top, w, 28, cl[j % 5] if j else '#eef2fa', '#9aa8c0', 1, 0) + T(x + w / 2, top + 14, esc(c), 13.5, '#fff' if j else NAVY, w='800')
    y = top + 28
    for i, r in enumerate(rows):
        body += L(5, y, W - 5, y, '#c5cee0', 1)
        for j, c in enumerate(r):
            x = 5 if j == 0 else 5 + w0 + wc * (j - 1); w = w0 if j == 0 else wc
            ls = wrap(c, w - 12, fs)
            for k, l in enumerate(ls):
                body += T(x + (w / 2 if j == 0 else 8), y + (hts[i] - len(ls) * fs * 1.4) / 2 + fs * 0.7 + k * fs * 1.4, esc(l), fs, NAVY if j == 0 else INK, 'middle' if j == 0 else 'start', '800' if j == 0 else '500')
        y += hts[i]
    for j in range(1, n):
        x = 5 + w0 + wc * (j - 1)
        body += L(x, top, x, H - 3, '#c5cee0', 1)
    return svg(W, H, body)


def portraits(people, W=520):
    """사상가 초상 줄: people=[(이름, kind, 한줄)] — 요점정리용(이름 표시)."""
    n = len(people); cwid = W / n
    H = 160
    body = R(1, 1, W - 2, H - 2, '#fffdf7', '#e6dfcc', 1.2, 12)
    for i, (nm, k, s) in enumerate(people):
        x = cwid * i + cwid / 2
        body += person(x, 42, 0.95, k, i)
        body += R(x - cwid / 2 + 8, 104, cwid - 16, 22, NAVY, NAVY, 1, 11) + T(x, 115, esc(nm), 13, '#fff', w='800')
        for j, l in enumerate(wrap(s, cwid - 14, 11.5)[:2]):
            body += T(x, 136 + j * 14, esc(l), 11.5, INK, w='600')
    return svg(W, H, body)


def fig(s):
    return '<div class="fig">' + s + '</div>'


def bogi(*l):
    if len(l) == 1 and isinstance(l[0], (list, tuple)): l = tuple(l[0])
    return '<div class="bogi">' + '<br>'.join(l) + '</div>'


def bx(s):
    return '<div class="bx">' + s + '</div>'


def tree(leaves, qs=None, W=560):
    """학교 시험식 순서도: 질문 A → 예: leaves[0] / 아니요 → 질문 B → 예: leaves[1] / 아니요: leaves[2] ...
    leaves=['갑','을','병'] (질문 수 = len(leaves)-1), qs=['A','B']"""
    n = len(leaves); qs = qs or list('ABCD')[:n - 1]
    rowh = 62; H = 30 + rowh * (n - 1) + 30
    body = R(6, 4, W - 12, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    qx, qw, lx = 40, 230, 400
    for i in range(n - 1):
        y = 22 + i * rowh
        body += R(qx, y, qw, 40, '#eaf1fb', NAVY, 1.6, 20)
        body += T(qx + qw / 2, y + 20, '질문 ' + qs[i], 15, NAVY, w='800')
        body += L(qx + qw, y + 20, lx - 6, y + 20, INK, 2, 'k') + T((qx + qw + lx) / 2, y + 10, '예', 13, BLU, w='800')
        body += R(lx, y + 2, 110, 36, '#fff', INK, 1.6, 8) + T(lx + 55, y + 20, esc(leaves[i]), 15, INK, w='800')
        if i < n - 2:
            body += L(qx + qw / 2, y + 40, qx + qw / 2, y + rowh - 4, INK, 2, 'k') + T(qx + qw / 2 + 30, y + 51, '아니요', 12.5, RED, w='800')
        else:
            yy = y + rowh
            body += L(qx + qw / 2, y + 40, qx + qw / 2, yy + 20, INK, 2) + L(qx + qw / 2, yy + 20, lx - 6, yy + 20, INK, 2, 'k')
            body += T(qx + qw / 2 + 30, y + 51, '아니요', 12.5, RED, w='800')
            body += R(lx, yy + 2, 110, 36, '#fff', INK, 1.6, 8) + T(lx + 55, yy + 20, esc(leaves[-1]), 15, INK, w='800')
    return svg(W, H + 8, body)


def critic(a='갑', b='을', la='A', lb='B', W=520):
    """(가)의 대화를 (나) 그림으로: a→b 비판 A, b→a 비판 B"""
    H = 150
    body = R(6, 4, W - 12, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    body += C(110, 75, 42, '#eaf1fb', BLU, 2) + T(110, 76, esc(a), 18, BLU, w='800')
    body += C(W - 110, 75, 42, '#fdeeee', RED, 2) + T(W - 110, 76, esc(b), 18, RED, w='800')
    body += P(f'M160,55 Q{W/2},10 {W-162},55', INK, 2, arrow='k') + R(W / 2 - 18, 18, 36, 26, '#fff', NAVY, 1.6, 13) + T(W / 2, 31, la, 14, NAVY, w='800')
    body += P(f'M{W-160},96 Q{W/2},140 162,96', INK, 2, arrow='k') + R(W / 2 - 18, 106, 36, 26, '#fff', NAVY, 1.6, 13) + T(W / 2, 119, lb, 14, NAVY, w='800')
    cap = f'※ {la}는 {a}이(가) {b}에게, {lb}는 {b}이(가) {a}에게 제기할 비판임.'
    body2 = T(W / 2, H + 8, cap, 12, '#5a6b85', w='500')
    return svg(W, H + 20, body + body2)


def syllogism(major, minor, concl, W=560, fs=14, labels=('대전제(도덕 원리)', '소전제(사실 판단)', '결론(도덕 판단)')):
    """도덕 추론 삼단 논법 상자"""
    rows = [(labels[0], major, '#eaf1fb'), (labels[1], minor, '#fdf1e2'), (labels[2], concl, '#e9f7ef')]
    lw = 150; tw_ = W - 40 - lw; y = 10; body = ''
    for lab, s, f in rows:
        h = max(1, len(wrap(s, tw_ - 20, fs))) * fs * 1.45 + 18
        body += R(14, y, lw, h, f, '#8a9ab5', 1.4, 8) + T(14 + lw / 2, y + h / 2, esc(lab), 13, NAVY, w='800')
        body += R(14 + lw + 8, y, tw_, h, '#fff', '#8a9ab5', 1.4, 8)
        tb, th = textblock(14 + lw + 18, y + 9, s, tw_ - 20, fs)
        body += tb; y += h + 10
    return svg(W, y + 4, body)


def classroom(question, students, board_title=None, board_lines=None, W=560, fs=13.5):
    """교사 질문 + 칠판 + 학생 답변 말풍선 (자이스토리식 수업 장면). students=[(이름, 말)]"""
    body = ''; y = 8
    if board_lines:
        bl = []
        for l in board_lines:
            bl += wrap(l, W - 220, 13)
        bh = 30 + len(bl) * 19
        body += R(14, y, W - 190, bh, '#fff', '#8a9ab5', 1.6, 6)
        if board_title: body += T(14 + (W - 190) / 2, y + 15, esc(board_title), 13.5, NAVY, w='800')
        for i, l in enumerate(bl):
            body += T(26, y + 34 + i * 19, esc(l), 13, INK, a='start', w='500')
        top_h = bh
    else:
        top_h = 70
    # 교사
    bw = 116 if board_lines else 300
    tb, th = textblock(0, 0, question, bw - 16, 13)
    qh = th + 20
    body += bubble(W - 56 - bw, y + 2, bw, qh, W - 66, y + qh + 16)
    tb, th = textblock(W - 48 - bw, y + 2 + (qh - th) / 2, question, bw - 16, 13)
    body += tb + person(W - 50, y + qh + 40, 1.0, 't', 0, '교사')
    y0 = max(top_h, qh + 110) + 30
    n = len(students); cw_ = (W - 20) / n
    ths = [textblock(0, 0, s, cw_ - 30, fs)[1] for _, s in students]
    bh = max(ths) + 22
    for i, (lab, s) in enumerate(students):
        x0 = 10 + i * cw_
        k, ci = _kind(lab, i, None)
        px = x0 + cw_ / 2
        body += bubble(x0 + 5, y0, cw_ - 10, bh, px, y0 + bh + 16)
        tb, th = textblock(x0 + 15, y0 + (bh - ths[i]) / 2, s, cw_ - 30, fs)
        body += tb + person(px, y0 + bh + 38, 0.9, k, ci, lab)
    H = y0 + bh + 116
    return svg(W, H, R(1, 1, W - 2, H - 2, '#f6f9fc', '#cfd8e6', 1.2, 14) + body)


def comic(panels, W=560, fs=13):
    """4컷 만화: panels=[(말하는 사람 종류 'f'|'m'|'t'|'w', 말, 이름)] 2x2 칸."""
    n = len(panels); cols = 2; rows = (n + 1) // 2
    cw_ = (W - 30) / 2
    ths = [textblock(0, 0, s, cw_ - 110, fs)[1] for _, s, _ in panels]
    ch = max(max(ths) + 30, 120)
    body = ''
    for i, (k, s, lab) in enumerate(panels):
        r_, c_ = divmod(i, 2)
        x0 = 10 + c_ * (cw_ + 10); y0 = 10 + r_ * (ch + 10)
        body += R(x0, y0, cw_, ch, '#fff', INK, 1.6, 4)
        body += R(x0, y0 + ch - 20, 20, 20, '#fff', INK, 1.2, 0) + T(x0 + 10, y0 + ch - 10, str(i + 1), 12, INK, w='800')
        body += person(x0 + 44, y0 + ch / 2 - 18, 0.9, k, i, lab)
        bw = cw_ - 96
        tb, th = textblock(0, 0, s, bw - 16, fs)
        body += bubble(x0 + 86, y0 + 8, bw, ch - 16, x0 + 70, y0 + ch / 2 - 14)
        tb, th = textblock(x0 + 94, y0 + 8 + (ch - 16 - th) / 2, s, bw - 16, fs)
        body += tb
    H = 10 + rows * (ch + 10)
    return svg(W, H, body)


def letter(lines, to=None, frm=None, W=540, fs=14):
    """가상 편지(두루마리) 그림."""
    txt = ' '.join(lines)
    tb, th = textblock(0, 0, txt, W - 120, fs, lh=1.55)
    H = th + 70 + (22 if to else 0) + (22 if frm else 0)
    body = R(30, 14, W - 60, H - 28, '#fbf6e9', '#b9a67a', 1.6, 4)
    body += f"<ellipse cx='{W/2}' cy='16' rx='{W/2-24}' ry='9' fill='#e9dcb8' stroke='#b9a67a' stroke-width='1.4'/>"
    body += f"<ellipse cx='{W/2}' cy='{H-16}' rx='{W/2-24}' ry='9' fill='#e9dcb8' stroke='#b9a67a' stroke-width='1.4'/>"
    y = 34
    if to:
        body += T(60, y + 4, esc(to), 14, INK, a='start', w='700'); y += 24
    tb, th = textblock(60, y, txt, W - 120, fs, lh=1.55)
    body += tb; y += th + 8
    if frm:
        body += T(W - 60, y + 6, esc(frm), 13.5, INK, a='end', w='700')
    return svg(W, H, body)


def tree2(a='갑', b='을', W=520):
    """자이스토리식 순서도: 질문 A ─예→ 질문 B ─예→ (a의 입장) / A ─아니요→ 질문 C ─예→ (b의 입장)"""
    H = 300
    body = R(6, 4, W - 12, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    body += R(30, 18, 150, 44, '#fff', INK, 1.6, 10) + T(105, 34, '사상가 ' + esc(a) + ', ' + esc(b) + '의', 12.5, INK) + T(105, 50, '입장을 탐구한다.', 12.5, INK)
    def dia(cx, cy, lab):
        return P(f'M{cx-60},{cy} L{cx},{cy-24} L{cx+60},{cy} L{cx},{cy+24} Z', NAVY, 1.8, '#eaf1fb') + T(cx, cy + 1, lab, 16, NAVY, w='800')
    ax, ay = 105, 110; bx_, by = 105, 190; cx, cy = 330, 190
    body += L(105, 62, 105, 84, INK, 2, 'k') + dia(ax, ay, 'A') + dia(bx_, by, 'B') + dia(cx, cy, 'C')
    body += L(ax, ay + 24, bx_, by - 26, INK, 2, 'k') + T(ax + 16, 152, '예', 13, BLU, w='800')
    body += L(ax + 60, ay, cx, ay, INK, 2) + L(cx, ay, cx, cy - 26, INK, 2, 'k') + T(250, ay - 10, '아니요', 13, RED, w='800')
    body += L(bx_, by + 24, bx_, 246, INK, 2, 'k') + T(bx_ + 16, 232, '예', 13, BLU, w='800')
    body += L(cx, cy + 24, cx, 246, INK, 2, 'k') + T(cx + 16, 232, '예', 13, BLU, w='800')
    body += R(45, 248, 120, 36, '#fff', INK, 1.6, 8) + T(105, 266, esc(a) + '의 입장', 14, INK, w='800')
    body += R(270, 248, 120, 36, '#fff', INK, 1.6, 8) + T(330, 266, esc(b) + '의 입장', 14, INK, w='800')
    body += R(410, 18, 96, 92, '#fff', '#8a9ab5', 1.2, 4) + T(458, 32, '〈범례〉', 11.5, INK) + T(458, 52, '◇ 질문', 11.5, INK) + T(458, 70, '→ 판단 방향', 11.5, INK) + T(458, 90, '□ 사상가 입장', 11.5, INK)
    return svg(W, H, body)


def news(head, text, W=540, fs=13.5, paper='○○신문', date='○○○○년 ○○월 ○○일'):
    """신문 칼럼 그림: 상단 신문 이름·날짜, 제목 띠, 본문, 아래 물결선"""
    tb, th = textblock(26, 74, text, W - 52, fs)
    H = 74 + th + 34
    body = R(4, 4, W - 8, H - 8, '#fff', '#9aa3b2', 1.4, 4)
    body += T(20, 22, esc(paper), 12, '#5a6b85', a='start') + T(W - 20, 22, esc(date), 12, '#5a6b85', a='end')
    body += L(14, 32, W - 14, 32, INK, 1.6) + R(14, 38, W - 28, 26, '#f0f2f6', 'none', 0, 0) + T(W / 2, 52, esc(head), 14.5, NAVY, w='800')
    body += tb
    yy = H - 18
    body += P(' '.join(f'{"M" if i == 0 else "L"}{14 + i * 16},{yy + (4 if i % 2 else -4)}' for i in range((W - 28) // 16 + 1)), '#9aa3b2', 1.4)
    return svg(W, H, body)


def cube(points, legend, W=540):
    """자이스토리식 3차원 상대 위치 그림. points=[(라벨,(x,y,z))] x,y,z∈{0,1}; legend=['X: ...','Y: ...','Z: ...']
    X: 오른쪽(높음), Y: 앞쪽 왼아래(높음), Z: 위(높음). 원점은 뒤쪽 아래 왼쪽."""
    ox, oy = 120, 200; X = (170, 0); Y = (-70, 50); Z = (0, -140)
    def pt(x, y, z): return (ox + X[0] * x + Y[0] * y + Z[0] * z, oy + X[1] * x + Y[1] * y + Z[1] * z)
    body = R(4, 4, W - 8, 284, '#fffdf6', '#c9b98a', 1.4, 12)
    edges = []
    for a in range(2):
        for b in range(2):
            edges += [((0, a, b), (1, a, b)), ((a, 0, b), (a, 1, b)), ((a, b, 0), (a, b, 1))]
    for p, q in edges:
        (x1, y1), (x2, y2) = pt(*p), pt(*q)
        hidden = (p[1] == 0 and q[1] == 0 and (p[0] == 0 or q[0] == 0) and False)
        body += L(x1, y1, x2, y2, '#8a9ab5', 1.3, dash='4,3')
    # 축
    x0, y0 = pt(0, 0, 0)
    body += L(x0, y0, pt(1.25, 0, 0)[0], y0, INK, 1.8, 'k') + T(pt(1.25, 0, 0)[0] + 12, y0 + 4, 'X', 14, INK, w='800')
    body += L(x0, y0, x0, pt(0, 0, 1.25)[1], INK, 1.8, 'k') + T(x0, pt(0, 0, 1.25)[1] - 8, 'Z', 14, INK, w='800')
    yx, yy = pt(0, 1.3, 0); body += L(x0, y0, yx, yy, INK, 1.8, 'k') + T(yx - 10, yy + 6, 'Y', 14, INK, w='800')
    body += T(x0 + 10, y0 + 16, '낮음', 11, '#5a6b85') + T(pt(1, 0, 0)[0], y0 + 16, '높음', 11, '#5a6b85')
    body += T(x0 - 26, pt(0, 0, 1)[1], '높음', 11, '#5a6b85') + T(pt(0, 1, 0)[0] - 28, pt(0, 1, 0)[1] - 4, '높음', 11, '#5a6b85')
    for lab, (x, y, z) in points:
        px, py = pt(x, y, z)
        body += C(px, py, 5, NAVY, NAVY, 1) + T(px + 14, py - 10, lab, 15, RED, w='800')
    ly = 40
    for l in legend:
        tb, th = textblock(350, ly, l, W - 370, 12.5)
        body += tb; ly += th + 8
    return svg(W, 292, body)


def track(n=5, start='출발', labels=None, W=540):
    """말 이동 게임판: 출발 → A → B → C → D → E"""
    labels = labels or list('ABCDE')[:n]
    cells = [start] + labels; k = len(cells)
    cw_ = (W - 30) / k; body = R(4, 4, W - 8, 56, '#f6f9fc', '#cfd8e6', 1.2, 10)
    for i, c in enumerate(cells):
        x = 15 + i * cw_
        body += R(x + 4, 14, cw_ - 26, 36, '#fff3c4' if i == 0 else '#fff', INK, 1.6, 6) + T(x + 4 + (cw_ - 26) / 2, 32, esc(c), 15, INK, w='800')
        if i < k - 1:
            body += L(x + cw_ - 20, 32, x + cw_ + 2, 32, INK, 2.4, 'k')
    return svg(W, 64, body)


def critic3(a='갑', b='을', c='병', W=520):
    """세 사상가의 상호 비판 삼각형: 갑→을 A, 을→갑 B, 을→병 C, 병→을 D, 병→갑 E, 갑→병 F"""
    H = 250
    body = R(6, 4, W - 12, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    P1 = (190, 50); P2 = (90, 200); P3 = (290, 200)
    for (x, y), n, col, f in [(P1, a, BLU, '#eaf1fb'), (P2, b, RED, '#fdeeee'), (P3, c, GRN, '#e9f7ef')]:
        body += C(x, y, 32, f, col, 2) + T(x, y + 1, esc(n), 17, col, w='800')
    def arr(p, q, off, lab):
        import math
        dx, dy = q[0] - p[0], q[1] - p[1]; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d; nx, ny = -uy * off, ux * off
        x1, y1 = p[0] + ux * 38 + nx, p[1] + uy * 38 + ny; x2, y2 = q[0] - ux * 40 + nx, q[1] - uy * 40 + ny
        mx, my = (x1 + x2) / 2 + nx * 1.9, (y1 + y2) / 2 + ny * 1.9
        return L(x1, y1, x2, y2, INK, 1.8, 'k') + T(mx, my + 4, lab, 13.5, NAVY, w='800')
    body += arr(P1, P2, -7, 'A') + arr(P2, P1, -7, 'B') + arr(P2, P3, -7, 'D') + arr(P3, P2, -7, 'C')
    body += arr(P3, P1, -7, 'E') + arr(P1, P3, -7, 'F')
    body += R(350, 40, 156, 132, '#fff', '#8a9ab5', 1.2, 4) + T(428, 58, '〈범례〉', 12, INK)
    body += T(428, 80, '→ : 비판의 방향', 11.5, INK) + T(428, 100, 'A~F : 비판의 내용', 11.5, INK)
    body += T(428, 126, '예) ㉮ ─A→ ㉯', 11.5, INK) + T(428, 144, 'A는 ㉮가 ㉯에게 제기', 11, '#5a6b85') + T(428, 158, '할 수 있는 비판임.', 11, '#5a6b85')
    return svg(W, H, body)


# ── 표는 SVG 대신 HTML 표로(폰에서도 글씨가 작아지지 않게) ──
TBS = "border-collapse:collapse;width:100%;margin:6px 0;font-size:16px;line-height:1.5;background:#fff;table-layout:auto;word-break:keep-all"
TDS = "border:1px solid #9aa8c0;padding:7px 8px;vertical-align:middle;color:#24324a"


def qtable(rows, cols, marks=None, W=560, fs=None, head='질문'):
    """질문표(HTML): rows=질문 목록, cols=['갑','을'], marks[i][j]."""
    h = f"<table class='etb' style='{TBS}'><tr><th style='{TDS};background:#eef2fa;color:#2b3a67;font-weight:800;text-align:center'>{esc(head)}</th>"
    h += ''.join(f"<th style='{TDS};background:#eef2fa;color:#2b3a67;font-weight:800;text-align:center;width:3.6em;white-space:nowrap'>{esc(c)}</th>" for c in cols) + '</tr>'
    for i, r in enumerate(rows):
        h += f"<tr><td style='{TDS};text-align:left'>{esc(r)}</td>"
        for j in range(len(cols)):
            m = marks[i][j] if marks else ''
            col = RED if m in ('예', '○') else INK
            h += f"<td style='{TDS};text-align:center;font-weight:700;color:{col};white-space:nowrap'>{esc(m)}</td>"
        h += '</tr>'
    return h + '</table>'


def compare(cols, rows, W=520, fs=None, title=None):
    """비교표(HTML): cols=['구분','A','B'], rows=[[...],...]."""
    cl = ['#2b3a67', '#2f6fd1', '#d64545', '#2e9d5b', '#b07be0']
    h = f"<div style='text-align:center;font-weight:800;color:#2b3a67;font-size:16px;margin:4px 0'>{esc(title)}</div>" if title else ''
    h += f"<table class='etb' style='{TBS}'><tr>"
    for j, c in enumerate(cols):
        bg = cl[j % 5] if j else '#eef2fa'; fc = '#fff' if j else '#2b3a67'
        h += f"<th style='{TDS};background:{bg};color:{fc};font-weight:800;text-align:center'>{esc(c)}</th>"
    h += '</tr>'
    for r in rows:
        h += '<tr>' + ''.join(f"<td style='{TDS};text-align:center;font-weight:800;color:#2b3a67;background:#f7f9fc;white-space:nowrap'>{esc(c)}</td>" if j == 0 else f"<td style='{TDS};text-align:left'>{esc(c)}</td>" for j, c in enumerate(r)) + '</tr>'
    return h + '</table>'
