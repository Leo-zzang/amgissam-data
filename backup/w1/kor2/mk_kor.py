"""고2 국어 단원 데이터(kor2/E01.py 화법과 언어, F01.py 문학) → tqd_{키}.js + sdx_{키}.json + efig_{키}.js
사용: python3 mk_kor.py KE1 E01 E02 …"""
import os, sys, json, re, zlib, importlib.util, collections
BASE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BASE); sys.path.insert(0, BASE + '/../eth')
import sfix
from sfix import arrange
_OR = ['갑', '을', '병', '정', '무', '㉠', '㉡', '㉢', '㉣', '㉤', 'A', 'B', 'C', 'D', 'E', '(가)', '(나)', '(다)', '(라)', '(마)', 'ㄱ', 'ㄴ', 'ㄷ', 'ㄹ']
def ordered(o):  # (가)~(마)·A~E 등 기호만으로 된 선택지는 차례대로 정렬
    return all(x and all(p in _OR for p in x.split(', ')) for x in o)
def okey(x):
    p = x.split(', '); return (len(p), [_OR.index(c) for c in p])
sfix.ordered = ordered; sfix.okey = okey
CIR = '①②③④⑤'
KEY = sys.argv[1]; UNITS = sys.argv[2:]
def old(s):
    """옛 받침(ᇰ·ᇙ 등)이 붙은 현대 글자는 첫가끝 자모로 풀어 한 글꼴로 모이게 한다"""
    import unicodedata
    return re.sub('[가-힣](?=[\u11c3-\u11ff\ud7cb-\ud7ff])', lambda m: unicodedata.normalize('NFD', m.group()), s)
def load(u):
    spec = importlib.util.spec_from_file_location(u, f'{BASE}/{u}.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    xf = f'{BASE}/exp/{u}.py'
    if os.path.exists(xf):  # 자세한 해설 덮어쓰기: EXP = {번호: (문제 앞부분, ex 목록, wr 사전)}
        sp = importlib.util.spec_from_file_location(u + 'x', xf); x = importlib.util.module_from_spec(sp); sp.loader.exec_module(x)
        for i, (pre, ex, wr) in x.EXP.items():
            q = m.Q[i]; assert q['q'].startswith(pre), (u, i, pre, q['q'][:30])
            q['ex'] = ex
            if wr: assert set(wr) == set(q.get('wr', {})), (u, i, 'wr 번호 불일치'); q['wr'] = wr
    lf = f'{BASE}/lv/{u}.py'
    if os.path.exists(lf):  # 자나기·만틀기·고기 단계 보강 문항(lv='j'|'m'|'g')
        sp = importlib.util.spec_from_file_location(u + 'lv', lf); x = importlib.util.module_from_spec(sp); sp.loader.exec_module(x)
        m.Q = list(m.Q) + [dict(q, _new=True) for q in x.Q]  # 맨 뒤에 붙여 기존 문항 id 유지
    return m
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
for u in UNITS:
    m = load(u); key, lab, title, flow = m.U
    key = 'K' + key  # KE01(화법과 언어)·KF01(문학)
    _HJ = json.load(open(f'{BASE}/hot_{KEY}.json')) if os.path.exists(f'{BASE}/hot_{KEY}.json') else {}
    HOT = getattr(m, 'HOT', None) or _HJ.get('ku', {}).get(u, _HJ.get('kw', {}))
    _nz = lambda t: re.sub(r'[\s·ㆍ]', '', t)
    _HN = {_nz(k): v for k, v in HOT.items()}
    def lvl(t):
        t = _nz(re.sub(r'<[^>]+>', '', t)); c = max([v for k, v in _HN.items() if k in t] or [0])
        return 5 if c >= 9 else 4 if c >= 7 else 3 if c >= 5 else 2 if c >= 3 else 1 if c >= 1 else 0
    m.NOTE = [(('★' * lvl(l) + ' ') if (not l.startswith(('▶', '★', '[헷갈림]')) and lvl(l)) else '') + l for l in m.NOTE]
    for q in m.Q:
        o0 = q['o'][0] if q.get('o') and not (q.get('wr') and 1 in q['wr']) else ' '.join(q.get('o', []))
        txt = q['q'] + ' ' + re.sub(r'<svg.*?</svg>', '', q.get('box') or '') + ' ' + o0 + ' ' + ' '.join(q.get('ex', []) or q.get('ans', []))
        q['_hot'] = lvl(txt)
        if q['_hot'] and not q['q'].startswith('★'): q['q'] = '★' * q['_hot'] + ' ' + q['q']
    m.Q = sorted(m.Q, key=lambda q: (q.get('_new', False), q.get('_r', 1), 'beh'.index(q['t']), -q['_hot']))
    UN.append((key, f'{lab} {title}'))
    NF[key] = [list(x) for x in getattr(m, 'NFIG', [])]
    for x in NF[key]: assert any(l.startswith(x[0]) for l in m.NOTE), (key, '그림 소제목 없음', x[0])
    clean = [re.sub(r'\{\{(.*?)\}\}', r'\1', l) for l in m.NOTE]
    NOTES.append([key, title, flow, [l for l in clean], m.MEMO])
    LYX[key] = [f'📌 {lab} {title} · 시험 대비 빈칸'] + m.NOTE
    Q = []
    cnt = collections.Counter(q['t'] for q in m.Q)
    print(u, dict(cnt), '그림', sum('class="fig"' in (q.get('box') or '') for q in m.Q))
    for q in m.Q:
        if 'ans' in q:  # 서술형
            ex = '[예시 답안]\n' + '\n'.join(q['ans']) + '\n[채점 기준]\n' + '\n'.join(q['rub'])
            d = dict(t='h', q=q['q'] + ' [서술형]', ex=ex)
            if q.get('box'): d['box'] = q['box']
            if q.get('lv'): d['lv'] = q['lv']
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
        q['ex'] = sort_fix(q['ex']); q['id'] = f'{key}_{q["t"]}{i}'; q['u'] = key; q.pop('fix', None)
        if q.get('o'):
            mm = re.search(r'\[정답 ([①②③④⑤])\]', q['ex'])
            if not mm or CIR.index(mm.group(1)) + 1 != q['a']: bad.append(q['id'] + ' 정답표시')
        D.append(q)
    # SDX qs (빈칸·오늘의 문제용): 예상기출 앞 5개
    for q in [q for q in Q if q['t'] == 'e'][:5]:
        SQ.append([key, re.sub(r'</?[a-zA-Z][^>]*>', ' ', q['q']), q['o'], q['a'] - 1, q['ex'].split('\n[오답')[0]])
dist = collections.Counter((q['t'], q['a']) for q in D if q.get('o'))
bad += [f"그림 없음: {d.get('q','')[:30]}" for d in D if "그림" in d.get("q","") and 'class="fig"' not in (d.get("box") or "")]
import collections as _c; print('그림 문제', dict(_c.Counter(d['u'] for d in D if 'class="fig"' in (d.get('box') or ''))))
print('총', len(D), '오류', bad); print('정답 분포', sorted(dist.items()))
js = f'window.TQD=window.TQD||{{}};TQD["{KEY}"]=' + json.dumps({'units': UN, 'D': D}, ensure_ascii=False) + ';'
js = old(js)
open(f'{BASE}/tqd_{KEY}.js', 'w').write(js.replace('</', '<\\/'))
open(f'{BASE}/sdx_{KEY}.json', 'w').write(old(json.dumps({'notes': NOTES, 'qs': SQ, 'lyx': LYX, 'units': UN}, ensure_ascii=False)))
print('size', len(js.encode()), '요점그림', {k: len(v) for k, v in NF.items()})
open(f'{BASE}/efig_{KEY}.js', 'w').write(old('window.EFIG=window.EFIG||{};Object.assign(EFIG,' + json.dumps(NF, ensure_ascii=False) + ');').replace('</', '<\\/'))
