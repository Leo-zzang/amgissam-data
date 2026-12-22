"""한국사2 자료 그림: 당시 사진·실제 모습의 구도를 보고 새로 그림(사진은 붙이지 않음)
- eulmil: 1931년 평양 을밀대 지붕 위 강주룡(당시 신문·잡지 사진 + 옛 엽서의 축대 구도)
- tomak: 토막집(거적을 덮은 움집, 앞에 옹기·대야) / girl: 평화의 소녀상(단발머리, 어깨의 새, 뒤꿈치 든 맨발, 옆 빈 의자)"""
from hs2fig import _sv
import random


def _cap(W, y, t): return f'<text x="{W / 2}" y="{y}" font-size="16" font-weight="700" text-anchor="middle" fill="#222">{t}</text>' if t else ''


def eulmil(t=''):
    r = random.Random(3)
    b = '<rect width="340" height="270" fill="#e9eef0"/><path d="M0,190 Q50,160 96,176 V270 H0Z M340,196 Q300,166 250,180 V270 H340Z" fill="#a9b59a"/><rect y="252" width="340" height="18" fill="#a9b59a"/>'
    b += '<path d="M66,262 L82,150 H262 L280,262Z" fill="#a39c8d" stroke="#4d483d" stroke-width="1.6"/>'
    y = 150
    while y < 260:
        x = 82 - (y - 150) / 7 + r.random() * 8; xe = 262 + (y - 150) / 6.4
        b += f'<path d="M{82 - (y - 150) / 7:.0f},{y} H{xe:.0f}" stroke="#6b6557" stroke-width="1"/>'
        while x < xe - 6:
            b += f'<path d="M{x:.0f},{y} v12" stroke="#6b6557" stroke-width="1"/>'; x += 14 + r.random() * 10
        y += 12
    b += '<rect x="76" y="140" width="192" height="11" fill="#c2bbaa" stroke="#4d483d" stroke-width="1.2"/>'
    b += '<rect x="96" y="96" width="152" height="44" fill="#d9d4c5"/><path d="M96,130 H248 M96,124 H248" stroke="#6e3b2a" stroke-width="2.5"/>'
    for x in (96, 132, 170, 208, 248): b += f'<rect x="{x - 3.5}" y="94" width="7" height="46" fill="#7a3f2c" stroke="#3c1f14" stroke-width=".8"/>'
    b += '<rect x="92" y="88" width="160" height="9" fill="#5f7f6d" stroke="#2f3f36"/>'
    b += '<path d="M52,92 Q82,84 104,54 H240 Q262,84 292,92 Q172,82 52,92Z" fill="#5a5f63" stroke="#25282a" stroke-width="1.6"/><path d="M104,54 L118,40 H226 L240,54Z" fill="#666c70" stroke="#25282a" stroke-width="1.4"/><rect x="112" y="35" width="120" height="6" rx="2" fill="#8d9296" stroke="#25282a"/>'
    for i in range(17):
        x = 108 + i * 8; b += f'<path d="M{x},56 Q{x + (x - 172) * .2:.0f},72 {172 + (x - 172) * 1.62:.0f},{88 - abs(x - 172) * .0:.0f}" stroke="#383c3f" stroke-width="1" fill="none"/>'
    b += '<rect x="146" y="96" width="52" height="18" fill="#2a2a28" stroke="#111"/><text x="172" y="110" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">을밀대</text>'
    # 지붕 위 사람: 흰 저고리·검은 치마
    b += '<path d="M128,36 Q126,24 134,22 Q144,22 144,34 L150,38 H124Z" fill="#fff" stroke="#333" stroke-width="1"/><path d="M122,42 Q124,32 136,33 Q150,32 153,42Z" fill="#33363a"/><circle cx="135" cy="16" r="6" fill="#f0cfae" stroke="#333" stroke-width=".8"/><path d="M129,15 Q130,8 136,9 Q142,9 141,16 Q136,11 129,15Z" fill="#1b1b1b"/>'
    for x, h in ((30, 246), (48, 252), (292, 250), (312, 246)):
        b += f'<path d="M{x - 8},{h + 18} Q{x},{h - 2} {x + 8},{h + 18}Z" fill="#f4f1e8" stroke="#555"/><circle cx="{x}" cy="{h - 2}" r="5" fill="#e6c6a4" stroke="#555"/><path d="M{x - 9},{h - 5} H{x + 9} M{x - 5},{h - 6} q5,-8 10,0" stroke="#222" fill="#222"/>'
    return _sv(340, 270 + (26 if t else 0), b + _cap(340, 289, t), 320)


def tomak(t=''):
    r = random.Random(5)
    b = '<rect width="340" height="220" fill="#eceae2"/><path d="M0,96 Q90,60 200,84 T340,70 V220 H0Z" fill="#cfc6ae"/><path d="M0,168 Q170,150 340,170 V220 H0Z" fill="#b8aa8a"/>'
    b += '<path d="M46,186 Q44,96 96,62 Q150,34 206,58 Q258,84 262,186Z" fill="#a98f5c" stroke="#4a3a1c" stroke-width="1.8"/>'
    for i in range(120):   # 거적·짚
        x = 60 + r.random() * 190; y = 72 + r.random() * 106
        if ((x - 154) / 104) ** 2 + ((186 - y) / 132) ** 2 < .9: b += f'<path d="M{x:.0f},{y:.0f} l{r.uniform(-4, 4):.0f},{r.uniform(8, 16):.0f}" stroke="{r.choice(["#7c6433", "#cdb57e", "#8f7643"])}" stroke-width="1.5"/>'
    b += '<path d="M62,120 Q154,86 250,122 M56,152 Q154,122 258,154" stroke="#5d4a22" stroke-width="2.2" fill="none"/><path d="M96,62 L88,50 M206,58 L216,44 M150,44 V30" stroke="#5d4a22" stroke-width="4"/>'
    b += '<path d="M130,186 Q128,118 154,112 Q182,118 180,186Z" fill="#231a0e" stroke="#4a3a1c" stroke-width="2"/><path d="M180,186 Q182,130 160,113 Q200,116 204,186Z" fill="#c4aa70" stroke="#4a3a1c" stroke-width="1.4"/>'
    for i in range(6): b += f'<path d="M{186 + i * 1.5},{126 + i * 10} h{12}" stroke="#7c6433"/>'
    def pot(x, y, s): return f'<path d="M{x - 10 * s},{y - 30 * s} H{x + 10 * s} Q{x + 22 * s},{y - 16 * s} {x + 10 * s},{y} H{x - 10 * s} Q{x - 22 * s},{y - 16 * s} {x - 10 * s},{y - 30 * s}Z" fill="#54382a" stroke="#22150d" stroke-width="1.2"/><ellipse cx="{x}" cy="{y - 30 * s}" rx="{12 * s}" ry="{3.4 * s}" fill="#7b5541" stroke="#22150d"/>'
    b += pot(282, 196, 1.25) + pot(312, 200, 1) + '<path d="M84,196 h34 l-5,12 h-24z" fill="#eee" stroke="#444"/><path d="M30,190 h28 l-4,11 h-20z" fill="#7d8488" stroke="#333"/>'
    b += '<path d="M262,96 H336 M298,96 V70" stroke="#5d4a22" stroke-width="2"/><path d="M280,97 q-6,22 0,30 h14 q5,-14 0,-30z M308,97 q-5,18 0,26 h12 q4,-12 0,-26z" fill="#fff" stroke="#888"/>'
    return _sv(340, 220 + (26 if t else 0), b + _cap(340, 239, t), 320)


def girl(t=''):
    br, dk, li = '#a56a3a', '#4f2d14', '#c98d56'
    b = '<rect width="320" height="280" fill="#e6ebe8"/>' + ''.join(f'<path d="M{x},0 V226" stroke="#c3ccc8" stroke-width="3"/>' for x in range(14, 320, 24))
    b += '<path d="M24,262 L52,222 H304 L316,262Z" fill="#c9c6bf" stroke="#77746c"/><path d="M24,262 h292 v10 h-292z" fill="#aeaaa1" stroke="#77746c"/>'
    def chair(x):
        s = ''.join(f'<path d="M{x + a},{y0} V{y1}" stroke="#5e3b1f" stroke-width="7"/>' for a, y0, y1 in ((0, 176, 246), (56, 176, 246), (10, 104, 232), (64, 104, 232)))
        return s + f'<path d="M{x - 5},180 L{x + 7},166 H{x + 70} L{x + 61},180Z" fill="#8a5a33" stroke="#3c2411" stroke-width="1.2"/><path d="M{x + 10},112 H{x + 64} M{x + 10},132 H{x + 64}" stroke="#6b4425" stroke-width="7"/>'
    b += chair(60) + chair(178)
    b += f'<path d="M184,176 Q176,212 184,222 Q214,232 246,222 Q256,206 246,174Z" fill="{br}" stroke="{dk}" stroke-width="1.6"/>'
    for x in (196, 208, 221, 234): b += f'<path d="M{x},182 Q{x - 3},206 {x},225" stroke="{dk}" stroke-width="1" fill="none"/>'
    b += f'<path d="M200,224 L198,248 M228,224 L230,248" stroke="{br}" stroke-width="11"/><path d="M193,243 Q188,256 194,258 H204 L205,247Z M225,243 Q222,256 228,258 H239 L236,247Z" fill="{li}" stroke="{dk}"/><path d="M193,262 h14 M226,262 h14" stroke="#77746c"/>'
    b += f'<path d="M190,110 Q178,120 180,152 L186,178 H246 L250,152 Q252,120 240,110 Q215,100 190,110Z" fill="{br}" stroke="{dk}" stroke-width="1.6"/><path d="M203,106 L217,128 L229,106 M217,128 L212,142 M217,128 q12,2 14,22 M217,128 q4,6 4,24" stroke="{dk}" stroke-width="2" fill="none"/>'
    b += f'<path d="M180,140 Q182,168 206,174 M250,140 Q250,168 226,174" stroke="{dk}" stroke-width="1.6" fill="none"/><ellipse cx="216" cy="176" rx="13" ry="7" fill="{li}" stroke="{dk}"/>'
    b += f'<ellipse cx="216" cy="80" rx="20" ry="24" fill="{li}" stroke="{dk}" stroke-width="1.4"/><path d="M193,100 Q186,58 214,52 Q246,56 239,100 L232,99 Q236,80 228,70 Q210,76 201,70 Q198,86 201,101Z" fill="#7a4823" stroke="{dk}" stroke-width="1.3"/><path d="M206,82 h7 M220,82 h7 M212,94 h9 M216,84 v6" stroke="{dk}" stroke-width="1.5"/>'
    b += f'<path d="M234,110 Q236,98 246,99 Q252,94 256,100 L262,102 L256,104 Q254,113 240,113Z" fill="{li}" stroke="{dk}" stroke-width="1.2"/><circle cx="254" cy="100" r="1.1" fill="#000"/>'
    return _sv(320, 280 + (26 if t else 0), b + _cap(320, 299, t), 300)
