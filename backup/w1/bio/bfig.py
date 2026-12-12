# 고3 생명과학(2022 개정) 그림 도우미 — sfig·sfig2(통합과학) 확장. 모든 함수는 svg 문자열을 돌려준다.
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'isc'))
from sfig2 import *  # noqa
from sfig2 import _ID  # noqa

HL = lambda s: s  # 자리표시


def _lab(nm, hide, alias):
    """hide에 있는 이름은 alias(A,B,…) 차례로 바꿔 보여 준다."""
    if nm in hide: return alias[list(hide).index(nm)] if isinstance(hide, (list, tuple)) else hide[nm]
    return nm


def lab(nm, hide):
    if isinstance(hide, dict): return hide.get(nm, nm)
    return nm


def gtext(g, W, H, xr, yr, items, title=False):
    """graph() 결과에 좌표값 기준 글자를 덧붙인다: items=[(x, y, 글, 색)]."""
    top = 38 if title else 14
    x0, y0, x1, y1 = 58, H - 42, W - 22, top + 12
    sx = lambda v: x0 + (x1 - x0) * (v - xr[0]) / (xr[1] - xr[0])
    sy = lambda v: y0 - (y0 - y1) * (v - yr[0]) / (yr[1] - yr[0])
    t = ''.join(T(sx(x), sy(y), esc(s_), 13, c, 'middle', '800').replace("dominant-baseline='middle'", "dominant-baseline='middle' paint-order='stroke' stroke='#fff' stroke-width='4'") for x, y, s_, c in items)
    return g[:g.rindex('</svg>')] + t + '</svg>'


# ---------------- Ⅰ 생명 시스템 ----------------
def atp(hide={}, W=540, H=170, split=True):
    """ATP 구조(아데닌-리보스-인산 3개)와 ATP → ADP + Pi + 에너지."""
    b = frame(W, H)
    b += R(20, 50, 80, 44, '#d6ecff', '#2f6fd1', 1.6, 8) + T(60, 72, lab('아데닌', hide), 13, NAVY, w='800')
    b += f"<polygon points='120,48 160,48 172,76 140,98 108,76' fill='#ffe7b3' stroke='#c9a227' stroke-width='1.6'/>" + T(140, 74, lab('리보스', hide), 12.5, NAVY, w='800')
    b += L(100, 72, 110, 72, INK, 2)
    for i in range(3):
        x = 200 + i * 52
        b += L(x - 28 if i == 0 else x - 34, 72, x - 18, 72, INK, 2.2 if i == 0 else 3.2)
        if i: b += T(x - 26, 58, '~', 16, RED, w='800')
        b += C(x, 72, 17, '#ffd1d1', RED, 1.6) + T(x, 73, 'P', 14, RED, w='800')
    b += L(170, 72, 182, 72, INK, 2)
    b += P('M20 110 L 120 110', '#2f6fd1', 1.2) + T(70, 124, lab('아데노신', hide), 12, BLU, w='800')
    b += T(330, 30, '고에너지 인산 결합(~)', 11.5, RED, 'end', '800')
    if split:
        b += L(330, 130, 380, 130, INK, 2, 'k') + T(355, 118, '분해', 11, GRY, w='700')
        b += T(20, 146, lab('ATP', hide), 15, NAVY, 'start', '800')
        b += T(390, 132, lab('ADP', hide) + ' + Pi + 에너지', 14, NAVY, 'start', '800')
        b += T(W - 14, 156, '방출된 에너지 → 생명 활동(근육 운동, 물질 합성, 발성 등)', 10.5, GRY, 'end', '700')
    return svg(W, H, b)


def resp(hide={}, W=560, H=200):
    """세포 호흡: 포도당 + 산소 → (미토콘드리아) → 이산화 탄소 + 물 + 에너지(ATP·열)."""
    b = frame(W, H)
    b += R(20, 40, 120, 40, '#fff4d6', '#c9a227', 1.4, 8) + T(80, 60, lab('포도당', hide), 13.5, NAVY, w='800')
    b += R(20, 110, 120, 40, '#e3f2fd', '#5c8fd6', 1.4, 8) + T(80, 130, lab('산소', hide), 13.5, NAVY, w='800')
    b += f"<ellipse cx='280' cy='95' rx='90' ry='46' fill='#ffd2b8' stroke='#c0582a' stroke-width='2'/>" + P('M205 95 q12,-22 24,0 t24,0 t24,0 t24,0 t24,0 t24,0', '#c0582a', 1.5)
    b += T(280, 150 + 8, lab('미토콘드리아', hide), 12.5, '#c0582a', w='800')
    b += L(142, 60, 196, 84, INK, 2, 'k') + L(142, 130, 196, 106, INK, 2, 'k')
    b += L(372, 80, 420, 50, INK, 2, 'k') + L(372, 95, 420, 95, INK, 2, 'k') + L(372, 110, 420, 140, INK, 2, 'k')
    b += T(430, 46, lab('이산화 탄소', hide), 13, NAVY, 'start', '800') + T(430, 95, lab('물', hide), 13, NAVY, 'start', '800')
    b += T(430, 140, lab('에너지', hide), 13, RED, 'start', '800')
    b += T(430, 162, '→ ' + lab('ATP', hide) + '(약 40%) + 열', 11, GRY, 'start', '700')
    b += T(280, 24, '세포 호흡(이화 작용, 발열 반응)', 13, NAVY, w='800')
    return svg(W, H, b)


def organs(hide={}, W=560, H=300):
    """기관계의 통합적 작용: 소화계·호흡계·순환계·배설계 + 조직 세포."""
    b = frame(W, H)
    box = lambda x, y, s, c: R(x, y, 120, 46, c, '#8a9ab5', 1.5, 10) + T(x + 60, y + 23, lab(s, hide), 14, NAVY, w='800')
    b += box(40, 30, '소화계', '#fff4d6') + box(400, 30, '호흡계', '#e3f2fd')
    b += box(220, 127, '순환계', '#ffe0e0') + box(40, 225, '배설계', '#efe7fb') + box(400, 225, '조직 세포', '#e9f7ef')
    b += L(130, 78, 225, 128, INK, 2, 'k') + T(150, 110, '영양소', 11, GRY, w='700')
    b += L(420, 78, 330, 126, BLU, 2, 'k') + T(395, 112, 'O₂', 12, BLU, w='800')
    b += L(300, 126, 400, 62, '#c0582a', 2, 'k') + T(330, 84, 'CO₂', 12, '#c0582a', w='800')
    b += L(230, 173, 150, 225, '#7a3fd1', 2, 'k') + T(160, 192, '요소 등 노폐물', 11, '#7a3fd1', w='700')
    b += L(330, 170, 410, 228, '#2e9d5b', 2, 'k') + L(400, 240, 336, 178, '#2e9d5b', 1.6, 'k') + T(410, 200, 'O₂·영양소 ↔ CO₂·노폐물', 10.5, '#2e9d5b', w='700')
    b += T(100, 290 - 4, '오줌', 11, GRY, w='700') + L(100, 271, 100, 282, GRY, 1.4)
    b += T(100, 14 + 2, '음식물', 11, GRY, w='700') + T(460, 16, '외부 공기', 11, GRY, w='700')
    return svg(W, H, b)


def nutrients(rows=None, W=560, H=190):
    """3대 영양소의 분해 산물과 노폐물."""
    rows = rows or [('탄수화물', 'C, H, O', 'CO₂, H₂O'), ('지방', 'C, H, O', 'CO₂, H₂O'), ('단백질', 'C, H, O, N', 'CO₂, H₂O, NH₃')]
    b = frame(W, H)
    for i, (a, e, w) in enumerate(rows):
        y = 26 + i * 52
        b += R(20, y, 120, 36, PAL[i], 'none', 0, 8) + T(80, y + 18, a, 13.5, '#fff', w='800')
        b += T(160, y + 18, e, 12, INK, 'start', '700') + L(250, y + 18, 300, y + 18, INK, 2, 'k') + T(310, y + 18, w, 13, NAVY, 'start', '800')
    b += T(W - 16, H - 12, 'NH₃(암모니아) → 간에서 요소로 → 콩팥에서 오줌으로', 11, '#7a3fd1', 'end', '700')
    return svg(W, H, b)


# ---------------- 생태계 ----------------
def ecosys(hide={}, W=560, H=250, arrows=True):
    b = frame(W, H)
    nm = lambda s: lab(s, hide)
    b += R(20, 30, 520, 118, '#f1f8e9', '#7cb342', 1.6, 10) + T(280, 20, nm('생물적 요인'), 13, '#33691e', w='800')
    for i, (s, ex, c) in enumerate([('생산자', '식물, 식물 플랑크톤', '#c8e6c9'), ('소비자', '초식·육식 동물', '#ffe0b2'), ('분해자', '세균, 곰팡이', '#d7ccc8')]):
        x = 38 + i * 168
        b += R(x, 48, 146, 80, c, '#8d9a7a', 1.3, 8) + T(x + 73, 78, nm(s), 14.5, NAVY, w='800') + T(x + 73, 104, ex, 11, INK, w='600')
    b += R(20, 190, 520, 48, '#e3f2fd', '#5c8fd6', 1.6, 10) + T(280, 214, nm('비생물적 요인') + ' (빛, 온도, 물, 토양, 공기)', 13.5, NAVY, w='800')
    if arrows:
        b += L(120, 188, 120, 152, BLU, 2.4, 'k') + T(132, 170, nm('작용'), 12.5, BLU, 'start', '800')
        b += L(440, 152, 440, 188, '#2e9d5b', 2.4, 'k') + T(452, 170, nm('반작용'), 12.5, '#2e9d5b', 'start', '800')
        b += L(186, 136, 204, 136, '#c0582a', 2, 'k') + L(352, 136, 370, 136, '#c0582a', 2, 'k') + T(280, 140, nm('상호 작용'), 11.5, '#c0582a', w='800')
    return svg(W, H, b)


def eflow(vals=None, hide={}, W=560, H=230):
    """에너지 흐름: 생산자 → 1차 → 2차 → 3차 소비자, 각 단계 호흡 열 손실 + 분해자."""
    vals = vals or [1000, 100, 15, 3]
    names = ['생산자', '1차 소비자', '2차 소비자', '3차 소비자']
    b = frame(W, H)
    b += T(40, 30, '빛에너지', 12, '#e6a100', w='800') + L(40, 40, 60, 66, '#e6a100', 2, 'k')
    for i, (n, v) in enumerate(zip(names, vals)):
        x = 30 + i * 132
        b += R(x, 70, 110, 50, PAL[i], 'none', 0, 8) + T(x + 55, 88, lab(n, hide), 12.5, '#fff', w='800') + T(x + 55, 106, f'{v}' if not isinstance(v, str) else v, 12.5, '#fff', w='800')
        if i < 3: b += L(x + 112, 95, x + 130, 95, INK, 2.2, 'k')
        b += L(x + 30, 68, x + 30, 40, RED, 1.6, 'r') + T(x + 34, 34, '열(호흡)', 10.5, RED, 'start', '700')
        b += L(x + 55, 122, x + 55 + (2 - i) * 40 + (i - 1.5) * 10, 172, '#8d6e63', 1.4, 'k')
    b += R(160, 174, 240, 36, '#d7ccc8', '#8d6e63', 1.3, 8) + T(280, 192, lab('분해자', hide) + ' (사체·배설물)', 12.5, NAVY, w='800')
    b += T(W - 14, H - 8, '단위: 상댓값', 10.5, GRY, 'end', '700')
    return svg(W, H, b)


def ncycle(hide={}, W=560, H=280):
    """질소 순환: 대기 N₂ ─질소 고정→ NH₄⁺ ─질산화→ NO₃⁻ → 식물(질소 동화) → 동물 → 분해 → NH₄⁺, NO₃⁻ ─탈질산화→ N₂."""
    b = frame(W, H, '#fbfdf7')
    nm = lambda s: lab(s, hide)
    b += R(170, 14, 220, 38, '#e3f2fd', '#5c8fd6', 1.5, 10) + T(280, 33, '대기 중의 질소(N₂)', 13.5, NAVY, w='800')
    b += R(30, 150, 120, 40, '#fff4d6', '#c9a227', 1.4, 8) + T(90, 170, '암모늄 이온(NH₄⁺)', 11.5, NAVY, w='800')
    b += R(220, 214, 120, 40, '#fff4d6', '#c9a227', 1.4, 8) + T(280, 234, '질산 이온(NO₃⁻)', 11.5, NAVY, w='800')
    b += R(420, 140, 110, 40, '#c8e6c9', '#2e7d32', 1.4, 8) + T(475, 160, '식물(단백질 등)', 11.5, NAVY, w='800')
    b += R(420, 70, 110, 40, '#ffe0b2', '#e65100', 1.4, 8) + T(475, 90, '동물', 12, NAVY, w='800')
    b += R(220, 110, 120, 40, '#d7ccc8', '#8d6e63', 1.4, 8) + T(280, 130, '사체·배설물', 12, NAVY, w='800')
    b += L(190, 52, 100, 148, BLU, 2, 'k') + T(150, 86, nm('질소 고정'), 12, BLU, 'end', '800') + T(150, 102, '(뿌리혹박테리아 등)', 10, GRY, 'end', '700')
    b += L(110, 192, 218, 228, '#c0582a', 2, 'k') + T(150, 232, nm('질산화'), 12, '#c0582a', 'end', '800') + T(150, 248, '(질산화 세균)', 10, GRY, 'end', '700')
    b += L(342, 228, 440, 182, '#2e7d32', 2, 'k') + T(410, 222, nm('질소 동화'), 12, '#2e7d32', 'start', '800')
    b += L(475, 138, 475, 112, INK, 2, 'k') + T(482, 126, '먹이', 10.5, GRY, 'start', '700')
    b += L(420, 100, 342, 124, '#8d6e63', 1.6, 'k') + L(420, 156, 342, 136, '#8d6e63', 1.6, 'k')
    b += L(220, 138, 152, 162, '#8d6e63', 2, 'k') + T(188, 178, nm('분해자'), 11, '#8d6e63', w='800')
    b += P('M300 212 Q 360 120 340 54', '#7a3fd1', 2, arrow='k') + T(368, 194, nm('탈질산화'), 12, '#7a3fd1', 'start', '800')
    b += L(152, 168, 418, 162, '#2e7d32', 1.2, 'k', dash='4 3')
    return svg(W, H, b)


def sizes(kind='S', W=420, H=240, K=True, marks=()):
    """개체군 생장 곡선: J(이론) / S(실제), 환경 저항, 환경 수용력."""
    j = curve(lambda x: min(10.6, 0.4 * math.exp(0.75 * x)), 0, 4.4, 40)
    s = curve(lambda x: 8 / (1 + 19 * math.exp(-0.75 * x)), 0, 10, 50)
    ser = []
    if kind in ('J', 'JS'): ser.append(('A' if 'AB' in marks else '이론적 생장 곡선', RED, j, 'dash'))
    if kind in ('S', 'JS'): ser.append(('B' if 'AB' in marks else '실제 생장 곡선', BLU, s))
    ar = [('#f0a83a', [(x, y) for x, y in s] + [(x, min(10.6, 0.4 * math.exp(0.42 * x))) for x, y in reversed(s) if x <= 7.8][:0])] if False else ()
    g = graph(ser, (0, 10.5), (0, 11), '시간', '개체 수', W, H, xt=[], yt=[8] if K else [], ytl=['K'] if K else None, hl=[8] if K else [], labpos='end')
    return g


def survive(W=420, H=250, named=True):
    """생존 곡선 Ⅰ·Ⅱ·Ⅲ형 (세로축 로그)."""
    one = [(0, 10), (5, 9.6), (7, 9), (8.6, 7), (9.4, 4), (10, 0.3)]
    two = [(0, 10), (10, 0.3)]
    three = [(0, 10), (0.8, 4), (2, 2), (5, 1.2), (10, 0.3)]
    n = ['Ⅰ형', 'Ⅱ형', 'Ⅲ형'] if named else ['A', 'B', 'C']
    g = graph([('', BLU, one), ('', GRN, two), ('', RED, three)], (0, 10.6), (0, 10.8), '상대 수명', '생존 개체 수(로그)', W, H, xt=[], yt=[])
    return gtext(g, W, H, (0, 10.6), (0, 10.8), [(6.2, 10.1, n[0], BLU), (5.4, 5.8, n[1], GRN), (2.6, 1.0, n[2], RED)])


def interact(kind, W=420, H=230, names=('A', 'B')):
    """두 종 상호 작용 그래프: 'comp'(경쟁 배타: 혼합 배양에서 B 소멸), 'pred'(포식-피식 주기), 'mutual'(상리 공생: 혼합 시 둘 다 증가)."""
    if kind == 'comp':
        a = curve(lambda x: 8 / (1 + 30 * math.exp(-1.0 * x)), 0, 12, 48)
        bb = curve(lambda x: max(0.15, 5 / (1 + 30 * math.exp(-1.2 * x)) * math.exp(-max(0, x - 5) * 0.35)), 0, 12, 48)
        return graph([(names[0], BLU, a), (names[1], RED, bb, 'dash')], (0, 12.5), (0, 10), '시간(일)', '개체 수', W, H, xt=[], yt=[], title='혼합 배양')
    if kind == 'pred':
        p = curve(lambda x: 5 + 3.2 * math.sin(x), 0, 12.4, 80)
        q = curve(lambda x: 3.2 + 1.8 * math.sin(x - 1.1), 0, 12.4, 80)
        return graph([(names[0] + '(피식자)', BLU, p), (names[1] + '(포식자)', RED, q, 'dash')], (0, 13), (0, 10), '시간', '개체 수', W, H, xt=[], yt=[])
    a = curve(lambda x: 9 / (1 + 25 * math.exp(-0.9 * x)), 0, 12, 48)
    bb = curve(lambda x: 7 / (1 + 25 * math.exp(-0.9 * x)), 0, 12, 48)
    return graph([(names[0], BLU, a), (names[1], RED, bb, 'dash')], (0, 12.5), (0, 10), '시간', '개체 수', W, H, xt=[], yt=[], title='함께 기를 때')


def quadrat(counts, W=560, H=210, title=None):
    """방형구 조사: counts={'A':[칸별 개체 수 4칸...]} → 4개 방형구에 기호로 그림."""
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    sym = {0: ('●', '#2e9d5b'), 1: ('▲', '#c0582a'), 2: ('■', '#2f6fd1'), 3: ('◆', '#7a3fd1')}
    keys = list(counts); top = 32 if title else 14
    for k in range(4):
        x = 16 + k * 134; b += R(x, top, 118, 118, '#fbfdf7', '#7a8a6a', 1.6, 2)
        import random; rnd = random.Random(k * 7 + 3)
        for si, sp in enumerate(keys):
            for _ in range(counts[sp][k]):
                b += T(x + 10 + rnd.random() * 98, top + 10 + rnd.random() * 98, sym[si][0], 13, sym[si][1], w='800')
        b += T(x + 59, top + 132, f'방형구 {"ⅠⅡⅢⅣ"[k]}', 11.5, NAVY, w='800')
    lg = '   '.join(f'{sym[i][0]} {sp}' for i, sp in enumerate(keys))
    b += T(W / 2, H - 14, lg, 12.5, INK, w='800')
    return svg(W, H, b)


# ---------------- 신경 ----------------
def neuron(hide={}, W=560, H=170, myelin=True, marks=()):
    b = frame(W, H)
    cx, cy = 90, 85
    for a in range(0, 360, 45):
        r = math.radians(a)
        if 150 < a < 210: continue
        x2, y2 = cx + 52 * math.cos(r), cy + 52 * math.sin(r)
        b += L(cx, cy, x2, y2, '#c0582a', 3) + L(x2, y2, x2 + 12 * math.cos(r + .5), y2 + 12 * math.sin(r + .5), '#c0582a', 2)
    b += C(cx, cy, 30, '#ffd2b8', '#c0582a', 2) + C(cx, cy, 11, '#b79bf0', '#7a3fd1', 1.4)
    b += L(120, cy, 470, cy, '#c0582a', 4)
    if myelin:
        for i in range(5): b += R(140 + i * 64, cy - 12, 52, 24, '#fff3b0', '#c9a227', 1.4, 11)
    for k in (-1, 0, 1): b += L(470, cy, 510, cy + k * 22, '#c0582a', 2.4) + C(512, cy + k * 22, 5, '#c0582a', 'none', 0)
    labs = [('가지 돌기', 60, 22), ('신경 세포체', 90, 150), ('축삭 돌기', 300, 128), ('말이집', 230, 40), ('랑비에 결절', 320, 40), ('축삭 돌기 말단', 505, 150)]
    for s, x, y in labs:
        if not myelin and s in ('말이집', '랑비에 결절'): continue
        b += T(x, y, lab(s, hide), 12, NAVY, w='800')
    if myelin and '랑비에 결절' not in hide: b += L(320, 48, 326, 76, GRY, 1, '')
    if myelin and '말이집' not in hide: b += L(230, 48, 230, 72, GRY, 1, '')
    for x, y, s in marks: b += tag(x, y, s, LBL, 13)
    b += L(150, 112, 260, 112, RED, 1.6, 'r') + T(160, 124, '흥분 이동', 10.5, RED, 'start', '700') if not marks else ''
    return svg(W, H, b)


def ap(W=440, H=260, marks=(), title=None, rest=-70, peak=35, under=-80, vl=()):
    """활동 전위 그래프(막전위 vs 시간)."""
    def f(t):
        if t < 1: return rest
        if t < 1.8: return rest + (peak - rest) * ((t - 1) / .8) ** 1.6
        if t < 3: return peak - (peak - under) * ((t - 1.8) / 1.2) ** 1.1
        return under + (rest - under) * (1 - math.exp(-(t - 3) * 1.6))
    pts = curve(f, 0, 6, 120)
    return graph([('', BLU, pts)], (0, 6.2), (-95, 50), '시간(ms)', '막전위(mV)', W, H, xt=[0, 1, 2, 3, 4, 5, 6], yt=[-80, -70, 0, 35] if peak == 35 else [-70, 0], hl=[0], marks=marks, title=title, vl=vl)


def nerve_axon(points, W=560, H=130, myelin=False, stim=None, labs=None):
    """축삭 위 지점 d₁… 표시: points=[(이름, cm)] 0~max, stim=자극 지점 cm."""
    b = frame(W, H); mx = max(p for _, p in points) or 1
    sx = lambda v: 40 + (W - 80) * v / mx
    b += R(24, 54, W - 48, 22, '#ffe0cc', '#c0582a', 1.6, 11)
    if myelin:
        for i in range(8): b += R(36 + i * (W - 72) / 8, 50, (W - 72) / 8 - 10, 30, '#fff3b0', '#c9a227', 1.2, 12)
    for nm, v in points:
        b += L(sx(v), 44, sx(v), 86, INK, 1.4) + T(sx(v), 34, nm, 13, NAVY, w='800') + T(sx(v), 100, f'{v} cm', 11, GRY, w='700')
    if stim is not None: b += L(sx(stim), 14, sx(stim), 48, RED, 2.2, 'r') + T(sx(stim) + 6, 16, '자극', 11.5, RED, 'start', '800')
    if labs: b += T(W / 2, H - 10, labs, 11, GRY, w='700')
    return svg(W, H, b)


def synapse(hide={}, W=520, H=230):
    b = frame(W, H)
    b += P('M20 60 L 200 60 Q 260 60 260 115 Q 260 170 200 170 L 20 170', '#c0582a', 2, '#ffe0cc')
    for x, y in ((210, 95), (228, 125), (205, 140), (232, 92), (190, 118)):
        b += C(x, y, 11, '#fff', '#7a3fd1', 1.4) + ''.join(C(x - 4 + k * 4, y + (k % 2) * 3 - 1, 1.8, '#7a3fd1', 'none', 0) for k in range(3))
    b += P('M310 40 Q 290 115 310 190 L 500 190 L 500 40 Z', '#2f6fd1', 2, '#e3f2fd')
    for y in (80, 110, 140, 165): b += R(298 + abs(115 - y) * .12, y - 7, 14, 14, '#2f6fd1', 'none', 0, 3)
    for x, y in ((272, 100), (280, 120), (275, 140), (286, 108)): b += C(x, y, 2.4, '#7a3fd1', 'none', 0)
    b += T(110, 115, lab('시냅스 이전 뉴런', hide), 13, NAVY, w='800') + T(410, 115, lab('시냅스 이후 뉴런', hide), 13, NAVY, w='800')
    b += T(205, 196, lab('시냅스 소포', hide), 11.5, '#7a3fd1', w='800') + T(282, 26, lab('시냅스 틈', hide), 11.5, INK, w='800')
    b += T(405, 210, lab('수용체', hide), 11.5, BLU, w='800') + T(110, 40, lab('축삭 돌기 말단', hide), 11.5, '#c0582a', w='800')
    b += T(282, 210, lab('신경 전달 물질', hide), 11, '#7a3fd1', w='800')
    b += L(60, 200, 150, 200, RED, 2, 'r') if not hide else ''
    return svg(W, H, b)


def sarc(hide={}, W=560, H=210, contracted=False, marks=(), lens=None):
    """근육 원섬유 마디(Z선~Z선): 액틴(가는), 마이오신(굵은) 필라멘트, A대·I대·H대. 수축하면 A대 그대로, I대·H대 짧아짐."""
    b = frame(W, H); mid = W / 2
    half = 180 if contracted else 220; z1, z2 = mid - half, mid + half
    act = 150; a1, a2 = mid - 110, mid + 110; h1, h2 = z1 + act, z2 - act
    for y in (66, 90, 114, 138): b += L(z1, y, h1, y, BLU, 2.6) + L(z2, y, h2, y, BLU, 2.6)
    for y in (78, 102, 126):
        b += R(a1, y - 4, 220, 8, '#e07b5a', '#a8432a', 1, 3)
        for k in list(range(-5, -1)) + list(range(2, 6)):
            dx = 4 if k > 0 else -4
            b += L(mid + k * 19, y - 4, mid + k * 19 + dx, y - 9, '#a8432a', 1.4) + L(mid + k * 19, y + 4, mid + k * 19 + dx, y + 9, '#a8432a', 1.4)
    b += L(z1, 52, z1, 152, INK, 3.4) + L(z2, 52, z2, 152, INK, 3.4) + T(z1, 42, 'Z선', 12, INK, w='800') + T(z2, 42, 'Z선', 12, INK, w='800')
    b += L(mid, 56, mid, 146, GRY, 1.2, dash='3 3')
    yb = 168
    b += L(a1, yb, a2, yb, '#a8432a', 1.8) + L(a1, yb - 5, a1, yb + 5, '#a8432a', 1.6) + L(a2, yb - 5, a2, yb + 5, '#a8432a', 1.6) + T(mid, yb + 13, lab('A대', hide), 12.5, '#a8432a', w='800')
    b += L(h1, 156, h2, 156, '#2e9d5b', 1.8) + L(h1, 151, h1, 161, '#2e9d5b', 1.4) + L(h2, 151, h2, 161, '#2e9d5b', 1.4) + T(h2 + 8, 156, lab('H대', hide), 12, '#2e9d5b', 'start', '800')
    b += L(z1, 194, a1, 194, BLU, 1.8) + L(z1, 189, z1, 199, BLU, 1.4) + L(a1, 189, a1, 199, BLU, 1.4) + T((z1 + a1) / 2, 182, lab('I대', hide), 12, BLU, w='800')
    b += T(W - 14, 20, lab('액틴', hide) + ' 필라멘트(가는, 파랑)  ' + lab('마이오신', hide) + ' 필라멘트(굵은, 주황)', 11, GRY, 'end', '700')
    for x, y, s_ in marks: b += tag(x, y, s_, LBL, 13)
    if lens: b += T(14, 20, lens, 11.5, NAVY, 'start', '800')
    return svg(W, H, b)


def brain(marks=None, named=False, W=380, H=260):
    """사람 뇌 옆모습(대뇌·간뇌·중간뇌·뇌교·연수·소뇌·척수)."""
    b = frame(W, H)
    b += P('M60 150 Q 40 60 150 36 Q 270 20 320 90 Q 340 140 300 160 Q 250 168 210 150 Q 150 172 100 168 Q 70 166 60 150 Z', '#b0413e', 1.8, '#f6c9c4')
    b += P('M120 70 q20,-14 40,0 M180 56 q18,-12 36,4 M240 64 q18,0 28,20 M110 110 q24,-10 44,4 M200 100 q20,-6 40,8', '#b0413e', 1.2)
    b += f"<ellipse cx='265' cy='182' rx='46' ry='28' fill='#e8b0a8' stroke='#b0413e' stroke-width='1.6'/>" + P('M232 176 q30,-8 62,6 M236 190 q28,-6 56,4', '#b0413e', 1)
    b += f"<ellipse cx='190' cy='138' rx='22' ry='14' fill='#f8e1a0' stroke='#c9a227' stroke-width='1.4'/>"
    b += R(184, 152, 26, 18, '#ffe7b3', '#c9a227', 1.3, 6) + R(186, 170, 28, 22, '#ffd59a', '#c9a227', 1.3, 8) + R(190, 192, 24, 26, '#f5c27a', '#c9a227', 1.3, 8) + R(193, 218, 18, 36, '#f0b060', '#c9a227', 1.3, 6)
    pos = {'대뇌': (130, 96), '간뇌': (190, 138), '중간뇌': (197, 161), '뇌교': (200, 181), '연수': (202, 205), '소뇌': (268, 184), '척수': (202, 240)}
    out = {'대뇌': (40, 40), '간뇌': (60, 128), '중간뇌': (60, 156), '뇌교': (60, 184), '연수': (60, 212), '소뇌': (340, 230), '척수': (60, 240)}
    for nm, (x, y) in pos.items():
        s = (marks or {}).get(nm) if marks else (nm if named else None)
        if s is None: continue
        ox, oy = out[nm]
        b += L(x, y, ox + (14 if ox < x else -14), oy, GRY, 1.1) + (tag(ox, oy, s, LBL, 13) if marks else T(ox, oy, s, 12, NAVY, 'middle', '800'))
    return svg(W, H, b, W)


def autonomic(rows=None, W=560, H=None, hide_tx=False):
    """자율 신경: 척수/뇌 → 신경절 이전 뉴런 → 신경절 → 신경절 이후 뉴런 → 기관. rows=[(이름, 이전 길이, 이후 길이, 이전 물질, 이후 물질)]."""
    rows = rows or [('A', 70, 200, '아세틸콜린', '노르에피네프린'), ('B', 220, 50, '아세틸콜린', '아세틸콜린')]
    H = H or 30 + 90 * len(rows)
    b = frame(W, H)
    b += R(14, 20, 56, H - 40, '#e7d9ff', '#7a3fd1', 1.4, 8) + T(42, H / 2, '중추', 12, NAVY, w='800')
    b += R(W - 84, 20, 70, H - 40, '#ffe0e0', RED, 1.4, 8) + T(W - 49, H / 2, '기관', 12, NAVY, w='800')
    for i, (nm, a, z, t1, t2) in enumerate(rows):
        y = 60 + i * 90
        x0 = 72; xe = W - 88
        b += T(x0 + 8, y - 22, nm, 14, LBL, 'start', '800')
        if a is None:
            b += L(x0, y, xe, y, '#c0582a', 3) + (T(xe - 4, y + 20, t2, 11, '#c0582a', 'end', '700') if not hide_tx else '')
            continue
        xg = x0 + a
        b += L(x0, y, xg - 8, y, BLU, 3) + C(xg, y, 9, '#ffe7b3', '#c9a227', 1.6) + L(xg + 10, y, xe, y, '#2e9d5b', 3, '')
        if not hide_tx:
            b += T(xg - 6, y + 20, t1, 11, BLU, 'end', '700') + T(xe - 4, y + 20, t2, 11, '#2e9d5b', 'end', '700')
        b += T(xg, y - 18, '신경절', 10.5, GRY, w='700')
    return svg(W, H, b)


def reflex(marks=None, W=520, H=240):
    """무릎 반사 경로: 수용기 → 감각 뉴런 → 척수(연합 뉴런) → 운동 뉴런 → 근육."""
    b = frame(W, H)
    b += C(420, 80, 54, '#f3e5f5', '#7a3fd1', 1.8) + P('M406 56 q14,24 0,48 M434 56 q-14,24 0,48', '#7a3fd1', 1.6) + T(420, 148, '척수(단면)', 12, NAVY, w='800')
    b += R(60, 150, 150, 46, '#ffd2b8', '#c0582a', 1.6, 20) + T(135, 210, '넓적다리 근육', 11.5, NAVY, w='800')
    b += L(60, 198, 60, 230, INK, 3) + L(210, 196, 220, 230, INK, 3) + T(40, 228, '무릎', 11, GRY, 'end', '700')
    b += P('M120 150 Q 200 40 380 70', BLU, 2.4, arrow='k') + P('M392 90 Q 260 130 170 160', RED, 2.4, arrow='r')
    b += C(268, 52, 6, BLU, 'none', 0)
    m = marks or {}
    b += (tag(230, 72, m['감각']) if '감각' in m else T(230, 60, '감각 뉴런', 12, BLU, w='800'))
    b += (tag(270, 140, m['운동']) if '운동' in m else T(280, 140, '운동 뉴런', 12, RED, w='800'))
    b += (tag(420, 80, m['연합']) if '연합' in m else T(420, 80, '연합', 11, '#7a3fd1', w='800'))
    b += T(80, 132, '고무망치 자극', 11, GRY, w='700') + L(110, 136, 96, 148, GRY, 1.4, 'k')
    return svg(W, H, b)


def feedback(hide={}, W=520, H=270, horm=('TRH', 'TSH', '티록신'), organs=('시상 하부', '뇌하수체 전엽', '갑상샘')):
    """음성 피드백: 시상 하부 → (TRH) → 뇌하수체 전엽 → (TSH) → 갑상샘 → 티록신 ⊣ 위로."""
    b = frame(W, H)
    for i, o in enumerate(organs):
        y = 20 + i * 86
        b += R(90, y, 170, 44, ['#e7d9ff', '#e3f2fd', '#ffe0e0'][i], '#8a9ab5', 1.5, 10) + T(175, y + 22, lab(o, hide), 14, NAVY, w='800')
        if i < 2:
            b += L(175, y + 46, 175, y + 84, INK, 2.2, 'k') + T(190, y + 66, lab(horm[i], hide), 13, BLU, 'start', '800') + T(160, y + 66, '촉진(+)', 10.5, GRY, 'end', '700')
    b += L(175, 222, 175, 250, INK, 2.2, 'k') + T(160, 240, lab(horm[2], hide), 13, RED, 'end', '800')
    b += P('M260 250 Q 460 230 440 130 Q 420 50 264 42', RED, 1.8, arrow='r') + P('M270 248 Q 380 200 266 128', RED, 1.4, arrow='r')
    b += T(462, 130, '억제(−)', 12, RED, 'start', '800') + T(330, 182, '억제(−)', 11, RED, w='800')
    b += T(W - 12, H - 8, '음성 피드백', 11, GRY, 'end', '700')
    return svg(W, H, b)


def glucose(W=440, H=250, meal=1, show=('혈당',), names=None):
    """식사 후 혈당·인슐린·글루카곤 농도 변화."""
    g = curve(lambda t: 100 + (60 * math.exp(-((t - meal - 1) / 0.9) ** 2) if t > meal else 0), 0, 6, 80)
    ins = curve(lambda t: 2 + (6 * math.exp(-((t - meal - 1.3) / 1.0) ** 2) if t > meal else 0), 0, 6, 80)
    glu = curve(lambda t: 6 - (3.6 * math.exp(-((t - meal - 1.3) / 1.1) ** 2) if t > meal else 0), 0, 6, 80)
    nm = names or {'혈당': '혈당', '인슐린': '인슐린', '글루카곤': '글루카곤'}
    ser = []; tx = []
    if '혈당' in show: ser.append(('', RED, [(x, y / 20) for x, y in g])); tx.append((meal + 1.0, 8.9, nm['혈당'], RED))
    if '인슐린' in show: ser.append(('', BLU, ins, 'dash')); tx.append((meal + 2.6, 6.2, nm['인슐린'], BLU))
    if '글루카곤' in show: ser.append(('', GRN, glu)); tx.append((meal + 1.4, 1.6, nm['글루카곤'], GRN))
    gg = graph(ser, (0, 6.3), (0, 10), '시간(시)', '농도(상댓값)', W, H, xt=[meal], xtl=['식사'], yt=[])
    return gtext(gg, W, H, (0, 6.3), (0, 10), tx)


def adh(W=420, H=240, kind='osm', names=None):
    """혈장 삼투압(또는 혈액량)에 따른 ADH 농도."""
    if kind == 'osm':
        pts = curve(lambda x: max(0.3, 0.3 + (x - 3) * 1.6), 0, 9, 40)
        return graph([('', BLU, [(x, min(y, 10)) for x, y in pts])], (0, 9.4), (0, 10.4), '혈장 삼투압', '혈중 ADH 농도', W, H, xt=[], yt=[])
    pts = curve(lambda x: 9.5 * math.exp(-x / 2.2) + 0.4, 0, 9, 40)
    return graph([('', BLU, pts)], (0, 9.4), (0, 10.4), '혈액량(혈압)', '혈중 ADH 농도', W, H, xt=[], yt=[])


def thermo(hide={}, W=560, H=200, cold=True):
    """체온 조절: 시상 하부 → 교감 신경/호르몬 → 열 발생↑·열 발산↓ (추울 때)."""
    if cold:
        st = ['체온 낮아짐 (추위)', lab('시상 하부', hide) + ' 감지', '열 발산 감소: 피부 혈관 수축(교감 신경)', '열 발생 증가: 근육 떨림, 티록신·에피네프린 분비 → 물질대사 촉진']
    else:
        st = ['체온 높아짐 (더위)', lab('시상 하부', hide) + ' 감지', '열 발산 증가: 피부 혈관 확장, 땀 분비', '열 발생 감소: 물질대사 억제']
    return flow(st, W=W, fs=12.5)


# ---------------- 방어 작용 ----------------
def antibody(W=260, H=220, hide={}):
    b = frame(W, H)
    c = '#2f6fd1'
    b += L(130, 200, 130, 120, c, 9) + L(130, 120, 70, 50, c, 9) + L(130, 120, 190, 50, c, 9)
    b += L(118, 200, 118, 126, '#90caf9', 5) + L(118, 126, 62, 62, '#90caf9', 5) + L(142, 126, 198, 62, '#90caf9', 5) + L(142, 126, 142, 200, '#90caf9', 5)
    b += C(66, 40, 13, '#ffe082', '#c9a227', 1.6) + C(194, 40, 13, '#ffe082', '#c9a227', 1.6)
    b += T(130, 22, lab('항원 결합 부위', hide), 12, RED, w='800') + L(100, 26, 76, 34, RED, 1.2) + L(160, 26, 184, 34, RED, 1.2)
    b += T(200, 182, lab('항체', hide), 13, NAVY, w='800')
    return svg(W, H, b, W)


def immune(W=440, H=250, second=True, marks=(), names=('1차 주사', '2차 주사')):
    """항원 주사 후 혈중 항체 농도: 1차 반응(느리고 적음) → 2차 반응(빠르고 많음)."""
    def f(t):
        y = 0.15
        if t > 1: y += 2.6 * math.exp(-((t - 3.2) / 1.1) ** 2) * (1 if t < 3.2 else 1) if t < 3.2 else 2.6 * math.exp(-((t - 3.2) / 2.2) ** 2)
        if second and t > 6: y += 8.2 * (1 - math.exp(-(t - 6) * 1.6)) * math.exp(-max(0, t - 7.4) * 0.35)
        return y
    pts = curve(f, 0, 11, 120)
    return graph([('', BLU, pts)], (0, 11.4), (0, 10), '시간(주)', '혈중 항체 농도', W, H, xt=[1, 6] if second else [1], xtl=list(names) if second else [names[0]], yt=[], marks=marks, vl=[1, 6] if second else [1])


def defense(hide={}, W=560, H=230):
    """특이적 방어: 대식세포(항원 제시) → 보조 T 림프구 → B 림프구 → 형질 세포(항체) / 기억 세포, 세포독성 T 림프구."""
    b = frame(W, H)
    def nd(x, y, s, c): return R(x - 62, y - 20, 124, 40, c, '#8a9ab5', 1.4, 18) + T(x, y, lab(s, hide), 12.5, NAVY, w='800')
    b += nd(80, 60, '대식세포', '#fff4d6') + nd(240, 60, '보조 T 림프구', '#e3f2fd') + nd(410, 60, 'B 림프구', '#e9f7ef')
    b += nd(410, 160, '형질 세포', '#ffe0e0') + nd(240, 160, '기억 세포', '#efe7fb') + nd(80, 160, '세포독성 T 림프구', '#e0f7fa')
    b += L(144, 60, 176, 60, INK, 2, 'k') + T(160, 44, '항원 제시', 10, GRY, w='700')
    b += L(304, 60, 346, 60, INK, 2, 'k') + T(325, 44, '활성화', 10, GRY, w='700')
    b += L(410, 82, 410, 138, INK, 2, 'k') + L(372, 80, 290, 140, INK, 1.6, 'k')
    b += T(480, 200, '항체 생성 → 체액성 면역', 11, RED, 'end', '800') + L(200, 80, 110, 140, INK, 1.6, 'k') + T(80, 200, '감염 세포 제거(세포성 면역)', 10.5, '#00838f', w='800')
    return svg(W, H, b)


def blood(rows, W=520, sera=('항 A 혈청', '항 B 혈청'), title=None):
    """ABO 혈액형 응집 반응 표: rows=[(이름, [응집 여부 bool,...])] → ○(응집)/×."""
    head = ['혈액'] + list(sera)
    return compare(head, [[nm] + ['응집 ○' if x else '응집 ×' for x in r] for nm, r in rows], title=title)


# ---------------- 염색체·세포 분열 ----------------
def chrom(hide={}, W=520, H=220):
    """염색체 구조: 염색 분체 2개, 동원체, 뉴클레오솜(DNA+히스톤)."""
    b = frame(W, H)
    for dx in (-14, 14):
        b += R(110 + dx - 10, 30, 20, 76, '#b79bf0', '#7a3fd1', 1.4, 10) + R(110 + dx - 10, 116, 20, 86, '#b79bf0', '#7a3fd1', 1.4, 10)
    b += C(110, 111, 8, '#7a3fd1', 'none', 0)
    b += L(150, 111, 178, 111, GRY, 1.2) + T(184, 111, lab('동원체', hide), 12.5, NAVY, 'start', '800')
    b += L(80, 60, 60, 60, GRY, 1.2) + T(54, 60, lab('염색 분체', hide), 12.5, NAVY, 'end', '800')
    b += L(124, 170, 270, 150, GRY, 1, dash='3 3')
    for i in range(5):
        x = 290 + i * 44
        b += C(x, 150, 14, '#ffd59a', '#c9a227', 1.4)
        if i < 4: b += P(f'M{x+14},150 q8,-14 16,0', BLU, 2)
    b += P('M276 150 q-4,-12 0,-20 M290 136 q14,-4 14,14 q0,18 -14,14', BLU, 2)
    b += T(380, 186, lab('뉴클레오솜', hide), 12.5, NAVY, w='800') + T(290, 122, lab('히스톤', hide), 11.5, '#c9a227', w='800') + T(470, 122, lab('DNA', hide), 12, BLU, w='800')
    return svg(W, H, b)


def _chr(x, y, ln, col, dup=True, w=8, lab_=None, cen=0.4, hl=None):
    s = ''
    if dup:
        for dx in (-w * 0.62, w * 0.62):
            s += R(x + dx - w / 2, y - ln / 2, w, ln, col, '#333', 0.8, w / 2)
        s += C(x, y - ln / 2 + ln * cen, w * 0.5, '#333', 'none', 0)
    else:
        s += R(x - w / 2, y - ln / 2, w, ln, col, '#333', 0.8, w / 2) + C(x, y - ln / 2 + ln * cen, w * 0.42, '#333', 'none', 0)
    if lab_: s += T(x + w * 1.6, y - ln / 2 + 6, lab_, 11, INK, 'start', '800')
    return s


def cells(items, W=None, H=170, r=58):
    """세포 여러 개: items=[(라벨, [(길이, 색, 복제여부, 유전자표시), ...])] → 원 안에 염색체."""
    n = len(items); W = W or min(560, 20 + n * (2 * r + 22)); b = frame(W, H)
    cw = (W - 20) / n
    for i, (lb, chs) in enumerate(items):
        cx, cy = 10 + cw * i + cw / 2, 76
        b += C(cx, cy, r, '#fffaf0', '#c9a227', 1.8)
        m = len(chs); gap = min(24, (2 * r - 24) / max(m, 1))
        for j, ch in enumerate(chs):
            ln, col, dup = ch[0], ch[1], ch[2]
            g = ch[3] if len(ch) > 3 else None
            x = cx - gap * (m - 1) / 2 + j * gap
            b += _chr(x, cy, ln, col, dup, 7, None)
            if g: b += T(x, cy + ln / 2 + 10, g, 11, RED, w='800')
        b += T(cx, H - 14, lb, 13, NAVY, w='800')
    return svg(W, H, b)


def karyo(sex='XY', extra=None, W=560, H=230, title=None):
    """핵형 그림(간단): 22쌍 상염색체 + 성염색체. extra=번호(21 등)면 그 번호 3개."""
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    top = 40 if title else 22
    for k in range(23):
        row, col = divmod(k, 8)
        x = 30 + col * 66; y = top + row * 64
        ln = max(14, 44 - k * 1.3) if k < 22 else 30
        n = 3 if (extra and k + 1 == extra) else 2
        if k < 22:
            for t in range(n): b += _chr(x + t * 16, y + 26, ln, '#b79bf0', True, 6)
            b += T(x + 8 + (n - 2) * 8, y + 56, str(k + 1), 10.5, GRY, w='700')
        else:
            pair = list(sex)
            for t, s in enumerate(pair):
                b += _chr(x + t * 16, y + 26, 30 if s == 'X' else 14, '#f48fb1' if s == 'X' else '#90caf9', True, 6)
            b += T(x + 8 + (len(pair) - 2) * 8, y + 56, '성염색체', 10.5, RED, w='700')
    return svg(W, H, b)


def cycle(hide={}, W=300, H=240, marks=None):
    """세포 주기 원: G₁ → S → G₂ → M(분열기)."""
    b = frame(W, H); cx, cy, r = W / 2, H / 2 + 4, 86
    seg = [('G₁기', 0, 150, '#c8e6c9'), ('S기', 150, 260, '#bbdefb'), ('G₂기', 260, 315, '#ffe0b2'), ('M기', 315, 360, '#f8bbd0')]
    for nm, a, z, col in seg:
        a1, a2 = math.radians(a - 90), math.radians(z - 90)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1); x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        lg = 1 if z - a > 180 else 0
        b += f"<path d='M{cx},{cy} L{x1:.1f},{y1:.1f} A{r},{r} 0 {lg} 1 {x2:.1f},{y2:.1f} Z' fill='{col}' stroke='#fff' stroke-width='2'/>"
        am = math.radians((a + z) / 2 - 90)
        s = (marks or {}).get(nm, lab(nm, hide))
        b += T(cx + r * 0.62 * math.cos(am), cy + r * 0.62 * math.sin(am), s, 12.5 if len(s) < 5 else 10.5, NAVY, w='800')
    b += C(cx, cy, 26, '#fff', 'none', 0) + T(cx, cy, '간기', 11, GRY, w='800')
    b += P(f'M{cx+r+10},{cy-20} A{r+10},{r+10} 0 0 1 {cx+r-4},{cy+40}', INK, 1.6, arrow='k')
    return svg(W, H, b, W)


def dnaplot(kind='meiosis', W=440, H=240, marks=(), unit='세포 1개당 DNA 상대량'):
    """세포 1개당 DNA 양 변화: 'mitosis' 2→4→2 / 'meiosis' 2→4→2→1."""
    if kind == 'mitosis': pts = [(0, 2), (1, 2), (2, 4), (4, 4), (4, 2), (6, 2)]
    else: pts = [(0, 2), (1, 2), (2, 4), (4, 4), (4, 2), (6, 2), (6, 1), (8, 1)]
    xm = pts[-1][0]
    return graph([('', BLU, pts)], (0, xm + 0.3), (0, 4.8), '시간', unit, W, H, xt=[], yt=[1, 2, 4], marks=marks)


def homolog(genes=(('A', 'a'), ('B', 'b')), W=300, H=200, dup=True, title=None):
    """상동 염색체 한 쌍 + 대립유전자 표시."""
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    for i, col in enumerate(('#90caf9', '#f48fb1')):
        x = 110 + i * 80
        b += _chr(x, 110, 140, col, dup, 12)
        for k, g in enumerate(genes):
            y = 60 + k * 44
            b += L(x - 16, y, x + 16, y, '#333', 2.2) + T(x + (26 if i else -26), y, g[i], 14, RED, w='800')
    b += T(W / 2, H - 10, '상동 염색체(부계 ─ 모계)', 11, GRY, w='700')
    return svg(W, H, b, W)


# ---------------- 진화·분류 ----------------
def phylo(tree, W=520, H=None, marks=None, title=None, leafw=None):
    """계통수: tree = 중첩 튜플 ('A', ('B', 'C')) — 오른쪽 끝에 잎. marks={분기 번호: 글} (깊이우선 순 번호)."""
    leaves = []
    def walk(t):
        if isinstance(t, str): leaves.append(t); return
        for c in t: walk(c)
    walk(tree)
    n = len(leaves); H = H or 40 + n * 34 + (20 if title else 0)
    top = 34 if title else 16
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    def depth(t): return 0 if isinstance(t, str) else 1 + max(depth(c) for c in t)
    D = depth(tree); xR = W - (leafw or 150); x0 = 30
    sx = lambda d: x0 + (xR - x0) * d / D
    cnt = [0]; out = ['']; k = [0]
    def draw(t, d):
        if isinstance(t, str):
            y = top + 12 + leaves.index(t) * 34
            return y
        ys = [draw(c, d + 1) for c in t]
        x = sx(d)
        out[0] += L(x, min(ys), x, max(ys), INK, 2)
        for c, y in zip(t, ys):
            xe = xR if isinstance(c, str) else sx(d + 1)
            out[0] += L(x, y, xe, y, INK, 2)
        k[0] += 1
        if marks and k[0] in marks: out[0] += tag(x, (min(ys) + max(ys)) / 2, marks[k[0]], LBL, 12)
        return (min(ys) + max(ys)) / 2
    y = draw(tree, 0); out[0] += L(x0 - 14, y, x0, y, INK, 2)
    b += out[0]
    for i, s in enumerate(leaves): b += T(xR + 8, top + 12 + i * 34, s, 13, NAVY, 'start', '800')
    return svg(W, H, b)


def ranks(hide={}, W=560, H=110):
    nm = ['종', '속', '과', '목', '강', '문', '계', '역']
    b = frame(W, H); w = (W - 40) / 8
    for i, s in enumerate(nm):
        x = 20 + i * w
        b += R(x + 4, 30, w - 8, 40, PAL[i % 7], 'none', 0, 8) + T(x + w / 2, 50, lab(s, hide), 15, '#fff', w='800')
    b += L(30, 86, W - 30, 86, INK, 2, 'k') + T(W / 2, 100, '작은 단위 → 큰 단위 (상위 분류 단계)', 11.5, GRY, w='700')
    return svg(W, H, b)


def dots(groups, W=560, H=170, title=None):
    """집단 구슬 그림: groups=[(라벨, [(개수, 색)...])] — 유전적 부동·병목 효과·창시자 효과."""
    n = len(groups); cw = (W - 20) / n
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    import random
    for i, (lb, cs) in enumerate(groups):
        cx = 10 + cw * i + cw / 2; top = 34 if title else 16
        b += R(cx - cw / 2 + 10, top, cw - 20, H - top - 34, '#f7f9fc', '#9aa8c0', 1.3, 12)
        rnd = random.Random(i * 13 + 1); pts = []
        tot = sum(c for c, _ in cs)
        cols = [col for c, col in cs for _ in range(c)]; rnd.shuffle(cols)
        per = max(1, int((cw - 40) // 17))
        for k, col in enumerate(cols):
            r_, c_ = divmod(k, per)
            b += C(cx - cw / 2 + 26 + c_ * 17, top + 14 + r_ * 17, 6.5, col, '#555', 0.8)
        b += T(cx, H - 14, lb, 12.5, NAVY, w='800')
    return svg(W, H, b)


def key(rows, W=560, fs=12.5, title=None):
    """분류 기준표(검색표) → HTML 표: rows=[(기준, 예 쪽, 아니요 쪽)]."""
    return compare(['분류 기준', '예', '아니요'], rows, title=title)


def flasks(items, W=560, H=220):
    """호흡 측정 장치: items=[(라벨, 내용물 글, KOH 있음?, 잉크 이동 'L'|'0')] — 플라스크 + 유리관 잉크 방울."""
    n = len(items); cw = W / n; b = frame(W, H)
    for i, (lb, txt, koh, mv) in enumerate(items):
        cx = cw * i + cw / 2
        b += P(f'M{cx-14},60 L{cx-14},86 L{cx-52},160 Q{cx-56},172 {cx-44},172 L{cx+44},172 Q{cx+56},172 {cx+52},160 L{cx+14},86 L{cx+14},60', INK, 2, '#f7fbff')
        b += R(cx - 18, 50, 36, 12, '#a1887f', '#6d4c41', 1, 3)
        b += L(cx, 50, cx, 34, '#90a4ae', 4) + L(cx, 34, cx + cw / 2 - 14, 34, '#90a4ae', 4)
        ix = cx + cw / 2 - 30 if mv == '0' else cx + 40
        b += R(ix, 30, 12, 8, RED, 'none', 0, 3)
        if mv == 'L': b += L(cx + 80, 22, cx + 48, 22, RED, 1.6, 'r')
        for k in range(9): b += f"<ellipse cx='{cx-30+(k%5)*14}' cy='{162-(k//5)*10}' rx='6' ry='4' fill='#e6c27a' stroke='#a07a2a' stroke-width='1'/>" if '씨' in txt else ''
        if koh: b += R(cx - 10, 96, 20, 30, '#e1f5fe', '#0288d1', 1.4, 3) + T(cx + 14, 112, 'KOH', 10.5, '#0288d1', 'start', '800')
        b += T(cx, 194, esc(lb), 13, NAVY, w='800') + T(cx, 210, esc(txt), 10.5, GRY, w='700')
    return svg(W, H, b)


def ps_resp(hide={}, W=560, H=210):
    """광합성(엽록체) ↔ 세포 호흡(미토콘드리아) 물질·에너지 순환."""
    b = frame(W, H)
    b += f"<ellipse cx='120' cy='105' rx='80' ry='44' fill='#c8e6c9' stroke='#2e7d32' stroke-width='2'/>" + T(120, 105, lab('엽록체', hide), 14, NAVY, w='800')
    b += f"<ellipse cx='440' cy='105' rx='80' ry='44' fill='#ffd2b8' stroke='#c0582a' stroke-width='2'/>" + T(440, 105, lab('미토콘드리아', hide), 14, NAVY, w='800')
    b += P('M200 86 Q 280 40 360 86', INK, 2, arrow='k') + T(280, 42, lab('포도당', hide) + ' + ' + lab('O₂', hide), 13, NAVY, w='800')
    b += P('M360 124 Q 280 170 200 124', INK, 2, arrow='k') + T(280, 170, lab('CO₂', hide) + ' + ' + lab('H₂O', hide), 13, NAVY, w='800')
    b += T(120, 30, '빛에너지 → ' + lab('광합성', hide), 12, '#2e7d32', w='800') + T(440, 30, lab('세포 호흡', hide) + ' → ATP + 열', 12, '#c0582a', w='800')
    b += T(120, 175, '(동화 작용, 흡열)', 11, GRY, w='700') + T(440, 175, '(이화 작용, 발열)', 11, GRY, w='700')
    return svg(W, H, b)


def ccycle(hide={}, W=560, H=260):
    """탄소 순환(생태계): 대기 CO₂ ─광합성→ 생산자 → 소비자 → 사체·배설물 → 분해자, 호흡·연소 → CO₂."""
    b = frame(W, H, '#f8fbff'); nm = lambda s: lab(s, hide)
    bx_ = lambda x, y, s, c: R(x - 62, y - 20, 124, 40, c, '#7a8a9a', 1.4, 10) + T(x, y, s, 12.5, NAVY, w='800')
    b += bx_(280, 34, '대기 중 CO₂', '#cfe6fb') + bx_(90, 150, nm('생산자'), '#c8e6c9') + bx_(280, 150, nm('소비자'), '#ffe0b2')
    b += bx_(470, 150, nm('분해자'), '#d7ccc8') + bx_(470, 236, '화석 연료', '#e0e0e0') + bx_(280, 236, '사체·배설물', '#f5f5f5')
    b += L(230, 52, 110, 128, '#2e7d32', 2.2, 'k') + T(140, 80, nm('광합성'), 12.5, '#2e7d32', 'end', '800')
    b += L(128, 140, 210, 92, RED, 1.6, 'r') + L(280, 128, 280, 56, RED, 1.6, 'r') + L(450, 128, 340, 54, RED, 1.6, 'r')
    b += T(196, 120, nm('호흡'), 11.5, RED, w='800') + T(292, 96, nm('호흡'), 11.5, RED, 'start', '800') + T(420, 84, nm('호흡'), 11.5, RED, 'start', '800')
    b += L(154, 150, 216, 150, INK, 2, 'k') + T(185, 140, '먹이', 10.5, GRY, w='700')
    b += L(120, 172, 220, 226, '#8d6e63', 1.4, 'k') + L(280, 172, 280, 214, '#8d6e63', 1.4, 'k') + L(344, 236, 406, 172, '#8d6e63', 1.6, 'k')
    b += P('M530 220 Q 560 120 344 30', '#555', 1.6, arrow='k') + T(540, 110, nm('연소'), 11.5, '#555', 'end', '800')
    return svg(W, H, b)


def agepyr(kinds=('발전형', '안정형', '쇠퇴형'), W=560, H=200, names=None):
    """연령 피라미드 3종: 발전형(아래 넓음)·안정형·쇠퇴형(아래 좁음)."""
    prof = {'발전형': [10, 8.4, 6.8, 5.2, 3.6, 2.2, 1], '안정형': [7, 7, 6.8, 6.5, 6, 4.4, 2.4], '쇠퇴형': [4, 5, 6, 6.6, 6.4, 5.4, 3.6]}
    n = len(kinds); cw = W / n; b = frame(W, H)
    for i, k in enumerate(kinds):
        cx = cw * i + cw / 2
        for j, v in enumerate(prof[k]):
            y = H - 46 - j * 18; w = v * (cw - 40) / 20
            b += R(cx - w, y, w, 15, '#90caf9', '#fff', 1, 1) + R(cx, y, w, 15, '#f48fb1', '#fff', 1, 1)
        b += L(cx, 22, cx, H - 30, GRY, 1, dash='3 3') + T(cx, H - 16, (names[i] if names else k), 13, NAVY, w='800')
        b += T(cx - (cw - 40) / 4, 26, '수컷', 10, BLU, w='700') + T(cx + (cw - 40) / 4, 26, '암컷', 10, '#c2185b', w='700')
    b += T(14, H - 40, '생식 전', 9.5, GRY, 'start', '700') + T(14, 40, '생식 후', 9.5, GRY, 'start', '700')
    return svg(W, H, b)


def succession(steps=('지의류', '초원', '관목림', '양수림', '혼합림', '음수림'), hide={}, W=560):
    return flow([lab(s, hide) for s in steps], W=W, fs=12.5)


def layers(W=300, H=260, hide={}):
    """숲의 층상 구조: 교목층·아교목층·관목층·초본층·지표층."""
    b = frame(W, H)
    nm = ['교목층', '아교목층', '관목층', '초본층', '지표층']
    for i, s in enumerate(nm):
        y = 20 + i * 46
        b += R(120, y, 160, 40, ['#2e7d32', '#43a047', '#66bb6a', '#a5d6a7', '#d7ccc8'][i], 'none', 0, 6) + T(200, y + 20, lab(s, hide), 13, '#fff' if i < 3 else INK, w='800')
    b += L(30, 240, 30, 30, INK, 2, 'k') + T(40, 30, '높이', 11, GRY, 'start', '700')
    b += T(70, 120, '위로 갈수록', 10.5, GRY, w='700') + T(70, 136, '빛이 강함', 10.5, GRY, w='700')
    return svg(W, H, b, W)


def spinal(marks=None, W=420, H=230):
    """척수 단면: 겉질(백색질)·속질(회색질, H 모양), 등쪽 배근(감각)·배쪽 복근(운동)."""
    b = frame(W, H); cx, cy = 210, 118
    b += f"<ellipse cx='{cx}' cy='{cy}' rx='92' ry='70' fill='#f5f5f5' stroke='#7a3fd1' stroke-width='2'/>"
    b += P(f'M{cx-50},{cy-46} Q{cx-20},{cy-10} {cx-12},{cy} Q{cx-20},{cy+12} {cx-46},{cy+48} L{cx-30},{cy+50} Q{cx-6},{cy+16} {cx},{cy+12} Q{cx+6},{cy+16} {cx+30},{cy+50} L{cx+46},{cy+48} Q{cx+20},{cy+12} {cx+12},{cy} Q{cx+20},{cy-10} {cx+50},{cy-46} L{cx+36},{cy-50} Q{cx+6},{cy-14} {cx},{cy-10} Q{cx-6},{cy-14} {cx-36},{cy-50} Z', '#9e7bd0', 1.4, '#c9b3ef')
    b += P(f'M{cx-46},{cy-58} Q{cx-110},{cy-110} {cx-190},{cy-90}', BLU, 3) + C(cx - 120, cy - 96, 8, '#90caf9', BLU, 1.4)
    b += P(f'M{cx-40},{cy+58} Q{cx-110},{cy+100} {cx-190},{cy+92}', RED, 3)
    b += P(f'M{cx+46},{cy-58} Q{cx+110},{cy-110} {cx+190},{cy-90}', BLU, 3) + P(f'M{cx+40},{cy+58} Q{cx+110},{cy+100} {cx+190},{cy+92}', RED, 3)
    m = marks or {}
    def lb(key, x, y, txt, c):
        return tag(x, y, m[key]) if key in m else T(x, y, txt, 12, c, w='800')
    b += tag(cx + 66, cy - 10, m['겉질']) if '겉질' in m else T(cx, cy - 84, '겉질(백색질)', 12, '#7a3fd1', w='800') + L(cx + 30, cy - 80, cx + 60, cy - 50, GRY, 1)
    b += tag(cx, cy, m['속질']) if '속질' in m else T(cx, cy + 88, '속질(회색질)', 12, '#7a3fd1', w='800') + L(cx + 20, cy + 80, cx + 22, cy + 40, GRY, 1)
    b += lb('배근', cx - 140, cy - 70, '배근(감각)', BLU) + lb('복근', cx - 140, cy + 72, '복근(운동)', RED)
    b += T(26, 16, '등 쪽 ↑', 11, GRY, 'start', '700') + T(26, H - 10, '배 쪽 ↓', 11, GRY, 'start', '700')
    return svg(W, H, b)


def endo(marks=None, W=320, H=300, named=False):
    """사람 몸 윤곽 + 내분비샘 위치(뇌하수체·갑상샘·부신·이자·난소/정소)."""
    b = frame(W, H); cx = 150
    b += C(cx, 46, 30, '#fdebd0', '#c9a27a', 1.6)
    b += P(f'M{cx-26},80 L{cx-60},96 L{cx-62},250 L{cx+62},250 L{cx+60},96 L{cx+26},80 Z', '#c9a27a', 1.6, '#fdf2e4')
    pos = {'뇌하수체': (cx, 54), '갑상샘': (cx, 88), '부신': (cx - 30, 168), '이자': (cx + 18, 182), '난소': (cx, 232)}
    b += C(*pos['뇌하수체'], 5, '#c2185b', 'none', 0) + P(f'M{cx-12},86 q12,10 24,0', '#c2185b', 5)
    b += f"<ellipse cx='{cx-30}' cy='178' rx='10' ry='14' fill='#f8bbd0' stroke='#c2185b' stroke-width='1'/><ellipse cx='{cx+30}' cy='178' rx='10' ry='14' fill='#f8bbd0' stroke='#c2185b' stroke-width='1'/>"
    b += P(f'M{cx-32},164 l2,-8 l4,8 Z M{cx+28},164 l2,-8 l4,8 Z', '#e65100', 2, '#ffb74d')
    b += f"<ellipse cx='{cx+8}' cy='192' rx='24' ry='6' fill='#ffcc80' stroke='#e65100' stroke-width='1'/>"
    b += C(cx - 20, 232, 5, '#ce93d8', '#7b1fa2', 1) + C(cx + 20, 232, 5, '#ce93d8', '#7b1fa2', 1)
    out = {'뇌하수체': (260, 46), '갑상샘': (260, 92), '부신': (40, 150), '이자': (260, 192), '난소': (260, 238)}
    m = marks or {}
    for k, (x, y) in pos.items():
        if k == '부신': x, y = cx - 32, 158
        if k == '난소': x = cx + 20
        ox, oy = out[k]
        s = m.get(k, k if named else None)
        if s is None: continue
        b += L(x, y, ox - (14 if ox > x else -14), oy, GRY, 1.1) + (tag(ox, oy, s) if k in m else T(ox, oy, s, 12, NAVY, 'middle', '800'))
    return svg(W, H, b, W)


def inflam(hide={}, W=560, H=230):
    """염증 반응: 상처 → 비만세포 히스타민 → 모세 혈관 확장 → 백혈구(대식세포) 이동 → 식세포 작용."""
    b = frame(W, H)
    b += R(0 + 20, 40, 520, 50, '#fde0d0', '#c0582a', 1.4, 4) + T(40, 30, '피부', 11.5, '#c0582a', 'start', '800')
    b += P('M250 40 L270 82 L284 40', '#8d6e63', 3) + T(300, 26, lab('병원체 침입(상처)', hide), 11.5, INK, 'start', '800')
    for x, y in ((262, 100), (276, 112), (290, 98)): b += C(x, y, 4, '#43a047', 'none', 0)
    b += R(20, 160, 520, 40, '#ffcdd2', RED, 1.6, 20) + T(70, 182, '모세 혈관', 11.5, RED, w='800')
    b += C(130, 120, 16, '#ffe0b2', '#e65100', 1.4) + T(130, 146, lab('비만세포', hide), 11, '#e65100', w='800')
    for k in range(5): b += C(150 + k * 8, 112 + (k % 2) * 8, 2.6, '#e65100', 'none', 0)
    b += T(200, 106, lab('히스타민', hide), 11.5, '#e65100', 'start', '800')
    b += C(380, 180, 12, '#e1bee7', '#7b1fa2', 1.4) + L(380, 166, 330, 120, '#7b1fa2', 2, 'k') + T(390, 140, lab('대식세포(백혈구) 이동', hide), 11, '#7b1fa2', 'start', '800')
    b += C(318, 108, 14, '#e1bee7', '#7b1fa2', 1.4) + C(312, 106, 3.5, '#43a047', 'none', 0) + T(318, 136, lab('식세포 작용', hide), 11, '#7b1fa2', w='800')
    b += T(W - 14, H - 10, '혈관 확장 → 혈류량 증가(붉어짐·열·부어오름·통증)', 10.5, GRY, 'end', '700')
    return svg(W, H, b)


def pathogens(items, W=560, H=170):
    """병원체 모식도 줄: items=[(종류 'bac'|'vir'|'pro'|'fun'|'pri', 라벨)]."""
    n = len(items); cw = W / n; b = frame(W, H)
    for i, (k, lb) in enumerate(items):
        cx, cy = cw * i + cw / 2, 70
        if k == 'bac':
            b += R(cx - 34, cy - 14, 68, 28, '#c8e6c9', '#2e7d32', 1.6, 14) + P(f'M{cx-20},{cy} q8,-8 16,0 t16,0', '#2e7d32', 1.4) + L(cx + 34, cy, cx + 54, cy - 10, '#2e7d32', 1.4)
        elif k == 'vir':
            for t in range(12):
                a = t * math.pi / 6; b += L(cx + 22 * math.cos(a), cy + 22 * math.sin(a), cx + 30 * math.cos(a), cy + 30 * math.sin(a), '#c0392b', 2)
            b += C(cx, cy, 22, '#cfe2ff', '#2f6fd1', 2) + P(f'M{cx-10},{cy} q5,-8 10,0 t10,0', '#e0a800', 2)
        elif k == 'pro':
            b += P(f'M{cx-36},{cy} Q{cx-20},{cy-30} {cx+10},{cy-18} Q{cx+40},{cy-8} {cx+30},{cy+14} Q{cx},{cy+34} {cx-36},{cy}', '#8e24aa', 1.6, '#f3e5f5') + C(cx - 4, cy, 8, '#ce93d8', '#8e24aa', 1)
        elif k == 'fun':
            b += P(f'M{cx-40},{cy+20} L{cx},{cy} L{cx+40},{cy+18} M{cx},{cy} L{cx},{cy-24} M{cx},{cy-24} L{cx-16},{cy-34} M{cx},{cy-24} L{cx+16},{cy-36}', '#795548', 3) + C(cx - 16, cy - 36, 5, '#a1887f', 'none', 0) + C(cx + 16, cy - 38, 5, '#a1887f', 'none', 0)
        else:
            b += P(f'M{cx-26},{cy+8} q6,-24 18,-10 q10,-20 22,0 q14,4 6,18 q-20,12 -46,-8', '#455a64', 2, '#cfd8dc')
        b += T(cx, H - 22, lb, 13, NAVY, w='800')
    return svg(W, H, b)


def limbs(names=('사람의 팔', '박쥐의 날개', '고래의 가슴지느러미'), W=560, H=210):
    """상동 기관: 앞다리 뼈 구조(위팔뼈 빨강·아래팔뼈 파랑·손뼈 노랑)."""
    n = len(names); cw = W / n; b = frame(W, H)
    for i, nm in enumerate(names):
        cx = cw * i + cw / 2; y = 28
        if i == 0:
            b += R(cx - 6, y, 12, 50, '#ef9a9a', '#c62828', 1.2, 5) + R(cx - 10, y + 54, 8, 46, '#90caf9', '#1565c0', 1.2, 4) + R(cx + 2, y + 54, 8, 46, '#90caf9', '#1565c0', 1.2, 4)
            for k in range(5): b += R(cx - 16 + k * 7, y + 104, 5, 28 + (k % 3) * 4, '#fff59d', '#f9a825', 1, 2)
        elif i == 1:
            b += R(cx - 30, y + 10, 12, 44, '#ef9a9a', '#c62828', 1.2, 5) + R(cx - 22, y + 56, 10, 40, '#90caf9', '#1565c0', 1.2, 4)
            for k in range(4): b += L(cx - 14, y + 96, cx + 20 + k * 14, y + 20 + k * 34, '#f9a825', 4)
            b += P(f'M{cx-14},{y+96} L{cx+20},{y+20} L{cx+34},{y+54} L{cx+48},{y+88} L{cx+62},{y+122} Z', '#bbb', 1, '#eeeeee55')
        else:
            b += R(cx - 6, y + 10, 14, 30, '#ef9a9a', '#c62828', 1.2, 5) + R(cx - 10, y + 42, 9, 26, '#90caf9', '#1565c0', 1.2, 4) + R(cx + 2, y + 42, 9, 26, '#90caf9', '#1565c0', 1.2, 4)
            b += P(f'M{cx-26},{y+64} Q{cx},{y+170} {cx+26},{y+64} Z', '#90a4ae', 1.4, '#eceff1')
            for k in range(5): b += R(cx - 16 + k * 7, y + 70, 5, 40 + (k % 2) * 10, '#fff59d', '#f9a825', 1, 2)
        b += T(cx, H - 14, nm, 12.5, NAVY, w='800')
    for i, (nm, cl) in enumerate([('위팔뼈', '#ef9a9a'), ('아래팔뼈', '#90caf9'), ('손뼈', '#ffe082')]):
        x0 = W - 210 + i * 70
        b += f'<rect x="{x0}" y="8" width="11" height="11" rx="2" fill="{cl}" stroke="#555"/>' + T(x0 + 15, 17, nm, 10, GRY, 'start', '700')
    return svg(W, H, b)


def strata(layers, W=360, H=None, title=None):
    """지층과 화석: layers 위(최근)→아래(오래됨) [(글, 색)]."""
    n = len(layers); H = H or 30 + n * 40 + (20 if title else 0)
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    top = 32 if title else 14
    for i, (s, c) in enumerate(layers):
        y = top + i * 40
        b += R(20, y, W - 40, 38, c, '#8d6e63', 1, 2) + T(W / 2, y + 19, s, 12, INK, w='800')
    return svg(W, H, b)
