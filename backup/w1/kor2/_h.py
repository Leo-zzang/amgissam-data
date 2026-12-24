# 고2 국어 문제 작성 도우미
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../eth/lv')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../soc'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../eth')
from socfig import *
from _kb import KB
def _w(wr):
    if isinstance(wr, (list, tuple)): return {i + 2: s for i, s in enumerate(wr)}
    return wr
def _x(ex): return [ex] if isinstance(ex, str) else list(ex)
def _q(t, lv, q, o, ex, wr, box=None, **k):
    d = dict(t=t, lv=lv, q=q, o=list(o), ex=_x(ex), wr=_w(wr), **k)
    if box: d['box'] = box
    return d
def J(q, o, ex, wr, box=None, **k): return _q('b', 'j', q, o, ex, wr, box, **k)   # 자나기
def M(q, o, ex, wr, box=None, **k): return _q('e', 'm', q, o, ex, wr, box, **k)   # 만틀기
def G(q, o, ex, wr, box=None, **k): return _q('h', 'g', q, o, ex, wr, box, **k)   # 고기
def KBn(ans, n):
    """보기 개수(n)에 맞춘 선택지: 없는 기호(ㄹ)는 쓰지 않는다"""
    from itertools import combinations
    Lt = 'ㄱㄴㄷㄹ'[:n]; A = set(ans)
    if n >= 4: return KB(ans)
    cands = [''.join(c) for k in range(1, n + 1) for c in combinations(Lt, k) if ''.join(c) != ans]
    cands.sort(key=lambda c: (len(set(c) ^ A), len(c), c))
    opts = sorted([ans] + cands[:4], key=lambda c: (len(c), c))
    opts.remove(ans); opts = [ans] + opts
    wr = {}
    for i, c in enumerate(opts[1:], 2):
        bad = [x for x in c if x not in A]; miss = [x for x in ans if x not in c]
        t = []
        if bad: t.append(', '.join(bad) + '은(는) 틀린 진술이다')
        if miss: t.append(', '.join(miss) + '도 옳은 진술인데 빠졌다')
        wr[i] = ' / '.join(t) + '.'
    return [', '.join(c) for c in opts], wr
def KQ(f, q, ans, items, ex, box=''):
    """〈보기〉 고르기: items = ㄱ~ㄹ(또는 ㄱ~ㄷ) 진술, ans = 정답 조합('ㄱㄷ')"""
    o, wr = KBn(ans, len(items))
    return f(q, o, ex, wr, box=box + bogi(items), fix=True)
def SV(q, ans, rub, box=None):
    """서술형 (고기)"""
    d = dict(t='h', lv='g', q=q, ans=_x(ans), rub=_x(rub))
    if box: d['box'] = box
    return d
F = fig
def PS(s, src=''):
    """지문 상자(시·산문). 줄바꿈 유지"""
    return bogi(s.strip('\n').replace('\n', '<br>') + (f'<div style="text-align:right">- {src}</div>' if src else ''))
def TB(cols, rows, **k): return F(dtable(cols, rows, **k))
def DG(*items, **k): return F(dialog(list(items), **k))
def FL(*s): return F(flow(list(s)))
import re as _re
def F(s):
    """그림 상자. 글자 그림 안의 <…>는 밑줄로 바꾼다"""
    return fig(_re.sub(r'&lt;([^&<>]{1,40})&gt;', r'<u>\1</u>', s))
