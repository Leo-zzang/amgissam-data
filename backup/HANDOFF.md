# 암기쌤 작업 인수인계 (2026-12-07)

새 대화에서는 이 저장소를 받아(`git clone https://github.com/Leo-zzang/amgissam-data`) `backup/w1/`을 작업 폴더로 복원해서 쓴다. 규칙은 '암기쌤' 스킬(amgissam-roadmap, amgissam-history-song-video)을 따른다.

## 바로 할 일
1. **티스토리 반영**(형님 로그인 필요): 편집 탭(amgissam.tistory.com/manage/design/skin/edit#/source/html)에서 `backup/w1/tskin/apply_pending.js` 실행 → 결과 카운트 확인 → `monaco.editor.getModels()[0].setValue(window.__ok)` → alert/confirm 덮어쓰고 '적용' 클릭 → 실제 사이트 확인.
   - 반영 내용: 중2 역사② 한국사 H08~H17(400문제, 암기송 08~17), 고1 T01~T07·o01~o08·j01~j06, 요점정리 줄 정렬·▶ 소제목·W/H 라벨, sdx8/plus 해시 갱신.
2. **Suno 곡 생성**: 통합사회2 09·10·14·15·16·17·18·19 (가사 `backup/w1/ts2/suno_s*.md`). 형님 OK 받음. Suno 보관함엔 11~13만 있음. Ctrl+A 금지. 곡마다 두 버전 → 길이·가사 정확도 비교표 → 형님 좋아요.
3. **그림**: 09·10·14·15·16 Midjourney 완료(작업 ID `backup/w1/ts2/jobs_t*.txt`, 다운로드 `getmj2.sh`). 선택: `picks_t1416.json`, `picks_t0910R.json`, 고르기 페이지 https://claude.ai/artifact/DFAwStT3LuoaF6SxNmJBWB. 17·18·19 그림 아직(4분 간격, 금지어 검사).
4. 영상: render_w1.html/render_w1v3.html, recv_ts4.py, asm_v.py, rend_cred.py(크레딧), 연대표 자막 포함. 업로드 기록 `night_1130.md`.

## 데이터 구조
- 문제 원본: `backup/w1/hist/{키}??.py` → `python3 mk_hist.py {과목키} 단원...` → tqd_{키}.js + sdx_{키}.json → 저장소 루트에 커밋, sdx8.js에 SDX·LYX 병합.
- 홈페이지 로그: `backup/w1/tskin/README_data.md`.
- 저장소 루트 파일은 jsDelivr `@커밋해시`로 서비스.

## 2026-12-24 고1 통합사회1 암기송 준비 (브랜치 claude/project-thread-oe8lf7)
- 형님 지시: "그다움 고1 통합사회1 만들준비 해야지", "내용을 기출문제위주로 꼼꼼히 넣어줘". 순서는 한국사1 암기송 다음.
- 18곡 가사 초안: `backup/w1/ts1/v2/` (lyrics_a.txt 01~09 = 1회고사 Ⅰ~Ⅲ, lyrics_b.txt 10~18 = 2회고사 Ⅳ~Ⅴ, 09·18은 문답송). `python3 build_ts1.py` → 기출 개념 56항목 대조·형식 검사 + suno_ts1.json·lyrics_ts1.md. `python3 mk_docx.py 출력.docx` → 검토용 문서.
- 옛 초안 `backup/w1/ts1/suno_t01~03.md`(12-07 이전)는 01번 한 곡으로 합쳐 대신함.
- 검토 문서: https://claude.ai/artifact/E6361KwDqF8if1rGd9xSkq
- **제작 순서 (2026-12-25 형님 지시, 저장)**: "앞으로는 영상 먼저 만들고 영상에 알맞게 노래를 만들도록". 예전의 노래 → 이미지 순서를 대신한다.
- **암기송 기출 먼저 대조 (2026-12-25 형님 "오키", 저장)**: 어떤 암기송이든 만들기 전에 기출을 문항별로 맞춰 보고, 노래만으로 풀리는 문제 수를 센 뒤 빈틈을 채운다. 자주 나온 내용은 후렴에 넣는다.
- 통합사회1 문항별 대조 결과(`exam_q.py`): 학교 기출 6개 128문제 중 처음 105 → 고친 가사 116. 전국 단위 33문제 중 27(학평 25년 10월·24년 9월은 요약 확인, 경기도교육청 자료집, 2028 예시 문항). Claude의 판단이며 학생이 푼 결과가 아님. 남은 문제는 지도·그래프·부양비 계산이라 홈피 문제로 연습.
- 못 구한 기출: 새 교육과정 1학기 기말(13·14번 곡은 학교 기출 0), 25년 6·9월과 26년 6·9·10월 학평, 2028 예시 문항 전체(안내서에는 통합사회1 단독 2문항만). files-scs.pstatic.net은 형님이 허용함.
- 다음: 형님 가사 검토 → 가사 장면대로 영상 먼저 → 영상 길이·흐름에 맞춰 Suno 곡. 아직 영상·Suno·Midjourney는 시작하지 않음.
