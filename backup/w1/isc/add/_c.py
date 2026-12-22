# 보강 문항 공통: 그림 도구 + lv(단계) 표시. j 자주 나오는 / m 많이 틀리는 / g 고난도
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from sfig import *  # noqa
from sfig import _ID  # noqa
from qh import *  # noqa
from htmlfig import hbars, bars, experiment  # noqa


def lv(k, *qs):
    """문항에 단계를 붙인다."""
    for q in qs: q['lv'] = k
    return list(qs)


def row(*items, mw=270):
    """그림 여러 개를 나란히(폰에서는 줄바꿈). items=[(svg, 아래 글)]"""
    return fig("<div style='display:flex;flex-wrap:wrap;gap:8px;justify-content:center'>" + ''.join(
        f"<div style='flex:1 1 200px;max-width:{mw}px;text-align:center'>{s}<b>{t}</b></div>" for s, t in items) + '</div>')


def tree(start, q1, a, q2, b_, c, W=540):
    """순서도: 시작 → 질문1(예 → a) / 아니요 → 질문2(예 → b_, 아니요 → c)."""
    def dia(x, y, s):
        w, h = 104, 34
        ls = s.split('|')
        return P(f'M{x-w},{y} L{x},{y-h} L{x+w},{y} L{x},{y+h} Z', NAVY, 1.6, '#fdf1e2') + ''.join(T(x, y + (i - (len(ls) - 1) / 2) * 16, esc(l), 12, INK, w='700') for i, l in enumerate(ls))
    leaf = lambda x, y, s: R(x - 46, y - 17, 92, 34, '#e9f7ef', '#2f9e6a', 1.6, 8) + T(x, y, esc(s), 14, NAVY, w='800')
    b = frame(W, 250) + R(W * 0.34 - 110, 12, 220, 30, '#eaf1fb', NAVY, 1.6, 8) + T(W * 0.34, 27, esc(start), 13, NAVY, w='800')
    x1, x2 = W * 0.34, W * 0.34
    b += L(x1, 42, x1, 58, INK, 2, 'k') + dia(x1, 96, q1) + L(x1 + 104, 96, W - 112, 96, INK, 2, 'k') + T(x1 + 126, 84, '예', 12.5, RED, w='800') + leaf(W - 60, 96, a)
    b += L(x1, 130, x1, 148, INK, 2, 'k') + T(x1 + 28, 140, '아니요', 12.5, BLU, w='800') + dia(x2, 186, q2) + L(x2 + 104, 186, W - 112, 186, INK, 2, 'k') + T(x2 + 126, 174, '예', 12.5, RED, w='800') + leaf(W - 60, 186, b_)
    b += L(x2, 220, x2, 226, INK, 2) + L(x2, 230, W - 112, 230, INK, 2, 'k') + T(x2 + 30, 238, '아니요', 12.5, BLU, w='800') + leaf(W - 60, 230, c)
    return svg(W, 250, b)


def K(ans, q, box, st, ex, t='e'):
    """<보기> 문항 줄여 쓰기: st=[ㄱ, ㄴ, ㄷ 문장], ex=[각 해설]."""
    L = 'ㄱㄴㄷ'
    return kg(ans, [f'{L[i]}. {s}' for i, s in enumerate(ex)], box=(box or '') + bogi(*[f'{L[i]}. {s}' for i, s in enumerate(st)]), t=t,
              q=q + ' 이에 대한 설명으로 옳은 것만을 <보기>에서 있는 대로 고른 것은?' + (' (그림 참고)' if box and '<svg' in box else ''))
