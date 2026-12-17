# 고3 지구과학(2022 개정) 문제·요점정리용 그림 — 교과서·문제집에 자주 나오는 구도를 참고해 새로 그림
# 폰(360px) 기준: SVG 폭 360 안팎, 글자 13~15px. 글자 위주 그림(표·상자·흐름도)은 htmlfig(HTML 16px 명조).
import sys, os, math
_B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _B); sys.path.insert(1, os.path.join(_B, '..', 'isc')); sys.path.insert(2, os.path.join(_B, '..', 'eth'))
import ethfig as _ef
_ef.FONT = "font-family=\"'Nanum Myeongjo','HY신명조','바탕',Batang,serif\""  # 시험지 글씨체(명조)
from sfig2 import *  # noqa
from htmlfig import dtable, compare, boxes, flow, concept, note, dialog, bars, hbars  # noqa  (HTML 16px)

_FC = [0]
WARM = '#d64545'; COLD = '#2f6fd1'; CLOUD = '#f4f6fa'


def G(series=(), xr=(0, 10), yr=(0, 10), xl='', yl='', W=360, H=250, **k):
    return graph(series, xr, yr, xl, yl, W, H, **k)


# ======================= Ⅰ 대기와 해양 =======================
def _front(pts, kind, s=1.0):
    """전선 기호: kind='cold'(파란 삼각형) 'warm'(빨간 반원) — 진행 방향은 선의 오른쪽(아래)."""
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    c = COLD if kind == 'cold' else WARM
    b = P(d, c, 3)
    # 선분을 따라 기호
    seg = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x2 - x1, y2 - y1) / 26))
        for i in range(n):
            t = (i + 0.5) / n; seg.append((x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, x2 - x1, y2 - y1))
    for x, y, dx, dy in seg:
        L_ = math.hypot(dx, dy); ux, uy = dx / L_, dy / L_; nx, ny = -uy, ux  # 법선(진행 쪽)
        if kind == 'cold' and nx < 0: nx, ny = -nx, -ny   # 한랭 전선: 동쪽(따뜻한 공기 쪽)으로 진행
        if kind == 'warm' and ny > 0: nx, ny = -nx, -ny   # 온난 전선: 북쪽(찬 공기 쪽)으로 진행
        if kind == 'cold':
            b += P(f'M{x-ux*7:.1f},{y-uy*7:.1f} L{x+nx*10:.1f},{y+ny*10:.1f} L{x+ux*7:.1f},{y+uy*7:.1f} Z', c, 1, c)
        else:
            pts = [(x + 7 * (math.cos(t) * ux + math.sin(t) * nx), y + 7 * (math.cos(t) * uy + math.sin(t) * ny)) for t in [k * math.pi / 10 for k in range(11)]]
            b += P('M' + ' L'.join(f'{a:.1f},{bb:.1f}' for a, bb in pts) + ' Z', c, 1, c)
    return b


def wmap(letters=('A', 'B', 'C'), W=360, H=270, title=None, hp=True, obs=None):
    """북반구 온대 저기압 일기도: 저기압 중심 L, 서쪽 한랭 전선, 동쪽 온난 전선, 등압선. letters: 전선 뒤 A, 전선 사이 B, 온난 전선 앞 C."""
    b = frame(W, H, '#fbfdff') + (cap(W, 16, title) if title else '')
    cx, cy = W * 0.42, H * 0.36
    for k, r in enumerate([34, 62, 92, 124]):
        b += f"<ellipse cx='{cx+8*k:.1f}' cy='{cy+6*k:.1f}' rx='{r*1.25:.1f}' ry='{r*0.85:.1f}' fill='none' stroke='#8a94a6' stroke-width='1.2'/>"
        b += T(cx + 8 * k + r * 1.25 - 2, cy + 6 * k - 6, str(1000 + 4 * k), 11, GRY, 'end', '600')
    b += T(cx, cy, 'L', 22, WARM, w='800') + T(cx, cy + 20, '저기압', 12, WARM, w='800')
    b += _front([(cx + 4, cy + 12), (cx - 30, cy + 70), (cx - 78, cy + 130), (cx - 110, cy + 170)], 'cold')
    b += _front([(cx + 10, cy + 8), (cx + 70, cy + 40), (cx + 140, cy + 52), (cx + 190, cy + 50)], 'warm')
    if hp: b += T(W - 30, H - 26, 'H', 18, COLD, w='800')
    pos = [(cx - 100, cy + 110), (cx + 50, cy + 110), (cx + 150, cy + 20)]
    for (x, y), s in zip(pos, letters):
        if s: b += tag(x, y, s, LBL, 14)
    b += T(16, H - 12, 'N↑', 12, INK, 'start', '800')
    if obs:
        for x, y, s in obs: b += C(x, y, 4, INK, INK, 1) + T(x + 8, y, esc(s), 12, INK, 'start', '800')
    return svg(W, H, b, W)


def front_sec(kind='cold', W=360, H=200, letters=None, note=True):
    """전선의 연직 단면: 한랭 전선(급경사, 적운형 구름, 좁은 소나기) / 온난 전선(완경사, 층운형 구름, 넓은 비)."""
    b = frame(W, H, '#f4f9ff'); g = H - 26
    b += R(2, g, W - 4, 24, '#e9dcc0', 'none', 0, 0)
    if kind == 'cold':
        b += P(f'M{W*0.58},{g} Q{W*0.5},{g-90} {W*0.08},{g-120} L{W*0.08},{g} Z', 'none', 0, '#bcd7f5')
        b += T(W * 0.24, g - 30, '찬 공기', 14, COLD, w='800') + T(W * 0.78, g - 30, '따뜻한 공기', 14, WARM, w='800')
        b += L(W * 0.32, g - 50, W * 0.48, g - 50, COLD, 2.5, 'k')
        for k in range(3): b += C(W * 0.55 + k * 14, g - 120 + k * 4, 16, CLOUD, '#9aa', 1)
        b += T(W * 0.6, g - 150, '적운형 구름', 13, INK, w='800')
        for k in range(5): b += L(W * 0.52 + k * 8, g - 100, W * 0.5 + k * 8, g - 4, '#5b8def', 1.2, dash='3 4')
        if note: b += T(W / 2, H - 12, '한랭 전선: 경사 급함 · 좁은 지역 소나기', 12.5, NAVY, w='800')
    else:
        b += P(f'M{W*0.9},{g} Q{W*0.5},{g-30} {W*0.1},{g-70} L{W*0.1},{g} Z', 'none', 0, '#bcd7f5')
        b += T(W * 0.3, g - 22, '찬 공기', 14, COLD, w='800') + T(W * 0.28, g - 110, '따뜻한 공기', 14, WARM, w='800')
        b += L(W * 0.42, g - 100, W * 0.62, g - 100, WARM, 2.5, 'r')
        for k in range(6): b += f"<ellipse cx='{W*0.2+k*44:.1f}' cy='{g-86+k*10:.1f}' rx='30' ry='8' fill='{CLOUD}' stroke='#9aa' stroke-width='1'/>"
        b += T(W * 0.75, g - 120, '층운형 구름', 13, INK, w='800')
        for k in range(10): b += L(W * 0.18 + k * 14, g - 74 + k * 7, W * 0.17 + k * 14, g - 4, '#5b8def', 1.1, dash='3 4')
        if note: b += T(W / 2, H - 12, '온난 전선: 경사 완만 · 넓은 지역 지속적인 비', 12.5, NAVY, w='800')
    if letters:
        for x, y, s in letters: b += tag(x, y, s, LBL, 13)
    return svg(W, H, b, W)


def typhoon_path(W=360, H=300, pts=None, site=None, title=None, labels=True):
    """태풍 이동 경로(북서진 → 전향 → 북동진): 위도선·경도선, 날짜 점, 관측소, 위험·안전 반원."""
    b = frame(W, H, '#eaf4ff') + (cap(W, 16, title) if title else '')
    x0, y0, x1, y1 = 40, 24, W - 16, H - 30
    lon = lambda v: x0 + (v - 120) / 25 * (x1 - x0)
    lat = lambda v: y1 - (v - 15) / 25 * (y1 - y0)
    for v in (20, 25, 30, 35):
        b += L(x0, lat(v), x1, lat(v), '#b9cbe3', 1, dash='3 3') + T(x0 - 4, lat(v), f'{v}°N', 11, GRY, 'end', '600')
    for v in (125, 130, 135, 140):
        b += L(lon(v), y0, lon(v), y1, '#b9cbe3', 1, dash='3 3') + T(lon(v), y1 + 12, f'{v}°E', 11, GRY, w='600')
    b += P(f'M{lon(126)},{lat(38.5)} L{lon(126.6)},{lat(35)} L{lon(129.3)},{lat(35.2)} L{lon(129.5)},{lat(37.5)} L{lon(128.5)},{lat(38.5)} Z', '#8a7a55', 1, LAND)
    b += P(f'M{lon(130)},{lat(31)} L{lon(132)},{lat(34)} L{lon(136)},{lat(35)} L{lon(140)},{lat(37)} L{lon(142)},{lat(40)} L{lon(144)},{lat(40)} L{lon(141)},{lat(35)} L{lon(136)},{lat(33.5)} L{lon(131)},{lat(30.5)} Z', '#8a7a55', 1, LAND)
    pts = pts or [(132, 18, '1일'), (129, 22, '2일'), (127.5, 26.5, '3일'), (127.5, 31, '4일'), (129.5, 35.5, '5일'), (133, 39, '6일')]
    d = 'M' + ' L'.join(f'{lon(x):.1f},{lat(y):.1f}' for x, y, _ in pts)
    b += P(d, WARM, 2.6)
    for x, y, s in pts:
        b += T(lon(x), lat(y), '@', 15, WARM, w='800')
        if labels and s: b += T(lon(x) + 12, lat(y) - 2, esc(s), 12, INK, 'start', '800')
    if site:
        for x, y, s in site: b += C(lon(x), lat(y), 4.5, INK, '#fff', 1.2) + T(lon(x) - 8, lat(y), esc(s), 13, INK, 'end', '800')
    return svg(W, H, b, W)


def typhoon_sec(W=360, H=220, title=None):
    """태풍 중심으로부터 거리에 따른 기압·풍속 (눈: 풍속 약함)."""
    xs = [-500 + 10 * i for i in range(101)]
    pr = [(x, 1010 - 60 * math.exp(-(x / 160) ** 2)) for x in xs]
    ws = [(x, (45 * abs(x) / 60 if abs(x) < 60 else 45 * math.exp(-((abs(x) - 60) / 230) ** 1.1)) * (1.15 if x > 0 else 0.8) / 50 * 60 + 950) for x in xs]
    return G([('기압', BLU, pr), ('풍속', RED, ws, 'dash')], (-500, 500), (940, 1020), '중심으로부터 거리(km)', '기압(hPa)', W, H,
             xt=[-400, -200, 0, 200, 400], yt=[960, 980, 1000, 1020], title=title, vl=[0], labpos='max')


def thunder(W=360, H=210):
    """뇌우의 발달 단계: 적운 → 성숙 → 소멸."""
    b = frame(W, H, '#f4f9ff'); g = H - 34; b += R(2, g, W - 4, 32, '#e9dcc0', 'none', 0, 0)
    cw = W / 3
    for i, (nm, up, dn) in enumerate([('적운 단계', 1, 0), ('성숙 단계', 1, 1), ('소멸 단계', 0, 1)]):
        cx = cw * i + cw / 2; top = 40 if i else 80
        b += P(f'M{cx-40},{g-50} Q{cx-50},{top} {cx},{top-6} Q{cx+50},{top} {cx+40},{g-50} Z', '#9aa', 1, CLOUD)
        if i == 1: b += P(f'M{cx-48},{top+4} L{cx+52},{top+4} L{cx+40},{top+14} L{cx-36},{top+14} Z', '#9aa', 1, CLOUD)
        if up: b += L(cx - 10 if dn else cx, g - 4, cx - 10 if dn else cx, top + 30, WARM, 2.4, 'r')
        if dn: b += L(cx + 12, top + 30, cx + 12, g - 4, COLD, 2.4, 'k')
        if dn: b += ''.join(L(cx + 16 + k * 7, g - 46, cx + 14 + k * 7, g - 6, '#5b8def', 1.1, dash='3 3') for k in range(3))
        b += T(cx, H - 14, nm, 13, NAVY, w='800')
    b += T(W - 8, 14, '빨강: 상승 기류 · 파랑: 하강 기류', 11.5, INK, 'end', '700')
    return svg(W, H, b, W)


def tsd(points=(), W=360, H=280, title=None, lines=True, xr=(33.0, 35.5), yr=(0, 25)):
    """수온-염분도(T-S도): 등밀도선(점선)과 점 [(염분, 수온, 글자)]. 오른쪽 아래로 갈수록 밀도 큼."""
    x0, y0, x1, y1 = 52, H - 40, W - 46, (38 if title else 16)
    sx = lambda v: x0 + (x1 - x0) * (v - xr[0]) / (xr[1] - xr[0])
    sy = lambda v: y0 - (y0 - y1) * (v - yr[0]) / (yr[1] - yr[0])
    b = frame(W, H) + (cap(W, 16, title) if title else '')
    if lines:
        for k, rho in enumerate([1.023, 1.024, 1.025, 1.026, 1.027]):
            # 근사: 밀도 = 1.0275 + 0.00078(S-35) - 0.00018(T-0)-0.0000045T²
            pts = []
            for i in range(41):
                t = yr[0] + (yr[1] - yr[0]) * i / 40
                s = 35 + (rho - 1.0280 + 0.00005 * t + 0.0000055 * t * t) / 0.00078
                if xr[0] <= s <= xr[1]: pts.append((sx(s), sy(t)))
            if len(pts) > 1:
                b += P('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts), '#9aa8c0', 1.2).replace("stroke-linecap", "stroke-dasharray='4 4' stroke-linecap")
                lx, ly = pts[-1] if pts[-1][1] > y1 + 6 else pts[0]
                b += T(min(lx + 2, x1 + 30), max(ly - 6, y1 + 4), f'{rho:.3f}', 10.5, GRY, 'start', '700')
    b += L(x0, y0, x1 + 8, y0, INK, 2, 'k') + L(x0, y0, x0, y1 - 8, INK, 2, 'k')
    for v in [33, 33.5, 34, 34.5, 35, 35.5]:
        if xr[0] <= v <= xr[1]: b += L(sx(v), y0, sx(v), y0 + 4, INK, 1.4) + T(sx(v), y0 + 14, f'{v:g}', 11.5, INK, w='600')
    for v in range(int(yr[0]), int(yr[1]) + 1, 5): b += L(x0 - 4, sy(v), x0, sy(v), INK, 1.4) + T(x0 - 7, sy(v), str(v), 11.5, INK, 'end', '600')
    b += T(x1 + 6, y0 + 28, '염분(psu)', 12.5, INK, 'end', '700') + T(x0 - 4, y1 - 14, '수온(℃)', 12.5, INK, 'start', '700')
    b += T(x1 + 34, y1 + 2, '밀도(g/cm³)', 10, GRY, 'end', '700') if lines else ''
    for s, t, lab in points:
        b += C(sx(s), sy(t), 4.5, LBL, '#fff', 1.4) + tag(sx(s) + 14, sy(t) - 12, lab, LBL, 13)
    return svg(W, H, b, W)


def depth(series, xr=(0, 30), xl='수온(℃)', W=360, H=260, letters=None, dmax=1000, xt=None, hl=(), title=None):
    """깊이(아래로 증가) 그래프: series=[(이름, 색, [(값, 깊이)])]."""
    ser = [(s[0], s[1], [(x, -d) for x, d in s[2]]) + tuple(s[3:]) for s in series]
    yt = [0, -dmax / 4, -dmax / 2, -3 * dmax / 4, -dmax]
    return G(ser, xr, (-dmax, 0), xl, '깊이(m)', W, H, xt=xt, yt=yt, ytl=[f'{-v:g}' for v in yt], hl=[-h for h in hl],
             marks=[(x, -d, s) for x, d, s in (letters or [])], title=title)


def cells(W=360, H=300, hide=False, letters=None, note=None):
    """대기 대순환 3세포 모형(북반구 단면 + 지상풍대)."""
    b = frame(W, H, '#fbfdff')
    x0, x1, top, g = 70, W - 18, 30, H - 50
    lat = lambda v: g - (g - top) * v / 90  # 세로로 위도 (아래 적도)
    # 왼쪽: 위도 띠와 지상풍
    nm = [('극순환', 60, 90, '#d7e6ff'), ('페렐 순환', 30, 60, '#ffe7c9'), ('해들리 순환', 0, 30, '#ffd6d0')]
    for i, (n, a, z, c) in enumerate(nm):
        b += R(x0, lat(z), x1 - x0, lat(a) - lat(z), c, '#c5cee0', 1, 0)
        cyc = (lat(a) + lat(z)) / 2; up = (a, z) in [(0, 30), (60, 90)]
        rx = (x1 - x0) / 2 - 30; ry = (lat(a) - lat(z)) / 2 - 10; cx = (x0 + x1) / 2
        b += f"<ellipse cx='{cx:.1f}' cy='{cyc:.1f}' rx='{rx:.1f}' ry='{ry:.1f}' fill='none' stroke='#556' stroke-width='1.6'/>"
        # 회전 방향 화살(지상 쪽)
        b += L(cx + 14, cyc + ry, cx - 14, cyc + ry, '#556', 1.8, 'k') if (i % 2 == 0) == False else L(cx - 14, cyc + ry, cx + 14, cyc + ry, '#556', 1.8, 'k')
        lb = ('ABC'[i] if hide else n) if not letters else letters[i]
        b += T(cx, cyc, esc(lb), 14 if hide else 13, NAVY, w='800')
    for v in (0, 30, 60, 90):
        b += T(x0 - 6, lat(v), f'{v}°', 12, INK, 'end', '700')
    winds = [('무역풍(북동풍)', 15), ('편서풍', 45), ('극동풍', 75)] if not hide else [('㉠', 15), ('㉡', 45), ('㉢', 75)]
    for s, v in winds: b += T(8, lat(v), esc(s), 11.5 if not hide else 13, LBL, 'start', '800') if False else ''
    b += T(W / 2, H - 30, '적도 ← 위도 → 극 (세로축: 위도)', 11.5, GRY, w='700')
    b += T(x0 - 6, lat(0) + 16, '적도', 11, GRY, 'end', '700')
    if (not hide if note is None else note): b += T(W / 2, H - 12, '0°·60°: 상승(저압대) / 30°·90°: 하강(고압대)', 12, NAVY, w='800')
    return svg(W, H, b, W)


def windbelt(W=360, H=280, hide=False):
    """지구 모양 위 지상풍대: 무역풍·편서풍·극동풍 (북반구·남반구)."""
    b = frame(W, H, '#0f1b33'); cx, cy, r = W / 2, H / 2, H / 2 - 18
    b += C(cx, cy, r, '#3a6bd1', '#9db5ff', 1.5)
    yv = lambda v: cy - r * math.sin(math.radians(v))
    hw = lambda v: r * math.cos(math.radians(v))
    for v in (-60, -30, 0, 30, 60):
        b += L(cx - hw(v), yv(v), cx + hw(v), yv(v), '#cfe0ff', 1, dash='4 3') + T(cx + hw(v) + 4, yv(v), f'{abs(v)}°' + ('' if v == 0 else ('N' if v > 0 else 'S')), 11, '#fff', 'start', '700')
    lab = {15: '무역풍', 45: '편서풍', 75: '극동풍'}
    for v, nm in lab.items():
        for sgn in (1, -1):
            y = yv(sgn * v); w = hw(v) * 0.55
            if nm == '편서풍':
                b += L(cx - w, y + 6 * sgn, cx + w, y - 6 * sgn, '#ffd84d', 2.6, 'k')
            else:
                b += L(cx + w, y - 6 * sgn, cx - w, y + 6 * sgn, '#ffd84d', 2.6, 'k')
            b += T(cx, y - 13 * sgn if sgn > 0 else y + 13, ('ABC'[[15, 45, 75].index(v)] if hide else nm), 12.5, '#fff', w='800')
    return svg(W, H, b, W)


def currents(W=360, H=260, hide=False, letters=None):
    """북태평양 아열대 표층 순환: 북적도 해류(서), 쿠로시오(북), 북태평양 해류(동), 캘리포니아 해류(남) — 시계 방향."""
    b = frame(W, H, '#d8ecff')
    b += P(f'M2,2 L70,2 L64,60 L50,120 L58,170 L40,{H-2} L2,{H-2} Z', '#8a7a55', 1, LAND) + T(26, 100, '아시아', 12.5, '#6b4f2a', w='800')
    b += P(f'M{W-2},2 L{W-60},2 L{W-80},70 L{W-66},140 L{W-44},{H-2} L{W-2},{H-2} Z', '#8a7a55', 1, LAND) + T(W - 30, 100, '북아메리카', 12, '#6b4f2a', w='800')
    for v, y in ((40, 50), (20, 200)): b += T(84, y - 6, f'{v}°N', 10.5, GRY, 'start', '700') + L(70, y, W - 70, y, '#a9c2df', 1, dash='3 3')
    nm = ['북적도 해류', '쿠로시오 해류', '북태평양 해류', '캘리포니아 해류'] if not (hide or letters) else (letters or ['A', 'B', 'C', 'D'])
    b += L(W - 96, 196, 104, 196, WARM, 3.2, 'r') + T(W / 2, 214, esc(nm[0]), 13, WARM if not hide else LBL, w='800')
    b += P(f'M96,190 Q80,150 100,110 Q112,80 132,62', WARM, 3.2, 'none', 'r') + T(112, 160, esc(nm[1]), 13, WARM if not hide else LBL, 'start', '800')
    b += L(140, 58, W - 120, 58, '#7a5a9c', 3.2, 'k') + T(W / 2, 42, esc(nm[2]), 13, '#7a5a9c' if not hide else LBL, w='800')
    b += P(f'M{W-106},64 Q{W-90},120 {W-100},186', COLD, 3.2, 'none', 'k') + T(W - 108, 128, esc(nm[3]), 13, COLD if not hide else LBL, 'end', '800')
    b += T(W / 2 + 10, 118, '아열대 순환', 12, NAVY, w='800') + T(W / 2 + 10, 134, '(시계 방향)', 12, NAVY, w='800')
    return svg(W, H, b, W)


def korea_cur(W=320, H=300, hide=False):
    """우리나라 주변 해류: 쿠로시오 → 대마 난류 → 동한 난류·황해 난류, 북한 한류(연해주 한류)."""
    b = frame(W, H, '#d8ecff')
    b += P(f'M110,20 L130,40 L150,40 L162,70 L176,96 L190,150 L180,200 L160,214 L130,206 L120,180 L104,170 L112,130 L96,110 L100,70 L84,40 L70,20 Z', '#8a7a55', 1.2, LAND)
    b += T(140, 130, '한반도', 13, '#6b4f2a', w='800')
    b += P(f'M{W-2},180 L{W-40},210 L{W-70},250 L{W-90},{H-2} L{W-2},{H-2} Z', '#8a7a55', 1.2, LAND) + T(W - 36, H - 30, '일본', 12, '#6b4f2a', w='800')
    nm = ['쿠로시오 해류', '동한 난류', '북한 한류', '황해 난류'] if not hide else ['A', 'B', 'C', 'D']
    b += P(f'M110,{H-6} Q160,{H-40} 196,232', WARM, 3, 'none', 'r') + T(100, H - 22, esc(nm[0]), 12.5, WARM if not hide else LBL, 'start', '800')
    b += P(f'M200,226 Q214,170 214,120', WARM, 3, 'none', 'r') + T(220, 150, esc(nm[1]), 12.5, WARM if not hide else LBL, 'start', '800')
    b += P(f'M232,30 Q214,70 206,104', COLD, 3, 'none', 'k') + T(238, 50, esc(nm[2]), 12.5, COLD if not hide else LBL, 'start', '800')
    b += P(f'M150,236 Q80,220 70,160', WARM, 2.6, 'none', 'r') + T(14, 200, esc(nm[3]), 12.5, WARM if not hide else LBL, 'start', '800')
    b += T(250, 196, '동해', 12, NAVY, w='800') + T(40, 120, '황해', 12, NAVY, w='800')
    return svg(W, H, b, W)


def deepsec(W=360, H=230, hide=False):
    """대서양 남북 단면의 심층 순환: 남극 중층수·북대서양 심층수·남극 저층수."""
    b = frame(W, H, '#eaf4ff'); top, bot = 34, H - 30
    b += R(20, top, W - 40, bot - top, '#cfe3f7', '#8aa', 1, 0)
    b += P(f'M20,{bot} Q{W/2},{bot-20} {W-20},{bot} L{W-20},{H-2} L20,{H-2} Z', '#8a7a55', 1, LAND)
    b += T(24, 20, '남(60°S)', 12, INK, 'start', '800') + T(W - 24, 20, '북(60°N)', 12, INK, 'end', '800') + T(W / 2, 20, '적도', 12, INK, w='800')
    nm = ['남극 중층수', '북대서양 심층수', '남극 저층수'] if not hide else ['A', 'B', 'C']
    b += P(f'M40,{top+10} Q70,{top+60} {W*0.55},{top+62}', '#2e9d5b', 3, 'none', 'k') + T(110, top + 40, esc(nm[0]), 12.5, '#2e7d32' if not hide else LBL, 'start', '800')
    b += P(f'M{W-40},{top+6} Q{W-30},{top+110} {W*0.4},{top+112} L60,{top+110}', '#7a5a9c', 3, 'none', 'k') + T(W * 0.62, top + 100, esc(nm[1]), 12.5, '#7a5a9c' if not hide else LBL, w='800')
    b += P(f'M34,{top+20} Q40,{bot-20} {W*0.7},{bot-28}', COLD, 3, 'none', 'k') + T(W * 0.42, bot - 14, esc(nm[2]), 12.5, COLD if not hide else LBL, w='800')
    b += T(W / 2, top + 10, '표층', 11, GRY, w='700')
    return svg(W, H, b, W)


def conveyor(W=360, H=230):
    """해수의 전 지구 순환(컨베이어 벨트) 모식도."""
    b = frame(W, H, '#eaf4ff')
    b += P('M20,40 L70,30 L90,90 L60,160 L30,170 Z', '#8a7a55', 1, LAND) + P('M120,30 L170,24 L180,80 L150,150 L120,110 Z', '#8a7a55', 1, LAND)
    b += P('M220,30 L330,26 L340,90 L280,120 L240,90 Z', '#8a7a55', 1, LAND) + P('M300,150 L340,150 L336,180 L300,178 Z', '#8a7a55', 1, LAND)
    b += P('M60,200 Q180,220 320,200', COLD, 4, 'none', 'k') + P('M100,60 Q110,140 120,190', COLD, 4, 'none')
    b += P('M330,190 Q300,120 250,140 Q200,170 150,170 Q120,120 104,52', WARM, 4, 'none', 'r')
    b += T(250, 160, '표층 해류(따뜻함)', 12, WARM, w='800') + T(200, H - 10, '심층 해류(차가움)', 12, COLD, w='800')
    b += T(108, 46, '침강', 12, NAVY, 'start', '800') + T(60, 214, '남극 주변 침강', 11, NAVY, 'start', '700')
    return svg(W, H, b, W)


def upwell(kind='coast', W=360, H=230, letters=None):
    """연안 용승(북반구, 해안이 왼쪽(동해안 X) 기준 남풍 → 에크만 수송이 먼 바다 쪽) / 적도 용승."""
    b = frame(W, H, '#f4f9ff'); sea = 90
    if kind == 'coast':
        b = frame(W, H, '#5b9bd5')
        b += P(f'M{W-90},2 L{W-2},2 L{W-2},{H-2} L{W-70},{H-2} L{W-96},{H/2} Z', '#8a7a55', 1.2, LAND) + T(W - 44, H / 2, '대륙', 14, '#6b4f2a', w='800')
        b += L(W - 130, 30, W - 130, H - 40, '#e8fbe8', 3.4, 'k') + T(W - 138, 40, '북풍', 13, '#e8fbe8', 'end', '800')
        b += L(W - 150, H / 2 + 10, 40, H / 2 + 10, '#fff', 3.4, 'k') + T(80, H / 2 - 6, '표층 해수 이동', 13, '#fff', w='800') + T(80, H / 2 + 28, '(에크만 수송)', 12, '#fff', w='700')
        for k in range(4): b += C(W - 110, 50 + k * 44, 7, '#1a4f8b', '#cfe6fb', 1.4) + C(W - 110, 50 + k * 44, 2, '#cfe6fb', 'none', 0)
        b += T(W - 104, H - 16, '● 찬 해수 용승', 12, '#fff', 'end', '800') + T(10, 16, '북반구 (위쪽이 북)', 12, '#fff', 'start', '800')
    else:
        b += R(2, sea, W - 4, H - sea - 2, '#5b9bd5', 'none', 0, 0)
        b += T(W / 2, sea - 50, '무역풍(동 → 서, 지면 안쪽으로 붊)', 12.5, '#2e7d32', w='800') + T(W / 2, sea - 10, '적도', 12, INK, w='800')
        b += L(W / 2 - 10, sea + 12, 30, sea + 12, '#fff', 2.6, 'k') + L(W / 2 + 10, sea + 12, W - 30, sea + 12, '#fff', 2.6, 'k')
        b += T(60, sea - 10, '북', 12, INK, w='800') + T(W - 60, sea - 10, '남', 12, INK, w='800')
        b += L(W / 2, H - 20, W / 2, sea + 24, '#1a4f8b', 3, 'k') + T(W / 2 + 8, H - 40, '용승', 13, '#fff', 'start', '800')
        b += T(W / 2, H - 8, '적도에서 북쪽은 북쪽으로, 남쪽은 남쪽으로 표층수 발산', 11.5, '#fff', w='700')
    if letters:
        for x, y, s in letters: b += tag(x, y, s, LBL, 13)
    return svg(W, H, b, W)


def soi(W=360, H=230, title=None, marks=()):
    """동태평양 해수면 수온 편차(막대 대신 선) 시계열 — 양(+) 엘니뇨, 음(−) 라니냐."""
    import random
    random.seed(7)
    pts = []; v = 0
    for i in range(61):
        v = 0.75 * v + random.uniform(-0.8, 0.8)
        if 18 <= i <= 26: v = 1.6 * math.sin((i - 18) / 8 * math.pi) + 0.2
        if 38 <= i <= 48: v = -1.3 * math.sin((i - 38) / 10 * math.pi)
        pts.append((i, max(-2, min(2, v))))
    return G([('', WARM, pts)], (0, 60), (-2.2, 2.2), '시간(월)', '수온 편차(℃)', W, H, xt=[0, 20, 40, 60], yt=[-2, -1, 0, 1, 2], hl=[0], marks=list(marks), title=title)


def milank(kind='tilt', W=360, H=200):
    """기후 변화의 천문학적 요인: tilt(자전축 기울기) / ecc(이심률) / prec(세차 운동)."""
    b = frame(W, H, '#0f1b33')
    if kind == 'tilt':
        cx, cy = W / 2, H / 2 + 10
        b += C(cx, cy, 44, '#3a6bd1', '#9db5ff', 1.5)
        for ang, c, s, sd in ((12, '#9db5ff', '21.5°', -1), (30, '#ffd84d', '24.5°', 1)):
            a = math.radians(ang); b += L(cx - 70 * math.sin(a), cy + 70 * math.cos(a), cx + 70 * math.sin(a), cy - 70 * math.cos(a), c, 2.6)
            b += T(cx + 74 * math.sin(a) + (8 if sd > 0 else -8), cy - 74 * math.cos(a), ('최대 ' if sd > 0 else '최소 ') + s, 12.5, c, 'start' if sd > 0 else 'end', '800')
        b += T(W / 2, H - 12, '(기울기 차이는 크게 그림)', 11, '#cfe0ff', w='700')
        b += L(cx, cy + 80, cx, cy - 80, '#fff', 1, dash='3 3') + T(W / 2, 16, '자전축 기울기 변화(약 4.1만 년 주기)', 13, '#fff', w='800')
    elif kind == 'ecc':
        b += f"<ellipse cx='{W/2}' cy='{H/2+8}' rx='130' ry='70' fill='none' stroke='#ffd84d' stroke-width='2'/>"
        b += f"<ellipse cx='{W/2}' cy='{H/2+8}' rx='110' ry='104' fill='none' stroke='#9db5ff' stroke-width='2' stroke-dasharray='5 4'/>".replace("ry='104'", "ry='90'")
        b += C(W / 2 - 40, H / 2 + 8, 10, '#ffb000', '#ffd84d', 1) + T(W / 2 - 40, H / 2 + 28, '태양', 11, '#fff', w='800')
        b += T(W / 2, 16, '공전 궤도 이심률 변화(약 10만 년 주기)', 13, '#fff', w='800')
    else:
        for i, (x, tilt) in enumerate(((W * 0.27, 1), (W * 0.73, -1))):
            cy = H / 2 + 10; b += C(x, cy, 30, '#3a6bd1', '#9db5ff', 1.5)
            a = math.radians(23.5) * tilt; b += L(x - 50 * math.sin(a), cy + 50 * math.cos(a), x + 50 * math.sin(a), cy - 50 * math.cos(a), '#ffd84d', 2.4)
            b += T(x, cy + 62, '현재' if i == 0 else '약 13000년 후', 12, '#fff', w='800')
        b += T(W / 2, 16, '세차 운동(약 2.6만 년 주기): 자전축 방향 변화', 13, '#fff', w='800')
    return svg(W, H, b, W)


def season_orbit(W=360, H=230, flip=False, title=None):
    """근일점·원일점과 계절(현재/세차 후)."""
    b = frame(W, H, '#0f1b33') + (T(W / 2, 16, esc(title), 13, '#fff', w='800') if title else '')
    cx, cy = W / 2, H / 2 + 8
    b += f"<ellipse cx='{cx}' cy='{cy}' rx='130' ry='60' fill='none' stroke='#9db5ff' stroke-width='1.6'/>"
    b += C(cx - 30, cy, 13, '#ffb000', '#ffd84d', 1) + T(cx - 30, cy + 24, '태양', 11, '#fff', w='800')
    a = math.radians(23.5)
    for x, nm, sx in ((cx - 130, '근일점', -1), (cx + 130, '원일점', 1)):
        b += C(x, cy, 10, '#3a6bd1', '#9db5ff', 1)
        t = -a if not flip else a
        b += L(x - 18 * math.sin(t), cy + 18 * math.cos(t), x + 18 * math.sin(t), cy - 18 * math.cos(t), '#ffd84d', 2)
        b += T(x, cy + 34, nm, 12, '#fff', w='800')
    b += T(cx - 130, cy - 30, '북반구 ' + ('겨울' if not flip else '여름'), 12, '#ffd84d', w='800')
    b += T(cx + 130, cy - 30, '북반구 ' + ('여름' if not flip else '겨울'), 12, '#ffd84d', w='800')
    return svg(W, H, b, W)


# ======================= Ⅱ 지구의 역사 =======================
ROCK = ['#efe2c4', '#d9c7a1', '#e7d3a8', '#cdb88e', '#e3d3ad', '#d2bf96']


def _dots(x, y, w, h, n=18, c='#9b8a66', seed=1):
    import random
    r = random.Random(seed); return ''.join(C(x + r.random() * w, y + r.random() * h, 1.2, c, c, 0) for _ in range(n))


def section(layers, W=360, H=250, fold=0, fault=None, intr=None, unconf=None, title=None, tags=(), tilt=0, erode=None):
    """지층 단면(직접 그림): layers 아래→위 [(글자, 색)]; tilt=기울기(px), fold=습곡 진폭, fault=('normal'|'reverse', x)
    intr=(x, 폭, 글자) 관입암, unconf=(층 번호, 글자) 그 층 아래가 침식면(울퉁불퉁), tags=[(x,y,글자)] 표시."""
    b = frame(W, H, '#fbf8f0') + (cap(W, 16, title) if title else '')
    top = 34 if title else 14; bot = H - 10; n = len(layers); hh = (bot - top) / n
    x0, x1 = 12, W - 12

    def ybase(i, x):  # i번째 층의 아래 경계
        if i == 0: return bot
        y = bot - i * hh
        below = unconf is None or i < unconf[0]
        if fold and below: y += fold * math.cos((x - x0) / (x1 - x0) * 2 * math.pi)
        if tilt and below: y += tilt * (x - W / 2) / (W / 2)
        if unconf and i == unconf[0]: y += 5 * math.sin(x / 13) + 3 * math.sin(x / 5)
        if unconf and i < unconf[0]: y = max(y, ybase(unconf[0], x))
        return y
    xs = [x0 + (x1 - x0) * k / 40 for k in range(41)]
    for i in range(n - 1, -1, -1):
        nm, c = layers[i]
        lo = [(x, min(bot, ybase(i, x))) for x in xs]; hi = [(x, max(top, ybase(i + 1, x))) for x in xs] if i < n - 1 else [(x, top) for x in xs]
        if i == n - 1 and erode: hi = [(x, top + erode * (1 + math.sin(x / 30))) for x in xs]
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in hi) + ' L' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in lo[::-1]) + ' Z'
        b += P(d, '#7d6f55', 1, c)
        mx = (x0 + x1) / 2 + (W * 0.32 if fold else 0) * 0
        lx = W * 0.5 if not (intr or fault) else W * 0.16
        ym = (min(bot, ybase(i, lx)) + (ybase(i + 1, lx) if i < n - 1 else top)) / 2
        if nm: b += T(lx, ym, esc(nm), 14, NAVY, w='800')
    if fault:
        kind, fx = fault; dy = hh * 0.8 * (1 if kind == 'normal' else -1)
        # 오른쪽(상반)을 아래(정단층)/위(역단층)로 이동한 모습: 오른쪽을 다시 그림
        clip = f"<clipPath id='fc{_FC[0]}'><path d='M{fx-60},{top} L{x1},{top} L{x1},{bot} L{fx},{bot} Z'/></clipPath>"
        _FC[0] += 1
        inner = ''
        for i in range(n):
            nm, c = layers[i]
            lo = [(x, ybase(i, x) + dy) for x in xs]; hi = [(x, ybase(i + 1, x) + dy) for x in xs] if i < n - 1 else [(x, top - 40) for x in xs]
            d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in hi) + ' L' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in lo[::-1]) + ' Z'
            inner += P(d, '#7d6f55', 1, c)
        if dy < 0: inner += R(x0, bot, x1 - x0, -dy + 4, layers[0][1], '#7d6f55', 1, 0)
        b += clip + f"<g clip-path='url(#fc{_FC[0]-1})'>" + inner + R(fx - 70, top - 50, 2, 1, 'none', 'none', 0, 0) + '</g>'
        b += L(fx - 60, top, fx, bot, RED, 2.6)
        b += R(x0, top - 40, x1 - x0, 40, '#fbf8f0', 'none', 0, 0) if top > 40 else ''
    if intr:
        x, w, s = intr[:3]; reach = intr[3] if len(intr) > 3 else n - 1; xeno = intr[4] if len(intr) > 4 else None
        yt = (ybase(reach, x) + (ybase(reach + 1, x) if reach < n - 1 else top)) / 2
        b += P(f'M{x-w/2},{bot} Q{x-w/2-6},{(yt+bot)/2} {x-w/4},{yt+12} Q{x},{yt-6} {x+w/4},{yt+12} Q{x+w/2+6},{(yt+bot)/2} {x+w/2},{bot} Z', '#7a3b2e', 1.2, '#c2574a')
        if xeno is not None:
            for k, (dx, dy) in enumerate(((-0.18, 0.15), (0.12, 0.35))):
                xx = x + dx * w; yy = yt + (bot - yt) * (0.35 + dy)
                b += P(f'M{xx-7},{yy} L{xx-2},{yy-7} L{xx+8},{yy-4} L{xx+6},{yy+6} L{xx-4},{yy+7} Z', '#7d6f55', 1, layers[xeno][1])
        b += ''.join(L(x - w / 2 - 2 + k * 5, bot - 4 - k * 3, x - w / 2 - 6 + k * 5, bot - 10 - k * 3, '#7a3b2e', 1) for k in range(0))
        b += T(x, (yt + bot) / 2 - 6, esc(s), 14, '#fff', w='800')
    for x, y, s in tags: b += tag(x, y, s, LBL, 13)
    b = b.replace(f"<rect x='{x0:.1f}' y='{bot:.1f}'", f"<rect x='{x0:.1f}' y='{bot:.1f}'")
    return svg(W, H, b, W)


def strata_cols(cols, W=360, H=250, title=None, key=None):
    """여러 지역 지층 대비: cols=[(지역명, [(층 이름, 색, 두께, 화석/글)] 위→아래)]; key=(이름 →선 연결)."""
    n = len(cols); cw = (W - 20) / n
    b = frame(W, H, '#fbf8f0') + (cap(W, 16, title) if title else '')
    top = 40 if title else 28
    ys = {}
    for i, (nm, ls) in enumerate(cols):
        x = 10 + cw * i + cw * 0.18; w = cw * 0.46; y = top
        b += T(x + w / 2, top - 12, esc(nm), 13, NAVY, w='800')
        tot = sum(l[2] for l in ls); sc = (H - top - 12) / tot
        for lab, c, t, txt in ls:
            h = t * sc; b += R(x, y, w, h, c, '#7d6f55', 1, 0)
            if c in ('#c2574a',): pass
            b += T(x + w / 2, y + h / 2, esc(lab), 13, NAVY, w='800')
            if txt: b += T(x + w + 4, y + h / 2, esc(txt), 11.5, INK, 'start', '700')
            ys.setdefault(lab, []).append((x, x + w, y, y + h)); y += h
    if key:
        for lab in key:
            p = ys.get(lab, [])
            for a, z in zip(p, p[1:]): b += L(a[1], a[2], z[0], z[2], GRY, 1, dash='3 3') + L(a[1], a[3], z[0], z[3], GRY, 1, dash='3 3')
    return svg(W, H, b, W)


def sedstruct(kinds=('사층리', '점이 층리', '연흔', '건열'), W=360, H=180, hide=False):
    """퇴적 구조 4가지 모식도."""
    n = len(kinds); cw = (W - 10) / n; b = frame(W, H, '#fbf8f0')
    for i, k in enumerate(kinds):
        x = 5 + cw * i + 8; w = cw - 16; y = 24; h = H - 60
        b += R(x, y, w, h, '#efe2c4', '#7d6f55', 1, 3)
        if k == '사층리':
            for j in range(3):
                yy = y + 8 + j * h / 3
                b += L(x, yy + h / 3 - 4, x + w, yy + h / 3 - 4, '#7d6f55', 1.4)
                for m in range(5): b += P(f'M{x+4+m*w/5},{yy+h/3-6} Q{x+8+m*w/5},{yy+4} {x+w/5+10+m*w/5},{yy+2}', '#7d6f55', 1)
        elif k == '점이 층리':
            for j in range(4):
                r_ = 4.2 - j; c_ = 18 - j * 3
                for m in range(c_):
                    b += C(x + 6 + (m * 37 % int(w - 10)), y + 8 + j * h / 4 + (m * 13 % int(h / 4 - 8)), max(r_, 0.8), '#9b8a66', '#7d6f55', 0.6)
        elif k == '연흔':
            for j in range(4):
                yy = y + 18 + j * h / 4
                b += P('M' + ' '.join(f'{"L" if m else ""}{x+m*w/24:.1f},{yy - 5*abs(math.sin(m*math.pi/4)):.1f}' for m in range(25)), '#7d6f55', 1.4)
        elif k == '건열':
            b += R(x, y, w, h, '#e8d6ae', '#7d6f55', 1, 3)
            for m in range(4):
                xx = x + w * (m + 0.5) / 4; b += P(f'M{xx-6},{y} L{xx+2},{y+h*0.35} L{xx-3},{y+h*0.6} L{xx},{y+h*0.62}', '#5a4a30', 1.8)
            b += L(x, y + h * 0.62, x + w, y + h * 0.62, '#7d6f55', 1.2)
        elif k == '층리':
            for j in range(5): b += L(x, y + j * h / 5, x + w, y + j * h / 5, '#7d6f55', 1.3)
        lab = '(가)(나)(다)(라)'[i * 3:i * 3 + 3] if hide else k
        b += T(x + w / 2, H - 22, esc(lab), 13.5, NAVY, w='800')
    return svg(W, H, b, W)


def igneous(W=360, H=230, hide=False, tags=()):
    """화성암 분류: 가로 SiO2 함량(염기성 ← 52 % → 중성 ← 63 % → 산성), 세로 결정 크기(화산암·심성암)."""
    b = frame(W, H); x0, x1, y0, y1 = 80, W - 14, 46, H - 50
    cw = (x1 - x0) / 3; ch = (y1 - y0) / 2
    names = [['현무암', '안산암', '유문암'], ['반려암', '섬록암', '화강암']] if not hide else [['A', 'B', 'C'], ['D', 'E', 'F']]
    for r in range(2):
        for c in range(3):
            b += R(x0 + c * cw, y0 + r * ch, cw, ch, ['#5f6773', '#9aa1ab', '#e6e0d6'][c], '#fff', 2, 0)
            b += T(x0 + c * cw + cw / 2, y0 + r * ch + ch / 2, names[r][c], 15, '#fff' if c < 2 else NAVY, w='800')
    b += T(x0 - 6, y0 + ch / 2 - 8, '화산암', 13, NAVY, 'end', '800') + T(x0 - 6, y0 + ch / 2 + 10, '(세립질)', 11, GRY, 'end', '700')
    b += T(x0 - 6, y0 + ch * 1.5 - 8, '심성암', 13, NAVY, 'end', '800') + T(x0 - 6, y0 + ch * 1.5 + 10, '(조립질)', 11, GRY, 'end', '700')
    for i, s in enumerate(['염기성암', '중성암', '산성암']): b += T(x0 + cw * i + cw / 2, y0 - 12, s, 12.5, NAVY, w='800')
    b += T(x0 + cw, y1 + 14, '52 %', 11.5, INK, w='700') + T(x0 + 2 * cw, y1 + 14, '63 %', 11.5, INK, w='700')
    b += L(x0, y1 + 30, x1, y1 + 30, INK, 1.6, 'k') + T((x0 + x1) / 2, y1 + 42, 'SiO₂ 함량 증가 → 밝은색, 밀도 작음', 11.5, INK, w='700')
    b += T(12, 18, '색: 어두움 ↔ 밝음', 11, GRY, 'start', '700')
    for x, y, s in tags: b += tag(x, y, s, LBL, 13)
    return svg(W, H, b, W)


def foldfig(W=360, H=200, hide=False):
    """습곡: 배사(위로 볼록)·향사(아래로 오목)와 횡압력."""
    b = frame(W, H, '#fbf8f0')
    for k in range(4):
        y = 70 + k * 22
        d = 'M30,' + f'{y}' + ''.join(f' L{30+i*3:.1f},{y - 34*math.sin(i*3/300*2*math.pi):.1f}' for i in range(101))
        b += P(d, '#7d6f55', 2.2)
    b += L(6, 110, 26, 110, RED, 3, 'r') + L(W - 6, 110, W - 26, 110, RED, 3, 'r')
    b += T(105, 22, '배사' if not hide else 'A', 14, NAVY, w='800') + T(255, 178, '향사' if not hide else 'B', 14, NAVY, w='800')
    b += T(W / 2, H - 6, '양쪽에서 미는 힘(횡압력)', 12, RED, w='800')
    return svg(W, H, b, W)


def faultfig(kind='normal', W=300, H=200, hide=False, lab=None):
    """단층: 정단층(장력, 상반 아래로) / 역단층(횡압력, 상반 위로) / 주향 이동."""
    b = frame(W, H, '#fbf8f0'); fx0, fx1, top, bot = W * 0.38, W * 0.62, 40, H - 20
    dy = 26 if kind == 'normal' else -26
    for k in range(4):
        y = top + 12 + k * 30
        b += L(14, y, fx0 + (fx1 - fx0) * (y - top) / (bot - top), y, '#7d6f55', 2.2)
        b += L(fx0 + (fx1 - fx0) * (y + dy - top) / (bot - top), y + dy, W - 14, y + dy, '#7d6f55', 2.2)
    b += L(fx0, top - 10, fx1 + 8, bot, RED, 3)
    b += T(W * 0.2, top - 14, '하반', 13, NAVY, w='800') + T(W * 0.8, top - 14, '상반', 13, NAVY, w='800')
    if kind == 'normal':
        b += L(30, H / 2, 6, H / 2, COLD, 3, 'k') + L(W - 30, H / 2, W - 6, H / 2, COLD, 3, 'k')
        b += L(W * 0.72, H * 0.42, W * 0.72, H * 0.42 + 26, RED, 2.4, 'r')
    else:
        b += L(6, H / 2, 30, H / 2, COLD, 3, 'k') + L(W - 6, H / 2, W - 30, H / 2, COLD, 3, 'k')
        b += L(W * 0.72, H * 0.52, W * 0.72, H * 0.52 - 26, RED, 2.4, 'r')
    nm = lab or (('정단층(장력)' if kind == 'normal' else '역단층(횡압력)') if not hide else '')
    if nm: b += T(W / 2, 16, esc(nm), 13.5, NAVY, w='800')
    return svg(W, H, b, W)


def unconfs(W=360, H=170, hide=False):
    """부정합 3종: 평행 부정합·경사 부정합·난정합."""
    cw = (W - 10) / 3; b = frame(W, H, '#fbf8f0')
    for i, nm in enumerate(['평행 부정합', '경사 부정합', '난정합']):
        x = 5 + cw * i + 8; w = cw - 16; y = 18; h = H - 56; ym = y + h * 0.48
        for k in range(3): b += L(x, y + 10 + k * 14, x + w, y + 10 + k * 14, '#7d6f55', 1.6)
        if i == 0:
            for k in range(3): b += L(x, ym + 16 + k * 14, x + w, ym + 16 + k * 14, '#7d6f55', 1.6)
        elif i == 1:
            for k in range(5): b += L(x + k * 18 - 20, y + h, x + k * 18 + 20, ym + 4, '#7d6f55', 1.6)
        else:
            b += R(x, ym + 4, w, y + h - ym - 4, '#e7b9a8', 'none', 0, 0) + ''.join(T(x + 8 + (m % 4) * w / 4, ym + 16 + (m // 4) * 12, '+', 11, '#8a3b2e', w='800') for m in range(12))
        b += P('M' + ' L'.join(f'{x+w*j/20:.1f},{ym + 3*math.sin(j*1.7):.1f}' for j in range(21)), RED, 2.2)
        b += R(x, y, w, h, 'none', '#7d6f55', 1, 0)
        b += T(x + w / 2, H - 22, esc(nm if not hide else '(가)(나)(다)'[i * 3:i * 3 + 3]), 13, NAVY, w='800')
    return svg(W, H, b, W)


def decay(W=360, H=240, half=1, unit='억 년', title=None, marks=(), both=True):
    """방사성 동위 원소 붕괴 곡선(모원소 감소·자원소 증가)."""
    pts = curve(lambda t: 100 * 0.5 ** (t / half), 0, 4 * half)
    ser = [('모원소', BLU, pts)] + ([('자원소', RED, [(t, 100 - v) for t, v in pts], 'dash')] if both else [])
    return G(ser, (0, 4 * half), (0, 100), f'시간({unit})', '양(%)', W, H, xt=[half * k for k in range(5)], yt=[25, 50, 75, 100], hl=[25, 50], vl=[half, 2 * half], marks=list(marks), title=title)


def decays(items, tmax=4, W=360, H=240, title=None, unit='억 년'):
    """여러 원소 모원소 곡선 비교: items=[(이름, 반감기, 색)]."""
    ser = [(nm, c, curve(lambda t, h=h: 100 * 0.5 ** (t / h), 0, tmax)) for nm, h, c in items]
    return G(ser, (0, tmax), (0, 100), f'시간({unit})', '모원소 양(%)', W, H, xt=list(range(0, tmax + 1)), yt=[25, 50, 75, 100], hl=[25, 50], title=title)


def contact(W=360, H=200, tags=()):
    """접촉 변성: 마그마 관입부 주변의 변성대(사암 → 규암, 석회암 → 대리암, 셰일 → 혼펠스)."""
    b = frame(W, H, '#fbf8f0')
    cols = [('셰일', '#b9b0a0'), ('석회암', '#e0e3e6'), ('사암', '#e7d3a8')]
    for i, (nm, c) in enumerate(cols): b += R(10, 20 + i * 54, W - 20, 54, c, '#7d6f55', 1, 0) + T(40, 47 + i * 54, nm, 13, NAVY, w='800')
    b += P(f'M{W/2-40},{H-18} Q{W/2-46},90 {W/2},54 Q{W/2+46},90 {W/2+40},{H-18} Z', 'none', 0, '#f3b37a')
    b += P(f'M{W/2-26},{H-18} Q{W/2-30},104 {W/2},74 Q{W/2+30},104 {W/2+26},{H-18} Z', '#7a3b2e', 1.2, '#c2574a') + T(W / 2, 140, '마그마', 13, '#fff', w='800')
    b += T(W / 2 + 70, 30, '주황 = 변성대(접촉부)', 11.5, '#b35c00', 'start', '700')
    for x, y, s in tags: b += tag(x, y, s, LBL, 13)
    return svg(W, H, b, W)


def korea_park(W=320, H=320, pts=None):
    """우리나라 국가지질공원 위치(대략) 모식 지도."""
    b = frame(W, H, '#d8ecff')
    b += P('M120,20 L150,30 L170,40 L196,80 L214,120 L226,170 L220,230 L200,262 L160,276 L120,270 L100,250 L112,220 L96,200 L104,170 L86,150 L100,120 L84,90 L100,60 L90,36 Z', '#8a7a55', 1.2, LAND)
    b += f"<ellipse cx='120' cy='{H-18}' rx='34' ry='12' fill='{LAND}' stroke='#8a7a55'/>" + T(176, H - 16, '제주도', 12, '#6b4f2a', 'start', '800')
    b += C(262, 110, 6, LAND, '#8a7a55', 1) + T(262, 128, '울릉도·독도', 11.5, '#6b4f2a', w='800')
    pts = pts or [(120, H - 18, '제주도'), (262, 110, ''), (130, 70, '한탄강'), (180, 90, '강원'), (206, 230, '부산'), (190, 150, '경북 동해안'), (150, 210, '무등산권'), (110, 240, '전북 서해안')]
    for x, y, s in pts: b += C(x, y, 5, RED, '#fff', 1.4) + (T(x + 8, y - 6, esc(s), 11.5, INK, 'start', '800') if s and s != '제주도' else '')
    return svg(W, H, b, W)


# ======================= Ⅲ 태양계·별·우주 =======================
SPACE = '#0f1b33'


def models(kind='ptolemy', W=300, H=240, title=None):
    """우주관: ptolemy(지구 중심, 주전원) / copernicus(태양 중심) / tycho(지구 중심 + 행성은 태양 주위)."""
    b = frame(W, H, SPACE); cx, cy = W / 2, H / 2 + 8
    ttl = title if title is not None else {'ptolemy': '프톨레마이오스(지구 중심설)', 'copernicus': '코페르니쿠스(태양 중심설)', 'tycho': '티코 브라헤(절충설)'}[kind]
    if ttl: b += T(W / 2, 16, esc(ttl), 13, '#fff', w='800')
    E = lambda x, y: C(x, y, 9, '#3a6bd1', '#9db5ff', 1.5) + T(x, y + 19, '지구', 11, '#fff', w='800')
    S = lambda x, y: C(x, y, 12, '#ffb000', '#ffd84d', 1.5) + T(x, y + 22, '태양', 11, '#fff', w='800')
    orb = lambda r, c='#7f93bd': C(cx, cy, r, 'none', c, 1.1)
    if kind == 'ptolemy':
        b += E(cx, cy) + orb(46) + orb(98)
        b += C(cx + 46 * 0.6, cy - 46 * 0.8, 8, 'none', '#ff9a2a', 1.2) + C(cx + 46 * 0.6 + 8, cy - 46 * 0.8, 3, '#ffd', 'none', 0) + T(cx + 46 * 0.6 + 14, cy - 46 * 0.8 - 8, '금성', 10.5, '#fff', 'start', '700')
        b += L(cx, cy, cx + 98 * 0.98, cy + 98 * 0.2, '#ffd84d', 0.8, dash='2 3') + S(cx - 74, cy + 30)
        b += C(cx + 98 * 0.7, cy + 98 * 0.7, 14, 'none', '#ff9a2a', 1.2) + C(cx + 98 * 0.7 + 14, cy + 98 * 0.7, 3.5, '#f66', 'none', 0) + T(cx + 98 * 0.7 - 2, cy + 98 * 0.7 - 22, '화성', 10.5, '#fff', w='700')
        b += T(14, H - 12, '주전원', 11, '#ff9a2a', 'start', '800')
    elif kind == 'copernicus':
        b += S(cx, cy)
        for r, nm, c in ((32, '금성', '#ffd'), (60, '지구', '#3a6bd1'), (92, '화성', '#f66')):
            b += orb(r); b += C(cx + r * 0.7, cy - r * 0.7, 5 if nm != '지구' else 7, c, '#fff', 1) + T(cx + r * 0.7 + 8, cy - r * 0.7 - 6, nm, 10.5, '#fff', 'start', '700')
    else:
        b += E(cx, cy) + orb(70, '#ffd84d')
        sx, sy = cx + 70 * 0.7, cy - 70 * 0.7
        b += S(sx, sy) + C(sx, sy, 26, 'none', '#7f93bd', 1) + C(sx, sy, 60, 'none', '#7f93bd', 1)
        b += C(sx - 26, sy, 4, '#ffd', 'none', 0) + T(sx - 30, sy - 8, '금성', 10.5, '#fff', 'end', '700') + C(sx - 50, sy + 30, 4, '#f66', 'none', 0) + T(sx - 56, sy + 34, '화성', 10.5, '#fff', 'end', '700')
        b += C(cx, cy, 24, 'none', '#7f93bd', 1) + C(cx - 24, cy, 3.5, '#ddd', 'none', 0) + T(cx - 28, cy - 8, '달', 10.5, '#fff', 'end', '700')
    return svg(W, H, b, W)


def retro(W=360, H=300, tags=True):
    """외행성(화성)의 겉보기 운동: 지구(1~7)·화성(1~7) 위치, 시선, 위쪽 별자리 띠의 겉보기 위치.
    1→2 순행, 2→6 역행(충 = 4 무렵), 6→7 순행. 공전은 시계 반대 방향(지구 북극 위에서 봄)."""
    b = frame(W, H, SPACE); cx, cy = W / 2, H - 34
    b += C(cx, cy, 8, '#ffb000', '#ffd84d', 1) + T(cx, cy + 16, '태양', 10.5, '#fff', w='800')
    rE, rM = 80, 122
    b += P(f'M{cx-rE},{cy} A{rE},{rE} 0 0 1 {cx+rE},{cy}', '#7f93bd', 1) + P(f'M{cx-rM},{cy} A{rM},{rM} 0 0 1 {cx+rM},{cy}', '#7f93bd', 1)
    sky = 40; b += R(14, sky - 16, W - 28, 30, '#1d2c4f', '#3a4c78', 1, 6) + T(18, sky - 24, '별자리 배경(겉보기 위치)', 11, '#ffd84d', 'start', '700')
    prev = None
    for k in range(7):
        aE = math.radians(90 + (k - 3) * 20); aM = math.radians(90 + (k - 3) * 20 / 1.88)
        ex, ey = cx + rE * math.cos(aE), cy - rE * math.sin(aE); mx, my = cx + rM * math.cos(aM), cy - rM * math.sin(aM)
        ang = math.degrees(math.atan2(ey - my, mx - ex))
        px = cx - (ang - 90) * 16; py = sky - 4 + (k % 2) * 8
        b += L(ex, ey, mx + (mx - ex) * 0.25, my + (my - ey) * 0.25, '#9db5ff', 0.8, dash='2 3')
        b += C(ex, ey, 3.5, '#3a6bd1', '#fff', 0.8) + C(mx, my, 3.5, '#f66', '#fff', 0.8)
        if tags: b += T(ex, ey + 12, str(k + 1), 10.5, '#9db5ff', w='800') + T(mx + (mx - cx) * 0.08, my - 10, str(k + 1), 10.5, '#f99', w='800')
        if prev: b += L(prev[0], prev[1], px, py, '#ffd84d', 1, '')
        b += C(px, py, 3.2, '#ffd84d', 'none', 0) + T(px, py + (11 if k % 2 else -9), str(k + 1), 10, '#ffd84d', w='800')
        prev = (px, py)
    b += T(W - 8, H - 10, '파랑: 지구, 빨강: 화성', 11, '#fff', 'end', '700') + T(16, sky + 28, '동 ←', 11, '#cfe0ff', 'start', '700') + T(W - 16, sky + 28, '→ 서', 11, '#cfe0ff', 'end', '700')
    return svg(W, H, b, W)


def inner_pos(W=320, H=280, hide=True, planet='금성'):
    """내행성의 위치: 내합·외합·동방 최대 이각·서방 최대 이각 (지구 북극 위에서 본 그림)."""
    b = frame(W, H, SPACE); cx, cy = W / 2, H / 2 - 10
    rP, rE = 70, 118
    b += C(cx, cy, 10, '#ffb000', '#ffd84d', 1) + C(cx, cy, rP, 'none', '#7f93bd', 1)
    ex, ey = cx, cy + rE
    b += C(ex, ey, 8, '#3a6bd1', '#9db5ff', 1.4) + T(ex + 14, ey + 4, '지구', 11.5, '#fff', 'start', '800')
    ang = math.degrees(math.asin(rP / rE))
    pos = {'내합': (cx, cy + rP), '외합': (cx, cy - rP)}
    for sgn, nm in ((1, '동방 최대 이각'), (-1, '서방 최대 이각')):
        a = math.radians(90 + sgn * (90 - ang))
        # 접점: 지구에서 그은 접선과 궤도의 접점
        th = math.atan2(ey - cy, ex - cx) + sgn * math.acos(rP / rE)
        pos[nm] = (cx + rP * math.cos(th), cy + rP * math.sin(th))
        b += L(ex, ey, pos[nm][0] + (pos[nm][0] - ex) * 0.3, pos[nm][1] + (pos[nm][1] - ey) * 0.3, '#9db5ff', 0.9, dash='3 3')
    lab = ['A', 'B', 'C', 'D']
    for i, nm in enumerate(['내합', '외합', '동방 최대 이각', '서방 최대 이각']):
        x, y = pos[nm]; b += C(x, y, 5, '#ffe9a8', '#fff', 1)
        b += T(x + (14 if x >= cx else -14), y - 10, lab[i] if hide else nm, 12, '#ffd84d', 'start' if x >= cx else 'end', '800')
    b += T(W / 2, H - 10, '지구 북극 위에서 본 모습 (공전: 시계 반대 방향)', 11, '#fff', w='700')
    return svg(W, H, b, W)


def eclipse(kind='solar', W=360, H=170):
    """일식(달이 태양과 지구 사이, 본그림자 → 개기 일식) / 월식(지구 그림자 속 달)."""
    b = frame(W, H, SPACE); cy = H / 2
    b += C(36, cy, 30, '#ffb000', '#ffd84d', 1.5) + T(36, cy + 44, '태양', 11.5, '#fff', w='800')
    if kind == 'solar':
        mx, ex = 190, 310
        b += P(f'M36,{cy-30} L{mx},{cy-7} L{ex+10},{cy+4} L{ex+10},{cy-4} L{mx},{cy+7} L36,{cy+30}', 'none', 0, '#000').replace("fill='#000'", "fill='#000' fill-opacity='0.0'")
        b += P(f'M{mx},{cy-7} L{ex-4},{cy-2} L{ex-4},{cy+2} L{mx},{cy+7} Z', 'none', 0, '#111')
        b += P(f'M{mx},{cy-7} L{ex+2},{cy+20} L{ex+2},{cy-20} Z', 'none', 0, '#555').replace("fill='#555'", "fill='#777' fill-opacity='0.45'").replace("L{0}".format(''), '')
        b += C(mx, cy, 7, '#ccc', '#fff', 1) + T(mx, cy - 18, '달', 11.5, '#fff', w='800')
        b += C(ex, cy, 22, '#3a6bd1', '#9db5ff', 1.4) + T(ex, cy + 36, '지구', 11.5, '#fff', w='800')
        b += T(W / 2, 16, '일식: 태양 - 달 - 지구 (삭)', 13, '#ffd84d', w='800')
    else:
        ex, mx = 200, 320
        b += C(ex, cy, 20, '#3a6bd1', '#9db5ff', 1.4) + T(ex, cy + 34, '지구', 11.5, '#fff', w='800')
        b += P(f'M{ex},{cy-20} L{W-4},{cy-6} L{W-4},{cy+6} L{ex},{cy+20} Z', 'none', 0, '#000')
        b += P(f'M{ex},{cy-20} L{W-4},{cy-36} L{W-4},{cy+36} L{ex},{cy+20} Z', 'none', 0, '#666').replace("fill='#666'", "fill='#666' fill-opacity='0.35'")
        b += C(mx, cy, 7, '#c55a3a', '#fff', 1) + T(mx, cy - 18, '달', 11.5, '#fff', w='800')
        b += T(W / 2, 16, '월식: 태양 - 지구 - 달 (망)', 13, '#ffd84d', w='800')
        b += T(W - 6, H - 10, '본그림자 속 달 → 개기 월식(붉게)', 11, '#fff', 'end', '700')
    return svg(W, H, b, W)


def moonorbit(W=320, H=280, hide=True):
    """달의 위상과 위치(지구 북극 위): 태양 빛이 왼쪽에서 옴, 위치 A~H."""
    b = frame(W, H, SPACE); cx, cy = W / 2 + 20, H / 2
    b += L(14, cy - 40, 50, cy - 40, '#ffd84d', 2, 'k') + L(14, cy, 50, cy, '#ffd84d', 2, 'k') + L(14, cy + 40, 50, cy + 40, '#ffd84d', 2, 'k') + T(30, cy + 64, '햇빛', 11, '#ffd84d', w='800')
    b += C(cx, cy, 18, '#3a6bd1', '#9db5ff', 1.4) + T(cx, cy, '지구', 10, '#fff', w='800')
    r = 90; lab = 'ABCDEFGH'
    for k in range(8):
        a = math.radians(180 + k * 45); x, y = cx + r * math.cos(a), cy - r * math.sin(a)
        b += C(x, y, 9, '#222', '#aaa', 1) + P(f'M{x},{y-9} A9,9 0 0 0 {x},{y+9} Z', 'none', 0, '#eee')
        b += T(x + 16 * math.cos(a), y - 16 * math.sin(a) + (2 if k % 4 else 0), lab[k] if hide else ['망', '하현', '삭', '상현'][0], 11.5, '#ffd84d', w='800') if hide else ''
    b += C(cx, cy, r, 'none', '#7f93bd', 0.8)
    return svg(W, H, b, W)


def hr(points=(), W=360, H=300, regions=True, title=None, lum=True):
    """H-R도: 가로 표면 온도(왼쪽 높음)·분광형, 세로 광도(태양=1, 로그). points=[(log T, log L, 글자)]."""
    x0, y0, x1, y1 = 58, H - 44, W - 16, (38 if title else 18)
    tl, tr = 4.6, 3.45
    sx = lambda lt: x0 + (x1 - x0) * (tl - lt) / (tl - tr)
    sy = lambda ll: y0 - (y0 - y1) * (ll + 4) / 10
    b = frame(W, H, SPACE) + (T(W / 2, 16, esc(title), 13, '#fff', w='800') if title else '')
    if regions:
        ms = [(4.55, 5), (4.3, 3.4), (4.0, 1.6), (3.76, 0), (3.6, -1.2), (3.5, -2.6)]
        d = 'M' + ' L'.join(f'{sx(a):.1f},{sy(c):.1f}' for a, c in ms)
        b += f"<path d='{d}' stroke='#9db5ff' stroke-width='14' stroke-opacity='.35' fill='none' stroke-linecap='round'/>"
        b += T(sx(4.1), sy(1.0) + 16, '주계열성', 12.5, '#cfe0ff', 'start', '800')
        b += f"<ellipse cx='{sx(3.65):.1f}' cy='{sy(2.4):.1f}' rx='26' ry='18' fill='#ff8a5a' fill-opacity='.35'/>" + T(sx(3.65), sy(2.4), '적색 거성', 11.5, '#ffd0b8', w='800')
        b += f"<ellipse cx='{sx(3.75):.1f}' cy='{sy(5.1):.1f}' rx='60' ry='10' fill='#ff8a5a' fill-opacity='.3'/>" + T(sx(3.75), sy(5.1), '초거성', 11.5, '#ffd0b8', w='800')
        b += f"<ellipse cx='{sx(4.2):.1f}' cy='{sy(-2.8):.1f}' rx='30' ry='12' fill='#fff' fill-opacity='.25'/>" + T(sx(4.2), sy(-2.8), '백색 왜성', 11.5, '#fff', w='800')
    b += L(x0, y0, x1, y0, '#cfe0ff', 1.6) + L(x0, y0, x0, y1, '#cfe0ff', 1.6)
    for t, s in ((4.48, '30000'), (4.0, '10000'), (3.76, '5800'), (3.5, '3000')):
        b += L(sx(t), y0, sx(t), y0 + 4, '#fff', 1) + T(sx(t), y0 + 13, s, 10.5, '#fff', w='600')
    for t, s in ((4.5, 'O'), (4.2, 'B'), (3.95, 'A'), (3.84, 'F'), (3.76, 'G'), (3.65, 'K'), (3.52, 'M')):
        b += T(sx(t), y0 + 27, s, 11, '#ffd84d', w='800')
    b += T(x1, y0 + 40 if H > 260 else y0 + 38, '표면 온도(K) → 낮음', 11, '#fff', 'end', '700')
    if lum:
        for ll in (-4, -2, 0, 2, 4):
            b += T(x0 - 5, sy(ll), '1' if ll == 0 else f'10{sup(ll)}', 10.5, '#fff', 'end', '600')
        b += T(6, y1 - 2, '광도(태양=1)', 11, '#fff', 'start', '700')
    b += C(sx(3.76), sy(0), 4.5, '#ffd84d', '#fff', 1) + T(sx(3.76) + 7, sy(0) - 9, '태양', 10.5, '#ffd84d', 'start', '800')
    for lt, ll, s in points:
        b += C(sx(lt), sy(ll), 5, '#fff', LBL, 1.6) + T(sx(lt) + 9, sy(ll) - 9, esc(s), 13, '#ffe08a', 'start', '800')
    return svg(W, H, b, W)


def planck(temps=((6000, 'A', '#4aa8ff'), (4500, 'B', '#ffb000'), (3000, 'C', '#ff6a4a')), W=360, H=240, title=None):
    """흑체 복사 곡선: 온도 높을수록 최대 복사 파장 짧고(빈) 복사 에너지 많음(슈테판-볼츠만)."""
    def pl(lam, T_):
        l = lam * 1e-9; return 1 / (l ** 5 * (math.exp(1.4388e-2 / (l * T_)) - 1))
    mx = max(pl(lam, temps[0][0]) for lam in range(100, 2001, 10))
    ser = [(nm, c, [(lam, pl(lam, t) / mx * 100) for lam in range(100, 2001, 20)]) for t, nm, c in temps]
    g = G(ser, (0, 2000), (0, 105), '파장(nm)', '복사 세기', W, H, xt=[0, 500, 1000, 1500, 2000], yt=[], title=title, labpos='max')
    return g


def galaxies(W=360, H=200, hide=False):
    """허블의 은하 분류: 타원 은하·정상 나선·막대 나선·불규칙 은하."""
    b = frame(W, H, SPACE); cw = (W - 10) / 4
    nm = ['타원 은하', '나선 은하', '막대 나선', '불규칙 은하'] if not hide else ['(가)', '(나)', '(다)', '(라)']
    for i in range(4):
        cx, cy = 5 + cw * i + cw / 2, H / 2 - 10
        if i == 0:
            for k in range(5, 0, -1): b += f"<ellipse cx='{cx}' cy='{cy}' rx='{7*k}' ry='{5*k}' fill='#ffe3a8' fill-opacity='{0.12+0.1*(5-k)}'/>"
        elif i in (1, 2):
            b += f"<ellipse cx='{cx}' cy='{cy}' rx='9' ry='9' fill='#ffe3a8'/>"
            if i == 2: b += f"<rect x='{cx-22}' y='{cy-4}' width='44' height='8' rx='4' fill='#ffe3a8' fill-opacity='.8'/>"
            for s in (0, 180):
                a0 = math.radians(s); r0 = 9 if i == 1 else 22; px = cx + (r0 if s == 0 else -r0); pts = []
                for t in range(0, 200, 10):
                    a = a0 + math.radians(t); r = r0 + t * 0.12
                    pts.append((cx + r * math.cos(a), cy + r * math.sin(a) * 0.9))
                b += P('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts), '#9fd0ff', 3.2)
        else:
            import random
            rr = random.Random(3)
            for k in range(26): b += C(cx + rr.gauss(0, 12), cy + rr.gauss(0, 9), rr.uniform(1.2, 3.2), '#bfe0ff', 'none', 0)
        b += T(cx, H - 22, nm[i], 12.5, '#fff', w='800')
    return svg(W, H, b, W)


def milky(W=360, H=220, tags=()):
    """우리은하 옆모습(원반·팽대부·헤일로·구상 성단)과 태양 위치."""
    b = frame(W, H, SPACE); cx, cy = W / 2, H / 2
    b += f"<ellipse cx='{cx}' cy='{cy}' rx='{W/2-16}' ry='{H/2-14}' fill='none' stroke='#7f93bd' stroke-dasharray='4 4'/>" + T(30, 22, '헤일로', 12, '#cfe0ff', 'start', '800')
    b += f"<ellipse cx='{cx}' cy='{cy}' rx='{W/2-40}' ry='12' fill='#9fd0ff' fill-opacity='.55'/>" + f"<ellipse cx='{cx}' cy='{cy}' rx='34' ry='24' fill='#ffe3a8' fill-opacity='.85'/>"
    b += T(cx, cy - 34, '팽대부(중심)', 12, '#ffe3a8', w='800') + T(cx - 110, cy + 26, '원반(나선팔)', 12, '#9fd0ff', w='800')
    b += C(cx + 92, cy, 4, '#ffd84d', 'none', 0) + T(cx + 92, cy + 22, '태양계', 11.5, '#ffd84d', w='800')
    import random
    rr = random.Random(5)
    for k in range(9):
        a = rr.uniform(0, 2 * math.pi); r = rr.uniform(0.45, 0.85)
        b += C(cx + (W / 2 - 20) * r * math.cos(a), cy + (H / 2 - 20) * r * math.sin(a), 3, '#ffb3b3', 'none', 0)
    b += T(W - 14, H - 12, '빨간 점: 구상 성단', 11, '#ffb3b3', 'end', '700')
    for x, y, s in tags: b += tag(x, y, s, LBL, 13)
    return svg(W, H, b, W)


def hubble(W=360, H=240, pts=None, title=None, slope=70):
    """허블 법칙: 거리–후퇴 속도(기울기 = 허블 상수)."""
    pts = pts or [(50, 3600, 'A'), (120, 8300, 'B'), (200, 14100, 'C')]
    ser = [('v = H₀ × r', RED, [(0, 0), (240, 240 * slope)])]
    return G(ser, (0, 250), (0, 18000), '거리(Mpc)', '후퇴 속도(km/s)', W, H, xt=[0, 100, 200], yt=[5000, 10000, 15000], marks=[(x, y, s) for x, y, s in pts], title=title)


def balloon(W=360, H=200):
    """풍선 모형: 풍선이 커지면 점(은하) 사이 거리 모두 증가 — 멀수록 빨리 멀어짐."""
    b = frame(W, H)
    for i, (r, s) in enumerate(((50, '팽창 전'), (78, '팽창 후'))):
        cx = 90 + i * 180; cy = H / 2 - 6
        b += C(cx, cy, r, '#fde3ef', '#d07aa0', 2)
        for (dx, dy, nm) in ((-0.4, -0.3, 'A'), (0.3, -0.2, 'B'), (0.1, 0.45, 'C')):
            b += C(cx + r * dx, cy + r * dy, 3.5, NAVY, 'none', 0) + T(cx + r * dx + 9, cy + r * dy - 6, nm, 12, NAVY, w='800')
        b += T(cx, H - 14, s, 13, NAVY, w='800')
    b += L(160, H / 2, 190, H / 2, INK, 2, 'k')
    return svg(W, H, b, W)


def cosmos_pie(W=300, H=240, hide=False):
    nm = ['암흑 에너지', '암흑 물질', '보통 물질'] if not hide else ['A', 'B', 'C']
    return pie([(nm[0], 68.3, '#4a3b8c'), (nm[1], 26.8, '#6a8ccf'), (nm[2], 4.9, '#f0a83a')], W, H, title='현재 우주의 구성')


def spectra_lines(rows, W=360, title=None):
    """흡수 스펙트럼 줄(적색 편이): rows=[(이름, 이동량 nm)] — 기준 선 위치 [430, 486, 656] 근처."""
    base = [434, 486, 656]
    return spectrum([(nm, 'ab', [x + dz for x in base]) for nm, dz in rows], W, 400, 700)


def lagrange_hz(W=360, H=230, stars=(('질량 큰 별', 2.0), ('태양', 1.0), ('질량 작은 별', 0.5)), hide=False):
    """생명 가능 지대: 별의 질량(광도)이 클수록 멀고 폭이 넓음."""
    b = frame(W, H); x0 = 112; sc = 70
    for i, (nm, m) in enumerate(stars):
        y = 40 + i * 64; L_ = m ** 3.5; a = math.sqrt(L_) * 0.95; z = math.sqrt(L_) * 1.37
        b += C(x0 - 40, y, 6 + 6 * m, '#ffb000', '#d68a00', 1) + T(x0 - 40, y + 24 + 4 * m, esc(nm), 11.5, NAVY, w='800')
        b += R(x0 + a * sc / 2, y - 12, max((z - a) * sc / 2, 6), 24, '#9be3b0', '#2e9d5b', 1, 4) if x0 + z * sc / 2 < W else R(x0 + a * sc / 2, y - 12, W - 14 - x0 - a * sc / 2, 24, '#9be3b0', '#2e9d5b', 1, 4)
    b += L(x0, H - 22, W - 14, H - 22, INK, 1.6, 'k') + T(W - 14, H - 8, '별로부터의 거리 →', 11.5, INK, 'end', '700')
    b += T(W / 2 + 40, 16, '초록 = 생명 가능 지대(액체 물)', 12, '#2e7d32', w='800')
    return svg(W, H, b, W)


def size_compare(W=360, H=180, items=(('A', 0.3, '#ffd84d'), ('B', 1, '#ff9a6a'), ('C', 2.4, '#ff6a4a'))):
    b = frame(W, H, SPACE); x = 30
    for nm, r, c in items:
        rr = 14 * r; b += C(x + rr, H / 2, rr, c, 'none', 0) + T(x + rr, H - 14, esc(nm), 13, '#fff', w='800'); x += 2 * rr + 40
    return svg(W, H, b, W)


def hlwind(W=360, H=190, hide=False):
    """북반구 지상 고기압(시계 방향으로 불어 나감, 하강 기류)·저기압(시계 반대 방향으로 불어 들어감, 상승 기류)."""
    b = frame(W, H)
    for i, (cx, kind) in enumerate(((W * 0.27, 'H'), (W * 0.73, 'L'))):
        cy = H / 2 - 4
        b += C(cx, cy, 30, 'none', '#9aa8c0', 1.2) + C(cx, cy, 58, 'none', '#9aa8c0', 1.2)
        for k in range(4):
            a = math.radians(45 + k * 90)
            if kind == 'H':  # 시계 방향 + 바깥
                x1, y1 = cx + 22 * math.cos(a), cy + 22 * math.sin(a); a2 = a + math.radians(40); x2, y2 = cx + 58 * math.cos(a2), cy + 58 * math.sin(a2)
            else:
                x1, y1 = cx + 62 * math.cos(a), cy + 62 * math.sin(a); a2 = a + math.radians(-40) * -1; a2 = a - math.radians(40); x2, y2 = cx + 24 * math.cos(a2), cy + 24 * math.sin(a2)
            b += L(x1, y1, x2, y2, COLD if kind == 'H' else WARM, 2.4, 'k')
        nm = ('고기압' if kind == 'H' else '저기압') if not hide else ('(가)', '(나)')[i]
        b += T(cx, cy, kind if not hide else '', 20, COLD if kind == 'H' else WARM, w='800') + T(cx, H - 12, nm, 13, NAVY, w='800')
    b += T(W / 2, 14, '북반구 지상 (위에서 본 모습)', 12, GRY, w='700')
    return svg(W, H, b, W)


def airmass(W=340, H=300, hide=False):
    """우리나라 주변 기단: 시베리아(한랭 건조, 겨울)·오호츠크해(한랭 다습, 초여름)·북태평양(고온 다습, 여름)·양쯔강(온난 건조, 봄·가을 → 이동성 고기압)."""
    b = frame(W, H, '#d8ecff')
    b += P('M2,2 L200,2 L190,60 L160,90 L150,130 L120,140 L100,200 L60,230 L2,240 Z', '#8a7a55', 1, LAND)
    b += P('M180,110 L196,104 L206,130 L212,170 L196,196 L178,192 L172,160 L166,130 Z', '#8a7a55', 1.2, '#f2e3c2')
    b += P(f'M{W-2},120 L{W-30},150 L{W-60},210 L{W-80},260 L{W-60},{H-2} L{W-2},{H-2} Z', '#8a7a55', 1, LAND)
    items = [('시베리아 기단', 70, 40, COLD, 180, 120), ('오호츠크해 기단', W - 80, 40, '#4aa8c9', 210, 130), ('북태평양 기단', W - 120, H - 30, WARM, 210, 180), ('양쯔강 기단', 60, 180, '#f0a83a', 172, 170)]
    for i, (nm, x, y, c, tx, ty) in enumerate(items):
        lab = nm if not hide else 'ABCD'[i]
        b += C(x, y, 24 if not hide else 16, c, '#fff', 1.5).replace(f"fill='{c}'", f"fill='{c}' fill-opacity='.85'") + T(x, y, esc(lab) if hide else '', 14, '#fff', w='800')
        if not hide: b += T(x, y + (34 if y < H / 2 else -34), esc(nm), 12.5, c, w='800')
        b += L(x + (tx - x) * 0.25, y + (ty - y) * 0.25, x + (tx - x) * 0.8, y + (ty - y) * 0.8, c, 2.4, 'k')
    b += T(190, 214, '한반도', 11.5, '#6b4f2a', w='800')
    return svg(W, H, b, W)


def station(W=360, H=250, title='실선: 기온, 점선: 기압(995~1015 hPa)'):
    """온대 저기압 통과 시 관측소 기록: 온난 전선 통과(기온↑) → 한랭 전선 통과(기온↓, 기압↑)."""
    tp = [(0, 8), (6, 9), (12, 10), (14, 15), (18, 16), (24, 16), (28, 15), (30, 8), (36, 6), (42, 5), (48, 6)]
    pr = [(0, 1012), (6, 1008), (12, 1004), (14, 1003), (18, 1002), (24, 1001), (28, 1000), (30, 1005), (36, 1009), (42, 1012), (48, 1014)]
    pr2 = [(x, (y - 995) / 20 * 20) for x, y in pr]
    return G([('기온(℃)', RED, tp), ('기압(눈금: 995~1015 hPa)', BLU, pr2, 'dash')], (0, 48), (0, 20), '시간(시)', '기온(℃)', W, H,
             xt=[0, 12, 24, 36, 48], yt=[5, 10, 15, 20], vl=[13, 29], marks=[(13, 18.5, '㉠'), (29, 18.5, '㉡')], title=title, legend=False)
