"""빈출 ★용 핵심어 횟수: 자이스토리 내신 한국사2 e북(25adal) 글자(형님 PC에서 받은 xi_hs2_text.json, 저장소엔 안 올림)에서
단원 쪽 범위 안 요점 {{핵심어}} 등장 횟수를 센다 → hot_counts.json
사용: python3 mk_hot.py /tmp/xi/xi_hs2_text.json"""
import json, re, sys, os
B = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(sys.argv[1])); JK = json.load(open(B + '/jk_sdx.json'))
R = lambda *rs: [i for a, b in rs for i in range(a, b + 1)]
PAGES = {'j01': R((11, 12), (17, 19), (69, 70), (161, 162)), 'j02': R((13, 14), (17, 20), (69, 70), (161, 162)), 'j03': R((15, 16), (21, 24), (69, 70), (161, 162)),
         'j04': R((25, 34), (70, 71), (163, 164)), 'j05': R((35, 37), (42, 43), (46, 48), (59, 60), (63, 68), (71, 73), (165, 166), (169, 170)),
         'j06': R((37, 58), (61, 62), (64, 66), (71, 73), (165, 170)),
         'K06': R((75, 86), (123, 124), (171, 172)), 'K07': R((79, 80), (87, 96), (124, 125), (173, 174)), 'K08': R((97, 110), (125, 126), (175, 176)),
         'K09': R((111, 122), (126, 127), (177, 178)), 'K10': R((129, 144), (157, 159), (179, 182)), 'K11': R((145, 156), (159, 159), (183, 184))}
STOP = {'증가', '강화', '5년', '지지', '허가', '자문', '교원', '총독', '총독부', '반대', '신고', '폐지'}
nz = lambda t: re.sub(r'[\s·ㆍ?]', '', t)
out = {}
for u, pg in PAGES.items():
    txt = nz(' '.join(P[i - 1] for i in pg))
    kws = set(k for l in JK['LYX'][u] for k in re.findall(r'\{\{(.*?)\}\}', l))
    out[u] = {k: txt.count(nz(re.sub(r'\(.*?\)', '', k))) for k in kws if len(nz(re.sub(r'\(.*?\)', '', k))) >= 2 and k not in STOP}
    out[u] = {k: v for k, v in out[u].items() if v}
    print(u, len(kws), sorted(out[u].items(), key=lambda x: -x[1])[:8])
json.dump(out, open(B + '/hot_counts.json', 'w'), ensure_ascii=False, indent=0)
