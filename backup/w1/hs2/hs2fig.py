# 고1 한국사2 (자이스토리 보강) 그림 도우미
# - 글자 그림(제시문·표·대화·신문·노트·흐름도·연표)은 HTML 16px 명조 (eth/htmlfig, hist/wfig)
# - 한반도 지도: hist/kmap.py (Natural Earth 해안선 캐시)
# - 동아시아 지도: Natural Earth 50m 국가 경계(/tmp/geo/countries50.geojson)를 단순화해 SVG로 (캐시 hs2/eamap_cache)
# - 유물·자료 그림: 실제 자료(박물관·기록물) 구도를 참고해 새로 그림 (원본 이미지 붙이지 않음)
import os, sys, json, math, html, zlib
H = os.path.dirname(os.path.abspath(__file__))
for p in ('../eth', '../soc', '../hist'):
    sys.path.insert(0, os.path.join(H, p))
from socfig import *          # ethfig(fig, bogi, bx, svg, T, L, R, C, P ...) + htmlfig(dtable, compare, boxes, news, note, dialog ...)
from htmlfig import dtable, compare, boxes, news, note, sheet, dialog, lecture, panel2, interview, classroom, comic, letter, qtable, flow as hflow, concept, bars, hbars
import wfig
from wfig import timeline, chart
import kmap

MJ = "'Nanum Myeongjo','HY신명조','바탕',Batang,serif"
E = html.escape


def hw(inner, mw=560):
    return f'<div class="hfig" style="max-width:{mw}px;margin:0 auto;text-align:left;font-size:16px;line-height:1.55;color:#222;font-family:{MJ}">{inner}</div>'


def cap(t):
    return f'<div style="text-align:center;font-weight:800;color:#1f3b73;font-size:17px;margin:2px 0 4px">{E(t)}</div>' if t else ''


def flow(items, title='', W=460):
    """흐름도(HTML). '*' 로 시작하면 노란 강조, '(가)' 같은 빈칸도 그대로"""
    return wfig.flow(items, W=W, title=title)


def saryo(text, title=None, src=None, W=560):
    """사료 상자: 옛 문서 느낌(미색 바탕, 이중 테두리), 출처는 오른쪽 아래"""
    h = ''
    if title: h += f'<div style="text-align:center;font-weight:800;color:#5a3d12;margin-bottom:4px">{E(title)}</div>'
    h += E(text).replace('\n', '<br>')
    if src: h += f'<div style="text-align:right;font-size:14px;color:#6b5a3c;margin-top:4px">- {E(src)} -</div>'
    return hw(f'<div style="background:#fbf6e8;border:3px double #a08a5a;border-radius:4px;padding:10px 14px">{h}</div>', W)


def poster(head, lines, sub=None, color='#b0302a', W=420):
    """포스터·전단(예: 물산 장려 운동 선전문, 표어 포스터)"""
    body = ''.join(f'<div style="margin:3px 0">{E(l)}</div>' for l in lines)
    return hw(f'<div style="border:4px solid {color};background:#fffdf5;border-radius:6px;padding:10px 12px;text-align:center">'
              f'<div style="font-size:22px;font-weight:900;color:{color};letter-spacing:2px;margin-bottom:6px">{E(head)}</div>'
              f'<div style="font-weight:700">{body}</div>'
              + (f'<div style="font-size:14px;color:#555;margin-top:6px">{E(sub)}</div>' if sub else '') + '</div>', W)


def card(title, rows, W=520, color='#1f3b73'):
    """탐구 카드·인물 카드: rows=[(항목, 내용)]"""
    tr = ''.join(f'<tr><th style="border:1px solid #b8c2d6;background:#eef2fa;color:{color};padding:5px 8px;white-space:nowrap">{E(a)}</th>'
                 f'<td style="border:1px solid #b8c2d6;padding:5px 8px">{E(b)}</td></tr>' for a, b in rows)
    return hw(cap(title) + f'<table style="border-collapse:collapse;width:100%;background:#fff">{tr}</table>', W)


def kmapf(**kw):
    """한반도 지도(kmap.svg 감싸기). bb='full'(만주 남부 포함) / 'pen'(한반도)"""
    return (kmap.svg(**kw).replace('font-family:sans-serif', 'font-family:' + MJ.replace("'", '&quot;'))
            .replace('font-size="10.5"', 'font-size="14"').replace('stroke-width="2.2" paint-order', 'stroke-width="3" paint-order'))


# ── 동아시아 지도 ─────────────────────────────
GEO = '/tmp/geo/countries50.geojson'
CACHE = os.path.join(H, 'eamap_cache'); os.makedirs(CACHE, exist_ok=True)
BB = {'ea': (104, 142, 28, 49), 'man': (119, 136, 37.5, 47.5), 'asia': (74, 146, 8, 50), 'ne': (112, 146, 30, 48)}
COLS = {'KOR': '#f2d58a', 'PRK': '#f2d58a', 'CHN': '#f3e6d3', 'JPN': '#e8d0d0', 'RUS': '#e2e6ee', 'MNG': '#ecece4', 'TWN': '#f3e6d3'}


def _proj(bb, W):
    x0, x1, y0, y1 = bb; c = math.cos(math.radians((y0 + y1) / 2)); k = W / ((x1 - x0) * c)
    return (lambda lon, lat: ((lon - x0) * c * k, (y1 - lat) * k)), round((y1 - y0) * k)


def _ea_paths(name, W):
    f = os.path.join(CACHE, f'{name}_{W}.json')
    if os.path.exists(f): return json.load(open(f))
    bb = BB[name]; Pj, Hh = _proj(bb, W); out = {}
    for ft in json.load(open(GEO))['features']:
        a3 = ft['properties'].get('ADM0_A3'); g = ft['geometry']
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        ds = []
        for poly in polys:
            ring = poly[0]
            if not any(bb[0] - 2 < x < bb[1] + 2 and bb[2] - 2 < y < bb[3] + 2 for x, y in ring): continue
            pts = []; last = None
            for x, y in ring:
                x = min(max(x, bb[0] - 1), bb[1] + 1); y = min(max(y, bb[2] - 1), bb[3] + 1)
                p = Pj(x, y)
                if last is None or abs(p[0] - last[0]) + abs(p[1] - last[1]) > 2.2: pts.append(p); last = p
            if len(pts) < 4: continue
            xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
            if max(xs) - min(xs) < 4 and max(ys) - min(ys) < 4: continue
            ds.append('M' + ' '.join('%.0f,%.0f' % p for p in pts) + 'Z')
        if ds: out[a3] = ''.join(ds)
    json.dump(out, open(f, 'w')); return out


def eamap(name='ea', dots=(), labels=(), arrows=(), routes=(), title='', W=400, legend=None, hl=None):
    """dots: (lon,lat,글자[,dx,dy]) / labels: (lon,lat,글자[,크기]) / arrows: ((lon,lat),(lon,lat)[,색]) / routes: ([(lon,lat)...],색) 이동 경로(번호 원)"""
    bb = BB[name]; Pj, Hh = _proj(bb, W); paths = _ea_paths(name, W)
    uid = str(zlib.crc32(repr((name, dots, labels, title)).encode()) % 10 ** 6)
    s = [f'<svg viewBox="0 0 {W} {Hh}" width="100%" style="max-width:{W}px;display:block;margin:6px auto;background:#dcecf7;border-radius:8px;font-family:{MJ.replace(chr(39), "&quot;")}" xmlns="http://www.w3.org/2000/svg">',
         f'<defs><marker id="ea{uid}" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#c0392b"/></marker></defs>']
    for a3, d in paths.items():
        c = (hl or {}).get(a3, COLS.get(a3, '#eee8da'))
        s.append(f'<path d="{d}" fill="{c}" stroke="#8a8270" stroke-width="0.6"/>')
    for pts, c in routes:
        q = [Pj(*p) for p in pts]
        s.append(f'<polyline points="{" ".join("%.0f,%.0f" % p for p in q)}" fill="none" stroke="{c}" stroke-width="2.6" stroke-dasharray="6 3" marker-end="url(#ea{uid})"/>')
    for a in arrows:
        p0 = Pj(*a[0]); p1 = Pj(*a[1]); c = a[2] if len(a) > 2 else '#c0392b'
        mid = ((p0[0] + p1[0]) / 2 + (p1[1] - p0[1]) * 0.12, (p0[1] + p1[1]) / 2 - (p1[0] - p0[0]) * 0.12)
        s.append(f'<path d="M{p0[0]:.0f},{p0[1]:.0f} Q{mid[0]:.0f},{mid[1]:.0f} {p1[0]:.0f},{p1[1]:.0f}" fill="none" stroke="{c}" stroke-width="2.6" marker-end="url(#ea{uid})"/>')
    for lb in labels:
        lon, lat, t = lb[:3]; fs = lb[3] if len(lb) > 3 else 15
        x, y = Pj(lon, lat)
        s.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{fs}" font-weight="800" text-anchor="middle" fill="#5a4a30" stroke="#fff" stroke-width="3" paint-order="stroke">{E(t)}</text>')
    for d in dots:
        lon, lat, t = d[:3]; dx, dy = (d[3], d[4]) if len(d) > 4 else (6, 5)
        x, y = Pj(lon, lat)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="#c0392b" stroke="#fff" stroke-width="1.3"/>')
        if t: s.append(f'<text x="{x + dx:.0f}" y="{y + dy:.0f}" font-size="14.5" font-weight="700" text-anchor="{"start" if dx >= 0 else "end"}" fill="#222" stroke="#fff" stroke-width="3" paint-order="stroke">{E(t)}</text>')
    s.append('</svg>')
    out = ''.join(s)
    lg = ''
    if legend:
        lg = '<div style="text-align:center;font-size:15px;margin-top:2px">' + ' · '.join(E(x) for x in legend) + '</div>'
    return hw(cap(title) + out + lg, W) if (title or legend) else out


# ── 6·25 전쟁 전선(한반도) ─────────────────────
LINES = {
    'nak': [(128.35, 36.55), (128.65, 36.35), (129.0, 36.1), (129.4, 36.05)],   # 낙동강 방어선(대략: 왜관-영천-포항)
    'nak2': [(128.35, 36.55), (128.4, 35.9), (128.45, 35.45), (128.7, 35.2)],
    '38': [(124.6, 38.0), (126.0, 38.0), (127.0, 38.0), (128.0, 38.0), (128.6, 38.0)],
    'max': [(124.4, 40.1), (125.5, 40.6), (126.8, 41.4), (128.0, 41.6), (129.5, 42.1)],
    '14': [(126.1, 37.0), (127.0, 37.0), (128.0, 37.1), (129.3, 37.0)],
    'dmz': [(126.1, 37.75), (126.7, 37.95), (127.1, 38.2), (127.6, 38.3), (128.1, 38.3), (128.5, 38.6)],
}


def war(stage, title='', W=None):
    """6·25 전쟁 지도: stage = 'a'(북한군 남침·낙동강), 'b'(인천 상륙·북진), 'c'(중국군 개입·1·4 후퇴), 'd'(정전·휴전선)"""
    lines = []; arrows = []; marks = []; labels = []
    if stage == 'a':
        lines = [(LINES['38'], '#555'), (LINES['nak2'], '#1d4fa0')]
        arrows = [([(126.9, 38.0), (127.0, 37.0), (127.6, 36.2)], '#c02020'), ([(127.9, 38.0), (128.2, 37.0), (128.3, 36.5)], '#c02020')]
        labels = [(128.9, 35.6, '(가) 방어선', 14)]; marks = [(129.07, 35.18, '부산', 6)]
    elif stage == 'b':
        lines = [(LINES['38'], '#555')]
        arrows = [([(126.6, 37.45), (126.9, 38.5), (125.8, 39.4), (125.0, 40.0)], '#1d4fa0'), ([(128.7, 36.3), (128.3, 37.8), (127.6, 39.4), (128.9, 41.0)], '#1d4fa0')]
        marks = [(126.62, 37.47, '인천', -6), (124.4, 40.1, '압록강', 6)]
    elif stage == 'c':
        lines = [(LINES['38'], '#555'), (LINES['14'], '#c02020')]
        arrows = [([(125.0, 40.5), (125.8, 39.0), (126.9, 37.6)], '#c02020'), ([(127.5, 40.0), (127.3, 37.4)], '#c02020')]
        marks = [(127.6, 39.8, '흥남', 6), (126.98, 37.55, '서울', 6)]
    else:
        lines = [(LINES['38'], '#999'), (LINES['dmz'], '#c02020')]
        marks = [(126.68, 37.95, '판문점', -6)]
        labels = [(127.9, 38.75, '휴전선', 15)]
    s = kmapf(lines=lines, arrows=arrows, marks=marks, labels=labels + [(126.0, 38.2, '38도선', 13)], title='', bb='pen')
    return hw(cap(title) + s, 320) if title else s


# ── 유물·자료 그림 (실제 자료 구도 참고, 새로 그림) ──────────
def _sv(W, Hh, body, mw=300):
    return f'<svg viewBox="0 0 {W} {Hh}" width="100%" style="max-width:{mw}px;display:block;margin:6px auto;font-family:{MJ.replace(chr(39), "&quot;")}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def taegeukgi(W=240):
    """태극기(1949년 제정 이전 독립운동기 태극기 구도: 흰 바탕, 가운데 태극, 네 모서리 건곤감리)"""
    w, h = 300, 200
    b = f'<rect x="1" y="1" width="{w-2}" height="{h-2}" fill="#fff" stroke="#999"/>'
    b += '<g transform="translate(150,100) rotate(33.7)"><circle r="50" fill="#0047a0"/><path d="M-50,0 A50,50 0 0 1 50,0 A25,25 0 0 1 0,0 A25,25 0 0 0 -50,0Z" fill="#cd2e3a"/></g>'
    def bars(cx, cy, ang, pat):
        g = ''
        for i, br in enumerate(pat):
            y = (i - 1) * 14
            if br: g += f'<rect x="-25" y="{y-5}" width="50" height="10" fill="#000"/>'
            else: g += f'<rect x="-25" y="{y-5}" width="22" height="10" fill="#000"/><rect x="3" y="{y-5}" width="22" height="10" fill="#000"/>'
        return f'<g transform="translate({cx},{cy}) rotate({ang})">{g}</g>'
    b += bars(62, 42, -56.3, [1, 1, 1]) + bars(238, 158, -56.3, [0, 0, 0]) + bars(238, 42, 56.3, [0, 1, 0]) + bars(62, 158, 56.3, [1, 0, 1])
    return _sv(w, h, b, W)


def gongchae(name='독립 공채', amount='百圓', W=300):
    """독립 공채 증서 구도(대한민국 임시 정부 발행): 테두리 장식, 가운데 큰 액면, 위 제목, 아래 발행 기관"""
    b = '<rect x="4" y="4" width="352" height="232" fill="#f6efd9" stroke="#7a5c2e" stroke-width="3"/>'
    b += '<rect x="14" y="14" width="332" height="212" fill="none" stroke="#7a5c2e" stroke-width="1.2" stroke-dasharray="4 2"/>'
    b += f'<text x="180" y="52" font-size="24" font-weight="900" text-anchor="middle" fill="#5a3d12">大韓民國 {E(name)}</text>'
    b += '<circle cx="180" cy="128" r="44" fill="none" stroke="#a0302a" stroke-width="3"/>'
    b += f'<text x="180" y="140" font-size="32" font-weight="900" text-anchor="middle" fill="#a0302a">{E(amount)}</text>'
    b += '<text x="70" y="132" font-size="15" text-anchor="middle" fill="#5a3d12">元金</text><text x="290" y="132" font-size="15" text-anchor="middle" fill="#5a3d12">利子</text>'
    b += '<text x="180" y="200" font-size="15" font-weight="700" text-anchor="middle" fill="#5a3d12">大韓民國 臨時政府 財務部</text>'
    return _sv(360, 240, b, W)


def stamp_poster(head, lines, W=300, color='#7a1f1f'):
    """일제 강점기 선전 포스터·벽보 구도(세로 긴 종이, 큰 표어)"""
    b = f'<rect x="4" y="4" width="232" height="312" fill="#f3ead2" stroke="#8a7a5a" stroke-width="2"/>'
    b += f'<rect x="18" y="18" width="204" height="70" fill="{color}"/>'
    b += f'<text x="120" y="64" font-size="26" font-weight="900" text-anchor="middle" fill="#fff">{E(head)}</text>'
    for i, l in enumerate(lines):
        b += f'<text x="120" y="{130 + i * 34}" font-size="19" font-weight="800" text-anchor="middle" fill="#2a1a0a">{E(l)}</text>'
    return _sv(240, 320, b, W)


def building(kind='prison', W=300):
    """'prison' 서대문 형무소 옥사(붉은 벽돌 2층, 가운데 출입구, 창살 창) / 'gov' 조선 총독부 청사(가운데 돔, 좌우 대칭 석조)"""
    if kind == 'prison':
        b = '<rect x="0" y="0" width="360" height="220" fill="#e8f0f6"/><rect x="0" y="190" width="360" height="30" fill="#cfc6b4"/>'
        b += '<rect x="30" y="70" width="300" height="122" fill="#a5483a" stroke="#6b2d24" stroke-width="2"/>'
        b += '<polygon points="20,72 180,30 340,72" fill="#555"/>'
        for r in range(2):
            for c in range(8):
                x = 48 + c * 36; y = 88 + r * 50
                if r == 1 and c in (3, 4): continue
                b += f'<rect x="{x}" y="{y}" width="20" height="26" fill="#2b2b2b"/>' + ''.join(f'<line x1="{x + 5 * k}" y1="{y}" x2="{x + 5 * k}" y2="{y + 26}" stroke="#999" stroke-width="1"/>' for k in range(1, 4))
        b += '<rect x="160" y="140" width="40" height="52" fill="#3a2a20"/>'
        for i in range(0, 300, 12): b += f'<line x1="{30+i}" y1="70" x2="{30+i}" y2="192" stroke="#8d3c30" stroke-width="0.5"/>'
        return _sv(360, 220, b, W)
    b = '<rect x="0" y="0" width="360" height="220" fill="#e8f0f6"/><rect x="0" y="196" width="360" height="24" fill="#cfc6b4"/>'
    b += '<rect x="20" y="96" width="320" height="100" fill="#d9d3c4" stroke="#8a8270" stroke-width="2"/>'
    b += '<rect x="140" y="70" width="80" height="126" fill="#e2dccd" stroke="#8a8270" stroke-width="2"/>'
    b += '<path d="M150,70 Q180,18 210,70Z" fill="#7d8f8a" stroke="#556" stroke-width="2"/><rect x="176" y="14" width="8" height="14" fill="#556"/>'
    for c in range(12):
        x = 30 + c * 26
        if 136 < x < 222: continue
        for r in range(3): b += f'<rect x="{x}" y="{106 + r * 30}" width="12" height="18" fill="#556"/>'
    for c in range(4): b += f'<rect x="{150 + c * 18}" y="150" width="8" height="46" fill="#bfb8a6" stroke="#8a8270"/>'
    return _sv(360, 220, b, W)


def leaflet(head, body, W=420):
    """격문·전단(세로 쓰기 느낌 대신 가로 쓰기, 붓글씨 제목)"""
    return hw(f'<div style="background:#f7f1e1;border:2px solid #6b5a3c;padding:10px 14px">'
              f'<div style="font-size:20px;font-weight:900;color:#8a1f1f;text-align:center;margin-bottom:6px">{E(head)}</div>'
              f'<div>{E(body)}</div></div>', W)


def tvnews(head, text, W=520):
    """방송 뉴스 화면"""
    return hw(f'<div style="background:#13233f;border-radius:8px;padding:8px;color:#fff">'
              f'<div style="font-size:13px;color:#9fb4d8">● 역사 속 오늘 뉴스</div>'
              f'<div style="background:#fff;color:#13233f;font-weight:900;padding:4px 8px;margin:6px 0;border-left:6px solid #c0392b">{E(head)}</div>'
              f'<div style="color:#e8eef8">{E(text)}</div></div>', W)


def stamp(text, sub='', color='#1d5c3a', W=200):
    """기념우표 구도(톱니 테두리, 그림 대신 글자 상징)"""
    b = '<rect x="2" y="2" width="196" height="236" fill="#fff" stroke="#bbb" stroke-dasharray="3 3"/>'
    b += f'<rect x="14" y="14" width="172" height="212" fill="{color}"/>'
    b += f'<text x="100" y="110" font-size="22" font-weight="900" text-anchor="middle" fill="#fff">{E(text)}</text>'
    if sub: b += f'<text x="100" y="144" font-size="14" text-anchor="middle" fill="#f0f0f0">{E(sub)}</text>'
    b += '<text x="100" y="210" font-size="13" text-anchor="middle" fill="#fff">대한민국 우표</text>'
    return _sv(200, 240, b, W)


def chart(series, xs, ymax=None, **kw):
    """wfig.chart + 범례가 막대·선과 겹치지 않게 위쪽 여유(시리즈 2개 이상)"""
    if ymax is None:
        m = max(max(v) for _, _, v in series); ymax = m * (1.5 if len(series) > 1 else 1.15)
        ymax = float(f'{ymax:.2g}')
    return wfig.chart(series, xs, ymax=ymax, **kw)
