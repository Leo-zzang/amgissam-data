"""기존 tqd_o2.js(320문항)에 그림 문제(g09~g16)를 더해 새 tqd_o2.js 만들기
사용: python3 build_o2.py 기존_tqd_o2.js 출력.js"""
import sys, json, re, importlib.util, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [here, os.path.join(here, '..')]
spec = importlib.util.spec_from_file_location('tqgen', os.path.join(here, '..', 'tqgen.py'))
tg = importlib.util.module_from_spec(spec); spec.loader.exec_module(tg)
src = open(sys.argv[1], encoding='utf-8').read()
m = re.match(r'window\.TQD=window\.TQD\|\|\{\};TQD\["o2"\]=\{units:(.*?),D:(.*)\};\s*$', src, re.S)
units = json.loads(m.group(1)); D = json.loads(m.group(2))
D = [d for d in D if '_g' not in d['id']]  # 다시 빌드할 때 이전 그림 문제 제거
out = []; total = 0
for key, _ in units:
    mod = importlib.import_module('g' + key[1:])
    Q = [dict(q) for q in mod.Q]
    for q in Q:
        assert q['t'] in 'beh' and len(q['o']) == 5 and 1 <= q['a'] <= 5 and q.get('box'), (key, q['q'][:30])
        assert f"[정답 {'①②③④⑤'[q['a']-1]}" in q['ex'] or '[정답' not in q['ex'], (key, q['q'][:40], q['a'])
    old = [d for d in D if d['u'] == key]
    # 기존 정답 분포를 이어서 고르게: 기존 문항을 가짜로 앞에 두고 balance
    fake = [dict(t=d['t'], o=['ㄱ'] * 5, a=d['a'], ex='', fix=1) for d in old if d.get('o')]
    tg.balance(fake + Q)
    new = []
    for i, q in enumerate(Q):
        d = dict(id=f'{key}_g{i}', u=key, t=q['t'], q=q['q'], o=q['o'], a=q['a'], ex=q['ex'], box=q['box'])
        if q.get('extra'): d['extra'] = q['extra']
        new.append(d)
    # 단계별로 기존 문항 뒤에 붙임
    for t in 'beh':
        out += [d for d in old if d['t'] == t] + [d for d in new if d['t'] == t]
    total += len(new)
    from collections import Counter
    figs = sum(1 for d in old + new if '<svg' in (d.get('box') or ''))
    print(key, '기존', len(old), '추가', len(new), '그림문제', figs, {t: dict(sorted(Counter(d['a'] for d in old + new if d['t'] == t and d.get('a')).items())) for t in 'beh'})
js = 'window.TQD=window.TQD||{};TQD["o2"]={units:' + json.dumps(units, ensure_ascii=False) + ',D:' + json.dumps(out, ensure_ascii=False).replace('</', '<\\/') + '};'
open(sys.argv[2], 'w', encoding='utf-8').write(js)
print('총 문항', len(out), '추가', total, '크기', len(js.encode()))
