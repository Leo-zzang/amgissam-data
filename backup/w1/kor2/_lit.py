"""문학 단원 그림: 인물 관계도·구성 곡선·시점·장면 그림(모두 새로 그림)"""
from _h import *
def rel(nodes, edges, W=420, H=230, fs=14):
    """인물 관계도. nodes={키:(x,y,이름,색)}, edges=[(a,b,말,방향 'k'|'b'|'',색)]"""
    o = ''
    for e in edges:
        a, b, s = e[:3]; ar = e[3] if len(e) > 3 else 'k'; c = e[4] if len(e) > 4 else INK
        x1, y1 = nodes[a][:2]; x2, y2 = nodes[b][:2]; dx, dy = x2 - x1, y2 - y1; d = (dx * dx + dy * dy) ** .5
        def cut(nx, ny):
            t = min(52 / abs(nx) if nx else 9e9, 23 / abs(ny) if ny else 9e9); return t
        t = cut(dx / d, dy / d); ux, uy = dx / d, dy / d
        o += L(round(x1 + ux * t), round(y1 + uy * t), round(x2 - ux * t), round(y2 - uy * t), c, 2, '' if ar == '-' else 'k')
        if not s: continue
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2; w = len(s) * (fs - 1) + 8
        o += R(round(mx - w / 2), round(my - 10), w, 20, '#fff', 'none', 0, 4) + T(round(mx), round(my + 1), s, fs - 1, c, w='700')
    for x, y, n, f in nodes.values():
        o += R(x - 50, y - 20, 100, 40, f, NAVY, 1.8, 9) + T(x, y + 1, n, fs + 1, INK, w='800')
    return svg(W, H, o)
def plot5(labs=('발단', '전개', '위기', '절정', '결말'), hl=None, sub=None):
    """소설 구성 단계 곡선"""
    pts = [(45, 170), (130, 145), (215, 100), (290, 45), (380, 150)]
    o = P('M20 176 C80 172 110 158 130 145 S200 115 215 100 S265 48 290 45 S345 120 400 156', RED, 3)
    for i, (x, y) in enumerate(pts):
        o += C(x, y, 7, '#ffd84d' if i == hl else '#fff', NAVY, 2.4)
        yy = y - 16 if i in (2, 3) else y + 26
        if i == 2: o += T(x - 14, yy, labs[i], 15, INK, w='800')
        else: o += T(x, yy, labs[i], 15, INK, w='800')
    if sub: o += T(210, 218, sub, 13, INK)
    return svg(420, 226 if sub else 204, o)
def vw(k, lab=None):
    """시점 그림. k: 1in(1인칭 주인공) 1out(1인칭 관찰자) 3all(전지적) 3out(3인칭 관찰자)"""
    o = R(20, 20, 270, 150, '#eef6ff', '#2f6fd6', 2, 14) + T(60, 42, '작품 속', 13, NAVY, w='800')
    mc = (190, 105)
    if k == '1in': o += person(145, 66, .9, 'm', 0) + T(145, 160, '‘나’ = 주인공 = 서술자', 13, RED, w='800')
    elif k == '1out': o += person(60, 66, .9, 'm', 2) + T(66, 160, '‘나’(서술자)', 13, RED, w='800') + person(200, 66, .9, 'm', 0) + T(200, 160, '주인공', 13, INK, w='800') + L(92, 100, 174, 100, RED, 2.4, 'k')
    else:
        o += person(145, 66, .9, 'm', 0) + T(145, 160, '주인공', 13, INK, w='800') + person(330, 66, .9, 't', 1) + T(330, 160, '서술자', 13, RED, w='800')
        o += L(304, 100, 174, 100, RED, 2.4, 'k')
        o += T(240, 88, '속마음까지' if k == '3all' else '겉모습만', 13, RED, w='800')
    return svg(420, 184, o)
def sky(c1, c2, i): return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def flower(x, y, r, c='#e85d9a', stem=0):
    import math
    o = L(x, y, x, y + stem, '#3b8f4a', 2.4) if stem else ''
    for k in range(5):
        a = math.pi * 2 * k / 5 - math.pi / 2
        o += C(round(x + r * .75 * math.cos(a), 1), round(y + r * .75 * math.sin(a), 1), round(r * .55, 1), c, '#b23a72', .8)
    return o + C(x, y, round(r * .35, 1), '#ffe066', '#c9a227', .8)
def well():
    """자화상: 우물 속 풍경과 사나이"""
    o = sky('#1c2b52', '#4b6296', 'gw') + R(0, 0, 420, 240, 'url(#gw)', 'none', 0, 0)
    o += P('M0 90 Q80 40 170 84 T420 70 V240 H0 Z', '#22324f', 1, '#2b4a3b')
    o += f'<ellipse cx="210" cy="150" rx="128" ry="64" fill="#9a938a" stroke="#5c564f" stroke-width="3"/><ellipse cx="210" cy="146" rx="104" ry="48" fill="#17305f" stroke="#3c3833" stroke-width="3"/>'
    o += C(160, 130, 13, '#ffe9a8', '#e8c860', 1.5)
    for x, y in ((250, 122), (268, 126), (236, 127)): o += f'<ellipse cx="{x}" cy="{y}" rx="15" ry="7" fill="#dfe8f7"/>'
    o += person(210, 134, .62, 'm', 0)
    o += T(70, 28, '외딴 우물', 15, '#fff', w='800') + T(160, 164, '달', 12, '#fff') + T(270, 146, '구름', 12, '#fff') + T(210, 232, '우물에 비친 ‘한 사나이’', 14, '#fff', w='800')
    return svg(420, 240, o)
def field():
    """광야: 산맥·강·눈·매화·백마"""
    o = sky('#7fa3cf', '#f4e6c8', 'gf') + R(0, 0, 420, 230, 'url(#gf)', 'none', 0, 0)
    o += P('M0 110 L50 62 L92 98 L140 46 L190 100 L240 58 L290 104 L340 66 L420 112 V130 H0 Z', '#4c6180', 1.4, '#6f86a6')
    o += P('M0 118 H420 V230 H0 Z', '#d8dde6', 1, '#eef2f8')
    o += P('M250 118 C230 140 300 160 270 230 H330 C350 170 280 145 268 118 Z', '#4d86c4', 1, '#6aa5df')
    o += P('M52 214 C62 180 48 168 74 140 M66 172 C84 164 92 158 100 146', '#5a4032', 5)
    for x, y in ((74, 138), (100, 144), (62, 158), (90, 160), (56, 178)): o += flower(x, y, 7, '#fff')
    import random; r = random.Random(3)
    for _ in range(46): o += C(r.randint(4, 416), r.randint(4, 224), 1.8, '#fff', '#c9d3e2', .4)
    o += T(210, 30, '산맥', 14, NAVY, w='800') + T(300, 220, '강물', 13, '#fff', w='800') + T(96, 224, '매화', 14, INK, w='800') + T(180, 170, '눈 덮인 광야', 15, NAVY, w='800')
    return svg(420, 230, o)
def hills():
    """산유화·진달래꽃: 산에 저만치 핀 꽃"""
    o = sky('#bfe0ff', '#fff7e6', 'gh') + R(0, 0, 420, 220, 'url(#gh)', 'none', 0, 0)
    o += P('M0 150 Q90 50 200 130 T420 90 V220 H0 Z', '#3d7a4a', 1.4, '#8cc48a') + P('M0 190 Q150 140 420 180 V220 H0 Z', '#3d7a4a', 1.2, '#6fb06e')
    for x, y in ((60, 178), (84, 184), (104, 176), (76, 168)): o += flower(x, y, 10, '#ef7fb0', 14)
    o += flower(320, 120, 13, '#ef7fb0', 24)
    o += P('M206 62 q10 -12 20 0 q10 -12 20 0', INK, 2.6) + T(226, 88, '작은 새', 13, INK, w='700')
    o += T(82, 212, '꽃들', 14, INK, w='800') + R(246, 156, 148, 24, '#fff', 'none', 0, 5) + T(320, 168, '저만치 혼자서 핀 꽃', 14, RED, w='800') + L(130, 172, 292, 134, INK, 1.8, '', '5 5')
    return svg(420, 220, o)
def moonroad():
    """메밀꽃 필 무렵: 달밤의 메밀밭 길"""
    import random; r = random.Random(7)
    o = sky('#16244a', '#3f5a92', 'gm') + R(0, 0, 420, 236, 'url(#gm)', 'none', 0, 0) + C(330, 44, 24, '#fff3c4', '#e8d48a', 2)
    o += P('M0 120 Q110 60 220 108 T420 90 V236 H0 Z', '#22395f', 1, '#4c6b63')
    for _ in range(190):
        x = r.randint(2, 418); y = r.randint(118, 232)
        if abs(y - (196 - x * .12)) > 13: o += C(x, y, 2.1, '#fff', '#dfe6ee', .3)
    o += P('M0 206 C140 184 280 170 420 152 L420 138 C280 156 140 168 0 186 Z', '#a58e66', 1, '#c8b087')
    for x, y, n in ((110, 144, '동이'), (210, 132, '조 선달'), (306, 120, '허 생원')):
        o += f'<ellipse cx="{x}" cy="{y+34}" rx="22" ry="11" fill="#8b7763" stroke="#4a3d31" stroke-width="1.6"/>' + L(x - 13, y + 43, x - 13, y + 56, '#4a3d31', 3) + L(x + 13, y + 43, x + 13, y + 56, '#4a3d31', 3) + P(f'M{x+18} {y+28} l14 -14 l8 6 l-12 16 Z', '#4a3d31', 1.4, '#8b7763') + C(x, y + 2, 7, SKIN, INK, 1.4) + R(x - 9, y + 9, 18, 19, '#f3f0e6', INK, 1.4, 5) + T(x, y - 12, n, 13, '#fff', w='800')
    return svg(420, 236, o)
def needles():
    """규중칠우: 자·가위·바늘·실·골무·인두·다리미"""
    o = R(4, 4, 412, 188, '#fffaf0', '#d8c79a', 2, 12)
    o += R(24, 30, 70, 14, '#f2d28b', INK, 1.8, 2) + ''.join(L(30 + i * 8, 30, 30 + i * 8, 37, INK, 1.2) for i in range(8)) + T(59, 78, '자', 15, INK, w='800')
    o += C(134, 56, 9, 'none', INK, 3) + C(158, 56, 9, 'none', INK, 3) + L(138, 48, 158, 18, '#66707c', 4) + L(154, 48, 134, 18, '#66707c', 4) + T(146, 86, '가위', 15, INK, w='800')
    o += L(212, 18, 236, 62, '#66707c', 3.4) + C(213, 21, 2.4, '#fff', INK, 1.2) + T(224, 86, '바늘', 15, INK, w='800')
    o += R(284, 22, 44, 8, '#b98b5a', INK, 1.5, 2) + R(288, 30, 36, 26, '#e0557a', INK, 1.5, 2) + R(284, 56, 44, 8, '#b98b5a', INK, 1.5, 2) + T(306, 86, '실', 15, INK, w='800')
    o += P('M66 150 V130 Q66 112 84 112 Q102 112 102 130 V150 Z', INK, 1.8, '#f0a3b8') + T(84, 176, '골무', 15, INK, w='800')
    o += R(182, 116, 60, 8, '#b98b5a', INK, 1.6, 3) + P('M242 112 L268 120 L242 130 Z', INK, 1.6, '#66707c') + T(222, 176, '인두', 15, INK, w='800')
    o += f'<ellipse cx="338" cy="132" rx="30" ry="15" fill="#8d98a5" stroke="{INK}" stroke-width="1.8"/><ellipse cx="338" cy="128" rx="22" ry="8" fill="#e96b3c" stroke="{INK}" stroke-width="1"/>' + R(366, 126, 40, 8, '#b98b5a', INK, 1.5, 3) + T(346, 176, '다리미', 15, INK, w='800')
    return svg(420, 196, o)
def stage(k='pansori'):
    """판소리판·탈춤판"""
    if k == 'pansori':
        o = R(30, 116, 360, 74, '#e9d7a8', '#9b8242', 2, 6) + ''.join(L(30, 116 + i * 12, 390, 116 + i * 12, '#cdb67a', 1) for i in range(1, 6))
        o += person(170, 58, 1.1, 'f', 1) + T(170, 178, '창자(소리꾼)', 14, INK, w='800') + P('M232 84 L254 62 L258 92 Z', INK, 1.5, '#fff') + T(268, 58, '부채', 12, INK)
        o += person(300, 76, .9, 'm', 2) + f'<ellipse cx="296" cy="134" rx="17" ry="20" fill="#d79a55" stroke="{INK}" stroke-width="1.8"/>' + T(300, 178, '고수', 14, INK, w='800')
        o += ''.join(C(50 + i * 36, 222, 10, SKIN, INK, 1.4) + P(f'M{34+i*36} 246 Q{50+i*36} 226 {66+i*36} 246 Z', INK, 1.4, '#cfe0ff') for i in range(10)) + T(210, 30, '판소리: 창·아니리·발림 + 추임새', 15, NAVY, w='800')
        return svg(420, 250, o)
    o = C(210, 128, 92, '#e9d7a8', '#9b8242', 2)
    import math
    for i in range(18):
        a = math.pi * 2 * i / 18; o += C(round(210 + 112 * math.cos(a)), round(128 + 106 * math.sin(a)), 8, SKIN, INK, 1.2)
    for x, c, n in ((160, '#ffffff', '양반'), (260, '#d64545', '말뚝이')):
        o += P(f'M{x-24} 162 Q{x} 118 {x+24} 162 Z', INK, 1.6, '#dbe8ff' if c != '#d64545' else '#ffd9a8') + C(x, 108, 19, c, INK, 2) + P(f'M{x-9} 104 h6 M{x+3} 104 h6 M{x-8} 116 q8 6 16 0', INK, 2) + T(x, 182, n, 14, INK, w='800')
    o += T(210, 70, '탈춤판(마당)', 14, NAVY, w='800') + T(44, 24, '관객', 14, INK, w='800')
    return svg(420, 250, o)
def commu(q=('', '', '')):
    """문학 작품을 보는 네 관점"""
    o = rel({'r': (210, 36, '현실·시대', '#fff1cf'), 'a': (70, 128, '작가', '#dbe8ff'), 'w': (210, 128, '작품', '#ffe0e0'), 'd': (350, 128, '독자', '#e2f5e4')}, [], 420, 200)
    a, b, c = [x or y for x, y in zip(q, ('표현론', '반영론', '효용론'))]
    s = L(122, 128, 156, 128, INK, 2.2, 'k') + L(264, 128, 298, 128, INK, 2.2, 'k') + L(210, 58, 210, 104, INK, 2.2, 'k') + T(139, 116, a, 13, RED, w='800') + T(281, 116, c, 13, RED, w='800') + T(240, 86, b, 13, RED, w='800') + T(210, 176, '작품 자체만 봄: 절대론', 14, RED, w='800')
    return o.replace('</svg>', s + '</svg>')
def boat():
    """어부사시사·속미인곡: 강 위의 배"""
    o = sky('#cfe6ff', '#fff3dc', 'gb') + R(0, 0, 420, 214, 'url(#gb)', 'none', 0, 0) + P('M0 92 Q70 30 150 88 T300 74 T420 92 V110 H0 Z', '#3f6b57', 1.2, '#86b59a') + P('M0 106 H420 V214 H0 Z', '#4d86c4', 1, '#8fc0e8')
    o += ''.join(P(f'M{20+i*80} {130+(i%2)*46} q12 -8 24 0 t24 0', '#fff', 2) for i in range(5))
    o += P('M140 152 H290 Q270 186 214 186 Q160 186 140 152 Z', INK, 2, '#b98b5a') + P('M150 152 Q176 116 206 152', INK, 1.8, '#d9c08a') + C(240, 118, 10, SKIN, INK, 1.6) + P('M222 114 H258 L240 98 Z', INK, 1.6, '#d8b765') + P('M224 152 Q240 120 256 152 Z', INK, 1.6, '#cfe0d0') + L(252, 136, 340, 96, '#6b4a2b', 3) + L(340, 96, 344, 170, INK, 1)
    o += P('M60 40 q8 -9 16 0 q8 -9 16 0 M96 58 q7 -8 14 0 q7 -8 14 0', INK, 2.2) + T(92, 22, '갈매기', 13, INK) + T(342, 88, '낚싯대', 13, INK) + T(210, 206, '배 위의 어부', 14, NAVY, w='800')
    return svg(420, 214, o)
def house():
    """만흥: 바위 아래 띠집, 먼 산"""
    o = sky('#d7ebff', '#fff7e0', 'gs') + R(0, 0, 420, 214, 'url(#gs)', 'none', 0, 0) + P('M0 120 L90 34 L170 110 L250 24 L340 108 L420 60 V150 H0 Z', '#587a66', 1.4, '#a5c4a6') + P('M0 140 Q200 116 420 146 V214 H0 Z', '#5b8a55', 1.2, '#b7d79d')
    o += P('M40 186 L58 138 L98 128 L122 186 Z', INK, 1.6, '#a9a9a4') + R(136, 148, 80, 38, '#efe0b9', INK, 1.8, 2) + P('M122 150 L176 116 L230 150 Z', INK, 1.8, '#c9a45a') + R(166, 160, 20, 26, '#8b6b43', INK, 1.4, 1)
    o += C(272, 156, 9, SKIN, INK, 1.5) + P('M254 190 Q272 158 290 190 Z', INK, 1.6, '#fff') + L(284, 146, 306, 92, RED, 1.8, 'k', '5 4') + T(84, 206, '바위', 13, INK) + T(176, 206, '띠집(초가)', 13, INK, w='800') + T(272, 206, '화자', 13, INK, w='800') + T(256, 18, '먼 산', 14, INK, w='800')
    return svg(420, 214, o)
def rain(k=0):
    """운수 좋은 날: 비 오는 날의 인력거꾼"""
    o = R(0, 0, 420, 210, '#cfd6df', 'none', 0, 0) + R(0, 168, 420, 42, '#a9a296', 'none', 0, 0)
    for x, h in ((16, 92), (92, 78), (330, 96)): o += R(x, 168 - h, 66, h, '#b7a68c', '#6f6250', 1.6, 2) + P(f'M{x-8} {168-h} L{x+33} {146-h} L{x+74} {168-h} Z', '#4a4f5a', 1.6, '#5d6470')
    o += C(238, 158, 25, 'none', INK, 3) + ''.join(L(238, 158, 238 + dx, 158 + dy, INK, 1.4) for dx, dy in ((0, 25), (0, -25), (25, 0), (-25, 0), (18, 18), (-18, -18), (18, -18), (-18, 18))) + P('M214 134 Q210 100 240 98 Q272 98 268 140 Z', INK, 2, '#5b4a72') + L(262, 146, 176, 134, '#6b4a2b', 4)
    o += C(166, 100, 11, SKIN, INK, 1.6) + P('M152 96 H180 L166 82 Z', INK, 1.4, '#caa75a') + P('M152 148 L158 112 H176 L184 148 Z', INK, 1.6, '#efe9da') + L(160, 148, 148, 178, INK, 4) + L(174, 148, 184, 178, INK, 4)
    import random; r = random.Random(5)
    for _ in range(70): x = r.randint(4, 416); y = r.randint(4, 190); o += L(x, y, x - 4, y + 13, '#6d8db0', 1.3)
    o += R(120, 184, 180, 22, '#fff', 'none', 0, 5) + T(210, 200, '비 오는 날의 인력거꾼', 14, INK, w='800')
    return svg(420, 210, o)
