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

## 일하는 방식 (2026-12-10 형님 지시, 기본값)
- 형님 확인·로그인을 기다리느라 멈추지 않는다. 기다리는 동안 할 수 있는 다음 작업을 계속 진행하고, 형님이 답하면 그때 이어서 한다.

## 숏츠 v4 레이아웃 (2026-12-10 형님 확정)
- render_w1v4.html: 제목 한 줄(번호 없이) 검색창 아래, 그 아래 "www.amgissam.com 예상기출 및 심화문제"(40px), 카드 더 투명, 가사는 아래 480px 위·오른쪽 170px 안쪽, 핑크 배너·진행 막대 없음. 틱톡·인스타 릴스 UI와 안 겹침.
- 재출력: backup/w1/ts2v4/(rend.js, asm.sh, cfg*.json, 세로 그림 매칭 map.json). 영상 upload/shorts_v4/, 프로젝트 폴더 videos/ts2v4/. 인스타 표지 upload/shorts_v4/covers/.
- 틱톡 예약(12-10): 09·10·14·15·16 → 12/11~12/15 매일 14:00, 캡션 한 줄 "🎵 (주제) · 1분 암기송 #고1통합사회 #암기송 #시험공부", 링크 없음. 틱톡 예약은 스튜디오 '예약' + 저장 허용 팝업.
- 인스타(2026-12-10 완료): 메타 비즈니스 스위트로 릴스 5개 예약. 09→12/11, 10→12/12, 14→12/13, 15→12/14, 16→12/15 모두 오후 2:00. 캡션 backup/w1/ts2/ig_captions_0916.json(커밋 444146d), 표지 covers/ 업로드. 주의: 플래너 '주' 보기는 일요일(13일)을 늦게 보여줌 → '월' 보기로 확인. 13일 중복 예약 1개는 형님 확인 후 삭제함(12-10), 하루 1개씩 정상. 12-09에 올린 예전 릴스·틱톡은 그대로 둔다(형님 12-10). 앞으로 만드는 숏츠는 모두 v4 레이아웃.
- 매일 업로드 예약 (형님 12-11 "매일 1개씩"): 12/16 오후 2시 한국사1 01 숏츠(hs1_01_shorts.mp4, 표지 cover_hs1_01.jpg) 틱톡·인스타 예약 완료. 12/17 오후 2시 한국사1 02(삼국의 성장과 남북국) 틱톡·인스타 예약 완료(12-14). 12/18·19 오후 2시 한국사1 03(고려의 체제 정비)·04(고려의 정치 변동) 틱톡·인스타 예약 완료(12-16, 표지는 2초 프레임). 다음 빈 날짜 12/20부터. 새 숏츠가 나오면 v4 검수 후 이어서 하루 1개씩.
