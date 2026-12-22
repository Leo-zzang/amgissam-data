# 고1 한국사1 유물·유적 그림: 국립중앙박물관·한국민족문화대백과·문화유산 위키 사진 구도를 보고 새로 그림(원본 이미지 붙이지 않음)
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../hs2')
from hs2fig import _sv, E

def _lab(W, Hh, t):
    return f'<text x="{W/2}" y="{Hh-6}" font-size="15" font-weight="700" text-anchor="middle" fill="#333">{E(t)}</text>' if t else ''

def jumeok(t=''):
    """주먹도끼(연천 전곡리): 눈물방울 모양, 양면 떼기 자국"""
    b = '<rect width="200" height="240" fill="#f6f1e6"/>'
    b += '<path d="M100,22 C70,40 48,95 46,150 C45,190 70,212 100,212 C130,212 156,190 154,150 C152,95 130,40 100,22Z" fill="#b9a487" stroke="#5a4a36" stroke-width="2.5"/>'
    for d in ['M100,22 L84,80 L58,110', 'M100,22 L116,78 L144,112', 'M84,80 L100,120 L116,78', 'M58,110 L100,120 L144,112', 'M50,160 L100,120 L150,160', 'M60,195 L100,160 L140,195', 'M100,120 L100,160']:
        b += f'<path d="{d}" fill="none" stroke="#6e5c45" stroke-width="1.4"/>'
    return _sv(200, 240 + (24 if t else 0), b + _lab(200, 264, t), 200)

def bitsal(t=''):
    """빗살무늬 토기(서울 암사동): 뾰족 밑, 위에서부터 짧은 빗금·물고기뼈 무늬"""
    b = '<rect width="200" height="250" fill="#f6f1e6"/>'
    b += '<path d="M40,30 L160,30 L150,120 L100,232 L50,120Z" fill="#a9876a" stroke="#4d3a28" stroke-width="2.5"/>'
    for i in range(12): x = 46 + i * 10; b += f'<path d="M{x},36 l6,12" stroke="#4d3a28" stroke-width="1.5"/>'
    for y in (60, 80, 100):
        w = 110 - (y - 60) * 0.12
        for k in range(10):
            x = 100 - w / 2 + k * w / 10
            b += f'<path d="M{x:.0f},{y} l5,-8 M{x:.0f},{y} l5,8" stroke="#4d3a28" stroke-width="1.3" fill="none"/>'
    for k in range(7): b += f'<path d="M{100-30+k*10},{130+k*2} l5,14" stroke="#4d3a28" stroke-width="1.2"/>'
    return _sv(200, 250 + (24 if t else 0), b + _lab(200, 274, t), 200)

def bipa(t=''):
    """비파형 동검: 비파(악기) 모양 칼몸, 가운데 등대, 양쪽 돌기"""
    b = '<rect width="140" height="300" fill="#f6f1e6"/>'
    b += '<path d="M70,14 C62,40 58,70 52,100 C42,118 42,132 50,142 C44,170 46,200 56,230 L84,230 C94,200 96,170 90,142 C98,132 98,118 88,100 C82,70 78,40 70,14Z" fill="#6f8f7a" stroke="#2f4a3a" stroke-width="2.5"/>'
    b += '<path d="M70,14 L70,230" stroke="#2f4a3a" stroke-width="3"/>'
    b += '<path d="M48,142 l-8,-4 M92,142 l8,-4" stroke="#2f4a3a" stroke-width="2.5"/>'
    b += '<rect x="64" y="230" width="12" height="50" fill="#8a6a40" stroke="#4a3520" stroke-width="2"/>'
    return _sv(140, 300 + (24 if t else 0), b + _lab(140, 322, t), 140)

def goindol(t=''):
    """탁자식 고인돌(강화 부근리): 넓적한 덮개돌 + 굄돌 2개"""
    b = '<rect width="300" height="200" fill="#e8f0f6"/><rect y="160" width="300" height="40" fill="#9cbf7a"/>'
    b += '<path d="M30,70 L60,48 L250,44 L280,66 L272,86 L40,92Z" fill="#9a9a90" stroke="#4a4a44" stroke-width="2.5"/>'
    b += '<path d="M80,92 L76,168 L106,168 L108,90Z" fill="#87877d" stroke="#4a4a44" stroke-width="2.5"/>'
    b += '<path d="M196,88 L194,168 L226,168 L222,87Z" fill="#87877d" stroke="#4a4a44" stroke-width="2.5"/>'
    return _sv(300, 200 + (24 if t else 0), b + _lab(300, 222, t), 300)

def stele(t='', kind='gwanggaeto'):
    """광개토 대왕릉비(지안, 높이 약 6.39m 사면 응회암 자연석 기둥) / 척화비(둥근 머리 비석)"""
    if kind == 'gwanggaeto':
        b = '<rect width="200" height="300" fill="#e8f0f6"/><rect y="270" width="200" height="30" fill="#c9b99a"/>'
        b += '<path d="M66,34 L128,26 L138,90 L136,270 L62,270 L58,120Z" fill="#b8ae98" stroke="#4a4436" stroke-width="2.5"/>'
        b += '<path d="M128,26 L150,40 L156,270 L136,270" fill="#9e957f" stroke="#4a4436" stroke-width="2.5"/>'
        for x in range(70, 132, 9): b += f'<path d="M{x},50 L{x},260" stroke="#6b6250" stroke-width="1.6" stroke-dasharray="4 3"/>'
        b += '<rect x="24" y="250" width="16" height="20" fill="#555"/><text x="32" y="246" font-size="12" text-anchor="middle">사람</text>'
        return _sv(200, 300 + (24 if t else 0), b + _lab(200, 322, t), 200)
    b = '<rect width="200" height="280" fill="#e8f0f6"/><rect y="250" width="200" height="30" fill="#c9b99a"/>'
    b += '<path d="M60,250 L60,60 Q100,28 140,60 L140,250Z" fill="#c4bba8" stroke="#4a4436" stroke-width="2.5"/>'
    b += '<rect x="44" y="236" width="112" height="16" fill="#a89f8a" stroke="#4a4436" stroke-width="2"/>'
    cols = ['洋夷侵犯', '非戰則和', '主和賣國']
    for i, c in enumerate(cols):
        x = 124 - i * 24
        for j, ch in enumerate(c): b += f'<text x="{x}" y="{96 + j * 30}" font-size="19" font-weight="700" text-anchor="middle" fill="#2a2418">{ch}</text>'
    return _sv(200, 280 + (24 if t else 0), b + _lab(200, 302, t), 200)

def seoktap(t='', floors=3):
    """불국사 3층 석탑(석가탑): 2단 기단 + 3층 몸돌·지붕돌 + 상륜"""
    b = '<rect width="200" height="320" fill="#e8f0f6"/><rect y="296" width="200" height="24" fill="#c9b99a"/>'
    b += '<rect x="30" y="262" width="140" height="34" fill="#cfc6b2" stroke="#4a4436" stroke-width="2"/><rect x="24" y="254" width="152" height="10" fill="#bdb49e" stroke="#4a4436" stroke-width="2"/>'
    b += '<rect x="42" y="222" width="116" height="32" fill="#cfc6b2" stroke="#4a4436" stroke-width="2"/><rect x="36" y="214" width="128" height="10" fill="#bdb49e" stroke="#4a4436" stroke-width="2"/>'
    y = 214; w = 76
    for k in range(floors):
        h = 44 - k * 10
        b += f'<rect x="{100-w/2:.0f}" y="{y-h}" width="{w}" height="{h}" fill="#d6cdb9" stroke="#4a4436" stroke-width="2"/>'
        rw = w + 44; y -= h
        b += f'<path d="M{100-rw/2:.0f},{y} L{100-w/2+6:.0f},{y-12} L{100+w/2-6:.0f},{y-12} L{100+rw/2:.0f},{y} Z" fill="#b5ac96" stroke="#4a4436" stroke-width="2"/>'
        y -= 12; w -= 14
    b += f'<rect x="94" y="{y-30}" width="12" height="30" fill="#9e957f" stroke="#4a4436" stroke-width="1.5"/><circle cx="100" cy="{y-36}" r="6" fill="#9e957f" stroke="#4a4436"/>'
    return _sv(200, 320 + (24 if t else 0), b + _lab(200, 342, t), 200)

def cheomseong(t=''):
    """경주 첨성대: 병 모양 27단 석축, 가운데 네모 창, 꼭대기 정(井)자 돌"""
    b = '<rect width="200" height="300" fill="#e8f0f6"/><rect y="270" width="200" height="30" fill="#9cbf7a"/>'
    b += '<rect x="42" y="254" width="116" height="16" fill="#bdb49e" stroke="#4a4436" stroke-width="2"/>'
    body = 'M56,254 C50,190 68,120 76,60 L124,60 C132,120 150,190 144,254Z'
    b += f'<defs><clipPath id="cs1"><path d="{body}"/></clipPath></defs><path d="{body}" fill="#d6c9a8"/>'
    b += '<g clip-path="url(#cs1)">' + ''.join(f'<path d="M40,{y} L160,{y}" stroke="#8a7f66" stroke-width="0.9"/>' for y in range(68, 254, 7)) + '</g>'
    b += f'<path d="{body}" fill="none" stroke="#4a4436" stroke-width="2.5"/>'
    b += '<rect x="88" y="150" width="24" height="24" fill="#3a3326"/>'
    b += '<rect x="70" y="46" width="60" height="14" fill="#bdb49e" stroke="#4a4436" stroke-width="2"/><path d="M84,46 L84,60 M116,46 L116,60" stroke="#4a4436" stroke-width="2"/>'
    return _sv(200, 300 + (24 if t else 0), b + _lab(200, 322, t), 200)

def cheongja(t=''):
    """청자 상감 운학문 매병: 좁은 입·넓은 어깨·잘록한 허리, 원 안 학과 구름 상감"""
    b = '<rect width="200" height="300" fill="#f6f1e6"/>'
    b += '<path d="M86,20 L114,20 L114,34 C160,50 166,110 150,170 C140,220 132,250 136,276 L64,276 C68,250 60,220 50,170 C34,110 40,50 86,34Z" fill="#a9c7b4" stroke="#466454" stroke-width="2.5"/>'
    for (x, y) in [(76, 100), (124, 100), (100, 160), (76, 220), (124, 220)]:
        b += f'<circle cx="{x}" cy="{y}" r="17" fill="none" stroke="#f4f4ee" stroke-width="2"/><path d="M{x-8},{y+4} l8,-8 l8,8 M{x},{y-4} l0,-7" stroke="#2f3b35" stroke-width="1.6" fill="none"/>'
    for (x, y) in [(100, 70), (50, 140), (150, 140), (100, 200), (100, 250)]:
        b += f'<path d="M{x-10},{y} q5,-6 10,0 q5,-6 10,0" stroke="#f4f4ee" stroke-width="1.6" fill="none"/>'
    return _sv(200, 300 + (24 if t else 0), b + _lab(200, 322, t), 200)

def angbu(t=''):
    """앙부일구: 솥(가마솥) 모양 오목 해시계, 네 다리, 영침과 시각선"""
    b = '<rect width="260" height="200" fill="#f6f1e6"/>'
    b += '<ellipse cx="130" cy="70" rx="100" ry="24" fill="#6b4e2e" stroke="#3a2a18" stroke-width="2.5"/>'
    b += '<path d="M30,70 C34,140 226,140 230,70" fill="#8a6438" stroke="#3a2a18" stroke-width="2.5"/>'
    b += '<ellipse cx="130" cy="72" rx="88" ry="18" fill="#e9dcc0" stroke="#3a2a18" stroke-width="1.5"/>'
    for k in range(-4, 5): b += f'<path d="M{130+k*18},{58+abs(k)*1.2} Q{130+k*14},76 {130+k*12},{86-abs(k)}" stroke="#3a2a18" stroke-width="1" fill="none"/>'
    b += '<path d="M130,72 L178,56" stroke="#3a2a18" stroke-width="2.5"/>'
    for x in (62, 104, 156, 198): b += f'<path d="M{x},118 L{x-6+(x>130)*12},176" stroke="#3a2a18" stroke-width="6"/>'
    b += '<path d="M40,176 L220,176" stroke="#3a2a18" stroke-width="5"/>'
    return _sv(260, 200 + (24 if t else 0), b + _lab(260, 222, t), 260)

def dongnimmun(t=''):
    """독립문(1897, 프랑스 개선문 모양): 화강암 아치, 위에 '독립문' 현판"""
    b = '<rect width="260" height="240" fill="#e8f0f6"/><rect y="214" width="260" height="26" fill="#c9b99a"/>'
    b += '<rect x="50" y="56" width="160" height="158" fill="#d8d2c4" stroke="#4a4436" stroke-width="2.5"/>'
    b += '<rect x="44" y="40" width="172" height="18" fill="#c4bba8" stroke="#4a4436" stroke-width="2"/>'
    b += '<path d="M100,214 L100,130 Q130,96 160,130 L160,214Z" fill="#5a5448" stroke="#4a4436" stroke-width="2"/>'
    b += '<rect x="104" y="70" width="52" height="20" fill="#fff" stroke="#4a4436"/><text x="130" y="86" font-size="14" font-weight="800" text-anchor="middle">독립문</text>'
    for y in range(70, 214, 16): b += f'<path d="M50,{y} L100,{y} M160,{y} L210,{y}" stroke="#9a9384" stroke-width="1"/>'
    return _sv(260, 240 + (24 if t else 0), b + _lab(260, 262, t), 260)
