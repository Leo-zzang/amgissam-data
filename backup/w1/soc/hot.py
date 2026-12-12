"""빈출 별: 자이스토리 사회와 문화 e북 본문(단원 쪽 범위)에서 요점 핵심어({{...}}) 등장 횟수(hot_counts.json, 브라우저에서 셈) → hot_{키}.json
단원 최다 = 9(★5), 나머지는 제곱근 비례.  사용: python3 hot.py Y1 Y01 ... Y07"""
import sys, re, json, os, importlib.util, math
B = os.path.dirname(os.path.abspath(__file__)); KEY = sys.argv[1]; UN = sys.argv[2:]
C = json.load(open(f'{B}/hot_counts.json')); kw = {}; ku = {}
STOP = set('의미 활용 보험 개인 대중 상대적 기준 전제 변화 이름 역할 학습 반복 매체 유지 동화 일탈 갈등 생산 위계 해소 합의 성과 경제적 정치적 완화 전액 선별 큼 상징 확률 중복 차단 분리 발명 발견 다양성 획일화 제거 수동적 능동적 자발적 상대성 비판적 명확 모호 조세 표본 의미 인터넷 대중 미디어 빈곤 사회현상 다원화 사회 변동 사회화 효율성 기능론 갈등론 재생산 관료제'.split()) | {'사회 변동'}
for u in UN:
    sp = importlib.util.spec_from_file_location(u, f'{B}/{u}.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    ks = []
    for l in m.NOTE:
        for t in re.findall(r'\{\{(.*?)\}\}', l):
            if t not in ks: ks.append(t)
    cs = C[u]; assert len(cs) == len(ks), (u, len(cs), len(ks))
    nz = lambda x: re.sub(r'[\s·ㆍ]', '', re.sub(r'<[^>]+>', '', x))
    QT = [nz(q['q'] + ' ' + re.sub(r'<svg.*?</svg>', '', q.get('box') or '') + ' ' + ' '.join(q.get('o', [])[:1])) for q in m.Q]
    ubi = lambda t: sum(nz(t) in x for x in QT) / max(1, len(QT))  # 거의 모든 문제에 나오는 단원 제목어는 별을 낮춤
    mx = max([c for t, c in zip(ks, cs) if t not in STOP] or [1]) or 1
    for t, c in zip(ks, cs):
        if t in STOP: continue
        if c and ubi(t) > 0.3: c = c * 0.3
        if c: ku.setdefault(u, {})[t] = max(1, round(9.4 * (c / mx) ** 0.75))
        if c: kw[t] = max(kw.get(t, 0), max(1, round(9.4 * (c / mx) ** 0.75)))
json.dump({'kw': kw, 'ku': ku, 'src': '자이스토리 사회와 문화 본문·기출 출제 빈도'}, open(f'{B}/hot_{KEY}.json', 'w'), ensure_ascii=False, indent=0)
print(KEY, len(kw), sorted(kw.items(), key=lambda x: -x[1])[:12])
