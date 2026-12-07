"""중2 수학 2학기 2회고사(키 M) 통일 형식 데이터: 기본 10(m2_basic) + 예상기출 20(m2_q) + 심화 10(m2_hard, 서술형 2)
출력: /home/claude/w1/tskin/tqd_M2.js (TQD["M"]), tq_M2_check.txt"""
import sys, json, re, zlib, html
sys.path.insert(0, '/home/claude/w1/m2'); sys.path.insert(0, '/home/claude/w1/tq')
import m2_basic, m2_q, m2_hard, m2_notes
from sfix import arrange
from tqgen import balance
CIR = '①②③④⑤'
FG = json.load(open('/home/claude/w1/m2/figs.json'))
UN = [(u[0], f'{u[0][1:]} {u[2]}') for u in m2_notes.U]
HU = {'01': 'M01', '02': 'M02', '03': 'M03', '04': 'M04', '05': 'M05', '06': 'M06'}

TIP = {
 'M01': ('평행선이 보이면 닮은 삼각형부터 찾고, 작은 삼각형 : 큰 삼각형 = AD : AB로 비례식을 세워요.',
         'DE : BC를 구할 때 AD : DB를 쓰면 틀려요. 반드시 AD : AB(전체)를 써요.'),
 'M02': ('중점 2개 → 평행 + 길이 1/2. 무게중심 → 중선을 2 : 1, 넓이는 6등분.',
         '무게중심의 2 : 1은 꼭짓점 쪽이 2예요. 넓이는 1/3과 1/6을 헷갈리지 마세요.'),
 'M03': ('닮음비 m : n → 넓이의 비 m² : n², 부피의 비 m³ : n³.',
         '길이·둘레는 닮음비 그대로, 넓이는 제곱, 부피는 세제곱. 단위(cm, m, km)도 꼭 확인!'),
 'M04': ('직각삼각형을 찾거나 만들어서(수선·대각선) a² + b² = c²을 써요.',
         '빗변(직각의 맞은편, 가장 긴 변)을 먼저 정하고 식을 세워요. 뺄셈만 하거나 더하기만 하면 틀려요.'),
 'M05': ('동시에 일어나면 곱(×), 따로(또는) 일어나면 합(+). 순서가 있는지(회장·부회장) 없는지(대표) 먼저 판단!',
         '겹치는 경우를 두 번 세지 않았는지, 0이 맨 앞에 오는지 확인해요.'),
 'M06': ('확률 = (사건의 경우의 수) ÷ (모든 경우의 수). "적어도"가 나오면 1 − (반대 사건)으로 계산해요.',
         '꺼낸 것을 다시 넣는지(같은 확률) 넣지 않는지(분모가 줄어듦) 꼭 확인해요.'),
}

def steps(lst):
    return '\n'.join(f'{i+1}) {s}' for i, s in enumerate(lst))

def solfig(svg):
    return '\n<b>[해설 그림]</b>' + svg if svg else ''

def sort_fix(ex):
    L = ex.split('\n'); out = []; buf = []
    def fl():
        buf.sort(key=lambda s: CIR.index(s[0])); out.extend(buf); buf.clear()
    for l in L:
        if l[:1] in CIR: buf.append(l)
        else: fl(); out.append(l)
    fl(); return '\n'.join(out)

D = []
for uk, uname in UN:
    Q = []
    tip, trap = TIP[uk]
    # 기본 10
    for b in [x for x in m2_basic.B if x['u'] == uk]:
        o = b['o']
        ex = f'[정답 ①] {o[0]}\n[풀이]\n' + steps(b['ex'])
        if b['wr']:
            ex += '\n[오답 바로잡기]\n' + '\n'.join(f'{CIR[k-1]} {o[k-1]} → {v}' for k, v in sorted(b['wr'].items()))
        ex += f'\n[핵심] {tip}'
        q = dict(t='b', q=b['q'], o=o[:], a=1, ex=ex)
        if b['fig']:
            q['extra'] = b['fig'](False); q['ex'] += solfig(b['fig'](True))
        Q.append(q)
    # 예상기출 20
    for x in [x for x in m2_q.Q if x[0] == uk]:
        _, qt, o, ai, e = x
        st = [s.strip() for s in re.split(r'\s*→\s*', e) if s.strip()]
        ex = f'[정답 ①] {o[0]}\n[풀이]\n' + steps(st) + f'\n[핵심] {tip}\n[함정 주의] {trap}'
        q = dict(t='e', q=qt, o=o[:], a=ai + 1, ex=ex)
        if qt in FG['Q']:
            p, s = FG['Q'][qt]; q['extra'] = p; q['ex'] += solfig(s)
        Q.append(q)
    # 심화 10 (마지막 2개 → 서술형)
    hs = [h for h in m2_hard.H if HU[h['u']] == uk]
    for i, h in enumerate(hs):
        o = h['o']; a = h['a']; ans = o[a - 1]
        st = [s.strip() for s in re.split(r'\s*→\s*', h['why']) if s.strip()]
        cmp = ''
        if h.get('cmp'):
            rows = h['cmp']
            cmp = '\n<table class="tb">' + ''.join('<tr>' + ''.join((f'<th>{html.escape(str(c))}</th>' if r == 0 else f'<td>{html.escape(str(c))}</td>') for c in row) + '</tr>' for r, row in enumerate(rows)) + '</table>'
        svg = FG['H'].get(h['q'])
        if i >= len(hs) - 2:   # 서술형
            q = dict(t='h', q=h['q'].rstrip('?') .rstrip('는은') + ' 풀이 과정을 쓰고 답을 구하시오. [서술형]', ex='')
            q['q'] = h['q'] + ' (풀이 과정을 쓰고 답을 구하시오.) [서술형]'
            n = len(st)
            c1 = max(1, round(n * .4)); c2 = max(c1 + 1, n - 1) if n > 2 else n
            rub = [f'1단계 (40%): {"; ".join(st[:c1])}', f'2단계 (40%): {"; ".join(st[c1:c2]) or "식을 세워 계산하기"}', f'3단계 (20%): 답 {ans} 쓰기']
            q['ex'] = '[예시 답안]\n' + steps(st) + f'\n답: {ans}\n[채점 기준]\n' + '\n'.join(rub) + cmp + f'\n[핵심] {h.get("one") or tip}' + solfig(svg[1] if svg else '')
            if h.get('box'): q['box'] = h['box']
            if svg: q['extra'] = svg[0]
            Q.append(q); continue
        ex = f'[정답 ①] {ans}\n[풀이]\n' + steps(st)
        if h.get('wrong'):
            # wrong 키는 원래 보기 번호(1~5)
            ex += '\n[오답 바로잡기]\n' + '\n'.join(f'{CIR[k-1]} {o[k-1]} → {v}' for k, v in sorted(h['wrong'].items()) if k != a)
        ex += cmp + f'\n[핵심] {h.get("one") or tip}' + solfig(svg[1] if svg else '')
        # [정답 ①]의 ①은 실제 정답 번호로
        ex = ex.replace('[정답 ①]', f'[정답 {CIR[a-1]}]', 1)
        q = dict(t='h', q=h['q'], o=o[:], a=a, ex=ex)
        if h.get('box'): q['box'] = h['box']
        if svg: q['extra'] = svg[0]
        Q.append(q)
    Q = arrange(Q)
    for tier in 'beh':
        cnt = {i: 0 for i in range(1, 6)}
        for q in [q for q in Q if q['t'] == tier and q.get('o')]:
            if all(x[:1] in 'ㄱㄴㄷㄹ' for x in q['o']): cnt[q['a']] += 1; continue
            tgt = min(cnt, key=lambda k: (cnt[k], (zlib.crc32(q['q'].encode()) + k) % 5))
            sh = (tgt - q['a']) % 5; mp = {i: (i + sh) % 5 for i in range(5)}
            no = [None] * 5
            for i, o in enumerate(q['o']): no[mp[i]] = o
            q['o'] = no; q['a'] = tgt; cnt[tgt] += 1
            q['ex'] = ''.join(CIR[mp[CIR.index(c)]] if c in CIR else c for c in q['ex'])
    for i, q in enumerate(Q):
        q['ex'] = sort_fix(q['ex'])
        q['id'] = f'{uk}_{q["t"]}{i}'; q['u'] = uk
        q.pop('fix', None)
        D.append(q)

# 검사
from collections import Counter
bad = []
for q in D:
    if q.get('o'):
        m = re.search(r'\[정답 ([①②③④⑤])\]', q['ex'])
        if not m or CIR.index(m.group(1)) + 1 != q['a']: bad.append(q['id'])
        if len(q['o']) != 5 or len(set(q['o'])) != 5: bad.append(q['id'] + ':opts')
cnt = Counter((q['u'], q['t']) for q in D)
dist = Counter((q['t'], q['a']) for q in D if q.get('o'))
sv = Counter(q['u'] for q in D if not q.get('o'))
print('총', len(D), '검사 오류', bad)
print('단계별', sorted(cnt.items())); print('서술형', dict(sv)); print('정답 분포', sorted(dist.items()))
js = 'window.TQD=window.TQD||{};TQD["M"]=' + json.dumps({'units': UN, 'D': D}, ensure_ascii=False) + ';'
js = js.replace('</', '<\\/')
open('/home/claude/w1/tskin/tqd_M2.js', 'w').write(js)
print('size', len(js.encode()))
