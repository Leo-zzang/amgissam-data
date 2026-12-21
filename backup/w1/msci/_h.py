# 중등 과학 문제 작성 도우미
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../eth/lv')
from scilib import *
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
def KQ(f, q, ans, items, ex, box=''):
    """〈보기〉 고르기: items = ㄱ~ㄹ(또는 ㄱ~ㄷ) 진술, ans = 정답 조합('ㄱㄷ')"""
    o, wr = KB(ans)
    return f(q, o, ex, wr, box=box + bogi(items), fix=True)
def SV(q, ans, rub, box=None):
    """서술형 (고기)"""
    d = dict(t='h', lv='g', q=q, ans=_x(ans), rub=_x(rub))
    if box: d['box'] = box
    return d
F = fig
