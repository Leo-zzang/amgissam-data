# 암기쌤 작업 인수인계 (2026-12-07)

새 대화에서는 이 저장소를 받아(`git clone https://github.com/Leo-zzang/amgissam-data`) `backup/w1/`을 작업 폴더로 복원해서 쓴다. 규칙은 '암기쌤' 스킬(amgissam-roadmap, amgissam-history-song-video)을 따른다.

## 바로 할 일
1. **티스토리 반영**(형님 로그인 필요): 편집 탭(amgissam.tistory.com/manage/design/skin/edit#/source/html)에서 `backup/w1/tskin/apply_pending.js` 실행 → 결과 카운트 확인 → `monaco.editor.getModels()[0].setValue(window.__ok)` → alert/confirm 덮어쓰고 '적용' 클릭 → 실제 사이트 확인.
   - 반영 내용: 중2 역사② 한국사 H08~H17(400문제, 암기송 08~17), 고1 T01~T07·o01~o08·j01~j06, 요점정리 줄 정렬·▶ 소제목·W/H 라벨, sdx8/plus 해시 갱신.
2. **Suno 곡 생성**: 통합사회2 09·10·14·15·16·17·18·19 (가사 `backup/w1/ts2/suno_s*.md`). 형님 OK 받음. Suno 보관함엔 11~13만 있음. Ctrl+A 금지. 곡마다 두 버전 → 길이·가사 정확도 비교표 → 형님 좋아요.
3. **그림**: 09·10·14·15·16 Midjourney 완료(작업 ID `backup/w1/ts2/jobs_t*.txt`, 다운로드 `getmj2.sh`). 선택: `picks_t1416.json`, `picks_t0910R.json`, 고르기 페이지 https://claude.ai/artifact/DFAwStT3LuoaF6SxNmJBWB. 17·18·19 그림 아직(4분 간격, 금지어 검사).
4. 영상: render_w1.html/render_w1v3.html, recv_ts4.py, asm_v.py, rend_cred.py(크레딧), 연대표 자막 포함. 업로드 기록 `night_1130.md`.

## PC 상태 (2026-12-07 형님)
- 형님 PC 절전 모드는 항상 꺼져 있다. 묻지 않는다.
- 퇴근 전 점검: 로그인만 보지 말고 실제 업로드 경로를 한 단계까지 시험한다(PC 컴퓨터 사용 기능 켜짐, 파일 선택 창 열림, 다운로드 폴더 파일 선택). 대용량 영상은 이 경로가 있어야 올릴 수 있다.
- 크롬 로그인: Midjourney, 유튜브 스튜디오, 인스타(amgi_ssam), 틱톡 스튜디오, 티스토리 관리, Suno (12-07 확인).

## 숏츠 규칙 (2026-12-07 형님, 기본값)
- 숏츠는 반드시 휴대폰 세로 전용 그림(MJ 편집기 9:16·배율 약 48%로 늘린 그림)으로 만든다. 흐린 배경+가로 그림(render_w1v2)은 업로드용으로 쓰지 않는다.
- 곡을 만들 때 숏츠 구간 장면의 세로 그림도 같이 계획한다(곡당 7~10장). 고르기 페이지 → 형님 선택 → render_w1v3.html + recv_ts4.py + asm_v.py.
- 통합사회2 09·10·14·15·16 세로 그림 43장: 12-08 자정 이후 한 장씩 진행.

## 업로드 전 크레딧·NG 검사 (2026-12-07 형님, 기본값)
- 엔딩 크레딧 자막(오늘의 출연진·오늘의 교훈)과 NG 장면 그림·캡션은 업로드 전에 형님께 보여 드리고 검사받는다. 통과한 내용만 저장(ts2/ng_captions.json, rend_cred.py CAST)하고 올린다.

## Midjourney 자동 입력 정지 (2026-12-07 23:21)
- MJ 약관은 자동 입력 자체를 금지(속도 무관). 형님이 방식을 정할 때까지 자동 입력 금지. localStorage amgi_t17_stop 설정, 큐 위치 i=30(18-08 제출까지). 남은 것: 18 나머지, 19, 숏츠 세로 그림 43장(ts2/vert_q0916.json).
- **확정(형님): Midjourney 입력은 형님이 직접 한다.** 저는 프롬프트를 곡·장면 순서대로 정리한 복사 페이지만 만든다(현재 https://claude.ai/artifact/1zLzxVmCDiESQo3y74VVVf : 세로 43·18 나머지 14·19 22). 그림 받기, 고르기 페이지, 영상은 제가 계속 한다. 스크립트·자동 입력은 쓰지 않는다.

## 12-08 형님 PC 앞에서 할 일 (순서)
1. Claude 데스크톱 앱 → 설정 → 컴퓨터 사용 켜기 → 롱폼 5편(t09·10·14·15·16) 업로드(조각: Downloads/t*_L.part0~2, 브라우저에서 합쳐 업로드 input에 넣기).
2. aistudio.google.com → Get API key → 결제 켜기 → 키를 작업 환경 변수 GEMINI_API_KEY로 등록 → 숏츠 세로 그림 3장 시험(Gemini 이미지, 가로 그림 넣고 위아래 확장 9:16) → 비교본 → 43장(ts2/vert_q0916.json).
3. 18 나머지·19: 12/23 Fast 충전 후 묶음 입력(Standard는 한 줄 10장) 또는 Gemini. MJ 자동 입력 금지.

## 데이터 구조
- 문제 원본: `backup/w1/hist/{키}??.py` → `python3 mk_hist.py {과목키} 단원...` → tqd_{키}.js + sdx_{키}.json → 저장소 루트에 커밋, sdx8.js에 SDX·LYX 병합.
- 홈페이지 로그: `backup/w1/tskin/README_data.md`.
- 저장소 루트 파일은 jsDelivr `@커밋해시`로 서비스.

## 모든 과목 문제 보기 규칙 (2026-12-07 형님 지시, 기본값)
- 보기 번호(①~⑤)는 각 칸 **왼쪽 정렬**, 줄바꿈 없이(nowrap).
- 짧은 보기는 **한 줄에 5개**, 안 들어가면 **3개+2개 두 줄**, 더 길면 2열·1열. (plus_block.js `mth()`의 `.qc .op` 배치, 전 과목 적용)
- 수학: 분수는 a/b 대신 **분수 모양**(amfr), 그림은 **70%(최대 270px)·시험지 스타일**. 역사 등은 '3/1' 같은 날짜가 깨지므로 분수 변환은 수학만.

## 수학 과목 규칙 (2026-12-07 형님 지시)
- 수학은 **핵심요점정리·빈칸채우기를 만들지 않는다.** 대신 단원별 **공식·개념 정리**를 만든다.
- 문제는 형님이 보내 준 자료를 기준으로 만든다(유형만 참고하고 새로 쓰는 방식 X). 중2 수학 2학기 2회고사는 자료를 다시 받아 재작업 예정.
