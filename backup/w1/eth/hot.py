"""빈출 별: 760제(생활과 윤리) 본문에서 요점 핵심어({{...}})가 나온 횟수를 세어 hot_{키}.json 생성.
횟수 → '학교 수' 척도로 환산(÷4, 최대 12) → mk_eth lvl()이 ★1~5로 바꿈.  사용: python3 hot.py E E01 E02 E03"""
import sys, re, json, os, importlib.util
BASE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BASE)
KEY = sys.argv[1]; UN = sys.argv[2:]
BOOK = open(os.path.join(BASE, 'src', 'hy_ocr.txt')).read().split('\n')  # 1등급 만들기 현대사회와 윤리 (글자 인식본)
# 760제 줄 범위(생활과 윤리 단원) — 현대사회와 윤리 단원에 대응
RNG = {'E01': [(28, 945)], 'E02': [(945, 2880)], 'E03': [(945, 2880)],
       'F04': [(2880, 3798)], 'F05': [(2880, 3798)], 'F06': [(3798, 4498)], 'F07': [(4498, 6566)],
       'U08': [(6570, 7426)], 'U09': [(7426, 8167)], 'U10': [(8167, 9291)], 'U11': [(9297, 9900)], 'U12': [(9900, 11726)], 'U13': [(11726, 13327)],
       'V14': [(13339, 14019)], 'V15': [(14019, 14786)], 'V16': [(14786, 15985)], 'V17': [(15985, 16821)], 'V18': [(16821, 17769)], 'V19': [(17769, 19447)]}
B3 = open(os.path.join(BASE, 'src', 'hy3_text.txt')).read().split('\n')  # 3단원은 글자 그대로 받은 본문
B7 = open('/home/user/src/book.txt').read().split('\n') if os.path.exists('/home/user/src/book.txt') else []  # 760제(생활과 윤리) 보조
R7 = {'E01': [(646, 1178), (2017, 2176)], 'E02': [(1180, 2176)], 'E03': [(1180, 2176)],
      'F04': [(2177, 2696)], 'F05': [(2697, 3347)], 'F06': [(3348, 3970)], 'F07': [(7577, 8450)],
      'U08': [(6426, 6921)], 'U09': [(6922, 7576)], 'U10': [(6922, 7576)], 'U11': [(4297, 4789)], 'U12': [(4790, 5459)], 'U13': [(5460, 6119)],
      'V14': [(8789, 9443)], 'V15': [(9444, 10126)], 'V16': [(10127, 10789)], 'V17': [(11102, 11727)], 'V18': [(11102, 11727)], 'V19': [(11728, 12569)]}
R3 = {'U08': (1, 364), 'U09': (364, 687), 'U10': (687, 1309)}
B12 = open(os.path.join(BASE, 'src', 'hy12_text.txt')).read().split('\n') if os.path.exists(os.path.join(BASE, 'src', 'hy12_text.txt')) else []  # 1등급 만들기 1·2단원 글자본
R12 = {'E01': (7, 479), 'E02': (479, 1373), 'E03': (479, 1373), 'F04': (1377, 1910), 'F05': (1377, 1910), 'F06': (1910, 2288), 'F07': (2288, 3211)}
EX12 = open(os.path.join(BASE, 'src', 'exams12.txt')).read() if os.path.exists(os.path.join(BASE, 'src', 'exams12.txt')) else ''  # 학교 중간·모의고사(Ⅰ·Ⅱ)


def src_of(u):
    t = '\n'.join('\n'.join(BOOK[a - 1:b]) for a, b in RNG.get(u, [(1, len(BOOK))]))
    t += '\n'.join('\n'.join(B7[a - 1:b]) for a, b in R7.get(u, []))
    if u in R3: t += '\n'.join(B3[R3[u][0] - 1:R3[u][1]])
    if u in ('U08', 'U09', 'U10') and os.path.exists(os.path.join(BASE, 'src', 'school_mid.txt')): t += open(os.path.join(BASE, 'src', 'school_mid.txt')).read()
    if u in R12: t += '\n'.join(B12[R12[u][0] - 1:R12[u][1]]) + '\n' + EX12
    return re.sub(r'\s', '', t)
kw = {}; raw = {}
for u in UN:
    sp = importlib.util.spec_from_file_location(u, f'{BASE}/{u}.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    for l in m.NOTE:
        for t in re.findall(r'\{\{(.*?)\}\}', l):
            t0 = re.sub(r'\(.*?\)|\s', '', t)
            if len(t0) < 3 and t0 not in ('인', '효', '덕', '공', '무위', '해탈', '연기', '자비'): continue
            c = src_of(u).count(t0)
            raw.setdefault(u, {})[t] = c
for u, d in raw.items():  # 단원 안 최다 핵심어 = 9(★5), 나머지는 비례
    mx = max(d.values() or [1]) or 1
    for t, c in d.items():
        if c: kw[t] = max(kw.get(t, 0), max(1, round(9.4 * c / mx)))
json.dump({'kw': kw, 'src': '1등급 만들기 현대사회와 윤리·학교 기출·모의고사 출제 빈도'}, open(f'{BASE}/hot_{KEY}.json', 'w'), ensure_ascii=False, indent=0)
print(sorted(kw.items(), key=lambda x: -x[1]))
