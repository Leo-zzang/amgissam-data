"""고2 생명과학·지구과학(자이스토리 단원 구성) 단원 모듈 공용 도우미.
환경 변수 XS_SUBJ = bio | geo 에 따라 그림 도구를 불러온다."""
import os, sys, re, copy, importlib.util
W1 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SUBJ = os.environ.get('XS_SUBJ', 'bio')
for p in [os.path.join(W1, 'isc'), os.path.join(W1, 'eth'), os.path.join(W1, 'geo'), os.path.join(W1, SUBJ)]:
    if p in sys.path: sys.path.remove(p)
    sys.path.insert(0, p)
if SUBJ == 'bio':
    from bfig import *  # noqa
else:
    from geofig import *  # noqa
from qh import *  # noqa
from htmlfig import dtable, compare, boxes, flow, concept, note, dialog, bars, hbars  # noqa
import qh as _qh

_OLD = {}
def _mod(name):
    if name not in _OLD:
        d = 'bio' if name.startswith('LS') else 'geo'
        sp = importlib.util.spec_from_file_location('old_' + name, os.path.join(W1, d, name + '.py'))
        m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); _OLD[name] = m
    return _OLD[name]

def _txt(q):
    return q['q'] + ' ' + ' '.join(q.get('o', [])) + ' ' + ' '.join(q.get('ex', []) or q.get('ans', []))

def old(name, inc=None, exc=None):
    """예전 단원(LSxx/Zxx)의 문제를 가져온다. inc/exc 정규식으로 고른다."""
    out = []
    for q in _mod(name).Q:
        t = _txt(q)
        if inc and not re.search(inc, t): continue
        if exc and re.search(exc, t): continue
        out.append(copy.deepcopy(q))
    return out

def notes(name, *heads):
    """예전 요점에서 ▶ 소제목(앞부분 일치) 구간을 가져온다. heads가 없으면 전체."""
    L = _mod(name).NOTE; out = []; on = not heads
    for l in L:
        if l.startswith('▶'):
            on = (not heads) or any(l[1:].strip().startswith(h) for h in heads)
        if on: out.append(l)
    return out

def nfig(name, *heads):
    F = getattr(_mod(name), 'NFIG', [])
    return [list(x) for x in F if (not heads) or any(x[0].lstrip('▶ ').startswith(h) for h in heads)]

def hot(name):
    return dict(getattr(_mod(name), 'HOT', {}))

def _lv(d, lv):
    d['lv'] = lv; return d
# 단계 지정 문제: j=자나기, m=만틀기, g=고기
def Bj(*a, **k): return _lv(B(*a, **k), 'j')
def Em(*a, **k): return _lv(E(*a, **k), 'm')
def Ej(*a, **k): return _lv(E(*a, **k), 'j')
def Hg(*a, **k): return _lv(H(*a, **k), 'g')
def Hm(*a, **k): return _lv(H(*a, **k), 'm')
def Sg(*a, **k): return _lv(S(*a, **k), 'g')
_GA = ['ㄱ', 'ㄴ', 'ㄷ', 'ㄱ, ㄴ', 'ㄱ, ㄷ', 'ㄴ, ㄷ', 'ㄱ, ㄴ, ㄷ']
def KB(ans, ex, bx, q=None, lv='m', t=None, why=None):
    """〈보기〉 고르기. ans='ㄴ, ㄷ', bx=그림/표 + bogi(...) 상자. 오답 조합은 정답과 가까운 것부터."""
    s = set(ans.split(', '))
    def dist(x): return len(s ^ set(x.split(', ')))
    pool = sorted([x for x in _GA if x != ans], key=lambda x: (dist(x), _GA.index(x)))[:4]
    o = [ans] + pool
    wr = {}
    for i, x in enumerate(pool):
        miss = [c for c in s if c not in x.split(', ')]; extra = [c for c in x.split(', ') if c not in s]
        why_ = []
        if extra: why_.append(', '.join(extra) + '은(는) 옳지 않은 보기')
        if miss: why_.append(', '.join(miss) + '이(가) 빠짐')
        wr[i + 2] = ' / '.join(why_) or (why or '조합이 틀림')
    d = _qh._d(t or ('h' if lv == 'g' else 'e'), q or '이에 대한 설명으로 옳은 것만을 <보기>에서 있는 대로 고른 것은?', o, ex, wr, bx, True)
    d['lv'] = lv; return d
import xfig as X  # 새 그림 (X.venn_arrows 등)


def pick(name, f):
    """예전 단원 문제 중 f(q)가 참인 것만 (문제 글 기준으로 나눌 때)."""
    return [copy.deepcopy(q) for q in _mod(name).Q if f(q)]


def memo(*names):
    return [m for n in names for m in getattr(_mod(n), 'MEMO', [])]


mod = _mod
