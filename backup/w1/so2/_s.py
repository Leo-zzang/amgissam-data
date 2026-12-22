"""고1 통합사회2 보강(2026-12-22) 공통 도우미: 받은 답지와 비교해 빠진 내용 + 그림 문제 + 요점 그림.
lv(단계): j 자나기 / m 만틀기 / g 고기. 별(★)은 붙이지 않는다(이 과목은 별이 없어, 하나라도 붙으면 별 없는 문항이 모두 숨겨진다)."""
import os, sys, math, zlib, re
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'hs2'))
from hs2fig import *
from hs2fig import _sv
import wfig
TX = "font-weight='700' text-anchor='middle'"


def Q5(t, lv, q, box, o, ex, wr, fix=False):
    assert len(o) == 5 and len(set(o)) == 5 and len(wr) == 4, q
    d = dict(t=t, lv=lv, q=q, box=fig(box) if box else None, o=o, ex=ex, wr={i + 2: w for i, w in enumerate(wr)})
    if fix: d['fix'] = True
    return d


P4 = ['ㄱ, ㄴ', 'ㄱ, ㄷ', 'ㄴ, ㄷ', 'ㄴ, ㄹ', 'ㄷ, ㄹ', 'ㄱ, ㄹ']
P3 = ['ㄱ', 'ㄴ', 'ㄷ', 'ㄱ, ㄴ', 'ㄱ, ㄷ', 'ㄴ, ㄷ', 'ㄱ, ㄴ, ㄷ']


def QB(t, lv, q, box, b, a, ex, bad):
    """보기 4개면 둘 고르기, 3개면 있는 대로 고르기"""
    n = len(b); K = 'ㄱㄴㄷㄹ'[:n]
    if n == 3:   # 틀린 보기가 늘 ㄷ에 몰리지 않게 보기 순서를 바꾼다
        r = [(0, 1, 2), (0, 2, 1), (2, 0, 1)][zlib.crc32(q.encode() + b[0].encode()) % 3]   # r[새 자리] = 옛 자리
        mp = {K[o]: K[i] for i, o in enumerate(r)}
        b = [b[o] for o in r]; a = ', '.join(sorted(mp[x] for x in a.split(', '))); bad = {mp[k]: v for k, v in bad.items()}
    assert set(bad) == set(K) - set(a.split(', ')), q
    pool = P4 if n == 4 else P3; assert a in pool, q
    if n == 4: o = [a] + [p for p in pool if p != a][:4]
    else:
        base = {'ㄱ': ['ㄷ', 'ㄱ, ㄴ', 'ㄴ, ㄷ', 'ㄱ, ㄴ, ㄷ'], 'ㄴ': ['ㄱ', 'ㄱ, ㄷ', 'ㄴ, ㄷ', 'ㄱ, ㄴ, ㄷ'], 'ㄷ': ['ㄱ', 'ㄱ, ㄴ', 'ㄴ, ㄷ', 'ㄱ, ㄴ, ㄷ'], 'ㄱ, ㄴ': ['ㄱ', 'ㄷ', 'ㄴ, ㄷ', 'ㄱ, ㄴ, ㄷ'],
                'ㄱ, ㄷ': ['ㄱ', 'ㄴ', 'ㄴ, ㄷ', 'ㄱ, ㄴ, ㄷ'], 'ㄴ, ㄷ': ['ㄱ', 'ㄷ', 'ㄱ, ㄴ', 'ㄱ, ㄴ, ㄷ'], 'ㄱ, ㄴ, ㄷ': ['ㄱ', 'ㄷ', 'ㄱ, ㄴ', 'ㄴ, ㄷ']}
        o = [a] + base[a]
    ex = list(ex) + [f'{k}은 옳지 않다. {v}' for k, v in bad.items()]
    tail = ' 옳은 것을 <보기>에서 고른 것은?' if n == 4 else ' 옳은 것만을 <보기>에서 있는 대로 고른 것은?'
    return dict(t=t, lv=lv, q=q + tail, box=(fig(box) if box else '') + bogi(*[f'{k}. {s}' for k, s in zip(K, b)]), o=o, ex=ex)


def QS(q, box, ans, rub): return dict(t='h', lv='g', q=q, box=fig(box) if box else None, ans=ans, rub=rub)


def tx(x, y, s, fs=15, fill='#222', a='middle', w=700): return f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="{w}" text-anchor="{a}" fill="{fill}">{s}</text>'


def stairs(items, W=380):
    """계단 그림: items=[(연대, 이름, 설명)] 왼쪽 아래 → 오른쪽 위"""
    n = len(items); w = W / n; Hh = 90 + n * 34; b = f'<rect width="{W}" height="{Hh}" fill="#fbfaf5"/>'
    for i, (a, nm, d) in enumerate(items):
        h = 62 + i * 34; x = i * w; y = Hh - h
        b += f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" fill="{["#dce9fb", "#fdeccf", "#dcf3e4", "#eadffb", "#fbdcdc"][i % 5]}" stroke="#556" stroke-width="1.3"/>'
        b += tx(x + w / 2, y + 20, nm, 15.5, '#1f3b73') + tx(x + w / 2, y + 38, a, 13, '#555') + tx(x + w / 2, y + 55, d, 13, '#333', w=600)
    return _sv(W, Hh, b, 420)


def scale(l, r, t=''):
    """양팔저울: 왼쪽·오른쪽 접시에 얹은 글"""
    b = '<rect width="360" height="200" fill="#fbfaf5"/><path d="M180,30 V160 M140,172 H220 L206,158 H154Z" stroke="#7a5a1e" stroke-width="5" fill="#c9a24a"/><path d="M70,48 Q180,30 290,48" stroke="#7a5a1e" stroke-width="5" fill="none"/><circle cx="180" cy="34" r="8" fill="#e0b84f" stroke="#7a5a1e" stroke-width="2"/>'
    for x, s in ((70, l), (290, r)):
        b += f'<path d="M{x},48 L{x - 50},112 M{x},48 L{x + 50},112" stroke="#8a6a2e" stroke-width="1.6"/><path d="M{x - 58},112 H{x + 58} Q{x},150 {x - 58},112Z" fill="#e0b84f" stroke="#7a5a1e" stroke-width="1.6"/>'
        for i, ln in enumerate(s.split('|')): b += tx(x, 106 - (len(s.split('|')) - 1 - i) * 18, ln, 15)
    return _sv(360, 200, b + (tx(180, 192, t, 14.5, '#444') if t else ''), 400)


def quad(xl, yl, cells, W=360):
    """2×2 표: xl=(가로 두 이름), yl=(세로 두 이름), cells=[좌상,우상,좌하,우하]"""
    return compare(['구분', xl[0], xl[1]], [[yl[0], cells[0], cells[1]], [yl[1], cells[2], cells[3]]], W=W + 120)


def ppf(xm, ym, pts=(), xl='X재', yl='Y재', title='', two=None):
    """생산 가능 곡선(직선). two=(xm2,ym2) 두 번째 나라"""
    M = max(xm, ym, *(two or (0, 0))) * 1.15; X = lambda v: 50 + v / M * 260; Y = lambda v: 226 - v / M * 196
    b = f'<rect width="340" height="262" fill="#fff"/><path d="M50,20 V226 H322" stroke="#222" stroke-width="1.8" fill="none"/>' + tx(50, 14, yl + '(개)', 13.5) + tx(300, 256, xl + '(개)', 13.5) + tx(40, 240, '0', 13)
    for (a, c), col, nm in [((xm, ym), '#1d4fa0', '갑국')] + ([(two, '#c0392b', '을국')] if two else []):
        b += f'<path d="M{X(0):.0f},{Y(c):.0f} L{X(a):.0f},{Y(0):.0f}" stroke="{col}" stroke-width="2.6"/>' + tx(38, Y(c) + 5, c, 13.5) + tx(X(a), 242, a, 13.5)
        if two: b += tx(X(a * .5) + 24, Y(c * .5) - 6, nm, 14, col)
    for a, c, nm in pts: b += f'<circle cx="{X(a):.0f}" cy="{Y(c):.0f}" r="4.5" fill="#c0392b"/>' + tx(X(a) + 13, Y(c) - 5, nm, 15) + f'<path d="M{X(a):.0f},{Y(c):.0f} V226 M{X(a):.0f},{Y(c):.0f} H50" stroke="#999" stroke-dasharray="4 3" fill="none"/>' + tx(X(a), 242, a, 13.5) + tx(38, Y(c) + 5, c, 13.5)
    return (cap(title) if title else '') + _sv(340, 262, b, 360)


def veil():
    """무지의 베일: 자기 처지를 모르는 사람들이 원칙을 합의하는 장면"""
    b = '<rect width="380" height="210" fill="#eef2f8"/><ellipse cx="190" cy="150" rx="120" ry="30" fill="#c79a5e" stroke="#6b4a1f" stroke-width="2"/>'
    for x, y, c in ((90, 96, '#5b8def'), (150, 78, '#ef7b6b'), (230, 78, '#4dbb8a'), (290, 96, '#b07be0')):
        b += f'<path d="M{x - 24},{y + 58} Q{x - 24},{y + 20} {x},{y + 18} Q{x + 24},{y + 20} {x + 24},{y + 58}Z" fill="{c}" stroke="#333" stroke-width="1.3"/><circle cx="{x}" cy="{y}" r="18" fill="#f4d3b0" stroke="#333" stroke-width="1.3"/><rect x="{x - 21}" y="{y - 9}" width="42" height="15" rx="5" fill="#33405c"/>' + tx(x, y - 24, '?', 18, '#c0392b')
    b += '<rect x="150" y="136" width="80" height="26" fill="#fff" stroke="#555"/>' + tx(190, 154, '정의의 원칙', 13)
    return _sv(380, 210, b + tx(190, 200, '자신의 재산·재능·지위를 모르는 상태에서 합의하기', 14, '#333'), 420)


def lines(series, xs, ymin, ymax, title='', unit=''):
    """점마다 값을 적은 꺾은선 그래프. series=[(이름,색,[값],글자위치 -1 위/1 아래)]"""
    W, Hh = 380, 230; n = len(xs); X = lambda i: 50 + i * (W - 100) / (n - 1); Y = lambda v: 190 - (v - ymin) / (ymax - ymin) * 150
    b = f'<rect width="{W}" height="{Hh}" fill="#fff"/><path d="M34,24 V198 H{W - 14}" stroke="#222" stroke-width="1.6" fill="none"/>' + (tx(38, 18, unit, 13, '#555', 'start') if unit else '')
    for i, x in enumerate(xs): b += tx(X(i), 217, x, 14)
    for nm, c, v, d in series:
        b += '<path d="M' + ' L'.join(f'{X(i):.0f},{Y(z):.0f}' for i, z in enumerate(v)) + f'" stroke="{c}" stroke-width="2.6" fill="none"/>'
        for i, z in enumerate(v): b += f'<circle cx="{X(i):.0f}" cy="{Y(z):.0f}" r="4" fill="{c}"/>' + tx(X(i), Y(z) + (-9 if d[i] < 0 else 20), z, 13.5, c)
        b += tx(X(n - 1) + 8, Y(v[-1]) + 5, nm, 14, c, 'start')
    return (cap(title) if title else '') + _sv(W, Hh, b, 420)


def stack(rows, names, title=''):
    """100% 가로 누적 막대. rows=[(이름,[값...])]"""
    cs = ['#9fc5f8', '#cfe3c8', '#f5b7a3']; W = 380; Hh = 24 + len(rows) * 50 + 30; b = f'<rect width="{W}" height="{Hh}" fill="#fff"/>'
    for i, (nm, v) in enumerate(rows):
        y = 12 + i * 50; x = 48; b += tx(24, y + 24, nm, 15)
        for j, z in enumerate(v):
            w = z / sum(v) * 320; b += f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="36" fill="{cs[j]}" stroke="#667"/>'
            b += tx(x + w / 2, y + 24, z, 14.5) if w > 16 else tx(x + w / 2, y + 48, z, 13)
            x += w
    for j, nm in enumerate(names): x = 48 + j * 108; b += f'<rect x="{x}" y="{Hh - 24}" width="14" height="14" fill="{cs[j]}" stroke="#667"/>' + tx(x + 19, Hh - 12, nm, 13.5, a='start')
    return (cap(title) if title else '') + _sv(W, Hh, b, 420)


def region(bb, groups, labels, title='', W=420):
    """세계 지도 일부: 바탕 나라까지 그림 안에 넣는다(사이트에 바탕 지도 스크립트가 없음)"""
    nm = 'so2_' + '_'.join(str(x) for x in bb); wfig.BBOX[nm] = bb
    s = wfig.wmap(nm, groups=groups, labels=labels, W=W)
    return (cap(title) if title else '') + re.sub(r'<g class="bm"[^>]*></g>', lambda m: wfig.BM[f'{nm}_{W}'], s)
