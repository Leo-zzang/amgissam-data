# 중2 과학(22개정) 6~8단원 문제용 SVG 그림 모음
# 모든 함수는 '<svg ...>...</svg>' 문자열을 돌려준다. 문제 box에 fig(...)로 넣는다.
import math

INK = '#24324a'; RED = '#d64545'; BLU = '#2f6fd1'; GRY = '#8a94a6'; GOLD = '#F5A623'; GRN = '#2e9d5b'
FONT = "font-family='Pretendard,Noto Sans KR,Malgun Gothic,sans-serif'"


def svg(w, h, body, maxw=None):
    mw = maxw or w
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' style='width:100%;max-width:{mw}px;height:auto;display:block;margin:6px auto' {FONT}>"
            f"<defs><marker id='ah' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0L10,5L0,10z' fill='{INK}'/></marker>"
            f"<marker id='ahr' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0L10,5L0,10z' fill='{RED}'/></marker>"
            f"<marker id='ahb' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0L10,5L0,10z' fill='{BLU}'/></marker></defs>"
            + body + '</svg>')


def T(x, y, s, size=14, c=INK, a='middle', w='600'):
    return f"<text x='{x}' y='{y}' font-size='{size}' fill='{c}' text-anchor='{a}' font-weight='{w}' dominant-baseline='middle'>{s}</text>"


def L(x1, y1, x2, y2, c=INK, sw=2.2, arrow='', dash=''):
    m = {'': '', 'k': " marker-end='url(#ah)'", 'r': " marker-end='url(#ahr)'", 'b': " marker-end='url(#ahb)'"}[arrow]
    d = f" stroke-dasharray='{dash}'" if dash else ''
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{c}' stroke-width='{sw}' stroke-linecap='round'{d}{m}/>"


def C(x, y, r, fill='none', c=INK, sw=2):
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{fill}' stroke='{c}' stroke-width='{sw}'/>"


def R(x, y, w, h, fill='none', c=INK, sw=2, rx=4):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' stroke='{c}' stroke-width='{sw}'/>"


def P(d, c=INK, sw=2.2, fill='none', arrow=''):
    m = {'': '', 'k': " marker-end='url(#ah)'", 'r': " marker-end='url(#ahr)'", 'b': " marker-end='url(#ahb)'"}[arrow]
    return f"<path d='{d}' stroke='{c}' stroke-width='{sw}' fill='{fill}' stroke-linejoin='round' stroke-linecap='round'{m}/>"


def plus(x, y, r=8, c=RED):
    return C(x, y, r, '#fff', c, 1.6) + L(x - r * .55, y, x + r * .55, y, c, 1.8) + L(x, y - r * .55, x, y + r * .55, c, 1.8)


def minus(x, y, r=8, c=BLU):
    return C(x, y, r, '#fff', c, 1.6) + L(x - r * .55, y, x + r * .55, y, c, 1.8)


# ───────── 7단원 ─────────
def atom():
    b = C(150, 95, 70, 'none', GRY, 1.4) + C(150, 95, 22, '#fde3e3', RED, 2) + T(150, 95, 'A', 15, RED)
    for a in (20, 140, 260):
        x = 150 + 70 * math.cos(math.radians(a)); y = 95 + 70 * math.sin(math.radians(a))
        b += minus(x, y, 9)
    b += T(232, 40, 'B', 15, BLU)
    return svg(300, 190, b, 260)


def friction(left='털가죽', right='고무풍선', lq='+', rq='-'):
    b = R(30, 40, 110, 70, '#f3efe6') + T(85, 125, left, 13) + R(170, 40, 110, 70, '#e8f0fb') + T(225, 125, right, 13)
    for i in range(3):
        b += (plus if lq == '+' else minus)(55 + 30 * i, 75) + (plus if rq == '+' else minus)(195 + 30 * i, 75)
    return svg(310, 145, b, 280)


def electroscope(rod='-', leaf='open', plate='+', leafq='-', label=True):
    """검전기: rod=대전체 전하('-','+',None), plate/leafq=금속판·금속박에 그릴 전하"""
    b = ''
    b += P('M90,190 L90,120 Q90,100 110,100 L190,100 Q210,100 210,120 L210,190 Z', GRY, 1.6, '#f5f8fc')  # 유리병
    b += R(120, 52, 60, 10, '#d8dee8', INK, 1.8, 2)  # 금속판
    b += L(150, 62, 150, 140, INK, 3)
    if leaf == 'open':
        b += L(150, 140, 128, 178, INK, 2.6) + L(150, 140, 172, 178, INK, 2.6)
    else:
        b += L(150, 140, 146, 182, INK, 2.6) + L(150, 140, 154, 182, INK, 2.6)
    if plate:
        f = plus if plate == '+' else minus
        b += f(132, 42, 7) + f(150, 42, 7) + f(168, 42, 7)
    if leafq:
        f = plus if leafq == '+' else minus
        if leaf == 'open':
            b += f(126, 160, 7) + f(174, 160, 7)
        else:
            b += f(136, 165, 7) + f(164, 165, 7)
    if rod:
        b += R(115, 4, 70, 18, '#fff3d6', INK, 1.6, 6)
        f = plus if rod == '+' else minus
        b += f(135, 13, 6) + f(150, 13, 6) + f(165, 13, 6) + T(225, 13, '대전체', 12, INK, 'start')
    if label:
        b += T(222, 57, '금속판', 12, INK, 'start') + T(222, 168, '금속박', 12, INK, 'start')
    return svg(300, 200, b, 260)


def spheres(rod='-'):
    b = C(120, 90, 38, '#eef2f7') + C(196, 90, 38, '#eef2f7') + T(120, 145, 'A', 15) + T(196, 145, 'B', 15)
    b += R(10, 80, 50, 20, '#fff3d6', INK, 1.6, 6) + (minus if rod == '-' else plus)(35, 90, 7) + T(35, 115, '대전체', 12)
    b += L(120, 128, 120, 165, GRY, 3) + L(196, 128, 196, 165, GRY, 3) + T(158, 176, '절연 손잡이', 11, GRY)
    return svg(260, 190, b, 260)


def battery(x, y, vert=False, lab=''):
    if not vert:
        return L(x - 6, y - 16, x - 6, y + 16, INK, 2.4) + L(x + 6, y - 9, x + 6, y + 9, INK, 4) + (T(x, y + 30, lab, 13) if lab else '')
    return L(x - 16, y - 6, x + 16, y - 6, INK, 2.4) + L(x - 9, y + 6, x + 9, y + 6, INK, 4) + (T(x + 32, y, lab, 13) if lab else '')


def res(x, y, lab='', vert=False, w=50):
    if not vert:
        return R(x - w / 2, y - 10, w, 20, '#fff', INK, 2, 2) + (T(x, y - 22, lab, 13) if lab else '')
    return R(x - 10, y - w / 2, 20, w, '#fff', INK, 2, 2) + (T(x + 18, y, lab, 13, INK, 'start') if lab else '')


def series(r1='3 Ω', r2='6 Ω', V='18 V'):
    b = P('M40,40 L320,40 L320,150 L40,150 Z', INK, 2.2)
    b += R(70, 30, 60, 20, '#fff', '#fff', 0) + res(100, 40, r1) + R(230, 30, 60, 20, '#fff', '#fff', 0) + res(260, 40, r2)
    b += R(165, 138, 30, 24, '#fff', '#fff', 0) + battery(180, 150, False, V)
    return svg(360, 190, b, 330)


def parallel(rs=('1 Ω', '2 Ω', '3 Ω'), V='6 V'):
    n = len(rs); top = 30; gap = 48; h = top + gap * (n - 1)
    b = L(60, top, 60, h + 60) + L(300, top, 300, h + 60) + L(60, h + 60, 165, h + 60) + L(195, h + 60, 300, h + 60)
    for i, r in enumerate(rs):
        y = top + gap * i
        b += L(60, y, 300, y) + R(150, y - 12, 60, 24, '#fff', '#fff', 0) + res(180, y, '', False) + R(214, y - 9, 44, 18, '#fff', '#fff', 0) + T(236, y, r, 13)
    b += battery(180, h + 60, False, V)
    return svg(360, h + 100, b, 330)


def vi_graph(lines=(('A', 6, 0.3), ('B', 6, 0.6)), vmax=6, imax=0.6, ilab='전류(A)', vlab='전압(V)'):
    x0, y0, W, H = 55, 175, 230, 150
    b = L(x0, y0, x0 + W + 10, y0, INK, 2, 'k') + L(x0, y0, x0, y0 - H - 12, INK, 2, 'k')
    b += T(x0 + W + 12, y0 + 18, vlab, 12, INK, 'end') + T(x0 - 6, y0 - H - 20, ilab, 12, INK, 'start')
    for k in range(1, 4):
        gx = x0 + W * k / 3; gy = y0 - H * k / 3
        b += L(gx, y0, gx, y0 - H, '#dde3ec', 1, dash='3 3') + L(x0, gy, x0 + W, gy, '#dde3ec', 1, dash='3 3')
        b += T(gx, y0 + 14, f'{vmax * k / 3:g}', 11) + T(x0 - 8, gy, f'{imax * k / 3:g}', 11, INK, 'end')
    b += T(x0 - 8, y0 + 10, '0', 11, INK, 'end')
    cols = [RED, BLU, GRN]
    for j, (n, v, i) in enumerate(lines):
        x = x0 + W * v / vmax; y = y0 - H * i / imax
        b += L(x0, y0, x, y, cols[j % 3], 2.6) + T(x + 8, y - 4, n, 13, cols[j % 3], 'start')
    return svg(320, 200, b, 300)


def compass(x, y, ang, r=14):
    """ang: N극이 가리키는 방향(도, 0=오른쪽(동), 90=위(북))"""
    a = math.radians(ang); dx, dy = math.cos(a) * r * .8, -math.sin(a) * r * .8
    return (C(x, y, r, '#fff', GRY, 1.4) + f"<polygon points='{x + dx},{y + dy} {x - dy * .25},{y + dx * .25} {x + dy * .25},{y - dx * .25}' fill='{RED}'/>"
            + f"<polygon points='{x - dx},{y - dy} {x - dy * .25},{y + dx * .25} {x + dy * .25},{y - dx * .25}' fill='{GRY}'/>")


def bar_magnet(field=True, pts=()):
    b = R(110, 80, 70, 30, '#e05a5a', INK, 1.6, 2) + R(180, 80, 70, 30, '#5a86e0', INK, 1.6, 2) + T(145, 95, 'N', 15, '#fff') + T(215, 95, 'S', 15, '#fff')
    if field:
        for k, (dy) in enumerate((28, 52, 80)):
            b += P(f'M110,{95 - 8} C{60},{95 - dy - 30} {300},{95 - dy - 30} 250,{95 - 8}', GRY, 1.4)
            b += P(f'M110,{95 + 8} C{60},{95 + dy + 30} {300},{95 + dy + 30} 250,{95 + 8}', GRY, 1.4)
        b += L(60, 95, 105, 95, GRY, 1.4, 'k') + L(255, 95, 300, 95, GRY, 1.4)
    for (x, y, lab) in pts:
        b += C(x, y, 4, INK, INK, 1) + T(x, y - 13, lab, 13)
    return svg(360, 190, b, 330)


def wire_compass(cur='up'):
    """책상 위 직선 도선(위에서 본 모습)과 주변 나침반 4개 A~D"""
    b = L(180, 180, 180, 20, INK, 3) + L(165, 120 if cur == 'up' else 80, 165, 80 if cur == 'up' else 120, RED, 2.4, 'r') + T(150, 100, 'I', 14, RED)
    b += T(180, 196, '도선(위에서 본 모습)', 11, GRY)
    for (x, y, l) in ((100, 100, 'A'), (260, 100, 'B')):
        b += C(x, y, 14, '#fff', GRY, 1.4) + T(x, y - 26, l, 13)
    return svg(360, 205, b, 300)


def wire_end(cur='out'):
    """종이면에 수직인 도선 단면과 동심원 자기장"""
    b = C(150, 100, 70, 'none', GRY, 1.2, ) + C(150, 100, 42, 'none', GRY, 1.2)
    b += C(150, 100, 12, '#fff', INK, 2) + (C(150, 100, 3.5, INK, INK, 1) if cur == 'out' else L(142, 92, 158, 108, INK, 2) + L(158, 92, 142, 108, INK, 2))
    for (x, y, l) in ((150, 30, 'A'), (220, 100, 'B'), (150, 170, 'C'), (80, 100, 'D')):
        b += C(x, y, 4, INK, INK, 1) + T(x + (14 if x >= 150 else -14), y - 10, l, 13)
    b += T(150, 192, '● : 종이면에서 나오는 전류  ⊗ : 들어가는 전류', 11, GRY)
    return svg(300, 200, b, 260)


def coil(cur='up_front', labels=('A', 'B'), bat=True):
    """수평 코일(왼→오), 앞쪽 도선의 전류 방향 화살표. cur='up_front'면 앞면 도선에서 전류가 아래→위"""
    b = ''
    for i in range(6):
        x = 110 + i * 22
        b += P(f'M{x},60 C{x - 14},70 {x - 14},120 {x},130', GRY, 2)  # 뒤쪽
        b += P(f'M{x},130 C{x + 14},120 {x + 14},70 {x + 22},60', INK, 2.6)  # 앞쪽
    up = cur == 'up_front'
    b += L(150, 112 if up else 78, 156, 78 if up else 112, RED, 2.6, 'r')
    b += L(110, 60, 110, 30, INK, 2) + L(242, 60, 242, 30, INK, 2)
    if bat:
        b += L(110, 30, 165, 30) + L(187, 30, 242, 30) + battery(176, 30, False, '')
        b += T(160, 16, '(+)' if up else '(−)', 11, INK) + T(193, 16, '(−)' if up else '(+)', 11, INK)
    b += compass(60, 95, 0) .replace(RED, '#fff').replace(GRY, GRY) if False else ''
    b += C(60, 95, 14, '#fff', GRY, 1.4) + T(60, 122, labels[0], 13) + C(292, 95, 14, '#fff', GRY, 1.4) + T(292, 122, labels[1], 13)
    b += T(176, 150, '서 ← → 동', 11, GRY)
    return svg(350, 165, b, 320)


def swing(npos='top', cur='front_left'):
    """말굽자석 사이 도선 그네(앞에서 본 모습). npos: N극이 위('top')/아래. cur: 그네 아래 도선 전류 방향"""
    b = R(90, 20, 180, 26, '#e05a5a' if npos == 'top' else '#5a86e0', INK, 1.6, 3) + T(180, 33, 'N' if npos == 'top' else 'S', 15, '#fff')
    b += R(90, 150, 180, 26, '#5a86e0' if npos == 'top' else '#e05a5a', INK, 1.6, 3) + T(180, 163, 'S' if npos == 'top' else 'N', 15, '#fff')
    b += L(120, 8, 120, 98, INK, 2) + L(240, 8, 240, 98, INK, 2) + L(120, 98, 240, 98, INK, 3.4)
    left = cur == 'front_left'
    b += L(205 if left else 155, 112, 155 if left else 205, 112, RED, 2.6, 'r') + T(180, 126, '전류', 11, RED)
    b += T(305, 60, '위', 12, GRY) + L(305, 70, 305, 130, GRY, 1.2) + T(305, 140, '아래', 12, GRY)
    b += T(40, 98, '왼쪽', 12, GRY) + T(320, 98, '오른쪽', 12, GRY)
    return svg(350, 190, b, 320)


def motor(cur='ABCD'):
    b = R(20, 50, 60, 100, '#e05a5a', INK, 1.6, 3) + T(50, 100, 'N', 18, '#fff') + R(300, 50, 60, 100, '#5a86e0', INK, 1.6, 3) + T(330, 100, 'S', 18, '#fff')
    b += P('M130,60 L250,60 L250,140 L130,140', INK, 3) + L(130, 140, 130, 60, INK, 3)
    b += T(118, 52, 'A', 13) + T(262, 52, 'B', 13) + T(262, 150, 'C', 13) + T(118, 150, 'D', 13)
    if cur == 'ABCD':
        b += L(165, 48, 215, 48, RED, 2.4, 'r') + L(262, 85, 262, 115, RED, 2.4, 'r') + L(215, 152, 165, 152, RED, 2.4, 'r')
    b += L(170, 180, 210, 180, GRY, 1.4) + T(190, 192, '정류자·브러시', 10, GRY)
    for y in (70, 100, 130):
        b += L(84, y, 296, y, '#c9d2df', 1, 'k', '4 4')
    return svg(380, 200, b, 340)


# ───────── 8단원 ─────────
def parallax(p='0.1″', star='S', two=True):
    b = P('M60,170 A120,30 0 0 0 300,170 A120,30 0 0 0 60,170', GRY, 1.4) + C(180, 170, 13, '#ffd34d', '#e0a800', 1.6) + T(180, 196, '태양', 12)
    b += C(60, 170, 7, '#5aa0e0', INK, 1.4) + T(40, 190, '지구(1월)', 11) + C(300, 170, 7, '#5aa0e0', INK, 1.4) + T(322, 190, '지구(7월)', 11)
    b += f"<polygon points='180,40 176,48 168,48 174,54 172,62 180,57 188,62 186,54 192,48 184,48' fill='{GOLD}'/>" + T(200, 45, star, 14, INK, 'start')
    b += L(60, 170, 180, 50, INK, 1.6, '', '5 4') + L(300, 170, 180, 50, INK, 1.6, '', '5 4') + L(180, 50, 180, 170, GRY, 1, '', '2 4')
    b += P('M168,78 A30,30 0 0 0 192,78', RED, 2) + T(180, 92, '', 1)
    b += T(222, 92, f'연주 시차 {p}', 12, RED, 'start') if p else ''
    b += T(180, 220, '1 AU', 11, GRY)
    return svg(360, 228, b, 320)


def galaxy_side(pts=(('A', 180, 70), ('B', 180, 100), ('C', 250, 100), ('D', 330, 100), ('E', 120, 140))):
    b = f"<ellipse cx='180' cy='100' rx='160' ry='14' fill='#eef1fb' stroke='{GRY}'/><ellipse cx='180' cy='100' rx='42' ry='26' fill='#fff1c9' stroke='#d6b25e'/>"
    for x, y in ((80, 40), (300, 50), (60, 160), (290, 165), (180, 25), (200, 175)):
        b += C(x, y, 4, '#f7c1c1', '#c0392b', 1)
    for (l, x, y) in pts:
        b += C(x, y, 4, INK, INK, 1) + T(x, y - 13, l, 13)
    b += T(180, 192, '● 붉은 점: 구상 성단', 11, GRY)
    return svg(360, 200, b, 330)


def galaxy_top(sun=True):
    b = ''
    for k in (0, 180):
        pts = []
        for i in range(60):
            t = i / 59 * 3.2
            r = 30 + 40 * t; a = math.radians(k) + t
            pts.append(f'{180 + r * math.cos(a):.1f},{110 + r * math.sin(a) * .85:.1f}')
        b += P('M' + ' L'.join(pts), '#9fb3d9', 10)
    b += f"<rect x='140' y='100' width='80' height='20' rx='10' fill='#fff1c9' stroke='#d6b25e'/>"
    if sun:
        b += C(250, 160, 5, '#ffd34d', '#c99100', 1.4) + T(270, 165, '태양계', 12, INK, 'start')
    return svg(360, 220, b, 300)


def expand():
    b = ''
    for i, (r, lab) in enumerate(((38, '처음'), (62, '나중'))):
        cx = 90 + i * 170
        b += C(cx, 90, r, '#eef4ff', GRY, 1.4) + T(cx, 170, lab, 12)
        for a in (30, 150, 260):
            x = cx + r * .6 * math.cos(math.radians(a)); y = 90 + r * .6 * math.sin(math.radians(a))
            b += f"<ellipse cx='{x:.1f}' cy='{y:.1f}' rx='6' ry='3' fill='{GOLD}'/>"
    b += L(140, 90, 180, 90, INK, 2, 'k')
    return svg(340, 185, b, 300)


# ───────── 6단원 ─────────
def heart():
    b = R(80, 30, 90, 70, '#f1f3f7') + T(125, 65, 'A', 16) + R(180, 30, 90, 70, '#f1f3f7') + T(225, 65, 'B', 16)
    b += R(80, 110, 90, 90, '#e6eaf1') + T(125, 155, 'C', 16) + R(180, 110, 90, 90, '#e6eaf1', INK, 3.2) + T(225, 155, 'D', 16)
    b += L(125, 100, 125, 110, '#fff', 5) + L(225, 100, 225, 110, '#fff', 5)
    b += T(60, 65, '몸의 오른쪽', 11, GRY, 'end') + T(290, 65, '몸의 왼쪽', 11, GRY, 'start')
    return svg(350, 232, b, 320)


def circulation():
    b = R(120, 10, 110, 34, '#eef4ff') + T(175, 27, '폐(허파)', 13)
    b += R(120, 196, 110, 34, '#f6efe3') + T(175, 213, '온몸', 13)
    b += R(130, 80, 40, 36, '#f1f3f7') + T(150, 98, 'A', 13) + R(180, 80, 40, 36, '#f1f3f7') + T(200, 98, 'B', 13)
    b += R(130, 120, 40, 44, '#e6eaf1') + T(150, 142, 'C', 13) + R(180, 120, 40, 44, '#e6eaf1') + T(200, 142, 'D', 13)
    b += P('M150,120 C95,110 95,40 125,40', INK, 2.2, 'none', 'k') + T(82, 75, '(가)', 12)
    b += P('M225,40 C258,40 258,80 220,92', INK, 2.2, 'none', 'k') + T(270, 60, '(나)', 12)
    b += P('M220,150 C275,160 275,210 232,212', INK, 2.2, 'none', 'k') + T(286, 185, '(다)', 12)
    b += P('M120,212 C70,212 70,98 128,96', INK, 2.2, 'none', 'k') + T(60, 160, '(라)', 12)
    return svg(350, 240, b, 320)


def nephron():
    b = C(80, 70, 26, '#fde3e3', RED, 2) + T(80, 70, 'A', 14, RED)  # 토리
    b += P('M48,70 A32,32 0 1 1 112,70', INK, 2.4) + T(48, 32, 'B', 14)
    b += P('M112,70 C150,70 150,130 190,130 C230,130 230,70 270,70 L270,170', INK, 4) + T(205, 112, 'C', 14)
    b += P('M20,120 L58,88', RED, 2.4, 'none', 'r') + T(12, 135, '콩팥동맥 쪽', 10, RED, 'start')
    b += P('M120,150 C160,175 230,175 300,150', BLU, 2) + T(250, 186, 'D(모세혈관)', 12, BLU)
    b += T(300, 160, 'E', 14) + L(270, 170, 290, 175, GRY, 1)
    return svg(340, 200, b, 320)


def belljar():
    b = P('M90,30 L90,150 Q90,165 105,165 L215,165 Q230,165 230,150 L230,30', INK, 2) + L(90, 30, 230, 30, INK, 2)
    b += L(160, 10, 160, 70, INK, 3) + L(160, 70, 135, 95, INK, 3) + L(160, 70, 185, 95, INK, 3)
    b += C(130, 108, 16, '#fbd3d3', RED, 1.6) + C(190, 108, 16, '#fbd3d3', RED, 1.6)
    b += P('M90,165 Q160,190 230,165', INK, 2.4) + L(160, 182, 160, 205, INK, 2) + T(176, 205, '고무 막을 잡아당김', 11, INK, 'start')
    b += T(40, 20, 'Y자관 A', 11, INK, 'start') + T(240, 108, '고무풍선 B', 11, INK, 'start') + T(240, 60, '병 속 C', 11, INK, 'start') + T(240, 178, '고무 막 D', 11, INK, 'start')
    return svg(340, 215, b, 320)


def digestive():
    b = ''
    b += P('M170,20 L170,70', INK, 6) + T(185, 40, '식도', 11, GRY, 'start')
    b += P('M170,70 C230,60 250,110 215,130 C190,140 175,120 165,110', INK, 2.4, '#fde3e3') + T(222, 100, 'D', 14)
    b += P('M70,80 C110,60 160,70 160,95 C150,120 100,125 70,110 Z', INK, 2.4, '#e7d1c1') + T(100, 96, 'A', 14)
    b += C(130, 125, 9, '#cfe8c0', INK, 2) + T(128, 146, 'B', 13)
    b += P('M150,145 L235,140', INK, 6) + T(250, 140, 'E', 14, INK, 'start')
    b += P('M80,165 L80,245 L260,245 L260,165 L80,165', INK, 6) + T(64, 205, 'C', 14)
    b += P('M110,180 C140,170 200,190 230,180 C200,200 130,195 110,210 C140,220 210,215 230,225', INK, 3) + T(168, 202, 'F', 14)
    return svg(320, 260, b, 280)


def _cur(x, y, kind, r=11):
    s = C(x, y, r, '#fff', INK, 2)
    if kind == 'out':
        s += C(x, y, 3.5, INK, INK, 1)
    else:
        s += L(x - r * .6, y - r * .6, x + r * .6, y + r * .6, INK, 2) + L(x + r * .6, y - r * .6, x - r * .6, y + r * .6, INK, 2)
    return s


def wire_in_field(Bdir='right', cur='out', arrows=True):
    """자석 두 극 사이 도선(단면). Bdir='right'면 왼쪽 N·오른쪽 S, 'down'이면 위 N·아래 S"""
    b = ''
    if Bdir in ('right', 'left'):
        nl = Bdir == 'right'
        b += R(20, 60, 50, 80, '#e05a5a' if nl else '#5a86e0', INK, 1.6, 3) + T(45, 100, 'N' if nl else 'S', 17, '#fff')
        b += R(250, 60, 50, 80, '#5a86e0' if nl else '#e05a5a', INK, 1.6, 3) + T(275, 100, 'S' if nl else 'N', 17, '#fff')
        for y in (75, 100, 125):
            b += L(76, y, 244, y, '#c9d2df', 1, '', '4 4')
    else:
        nt = Bdir == 'down'
        b += R(110, 8, 100, 40, '#e05a5a' if nt else '#5a86e0', INK, 1.6, 3) + T(160, 28, 'N' if nt else 'S', 17, '#fff')
        b += R(110, 152, 100, 40, '#5a86e0' if nt else '#e05a5a', INK, 1.6, 3) + T(160, 172, 'S' if nt else 'N', 17, '#fff')
        for x in (135, 160, 185):
            b += L(x, 54, x, 146, '#c9d2df', 1, '', '4 4')
    b += _cur(160, 100, cur)
    if arrows:
        b += L(160, 82, 160, 62, GRY, 1.6, 'k') + T(160, 52 if Bdir in ('right', 'left') else 66, '', 1)
        b += T(172, 66, 'A', 12, INK, 'start') + L(178, 100, 205, 100, GRY, 1.6, 'k') + T(212, 88, 'B', 12, INK, 'start')
        b += L(160, 118, 160, 138, GRY, 1.6, 'k') + T(172, 136, 'C', 12, INK, 'start') + L(142, 100, 115, 100, GRY, 1.6, 'k') + T(108, 88, 'D', 12, INK, 'end')
    b += T(160, 205, '● 종이면에서 나오는 전류  ⊗ 들어가는 전류', 11, GRY)
    return svg(320, 215, b, 300)


def motor_end(left='in'):
    """전동기 코일을 회전축 방향에서 본 단면: 왼쪽 N, 오른쪽 S, 코일 두 변 A(왼쪽)·B(오른쪽)"""
    b = R(10, 50, 50, 100, '#e05a5a', INK, 1.6, 3) + T(35, 100, 'N', 17, '#fff') + R(280, 50, 50, 100, '#5a86e0', INK, 1.6, 3) + T(305, 100, 'S', 17, '#fff')
    b += C(170, 100, 70, 'none', GRY, 1.2).replace("stroke-width='1.2'", "stroke-width='1.2' stroke-dasharray='4 4'")
    b += L(100, 100, 240, 100, INK, 3) + C(170, 100, 4, INK, INK, 1) + T(170, 118, '회전축', 10, GRY)
    b += _cur(100, 100, left) + _cur(240, 100, 'out' if left == 'in' else 'in')
    b += T(100, 78, 'A', 13) + T(240, 78, 'B', 13)
    b += T(170, 195, '● 나오는 전류  ⊗ 들어가는 전류 (코일을 축 방향에서 본 모습)', 10, GRY)
    return svg(340, 205, b, 320)
