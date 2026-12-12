# 암기쌤 작업 인수인계 (2026-12-07)

새 대화에서는 이 저장소를 받아(`git clone https://github.com/Leo-zzang/amgissam-data`) `backup/w1/`을 작업 폴더로 복원해서 쓴다. 규칙은 '암기쌤' 스킬(amgissam-roadmap, amgissam-history-song-video)을 따른다.

## 바로 할 일
1. **티스토리 반영**(형님 로그인 필요): 편집 탭(amgissam.tistory.com/manage/design/skin/edit#/source/html)에서 `backup/w1/tskin/apply_pending.js` 실행 → 결과 카운트 확인 → `monaco.editor.getModels()[0].setValue(window.__ok)` → alert/confirm 덮어쓰고 '적용' 클릭 → 실제 사이트 확인.
   - 반영 내용: 중2 역사② 한국사 H08~H17(400문제, 암기송 08~17), 고1 T01~T07·o01~o08·j01~j06, 요점정리 줄 정렬·▶ 소제목·W/H 라벨, sdx8/plus 해시 갱신.
2. **Suno 곡 생성**: 통합사회2 09·10·14·15·16·17·18·19 (가사 `backup/w1/ts2/suno_s*.md`). 형님 OK 받음. Suno 보관함엔 11~13만 있음. Ctrl+A 금지. 곡마다 두 버전 → 길이·가사 정확도 비교표 → 형님 좋아요.
3. **그림**: 09·10·14·15·16 Midjourney 완료(작업 ID `backup/w1/ts2/jobs_t*.txt`, 다운로드 `getmj2.sh`). 선택: `picks_t1416.json`, `picks_t0910R.json`, 고르기 페이지 https://claude.ai/artifact/DFAwStT3LuoaF6SxNmJBWB. 17·18·19 그림 아직(4분 간격, 금지어 검사).
4. 영상: render_w1.html/render_w1v3.html, recv_ts4.py, asm_v.py, rend_cred.py(크레딧), 연대표 자막 포함. 업로드 기록 `night_1130.md`.

## 고2 현대사회와 윤리 (2026-12-11, 브랜치 claude/project-thread-fr5o4m, PR #1)
- 문제 원본 `backup/w1/eth/{E01..V19}.py` → `python3 hot.py {키} 단원...`(★ 빈도: 1등급만들기 현대사회와 윤리 + 1·2단원 글자본 + 학교 중간·모의고사 + 760제, 원본은 src/ 로컬만) → `python3 mk_eth.py {키} 단원...` → tqd·sdx·efig.
- 형님 결정(12-11): 학교 기준 범위. E1 = 1학기 1회 Ⅰ~Ⅲ(E01~U10, 435문항), E2 = 1학기 2회 Ⅳ~Ⅵ(U11~V19, 352문항). 학교 시험 유형(순서도 A·B 질문, 비판 그림 A·B, 삼단 논법, 부정·긍정 질문) 보강. 그림 도우미 ethfig.tree/critic/syllogism.
- 루트 데이터: `python3 backup/w1/eth/mk_skin.py data` → tqd_E1/E2.js, sdx_eth.js. 커밋 후 `python3 backup/w1/eth/mk_skin.py skin <커밋해시>` → tskin/eth_block.js, apply_eth.js.
- 스킨 반영(형님 로그인 필요): 편집 탭에서 apply_eth.js 실행 → c 값 확인(btn 고2 버튼, sdx 스크립트 태그, tq TQ 맵, blk /*AMGI-ETH*/, lab) → `monaco.editor.getModels()[0].setValue(window.__ok)` → 적용. 백업 window.__bakETH. 다시 실행하면 해시만 갱신.
- 2026-12-11 18:5x 스킨 반영 완료(형님 로그인 상태, apply_eth c={btn:2,sdx:1,tq:1,blk:1,lab:1}, 데이터 @3cdb43a5). 실제 사이트 확인: 고2 1학기 1회 요점 10단원·그림 48, 예상기출 정상 / 1학기 2회 요점 9단원·그림 36. 고2 2학기 2회의 예전 '현대사회와 윤리'(C.r)는 그대로 둠.
- 2026-12-11 자이스토리 현대사회와 윤리(수경) e북 보고 전 단원 비슷한 문제 보강: `backup/w1/eth/xi/x_*.py`(ins.py로 `# XI-태그` 붙여 삽입, 중복 건너뜀). 1회(E1, Ⅰ~Ⅲ) 435→544, 2회(E2, Ⅳ~Ⅵ) 352→429. ethfig 새 그림: tree2(순서도), news(신문 칼럼), cube(3차원 위치), track(말 이동 게임판), critic3(3인 상호 비판). 데이터 @d65c6b8, apply_eth @3498a1d 스킨 반영·사이트 확인 완료. 남은 것: 오늘의 10문제 E1/E2 미추가, E2 고난도 정답 ④ 쏠림(33).
- 남은 일: plus_block PM(오늘의 10문제)에 E1/E2.

## 고1 통합과학1 (2026-12-11, 브랜치 claude/project-thread-wh6xip)
- 자이스토리 통합과학1(수경) e북 전 단원 보고 새로 만듦. 원본 `backup/w1/isc/N01..N14.py`(단원당 40문항: 기본 10·예상기출 20·고난도 10, 그림 문제 단원당 19~25개), 읽기 노트 `xi_notes.md`, 그림 도우미 `sfig.py`(ethfig 확장: graph·cell·membrane·rbc·utube·energy·tubes·lockkey·central·dna·ptable 등).
- 범위(학교 기준): N1 = 1학기 1회 Ⅰ~Ⅱ(N01~N08, 320문항, 요점그림 40) / N2 = 1학기 2회 Ⅲ(N09~N14, 240문항, 요점그림 30).
- 빌드: `python3 mk_isc.py N1 N01 … N08`, `python3 mk_isc.py N2 N09 … N14` → `python3 mk_skin.py data` → 커밋 → `python3 mk_skin.py skin <해시>` → tskin/apply_isc.js 를 스킨 편집 탭에서 실행 → c 확인 → `monaco.editor.getModels()[0].setValue(window.__ok)` → 적용. 백업 window.__bakISC.
- 2026-12-11 스킨 반영 완료(c={sdx:1,tq:1,blk:1}, lab은 수동 패치, 데이터 @b4db516). 실제 사이트 확인: 고1 1학기 1회/2회 통합과학 요점·그림·★·예상기출·16px 표 정상. DATA['고1']['1-1'/'1-2']['통합과학'] = ['N1']/['N2'].
- 남은 것: 오늘의 10문제에 N1/N2 미추가.

## 고1 통합과학2 (2026-12-11, 브랜치 claude/project-thread-wh6xip)
- 자이스토리 통합과학2(개정판) e북(/upload/ebook/26aeam/) 보고 새로 만듦. 원본 `backup/w1/isc/P01..P14.py`(단원당 40문항, 그림 문제 17~22개), 읽기 노트 `xi2_notes.md`, 그림 도우미 `sfig2.py`.
- 범위(검색 근거: 내일교육 기사): P1 = 2학기 1회 Ⅰ 변화와 다양성(P01~P06, 240문항, 요점그림 26) / P2 = 2학기 2회 Ⅱ 환경과 에너지 + Ⅲ 과학과 미래 사회(P07~P14, 320문항, 요점그림 38).
- 빌드: `mk_isc.py P1 …`, `mk_isc.py P2 …` → `mk_skin2.py data`(sdx_isc2.js) → 커밋 → `mk_skin2.py skin <해시>` → tskin/apply_isc2.js 실행(블록 /*AMGI-ISC2*/, 백업 window.__bakISC2).
- 2026-12-11 반영(데이터 @dac87ae, c={sdx:1,tq:1,blk:1}, lab은 수동 패치 — mk_skin2 검사식 수정함). DATA['고1']['2-1'/'2-2']['통합과학'] = ['P1']/['P2'] (옛 c1/c2 대체). 실제 사이트에서 요점 6·8단원, 그림 26·38개 확인.

## 고3 지구과학 (2022 개정, 2026-12-12, 브랜치 claude/project-thread-jrbg5q)
- 범위: 1학기 1회(Z1) Ⅰ 대기와 해양의 상호작용 Z01~Z07 / 1학기 2회(Z2) Ⅱ 지구의 역사와 한반도의 암석 Z08~Z11 + Ⅲ 태양계 천체와 별과 우주의 진화 Z12~Z14. 단원마다 40문항(기본10·예상20·고난도10, 서술형 2), SVG 그림 문제 16~25개, 요점 그림 4~8개.
- 파일: `backup/w1/geo/` (Z01~Z14.py, geofig.py 그림 함수, mk_geo.py, mk_skin.py). 빌드: `python3 mk_geo.py Z1 Z01 … Z07`, `python3 mk_geo.py Z2 Z08 … Z14` → `python3 mk_skin.py data`(tqd_Z1/Z2.js, sdx_geo.js) → 커밋 → `python3 mk_skin.py skin <해시>` → tskin/apply_geo.js 실행(데이터 @9a8cf2e, 2026-12-12 스킨 반영·사이트 확인 완료, c.btn 고3 버튼 켜기, GRADES에 고3 추가, 블록 /*AMGI-GEO*/, 백업 window.__bakGEO).
- 2026-12-12 10:2x(KST) 같은 날 윤리와 사상(apply_ys @0fc40a4, 데이터 de7a648)·생명과학(apply_bio, c 모두 1) 함께 스킨 반영. **주의**: jsDelivr가 커밋 94e35ac에 'Package size exceeded 50 MB'(403)를 캐시해 tqd_LS2.js가 안 떴음 → 스킨의 생명과학 주소를 @e792812(같은 데이터)로 바꿔 해결. 새 데이터 반영 뒤엔 `fetch(cdn주소)` 상태 200인지 꼭 확인. 저장소가 커져 앞으로 자주 생길 수 있음.
- 남은 것: 오늘의 10문제 Z1/Z2 미추가, 고난도 정답 ④ 약간 많음.

## 데이터 구조
- 문제 원본: `backup/w1/hist/{키}??.py` → `python3 mk_hist.py {과목키} 단원...` → tqd_{키}.js + sdx_{키}.json → 저장소 루트에 커밋, sdx8.js에 SDX·LYX 병합.
- 홈페이지 로그: `backup/w1/tskin/README_data.md`.
- 저장소 루트 파일은 jsDelivr `@커밋해시`로 서비스.
