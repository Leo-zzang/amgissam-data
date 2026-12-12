# 고3 윤리와 사상 전용 그림 (ethfig 확장). 모두 '<svg>' 문자열을 돌려준다.
import math
from ethfig import *


def soul3(hide=(), W=560, state=True):
    """플라톤 영혼 삼분설 ↔ 이상 국가 계급 ↔ 덕. hide에 든 말은 ㉠㉡… 로 가림."""
    rows = [('이성', '머리', '통치자 계급', '지혜', '#e3f2fd', BLU), ('기개', '가슴', '수호자(군인) 계급', '용기', '#fdecea', RED), ('욕구', '배', '생산자 계급', '절제', '#e8f5e9', GRN)]
    mk = iter('㉠㉡㉢㉣㉤㉥㉦㉧')
    nm = lambda s: next(mk) if s in hide else s
    H = 60 + 3 * 62 + 46
    b = R(4, 4, W - 8, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    cols = [(30, '영혼의 부분'), (190, '자리') , (290, '국가의 계급' if state else ''), (450, '덕')]
    for x, t in cols:
        if t: b += T(x + 50, 30, t, 13, NAVY, w='800')
    for i, (s, pos, cl, v, f, c) in enumerate(rows):
        y = 48 + i * 62
        b += R(30, y, 120, 46, f, c, 1.8, 10) + T(90, y + 23, nm(s), 16, c, w='800')
        b += T(240, y + 23, pos, 13, GRY, w='700')
        if state:
            b += R(290, y, 130, 46, '#fff', c, 1.4, 10) + T(355, y + 23, nm(cl), 13.5, INK, w='800')
        b += L(150 if not state else 420, y + 23, 448, y + 23, c, 1.6, 'k')
        b += R(450, y, 80, 46, f, c, 1.8, 23) + T(490, y + 23, nm(v), 16, c, w='800')
    b += R(150, H - 40, 260, 26, '#fff3c4', '#c9a227', 1.4, 13) + T(280, H - 27, '세 덕이 조화 → ' + nm('정의'), 13.5, INK, w='800')
    return svg(W, H, b)


def cave(W=560, labels=('㉠', '㉡')):
    """플라톤 동굴의 비유: 묶인 죄수-그림자-불-동굴 밖 태양."""
    H = 236
    b = R(4, 4, W - 8, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    b += P(f'M20,210 L20,40 Q200,20 380,40 L380,120 L470,60 L540,60 L540,210 Z', '#7a6a4a', 1.5, '#d7ccb4')
    b += R(26, 46, 350, 160, '#5d5246', 'none', 0, 4)
    b += R(36, 60, 18, 130, '#3c342c', 'none', 0, 2)  # 벽
    for i in range(3):
        y = 80 + i * 32
        b += P(f'M48,{y} q8,-10 16,0 q-8,10 -16,0', '#222', 1, '#222')  # 그림자
    b += T(90, 70, (labels[0] + ' ' if labels[0] else '') + '벽의 그림자', 12, '#ffe082', 'start', '800')
    for i in range(3):
        x = 110 + i * 34
        b += C(x, 160, 10, '#ffe0c2', '#6b4a2b', 1.2) + R(x - 10, 170, 20, 26, '#a1887f', '#6b4a2b', 1, 4)
        b += L(x - 14, 178, x + 14, 178, '#bdbdbd', 2.5)
    b += T(145, 222, '사슬에 묶인 죄수', 12, INK, w='800')
    b += R(230, 128, 120, 8, '#8d6e63', 'none', 0, 2) + T(290, 122, '담장 위 사물', 10.5, '#ffe082', w='700')
    b += P('M330,150 q10,-30 20,0 q-10,12 -20,0', '#ff7043', 1, '#ffb74d') + T(340, 170, '불', 12, '#ffe082', w='800')
    b += C(505, 36, 18, '#ffd54f', '#f9a825', 2) + T(505, 70, '태양', 12.5, NAVY, w='800') + (T(500, 86, '(' + labels[1] + ')', 11.5, NAVY, w='800') if labels[1] else '')
    b += P('M384,112 Q420,100 446,92', INK, 1.6, arrow='k') + T(470, 120, '동굴 밖 실재 세계', 11.5, INK, w='800')
    return svg(W, H, b)


def meanline(lack, mid, excess, W=560, hide_mid=False, title=None):
    """아리스토텔레스의 중용: 모자람 ─ 중용 ─ 지나침."""
    H = 120 if not title else 140; top = 0 if not title else 22
    b = R(4, 4, W - 8, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    if title: b += T(W / 2, 20, esc(title), 14, NAVY, w='800')
    y = top + 56
    b += L(50, y, W - 50, y, INK, 3)
    for x, s, c, lab in [(70, lack, BLU, '모자람'), (W / 2, '㉠' if hide_mid else mid, GRN, '중용(덕)'), (W - 70, excess, RED, '지나침')]:
        b += C(x, y, 9, c, c, 1) + R(x - 56, y - 44, 112, 28, '#fff', c, 1.6, 14) + T(x, y - 30, esc(s), 14, c, w='800') + T(x, y + 26, lab, 12, GRY, w='700')
    return svg(W, H, b)


def ring(items, center=None, W=420, H=None, hide=(), arrows=True, fs=13):
    """원형 순환 그림(12연기, 사성제 등). items 순서대로 시계 방향."""
    n = len(items); H = H or W
    cx, cy = W / 2, H / 2; R0 = min(W, H) / 2 - 52
    b = R(4, 4, W - 8, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    mk = iter('㉠㉡㉢㉣㉤㉥㉦㉧')
    pts = []
    for i, s in enumerate(items):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + R0 * math.cos(a), cy + R0 * math.sin(a); pts.append((x, y))
    if arrows:
        for i in range(n):
            a1 = -math.pi / 2 + 2 * math.pi * (i + 0.28) / n; a2 = -math.pi / 2 + 2 * math.pi * (i + 0.72) / n
            b += P(f'M{cx + R0 * math.cos(a1):.1f},{cy + R0 * math.sin(a1):.1f} A{R0},{R0} 0 0 1 {cx + R0 * math.cos(a2):.1f},{cy + R0 * math.sin(a2):.1f}', '#8a9ab5', 1.8, arrow='k')
    for (x, y), s in zip(pts, items):
        s2 = next(mk) if s in hide else s
        w = max(56, tw(s2, fs) + 18)
        b += R(x - w / 2, y - 16, w, 32, '#fff', NAVY, 1.6, 16) + T(x, y, esc(s2), fs, NAVY, w='800')
    if center:
        cl = wrap(center, 130, 14)
        for k, l in enumerate(cl):
            b += T(cx, cy - (len(cl) - 1) * 10 + k * 20, esc(l), 14, RED, w='800')
    return svg(W, H, b)


def wheel8(names=('정견', '정사유', '정어', '정업', '정명', '정정진', '정념', '정정'), hide=(), W=440):
    """팔정도 법륜(바퀴살 8개)."""
    H = W; cx = cy = W / 2; r = W / 2 - 92
    b = R(4, 4, W - 8, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    b += C(cx, cy, r, 'none', '#c9a227', 6) + C(cx, cy, 30, '#fff3c4', '#c9a227', 4) + T(cx, cy, '팔정도', 13, '#8a6d00', w='800')
    mk = iter('㉠㉡㉢㉣㉤㉥㉦㉧')
    for i, s in enumerate(names):
        a = -math.pi / 2 + 2 * math.pi * i / 8
        b += L(cx + 30 * math.cos(a), cy + 30 * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a), '#c9a227', 4)
        x, y = cx + (r + 38) * math.cos(a), cy + (r + 30) * math.sin(a)
        s2 = next(mk) if s in hide else s
        b += R(x - 36, y - 14, 72, 28, '#fff', NAVY, 1.4, 14) + T(x, y, s2, 13.5, NAVY, w='800')
    return svg(W, H, b)


def liqi(who='퇴계', hide=False, W=560):
    """퇴계 이기호발설 / 율곡 기발이승일도설 도식."""
    b = ''
    if who == '퇴계':
        H = 210
        b += R(4, 4, W - 8, H - 8, '#fffdf6', '#c9b98a', 1.4, 12) + T(W / 2, 24, '이기호발설(理氣互發說)', 15, NAVY, w='800')
        for k, (nm, first, then, c) in enumerate([('사단', '이(理)', '기(氣)', BLU), ('칠정', '기(氣)', '이(理)', RED)]):
            y = 52 + k * 74
            b += R(30, y, 110, 52, '#fff', c, 2, 10) + T(85, y + 26, nm, 17, c, w='800')
            b += L(144, y + 26, 196, y + 26, INK, 2, 'k')
            b += R(200, y, 140, 52, '#eaf1fb' if k == 0 else '#fdeeee', c, 1.6, 26) + T(270, y + 18, '㉠' if (hide and k == 0) else first + '가 발하고', 14, INK, w='800') + T(270, y + 38, '(발동 주체)', 11, GRY, w='600')
            b += L(344, y + 26, 386, y + 26, INK, 2, 'k')
            b += R(390, y, 150, 52, '#fff', c, 1.4, 10) + T(465, y + 18, ('㉡' if (hide and k == 1) else then) + '가 따르거나', 13, INK, w='800') + T(465, y + 38, '타는 것(수·승)', 12, INK, w='700')
        b += T(W / 2, 196, '사단 = 이발이기수지 / 칠정 = 기발이이승지', 12.5, '#5a6b85', w='700')
    else:
        H = 210
        b += R(4, 4, W - 8, H - 8, '#fffdf6', '#c9b98a', 1.4, 12) + T(W / 2, 24, '기발이승일도설(氣發理乘一途說)', 15, NAVY, w='800')
        b += R(40, 60, 150, 60, '#fdeeee', RED, 2, 30) + T(115, 84, '㉠' if hide else '기(氣)가 발하고', 14, INK, w='800') + T(115, 104, '(작용)', 11, GRY)
        b += L(194, 90, 250, 90, INK, 2, 'k')
        b += R(254, 60, 130, 60, '#eaf1fb', BLU, 2, 30) + T(319, 84, '이(理)가 탄다', 14, INK, w='800') + T(319, 104, '(근거)', 11, GRY)
        b += L(388, 90, 420, 90, INK, 2, 'k')
        b += R(424, 48, 110, 84, '#fff', NAVY, 1.6, 10) + T(479, 72, '칠정', 15, NAVY, w='800') + T(479, 94, '⊃ 사단', 14, BLU, w='800') + T(479, 114, '(칠포사)', 11, GRY)
        b += T(W / 2, 160, '모든 감정은 한 길(일도)로 발한다 · 이통기국', 13, NAVY, w='800')
        b += T(W / 2, 186, '사단은 칠정 가운데 선한 부분', 12.5, '#5a6b85', w='700')
    return svg(W, H, b)


def pairs(lefts, rights, links=None, W=560, titles=('', ''), fs=13.5):
    """짝 잇기 그림: 왼쪽 상자 → 오른쪽 상자. links=[(i,j)] (없으면 i→i)."""
    n = max(len(lefts), len(rights)); rh = 44
    top = 36 if any(titles) else 12
    H = top + n * (rh + 10) + 6
    b = R(4, 4, W - 8, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    lw = 200; rx = W - 20 - 230
    if any(titles):
        b += T(20 + lw / 2, 22, titles[0], 13, NAVY, w='800') + T(rx + 115, 22, titles[1], 13, NAVY, w='800')
    for i, s in enumerate(lefts):
        y = top + i * (rh + 10)
        b += R(20, y, lw, rh, '#eaf1fb', BLU, 1.6, 10) + T(20 + lw / 2, y + rh / 2, esc(s), fs, INK, w='800')
    for i, s in enumerate(rights):
        y = top + i * (rh + 10)
        b += R(rx, y, 230, rh, '#fff', NAVY, 1.4, 10) + T(rx + 115, y + rh / 2, esc(s), fs, INK, w='700')
    for i, j in (links or [(i, i) for i in range(min(len(lefts), len(rights)))]):
        b += L(20 + lw + 4, top + i * (rh + 10) + rh / 2, rx - 6, top + j * (rh + 10) + rh / 2, GRY, 1.8, 'k')
    return svg(W, H, b)


def ladder(steps, W=560, title=None, hide=()):
    """아래에서 위로 오르는 단계(키르케고르 실존 3단계, 플라톤 사랑의 사다리 등). steps는 아래→위."""
    n = len(steps); H = 30 + n * 58 + (24 if title else 0)
    top = 26 if title else 8
    b = R(4, 4, W - 8, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    if title: b += T(W / 2, 18, esc(title), 14, NAVY, w='800')
    mk = iter('㉠㉡㉢㉣㉤')
    for i, (nm, d) in enumerate(steps):
        k = n - 1 - i; y = top + k * 58; x = 30 + i * 60
        nm2 = next(mk) if nm in hide else nm
        b += R(x, y, 170, 44, ['#e3f2fd', '#e8f5e9', '#fff3e0', '#f3e5f5', '#fce4ec'][i % 5], NAVY, 1.6, 8) + T(x + 85, y + 22, esc(nm2), 15, NAVY, w='800')
        b += textblock(x + 182, y + 8, d, W - x - 210, 12.5, w='600')[0]
        if i < n - 1: b += L(x + 85, y - 2, x + 130, y - 12, INK, 2, 'k')
    return svg(W, H, b)


def quad(xl, yl, points, W=480, H=380):
    """사분면 그림: xl=('왼쪽','오른쪽'), yl=('아래','위'), points=[(x,y,라벨)] x,y∈[-1,1]."""
    cx, cy = W / 2, H / 2; sx = W / 2 - 60; sy = H / 2 - 50
    b = R(4, 4, W - 8, H - 8, '#fffdf6', '#c9b98a', 1.4, 12)
    b += L(40, cy, W - 40, cy, INK, 2, 'k') + L(cx, H - 30, cx, 30, INK, 2, 'k')
    b += T(44, cy + 18, esc(xl[0]), 12.5, BLU, 'start', '700') + T(W - 40, cy + 18, esc(xl[1]), 12.5, BLU, 'end', '700')
    b += T(cx + 8, H - 30, esc(yl[0]), 12.5, RED, 'start', '700') + T(cx + 8, 32, esc(yl[1]), 12.5, RED, 'start', '700')
    for x, y, lab in points:
        px, py = cx + sx * x, cy - sy * y
        b += C(px, py, 6, GOLD, '#b77b00', 1.5) + T(px, py - 16, esc(lab), 15, NAVY, w='800')
    return svg(W, H, b)
