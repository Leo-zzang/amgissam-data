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

## 틱톡 업로드 규칙 (2026-12-16 형님 확정)
- 원인 조사: 영상 33개 모두 공개·계정 공개·경고 없음인데 전 영상 조회수 0(지난 7일 계정 전체 11회). 새 계정 + 웹에서 몇 분 사이 5개씩 몰아 올리기 → 추천 미노출로 추정.
- **하루 1개만** 올리기(예약도 하루 1개, 오후 2시). 몰아 올리기·한꺼번에 예약 금지.
- **'AI 생성 콘텐츠' 표시 항상 켜기**: 웹 업로드 화면 설정에서 켠다. 웹 스튜디오의 '편집'에는 이 옵션이 없고, 예약된 게시물은 편집 자체가 안 됨 → 올릴 때 꼭 켤 것. 이미 올린 영상은 폰 앱에서 형님이 처리.
- 가능하면 폰 앱으로 업로드(형님). 계정 체크는 앱에서만 보임: 프로필 → ☰ → TikTok Studio → 계정 체크.
- 12/17·18·19 14:00 예약분(한국사1 02~04)은 이미 하루 1개라 그대로 둠(AI 표시 없음).
