# 문제용 그림 2차(교과서·기출 자료 구도 참고, 새로 그림). attach.py가 문항 번호에 붙인다.
import math
from scifig import (svg, T, L, C, R, P, plus, minus, INK, RED, BLU, GRY, GOLD, GRN, battery, res, compass,
                    electroscope, series, parallel, digestive, heart, circulation, nephron, belljar, parallax,
                    galaxy_side, expand, coil, motor_end)

PINK = '#fde3e3'; SKY = '#e8f0fb'; CREAM = '#fff6dc'


def fig(s):
    return '<div class="fig">' + s + '</div>'


# ───────── 6단원 ─────────
def tubes(items, temp='35 ℃'):
    n = len(items); W = 70 * n + 40
    b = R(10, 70, W - 20, 70, '#e3f1fb', BLU, 1.2, 6) + T(W - 16, 80, temp + ' 물', 11, BLU, 'end')
    for i, (lab, txt) in enumerate(items):
        x = 40 + i * 70
        b += P(f'M{x-12},20 L{x-12},110 A12,12 0 0 0 {x+12},110 L{x+12},20', INK, 2, '#ffffff') + P(f'M{x-12},70 L{x-12},110 A12,12 0 0 0 {x+12},110 L{x+12},70 Z', 'none', 0, '#f6f0c8')
        b += T(x, 10, lab, 14)
        for k, t in enumerate(txt.split('/')):
            b += T(x, 156 + k * 15, t, 10.5)
    return svg(W, 160 + 15 * max(len(t.split('/')) for _, t in items), b, min(W, 380))


def enzyme_abc():
    rows = [('(가)', '녹말', 'A (입)', '엿당', '포도당'), ('(나)', '단백질', 'B (위)', '중간 산물', '아미노산'), ('(다)', '지방', 'C (작은창자)', '', '지방산 + 모노글리세리드')]
    b = ''
    for i, (g, a, e, m, z) in enumerate(rows):
        y = 14 + i * 50
        b += T(18, y + 14, g, 12) + R(40, y, 60, 28, CREAM, INK, 1.2, 6) + T(70, y + 15, a, 12)
        if m:
            b += L(102, y + 14, 178, y + 14, INK, 1.6, 'k') + T(140, y + 2, e, 11, RED) + R(180, y, 70, 28, SKY, INK, 1.2, 6) + T(215, y + 15, m, 11)
            b += L(252, y + 14, 300, y + 14, INK, 1.6, 'k') + R(302, y, 70, 28, '#eaf6ee', INK, 1.2, 6) + T(337, y + 15, z, 11)
        else:
            b += L(102, y + 14, 220, y + 14, INK, 1.6, 'k') + T(160, y + 2, e, 11, RED) + R(222, y, 150, 28, '#eaf6ee', INK, 1.2, 6) + T(297, y + 15, z, 11)
    return svg(380, 160, b, 380)


def villus_ab():
    b = P('M60,200 L60,70 C60,30 140,30 140,70 L140,200', INK, 2.2, '#fbe9df')
    for y in range(70, 200, 22):
        b += P(f'M70,{y} C85,{y+10} 115,{y-6} 130,{y+8}', RED, 1.4)
    b += P('M78,195 L78,72 C80,52 120,52 122,72 L122,195', RED, 1.6)
    b += P('M100,198 L100,62', '#d6b25e', 4)
    b += L(100, 120, 170, 100, GRY, 1) + T(178, 100, 'A', 14, INK, 'start')
    b += L(124, 160, 170, 160, GRY, 1) + T(178, 160, 'B', 14, INK, 'start')
    return svg(220, 210, b, 200)


def vessels_abc():
    b = ''
    for i, (ro, ri, valve, l) in enumerate(((34, 18, False, 'A'), (14, 11, False, 'B'), (34, 25, True, 'C'))):
        cx = 70 + i * 130
        b += C(cx, 55, ro, '#f6d4d4', INK, 1.6) + C(cx, 55, ri, '#fff', INK, 1.2)
        if valve:
            b += P(f'M{cx-20},43 L{cx},61 L{cx+20},43', INK, 1.6)
        b += T(cx, 108, l, 15)
    return svg(400, 120, b, 360)


def bp_graph():
    b = L(50, 150, 360, 150, INK, 1.6) + L(50, 150, 50, 20, INK, 1.6)
    data = (('A', 110, 90), ('B', 55, 20), ('C', 20, 55))
    for i, (l, p, v) in enumerate(data):
        x = 80 + i * 100
        b += R(x, 150 - p, 26, p, '#e8a0a0', INK, 1, 0) + R(x + 30, 150 - v, 26, v, '#9fb8e6', INK, 1, 0) + T(x + 28, 166, l, 14)
    b += R(260, 14, 12, 10, '#e8a0a0', INK, 1, 0) + T(276, 19, '혈압', 11, INK, 'start') + R(310, 14, 12, 10, '#9fb8e6', INK, 1, 0) + T(326, 19, '혈류 속도', 11, INK, 'start')
    return svg(380, 176, b, 360)


def cells():
    b = R(10, 10, 300, 150, '#fdf2f2', GRY, 1, 75)
    for x, y in ((60, 50), (100, 110), (150, 45), (210, 120), (250, 60), (170, 95), (80, 80)):
        b += f"<ellipse cx='{x}' cy='{y}' rx='16' ry='16' fill='#f08a8a' stroke='#b94a4a'/><ellipse cx='{x}' cy='{y}' rx='7' ry='7' fill='#f6b3b3'/>"
    b += C(130, 75, 22, '#efe6f7', '#7d5ba6', 1.4) + P('M120,70 C126,60 136,66 132,76 C140,84 126,90 122,82', '#6a3fa0', 3)
    for x, y in ((225, 90), (232, 96), (200, 60)):
        b += C(x, y, 3.5, '#c9a0dc', '#8e5bb0', 1)
    b += L(80, 80, 30, 150, GRY, 1) + T(26, 160, 'A', 13) + L(146, 92, 150, 165, GRY, 1) + T(150, 175, 'B', 13) + L(232, 96, 290, 150, GRY, 1) + T(294, 158, 'C', 13)
    return svg(320, 182, b, 300)


def resp_abc():
    b = P('M150,20 C130,20 125,40 140,48', INK, 2) + L(138, 30, 100, 24, GRY, 1) + T(92, 24, 'A', 13, INK, 'end')
    b += P('M160,48 L160,110', INK, 7) + L(166, 80, 210, 70, GRY, 1) + T(216, 70, 'B', 13, INK, 'start')
    b += P('M160,110 L120,140 M160,110 L200,140', INK, 5) + L(198, 138, 240, 120, GRY, 1) + T(246, 120, 'C', 13, INK, 'start')
    b += P('M118,135 C60,120 50,200 70,240 C90,260 130,250 135,220 Z', INK, 2, '#f7d6d6') + T(90, 200, 'D', 14)
    b += P('M202,135 C260,120 270,200 250,240 C230,260 190,250 185,220 Z', INK, 2, '#f7d6d6')
    b += P('M50,262 C120,240 200,240 270,262', INK, 3) + T(285, 262, 'E', 14, INK, 'start')
    return svg(310, 275, b, 260)


def gas_gl(where='폐'):
    if where == '폐':
        b = C(90, 90, 55, '#eef4ff', INK, 1.6) + T(90, 90, '허파꽈리', 13) + P('M160,30 C180,60 180,120 160,150', RED, 10) + T(185, 168, '모세혈관', 11, GRY)
        b += L(132, 72, 168, 72, INK, 2, 'k') + T(150, 60, '㉠', 13) + L(168, 112, 132, 112, INK, 2, 'k') + T(150, 128, '㉡', 13)
        return svg(230, 180, b, 230)
    b = P('M60,30 C40,60 40,120 60,150', RED, 10) + T(50, 168, '모세혈관', 11, GRY) + C(140, 90, 45, '#f6efe3', INK, 1.6) + T(140, 90, '조직 세포', 12)
    b += L(56, 72, 92, 72, INK, 2, 'k') + T(74, 60, '㉠', 13) + L(92, 112, 56, 112, INK, 2, 'k') + T(74, 128, '㉡', 13)
    return svg(200, 180, b, 200)


def limewater():
    b = ''
    for i, (lab, src) in enumerate((('(가)', '공기 펌프로 공기를 넣음'), ('(나)', '숨을 내쉬어 불어 넣음'))):
        x = 80 + i * 180
        b += P(f'M{x-22},60 L{x-22},140 A22,22 0 0 0 {x+22},140 L{x+22},60', INK, 2, '#fff') + P(f'M{x-22},90 L{x-22},140 A22,22 0 0 0 {x+22},140 L{x+22},90 Z', 'none', 0, '#eef3f6')
        b += L(x, 20, x, 135, GRY, 2) + T(x, 12, lab, 13) + T(x, 180, src, 10.5) + T(x + 32, 110, '석회수', 10, GRY, 'start')
    return svg(360, 192, b, 340)


def lung_pressure():
    b = L(40, 90, 380, 90, INK, 1.4, 'k') + L(40, 160, 40, 20, INK, 1.4, 'k') + T(388, 98, '시간', 10, INK, 'end') + T(46, 16, '폐 속 압력 − 대기압', 10, INK, 'start')
    b += T(32, 90, '0', 10, INK, 'end')
    pts = ' L'.join(f'{40 + t:.1f},{90 + 40 * math.sin(t / 340 * 2 * math.pi):.1f}' for t in range(0, 341, 5))
    b += P('M' + pts, RED, 2.2)
    b += L(210, 30, 210, 150, GRY, 1, '', '4 3') + T(125, 150, 'Ⅰ', 14) + T(295, 30, 'Ⅱ', 14)
    return svg(400, 170, b, 380)


def urinary_abcd():
    b = P('M90,40 C50,40 50,120 90,120 C110,120 105,95 100,80 C105,65 110,40 90,40 Z', INK, 2, '#c98a7a') + T(40, 80, 'A', 14, INK, 'end')
    b += P('M230,40 C270,40 270,120 230,120 C210,120 215,95 220,80 C215,65 210,40 230,40 Z', INK, 2, '#c98a7a')
    b += P('M100,85 C120,140 140,170 150,190', '#d6b25e', 4) + P('M220,85 C200,140 180,170 170,190', '#d6b25e', 4) + L(124, 140, 84, 150, GRY, 1) + T(78, 150, 'B', 14, INK, 'end')
    b += P('M140,190 C130,240 190,240 180,190 Z', INK, 2, '#fff1c9') + L(186, 214, 220, 214, GRY, 1) + T(226, 214, 'C', 14, INK, 'start')
    b += P('M160,236 L160,262', '#d6b25e', 4) + L(162, 252, 200, 256, GRY, 1) + T(206, 256, 'D', 14, INK, 'start')
    return svg(300, 270, b, 240)


def organs_gana():
    b = R(150, 95, 120, 44, CREAM, INK, 1.4, 8) + T(210, 118, '조직 세포', 13)
    for (x, y, l) in ((10, 10, '(가)'), (300, 10, '(나)'), (10, 190, '(다)'), (300, 190, '(라)')):
        b += R(x, y, 110, 36, SKY, INK, 1.4, 8) + T(x + 55, y + 19, l, 13)
    b += L(120, 30, 160, 92, INK, 1.6, 'k') + L(300, 34, 262, 92, INK, 1.6, 'k') + L(262, 92, 300, 40, INK, 1.2, 'k')
    b += L(150, 140, 110, 188, INK, 1.6, 'k') + L(262, 140, 300, 192, INK, 1.6, 'k')
    return svg(420, 234, b, 380)


# ───────── 7단원 ─────────
def hanging(pairs=(('A', 'B', 'rep'), ('B', 'C', 'att'))):
    b = L(10, 12, 20 + 210 * len(pairs), 12, INK, 3)
    for i, (a, c, k) in enumerate(pairs):
        ox = 30 + i * 210
        if k == 'rep':
            b += L(ox + 70, 12, ox + 40, 110, GRY, 1.2) + L(ox + 110, 12, ox + 140, 110, GRY, 1.2)
            b += C(ox + 40, 120, 13, '#eef2f7', INK, 1.6) + C(ox + 140, 120, 13, '#eef2f7', INK, 1.6) + T(ox + 40, 150, a, 13) + T(ox + 140, 150, c, 13)
        else:
            b += L(ox + 60, 12, ox + 80, 110, GRY, 1.2) + L(ox + 120, 12, ox + 100, 110, GRY, 1.2)
            b += C(ox + 78, 120, 13, '#eef2f7', INK, 1.6) + C(ox + 104, 120, 13, '#eef2f7', INK, 1.6) + T(ox + 70, 150, a, 13) + T(ox + 112, 150, c, 13)
    return svg(30 + 210 * len(pairs), 160, b, min(30 + 210 * len(pairs), 460))


def es_steps():
    def es(ox, rod, finger, leaf, plate, lq, lab):
        b = P(f'M{ox+20},150 L{ox+20},95 Q{ox+20},80 {ox+35},80 L{ox+85},80 Q{ox+100},80 {ox+100},95 L{ox+100},150 Z', GRY, 1.2, '#f5f8fc')
        b += R(ox + 38, 42, 44, 8, '#d8dee8', INK, 1.4, 2) + L(ox + 60, 50, ox + 60, 112, INK, 2.4)
        b += (L(ox + 60, 112, ox + 46, 140, INK, 2) + L(ox + 60, 112, ox + 74, 140, INK, 2)) if leaf else (L(ox + 60, 112, ox + 57, 142, INK, 2) + L(ox + 60, 112, ox + 63, 142, INK, 2))
        if rod:
            b += R(ox + 40, 8, 40, 14, '#fff3d6', INK, 1.2, 5) + minus(ox + 50, 15, 5) + minus(ox + 70, 15, 5)
        if finger:
            b += P(f'M{ox+82},38 C{ox+100},34 {ox+112},30 {ox+120},20', '#d9a77c', 9)
        b += T(ox + 60, 166, lab, 11)
        return b
    b = es(0, True, False, True, '', '', '① 가까이') + es(118, True, True, False, '', '', '② 손가락 댐') + es(236, True, False, False, '', '', '③ 손가락 뗌') + es(354, False, False, None, '', '', '④ 대전체 치움')
    b += T(474 - 60, 100, '?', 26, RED)
    return svg(474, 176, b, 470)


def rod_pq():
    b = R(10, 50, 44, 24, '#fff3d6', INK, 1.4, 6) + minus(24, 62, 6) + minus(40, 62, 6) + T(32, 92, '(−)대전체', 10.5)
    b += R(80, 50, 240, 22, '#dfe4ec', INK, 1.6, 10) + T(200, 40, '금속 막대', 11)
    b += L(92, 72, 92, 100, GRY, 1) + R(84, 100, 16, 22, '#e9edf2', INK, 1.2, 2) + T(92, 136, 'P', 13)
    b += L(308, 72, 308, 100, GRY, 1) + R(300, 100, 16, 22, '#e9edf2', INK, 1.2, 2) + T(308, 136, 'Q', 13)
    return svg(340, 145, b, 320)


def water_bend():
    b = R(20, 10, 70, 20, '#cfd6e0', INK, 1.4, 4) + P('M55,30 C55,90 70,140 95,190', BLU, 4) + P('M55,30 L55,190', '#b8c6dc', 1.6, 'none') + T(40, 200, '처음 물줄기', 9.5, GRY)
    b += f"<ellipse cx='150' cy='120' rx='34' ry='42' fill='#f7b0b0' stroke='{INK}' stroke-width='1.6'/>" + L(150, 162, 152, 200, GRY, 1.2) + T(190, 70, '털가죽으로 문지른 고무풍선', 10.5, INK, 'start')
    return svg(330, 210, b, 300)


def water_analogy():
    b = T(90, 14, '(가)', 13) + T(290, 14, '(나)', 13)
    b += P('M20,40 L160,40 L160,140 L20,140 Z', INK, 2) + battery(90, 140) + C(160, 90, 12, '#fff6c2', INK, 1.6) + T(176, 90, '전구', 10, INK, 'start') + T(90, 165, '전지', 10)
    b += P('M50,40 L62,28 M62,40 L50,28', '#fff', 0) + L(40, 40, 60, 32, INK, 2) + T(50, 26, '스위치', 10)
    b += R(222, 30, 30, 110, '#e3f1fb', BLU, 1.2, 0) + R(330, 70, 30, 70, '#e3f1fb', BLU, 1.2, 0) + T(238, 22, '물의 높이', 9.5)
    b += P('M252,40 L330,80', BLU, 6) + C(300, 64, 14, 'none', INK, 1.6) + T(300, 92, '물레방아', 10)
    b += P('M330,135 L252,135', BLU, 6) + R(280, 128, 16, 14, '#ccc', INK, 1, 2) + T(288, 158, '펌프', 10) + R(265, 44, 10, 12, '#888', INK, 1, 1) + T(270, 30, '밸브', 9.5, INK, 'start')
    return svg(380, 175, b, 380)


def wire_atoms():
    b = R(30, 30, 320, 70, '#eef1f6', INK, 1.6, 30) + T(20, 65, 'A', 14, INK, 'end') + T(360, 65, 'B', 14, INK, 'start')
    for i in range(6):
        for j in range(2):
            b += C(65 + i * 50, 50 + j * 30, 9, '#c9cfd9', INK, 1)
    for i in range(6):
        x = 88 + i * 46; y = 65 + (8 if i % 2 else -8)
        b += C(x, y, 4, BLU, BLU, 1) + L(x + 6, y, x + 18, y, BLU, 1.4, 'b')
    b += T(190, 116, '● 원자  · 전자', 10, GRY)
    return svg(380, 124, b, 360)


def bulbs_sp():
    def bulb(x, y):
        return C(x, y, 11, '#fff6c2', INK, 1.6) + P(f'M{x-5},{y+3} L{x-2},{y-4} L{x+2},{y+3} L{x+5},{y-4}', INK, 1)
    b = T(90, 14, '(가)', 13) + T(290, 14, '(나)', 13)
    b += P('M20,40 L160,40 L160,130 L20,130 Z', INK, 2) + R(60, 30, 22, 20, '#fff', '#fff', 0) + bulb(70, 40) + R(100, 30, 22, 20, '#fff', '#fff', 0) + bulb(110, 40) + battery(90, 130)
    b += P('M220,30 L360,30 L360,130 L220,130 Z M220,80 L360,80', INK, 2) + R(279, 20, 22, 20, '#fff', '#fff', 0) + bulb(290, 30) + R(279, 70, 22, 20, '#fff', '#fff', 0) + bulb(290, 80) + battery(290, 130)
    return svg(380, 150, b, 380)


def bulbs_abc():
    def bulb(x, y, l):
        return R(x - 13, y - 13, 26, 26, '#fff', '#fff', 0) + C(x, y, 11, '#fff6c2', INK, 1.6) + T(x, y - 20, l, 12)
    b = P('M30,60 L330,60 L330,160 L30,160 Z', INK, 2) + P('M200,60 L200,20 L300,20 L300,60', INK, 2) + R(205, 55, 90, 10, '#fff', '#fff', 0) + L(200, 60, 200, 100) + L(300, 60, 300, 100) + P('M200,100 L300,100', INK, 2)
    b = P('M30,70 L150,70', INK, 2) + bulb(90, 70, 'A') + P('M150,40 L150,100 M150,40 L280,40 M150,100 L280,100 M280,40 L280,100 M280,70 L340,70 L340,150 L30,150 L30,70', INK, 2)
    b += bulb(215, 40, 'B') + bulb(215, 100, 'C') + R(170, 140, 40, 20, '#fff', '#fff', 0) + battery(190, 150)
    return svg(370, 170, b, 350)


def nichrome_sp(V='6 V'):
    b = T(90, 14, '(가)', 13) + T(290, 14, '(나)', 13)
    b += P('M20,40 L160,40 L160,130 L20,130 Z', INK, 2) + res(65, 40, '', False, 40) + res(118, 40, '', False, 40) + battery(90, 130, False, V)
    b += P('M220,30 L360,30 L360,130 L220,130 Z M220,80 L360,80', INK, 2) + res(290, 30, '', False, 44) + res(290, 80, '', False, 44) + battery(290, 130, False, V)
    return svg(380, 170, b, 380)


def bulb12():
    def bulb(x, y):
        return R(x - 13, y - 13, 26, 26, '#fff', '#fff', 0) + C(x, y, 11, '#fff6c2', INK, 1.6)
    b = T(90, 14, '(가)', 13) + T(290, 14, '(나)', 13)
    b += P('M30,40 L150,40 L150,130 L30,130 Z', INK, 2) + bulb(90, 40) + battery(90, 130)
    b += P('M230,40 L350,40 L350,130 L230,130 Z', INK, 2) + bulb(265, 40) + bulb(315, 40) + battery(290, 130)
    return svg(380, 150, b, 380)


def wires_len(spec=(('A', 1), ('B', 3))):
    b = ''
    for i, (l, n) in enumerate(spec):
        y = 30 + i * 46
        b += T(20, y, l, 13) + R(40, y - 7, 90 * n, 14, '#d9c3a5', INK, 1.2, 7) + T(48 + 90 * n, y, f'길이 {10*n} cm', 10.5, INK, 'start')
    return svg(400, 30 + 46 * len(spec), b, 380)


def wire_over_compass():
    b = C(150, 110, 40, '#fff', GRY, 1.6) + f"<polygon points='150,76 144,110 156,110' fill='{RED}'/><polygon points='150,144 144,110 156,110' fill='{GRY}'/>"
    b += L(150, 190, 150, 20, INK, 4) + L(170, 160, 170, 60, RED, 2.4, 'r') + T(180, 100, '전류', 11, RED, 'start')
    b += T(150, 12, '북', 12) + T(150, 204, '남', 12) + T(90, 110, '서', 12) + T(210, 110, '동', 12)
    b += T(250, 175, '도선이 나침반 바로 위', 10, GRY)
    return svg(320, 212, b, 260)


def two_wires_compass():
    b = L(110, 190, 110, 20, INK, 4) + L(210, 190, 210, 20, INK, 4) + T(110, 12, 'A', 13) + T(210, 12, 'B', 13)
    b += C(160, 110, 22, '#fff', GRY, 1.4) + f"<polygon points='160,92 155,110 165,110' fill='{RED}'/><polygon points='160,128 155,110 165,110' fill='{GRY}'/>"
    b += T(160, 150, '나침반(두 도선 아래 한가운데)', 10, GRY) + T(280, 30, '↑ 북', 11, INK)
    return svg(320, 200, b, 280)


def two_em():
    b = ''
    for x in (30, 230):
        b += R(x, 70, 100, 36, '#d8dee8', INK, 1.4, 3)
        for k in range(6):
            b += L(x + 10 + k * 16, 66, x + 18 + k * 16, 110, '#c0392b', 2)
    b += C(180, 88, 18, '#fff', GRY, 1.4) + f"<polygon points='180,72 175,88 185,88' fill='{RED}'/><polygon points='180,104 175,88 185,88' fill='{GRY}'/>"
    b += T(80, 130, '서쪽 전자석', 11) + T(280, 130, '동쪽 전자석', 11) + T(180, 40, '↑ 북', 11)
    return svg(360, 145, b, 340)


def xy_field():
    b = R(20, 70, 90, 36, '#d8dee8', INK, 1.4, 2) + T(65, 89, 'X', 15) + R(250, 70, 90, 36, '#d8dee8', INK, 1.4, 2) + T(295, 89, 'Y', 15)
    for dy in (-30, -15, 0, 15, 30):
        b += P(f'M110,{88 + dy / 3} C150,{88 + dy * 1.6} 210,{88 + dy * 1.6} 250,{88 + dy / 3}', GRY, 1.4)
    b += L(170, 88, 182, 88, INK, 1.6, 'k')
    return svg(360, 160, b, 340)


def angles():
    b = ''
    for i, a in enumerate((0, 30, 60, 90)):
        ox = 10 + i * 100
        b += R(ox, 30, 16, 60, '#e57373', INK, 1, 2) + T(ox + 8, 60, 'N', 10, '#fff') + R(ox + 74, 30, 16, 60, '#6f9ae6', INK, 1, 2) + T(ox + 82, 60, 'S', 10, '#fff')
        r = math.radians(a); dx = 28 * math.cos(r); dy = 28 * math.sin(r)
        b += L(ox + 45 - dx, 60 + dy, ox + 45 + dx, 60 - dy, RED, 2.6) + T(ox + 45, 112, f'{a}°', 12)
    return svg(410, 122, b, 400)


def em_magnet(face='N'):
    b = R(30, 70, 120, 36, '#d8dee8', INK, 1.4, 3)
    for k in range(7):
        b += L(38 + k * 16, 66, 46 + k * 16, 110, '#c0392b', 2)
    b += T(160, 88, '오른쪽 끝', 10, GRY, 'start') + R(230, 70, 60, 36, '#e05a5a', INK, 1.4, 2) + T(260, 89, face, 15, '#fff') + R(290, 70, 60, 36, '#5a86e0', INK, 1.4, 2) + T(320, 89, 'S' if face == 'N' else 'N', 15, '#fff')
    b += T(90, 130, '전자석', 11) + T(290, 130, '막대자석', 11)
    return svg(370, 140, b, 350)


# ───────── 8단원 ─────────
def star_photos(spec=(('(가)', 'A', 0.4), ('(나)', 'B', 0.1))):
    b = ''
    for i, (g, s, d) in enumerate(spec):
        ox = 10 + i * 180
        b += R(ox, 20, 160, 110, '#13203b', INK, 1, 6) + T(ox + 80, 12, g, 12)
        for (x, y) in ((20, 30), (130, 25), (40, 90), (140, 95), (90, 60)):
            b += C(ox + x, 20 + y, 1.6, '#fff', '#fff', 0.5)
        sh = 60 * d
        b += C(ox + 80 - sh / 2, 75, 4, '#ffd34d', '#ffd34d', 1) + C(ox + 80 + sh / 2, 75, 4, 'none', '#ffd34d', 1.2) + T(ox + 80, 100, s, 12, '#fff')
    W = 20 + 180 * len(spec)
    b += T(W / 2, 146, '● 1월 위치  ○ 7월 위치', 10, GRY)
    return svg(W, 155, b, min(W, 520))


def photo_abc():
    b = R(10, 10, 300, 150, '#13203b', INK, 1, 6)
    for (x, y) in ((40, 30), (270, 40), (60, 130), (250, 140), (160, 30)):
        b += C(x, y, 1.6, '#fff', '#fff', .5)
    b += C(90, 80, 4, '#ffd34d', '#ffd34d', 1) + C(102, 80, 4, 'none', '#ffd34d', 1.2) + T(96, 100, 'A', 12, '#fff')
    b += C(170, 110, 4, '#ffd34d', '#ffd34d', 1) + T(170, 128, 'B', 12, '#fff')
    b += C(240, 80, 4, '#ffd34d', '#ffd34d', 1) + C(241.2, 80, 4, 'none', '#ffd34d', 1.2) + T(240, 100, 'C', 12, '#fff')
    b += T(160, 174, '1월(●)과 7월(○) 사진을 겹친 모습', 10, GRY)
    return svg(320, 182, b, 300)


def two_star_parallax():
    b = P('M60,170 A120,26 0 0 0 300,170 A120,26 0 0 0 60,170', GRY, 1.2) + C(180, 170, 11, '#ffd34d', '#e0a800', 1.4)
    b += C(60, 170, 6, '#5aa0e0', INK, 1.2) + C(300, 170, 6, '#5aa0e0', INK, 1.2) + T(60, 190, '1월', 10) + T(300, 190, '7월', 10)
    b += C(180, 100, 5, GOLD, GOLD, 1) + T(195, 100, '(가)', 12, INK, 'start') + C(180, 40, 5, GOLD, GOLD, 1) + T(195, 40, '(나)', 12, INK, 'start')
    for y in (100, 40):
        b += L(60, 170, 180, y, GRY, 1, '', '4 3') + L(300, 170, 180, y, GRY, 1, '', '4 3')
    b += T(180, 12, '··· 멀리 있는 배경 별 ···', 10, GRY)
    return svg(360, 198, b, 320)


def lamp_screens():
    b = C(30, 90, 12, '#fff6c2', GOLD, 2) + T(30, 120, '전구', 10)
    for x, l in ((120, '30 cm'), (300, '90 cm')):
        b += R(x, 50, 6, 80, '#cfd6e0', INK, 1, 1) + T(x + 3, 145, l, 11)
    b += L(30, 160, 300, 160, GRY, 1, 'k')
    return svg(330, 170, b, 300)


def orion():
    pts = {'b': (60, 40), 'g': (140, 45), 'm1': (90, 100), 'm2': (100, 98), 'm3': (110, 96), 'r': (145, 160), 's': (70, 155)}
    b = R(5, 5, 200, 180, '#13203b', INK, 1, 8)
    for a, c in (('b', 'm1'), ('g', 'm3'), ('m1', 's'), ('m3', 'r'), ('b', 'g'), ('s', 'r')):
        b += L(*pts[a], *pts[c], '#6b7a99', .8)
    b += C(*pts['b'], 6, '#ff7b5c', '#ff7b5c', 1) + T(60, 26, '베텔게우스', 10, '#ffd2c4')
    b += C(*pts['r'], 5.5, '#a9c8ff', '#a9c8ff', 1) + T(150, 176, '리겔', 10, '#d6e4ff')
    for k in ('g', 'm1', 'm2', 'm3', 's'):
        b += C(*pts[k], 3, '#fff', '#fff', .5)
    return svg(210, 190, b, 200)


def dist_d():
    b = C(30, 60, 8, GOLD, '#c99100', 1) + T(30, 82, 'S', 12) + L(40, 60, 90, 60, INK, 1.4) + T(90, 48, 'A (거리 d)', 11)
    b += L(90, 60, 370, 60, GRY, 1, '', '4 3') + C(90, 60, 4, INK, INK, 1) + C(370, 60, 4, INK, INK, 1) + T(370, 48, 'B (거리 10d)', 11, INK, 'end')
    return svg(390, 95, b, 380)


def nebulae():
    b = R(10, 10, 160, 130, '#0f1a33', INK, 1, 6) + T(90, 156, '(가)', 12)
    b += f"<ellipse cx='90' cy='75' rx='55' ry='40' fill='#4f7fd6' opacity='.55'/>" + C(90, 75, 4, '#fff', '#fff', 1)
    b += R(190, 10, 160, 130, '#cfd6e6', INK, 1, 6) + T(270, 156, '(나)', 12)
    for (x, y) in ((205, 25), (330, 30), (210, 120), (340, 120), (300, 20), (220, 70)):
        b += C(x, y, 2, '#fff', '#fff', .5)
    b = b.replace("fill='#cfd6e6'", "fill='#1c2a4d'")
    b += P('M230,130 C240,80 270,60 300,70 C320,40 330,90 320,130 Z', 'none', 0, '#05070d')
    return svg(360, 166, b, 340)


def clusters():
    b = R(10, 10, 160, 130, '#0f1a33', INK, 1, 6) + T(90, 156, '(가)', 12)
    import random
    rnd = random.Random(3)
    for k in range(160):
        r = abs(rnd.gauss(0, 18)); a = rnd.random() * 6.283
        b += C(90 + r * math.cos(a), 75 + r * math.sin(a), 1.2, '#ffd9a0', '#ffd9a0', .3)
    b += R(190, 10, 160, 130, '#0f1a33', INK, 1, 6) + T(270, 156, '(나)', 12)
    for k in range(22):
        x = 210 + rnd.random() * 120; y = 25 + rnd.random() * 100
        b += C(x, y, 2.2, '#bcd4ff', '#bcd4ff', .3)
    return svg(360, 166, b, 340)


def galaxy_types():
    b = ''
    lab = ('(가)', '(나)', '(다)', '(라)')
    for i in range(4):
        cx = 50 + i * 95
        b += T(cx, 110, lab[i], 12)
    b += f"<ellipse cx='50' cy='55' rx='34' ry='22' fill='#f3e2b8' stroke='#c9a55a'/>"
    for k in (0, 180):
        pts = ' L'.join(f'{145 + (6 + 9 * t) * math.cos(math.radians(k) + t):.1f},{55 + (6 + 9 * t) * math.sin(math.radians(k) + t) * .8:.1f}' for t in [x / 10 for x in range(0, 32)])
        b += P('M' + pts, '#9fb3d9', 5)
    b += C(145, 55, 6, '#fff1c9', '#d6b25e', 1)
    for k in (0, 180):
        pts = ' L'.join(f'{240 + 14 * math.cos(math.radians(k)) + (4 + 8 * t) * math.cos(math.radians(k) + t):.1f},{55 + (4 + 8 * t) * math.sin(math.radians(k) + t) * .8:.1f}' for t in [x / 10 for x in range(0, 30)])
        b += P('M' + pts, '#9fb3d9', 5)
    b += R(224, 50, 32, 10, '#fff1c9', '#d6b25e', 1, 5)
    b += P('M310,40 C330,25 345,50 360,40 C370,60 350,85 330,75 C315,80 300,60 310,40 Z', '#c9a55a', 1, '#f3e2b8')
    return svg(390, 120, b, 380)


def line_abc():
    b = ''
    for y, s, k in ((30, '처음', 1), (80, '나중', 2)):
        b += T(20, y, s, 11, INK, 'start')
        xa = 70; xb = xa + 40 * k; xc = xb + 60 * k
        for x, l in ((xa, 'A'), (xb, 'B'), (xc, 'C')):
            b += f"<ellipse cx='{x}' cy='{y}' rx='9' ry='5' fill='{GOLD}'/>" + T(x, y - 14, l, 11)
        b += L(xa, y + 12, xb, y + 12, GRY, 1) + T((xa + xb) / 2, y + 22, str(2 * k), 10, GRY) + L(xb, y + 12, xc, y + 12, GRY, 1) + T((xb + xc) / 2, y + 22, str(3 * k), 10, GRY)
    return svg(330, 110, b, 320)


def es_q():
    s = electroscope(None, 'open', '-', '-', True)
    return s.replace('</svg>', R(115, 4, 70, 18, '#fff3d6', INK, 1.6, 6) + T(150, 13, '?', 13, RED) + T(225, 13, '대전체', 12, INK, 'start') + '</svg>')


def es_ab():
    s = electroscope('-', 'open', None, None, False)
    return s.replace('</svg>', T(222, 57, 'A (금속판)', 12, INK, 'start') + T(222, 168, 'B (금속박)', 12, INK, 'start') + '</svg>')


def friction_ab():
    b = R(30, 30, 110, 60, '#f3efe6') + T(85, 60, 'A', 16) + R(180, 30, 110, 60, SKY) + T(235, 60, 'B', 16)
    b += P('M140,50 L180,50 M180,70 L140,70', INK, 1.6) + T(160, 110, '서로 문지름', 11, GRY)
    return svg(320, 120, b, 300)


def mag_line(pts):
    b = L(20, 60, 380, 60, INK, 1.6)
    for k in range(-3, 7):
        x = 20 + (k + 3) * 38
        b += L(x, 54, x, 66, INK, 1.2) + T(x, 80, str(k), 11)
    for v, l in pts:
        x = 20 + (v + 3) * 38
        b += C(x, 44, 6, GOLD, '#c99100', 1) + T(x, 26, l, 11)
    b += T(380, 96, '겉보기 등급', 10, GRY, 'end')
    return svg(400, 104, b, 380)


def tubes2(items, bath=None, gap=95, colors=None):
    n = len(items); W = gap * n + 20
    b = ''
    if bath:
        b += R(10, 70, W - 20, 70, '#e3f1fb', BLU, 1.2, 6) + T(W - 16, 80, bath, 11, BLU, 'end')
    for i, (lab, txt) in enumerate(items):
        x = 10 + gap / 2 + i * gap
        col = colors[i] if colors else '#f6f0c8'
        b += P(f'M{x-12},20 L{x-12},110 A12,12 0 0 0 {x+12},110 L{x+12},20', INK, 2, '#ffffff') + P(f'M{x-12},70 L{x-12},110 A12,12 0 0 0 {x+12},110 L{x+12},70 Z', 'none', 0, col)
        b += T(x, 10, lab, 13)
        for k, t in enumerate(txt.split('/')):
            b += T(x, 146 + k * 15, t, 10.5)
    mx = max(len(t.split('/')) for _, t in items)
    return svg(W, 152 + 15 * mx, b, min(W, 420))


def split_test():
    b = P('M40,20 L40,110 A12,12 0 0 0 64,110 L64,20', INK, 2, '#fff') + P('M40,70 L40,110 A12,12 0 0 0 64,110 L64,70 Z', 'none', 0, '#f6f0c8')
    b += T(52, 146, '녹말 용액 + 침', 10.5) + T(52, 161, '(35 ℃, 10분)', 10)
    b += L(80, 70, 150, 40, INK, 1.6, 'k') + L(80, 90, 150, 120, INK, 1.6, 'k')
    for y, t in ((10, '아이오딘 용액'), (90, '베네딕트 용액 + 가열')):
        b += P(f'M170,{y+10} L170,{y+50} A10,10 0 0 0 190,{y+50} L190,{y+10}', INK, 1.8, '#fff') + T(200, y + 40, '← ' + t, 10.5, INK, 'start') + T(180, y + 2, '(가)' if y == 10 else '(나)', 11)
    return svg(330, 170, b, 320)


def thumb():
    b = R(10, 10, 300, 24, '#eef1f6', GRY, 1, 4) + T(160, 22, '먼 배경', 11, GRY)
    b += C(140, 190, 7, '#fff', INK, 1.4) + C(180, 190, 7, '#fff', INK, 1.4) + T(160, 210, '왼눈 · 오른눈', 10)
    b += R(154, 60, 12, 22, '#e7c2a0', INK, 1.2, 5) + T(176, 72, '(가) 팔을 뻗었을 때', 10.5, INK, 'start')
    b += R(154, 130, 12, 22, '#e7c2a0', INK, 1.2, 5) + T(176, 142, '(나) 눈 가까이', 10.5, INK, 'start')
    return svg(320, 218, b, 300)


def model_exp():
    b = R(20, 10, 300, 22, '#fff', INK, 1.2, 2)
    for k in range(16):
        b += L(30 + k * 18, 32, 30 + k * 18, 24, INK, 1)
    b += T(170, 44, '배경(눈금자)', 10, GRY) + R(164, 90, 12, 34, '#f3c66b', INK, 1.2, 2) + T(186, 108, '물체(연필)', 10.5, INK, 'start')
    b += C(110, 190, 6, INK, INK, 1) + C(230, 190, 6, INK, INK, 1) + T(110, 208, '관측 지점 1', 10) + T(230, 208, '관측 지점 2', 10)
    b += L(110, 190, 170, 100, GRY, 1, '', '4 3') + L(230, 190, 170, 100, GRY, 1, '', '4 3')
    return svg(340, 216, b, 320)


def orbits(name='화성', k=1.5):
    b = C(180, 170, 9, '#ffd34d', '#e0a800', 1.4) + f"<ellipse cx='180' cy='170' rx='60' ry='16' fill='none' stroke='{GRY}'/>" + f"<ellipse cx='180' cy='170' rx='{60*k if k<3 else 150}' ry='{16*k if k<3 else 30}' fill='none' stroke='{GRY}' stroke-dasharray='4 3'/>"
    b += C(120, 170, 5, '#5aa0e0', INK, 1) + T(120, 156, '지구', 10) + C(180 + (60 * k if k < 3 else 150), 170, 6, '#e0905a', INK, 1) + T(180 + (60 * k if k < 3 else 150), 154, name, 10)
    b += f"<polygon points='180,20 176,28 168,28 174,34 172,42 180,37 188,42 186,34 192,28 184,28' fill='{GOLD}'/>" + T(200, 30, '별', 11, INK, 'start')
    return svg(360, 210, b, 330)


def dist_move(d1, d2, l1, l2, unit='pc'):
    mx = max(d1, d2); sx = lambda d: 50 + 300 * d / mx
    b = C(30, 60, 8, '#5aa0e0', INK, 1.2) + T(30, 82, '지구', 10)
    b += L(38, 60, 360, 60, GRY, 1, '', '4 3')
    b += C(sx(d1), 60, 6, GOLD, '#c99100', 1) + T(sx(d1), 40, l1, 10.5)
    b += C(sx(d2), 60, 6, 'none', '#c99100', 1.6) + T(sx(d2), 86, l2, 10.5)
    b += P(f'M{sx(d1)},{50} Q{(sx(d1)+sx(d2))/2},{20} {sx(d2)},{50}', RED, 1.4, 'none', 'r')
    return svg(380, 100, b, 370)


def two_dist(d1, d2, l1, l2):
    mx = max(d1, d2); sx = lambda d: 50 + 300 * d / mx
    b = C(30, 60, 8, '#5aa0e0', INK, 1.2) + T(30, 82, '지구', 10) + L(38, 60, 360, 60, GRY, 1, '', '4 3')
    b += C(sx(d1), 60, 6, GOLD, '#c99100', 1) + T(sx(d1), 40, l1, 10.5) + C(sx(d2), 60, 6, GOLD, '#c99100', 1) + T(sx(d2), 40, l2, 10.5)
    return svg(380, 96, b, 370)
