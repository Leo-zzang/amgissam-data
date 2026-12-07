"""문제 난이도·변별력 자동 검사 (2026-12-07)
사용: python3 lint_q.py T01 T02 ...   (hist/{단원}.py)
기준: 정답 최장 보기 ≤25%, 엉뚱·극단 오답 0, 예상기출 ㄱㄴㄷ≥6·부정형≥5·자료≥16(80%),
      심화 자료 ≥8, 오답 바로잡기 모두 12자 이상, 보기 길이 차(최장/최단) ≤2.2 (문장형)"""
import sys, re, importlib.util
EXT = re.compile(r'아무 (관계|상관)|관계(가)? 없|상관없|언제나|항상|무조건|끝없이|절대|전혀|모두 없|필요 없|키워야|버려야|않아도 된다')
def load(u):
    sp = importlib.util.spec_from_file_location(u, f'{u}.py' if '/' in u else f'/home/claude/w1/hist/{u}.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
def is_combo(o): return all(re.match(r'^[ㄱ-ㅎ㉠-㉤갑을병정무A-E](,|$)', x) for x in o) or all(re.search(r' - |\(가\)|갑 ', x) for x in o)
def has_data(q): return bool(q.get('box')) or len(q['q']) > 70
tot_bad = 0
for u in sys.argv[1:]:
    Q = load(u).Q; bad = []; longest = n_sent = 0
    e = [q for q in Q if q['t'] == 'e']; h = [q for q in Q if q['t'] == 'h']
    for i, q in enumerate(Q):
        if 'ans' in q: continue
        o = q['o']; wr = q.get('wr') or {}
        a = [k for k in range(1, 6) if k not in wr][0] - 1 if len(wr) == 4 else 0
        tag = f"{q['t']}{i}"
        for k, x in enumerate(o):
            if k != a and EXT.search(x) and q['t'] != 'b': bad.append(f'{tag} 극단/엉뚱 보기: {x}')
        for k, v in wr.items():
            if len(v) < 12: bad.append(f'{tag} 바로잡기 짧음 ⑤{k}: {v}')
        if not is_combo(o):
            n_sent += 1; L = [len(x) for x in o]
            if L[a] == max(L) and L.count(max(L)) == 1: longest += 1
            if min(L) >= 8 and max(L) / min(L) > 2.2: bad.append(f'{tag} 보기 길이 차 {max(L)}/{min(L)}')
    import collections
    cnt = collections.Counter(q['t'] for q in Q)
    if cnt != {'b': 10, 'e': 20, 'h': 10}: bad.append(f'개수 {dict(cnt)}')
    gn = sum(1 for q in e if q.get('o') and q['o'][0].startswith('ㄱ'))
    neg = sum(1 for q in e if re.search(r'옳지 않은|않은 것|틀린', q['q']))
    dat = sum(1 for q in e if has_data(q)); hdat = sum(1 for q in h if has_data(q))
    r = longest / max(n_sent, 1)
    if r > .25: bad.append(f'정답 최장 {longest}/{n_sent}={r:.0%} (>25%)')
    if gn < 6: bad.append(f'예상기출 ㄱㄴㄷ {gn} (<6)')
    if neg < 5: bad.append(f'예상기출 부정형 {neg} (<5)')
    if dat < 16: bad.append(f'예상기출 자료 {dat}/20 (<16)')
    if hdat < 8: bad.append(f'심화 자료 {hdat}/10 (<8)')
    print(f'== {u}: 정답최장 {r:.0%} ㄱㄴㄷ {gn} 부정형 {neg} 자료 {dat}/20 심화자료 {hdat}/10 → 문제 {len(bad)}건')
    for b in bad[:40]: print('  ', b)
    tot_bad += len(bad)
sys.exit(1 if tot_bad else 0)
