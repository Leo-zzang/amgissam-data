"""가사 초안과 기출 문항별 대조표를 Word 파일로 만든다. 사용: python3 mk_docx.py 출력.docx"""
import sys
from docx import Document
from docx.shared import Cm
from build_ts1 import load, check, EXAM
from exam_q import SCHOOL, MOCK, BOOK, ok
S = load(); assert not check(S)
Q = [(k, r) for k, v in SCHOOL.items() for r in v]; M = [(k, r) for k, v in MOCK.items() for r in v]
W = [(k, r) for k, v in BOOK.items() for r in v]; rows = lambda X: [r for _, r in X]
n, a, b = len(Q), ok(rows(Q), 3), ok(rows(Q)); mn, mb = len(M), ok(rows(M)); wn, wa, wb = len(W), ok(rows(W), 3), ok(rows(W))
d = Document()
def table(head, body):
    t = d.add_table(rows=1, cols=len(head)); t.style = 'Table Grid'
    for c, h in zip(t.rows[0].cells, head): c.paragraphs[0].add_run(h).bold = True
    for r in body:
        for c, v in zip(t.add_row().cells, r): c.text = str(v)
    m = [min(26, max(len(str(r[i])) for r in [head, *body]) + 2) for i in range(len(head))]
    t.autofit = False
    for i, col in enumerate(t.columns):
        col.width = Cm(15.5 * m[i] / sum(m))
        for c in col.cells: c.width = col.width
def bullets(xs):
    for x in xs: d.add_paragraph(x, style='List Bullet')
d.add_heading('고1 통합사회1 암기송 준비안', 1)
d.add_paragraph('2027년 1월 2일 고침')
d.add_paragraph(f'곡 수를 18곡에서 {len(S)}곡으로 늘렸습니다. 1회고사 13곡, 2회고사 13곡입니다. 내용이 몰려 있던 여덟 단원을 두 곡으로 나눠 새 자료의 내용을 넣었습니다.')
d.add_paragraph(f'학교 기출 8개에서 통합사회1 범위 문제 {n}개를 하나씩 대조했습니다. 노래 가사만 외우면 {b}개({b*100//n}%)를 풀 수 있습니다. 처음 대조했을 때는 {a}개였습니다.')
d.add_paragraph(f'완자 기출PICK 실전 대비 {wn}문제도 대조했습니다. 늘리기 전 18곡으로는 {wa}개, 지금 {len(S)}곡으로는 {wb}개({wb*100//wn}%)입니다. 이 파일에는 해답이 없어 직접 풀어 판단했습니다.')
d.add_paragraph('남은 문제는 대부분 지도, 그래프, 계산 문제입니다. 이런 문제는 홈피 문제로 연습해야 합니다.')
d.add_paragraph(f'전국 단위 문제 {mn}개도 따로 대조해 {mb}개를 풀 수 있다고 보았습니다. 고1 학력평가 2회분(2025년 10월, 2024년 9월), 경기도교육청 문항 자료집, 2028 수능 예시 문항입니다. 학력평가는 공개된 해설과 문제지를 요약으로 확인해 학교 기출보다 확실하지 않습니다.')
d.add_paragraph('풀 수 있는지는 Claude가 문제를 읽고 판단했습니다. 학생이 실제로 풀어 본 결과는 아닙니다.')
d.add_heading('시험별 결과', 2)
table(['시험', '범위 안 문제', '처음 대조', '지금 가사', '남은 문제'],
      [[k, len(v), ok(v, 3), ok(v), len(v) - ok(v)] for k, v in SCHOOL.items()] + [['학교 기출 합계', n, a, b, n - b]] + [[k, len(v), '세지 않음', ok(v), len(v) - ok(v)] for k, v in MOCK.items()] + [[k, len(v), ok(v, 3), ok(v), len(v) - ok(v)] for k, v in BOOK.items()])
d.add_heading('늘린 곡', 2)
table(['예전 곡', '지금 곡'], [['04 행복한 삶의 네 가지 조건', '04 살기 좋은 곳과 경제적 안정, 05 민주주의와 도덕적 실천'], ['05 세계의 기후와 생활', '06 열대와 건조, 07 온대·냉대·한대·고산'], ['06 지형과 자연재해', '08 지형, 09 자연재해와 안전권'], ['08 환경 문제와 국제 협약', '11 원인·피해·협약, 12 정부·기업·시민 단체·개인의 노력'], ['12 문화 변동과 전통문화', '16 변동 요인, 17 동화·병존·융합과 전통문화'], ['15 산업화와 도시화', '20 산업 구조와 생활, 21 도시 구조와 도시 문제'], ['16 교통·통신과 과학기술', '22 교통, 23 정보화'], ['17 지역 조사와 공간 변화', '24 지역 조사와 통계 지도, 25 도시와 촌락의 변화']])
d.add_heading('곡별로 들어 있는 내용', 2)
def cnt(X, s): return sum(s in r[2].split('·') for _, r in X)
def body(s): return ', '.join(e[1] for e in EXAM if e[3] == s) or {'26': '14~25번 곡 총정리'}[s]
table(['번호', '곡', '들어 있는 기출 내용', '학교 기출', '전국 단위', '기출PICK'], [[s['no'], s['name'], body(s['no']), cnt(Q, s['no']) or '없음', cnt(M, s['no']) or '없음', cnt(W, s['no']) or '없음'] for s in S])
d.add_paragraph('숫자는 그 곡의 내용을 물은 문제 수입니다. 두 곡에 걸친 문제는 양쪽에 셌습니다.')
d.add_heading('노래만으로 안 풀리는 문제', 2)
table(['시험', '문항', '묻는 내용', '더 필요한 것'], [[k, r[0], r[1], r[5]] for k, r in Q + M + W if r[4] != 'O'])
d.add_heading('이번에 고친 가사', 2)
bullets(['02: 근대의 자유와 평등, 만족할 줄 아는 삶, 배우고 익히는 기쁨', '04·05: 맹자의 항산과 항심, 객관적·주관적 조건, 복수 정당제와 의회 제도, 정치적 무관심', '06·07: 몽골 초원의 생활, 나시고렝과 말린 연어, 혼합 농업, 이글루',
         '08·09: 그랜드 캐니언, 히말라야, 뉴질랜드, 간헐천, 지진 해일의 특징, 재난 지원금과 환경권', '11·12: 온난화로 달라진 우리나라, 아랄해, 팜유, 미세 플라스틱, 에코 지능, 개인과 정부의 할 일 구분', '14: 산업에 따른 문화권, 중국 지역별 음식과 야크, 이슬람 국기의 달과 별',
         '16·17: 문익점과 한류, 재즈, 라이스버거, 산신각, 차이나타운과 이태원, 구분표 푸는 질문', '18·19: 국수주의, 물 귀한 곳의 인사 예절, 지원 비용을 둘러싼 불만, 히잡 금지 법', '20·21: 핵가족과 일인 가구, 시기별 비교, 상주인구, 교외화, 투수 블록',
         '22·23: 섬을 잇는 다리, 평형수 처리 장치, 검역, 쌍방향 소통, 인터넷 중독, 비밀번호와 사용 시간, 잊힐 권리', '24·25: 전통 시장 조사 예시, 상업적 농업과 겸업농가, 유휴 경작지, 성비 불균형, 지리적 표시제'])
d.add_heading('시험 범위', 2)
bullets(['01~13은 1회고사(Ⅰ~Ⅲ), 14~26은 2회고사(Ⅳ~Ⅴ)로 나눴습니다. 백영고 2025년 중간고사 범위와 같습니다.',
         '학교마다 다릅니다. 2025년 중간고사에 세화여고는 문화 변동과 지역 조사(16·17·24번 곡), 천안중앙고는 문화권(14·15번 곡)을 함께 냈습니다. 영상 제목에는 중간·기말을 쓰지 않는 편이 안전합니다.',
         '2026년 고1 학력평가는 6월이 18번 곡(문화 상대주의와 보편 윤리)까지, 9월부터는 통합사회1 전 범위입니다. 한입신문 기사 기준입니다.',
         '2022·2023년 기출과 송림고 시험은 예전 교육과정 시험이라 통합사회2로 옮겨 간 인권, 정의, 시장, 세계화 문제는 뺐습니다.'])
d.add_heading('못 구한 기출', 2)
table(['자료', '상태', '영향'], [
 ['새 교육과정(2025년 이후) 학교 1학기 기말고사', '가진 파일이 없고 검색으로도 찾지 못함', '14~26번 곡은 예전 교육과정 시험과 문제집으로 확인함. 18·19번은 이번에 받은 송림고 시험으로 처음 학교 기출을 대조함'],
 ['2025년 6월·9월, 2026년 6월·9월·10월 고1 학력평가 통합사회', '이번 검색에서 파일을 찾지 못함', '최근 출제 경향을 더 확인해야 함'],
 ['2028 수능 예시 문항 전체', '받은 안내서에는 통합사회1만 묻는 문항이 2개뿐', '나머지 예시 문항은 확인하지 못함'],
 ['2025년 10월 학력평가 문제지', '해설만 구함', '6문항은 경기도 자료집의 거의 같은 문항으로 확인하고, 나머지 선택지는 보지 못함']])
d.add_heading('학교 기출 문항별 대조표', 2)
for k, v in SCHOOL.items():
    d.add_heading(f'{k} ({len(v)}개 중 {ok(v)}개)', 3)
    table(['문항', '묻는 내용', '곡', '결과'], [[r[0], r[1], r[2], '풀림' + (' (나중에 채움)' if r[3] != 'O' else '') if r[4] == 'O' else '연습 필요'] for r in v])
d.add_heading('전국 단위와 문제집 문항별 대조표', 2)
for k, v in [*MOCK.items(), *BOOK.items()]:
    d.add_heading(f'{k} ({len(v)}개 중 {ok(v)}개)', 3)
    table(['문항', '묻는 내용', '곡', '결과'], [[r[0], r[1], r[2], '풀림' if r[4] == 'O' else '연습 필요'] for r in v])
for x, y, h in ((0, 13, '1회고사 가사 (01~13)'), (13, 26, '2회고사 가사 (14~26)')):
    d.add_heading(h, 2)
    for s in S[x:y]:
        d.add_heading(f"{s['no']} {s['name']}", 3)
        for part in s['lyrics'].split('\n\n'):
            head, *ls = part.split('\n'); p = d.add_paragraph(); p.add_run(head).bold = True
            for l in ls: p.add_run().add_break(); p.add_run(l)
d.save(sys.argv[1])
