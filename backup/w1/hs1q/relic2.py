# 고1 한국사1 기출 보강(2026-12-17) 유물·유적·그림 그림
# 국가유산청·국립중앙박물관·한국민족문화대백과 사진의 구도와 특징을 보고 새로 그림(원본 이미지 붙이지 않음)
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../hs2'); sys.path.insert(0, H)
from hs2fig import _sv, E
from relic import _lab

BG = '<rect width="{w}" height="{h}" fill="#f6f1e6"/>'


def _bg(w, h, c='#f6f1e6'):
    return f'<rect width="{w}" height="{h}" fill="{c}"/>'


def bell(t=''):
    """성덕대왕신종(에밀레종, 771): 꼭대기 용뉴(용 모양 고리)와 음통(대롱), 어깨·입 둘레 띠, 몸통 4곳 비천상, 연꽃 당좌, 입 끝이 물결(8릉)"""
    b = _bg(240, 300)
    b += '<path d="M120,18 c-18,0 -26,10 -26,22 c0,8 6,14 14,14" fill="none" stroke="#3f5a4a" stroke-width="7" stroke-linecap="round"/>'   # 용뉴(용 몸)
    b += '<circle cx="96" cy="26" r="7" fill="#4f6b58" stroke="#2a3d30" stroke-width="2"/>'                                               # 용 머리
    b += '<rect x="130" y="10" width="14" height="46" rx="3" fill="#56725f" stroke="#2a3d30" stroke-width="2"/>'                          # 음통
    for y in (20, 32, 44): b += f'<line x1="130" y1="{y}" x2="144" y2="{y}" stroke="#2a3d30" stroke-width="1.4"/>'
    b += '<path d="M62,58 Q120,46 178,58 L188,80 Q196,190 210,262 Q120,276 30,262 Q44,190 52,80 Z" fill="#6f8d78" stroke="#2a3d30" stroke-width="3"/>'
    b += '<path d="M56,62 Q120,52 184,62 L188,84 Q120,74 52,84Z" fill="#5d7a66" stroke="#2a3d30" stroke-width="1.6"/>'                   # 어깨 띠(상대)
    for x in (66, 82, 158, 174): b += f'<rect x="{x-6}" y="86" width="12" height="30" fill="#5d7a66" stroke="#2a3d30" stroke-width="1.2"/>'  # 연곽
    b += '<path d="M34,246 Q120,258 206,246 L210,262 Q120,276 30,262Z" fill="#5d7a66" stroke="#2a3d30" stroke-width="1.6"/>'              # 하대
    for i in range(9):
        x = 30 + i * 22.5; b += f'<path d="M{x:.0f},262 q11,8 22,0" fill="none" stroke="#2a3d30" stroke-width="1.4"/>'
    # 비천상(무릎 꿇고 향로를 받든 천인) 단순화
    b += '<g stroke="#2a3d30" stroke-width="1.6" fill="#8ea996"><circle cx="92" cy="152" r="8"/><path d="M84,162 q8,22 24,26 q-12,4 -26,-4z"/>'
    b += '<path d="M100,170 q22,-10 40,-30 q-6,16 -30,40" fill="none"/><path d="M76,176 q-16,6 -24,-6" fill="none"/></g>'
    b += '<g stroke="#2a3d30" stroke-width="1.6" fill="#a9bfae"><circle cx="160" cy="196" r="12"/>'
    for k in range(8):
        a = k * math.pi / 4; b += f'<ellipse cx="{160+16*math.cos(a):.1f}" cy="{196+16*math.sin(a):.1f}" rx="5" ry="3" transform="rotate({k*45} {160+16*math.cos(a):.1f} {196+16*math.sin(a):.1f})"/>'
    b += '</g><text x="160" y="226" font-size="11" text-anchor="middle" fill="#2a3d30">당좌</text>'
    return _sv(240, 300 + (24 if t else 0), b + _lab(240, 322, t), 240)


def bangga(t=''):
    """금동 미륵보살 반가 사유상(삼국 시대): 왼발 내리고 오른발을 왼 무릎에 올림, 오른손 손끝을 뺨에, 머리에 보관, 둥근 대좌"""
    b = _bg(220, 300)
    c = 'fill="#c9a24a" stroke="#6b4f16" stroke-width="2.2"'
    b += f'<path d="M94,34 Q96,20 104,24 Q110,14 116,24 Q124,20 126,34 Z" {c}/>'                    # 낮은 삼산관(보관)
    b += f'<ellipse cx="110" cy="48" rx="16" ry="19" {c}/>'                                     # 얼굴
    b += '<path d="M103,48 q4,2 7,0 M114,48 q4,2 7,0" stroke="#6b4f16" stroke-width="1.4" fill="none"/><path d="M106,57 q4,3 8,0" stroke="#6b4f16" stroke-width="1.4" fill="none"/>'
    b += f'<path d="M100,66 Q86,74 84,100 Q82,130 92,150 L130,150 Q138,124 134,100 Q132,76 120,66Z" {c}/>'  # 상체
    b += f'<path d="M122,80 Q146,96 140,118 Q136,104 126,98 Z" {c}/>'                           # 오른팔 위
    b += f'<path d="M138,116 Q132,84 122,60 l-5,2 Q124,86 130,118 Z" {c}/>'                     # 팔이 뺨으로
    b += f'<path d="M86,104 Q70,130 80,152 L92,150 Q86,132 96,112Z" {c}/>'                     # 왼팔
    b += f'<path d="M90,150 Q70,156 66,170 L150,172 Q160,158 140,150Z" {c}/>'                  # 무릎 위 다리(가로)
    b += f'<path d="M140,160 q20,0 26,8 q-6,8 -24,4z" {c}/>'                                    # 오른발(무릎 위)
    b += f'<path d="M78,170 Q74,210 76,246 L98,246 Q98,206 100,172Z" {c}/>'                    # 내린 왼다리
    b += f'<ellipse cx="88" cy="252" rx="18" ry="6" {c}/>'                                      # 왼발 받침
    b += f'<path d="M104,170 L156,172 Q160,212 150,236 L108,236 Q100,206 104,170Z" fill="#b48d3a" stroke="#6b4f16" stroke-width="2"/>'  # 의자 대좌
    for y in (186, 202, 218): b += f'<path d="M106,{y} q24,6 50,0" stroke="#6b4f16" stroke-width="1.2" fill="none"/>'
    return _sv(220, 280 + (24 if t else 0), b + _lab(220, 302, t), 220)


def janggyeong(t=''):
    """팔만대장경판(합천 해인사): 직사각형 목판 양 끝에 마구리(각목), 세로 글자 줄, 위 오른쪽 경판 제목"""
    b = _bg(320, 190)
    b += '<rect x="40" y="40" width="240" height="110" fill="#b98d57" stroke="#5a3d1c" stroke-width="2.5"/>'
    b += '<rect x="22" y="34" width="22" height="122" fill="#8e6532" stroke="#5a3d1c" stroke-width="2.5"/><rect x="276" y="34" width="22" height="122" fill="#8e6532" stroke="#5a3d1c" stroke-width="2.5"/>'
    for i in range(22):
        x = 54 + i * 10
        for y0 in range(50, 140, 9): b += f'<rect x="{x}" y="{y0}" width="5" height="5" fill="#5a3d1c"/>'
    b += '<line x1="160" y1="40" x2="160" y2="150" stroke="#5a3d1c" stroke-width="1.2" stroke-dasharray="3 3"/>'
    return _sv(320, 190 + (24 if t else 0), b + _lab(320, 212, t), 320)


def panjeon(t=''):
    """해인사 장경판전: 긴 맞배지붕 건물, 벽 위아래 크기가 다른 살창(통풍)"""
    b = _bg(320, 180, '#e8f0f6') + '<rect y="150" width="320" height="30" fill="#c9b99a"/>'
    b += '<path d="M14,62 L160,30 L306,62 Z" fill="#5e5e5e" stroke="#333" stroke-width="2"/>'
    b += '<rect x="28" y="62" width="264" height="88" fill="#e9dcc0" stroke="#5a3d1c" stroke-width="2.4"/>'
    for i in range(8):
        x = 40 + i * 32
        b += f'<rect x="{x}" y="72" width="18" height="16" fill="#fff" stroke="#5a3d1c" stroke-width="1.5"/>'   # 위 작은 창
        b += f'<rect x="{x-3}" y="112" width="24" height="30" fill="#fff" stroke="#5a3d1c" stroke-width="1.5"/>'  # 아래 큰 창
        for k in range(1, 4): b += f'<line x1="{x+k*4.5:.1f}" y1="72" x2="{x+k*4.5:.1f}" y2="88" stroke="#5a3d1c"/><line x1="{x-3+k*6}" y1="112" x2="{x-3+k*6}" y2="142" stroke="#5a3d1c"/>'
    return _sv(320, 180 + (24 if t else 0), b + _lab(320, 202, t), 320)


def doengi(t=''):
    """덩이쇠(가야): 납작한 쇠판, 가운데가 잘록하고 양 끝이 넓음 — 여러 장을 겹쳐 묶음"""
    b = _bg(260, 170)
    for k, (dx, dy) in enumerate([(0, 0), (10, 22), (20, 44)]):
        b += (f'<path d="M{30+dx},{40+dy} L{90+dx},{52+dy} L{170+dx},{52+dy} L{230+dx},{40+dy} L{230+dx},{80+dy} L{170+dx},{68+dy} L{90+dx},{68+dy} L{30+dx},{80+dy}Z" '
              f'fill="#6d6560" stroke="#2d2724" stroke-width="2"/>')
        b += f'<path d="M{40+dx},{48+dy} l40,8" stroke="#8a807a" stroke-width="2"/>'
    return _sv(260, 150 + (24 if t else 0), b + _lab(260, 168, t), 260)


def houbowl(t=''):
    """호우명 그릇(경주 호우총, 415): 뚜껑 있는 청동 그릇, 꼭지, 바닥에 乙卯年國岡上廣開土地好太王壺杅十 글자"""
    b = _bg(320, 190)
    b += '<path d="M28,92 Q28,150 80,156 Q132,150 132,92 Z" fill="#7d8a6a" stroke="#3a4130" stroke-width="2.5"/>'
    b += '<path d="M22,92 Q80,48 138,92 Z" fill="#8f9c7a" stroke="#3a4130" stroke-width="2.5"/><circle cx="80" cy="56" r="7" fill="#8f9c7a" stroke="#3a4130" stroke-width="2"/>'
    b += '<line x1="22" y1="92" x2="138" y2="92" stroke="#3a4130" stroke-width="2"/><path d="M34,110 Q80,118 126,110" stroke="#3a4130" stroke-width="1.4" fill="none"/>'
    b += '<circle cx="236" cy="100" r="62" fill="#7d8a6a" stroke="#3a4130" stroke-width="2.5"/><circle cx="236" cy="100" r="54" fill="none" stroke="#3a4130" stroke-width="1.2"/>'
    cols = ['乙卯年國', '岡上廣開', '土地好太', '王壺杅十']
    for i, c in enumerate(cols):
        x = 263 - i * 18
        for j, ch in enumerate(c): b += f'<text x="{x}" y="{72+j*19}" font-size="15" text-anchor="middle" fill="#1f2418" font-weight="700">{ch}</text>'
    b += '<text x="236" y="182" font-size="12" text-anchor="middle" fill="#333">그릇 바닥 글자</text>'
    return _sv(320, 190 + (24 if t else 0), b + _lab(320, 212, t), 320)


def chilji(t=''):
    """칠지도(백제 → 왜, 일본 이소노카미 신궁): 칼몸 좌우로 가지 3개씩 엇갈려 + 끝 = 7개 날"""
    b = _bg(140, 300)
    b += '<path d="M70,12 L76,40 L76,270 L64,270 L64,40Z" fill="#6c6a62" stroke="#2c2b27" stroke-width="2"/>'
    for i, (y, s) in enumerate([(70, -1), (110, 1), (150, -1), (190, 1), (230, -1), (250, 1)]):
        if i >= 6: break
        if s < 0: b += f'<path d="M64,{y} L48,{y-6} L40,{y-30} L46,{y-30} L54,{y-12} L64,{y-8}Z" fill="#6c6a62" stroke="#2c2b27" stroke-width="1.8"/>'
        else: b += f'<path d="M76,{y} L92,{y-6} L100,{y-30} L94,{y-30} L86,{y-12} L76,{y-8}Z" fill="#6c6a62" stroke="#2c2b27" stroke-width="1.8"/>'
    b += '<rect x="62" y="270" width="16" height="22" fill="#4a3a2a"/>'
    return _sv(140, 296 + (24 if t else 0), b + _lab(140, 318, t), 140)


def sehando(t=''):
    """세한도(김정희, 1844): 가로로 긴 화면, 가운데 둥근 창 난 소박한 집, 왼쪽 늙은 소나무와 곧은 소나무, 오른쪽 잣나무 두 그루, 큰 여백, 오른쪽 위 '歲寒圖'"""
    b = _bg(360, 170, '#efe6cf')
    b += '<path d="M150,92 L190,70 L270,70 L270,92Z" fill="#d8ccb0" stroke="#4a3d2a" stroke-width="1.6"/><rect x="150" y="92" width="120" height="46" fill="#efe6cf" stroke="#4a3d2a" stroke-width="1.6"/>'
    b += '<circle cx="174" cy="112" r="9" fill="none" stroke="#4a3d2a" stroke-width="1.5"/><rect x="200" y="96" width="62" height="42" fill="none" stroke="#4a3d2a" stroke-width="1.2"/>'
    b += '<path d="M96,140 Q100,100 92,70 Q118,60 140,74 M92,70 Q70,62 58,78 M96,104 Q120,96 150,102" fill="none" stroke="#3b2f22" stroke-width="4" stroke-linecap="round"/>'  # 늙은 소나무
    for x, y in [(60, 76), (86, 62), (126, 70), (146, 100), (114, 96)]: b += f'<path d="M{x-14},{y} q14,-10 28,0 q-14,6 -28,0z" fill="#4b5a3a"/>'
    b += '<line x1="122" y1="140" x2="124" y2="54" stroke="#3b2f22" stroke-width="3"/><path d="M108,58 q16,-12 32,0 q-16,8 -32,0z" fill="#4b5a3a"/>'
    for x in (292, 314):
        b += f'<line x1="{x}" y1="140" x2="{x+2}" y2="66" stroke="#3b2f22" stroke-width="3"/>'
        for y in (70, 86, 102): b += f'<path d="M{x-12},{y} q14,-8 28,0 q-14,6 -28,0z" fill="#4b5a3a"/>'
    b += '<line x1="20" y1="140" x2="340" y2="140" stroke="#b8a985" stroke-width="1"/>'
    for i, ch in enumerate('歲寒圖'): b += f'<text x="336" y="{24+i*16}" font-size="14" text-anchor="middle" fill="#3b2f22" font-weight="700">{ch}</text>'
    b += '<rect x="318" y="20" width="10" height="10" fill="#b0302a"/>'
    return _sv(360, 160 + (24 if t else 0), b + _lab(360, 178, t), 360)


def inwang(t=''):
    """인왕제색도(정선, 1751): 비 갠 뒤 인왕산 — 화면 위쪽 큰 바위 봉우리를 진한 먹으로, 중턱 흰 안개, 아래 소나무 숲과 집"""
    b = _bg(320, 220, '#efe6cf')
    b += '<path d="M60,120 Q80,40 150,26 Q230,24 262,110 Q200,96 160,104 Q110,100 60,120Z" fill="#3e3a34" stroke="#22201c" stroke-width="2"/>'
    for x in range(90, 250, 18): b += f'<path d="M{x},{40+abs(x-160)//4} q4,30 -2,60" stroke="#5f5a52" stroke-width="3" fill="none"/>'
    b += '<path d="M20,128 Q90,110 160,124 Q230,112 300,128 Q240,144 160,138 Q80,146 20,128Z" fill="#fbf8f0" opacity=".95"/>'
    for i in range(16):
        x = 26 + i * 18; y = 160 + (i % 3) * 6
        b += f'<path d="M{x},{y+30} L{x},{y}" stroke="#3b2f22" stroke-width="2"/><path d="M{x-9},{y+6} q9,-10 18,0 q-9,6 -18,0z M{x-7},{y+14} q7,-8 14,0 q-7,5 -14,0z" fill="#3f4a32"/>'
    b += '<path d="M210,182 L226,172 L246,182 L246,196 L210,196Z" fill="#efe6cf" stroke="#3b2f22" stroke-width="1.5"/>'
    return _sv(320, 210 + (24 if t else 0), b + _lab(320, 230, t), 320)


def mongyu(t=''):
    """몽유도원도(안견, 1447): 두루마리 그림 — 왼쪽 아래 현실 세계(낮은 산), 오른쪽으로 갈수록 험한 바위산을 지나 복숭아꽃 핀 도원"""
    b = _bg(380, 170, '#e9dfc4')
    b += '<path d="M10,140 Q50,110 90,128 Q120,112 150,136 L150,150 L10,150Z" fill="#8a8a6a" stroke="#3b3a2a" stroke-width="1.5"/>'
    for x, h in [(170, 70), (200, 100), (230, 120), (255, 96), (280, 80)]:
        b += f'<path d="M{x-18},150 L{x-6},{150-h} L{x+4},{150-h+10} L{x+18},150Z" fill="#9a9478" stroke="#3b3a2a" stroke-width="1.6"/>'
    b += '<path d="M290,150 Q300,90 330,82 Q360,90 370,150Z" fill="#b3ad8c" stroke="#3b3a2a" stroke-width="1.6"/>'
    for x, y in [(310, 120), (326, 108), (340, 122), (352, 110), (322, 134), (344, 136)]:
        b += f'<circle cx="{x}" cy="{y}" r="5" fill="#e79aa6" stroke="#a5525e" stroke-width="1"/>'
    b += '<path d="M60,40 L120,40" stroke="#3b3a2a"/><text x="90" y="34" font-size="11" text-anchor="middle" fill="#3b3a2a">현실 세계 →</text><text x="330" y="70" font-size="11" text-anchor="middle" fill="#a5525e">복숭아꽃 도원</text>'
    return _sv(380, 160 + (24 if t else 0), b + _lab(380, 178, t), 380)


def myeongdong(t=''):
    """명동 성당(1898): 붉은 벽돌 고딕 양식, 가운데 높은 뾰족 종탑, 뾰족 아치 창"""
    b = _bg(240, 280, '#e8f0f6') + '<rect y="250" width="240" height="30" fill="#c9b99a"/>'
    b += '<path d="M120,14 L134,90 L106,90Z" fill="#6a6a6a" stroke="#333" stroke-width="2"/>'
    b += '<rect x="100" y="90" width="40" height="160" fill="#a5523a" stroke="#4a2418" stroke-width="2.4"/>'
    b += '<path d="M40,250 L40,140 L100,118 L100,250Z M200,250 L200,140 L140,118 L140,250Z" fill="#b05e44" stroke="#4a2418" stroke-width="2.4"/>'
    for x, y in [(112, 110), (112, 160)]: b += f'<path d="M{x},{y+30} L{x},{y+10} Q{x+8},{y} {x+16},{y+10} L{x+16},{y+30}Z" fill="#e8f0f6" stroke="#4a2418" stroke-width="1.6"/>'
    b += '<circle cx="120" cy="100" r="7" fill="#e8f0f6" stroke="#4a2418" stroke-width="1.5"/>'
    for x in (54, 76, 152, 174): b += f'<path d="M{x},230 L{x},180 Q{x+7},168 {x+14},180 L{x+14},230Z" fill="#e8f0f6" stroke="#4a2418" stroke-width="1.6"/>'
    b += '<path d="M108,250 L108,222 Q120,206 132,222 L132,250Z" fill="#5a3a2a"/><line x1="120" y1="2" x2="120" y2="16" stroke="#333" stroke-width="2"/><line x1="114" y1="7" x2="126" y2="7" stroke="#333" stroke-width="2"/>'
    for y in range(100, 250, 12): b += f'<line x1="100" y1="{y}" x2="140" y2="{y}" stroke="#8a4430" stroke-width=".6"/>'
    return _sv(240, 280 + (24 if t else 0), b + _lab(240, 302, t), 240)


def seokjo(t=''):
    """덕수궁 석조전(1910): 서양식 신고전주의 석조 건물, 가운데 세모 박공(삼각 지붕) 아래 이오니아식 기둥, 앞 계단"""
    b = _bg(320, 200, '#e8f0f6') + '<rect y="176" width="320" height="24" fill="#c9b99a"/>'
    b += '<rect x="20" y="70" width="280" height="96" fill="#ece8dc" stroke="#555" stroke-width="2"/>'
    b += '<path d="M96,70 L160,36 L224,70Z" fill="#e2ddcd" stroke="#555" stroke-width="2"/><circle cx="160" cy="58" r="6" fill="none" stroke="#555" stroke-width="1.4"/>'
    for i in range(7):
        x = 102 + i * 20
        b += f'<rect x="{x}" y="74" width="8" height="84" fill="#f6f3ea" stroke="#666" stroke-width="1.4"/><path d="M{x-3},78 q7,-8 14,0" fill="none" stroke="#666" stroke-width="1.4"/>'
    for x in (32, 56, 248, 272): b += f'<rect x="{x}" y="90" width="14" height="22" fill="#9fb3c8" stroke="#555"/><rect x="{x}" y="128" width="14" height="22" fill="#9fb3c8" stroke="#555"/>'
    for k in range(4): b += f'<rect x="{110-k*6}" y="{166+k*3}" width="{100+k*12}" height="3" fill="#d6d0bf" stroke="#888" stroke-width=".6"/>'
    return _sv(320, 190 + (24 if t else 0), b + _lab(320, 212, t), 320)


def lantern(t=''):
    """연등회: 등불을 밝혀 부처에게 복을 비는 행사 — 줄에 매단 연꽃등"""
    b = _bg(300, 150, '#1f2a44')
    b += '<path d="M10,30 Q150,60 290,30" stroke="#c9b27a" stroke-width="2" fill="none"/>'
    for i in range(6):
        x = 30 + i * 48; y = 30 + 30 * math.sin(math.pi * (x - 10) / 280) * 0.95
        col = ['#f2b5c4', '#f7d07a', '#f2b5c4', '#a8d58f', '#f7d07a', '#f2b5c4'][i]
        b += f'<line x1="{x}" y1="{y:.0f}" x2="{x}" y2="{y+14:.0f}" stroke="#c9b27a"/>'
        for k in range(5):
            a = -60 + k * 30; b += f'<ellipse cx="{x}" cy="{y+34:.0f}" rx="7" ry="18" fill="{col}" stroke="#7a3e4e" stroke-width="1" transform="rotate({a} {x} {y+44:.0f})"/>'
        b += f'<circle cx="{x}" cy="{y+40:.0f}" r="4" fill="#fff6c8"/>'
    return _sv(300, 150 + (24 if t else 0), b + _lab(300, 168, t), 300)
