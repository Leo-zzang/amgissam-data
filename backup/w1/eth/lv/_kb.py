"""〈보기〉 고르기 문제의 보기·오답 해설 자동 생성: o, wr = KB('ㄴㄷㄹ')"""
from itertools import combinations
L = 'ㄱㄴㄷㄹ'
def KB(ans):
    A = set(ans); cands = [''.join(c) for n in (2, 3) for c in combinations(L, n)]
    cands = [c for c in cands if c != ans]
    # 정답과 한 글자 차이 나는 것 우선
    cands.sort(key=lambda c: (len(set(c) ^ A), c))
    opts = [ans] + cands[:4]
    fmt = lambda c: ', '.join(c)
    wr = {}
    for i, c in enumerate(opts[1:], 2):
        bad = [x for x in c if x not in A]; miss = [x for x in ans if x not in c]
        s = []
        if bad: s.append(', '.join(bad) + '은(는) 틀린 진술이다')
        if miss: s.append(', '.join(miss) + '도 옳은 진술인데 빠졌다')
        wr[i] = ' / '.join(s) + '.'
    return [fmt(c) for c in opts], wr
