"""z_*.py 공통: 2026-12-22 받은 자료(문제집 답지 2종)와 비교해 빠진 내용 보강 문항을 짧게 쓰는 도우미.
Q5(단계, 발문, 그림/사료, [정답, 오답4], [풀이], [오답 바로잡기 4]) / QB(단계, 발문, 그림, 보기4, 정답 'ㄱ, ㄷ', [풀이], {'ㄴ':바로잡기}) / QS 서술형"""
import re
from hs2fig import *
from hs2fig import _sv
from relic4 import *


def Q5(t, q, box, o, ex, wr, fix=False):
    assert len(o) == 5 and len(wr) == 4, q
    d = dict(t=t, q=q, box=fig(box) if box else None, o=o, ex=ex, wr={i + 2: w for i, w in enumerate(wr)})
    if fix: d['fix'] = True
    return d


PAIRS = ['ㄱ, ㄴ', 'ㄱ, ㄷ', 'ㄴ, ㄷ', 'ㄴ, ㄹ', 'ㄷ, ㄹ', 'ㄱ, ㄹ']


def QB(t, q, box, b, a, ex, bad):
    assert a in PAIRS and set(bad) == set('ㄱㄴㄷㄹ') - set(a.split(', ')), q
    o = [a] + [p for p in PAIRS if p != a][:4]
    L = [f'{k}. {s}' for k, s in zip('ㄱㄴㄷㄹ', b)]
    ex = list(ex) + [f'{k}은 옳지 않다. {v}' for k, v in bad.items()]
    return dict(t=t, q=q + ' 옳은 것을 <보기>에서 고른 것은?', box=(fig(box) if box else '') + bogi(*L), o=o, ex=ex)


def QS(q, box, ans, rub):
    return dict(q=q, box=fig(box) if box else None, ans=ans, rub=rub)
