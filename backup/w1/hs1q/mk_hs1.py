"""고1 한국사1 (기존 문제 + 자이스토리 내신 한국사1 e북 보고 만든 그림 문제) → tqd_{키}.js + sdx_{키}.json + efig_{키}.js
사용: python3 mk_hs1.py A1   (1학기 1회, A01~A09, 기존 old_A.js = 루트 tqd_A.js@0572cbe)
      python3 mk_hs1.py B1   (1학기 2회, B10~B12, 기존 old_B.js)
새 문제: x_{단원}.py (Q, NFIG). 기존 요점·빈칸: ab_sdx.json(sdx8.js@0572cbe의 SDX A/B, LYX) — 기존 별(9개교 기출 빈도)은 그대로 둔다.
새 문제 빈출 ★: hot_counts.json (e북 단원 쪽 범위에서 요점 {{핵심어}} 횟수, mk_hot.py로 만듦)"""
import os, sys, json, re, zlib, importlib.util, collections
BASE = os.path.dirname(os.path.abspath(__file__)); W1 = os.path.abspath(BASE + '/..'); ROOT = os.path.abspath(W1 + '/../..')
sys.path.insert(0, BASE); sys.path.insert(0, W1 + '/eth')
from sfix import arrange, ordered
CIR = '①②③④⑤'
KEY = sys.argv[1]
SRC = {'A1': (BASE + '/old_A.js', 'A', ['A01', 'A02', 'A03', 'A04', 'A05', 'A06', 'A07', 'A08', 'A09']),
       'B1': (BASE + '/old_B.js', 'B', ['B10', 'B11', 'B12'])}[KEY]


def jsobj(path):
    s = open(path).read(); i = s.index('=', s.index('TQD[')) + 1
    s = s[i:].rstrip().rstrip(';').replace('<\\/', '</')
    s = re.sub(r'([{,])(units|D):', r'\1"\2":', s, count=2)
    return json.loads(s)


OLD = jsobj(SRC[0]); OD = collections.defaultdict(list)
for q in OLD['D']: OD[q['u']].append(q)
TITLES = dict(OLD['units'])
JK = json.load(open(BASE + '/ab_sdx.json'))
NOTES0 = {n[0]: n for n in JK['SDX'][SRC[1]]['notes']}
HOT = json.load(open(BASE + '/hot_counts.json')) if os.path.exists(BASE + '/hot_counts.json') else {}
_nz = lambda t: re.sub(r'[\s·ㆍ]', '', t)


def remap(ex, mp): return ''.join(CIR[mp[CIR.index(c)]] if c in CIR else c for c in ex)


def norm_old(q):
    """기존 문제를 '정답이 ①' 형태로 (나중에 새 문제와 함께 정답 위치를 고르게 섞음)"""
    q = dict(q); q.pop('id', None); q.pop('u', None)
    if not q.get('o'): return q
    a = q['a'] - 1; order = [a] + [i for i in range(5) if i != a]
    mp = {old: new for new, old in enumerate(order)}
    q['o'] = [q['o'][i] for i in order]; q['ex'] = remap(q['ex'], mp); q['a'] = 1
    m = re.match(r'^(★+)\s*', q['q']); q['_old'] = len(m.group(1)) if m else 0
    q['q'] = re.sub(r'^★+\s*', '', q['q'])
    return q


def steps(l): return '\n'.join(f'{i+1}) {s}' for i, s in enumerate(l))


def sort_fix(ex):
    L = ex.split('\n'); out = []; buf = []
    def fl():
        buf.sort(key=lambda s: CIR.index(s[0])); out.extend(buf); buf.clear()
    for l in L:
        if l[:1] in CIR: buf.append(l)
        else: fl(); out.append(l)
    fl(); return '\n'.join(out)


def conv_new(q, u):
    if 'ans' in q:
        ex = '[예시 답안]\n' + '\n'.join(q['ans']) + '\n[채점 기준]\n' + '\n'.join(q['rub'])
        d = dict(t='h', q=q['q'] + ' [서술형]', ex=ex)
        if q.get('box'): d['box'] = q['box']
        if q.get('lv'): d['lv'] = q['lv']
        return d
    o = q['o']; wr = q.get('wr') or {}
    if wr and 1 in wr:
        k = [i for i in range(1, 6) if i not in wr]; assert len(k) == 1, q['q']
        k = k[0]; o = [o[k-1]] + [x for i, x in enumerate(o) if i != k-1]
        nw = {}
        for j, v in wr.items(): nw[j + 1 if j < k else j] = v
        wr = nw
    assert len(o) == 5 and len(set(o)) == 5, (u, q['q'][:40])
    ex = f'[정답 ①] {o[0]}\n[풀이]\n' + steps(q['ex'])
    if wr: ex += '\n[오답 바로잡기]\n' + '\n'.join(f'{CIR[k-1]} {o[k-1]} → {v}' for k, v in sorted(wr.items()))
    d = dict(t=q['t'], q=q['q'], o=list(o), a=1, ex=ex)
    if q.get('box'): d['box'] = q['box']
    if q.get('fix'): d['fix'] = True
    if q.get('lv'): d['lv'] = q['lv']
    return d


ADD = {}


def load(u):
    """x_{u}.py(자이스토리 보강) + y_{u}.py(2026-12-17 기출 보강: 직전문제·수능·학교 평가지에서 빠진 개념). y의 ADD = 요점·빈칸 끝에 붙일 줄
    z_{u}.py(2026-12-22 받은 자료와 비교해 빠진 내용 보강)도 같은 모양"""
    Q, NF = [], []
    for pre in ('x_', 'y_', 'z_'):
        f = f'{BASE}/{pre}{u}.py'
        if not os.path.exists(f): continue
        sp = importlib.util.spec_from_file_location(pre + u, f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        if pre == 'z_':   # 단계(j 자나기·m 만틀기·g 고기)를 직접 정한다. 안 정하면 별 적은 새 문항이 lv_block에서 숨겨진다.
            for q in m.Q: q.setdefault('lv', 'g' if 'ans' in q or q['t'] == 'h' else 'm' if q['t'] == 'e' and '<보기>' in q['q'] else 'j')
        Q += m.Q; NF += getattr(m, 'NFIG', []); ADD.setdefault(u, []).extend(getattr(m, 'ADD', []))
    return Q, NF


# 이미 올린 문항의 id는 그대로 둔다(학생 기록·별표가 id에 묶여 있음). ids_{KEY}.json = {문제 열쇠: id}
IDF = f'{BASE}/ids_{KEY}.json'
def idkey(q, u):
    return u + '|' + re.sub(r'^★+\s*', '', q['q']) + '|' + (q['o'][q['a'] - 1] if q.get('o') else '') + '|' + str(zlib.crc32((q.get('box') or '').encode()))
IDS = json.load(open(IDF)) if os.path.exists(IDF) else {}

D = []; UN = []; NOTES = []; LYX = {}; SQ = []; NF = {}; bad = []; rep = []
for u in SRC[2]:
    xq, nfig = load(u)
    hot = HOT.get(u, {}); hn = {_nz(k): v for k, v in hot.items() if len(_nz(k)) >= 2}
    vals = sorted(set(hn.values()), reverse=True)
    def lvl(t):
        t = _nz(re.sub(r'<[^>]+>', '', t)); c = max([v for k, v in hn.items() if k in t] or [0])
        if not c: return 0
        n = len(hn); r = sorted(hn.values(), reverse=True).index(c) / max(1, n)   # 핵심어 순위(상위 비율)
        return 5 if r < .08 else 4 if r < .22 else 3 if r < .45 else 2 if r < .7 else 1
    Q = [norm_old(q) for q in OD[u]] + [conv_new(q, u) for q in xq]
    for q in Q:
        txt = q['q'] + ' ' + re.sub(r'<svg.*?</svg>', '', q.get('box') or '') + ' ' + (q['o'][0] if q.get('o') else '') + ' ' + q['ex'].split('[오답')[0]
        q['_hot'] = q.pop('_old') if '_old' in q else lvl(txt)
        if q['_hot']: q['q'] = '★' * q['_hot'] + ' ' + q['q']
    Q.sort(key=lambda q: ('beh'.index(q['t']), -q['_hot']))
    n0 = NOTES0[u]; lyx = JK['LYX'][u]
    star = lambda l: (('★' * lvl(l) + ' ') if (not l.startswith(('▶', '★', '[헷갈림]', '📌')) and lvl(l)) else '') + l
    lyx2 = list(lyx) + [star(l) for l in ADD.get(u, [])]   # 기존 별 유지, 기출 보강 줄 추가
    clean = [re.sub(r'\{\{(.*?)\}\}', r'\1', l) for l in lyx2[1:]]
    NOTES.append([u, n0[1], n0[2], clean, n0[4]]); LYX[u] = lyx2
    UN.append((u, dict(OLD['units'])[u]))
    NF[u] = [list(x) for x in nfig]
    for x in NF[u]: assert any(l.startswith(x[0]) for l in clean), (u, '그림 소제목 없음', x[0])
    Q = arrange(Q)
    GA = '가나다라마'
    for q in Q:   # (가)~(마) 하나씩만 쓴 선택지는 (가)부터 차례로
        o = q.get('o') or []
        lab = [re.match(r'^\(([가나다라마])\)(?!\s*[-,])', x) for x in o]
        if len(o) == 5 and all(lab) and len({m.group(1) for m in lab}) == 5:
            new = sorted(o, key=lambda x: GA.index(x[1])); ans = o[q['a'] - 1]
            mp = {i: new.index(o[i]) for i in range(5)}
            q['o'] = new; q['a'] = new.index(ans) + 1; q['ex'] = remap(q['ex'], mp); q['fix'] = True
    for tier in 'beh':
        c = {i: 0 for i in range(1, 6)}
        for q in [q for q in Q if q['t'] == tier and q.get('o')]:
            if q.get('fix') or all(x[:1] in 'ㄱㄴㄷㄹ' for x in q['o']) or ordered(q['o']):
                c[q['a']] += 1; continue
            tgt = min(c, key=lambda k: (c[k], (zlib.crc32(q['q'].encode()) + k) % 5))
            sh = (tgt - q['a']) % 5; mp = {i: (i + sh) % 5 for i in range(5)}
            no = [None] * 5
            for i, x in enumerate(q['o']): no[mp[i]] = x
            q['o'] = no; q['a'] = tgt; c[tgt] += 1
            q['ex'] = remap(q['ex'], mp)
    used = {v for k, v in IDS.items() if k.startswith(u + '|')}; nx = 0
    for q in Q:
        k = idkey(q, u)
        if k not in IDS:
            while f'{u}_{q["t"]}x{nx}' in used: nx += 1
            IDS[k] = f'{u}_{q["t"]}x{nx}'; used.add(IDS[k])
        q['ex'] = sort_fix(q['ex']); q['id'] = IDS[k]; q['u'] = u; q.pop('fix', None); q.pop('_hot', None)
        if q.get('o'):
            mm = re.search(r'\[정답 ([①②③④⑤])', q['ex'])
            if not mm or CIR.index(mm.group(1)) + 1 != q['a']: bad.append(q['id'] + ' 정답표시')
        D.append(q)
    nf = sum('class="fig"' in (q.get('box') or '') for q in Q)
    rep.append(f"{u}: 기존 {len(OD[u])} + 새 {len(xq)} = {len(Q)} (기본 {sum(q['t']=='b' for q in Q)}·예상 {sum(q['t']=='e' for q in Q)}·심화 {sum(q['t']=='h' for q in Q)}), 그림 문제 {nf}, 요점 그림 {len(NF[u])}")
    for q in [q for q in Q if q['t'] == 'e'][:5]:
        SQ.append([u, re.sub(r'</?[a-zA-Z][^>]*>', ' ', q['q']), q['o'], q['a'] - 1, q['ex'].split('\n[오답')[0]])
json.dump(IDS, open(IDF, 'w'), ensure_ascii=False, indent=0)
dup = [k for k, v in collections.Counter(q['id'] for q in D).items() if v > 1]
bad += [f'id 겹침 {x}' for x in dup]
bad += [f"그림 없음: {d['id']}" for d in D if re.search(r'그림|지도|포스터|사진', d['q']) and '<' not in (d.get('box') or '') and d['id'].split('_')[0] and d.get('_new')]
print('\n'.join(rep))
dist = collections.Counter((q['t'], q['a']) for q in D if q.get('o'))
print('총', len(D), '오류', bad); print('정답 분포', sorted(dist.items()))
js = f'window.TQD=window.TQD||{{}};TQD["{KEY}"]=' + json.dumps({'units': UN, 'D': D}, ensure_ascii=False) + ';'
open(f'{BASE}/tqd_{KEY}.js', 'w').write(js.replace('</', '<\\/'))
json.dump({'notes': NOTES, 'qs': SQ, 'lyx': LYX, 'units': UN}, open(f'{BASE}/sdx_{KEY}.json', 'w'), ensure_ascii=False)
open(f'{BASE}/efig_{KEY}.js', 'w').write(('window.EFIG=window.EFIG||{};Object.assign(EFIG,' + json.dumps(NF, ensure_ascii=False) + ');').replace('</', '<\\/'))
print('size', len(js.encode()))
