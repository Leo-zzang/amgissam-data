"""가사 초안과 기출 문항별 대조표를 Word 파일로 만든다. 사용: python3 mk_docx.py 출력.docx"""
import sys
from docx import Document
from docx.shared import Cm
from build_ts1 import load, check, EXAM
from exam_q import SCHOOL, MOCK, ok
S = load(); assert not check(S)
Q = [(k, r) for k, v in SCHOOL.items() for r in v]; M = [(k, r) for k, v in MOCK.items() for r in v]
rows = lambda X: [r for _, r in X]
n, a, b = len(Q), ok(rows(Q), 3), ok(rows(Q)); mn, mb = len(M), ok(rows(M))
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
d.add_paragraph('2026년 12월 25일 고침')
d.add_paragraph(f'학교 기출 6개에서 통합사회1 범위 문제 {n}개를 하나씩 대조했습니다. 노래 가사만 외우면 {b}개({b*100//n}%)를 풀 수 있습니다. 처음 초안은 {a}개였고, 빠진 내용을 채워 {b-a}개가 늘었습니다. '
                f'남은 {n-b}개는 지도, 그래프, 계산 문제이거나 기초 상식이 필요한 문제라 홈피 문제로 연습해야 합니다.')
d.add_paragraph(f'전국 단위 문제 {mn}개도 따로 대조해 {mb}개를 풀 수 있다고 보았습니다. 고1 학력평가 2회분(2025년 10월, 2024년 9월), 경기도교육청 문항 자료집, 2028 수능 예시 문항입니다. 학력평가는 공개된 해설과 문제지를 요약으로 확인해 학교 기출보다 확실하지 않습니다.')
d.add_paragraph('풀 수 있는지는 Claude가 문제를 읽고 판단했습니다. 학생이 실제로 풀어 본 결과는 아닙니다.')
d.add_heading('시험별 결과', 2)
table(['시험', '범위 안 문제', '처음 초안', '고친 가사', '남은 문제'],
      [[k, len(v), ok(v, 3), ok(v), len(v) - ok(v)] for k, v in SCHOOL.items()] + [['학교 기출 합계', n, a, b, n - b]] + [[k, len(v), '세지 않음', ok(v), len(v) - ok(v)] for k, v in MOCK.items()])
d.add_heading('곡별로 들어 있는 내용', 2)
def cnt(X, s): return sum(s in r[2].split('·') for _, r in X)
def body(s): return ', '.join(e[1] for e in EXAM if e[3] == s) or {'18': '10~17번 곡 총정리'}[s]
table(['번호', '곡', '들어 있는 기출 내용', '학교 기출', '전국 단위'], [[s['no'], s['name'], body(s['no']), cnt(Q, s['no']) or '없음', cnt(M, s['no']) or '없음'] for s in S])
d.add_paragraph('숫자는 그 곡의 내용을 물은 문제 수입니다. 두 곡에 걸친 문제는 양쪽에 셌습니다.')
d.add_heading('노래만으로 안 풀리는 문제', 2)
table(['시험', '문항', '묻는 내용', '더 필요한 것'], [[k, r[0], r[1], r[5]] for k, r in Q + M if r[4] != 'O'])
d.add_heading('이번에 고친 가사', 2)
bullets(['01: 정보화와 사회 구조, 욕구와 양심에 바탕을 둔 윤리', '03: 실천적 지혜, 지적인 덕과 품성의 덕, 에피쿠로스의 절제. 후렴에 아리스토텔레스·벤담·밀·칸트 추가', '04: 인간의 존엄성과 민주주의, 부탄의 생태·문화 다양성',
         '05: 냉대 분포, 여름 낮 길이, 열대의 연교차, 알파카·감자·옥수수, 다윈과 싱가포르. 후렴에 농업 추가', '06: 알프스 목축, 라인강, 갯벌과 모래 해안, 태풍의 이동, 폭설. 후렴에 기상 재해와 지형 재해 추가',
         '07: 싱어는 공리주의자. 후렴에 칸트·싱어·슈바이처·레오폴드의 고려 범위 추가', '08: 멸종 위기 생물 협약, 미세 먼지, 쓰레기 섬. 후렴에 교토와 파리의 차이 추가',
         '15: 중간 지역, 개발 제한 구역, 안산, 주간 인구 지수. 후렴에 인구 공동화와 열섬 현상 추가', '16: 산업 사회와 정보 사회의 차이', '17: 기출이 통계 지도보다 조사 방법을 물어서 후렴을 실내 조사, 야외 조사, 조사 순서로 바꿈'])
d.add_heading('시험 범위', 2)
bullets(['01~09는 1회고사(Ⅰ~Ⅲ), 10~18은 2회고사(Ⅳ~Ⅴ)로 나눴습니다. 백영고 2025년 중간고사 범위와 같습니다.',
         '학교마다 다릅니다. 2025년 중간고사에 세화여고는 문화 변동과 지역 조사(12·17번 곡), 천안중앙고는 문화권(10·11번 곡)을 함께 냈습니다. 영상 제목에는 중간·기말을 쓰지 않는 편이 안전합니다.',
         '2026년 고1 학력평가는 6월이 13번 곡(문화 상대주의와 보편 윤리)까지, 9월부터는 통합사회1 전 범위입니다. 한입신문 기사 기준입니다.',
         '2022·2023년 기출은 예전 교육과정 시험이라 통합사회2로 옮겨 간 인권, 정의, 시장, 세계화 문제는 뺐습니다.'])
d.add_heading('못 구한 기출', 2)
table(['자료', '상태', '영향'], [
 ['새 교육과정(2025년 이후) 학교 1학기 기말고사', '가진 파일이 없고 검색으로도 찾지 못함', '10~18번 곡의 확인이 약함. 특히 13·14번은 학교 기출이 한 문제도 없어 학력평가와 자료집으로만 확인함'],
 ['2025년 6월·9월, 2026년 6월·9월·10월 고1 학력평가 통합사회', '이번 검색에서 파일을 찾지 못함', '최근 출제 경향을 더 확인해야 함'],
 ['2028 수능 예시 문항 전체', '받은 안내서에는 통합사회1만 묻는 문항이 2개뿐', '나머지 예시 문항은 확인하지 못함'],
 ['2025년 10월 학력평가 문제지', '해설만 구함', '6문항은 경기도 자료집의 거의 같은 문항으로 확인하고, 나머지 선택지는 보지 못함']])
d.add_heading('학교 기출 문항별 대조표', 2)
for k, v in SCHOOL.items():
    d.add_heading(f'{k} ({len(v)}개 중 {ok(v)}개)', 3)
    table(['문항', '묻는 내용', '곡', '결과'], [[r[0], r[1], r[2], '풀림' + (' (이번에 채움)' if r[3] != 'O' else '') if r[4] == 'O' else '연습 필요'] for r in v])
d.add_heading('전국 단위 문항별 대조표', 2)
for k, v in MOCK.items():
    d.add_heading(f'{k} ({len(v)}개 중 {ok(v)}개)', 3)
    table(['문항', '묻는 내용', '곡', '결과'], [[r[0], r[1], r[2], '풀림' if r[4] == 'O' else '연습 필요'] for r in v])
for x, y, h in ((0, 9, '1회고사 가사 (01~09)'), (9, 18, '2회고사 가사 (10~18)')):
    d.add_heading(h, 2)
    for s in S[x:y]:
        d.add_heading(f"{s['no']} {s['name']}", 3)
        for part in s['lyrics'].split('\n\n'):
            head, *ls = part.split('\n'); p = d.add_paragraph(); p.add_run(head).bold = True
            for l in ls: p.add_run().add_break(); p.add_run(l)
d.save(sys.argv[1])
