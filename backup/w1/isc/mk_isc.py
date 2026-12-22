"""고1 통합과학1 단원 데이터(isc/N01.py …) → tqd_{키}.js + sdx_{키}.json
사용: python3 mk_isc.py N1 N01 N02 …"""
import os, sys, json, re, zlib, importlib.util, collections
BASE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BASE)
from sfix import arrange, ordered
CIR = '①②③④⑤'
KEY = sys.argv[1]; UNITS = sys.argv[2:]
def load(u):
    spec = importlib.util.spec_from_file_location(u, f'{BASE}/{u}.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    xf = f'{BASE}/exp/{u}.py'
    if os.path.exists(xf):  # 자세한 해설 덮어쓰기: EXP = {번호: (문제 앞부분, ex 목록, wr 사전)}
        sp = importlib.util.spec_from_file_location(u + 'x', xf); x = importlib.util.module_from_spec(sp); sp.loader.exec_module(x)
        for i, (pre, ex, wr) in x.EXP.items():
            q = m.Q[i]; assert q['q'].startswith(pre), (u, i, pre, q['q'][:30])
            q['ex'] = ex
            if wr: assert set(wr) == set(q.get('wr', {})), (u, i, 'wr 번호 불일치'); q['wr'] = wr
    return m
def load_add(u):
    """보강 문항: add/{단원}.py 의 AQ(문항, lv='j'|'m'|'g'), ADD(요점 줄), ANFIG(요점 그림).
    기존 문항 뒤에 새 id로 붙여 오답노트에 저장된 기존 id가 바뀌지 않게 한다."""
    f = f'{BASE}/add/{u}.py'
    if not os.path.exists(f): return None
    if f'{BASE}/add' not in sys.path: sys.path.append(f'{BASE}/add')
    sp = importlib.util.spec_from_file_location(u + 'add', f); x = importlib.util.module_from_spec(sp); sp.loader.exec_module(x)
    return x
def steps(l): return '\n'.join(f'{i+1}) {s}' for i, s in enumerate(l))
def sort_fix(ex):
    L = ex.split('\n'); out = []; buf = []
    def fl():
        buf.sort(key=lambda s: CIR.index(s[0])); out.extend(buf); buf.clear()
    for l in L:
        if l[:1] in CIR: buf.append(l)
        else: fl(); out.append(l)
    fl(); return '\n'.join(out)
D = []; UN = []; NOTES = []; LYX = {}; SQ = []; NF = {}
bad = []
def build(src, u, key, tag=''):
    """원본 문항 목록 → 정답 위치를 고르게 섞은 사이트 문항 목록."""
    Q = []
    IDS = json.load(open(f'{BASE}/ids_{KEY}.json')) if os.path.exists(f'{BASE}/ids_{KEY}.json') and not tag else {}
    for q in src:
        if 'ans' in q:  # 서술형
            ex = '[예시 답안]\n' + '\n'.join(q['ans']) + '\n[채점 기준]\n' + '\n'.join(q['rub'])
            d = dict(t='h', q=q['q'] + ' [서술형]', ex=ex)
            if q.get('box'): d['box'] = q['box']
            if q.get('lv'): d['lv'] = q['lv']
            d['_i'] = q.get('_i')
            Q.append(d); continue
        o = q['o']
        if q.get('wr') and 1 in q['wr']:  # 정답이 맨 앞이 아닌 경우: wr에 없는 번호가 정답
            k = [i for i in range(1, 6) if i not in q['wr']]; assert len(k) == 1, q['q']
            k = k[0]; o = [o[k-1]] + [x for i, x in enumerate(o) if i != k-1]
            nw = {}
            for j, v in q['wr'].items(): nw[j + 1 if j < k else j] = v
            q['o'] = o; q['wr'] = nw
        if len(o) != 5 or len(set(o)) != 5: bad.append(f'{u} 보기 오류: {q["q"][:30]}')
        ex = f'[정답 ①] {o[0]}\n[풀이]\n' + steps(q['ex'])
        if q.get('wr'):
            ex += '\n[오답 바로잡기]\n' + '\n'.join(f'{CIR[k-1]} {o[k-1]} → {v}' for k, v in sorted(q['wr'].items()))
        d = dict(t=q['t'], q=q['q'], o=o[:], a=1, ex=ex)
        if q.get('box'): d['box'] = q['box']
        if q.get('fix'): d['fix'] = True
        if q.get('lv'): d['lv'] = q['lv']
        d['_i'] = q.get('_i')
        Q.append(d)
    Q = arrange(Q)
    for tier in 'beh':
        c = {i: 0 for i in range(1, 6)}
        for q in [q for q in Q if q['t'] == tier and q.get('o')]:
            if all(x[:1] in 'ㄱㄴㄷㄹ' for x in q['o']) or ordered(q['o']):
                c[q['a']] += 1; continue
            tgt = min(c, key=lambda k: (c[k], (zlib.crc32(q['q'].encode()) + k) % 5))
            sh = (tgt - q['a']) % 5; mp = {i: (i + sh) % 5 for i in range(5)}
            no = [None] * 5
            for i, x in enumerate(q['o']): no[mp[i]] = x
            q['o'] = no; q['a'] = tgt; c[tgt] += 1
            q['ex'] = ''.join(CIR[mp[CIR.index(ch)]] if ch in CIR else ch for ch in q['ex'])
    for i, q in enumerate(Q):
        q['ex'] = sort_fix(q['ex']); q['id'] = IDS.get(f'{key}:{q["_i"]}') or f'{key}_{q["t"]}{tag}{i}'; q['u'] = key; q.pop('fix', None)
        if q.get('o'):
            mm = re.search(r'\[정답 ([①②③④⑤])\]', q['ex'])
            if not mm or CIR.index(mm.group(1)) + 1 != q['a']: bad.append(q['id'] + ' 정답표시')
    if os.environ.get('DUMP_SRC'): SRC.extend((q['id'], f'{key}:{q["_i"]}') for q in Q)
    for q in Q: q.pop('_i', None)
    assert len({q['id'] for q in Q}) == len(Q), (key, 'id 겹침')
    return Q
SRC = []
for u in UNITS:
    m = load(u); key, lab, title, flow = m.U
    ad = load_add(u)
    if ad:
        m.NOTE = m.NOTE + list(getattr(ad, 'ADD', []))
        m.NFIG = list(getattr(m, 'NFIG', [])) + list(getattr(ad, 'ANFIG', []))
    _HJ = json.load(open(f'{BASE}/hot_{KEY}.json')) if os.path.exists(f'{BASE}/hot_{KEY}.json') else {}
    HOT = dict(getattr(m, 'HOT', {})) or _HJ.get('ku', {}).get(u, _HJ.get('kw', {}))
    _nz = lambda t: re.sub(r'[\s·ㆍ]', '', t)
    _HN = {_nz(k): v for k, v in HOT.items()}
    def lvl(t):
        t = _nz(re.sub(r'<[^>]+>', '', t)); c = max([v for k, v in _HN.items() if k in t] or [0])
        return 5 if c >= 9 else 4 if c >= 7 else 3 if c >= 5 else 2 if c >= 3 else 1 if c >= 1 else 0
    m.NOTE = [(('★' * lvl(l) + ' ') if (not l.startswith(('▶', '★', '[헷갈림]')) and lvl(l)) else '') + l for l in m.NOTE]
    AQ = list(getattr(ad, 'AQ', [])) if ad else []
    for q in m.Q + AQ:
        o0 = q['o'][0] if q.get('o') and not (q.get('wr') and 1 in q['wr']) else ' '.join(q.get('o', []))
        txt = q['q'] + ' ' + re.sub(r'<svg.*?</svg>', '', q.get('box') or '') + ' ' + o0 + ' ' + ' '.join(q.get('ex', []) or q.get('ans', []))
        q['_hot'] = lvl(txt)
        if q['_hot'] and not q['q'].startswith('★'): q['q'] = '★' * q['_hot'] + ' ' + q['q']
    for i, q in enumerate(m.Q): q['_i'] = i  # 원본 순서 → ids_{KEY}.json(이미 올린 문항 번호 유지)
    m.Q = sorted(m.Q, key=lambda q: ('beh'.index(q['t']), -q['_hot']))
    UN.append((key, f'{lab} {title}'))
    NF[key] = [list(x) for x in getattr(m, 'NFIG', [])]
    for x in NF[key]: assert any(l.startswith(x[0]) for l in m.NOTE), (key, '그림 소제목 없음', x[0])
    clean = [re.sub(r'\{\{(.*?)\}\}', r'\1', l) for l in m.NOTE]
    NOTES.append([key, title, flow, [l for l in clean], m.MEMO])
    LYX[key] = [f'📌 {lab} {title} · 시험 대비 빈칸'] + m.NOTE
    cnt = collections.Counter(q['t'] for q in m.Q)
    if cnt != {'b': 10, 'e': 20, 'h': 10}: bad.append(f'{u} 개수 {dict(cnt)}')
    Q = build(m.Q, u, key)
    D.extend(Q)
    if AQ:
        assert all(q.get('lv') in ('j', 'm', 'g') for q in AQ), (u, '보강 문항에 lv 없음')
        D.extend(build(AQ, u, key, 'x'))
    # SDX qs (빈칸·오늘의 문제용): 예상기출 앞 5개
    for q in [q for q in Q if q['t'] == 'e'][:5]:
        SQ.append([key, re.sub(r'</?[a-zA-Z][^>]*>', ' ', q['q']), q['o'], q['a'] - 1, q['ex'].split('\n[오답')[0]])
dist = collections.Counter((q['t'], q['a']) for q in D if q.get('o'))
bad += [f"그림 없음: {d.get('q','')[:30]}" for d in D if "그림" in d.get("q","") and not re.search('<svg|etb|hfig', d.get('box') or '')]
import collections as _c; print('그림 문제', dict(_c.Counter(d['u'] for d in D if re.search('<svg|etb|hfig', d.get('box') or ''))))
print('총', len(D), '오류', bad); print('정답 분포', sorted(dist.items()))
# 2022 개정 교과서 표기(예: 리보솜 → 라이보솜). 옛 이름을 그대로 보이려면 @리보솜@ 처럼 감싼다.
def term(s):
    s = re.sub(r'@([^@\s"<>]{2,12})@', lambda m: m.group(1)[0] + '\x01' + m.group(1)[1:], s)
    s = s.replace('미토콘드리아', '마이토콘드리아').replace('리보솜', '라이보솜').replace('리보스', '라이보스')
    # 스킨이 그림 글자를 모두 검게 바꾸므로(시험지 모양), 어두운 바탕 위 밝은 글자는 style로 색을 지킨다.
    s = re.sub(r"(<text [^>]*?fill='(#fff|#ffd23a|#ff9a6a|#9dffb0|#ffe58a|#9db5ff|#cfd8ff)')", r"\1 style='fill:\2'", s)
    return s.replace('\x01', '')
js = f'window.TQD=window.TQD||{{}};TQD["{KEY}"]=' + json.dumps({'units': UN, 'D': D}, ensure_ascii=False) + ';'
open(f'{BASE}/tqd_{KEY}.js', 'w').write(term(js).replace('</', '<\\/'))
open(f'{BASE}/sdx_{KEY}.json', 'w').write(term(json.dumps({'notes': NOTES, 'qs': SQ, 'lyx': LYX, 'units': UN}, ensure_ascii=False)))
print('size', len(js.encode()), '요점그림', {k: len(v) for k, v in NF.items()})
open(f'{BASE}/efig_{KEY}.js', 'w').write(('window.EFIG=window.EFIG||{};Object.assign(EFIG,' + term(json.dumps(NF, ensure_ascii=False)) + ');').replace('</', '<\\/'))
if os.environ.get('DUMP_SRC'): json.dump(SRC, open(os.environ['DUMP_SRC'], 'w'))
