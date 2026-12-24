import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/eth/lv')
from socfig import *
from _kb import KB
def J(q, o, ex, wr, box=None, **k): return dict(t='b', lv='j', q=q, o=o, ex=ex, wr=wr, **({'box': box} if box else {}), **k)
def M(q, o, ex, wr, box=None, **k): return dict(t='e', lv='m', q=q, o=o, ex=ex, wr=wr, **({'box': box} if box else {}), **k)
def G(q, o, ex, wr, box=None, **k): return dict(t='h', lv='g', q=q, o=o, ex=ex, wr=wr, **({'box': box} if box else {}), **k)
def KQ(f, q, ans, items, ex, box='', note=None):
    """〈보기〉 고르기: items = ㄱ~ㄹ 진술 4개, ans = 정답 조합('ㄱㄷ')"""
    o, wr = KB(ans)
    return f(q, o, ex, wr, box=box + bogi(items))
