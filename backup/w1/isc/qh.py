# 문제 작성 도우미: 정답을 보기 맨 앞에 쓰고 wr(오답 번호: 이유)을 단다. mk_isc.py가 정답 위치를 섞는다.
def B(q, o, ex, wr=None, box=None, fix=False):
    return _d('b', q, o, ex, wr, box, fix)


def E(q, o, ex, wr=None, box=None, fix=False):
    return _d('e', q, o, ex, wr, box, fix)


def H(q, o, ex, wr=None, box=None, fix=False):
    return _d('h', q, o, ex, wr, box, fix)


def S(q, ans, rub, box=None):
    d = dict(t='h', q=q, ans=ans, rub=rub)
    if box: d['box'] = box
    return d


def _d(t, q, o, ex, wr, box, fix):
    d = dict(t=t, q=q, o=o, ex=ex if isinstance(ex, list) else [ex])
    if wr: d['wr'] = wr
    if box: d['box'] = box
    if fix: d['fix'] = True
    return d


GA = ['ㄱ', 'ㄴ', 'ㄷ', 'ㄱ, ㄴ', 'ㄱ, ㄷ', 'ㄴ, ㄷ', 'ㄱ, ㄴ, ㄷ']


def kg(ans, ex, why=None, box=None, t='e', q=None):
    """<보기> ㄱㄴㄷ 고르기: ans='ㄱ, ㄷ' → 보기 5개(정답 + 오답 4) 자동 구성."""
    pool = [x for x in ['ㄱ', 'ㄷ', 'ㄱ, ㄴ', 'ㄴ, ㄷ', 'ㄱ, ㄴ, ㄷ', 'ㄴ', 'ㄱ, ㄷ'] if x != ans]
    o = [ans] + pool[:4]
    A = set(ans.split(', '))

    def reason(x):
        X = set(x.split(', ')); p = []
        if X - A: p.append(f"{', '.join(sorted(X - A))}은 옳지 않다")
        if A - X: p.append(f"{', '.join(sorted(A - X))}도 옳다")
        return '. '.join(p) + '.'
    wr = {i + 2: (why or reason(x)) for i, x in enumerate(pool[:4])}
    return _d(t, q or '이에 대한 설명으로 옳은 것만을 <보기>에서 있는 대로 고른 것은?', o, ex, wr, box, True)
