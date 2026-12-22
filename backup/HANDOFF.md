# 암기쌤 작업 인수인계 (2026-12-07)

새 대화에서는 이 저장소를 받아(`git clone https://github.com/Leo-zzang/amgissam-data`) `backup/w1/`을 작업 폴더로 복원해서 쓴다. 규칙은 '암기쌤' 스킬(amgissam-roadmap, amgissam-history-song-video)을 따른다.

- 호칭: 형님이 저(Claude)를 **"암돌"**이라고 부르신다(2026-12-08). "암돌아"는 저를 부르는 말.
- 화면 오른쪽 아래 표기(2026-12-08 형님 지시, 다음 작업부터): 두 줄. 1줄 "www.amgissam.com 암기쌤", 2줄 "고1 통합사회2 14"처럼 과목·번호. 글씨 24→30px, 오른쪽 정렬. render_w1/w1v2/w1v3.html #tg가 tag "암기쌤 · ..."를 자동으로 두 줄로 바꾼다.
- 고르기 페이지 기본 규칙(2026-12-08 형님 지시): 그림마다 체크(처음엔 모두 체크 안 됨, 다시 누르면 해제), 장면마다 "다시 만들기" 체크박스 + 어떻게 다시 그릴지 적는 메시지 칸. "선택 결과 복사"에 장면별 선택 번호·다시 만들기·메시지가 모두 담긴다. 예: backup/w1/ts2/vpicker2/index.html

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
- (2026-12-19 형님) 앞으로 숏츠 세로 그림은 고르기 페이지 없이 제가 직접 좋은 그림을 고른다(이미지 오류 검수 기준 적용: 얼굴·손·몸 깨짐, 도로 위 캐릭터, 책상 위 캐릭터 제외). 고른 번호는 작업 기록에 남긴다.
- 통합사회2 09·10·14·15·16 세로 그림 43장: 12-08 자정 이후 한 장씩 진행.

## 업로드 전 크레딧·NG 검사 (2026-12-07 형님, 기본값)
- 엔딩 크레딧 자막(오늘의 출연진·오늘의 교훈)과 NG 장면 그림·캡션은 업로드 전에 형님께 보여 드리고 검사받는다. 통과한 내용만 저장(ts2/ng_captions.json, rend_cred.py CAST)하고 올린다.

## Midjourney 대신 입력 재개 (2026-12-08 14:40, 형님 결정)
- 형님이 직접 붙여넣기가 너무 힘들다며, 약관 위반·영구 차단 위험을 알고 감수하겠다고 하심("경고뜨면 정지하고 영구차단되도 어쩔수 없지 뭐"). 위 '형님이 직접 입력' 규칙을 이 방식으로 바꾼다.
- 방식: 프롬프트 3개 입력(약 25초 간격) → 3개 모두 완성될 때까지 대기(진행률 표시 없음 + 마지막 입력 후 60초 이상) → 다음 3개. 경고·금지·캡차 문구가 뜨면 즉시 정지(localStorage amgi_v3_stop).
- 러너: backup/w1/ts2/runner_v3b.js (MJ 탭 localStorage amgi_v3_q/i/log). 형님이 직접 넣은 09-11·10-04·10-09는 빼고 세로 40장. 형님 작업이 끝난 뒤 시작.

## Midjourney 자동 입력 정지 (2026-12-07 23:21)
- MJ 약관은 자동 입력 자체를 금지(속도 무관). 형님이 방식을 정할 때까지 자동 입력 금지. localStorage amgi_t17_stop 설정, 큐 위치 i=30(18-08 제출까지). 남은 것: 18 나머지, 19, 숏츠 세로 그림 43장(ts2/vert_q0916.json).
- **확정(형님): Midjourney 입력은 형님이 직접 한다.** 저는 프롬프트를 곡·장면 순서대로 정리한 복사 페이지만 만든다(현재 https://claude.ai/artifact/1zLzxVmCDiESQo3y74VVVf : 세로 43·18 나머지 14·19 22). 그림 받기, 고르기 페이지, 영상은 제가 계속 한다. 스크립트·자동 입력은 쓰지 않는다.

## 12-08 형님 PC 앞에서 할 일 (순서)
1. Claude 데스크톱 앱 → 설정 → 컴퓨터 사용 켜기 → 롱폼 5편(t09·10·14·15·16) 업로드(조각: Downloads/t*_L.part0~2, 브라우저에서 합쳐 업로드 input에 넣기).
2. aistudio.google.com → Get API key → 결제 켜기 → 키를 작업 환경 변수 GEMINI_API_KEY로 등록 → 숏츠 세로 그림 3장 시험(Gemini 이미지, 가로 그림 넣고 위아래 확장 9:16) → 비교본 → 43장(ts2/vert_q0916.json).
3. 18 나머지·19: 12/23 Fast 충전 후 묶음 입력(Standard는 한 줄 10장) 또는 Gemini. MJ 자동 입력 금지.

## 업로드 파일 넣기 (2026-12-09 확인)
- 컴퓨터 사용은 크롬이 '보기만'이라 파일 선택 창을 못 누름. 대신 Claude in Chrome만으로: 업로드 탭에 message 리스너 → window.open(jsdelivr로 저장소 upload/ 파일) → 새 탭 fetch→blob→opener.postMessage → 업로드 탭 input[type=file]에 DataTransfer+change. 인스타는 자르기 '원본' 선택, 캡션은 줄마다 insertText + shift-Enter keydown + insertParagraph.
- 틱톡 스튜디오(2026-12-09): COOP 때문에 opener 끊김 → 도우미 탭에서 window.open('https://www.tiktok.com/robots.txt')로 중계 탭을 열고, 중계 탭 message → BroadcastChannel('amgi') → 업로드 탭. 캡션은 편집기 전체 선택 + ClipboardEvent paste(text/plain). execCommand·Enter 키는 편집기 멈춤.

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

- MJ 캐릭터 배치(2026-12-09 형님): 책상·탁자가 필요하면 넣되, 캐릭터는 의자에 앉아 책상에서 일하거나 책상 옆 바닥에 서 있게('sitting on a chair at the desk' / 'standing on the floor beside the desk, life-size scale'). 책상 위에 올라선 그림 금지. --no desk 쓰지 않기. 'not on any table or desk' 같은 부정문은 오히려 desk를 불러오므로 쓰지 않기.
- MJ 구도(2026-12-09 형님 재확인): 모든 그림을 특이한 구도로 하라는 뜻이 아님. 기본 구도는 유지하되, 장면에 맞는 곳에 드론샷·로우앵글·클로즈업·탑다운·어깨 너머 등을 섞어 곡 전체가 단조롭지 않게 한다.

- 인스타(비즈니스 스위트) 릴스 예약 규칙(12/19): '예약' 누른 뒤 '처리 중' 알림이 끝날 때까지 페이지를 떠나지 않는다. 예약 후 예약됨 목록에서 항목을 눌러 미리보기 영상이 나오는지 확인한다(영상이 0:00 로딩만 되면 게시 실패함).
