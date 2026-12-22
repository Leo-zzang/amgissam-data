# 유물·유적 그림 3: 가락바퀴, 비격진천뢰, 월정사 팔각 9층 석탑, 다보탑, 법주사 팔상전
# (한국민족문화대백과사전·위키미디어 공용 사진을 보고 구도·비례를 맞춰 새로 그림)
import math
from hs2fig import _sv

ST, SD, LN = '#d9d2c1', '#b3a98f', '#5d543f'   # 화강암 밝은 면·그늘·선


def _cap(x, y, t):
    return f'<text x="{x}" y="{y}" font-size="16" font-weight="700" text-anchor="middle" fill="#222">{t}</text>' if t else ''


def _poly(pts, fill=ST, sw=1.1):
    return f'<polygon points="{" ".join("%.1f,%.1f" % p for p in pts)}" fill="{fill}" stroke="{LN}" stroke-width="{sw}" stroke-linejoin="round"/>'


def _box(cx, y0, y1, w0, w1=None, fill=ST):
    """위 너비 w0, 아래 너비 w1인 돌 한 장"""
    w1 = w0 if w1 is None else w1
    return _poly([(cx - w0 / 2, y0), (cx + w0 / 2, y0), (cx + w1 / 2, y1), (cx - w1 / 2, y1)], fill)


def garak(name=''):
    """가락바퀴(신석기): 가운데 구멍 뚫린 원반 흙·돌 + 가락(막대)에 끼워 실을 꼬는 모습"""
    b = '<ellipse cx="82" cy="100" rx="58" ry="52" fill="#8d6d4c" stroke="#4a3823" stroke-width="2"/><ellipse cx="82" cy="95" rx="57" ry="49" fill="#b8946b" stroke="#4a3823" stroke-width="1.2"/>'
    for i in range(16):
        a = math.radians(i * 22.5); c, s = math.cos(a), math.sin(a)
        b += f'<path d="M{82 + 26 * c:.1f},{95 + 22 * s:.1f} L{82 + 48 * c:.1f},{95 + 41 * s:.1f}" stroke="#6b4f30" stroke-width="2" stroke-dasharray="4 3"/>'
    b += '<ellipse cx="82" cy="95" rx="14" ry="12" fill="#2f2417" stroke="#4a3823" stroke-width="2"/>'
    b += '<path d="M216,20 V188" stroke="#7a5a34" stroke-width="6" stroke-linecap="round"/><ellipse cx="216" cy="152" rx="36" ry="10" fill="#8d6d4c" stroke="#4a3823" stroke-width="1.6"/><ellipse cx="216" cy="147" rx="36" ry="10" fill="#b8946b" stroke="#4a3823" stroke-width="1.4"/><path d="M216,20 V147" stroke="#7a5a34" stroke-width="6"/>'
    b += '<path d="M208,140 Q198,108 212,76 H220 Q234,108 224,140Z" fill="#f4eedd" stroke="#8a8064"/>' + ''.join(f'<path d="M{208 - 5 * math.sin((y - 76) / 64 * 3.1):.0f},{y} L{224 + 5 * math.sin((y - 76) / 64 * 3.1):.0f},{y + 5}" stroke="#a59a7c" stroke-width="1"/>' for y in range(80, 136, 7))
    b += '<path d="M214,76 Q206,40 218,26 Q240,14 268,30" fill="none" stroke="#a59a7c" stroke-width="2"/>'
    return _sv(290, 222, b + _cap(145, 214, name), 280)


def jincheon(name=''):
    """비격진천뢰: 표면이 거친 둥근 무쇠 포탄, 가운데 돌출 띠, 위쪽 네모 홈 안에 화약·심지를 넣는 둥근 구멍"""
    b = '<defs><radialGradient id="jcr" cx="0.62" cy="0.42" r="0.75"><stop offset="0" stop-color="#8f857a"/><stop offset="0.5" stop-color="#5f564d"/><stop offset="1" stop-color="#2f2a26"/></radialGradient></defs>'
    b += '<path d="M36,128 C38,66 76,24 130,24 C184,24 222,66 224,126 C232,132 232,142 224,148 C216,186 178,212 130,212 C82,212 44,186 36,150 C28,144 28,134 36,128Z" fill="url(#jcr)" stroke="#1f1b18" stroke-width="2"/>'
    b += '<path d="M36,129 Q130,158 224,127 M36,149 Q130,178 224,147" fill="none" stroke="#2a2521" stroke-width="1.6"/>'
    b += '<path d="M92,36 L162,34 Q172,38 172,50 L170,70 Q132,80 94,68 Q90,52 92,36Z" fill="#3b342e" stroke="#1f1b18" stroke-width="1.8"/><path d="M100,64 Q104,46 132,46 Q160,46 162,66 Q130,76 100,64Z" fill="#6f655b" stroke="#1f1b18"/><ellipse cx="131" cy="62" rx="24" ry="9" fill="#0d0b0a"/>'
    for x, y, r in ((70, 96, 3), (104, 110, 2), (180, 100, 3), (150, 116, 2), (88, 184, 3), (196, 172, 2), (128, 192, 2), (60, 118, 2), (206, 112, 2)):
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3a332d"/>'
    b += '<path d="M176,82 q16,6 22,20 M112,130 q22,8 40,2" stroke="#a5663a" stroke-width="4" stroke-opacity=".55" fill="none" stroke-linecap="round"/>'
    return _sv(260, 244, b + _cap(130, 236, name), 230)


def woljeong(name=''):
    """평창 월정사 팔각 9층 석탑: 8각 평면, 연꽃 새긴 기단, 추녀마다 풍탁, 금동 머리장식"""
    cx, y, b = 100, 306, ''
    b += _box(cx, 306, 316, 112, 118, SD) + _box(cx, 294, 306, 92, 96) + _box(cx, 284, 294, 100, 92, SD) + _box(cx, 268, 284, 74, 74) + _box(cx, 260, 268, 90, 76, SD)
    for x in (70, 90, 110, 130): b += f'<path d="M{x - 7},292 q7,-9 14,0" fill="none" stroke="{LN}" stroke-width=".9"/>'
    y = 260; w = 62
    for i in range(9):
        h = 13 if i else 18; bw = w - 8 - i * 1.2
        b += _box(cx, y - h, y, bw, bw + 1)
        for k in (-.24, .24): b += f'<path d="M{cx + bw * k:.1f},{y - h} V{y}" stroke="{LN}" stroke-width=".8"/>'
        ry = y - h; rw = w + 20 - i * 3.6
        b += _poly([(cx - rw / 2, ry - 3), (cx - bw / 2, ry), (cx + bw / 2, ry), (cx + rw / 2, ry - 3), (cx + rw * .36, ry - 9), (cx - rw * .36, ry - 9)], SD)
        for k in (-.5, -.2, .2, .5): b += f'<path d="M{cx + rw * k:.1f},{ry - 2} v5" stroke="#6b5a22" stroke-width="1"/><circle cx="{cx + rw * k:.1f}" cy="{ry + 4}" r="1.7" fill="#b9922e"/>'
        y = ry - 9; w -= 1.6
    b += _box(cx, y - 6, y, 20, 26, SD) + f'<path d="M100,{y - 6} V{y - 62}" stroke="#7a5d15" stroke-width="2.5"/>'
    for k, r in ((14, 13), (21, 11), (28, 9), (35, 7)): b += f'<ellipse cx="100" cy="{y - k}" rx="{r}" ry="3" fill="#d9b13f" stroke="#7a5d15"/>'
    b += f'<path d="M100,{y - 40} l-11,-8 q4,-2 11,-10 q7,8 11,10z" fill="#d9b13f" stroke="#7a5d15"/><circle cx="100" cy="{y - 62}" r="3.4" fill="#d9b13f" stroke="#7a5d15"/>'
    return _sv(200, 344, b + _cap(100, 338, name), 190)


def dabo(name=''):
    """경주 불국사 다보탑: 사방 돌계단, 네 기둥 위 네모 지붕, 난간 안 8각 탑신, 8각 지붕과 머리장식"""
    b = _box(130, 286, 296, 236, 240, SD) + _box(130, 226, 286, 150, 154) + _box(130, 218, 226, 164, 164, SD)
    for x in (84, 107, 153, 176): b += f'<path d="M{x},226 V286" stroke="{LN}"/>'
    # 앞 계단
    b += _poly([(100, 222), (160, 222), (172, 290), (88, 290)], '#cbc3ae')
    for i in range(9): b += f'<path d="M{99 - i * 1.3:.1f},{226 + i * 7} H{161 + i * 1.3:.1f}" stroke="{LN}" stroke-width=".9"/>'
    b += _poly([(94, 220), (102, 220), (90, 290), (80, 290)]) + _poly([(158, 220), (166, 220), (180, 290), (170, 290)])
    b += _poly([(55, 224), (55, 236), (14, 288), (14, 274)], SD) + _poly([(205, 224), (205, 236), (246, 288), (246, 274)], SD)
    # 1층: 네 기둥 + 가운데 기둥, 받침(굽받침)
    b += '<rect x="78" y="166" width="104" height="52" fill="#6f6754"/>' + _box(130, 164, 218, 22, 22)
    for x in (80, 180): b += _box(x, 164, 218, 17, 17)
    for x in (80, 130, 180): b += _box(x, 156, 165, 38, 18, SD)
    b += _poly([(48, 148), (58, 157), (202, 157), (212, 148), (190, 140), (70, 140)], SD)
    # 네모 난간 → 8각 탑신 → 연꽃 받침
    b += _box(130, 118, 140, 96, 96) + ''.join(f'<path d="M{x},118 V140" stroke="{LN}"/>' for x in (98, 114, 130, 146, 162)) + f'<path d="M82,128 H178" stroke="{LN}"/>'
    b += _box(130, 98, 118, 58, 58) + ''.join(f'<path d="M{x},98 V118" stroke="{LN}"/>' for x in (112, 124, 136, 148)) + _box(130, 92, 99, 84, 66, SD)
    b += ''.join(f'<path d="M{x - 7},92 q7,-12 14,0z" fill="{ST}" stroke="{LN}" stroke-width=".9"/>' for x in (100, 115, 130, 145, 160))
    b += _box(130, 70, 84, 40, 40) + ''.join(f'<path d="M{x},70 V84" stroke="{LN}"/>' for x in (118, 126, 134, 142))
    b += _poly([(80, 62), (96, 70), (164, 70), (180, 62), (152, 53), (108, 53)], SD)
    b += _box(130, 46, 53, 22, 26) + '<path d="M130,46 V10" stroke="#5d543f" stroke-width="3"/>'
    for y, w in ((42, 22), (35, 18), (29, 16), (23, 14), (17, 11)): b += f'<ellipse cx="130" cy="{y}" rx="{w / 2}" ry="2.8" fill="{SD}" stroke="{LN}"/>'
    b += f'<circle cx="130" cy="9" r="3.6" fill="{ST}" stroke="{LN}"/>'
    return _sv(260, 324, b + _cap(130, 316, name), 230)


def palsang(name=''):
    """보은 법주사 팔상전: 현존하는 유일한 조선 시대 5층 목탑"""
    b = _box(140, 262, 276, 210, 216, '#d9d2c1') + '<path d="M122,276 h36 v-14 h-36z" fill="#bfb69f" stroke="#5d543f"/>'
    y = 262; W = [(168, 236, 42), (144, 206, 27), (118, 176, 25), (80, 134, 22), (52, 96, 18)]
    for i, (bw, rw, h) in enumerate(W):
        b += f'<rect x="{140 - bw / 2}" y="{y - h}" width="{bw}" height="{h}" fill="#8f3b26" stroke="#3b1c12"/>'
        n = (7, 6, 5, 4, 3)[i]
        for k in range(n):
            x = 140 - bw / 2 + bw * k / n
            b += f'<rect x="{x + 3:.1f}" y="{y - h + 9}" width="{bw / n - 6:.1f}" height="{h - 11}" fill="{"#e9dfc4" if i else "#2f6a55"}" stroke="#3b1c12" stroke-width=".8"/>'
        b += f'<rect x="{140 - bw / 2}" y="{y - h}" width="{bw}" height="7" fill="#2f7a66" stroke="#1d4a3d" stroke-width=".7"/>'
        t = y - h; r = rw / 2; nx = (W[i + 1][0] / 2 + 2) if i < 4 else 6; rh = 15 if i < 4 else 24
        b += f'<path d="M{140 - r},{t - 5} Q{140 - r * .5},{t + 5} 140,{t + 4} Q{140 + r * .5},{t + 5} {140 + r},{t - 5} Q{140 + (r + nx) / 2:.0f},{t - 6} {140 + nx},{t - rh} H{140 - nx} Q{140 - (r + nx) / 2:.0f},{t - 6} {140 - r},{t - 5}Z" fill="#4b5058" stroke="#1f2226" stroke-width="1.2"/>'
        for k in range(1, 12):
            f = k / 12 * 2 - 1; b += f'<path d="M{140 + f * nx:.1f},{t - rh} L{140 + f * r * .96:.1f},{t + (2 if abs(f) < .7 else -2)}" stroke="#2b2f35" stroke-width=".7"/>'
        y = t - rh
    b += f'<path d="M140,{y} V{y - 30}" stroke="#3a3a3a" stroke-width="3"/>' + ''.join(f'<ellipse cx="140" cy="{y - k}" rx="{r}" ry="2.4" fill="#555" stroke="#222"/>' for k, r in ((4, 9), (10, 7), (16, 6), (22, 4)))
    return _sv(280, 304, b + _cap(140, 296, name), 250)
