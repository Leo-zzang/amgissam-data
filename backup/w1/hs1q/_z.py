"""z_*.py 공통: 2026-12-22 받은 자료(문제집 답지·교과서 1060제)와 비교해 빠진 내용 보강 문항을 짧게 쓰는 도우미.
Q5(단계, 발문, 그림/사료, [정답, 오답4], [풀이], [오답 바로잡기 4]) / QB(단계, 발문, 그림, 보기4, 정답 'ㄱ, ㄷ', [풀이], {'ㄴ':바로잡기})"""
from hs1fig import *
from relic2 import *
from relic3 import *
from hs2fig import _sv


def Q5(t, q, box, o, ex, wr):
    assert len(o) == 5 and len(wr) == 4, q
    return dict(t=t, q=q, box=fig(box) if box else None, o=o, ex=ex, wr={i + 2: w for i, w in enumerate(wr)})


PAIRS = ['ㄱ, ㄴ', 'ㄱ, ㄷ', 'ㄴ, ㄷ', 'ㄴ, ㄹ', 'ㄷ, ㄹ', 'ㄱ, ㄹ']


def QB(t, q, box, b, a, ex, bad):
    o = [a] + [p for p in PAIRS if p != a][:4]
    L = [f'{k}. {s}' for k, s in zip('ㄱㄴㄷㄹ', b)]
    ex = list(ex) + [f'{k}은(는) 옳지 않다. {v}' if k != 'ㄷ' else f'ㄷ은 옳지 않다. {v}' for k, v in bad.items()]
    ex = [s.replace('ㄱ은(는)', 'ㄱ은').replace('ㄴ은(는)', 'ㄴ은').replace('ㄹ은(는)', 'ㄹ은') for s in ex]
    return dict(t=t, q=q + ' 옳은 것을 <보기>에서 고른 것은?', box=(fig(box) if box else '') + bogi(*L), o=o, ex=ex)


def QS(q, box, ans, rub):
    return dict(q=q, box=fig(box) if box else None, ans=ans, rub=rub)


def two(*items): return relicbox(*items)
