"""빈출 별: 760제(생활과 윤리) 본문에서 요점 핵심어({{...}})가 나온 횟수를 세어 hot_{키}.json 생성.
횟수 → '학교 수' 척도로 환산(÷4, 최대 12) → mk_eth lvl()이 ★1~5로 바꿈.  사용: python3 hot.py E E01 E02 E03"""
import sys, re, json, os, importlib.util
BASE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BASE)
KEY = sys.argv[1]; UN = sys.argv[2:]
BOOK = open('/home/user/src/book.txt').read().split('\n')
# 760제 줄 범위(생활과 윤리 단원) — 현대사회와 윤리 단원에 대응
RNG = {'E01': [(646, 1178), (2017, 2176)], 'E02': [(1180, 2176)], 'E03': [(1180, 2176)],
       'F04': [(2177, 2696), (3971, 4296)], 'F05': [(2697, 3347), (3971, 4296)], 'F06': [(3348, 3970), (3971, 4296)], 'F07': [(7577, 8450), (8451, 8788)],
       'U08': [(6426, 6921), (8451, 8788)], 'U09': [(6922, 7576), (8451, 8788)], 'U10': [(6922, 7576), (8451, 8788)],
       'U11': [(4297, 4789), (6120, 6425)], 'U12': [(5460, 6119), (6120, 6425)], 'U13': [(4790, 5459), (6120, 6425)],
       'V14': [(8789, 9443), (10790, 11101)], 'V15': [(9444, 10126), (10790, 11101)], 'V16': [(10127, 10789), (10790, 11101)],
       'V17': [(11102, 11727), (12570, 12758)], 'V18': [(11102, 11727), (12570, 12758)], 'V19': [(11728, 12569), (12570, 12758)]}
def src_of(u):
    return re.sub(r'\s', '', '\n'.join('\n'.join(BOOK[a - 1:b]) for a, b in RNG.get(u, [(1, len(BOOK))])))
kw = {}; raw = {}
for u in UN:
    sp = importlib.util.spec_from_file_location(u, f'{BASE}/{u}.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    for l in m.NOTE:
        for t in re.findall(r'\{\{(.*?)\}\}', l):
            t0 = re.sub(r'\(.*?\)|\s', '', t)
            if len(t0) < 3 and t0 not in ('인', '예', '효', '덕', '공', '무위', '해탈', '연기', '자비'): continue
            c = src_of(u).count(t0)
            raw.setdefault(u, {})[t] = c
for u, d in raw.items():  # 단원 안 최다 핵심어 = 9(★5), 나머지는 비례
    mx = max(d.values() or [1]) or 1
    for t, c in d.items():
        if c: kw[t] = max(kw.get(t, 0), max(1, round(9.4 * c / mx)))
json.dump({'kw': kw, 'src': '1등급 만들기 760제 출제 빈도'}, open(f'{BASE}/hot_{KEY}.json', 'w'), ensure_ascii=False, indent=0)
print(sorted(kw.items(), key=lambda x: -x[1]))
