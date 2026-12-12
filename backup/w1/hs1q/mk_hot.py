"""빈출 ★용 핵심어 횟수: 자이스토리 내신 한국사1 e북(25adak) 글자(형님 PC에서 받은 xi_hs1_text.json, 저장소엔 안 올림)에서
단원 쪽 범위 안 요점 {{핵심어}} 등장 횟수를 센다 → hot_counts.json
사용: python3 mk_hot.py /tmp/xi1/xi_hs1_text.json"""
import json, re, sys, os
B = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(sys.argv[1])); JK = json.load(open(B + '/ab_sdx.json'))
R = lambda *rs: [i for a, b in rs for i in range(a, b + 1)]
Z = lambda a, b: [i + 1 for i in range(a, b + 1)]   # e북 쪽 순번(0부터) → 1부터
PAGES = {'A01': Z(10, 23), 'A02': Z(24, 33), 'A03': Z(34, 47), 'A04': Z(48, 57), 'A05': Z(64, 73), 'A06': Z(74, 85),
         'A07': Z(118, 135), 'A08': Z(86, 97), 'A09': Z(98, 111), 'B10': Z(136, 149), 'B11': Z(150, 163), 'B12': Z(164, 175)}
STOP = {'증가', '강화', '폐지', '왕권', '귀족', '양반'}
nz = lambda t: re.sub(r'[\s·ㆍ?]', '', t)
out = {}
for u, pg in PAGES.items():
    txt = nz(' '.join(P[i - 1] for i in pg))
    kws = set(k for l in JK['LYX'][u] for k in re.findall(r'\{\{(.*?)\}\}', l))
    out[u] = {k: txt.count(nz(re.sub(r'\(.*?\)', '', k))) for k in kws if len(nz(re.sub(r'\(.*?\)', '', k))) >= 2 and k not in STOP}
    out[u] = {k: v for k, v in out[u].items() if v}
    print(u, len(kws), sorted(out[u].items(), key=lambda x: -x[1])[:8])
json.dump(out, open(B + '/hot_counts.json', 'w'), ensure_ascii=False, indent=0)
