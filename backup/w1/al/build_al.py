"""고2 대수 빌드: python3 build_al.py AL1 → tqd_AL1.js, sdx_AL1.json, efig_AL1.js (이 폴더)
문제 글의 a^(m/n) 꼴 지수는 <sup>로 바꾼다(분수 지수는 ⁄로 한 줄)."""
import sys, os, re, json
sys.path.insert(0, '/home/claude/w1/al'); sys.path.insert(0, '/home/claude/w1/mx')
import mxlib; mxlib.NOGEN = True; mxlib.NOGEN_MAX = 2
from mxlib import build
C = {'AL1': ['al01', 'al02', 'al03', 'al04'], 'AL2': ['al05', 'al06', 'al07', 'al08', 'al09', 'al10']}
k = sys.argv[1]; E = os.path.dirname(os.path.abspath(__file__))
mods = [m for m in C[k] if os.path.exists(f'{E}/{m}.py')]
build(k, mods, E)
SUP = re.compile(r'\^\(((?:[^()]|\([^()]*\))*)\)')
SUB = re.compile(r'_\(((?:[^()]|\([^()]*\))*)\)')
def sup(s):
    s = SUB.sub(lambda m: '<sub>' + m.group(1) + '</sub>', s)
    return SUP.sub(lambda m: '<sup>' + m.group(1).replace('/', '⁄') + '</sup>', s)
p = f'{E}/tqd_{k}.js'; s = open(p).read()
pre, js = s.split('=', 1)[0] + '=' if False else (s[:s.index('TQD["%s"]=' % k) + len('TQD["%s"]=' % k)], s[s.index('TQD["%s"]=' % k) + len('TQD["%s"]=' % k):-1])
d = json.loads(js.replace('<\\/', '</'))
d['math'] = True
for q in d['D']:
    for f in ('q', 'ex'):
        if f in q: q[f] = sup(q[f])
    if q.get('o'): q['o'] = [sup(x) for x in q['o']]
open(p, 'w').write((pre + json.dumps(d, ensure_ascii=False) + ';').replace('</', '<\\/'))
sd = json.load(open(f'{E}/sdx_{k}.json'))
sd['qs'] = [[u, sup(q), [sup(x) for x in o], an, sup(ex)] for u, q, o, an, ex in sd['qs']]
json.dump(sd, open(f'{E}/sdx_{k}.json', 'w'), ensure_ascii=False)
left = sum((('^(' in (q.get('q', '') + q.get('ex', '') + ''.join(q.get('o') or []))) or '_(' in (q.get('q', '') + q.get('ex', '') + ''.join(q.get('o') or []))) for q in d['D'])
print('남은 ^(', left)
