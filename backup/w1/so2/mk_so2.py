"""고1 통합사회2 보강 → tqd_o1.js·tqd_o2.js(기존 문항은 그대로 두고 뒤에 새 문항) + sdx_so2.js(요점·빈칸·요점 그림 덧붙이기)
사용: python3 mk_so2.py
base_o1.js, base_o2.js = 보강 전 사이트 데이터(고치지 말 것). 새 문항 id = {단원}_a{번호}: s{단원}.py의 Q 순서이므로 새 문항은 항상 맨 뒤에 붙인다.
이 과목은 별(★)이 없다: 하나라도 붙이면 lv_block이 별 없는 문항을 숨기므로 붙이지 않는다. 단계는 lv로 정한다."""
import os, re, json, zlib, collections, importlib
B = os.path.dirname(os.path.abspath(__file__)) + '/'; CIR = '①②③④⑤'


def base(k):
    s = open(B + f'base_{k}.js').read(); s = s[s.index('=', s.index('TQD["')) + 1:].rstrip().rstrip(';').replace('<\\/', '</')
    return json.loads(re.sub(r'([{,])(units|D):', r'\1"\2":', s, count=2))


def conv(q, pos):
    if 'ans' in q:
        d = dict(t='h', q=q['q'] + ' [서술형]', ex='[예시 답안]\n' + '\n'.join(q['ans']) + '\n[채점 기준]\n' + '\n'.join(q['rub']))
    else:
        o, wr = q['o'], q.get('wr') or {}; key = None
        if all(x[0] in 'ㄱㄴㄷㄹ' for x in o): key = lambda i: (o[i].count(','), o[i])
        elif q.get('fix'): key = lambda i: o[i]
        if key: order = sorted(range(5), key=key)
        else: order = [1, 2, 3, 4]; order.insert(pos, 0)
        a = order.index(0) + 1; no = [o[i] for i in order]
        ex = f'[정답 {CIR[a - 1]}] {no[a - 1]}\n[풀이]\n' + '\n'.join(f'{i + 1}) {s}' for i, s in enumerate(q['ex']))
        if wr: ex += '\n[오답 바로잡기]\n' + '\n'.join(f'{CIR[i]} {no[i]} → {wr[order[i] + 1]}' for i in range(5) if i + 1 != a)
        d = dict(t=q['t'], q=q['q'], o=no, a=a, ex=ex)
    if q.get('box'): d['box'] = q['box']
    d['lv'] = q['lv']; return d


ADD, FIG, LY = {}, {}, {}
for k, us in (('o1', range(1, 9)), ('o2', range(9, 17))):
    T = base(k); cnt = collections.Counter(); seen = {q['q'] + str(q.get('box')) for q in T['D']}; n0 = len(T['D'])
    for n in us:
        u = f'o{n:02d}'; m = importlib.import_module(f's{n:02d}')
        for i, q in enumerate(m.Q):
            c = {p: cnt[p + 1] for p in range(5)}; pos = min(c, key=lambda p: (c[p], (zlib.crc32(q['q'].encode()) + p) % 5))
            d = conv(q, pos); d['id'] = f'{u}_a{i}'; d['u'] = u; cnt[d.get('a')] += 1
            assert d['q'] + str(d.get('box')) not in seen, d['q']; seen.add(d['q'] + str(d.get('box')))
            assert '★' not in d['q']; T['D'].append(d)
        LY[u] = m.ADD; ADD[u] = [re.sub(r'\{\{(.*?)\}\}', r'\1', x) for x in m.ADD]; FIG[u] = [list(x) for x in m.NFIG]
    ids = [q['id'] for q in T['D']]; assert len(ids) == len(set(ids))
    open(B + f'../../../tqd_{k}.js', 'w').write(('window.TQD=window.TQD||{};TQD["%s"]=' % k + json.dumps(T, ensure_ascii=False) + ';').replace('</', '<\\/'))
    print(k, n0, '→', len(T['D']), '정답', sorted((x, y) for x, y in cnt.items() if x))
js = ("(function(){var A=%s,L=%s,F=%s;window.EFIG=window.EFIG||{};Object.assign(EFIG,F);var N=(window.SDX&&SDX.o&&SDX.o.notes)||[];if(window.__so2)return;window.__so2=1;"
      "N.forEach(function(n){if(A[n[0]])n[3]=n[3].concat(A[n[0]])});if(window.LYX)for(var u in L)if(LYX[u])LYX[u]=LYX[u].concat(L[u])})();") % tuple(json.dumps(x, ensure_ascii=False) for x in (ADD, LY, FIG))
open(B + '../../../sdx_so2.js', 'w').write(js.replace('</', '<\\/')); print('sdx', len(js.encode()))
