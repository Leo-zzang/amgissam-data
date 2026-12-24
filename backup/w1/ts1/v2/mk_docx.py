"""가사 초안·곡 목록·기출 대조표를 Word 파일로 만든다. 사용: python3 mk_docx.py 출력.docx"""
import sys
from docx import Document
from build_ts1 import load, check, EXAM
S = load(); assert not check(S)
d = Document()
def table(head, rows):
    t = d.add_table(rows=1, cols=len(head)); t.style = 'Table Grid'
    for c, h in zip(t.rows[0].cells, head): c.paragraphs[0].add_run(h).bold = True
    for r in rows:
        for c, v in zip(t.add_row().cells, r): c.text = v
def bullets(xs):
    for x in xs: d.add_paragraph(x, style='List Bullet')
d.add_heading('고1 통합사회1 암기송 준비안', 1)
d.add_paragraph('2026년 12월 24일')
d.add_paragraph('통합사회1 전 범위를 18곡으로 나눴습니다. 1회고사가 9곡, 2회고사가 9곡이고 각각 마지막 곡은 총정리 문답송입니다. '
                f'학교 기출 6개에 나온 개념 {len(EXAM)}개 항목을 모두 가사에 넣었고, 기출에 없는 부분은 홈피 핵심요점정리로 채웠습니다.')
d.add_heading('곡 목록', 2)
def cnt(n): return str(sum(1 for e in EXAM if e[3] == n)) if any(e[3] == n for e in EXAM) else '없음'
table(['번호', '곡', '단원', '기출 개념 항목', '스타일 참고곡'], [[s['no'], s['name'], s['unit'], cnt(s['no']), s['ref']] for s in S])
bullets(['01~09는 1회고사(Ⅰ~Ⅲ), 10~18은 2회고사(Ⅳ~Ⅴ) 범위입니다.',
         '학교마다 범위가 다릅니다. 2025년 중간고사에서 세화여고는 문화 변동(12번 곡), 천안중앙고는 문화권(10·11번 곡)까지 냈습니다.',
         '13·14번 곡(문화 이해 태도, 다문화 사회)은 가진 기출에 문제가 없어 핵심요점정리만으로 썼습니다. 09번은 인구 지표 계산, 18번은 앞 곡들의 총정리입니다.',
         '곡마다 한글 520~650자로, 한국사1 첫 가사(평균 약 480자)보다 20% 남짓 많습니다. 길이는 3분 45초로 맞출 계획입니다.'])
d.add_heading('기출 대조표', 2)
d.add_paragraph('2025 백영고·세화여고·천안중앙고 중간, 2022 경기여고 중간, 2023 창덕여고 기말, 2022 가락고 기말 기준입니다. 통합사회2로 옮겨 간 인권·정의·시장·세계화 문제는 뺐습니다.')
table(['단원', '기출에 나온 개념', '출제 학교', '곡'], [[u, c, '·'.join(b), n] for u, c, b, n, _ in EXAM])
d.add_paragraph('지도에서 위치 찾기, 기후 그래프 읽기, 위도와 시차 비교, 계절별 생활 모습, 부양비 응용 계산은 노래만으로는 부족합니다. 이런 문제는 홈피 문제로 연습해야 합니다.')
for a, b, h in ((0, 9, '1회고사 가사 (01~09)'), (9, 18, '2회고사 가사 (10~18)')):
    d.add_heading(h, 2)
    for s in S[a:b]:
        d.add_heading(f"{s['no']} {s['name']}", 3)
        for part in s['lyrics'].split('\n\n'):
            head, *ls = part.split('\n'); p = d.add_paragraph(); p.add_run(head).bold = True
            for l in ls: p.add_run().add_break(); p.add_run(l)
d.save(sys.argv[1])
