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

## 2026-12-07 문제 난이도 상향 (스레드: 문제 난이도 학교 시험 수준으로 높이기)
- 진단(전 과목 2,926문항): 정답이 가장 긴 보기 43~52%(T는 50~79%), 엉뚱·극단 오답, ㄱㄴㄷ·부정형 부족, 해설 짧음.
- 새 기준·자동 검사기 `backup/w1/hist/lint_q.py` (정답 최장 ≤25%, 극단 오답 0, 예상기출 ㄱㄴㄷ≥6·부정형≥5·자료≥16, 심화 자료≥8, 바로잡기 12자 이상).
- T01 40문항 전면 개편 완료(lint 0건) → tqd_T.js 재빌드. T02~T07 차례로 개편 예정. 스킨 반영은 jsDelivr 해시 교체 필요(티스토리 로그인).
- 12-07 T01~T07 280문항 개편 완료(lint_q.py 7단원 0건, 정답 분포 고름). tqd_T.js·sdx8.js(SDX.T.qs) 재빌드 → 커밋 7044e04. plus_block PM T 해시 갱신 → 1aca545.
- apply_pending.js의 sdx8·plus·tqd_T 해시를 위 커밋으로 바꿔 둠 → 형님 로그인 후 apply_pending 한 번 실행하면 T 새 문제까지 반영. (작업 브랜치 claude/project-thread-vaa3fr, main 병합은 PR로)
- 다음: 같은 기준으로 o1(통합사회2 1회)·j(한국사)·H·W 순서로 개편, 검사기로 먼저 측정.
- 12-07 13:00 주의: 실제 스킨은 이미 sdx8 @24bb990, plus @ee98659(다른 스레드 최신)로 올라가 있음. apply_pending의 sdx8·plus 해시를 이 값으로 맞춰 되돌림 방지. T 반영은 스킨 TQ 맵의 tqd_T 해시만 7044e04로 바꾸면 됨(plus_block PM의 T는 오늘의 10문제용, 다음 plus 갱신 때 함께).
- 12-07 14:50 형님 허락으로 스킨 TQ 맵 tqd_T 해시 763be59→7044e04 한 줄만 교체·적용(되돌리려면 다시 763be59로). 실제 사이트 휴대폰 폭(400px)에서 예상기출 새 문항 표시 확인. localStorage 용량 초과로 스킨 백업은 못 함.
