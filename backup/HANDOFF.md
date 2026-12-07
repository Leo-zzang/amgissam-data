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

## 모든 과목 문제 보기 규칙 (2026-12-07 형님 지시, 기본값)
- 보기 번호(①~⑤)는 각 칸 **왼쪽 정렬**, 줄바꿈 없이(nowrap).
- 짧은 보기는 **한 줄에 5개**, 안 들어가면 **3개+2개 두 줄**, 더 길면 2열·1열. (plus_block.js `mth()`의 `.qc .op` 배치, 전 과목 적용)
- 수학: 분수는 a/b 대신 **분수 모양**(amfr), 그림은 **시험지 스타일·얇은 선, 크기는 58%(최대 230px)로 작게**, 글씨는 크게(2026-12-07 형님: "그림은 좀 작게 글씨는 좀더 크게"). 그림 속 알파벳·숫자는 **크게**(plus_block `btx()`가 2글자 이하 1.5배, 4글자 이하 1.35배, 한글 1.12배로 키움, 2026-12-07 형님: "알파벳이 너무 작아"). 역사 등은 '3/1' 같은 날짜가 깨지므로 분수 변환은 수학만.

## 수학 과목 규칙 (2026-12-07 형님 지시)
- 수학은 **핵심요점정리·빈칸채우기를 만들지 않는다.** 대신 단원별 **공식·개념 정리**를 만든다.
- 그림 아래 **설명 글씨는 SVG 밖 HTML 캡션(.amcap, 16px 굵게 빨강)**으로 넣어 크게 보이게 한다(nfig.py `cap()`).
- **공식·개념 정리에는 항상 그림을 함께 넣는다** (2026-12-07 형님: "그림을 그려줘야 이해를 하지", 기본 규칙). 소제목(▶)마다 도형·다이어그램을 그려 그 아래에 붙이고, 그림 규칙은 문제와 같다(70%·최대 270px, 얇은 선, 분수는 위아래 모양). 만드는 법: `backup/w1/m2n/nfig.py`(figlib 사용) → 저장소 루트 `mnfig.js`(window.MNFIG={단원:[[소제목 앞부분,[svg…]]]}) → plus_block.js `mnf()`가 jsDelivr @해시로 불러와 `#pnote li.sec` 다음에 `li.amnf`로 넣음. 다른 수학 시험도 같은 방식으로 단원 키만 추가.
- 문제는 형님이 보내 준 자료를 기준으로 만든다(유형만 참고하고 새로 쓰는 방식 X). 중2 수학 2학기 2회고사는 자료를 다시 받아 재작업 예정.

## 메뉴 줄 흔들림 (2026-12-07 수정 완료)
- #modes 의 m5/m6 클래스는 TQ3 타이머와 심화문제 블록 타이머가 같이 건드림. 새 블록에서 m5를 다룰 땐 버튼 6개면 m5를 넣지 않게(/*AMGI-M5FIX*/ 참고). 기록: tskin/README_data.md.
