"""고3 미적분Ⅱ(CB1·CB2) 공통 도구: 수식 표기 변환, 문제 추가 a(), 검산, 그림, 빌드.
수식 표기(문제·해설·보기·요점 글):
  a_n, a_{n+1}, e^x, e^{2x}   → 아래·위 첨자      √{…}, √3 → 근호     a/b, (…)/(…), \\f{…}{…} → 세로 분수
  lim[n→∞]  ∑[n=1][∞]  ∫[0][1]  → 범위가 붙은 기호
a(단계, 발문, 보기(정답 먼저, 오답은 4개 이상 — 정답 번호가 고르게 되도록 4개를 고름), 풀이줄, 그림, 오답이유{보기글:이유}, 서술형답, 별, ck=검산값)
ck는 풀이와 따로 수치로 구한 값(함수 또는 수). 정답 보기의 값과 다르면 빌드가 실패한다."""
import sys, math, re, json, zlib, collections, importlib, os
sys.path.insert(0, '/home/claude/w1/mx')
from mxlib import F, R, B, K, tb, table
from mpmath import mp, mpf, quad, diff, nsum, inf, findroot
import mpmath as M
mp.dps = 40
pi = mp.pi; e = mp.e
sin, cos, tan, exp, ln, sqrt = M.sin, M.cos, M.tan, M.exp, M.log, M.sqrt
sec = lambda x: 1 / cos(x); csc = lambda x: 1 / sin(x); cot = lambda x: 1 / tan(x)

# ---------- 검산 도우미 ----------
def Ln(f, n=10 ** 8): return f(mpf(n))                       # 수열의 극한
def L0(f, a=0, h='1e-12'): return f(mpf(a) + mpf(h))         # x→a+
def S(f, k=1): return nsum(f, [k, inf])                      # 급수
def I(f, *ab): return quad(f, list(ab))                      # 정적분
def D(f, x, n=1): return diff(f, x, n)                       # 미분계수

# ---------- 수식 변환 ----------
def _close(s, i, o='(', c=')'):
    d = 0
    for j in range(i, len(s)):
        if s[j] == o: d += 1
        elif s[j] == c:
            d -= 1
            if d == 0: return j
    raise ValueError('괄호 짝: ' + s)
def _open(s, i, o='(', c=')'):
    d = 0
    for j in range(i, -1, -1):
        if s[j] == c: d += 1
        elif s[j] == o:
            d -= 1
            if d == 0: return j
    raise ValueError('괄호 짝: ' + s)
AL = lambda ch: ch.isascii() and ch.isalnum() or ch in "πθαβ√′.∞"
def _left(s, i):
    """s[i]가 '/'일 때 왼쪽 항의 시작"""
    j = i
    while j > 0:
        c = s[j - 1]
        if c == ')': j = _open(s, j - 1)
        elif c == '}':
            j = _open(s, j - 1, '{', '}')
            if j > 0 and s[j - 1] in '^_√': j -= 1
        elif AL(c) or (c in '^_' and j < i): j -= 1
        else: break
    return j
def _right(s, i):
    j = i + 1; st = j
    while j < len(s):
        c = s[j]
        if c == '(' and (j == st or s[j - 1] in "√′" or s[j - 1].isalpha()): j = _close(s, j) + 1
        elif c == '(': break
        elif c in '^_√' and j + 1 < len(s) and s[j + 1] == '{': j = _close(s, j + 1, '{', '}') + 1
        elif c in '^_' and j + 1 < len(s) and s[j + 1] in '−': j += 2
        elif AL(c) or c in '^_': j += 1
        else: break
        if s[j - 1] == ')' and s[st] == '(' and (j >= len(s) or s[j] not in '^_'): break
    while s[j - 1] == '.' and j > st: j -= 1
    return j
def strip(t):
    return t[1:-1] if t[:1] == '(' and _close(t, 0) == len(t) - 1 else t
def fr(s):
    """a/b → \\f{a}{b}"""
    while True:
        m = re.search(r'(?<=[\w)}′∞])/(?=[\w(√π−])', s)
        if not m: return s
        i = m.start(); l = _left(s, i); r = _right(s, i)
        assert l < i and r > i + 1, ('분수', s)
        fn = re.search(r'(ln|sin|cos|tan|sec|csc|cot)(\^\S+)?\s*$', s[:l])   # 'ln (1 + t)/2', 'sin x/x'처럼 뜻이 갈리는 표기 막기
        assert not (fn and not ('π' in s[l:i] or re.fullmatch(r'\(?[\dn]*[xθαβtABC]( [+−] [xθαβ])?\)?', s[l:i]) and re.fullmatch(r'\d', s[i + 1:r]))), ('함수 뒤 분수', s)
        assert not re.fullmatch(r'ln|sin|cos|tan|sec|csc|cot', s[i + 1:r]), ('분모 함수', s)
        s = s[:l] + '\\f{' + strip(s[l:i]) + '}{' + strip(s[i + 1:r]) + '}' + s[r:]
RS = '<svg class="rs" viewBox="0 0 12 20" preserveAspectRatio="none" aria-hidden="true"><path d="M0.5 12 L2.6 10.6 L6 19.4 L11.4 0.3 L12.6 0.3"/></svg>'
def H(s, mode='h'):
    s = fr(s)
    if mode == 'h':   # 세로 분수 하나만 든 괄호는 벗긴다: sin (π/3), (1/2) sin x  (f(π/3)·(−1/2)·(1/2)^n은 그대로)
        i = 0
        while True:
            m = re.compile(r'(?:(?<=^)|(?<=[\s=]))\(\\f\{').search(s, i)
            if not m: break
            j = _close(s, m.start()); k = _close(_t := s, m.end() - 1, '{', '}'); k = _close(_t, k + 1, '{', '}')
            if k == j - 1 and s[j + 1:j + 2] not in ('^', '('): s = s[:m.start()] + s[m.start() + 1:j] + s[j + 1:]
            i = m.start() + 1
    return _cv(s, mode)
def _arg(s, i):
    j = _close(s, i, '{', '}'); return s[i + 1:j], j + 1
SUPU = dict(zip('0123456789+−()nx', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁽⁾ⁿˣ'), t='ᵗ', k='ᵏ')
SUBU = dict(zip('0123456789+−()nxk', '₀₁₂₃₄₅₆₇₈₉₊₋₍₎ₙₓₖ'))
def _cv(s, mode):
    out = []; i = 0; h = mode == 'h'; v = mode == 'v'
    while i < len(s):
        c = s[i]
        if s.startswith('\\f{', i):
            a, i = _arg(s, i + 2); b, i = _arg(s, i)
            A, B_ = _cv(a, mode), _cv(b, mode)
            if h: out.append('<span class="amfr cbf"><span class="n">%s</span><span class="d">%s</span></span>' % (A, B_))
            elif v: out.append('((%s)/(%s))' % (A, B_))
            else:
                pa = lambda t: t if re.fullmatch(r"[\w.πθ√²³⁴ⁿˣ′₀-₉₊ₙ]+(\([^()]*\))?", t) else '(' + t + ')'
                pb = lambda t: t if re.fullmatch(r"[0-9.]+|[a-zA-Zπθ][²³⁴ⁿˣ₀-₉₊ₙ′]*(\([^()]*\))?|√[0-9]+", t) else '(' + t + ')'
                out.append(pa(A) + '/' + pb(B_))
            continue
        if c in '^_' and i + 1 < len(s):
            if s[i + 1] == '{': a, i = _arg(s, i + 1)
            elif s[i + 1] == '−': a = s[i + 1:i + 3]; i += 3
            else: a = s[i + 1]; i += 2
            if h:
                w = lambda t, r=r'−?[\wπθ]+': t if re.fullmatch(r, t) else '(' + t + ')'
                a = re.sub(r'\\f\{([^{}]*)\}\{([^{}]*)\}', lambda k: w(k.group(1)) + '∕' + w(k.group(2), r'\d+|[a-zπθ]'), a)   # 지수 속 분수는 옆으로 눕혀 쓴다
                t = 'sup' if c == '^' else 'sub'; out.append('<%s class="cbp">%s</%s>' % (t, _cv(a, mode), t))
            elif v: out.append('**(%s)' % _cv(a, mode) if c == '^' else '_' + a)
            else:
                U = SUPU if c == '^' else SUBU; A = _cv(a, mode)
                out.append(''.join(U[x] for x in A) if all(x in U for x in A) else c + (A if len(A) == 1 else '(' + A + ')'))
            continue
        if c == '√':
            if s[i + 1] == '{': a, i = _arg(s, i + 1)
            elif s[i + 1] == '(': j = _close(s, i + 1); a = s[i + 2:j]; i = j + 1
            else: m = re.match(r'[0-9.]+|[A-Za-zπ]', s[i + 1:]); a = m.group(0); i += 1 + len(a)
            A = _cv(a, mode)
            if h: out.append('<span class="amsq cbr">%s<span class="rc">%s</span></span>' % (RS, A))
            elif v: out.append('sqrt(%s)' % A)
            else: out.append('√' + (A if re.fullmatch(r'[0-9.]+|[a-zA-Zπ]', A) else '(' + A + ')'))
            continue
        if h and c == '(':   # 분수가 든 짧은 괄호는 줄이 나뉘지 않게
            j = _close(s, i)
            if j - i < 40 and '\\f{' in s[i:j]:
                out.append('<span class="cbnw">(%s)</span>' % _cv(s[i + 1:j], mode)); i = j + 1; continue
        if c == ' ' and out and out[-1].startswith('<span class="cblm') : c = '\u00a0'
        m = re.match(r'(lim)\[([^\]]*)\]|([∑∫])\[([^\]]*)\]\[([^\]]*)\]', s[i:])
        if m:
            i += m.end()
            if m.group(1):
                a = _cv(m.group(2), mode); out.append('<span class="cblm"><span>lim</span><span class="u">%s</span></span>' % a if h else 'lim(%s)' % a)
            else:
                sl = lambda t: re.sub(r'\\f\{([^{}]*)\}\{([^{}]*)\}', '\\1∕\\2', t) if h and m.group(3) == '∫' else t   # 적분 구간의 분수는 옆으로 눕혀 쓴다(π⁄2)
                a, b = _cv(sl(m.group(4)), mode), _cv(sl(m.group(5)), mode)
                if not h: out.append('%s(%s → %s)' % (m.group(3).replace('∑', 'Σ'), a, b) if m.group(3) == '∑' else '∫(%s → %s)' % (a, b))
                elif m.group(3) == '∑': out.append('<span class="cbsg"><span class="u">%s</span><span class="g">∑</span><span class="u">%s</span></span>' % (b, a))
                else: out.append('<span class="cbit"><span class="g">∫</span><span class="l"><span>%s</span><span>%s</span></span></span>' % (b, a))
            continue
        out.append('<span class="cbg">%s</span>' % c.replace('∕', '/') if h and c in 'πθαβ′″∕' else c); i += 1   # 홈피 글꼴에서 넓거나 굵게 보이는 글자
    return ''.join(out)
def val(s):
    """보기 글 → 값(수로 못 바꾸면 None)"""
    t = s.strip()
    if re.search(r'[가-힣ㄱ-ㅎ=<>≤≥,]', t): return None
    if re.search(r'(?<![a-z])[a-df-km-z](?![a-z])|[a-z]{4,}', re.sub(r'ln|sin|cos|tan', '', t)): return None
    try: t = _cv(fr(t), 'v')
    except Exception: return None
    t = t.replace('−', '-').replace('π', ' pi ').replace('·', '*').replace('×', '*')
    t = re.sub(r'ln\s*\(', 'log(', t); t = re.sub(r'ln\s*(sqrt\([^()]*\)|[0-9.]+|pi|e)', r'log(\1)', t)
    tk = re.findall(r'\*\*|[0-9.]+|sqrt|log|pi|e|[-+*/()]', t)
    if ''.join(tk) != re.sub(r'\s', '', t): return None
    o = []
    for x in tk:
        if o and (o[-1] in ('pi', 'e', ')') or re.match(r'[0-9.]', o[-1])) and (x in ('sqrt', 'log', 'pi', 'e', '(') or re.match(r'[0-9.]', x)): o.append('*')
        o.append(x)
    o = [('mpf("%s")' % x if re.match(r'[0-9.]', x) else x) for x in o]
    try: return eval(''.join(o), {'mpf': mpf, 'sqrt': M.sqrt, 'log': M.log, 'pi': pi, 'e': e})
    except Exception: return None

# ---------- 문제 ----------
def mk():
    P = []
    def a(t, q, o, st, fg=None, wr=None, ans=None, xs=3, ck=None):
        P.append(dict(t=t, q=q, o=o, st=st, fig=fg, wr=wr or {}, ans=ans, xs=xs, ck=ck))
    return P, a

CIR = '①②③④⑤'
def svgfix(h):
    """그림 글자의 위·아래 첨자와 ′·그리스 문자는 Times 글꼴로(홈피 글꼴에서는 칸이 넓게 벌어짐)"""
    def f(m):
        t = m.group(2)
        if '√' in t or '/' in t: return m.group(0)
        return m.group(1) + re.sub(r'[²³⁰¹⁴-⁹⁺⁻ⁿˣᵗᵏ₀-₉₊₋ₙₓₖ′πθαβ]+', lambda k: '<tspan style="font-family:\'Times New Roman\',Times,serif!important">%s</tspan>' % k.group(0), t) + '</text>'
    return re.sub(r'(<text[^>]*>)([^<]*)</text>', f, h)
_tb = tb
tb = lambda x: svgfix(_tb(x))
def build(KEY, mods, out):
    Dt = []; units = []; SD = {'notes': [], 'qs': [], 'lyx': {}, 'units': []}; bad = []; nock = []; cnt = collections.Counter(); NF = {}; tot = {}
    for mn in mods:
        m = importlib.import_module(mn); uk, un = m.U; units.append((uk, un)); SD['units'].append((uk, un)); Q = []; seen = set()
        for n, p in enumerate(m.P):
            tag = '%s #%d %s' % (uk, n + 1, p['q'][:34]); t = p['t']
            if p['q'] in seen: bad.append((tag, '중복'))
            seen.add(p['q'])
            ck = p['ck']
            if ck is not None: ck = ck() if callable(ck) else ck
            if p['ans'] is not None:
                st = p['st']; k = len(st); c1 = max(1, round(k * .4)); c2 = max(c1 + 1, k - 1) if k > 2 else k
                if ck is not None:
                    v = val(p['ans'])
                    if v is None or abs(v - ck) > 1e-5 * max(1, abs(ck)): bad.append((tag, '서술형 답', p['ans'], M.nstr(ck, 8)))
                else: nock.append(tag)
                ex = '[예시 답안]\n' + '\n'.join('%d) %s' % (i + 1, H(x)) for i, x in enumerate(st)) + '\n답: ' + H(p['ans']) + '\n[채점 기준]\n' + \
                     '\n'.join(['1단계 (40%): ' + H('; '.join(st[:c1])), '2단계 (40%): ' + H('; '.join(st[c1:c2]) or '식을 세워 계산하기'), '3단계 (20%): 답 ' + H(p['ans']) + ' 쓰기']) + '\n[핵심] ' + H(m.TIP)
                q = dict(t=t, q=H(p['q']) + ' (풀이 과정을 쓰고 답을 구하시오.) [서술형]', ex=ex)
            else:
                o = p['o']; vs = [val(x) for x in o]; right = o[0]
                if len(set(o)) != len(o) or len(o) < 5: bad.append((tag, '보기 수', len(set(o))))
                if ck is not None:
                    if vs[0] is None: bad.append((tag, '정답 값 못 읽음', right))
                    elif abs(vs[0] - ck) > 1e-5 * max(1, abs(ck)): bad.append((tag, '정답 불일치', right, M.nstr(ck, 10)))
                else: nock.append(tag)
                for w in p['wr']:
                    if w not in o[1:]: bad.append((tag, '오답이유 보기 없음', w))
                if all(v is not None for v in vs):
                    for i in range(len(o)):
                        for j in range(i):
                            if abs(vs[i] - vs[j]) < 1e-9: bad.append((tag, '같은 값 보기', o[i], o[j]))
                    must = [x for x in o[1:] if x in p['wr']]; rest = [x for x in o[1:] if x not in p['wr']]
                    V = dict(zip(o, vs)); best = None
                    import itertools
                    for cb in itertools.combinations(rest, 4 - len(must)):
                        ws = must + list(cb); rk = sum(V[x] < V[right] for x in ws) + 1
                        sc = (cnt[rk], sum(rest.index(x) for x in cb))
                        if best is None or sc < best[0]: best = (sc, ws)
                    new = sorted([right] + best[1], key=lambda x: V[x])
                else:
                    ws = o[1:5]; allk = all(re.fullmatch(r'[ㄱ-ㅎ](, [ㄱ-ㅎ])*', x) for x in o[:5])
                    if allk: new = sorted([right] + ws, key=lambda x: (len(x), x))
                    else:
                        tgt = min(range(1, 6), key=lambda k: (cnt[k], (zlib.crc32(p['q'].encode()) + k) % 5)); ws2 = ws[:]; new = ws2[:tgt - 1] + [right] + ws2[tgt - 1:]
                an = new.index(right) + 1; cnt[an] += 1
                ex = '[정답 %s] %s\n[풀이]\n' % (CIR[an - 1], H(right)) + '\n'.join('%d) %s' % (i + 1, H(x)) for i, x in enumerate(p['st']))
                wl = sorted((new.index(w), y) for w, y in p['wr'].items() if w in new)
                if wl: ex += '\n[오답 바로잡기]\n' + '\n'.join('%s %s → %s' % (CIR[i], H(new[i]), H(y)) for i, y in wl)
                ex += '\n[핵심] ' + H(m.TIP) + ('\n[함정 주의] ' + H(m.TRAP) if t != 'b' else '')
                q = dict(t=t, q=H(p['q']), o=[H(x) for x in new], a=an, ex=ex)
                q['_p'] = [uk, '★' * p['xs'] + ' ' + H(p['q'], 'p'), [H(x, 'p') for x in new], an - 1, '\n'.join(['[정답 %s] %s' % (CIR[an - 1], H(right, 'p')), '[풀이]'] + ['%d) %s' % (i + 1, H(x, 'p')) for i, x in enumerate(p['st'])] + ['[핵심] ' + H(m.TIP, 'p')])]
            if p['fig']:
                q['extra'] = tb(p['fig'](False)); sv = tb(p['fig'](True))
                if sv != q['extra']: q['ex'] += '\n<b>[해설 그림]</b>' + sv
            q['lv'] = dict(b='j', e='m', h='g')[t]; q['_h'] = p['xs']; Q.append(q)
        Q.sort(key=lambda q: ('beh'.index(q['t']), -q['_h']))
        nq = 0
        for i, q in enumerate(Q):
            q['q'] = '★' * q.pop('_h') + ' ' + q['q']; q['id'] = '%s_%s%d' % (uk, q['t'], i); q['u'] = uk
            pq = q.pop('_p', None)
            if pq and q['t'] != 'h' and nq < 20 and not q.get('extra'): SD['qs'].append(pq); nq += 1
            Dt.append(q)
        N = m.NOTE; pl = [H(re.sub(r'\{\{(.*?)\}\}', r'\1', l), 'p') for l in N['L']]
        SD['notes'].append([uk, un.split(' ', 1)[1], H(N['flow'], 'p'), pl, [H(N['kw'], 'p')]])
        SD['lyx'][uk] = ['📌 ' + un] + pl
        NF[uk] = [[k, tb(fn(True)), H(c)] for k, fn, c in m.NF]
        c = collections.Counter(q['t'] for q in Q); tot[uk] = (len(Q), dict(c), sum(1 for q in Q if q.get('extra')))
    js = 'window.TQD=window.TQD||{};TQD["%s"]=' % KEY + json.dumps({'units': units, 'D': Dt, 'math': True}, ensure_ascii=False) + ';'
    open('%s/tqd_%s.js' % (out, KEY), 'w').write(js.replace('</', '<\\/'))
    json.dump(SD, open('%s/sdx_%s.json' % (out, KEY), 'w'), ensure_ascii=False)
    open('%s/efig_%s.js' % (out, KEY), 'w').write(('window.EFIG=window.EFIG||{};Object.assign(EFIG,' + json.dumps(NF, ensure_ascii=False) + ');').replace('</', '<\\/'))
    print(KEY, len(Dt), '문제'); [print(' ', u, x) for u, x in tot.items()]
    print('정답분포', sorted(cnt.items())); print('수치 검산 안 한 문항', len(nock)); [print('   -', x) for x in nock]
    print('오류', len(bad)); [print('  !!', x) for x in bad]
    return bad

# ---------- 그림 ----------
def pl(s, rng, items, w=300, h=250, ax=True, eq=False, xt=(), yt=(), xl='x', yl='y', O=True):
    """좌표 그림. items:
    ('f',함수,x0,x1[,색]) 곡선  ('fd',…) 점선 곡선  ('p',x(t),y(t),t0,t1[,색]) 매개변수 곡선  ('s',P,Q[,색]) 선분  ('d',P,Q) 점선
    ('fill',[점…][,진하기]) 색칠  ('fb',f,g,a,b) 두 곡선 사이  ('c',중심,r) 원  ('arc',중심,r,각0,각1) 호(도)
    ('.',P) 점  ('o',P) 빈 점  ('t',P,글자[,anchor]) 글자  ('n',P,이름,dx,dy) 점 이름(픽셀)  ('ang',V,P,Q,글자[,반지름]) 각  ('ra',V,P,Q) 직각
    ('g',P) 축까지 점선  ('sol',item) 해설 그림에만"""
    xa, xb, ya, yb = rng; mL = 18; mB = 18
    kx = (w - 2 * mL) / (xb - xa); ky = (h - 2 * mB) / (yb - ya)
    if eq: kx = ky = min(kx, ky); w = int((xb - xa) * kx + 2 * mL); h = int((yb - ya) * ky + 2 * mB)
    if w < 220: mL += (220 - w) / 2; w = 220
    f = F(w, h, s); m = lambda p: (mL + (float(p[0]) - xa) * kx, h - mB - (float(p[1]) - ya) * ky)
    def line(pts, c=K, ww=2, dash=False):
        f.el.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"%s stroke-linejoin="round"/>' % (' '.join('%.1f,%.1f' % m(p) for p in pts), c, ww, ' stroke-dasharray="5 4"' if dash else ''))
    def curve(X, Y, a, b, c, dash=False):
        ps = []; N = 260
        for i in range(N + 1):
            t = a + (b - a) * i / N
            try: x, y = float(X(t)), float(Y(t))
            except Exception: x = y = None
            if y is None or not (ya - .02 * (yb - ya) <= y <= yb + .02 * (yb - ya)) or not (xa - .02 * (xb - xa) <= x <= xb + .02 * (xb - xa)):
                if len(ps) > 1: line(ps, c, 2, dash)
                ps = []; continue
            ps.append((x, y))
        if len(ps) > 1: line(ps, c, 2, dash)
    fl = [z for z in items if z[0] in ('fill', 'fb')]; ot = [z for z in items if z[0] not in ('fill', 'fb')]
    for z in fl:
        if z[0] == 'fill': f.poly([m(p) for p in z[1]], fill='#9e9e9e' if not s else '#f3b0b0', stroke='none', w=0, op=z[2] if len(z) > 2 else .4)
        else:
            _, a_, b_, x0, x1 = z; N = 80; xs = [x0 + (x1 - x0) * i / N for i in range(N + 1)]
            f.poly([m((x, a_(x))) for x in xs] + [m((x, b_(x) if b_ else 0)) for x in reversed(xs)], fill='#9e9e9e' if not s else '#f3b0b0', stroke='none', w=0, op=.4)
    if ax:
        f.L(m((xa, 0)), m((xb, 0)), w=1.2); f.L(m((0, ya)), m((0, yb)), w=1.2)
        p = m((xb, 0)); f.poly([(p[0] + 6, p[1]), (p[0] - 2, p[1] - 4), (p[0] - 2, p[1] + 4)], fill=K, w=0); f.T((p[0] + 2, p[1] + 13), xl, it=True, size=14)
        p = m((0, yb)); f.poly([(p[0], p[1] - 6), (p[0] - 4, p[1] + 2), (p[0] + 4, p[1] + 2)], fill=K, w=0); f.T((p[0] + 11, p[1] + 2), yl, it=True, size=14)
        if O: p = m((0, 0)); f.T((p[0] - 9, p[1] + 12), 'O', it=True, size=13)
    for x, t in xt: p = m((x, 0)); f.L((p[0], p[1] - 3), (p[0], p[1] + 3), w=1); f.T((p[0], p[1] + (17 if '/' in t else 13)), t, size=12)
    for y, t in yt: p = m((0, y)); f.L((p[0] - 3, p[1]), (p[0] + 3, p[1]), w=1); f.T((p[0] - 6, p[1]), t, size=12, anchor='end')
    def one(z):
        k = z[0]
        if k in 'tn' or k == 'ang': z = tuple(_cv(x, 'p') if isinstance(x, str) and n_ else x for n_, x in enumerate(z))
        if k == 'sol':
            if s: one(z[1])
        elif k in ('f', 'fd'): curve(lambda t: t, z[1], z[2], z[3], z[4] if len(z) > 4 else K, k == 'fd')
        elif k == 'p': curve(z[1], z[2], z[3], z[4], z[5] if len(z) > 5 else K)
        elif k == 's': line([z[1], z[2]], z[3] if len(z) > 3 else K, 1.6)
        elif k == 'd': line([z[1], z[2]], '#777', 1.1, True)
        elif k == 'c': f.circ(m(z[1]), round(z[2] * kx, 1), w=1.6)
        elif k == 'arc': curve(lambda t: z[1][0] + z[2] * math.cos(math.radians(t)), lambda t: z[1][1] + z[2] * math.sin(math.radians(t)), z[3], z[4], z[5] if len(z) > 5 else K)
        elif k == '.': f.dot(m(z[1]), r=2.8)
        elif k == 'o': q = m(z[1]); f.top.append('<circle cx="%.1f" cy="%.1f" r="3.2" fill="#fff" stroke="%s" stroke-width="1.4"/>' % (q[0], q[1], K))
        elif k == 't':
            q = m(z[1]); an = z[3] if len(z) > 3 else 'middle'; tw = len(z[2]) * 7
            if an == 'start' and q[0] + tw > w: q = (w - 2, q[1]); an = 'end'
            if an == 'end' and q[0] - tw < 0: q = (2, q[1]); an = 'start'
            f.T(q, z[2], size=13, anchor=an, it=(len(z[2]) <= 2 or z[2][:2] in ('y ', 'v ')) and z[2] < '가' and not z[2].isdigit(), c=R if (s and z[2][:1] == '=') else K)
        elif k == 'n': q = m(z[1]); f.T((q[0] + z[3], q[1] - z[4]), z[2], size=14, it=z[2] < '가')
        elif k == 'ang':
            V, P_, Q_ = m(z[1]), m(z[2]), m(z[3]); r = z[5] if len(z) > 5 else 20
            a0 = math.atan2(P_[1] - V[1], P_[0] - V[0]); a1 = math.atan2(Q_[1] - V[1], Q_[0] - V[0]); d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
            pts = ['%.1f,%.1f' % (V[0] + r * math.cos(a0 + d * i / 16), V[1] + r * math.sin(a0 + d * i / 16)) for i in range(17)]
            f.el.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.2"/>' % (' '.join(pts), K)); f.T((V[0] + (r + 10) * math.cos(a0 + d / 2), V[1] + (r + 10) * math.sin(a0 + d / 2)), z[4], size=13, it=True)
        elif k == 'ra': f.ra(m(z[1]), m(z[2]), m(z[3]), sz=8)
        elif k == 'g': line([z[1], (z[1][0], 0)], '#777', 1.1, True); line([z[1], (0, z[1][1])], '#777', 1.1, True)
        else: raise ValueError(k)
    for z in ot: one(z)
    return f.out()

def geo(s, rng, items, w=290, h=220): return pl(s, rng, items, w, h, ax=False, eq=True)

def seq(s, f, n=8, ymax=None, ymin=0, hline=None, lab='', w=300, h=200, yt=()):
    """수열을 좌표평면의 점으로 나타낸 그림"""
    ys = [f(i) for i in range(1, n + 1)]; ymax = ymax or max(ys) * 1.2
    it = [('.', (i, y)) for i, y in enumerate(ys, 1)] + [('d', (i, 0), (i, y)) for i, y in enumerate(ys, 1)]
    if hline is not None: it.append(('d', (0, hline), (n + .6, hline)))
    if lab: it.append(('t', (n + .5, ymax * .95), lab, 'end'))
    return pl(s, (-.6, n + .8, ymin, ymax), it, w, h, xt=[(i, str(i)) for i in range(1, n + 1)], yt=yt, xl='n', yl='')

def rects(s, f, a, b, n, side='r', rng=None, lab='', xt=(), w=300, h=230):
    """구분구적법 직사각형"""
    d = (b - a) / n; it = []
    for i in range(n):
        x = a + i * d; y = f(x + d) if side == 'r' else f(x)
        it.append(('fill', [(x, 0), (x + d, 0), (x + d, y), (x, y)], .35)); it += [('s', (x, 0), (x, y)), ('s', (x, y), (x + d, y)), ('s', (x + d, y), (x + d, 0))]
    ym = max(f(a), f(b)); rng = rng or (a - .12 * (b - a) if a else -.15 * b, b + .15 * (b - a), -.1 * ym, ym * 1.2)
    it.append(('f', f, max(rng[0], a - .1 * (b - a)), b + .1 * (b - a)))
    if lab: it.append(('t', (a + (b - a) * .45, ym * 1.08), lab, 'end'))
    return pl(s, rng, it, w, h, xt=xt)

def solid(s, f, g, a, b, t, shape='sq', lab='', xt=(), w=320, h=230, rng=None):
    """밑면이 f(x) ≤ y ≤ g(x) (a ≤ x ≤ b)이고 x축에 수직인 단면이 shape(sq 정사각형, tri 정삼각형, semi 반원)인 입체도형(비스듬히 본 그림)"""
    N = 60; xs = [a + (b - a) * i / N for i in range(N + 1)]
    H_ = {'sq': 1, 'tri': math.sqrt(3) / 2, 'semi': .5}[shape]
    gm = max(g(x) for x in xs); fm = min(f(x) for x in xs); hm = max((g(x) - f(x)) * H_ for x in xs)
    # 화면: X = x·k + y·.5·q, Y = -y·.45·q (안쪽) ; z 위로
    ky = 1.0; W = (b - a); top = hm + .45 * gm; low = min(0, .45 * fm); k = min((w - 70) / (W + .5 * (gm - min(0, fm))), (h - 50) / (top - low))
    h = int((top - low) * k + 62); ox = 30 - a * k - .5 * min(0, fm) * k; oy = h - 26 + low * k
    m = lambda x, y, z: (ox + x * k + y * .5 * k, oy - y * .45 * k - z * k)
    fg = F(w, h, s)
    poly = lambda pts, c=K, ww=1.6, dash=False: fg.el.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (' '.join('%.1f,%.1f' % p for p in pts), c, ww, ' stroke-dasharray="4 4"' if dash else ''))
    def sec_(x):
        y0, y1 = f(x), g(x); d = y1 - y0
        if shape == 'sq': return [m(x, y0, 0), m(x, y1, 0), m(x, y1, d), m(x, y0, d)]
        if shape == 'tri': return [m(x, y0, 0), m(x, y1, 0), m(x, (y0 + y1) / 2, d * H_)]
        return [m(x, y0, 0), m(x, y1, 0)] + [m(x, (y0 + y1) / 2 + d / 2 * math.cos(u * math.pi / 20), d / 2 * math.sin(u * math.pi / 20)) for u in range(1, 20)]
    fg.L(m(a - .12 * W, 0, 0), m(b + .16 * W, 0, 0), w=1.1); fg.T((m(b + .16 * W, 0, 0)[0] + 8, m(b, 0, 0)[1] + 4), 'x', it=True, size=14)
    if a <= 0: fg.T((m(0, 0, 0)[0] - 9, m(0, 0, 0)[1] + 11), 'O', it=True, size=13)
    poly([m(x, g(x), 0) for x in xs], dash=True); poly([m(x, f(x), 0) for x in xs])
    for x in (a, b):
        c = sec_(x)
        if g(x) - f(x) > 1e-6: poly(c + [c[0]])
    if shape == 'sq': poly([m(x, f(x), g(x) - f(x)) for x in xs]); poly([m(x, g(x), g(x) - f(x)) for x in xs])
    elif shape == 'tri': poly([m(x, (f(x) + g(x)) / 2, (g(x) - f(x)) * H_) for x in xs])
    else: poly([m(x, (f(x) + g(x)) / 2 - (g(x) - f(x)) / 2 * .55, (g(x) - f(x)) / 2 * .83) for x in xs])
    fg.poly(sec_(t), fill='#9e9e9e' if not s else '#f3b0b0', w=1.4, op=.55)
    for x, tx in xt: p = m(x, 0, 0); fg.L((p[0], p[1] - 3), (p[0], p[1] + 3), w=1); fg.T((p[0], p[1] + 14), tx, size=12)
    if lab: fg.T((w - 6, 14), lab, size=13, anchor='end', it=True)
    return fg.out()

def signtab(s, xs, rows):
    return table(s, [['x'] + xs] + [[n] + v for n, v in rows], cw=[62] + [42] * len(xs))
