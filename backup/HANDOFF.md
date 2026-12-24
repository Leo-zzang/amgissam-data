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

## 고2 사회와 문화 (2026-12-11, 브랜치 claude/project-thread-3oheeh)
- 출처: 자이스토리 사회와 문화(2022 개정) e북(book-sk.co.kr, 형님 PC 로그인). 단원 A~N = Y01~Y14 (Ⅰ-1~Ⅳ-3). 단원 40문항(기본10·예상기출20·고난도10, 서술형 포함), 그림 문제 단원당 16~22, 요점 그림 4~5.
- 문제 원본 `backup/w1/soc/Y01..Y14.py`, 그림 도우미 socfig.py(ethfig 확장: dtable, ytree, bars, hbars, strata, popyr, survey, venn2, potbowl, acc3, 교사 같은 얼굴 dialog).
- 빈출 ★: e북 단원 쪽 범위에서 요점 {{핵심어}} 횟수를 브라우저에서 세어 `hot_counts.json` → `python3 hot.py Y1 Y01..Y07`, `python3 hot.py Y2 Y08..Y14`(거의 모든 문제에 나오는 단원 제목어는 낮춤).
- 빌드: `python3 mk_soc.py Y1 Y01..Y07`(1학기 1회, 276문항), `python3 mk_soc.py Y2 Y08..Y14`(1학기 2회, 278문항) → `python3 mk_skin.py data` → 커밋 → `python3 mk_skin.py skin <해시>` → tskin/soc_block.js, apply_soc.js.
- 스킨 반영: apply_soc.js 실행(c: sdx 태그는 sdx_eth.js 다음에, tq, blk /*AMGI-SOC*/, lab) → setValue(window.__ok) → 적용. 백업 window.__bakSOC.
- 2026-12-11 스킨 반영 완료(데이터 @57e49b2). 사이트 확인: 고2 1학기 1회·2회 → 사회와 문화 요점 7단원씩, 2회 요점 그림 29, 예상기출 금색 별·틀림 빨간 표시·오답노트 정상. 고2 2학기 2회의 예전 '사회와 문화'(p)는 그대로 둠.
- 2026-12-11 폰 글씨 개선(형님 요청): `eth/htmlfig.py`가 글자 그림(boxes·dtable·compare·news·note·sheet·dialog·lecture·panel2·interview·classroom·comic·letter·qtable·survey·experiment·flow·concept·bars·hbars)을 SVG 대신 HTML(16px, 명조)로 만든다. ethfig·socfig 끝에서 import로 덮어씀 → 새 문제도 자동 적용. SVG 글꼴도 나눔명조. soc_block에 폰(≤640px) 카드 여백·보기 높이 축소, 짧은 보기(5개 모두 12자 이하) 3·2 두 줄 배치(op3, 모든 과목). 스킨 데이터 @384b549, 폰 폭 iframe으로 실제 사이트 확인.
- 남은 일: 오늘의 10문제에 Y1/Y2 추가. 다른 과목(hist 등)은 자체 그림 도구라 글자 그림 HTML화는 아직.

## 고1 한국사2 자이스토리 보강 (2026-12-12, 브랜치 claude/project-thread-netmbl)
- 형님 질문 "한국사2도 자이스토리 문제 넣었나" → 기존 한국사2(j, K)엔 자이스토리 문항·그림 문제 0개였음 → 새 키 J1(2학기 1회, j01~j06)·J2(2학기 2회, K06~K11)로 보강.
- 단원마다 기존 40 + 자이스토리 내신한국사2(2027, 2022 개정, book-sk 선생님 자료실 e-book 25adal) 유형을 참고해 새로 쓴 그림 문제 15개 = 55문항, 요점 그림 3~5개, 빈출 별은 e-book 단원 본문 키워드 빈도(hot_counts.json). 총 660문항. e-book 원문은 저장소에 넣지 않음(발문·선지 새로 씀).
- 파일: `backup/w1/hs2/` (x_j01~x_j06.py, x_K06~x_K11.py 새 문항+NFIG, hs2fig.py 그림 함수: 동아시아 지도 eamap·6·25 전쟁 지도 war·태극기·독립 공채·총독부 청사 등, mk_hs2.py, mk_hot.py, mk_skin.py, jk_sdx.json 기존 요점). 동아시아 지도는 Natural Earth 50m 국가 경계(/tmp/geo/countries50.geojson, 없으면 raw.githubusercontent.com nvkelso/natural-earth-vector에서 받기) → eamap_cache에 저장됨.
- 빌드: `python3 mk_hs2.py J1`, `python3 mk_hs2.py J2` → `python3 mk_skin.py data`(루트 tqd_J1/J2.js, sdx_hs2.js) → 커밋 → `python3 mk_skin.py skin <해시>` → tskin/apply_hs2.js 실행(블록 /*AMGI-HS2*/, AMGI-HOOK 앞, 백업 window.__bakHS2). DATA['고1']['2-1']['한국사2']=['J1'], ['2-2']=['J2','h'](암기송 h 유지). C.J1/J2는 기존 C.j/C.K를 복사해 이름만 바꿈.
- wfig.chart에 ymin 인자 추가(음수 성장률 그래프용, 기본 0이라 다른 과목 영향 없음).
- 남은 것: 오늘의 10문제 J1/J2 미추가. 한국사1 자이스토리(e-book 25adak)는 아직 안 씀.

## 고1 한국사1 자이스토리 보강 (2026-12-12, 브랜치 claude/project-thread-netmbl, 형님 "오키")
- 기존 한국사1(A: A01~A09, B: B10~B12, 데이터 @0572cbe)에 자이스토리 내신 한국사1(2027, e-book 25adak) 유형을 참고해 새로 쓴 그림 문제를 단원마다 15개 = 단원당 55문항, 총 660문항. 새 키 A1(1학기 1회)·B1(1학기 2회). 기존 문항·요점의 별(9개교 기출 빈도)은 그대로, 새 문항 별만 e-book 키워드 빈도.
- 유물 그림 `backup/w1/hs1q/relic.py`(주먹도끼·빗살무늬 토기·비파형 동검·고인돌·광개토 대왕릉비·척화비·석가탑·첨성대·상감 청자·앙부일구·독립문, 상평통보·사발통문은 x_A06/x_B10 안) — 한국민족문화대백과·문화유산 위키 등 사진 구도 참고해 새로 그림. 지도는 hist/maps.py(삼국·고려·조선) + hs2fig(eamap·kmapf).
- 빌드: `python3 mk_hot.py /tmp/xi1/xi_hs1_text.json` → `python3 mk_hs1.py A1`, `python3 mk_hs1.py B1` → `python3 mk_skin.py data`(루트 tqd_A1/B1.js, sdx_hs1.js) → 커밋 → `python3 mk_skin.py skin <해시>` → tskin/apply_hs1.js(블록 /*AMGI-HS1*/, 백업 window.__bakHS1). DATA 고1 1-1/1-2 '한국사1' 목록에서 A→A1, B→B1만 바꿈(다른 항목 유지).
- (가)~(마) 한 글자 선택지는 (가)부터 차례로 정렬하도록 mk_hs1/mk_hs2 수정(J2도 다시 냄).

## 데이터 구조
- 문제 원본: `backup/w1/hist/{키}??.py` → `python3 mk_hist.py {과목키} 단원...` → tqd_{키}.js + sdx_{키}.json → 저장소 루트에 커밋, sdx8.js에 SDX·LYX 병합.
- 홈페이지 로그: `backup/w1/tskin/README_data.md`.
- 저장소 루트 파일은 jsDelivr `@커밋해시`로 서비스.

## 2026-12-11 중2 세계사 그림 폰용 다시 그리기 (형님 "작은 글씨 너무 많아", 전 과목 적용)
- wfig.py(이 브랜치 backup/w1/hist/wfig.py, 원본 브랜치 5s4nw0): 지도 글자를 폰 폭 360px 기준 15~16px로 키우고 지도 밖으로 안 나가게 맞춤, 제목·범례는 HTML. 흐름도·연표·인물 말풍선은 HTML 16px 명조 실제 글자(사건 6개 이상 연표는 세로). 그래프 360폭·글자 13~15, 삼각 무역 글자 16~17.
- 빌드: /home/claude/w1 → 5s4nw0 작업본 backup/w1 링크, Natural Earth를 /tmp/geo/countries50.geojson에 받은 뒤 `python3 mk_hist.py W W03 … W17` (600문항). 결과 tqd_W.js·nfig_W.js를 루트에 복사.
- 데이터 @e02fe9f. 스킨: tqd_W·nfig_W 주소 해시만 7ed2cdd → e02fe9f로 바꿔 적용. 폰 폭 확인(연표 실제 글자, 지도 바탕 21/21).
- 다음: 과학(S3)·수학(M2) 도표도 같은 방식.

## 중등 수학 자이스토리 (2026-12-12, 브랜치 claude/project-thread-54moyc, PR #3 위에 쌓임)
- **규칙(형님 지시 2026-12-12): 사이트에 보이는 글(문제·해설·라벨·제목·범례)에 "자이스토리"라는 말을 쓰지 않는다.** 빈출 범례는 "단원별 유형의 중요도·출제 빈도를 기준으로 정리"처럼 쓴다. apply_mx.js의 c.xileft가 스킨에 남은 개수(0이어야 정상).
- **규칙(형님 지시 2026-12-12): 수학 과목에는 빈칸 채우기를 넣지 않는다.** 스킨 MX 블록의 NOBLANK(mk_skin.py)가 과목 이름이 '수학'인 코스(중1~중3 전부, 중2 2학기 2회 M 포함)에서 빈칸 채우기 버튼을 숨긴다. 새 수학 세트를 만들 때도 빈칸 채우기 자료·버튼을 만들지 말 것.
- 자이스토리 중등은 수학만 있음(e북 book-sk.co.kr: 1-1 bcaa, 1-2 bcab, 2-1 bcac, 2-2 bcad, 3-1 bcae, 3-2 bcaf. 쪽 그림만 있고 글자 검색 안 됨).
- 중2 2학기 2회(M): `backup/w1/m2n/x_u0..x_u6.py` 단원당 그림 문제 15개 추가(314→419), `python3 m2n/build.py` → tqd_M2.js. 데이터 @eeb160d.
- 새 학기 세트: `backup/w1/mx/`. 단원 모듈(ma01~ma09, mb01~mb06, md01~md04): U, TIP, TRAP, NOTE(flow, L, kw), NF(요점 그림: ▶소제목, 그림함수, 설명), `P,a=mk()` 후 a(t,q,o(정답 첫째),st,fg,wr,ans,xs=별). 그림 도구는 mxlib.py(numline, ftree, ladder, venn, table, tiles, gears, cards, thermo, balance, road, beakers, lgraph, coord, pl(평행선), zig, sector, regpoly, solid, hist, cuboid, constr 등).
- 빌드: `cd backup/w1/mx && python3 build.py MA1`(키별 단원 목록은 build.py의 C) → 미리보기 `python3 /tmp/m2x/pvm.py <모듈>`(pvm은 /tmp라 새 세션에서 다시 만들 것: NF와 문제 그림을 shot.js로 찍음).
- 올리기: mk_skin.py CFG에 (학년, 시험, 제목, 대단원) 추가 → `bash publish.sh "메시지"`(루트 데이터 sdx_mx.js·tqd_M?.js, 데이터 전용 커밋 + ours 병합으로 jsDelivr 50MB 회피, tskin/apply_mx.js 생성, 푸시) → 편집 탭에서 raw.githubusercontent의 apply_mx.js를 fetch+eval → c 확인 → setValue(window.__ok) → 적용. 블록 /*AMGI-MX*/, 단원 번호 라벨은 /^M[A-F][12]$/면 uid.slice(2).
- 완료(모두 사이트 반영·확인): MD1(중2 2학기 1회), MA1·MA2(중1 1학기), MB1·MB2(중1 2학기), MC1·MC2(중2 1학기, 2-1 A~K), ME1·ME2(중3 1학기, 3-1 A~M), MF1·MF2(중3 2학기, 3-2 A~G). 최신 데이터 @1455f8c, 스킨 적용 HEAD 1d26a26. 중3 버튼 3곳(class soon·disabled)은 apply_mx.js의 c.g3에서 열었음(g3 = 3이면 정상, 이미 열려 있으면 0).
- 추가 그림 도구(mxlib.py): ineq(부등식 수직선), box3(글자 직육면체), areamodel(넓이 모형), system_pts(연립방정식 그래프), tiltsq(모눈 기울어진 정사각형), rootline(수직선 위 √2), parab(포물선), rtri(직각삼각형), circ(원·현·접선·각 표시), gfig(일반 도형), boxplot, scatter, bars, angmark(각 표시).
- 남은 일: 오늘의 10문제에 새 학기 문제 넣기, 형님 검토 후 문제·그림 수정.

## 2026-12-13 전 과목 그림 교과서풍 정리 (형님 "문제 그림이 조잡해" → 수학 후 다른 과목도)
- 수학: mxlib.tb()로 다시 그림(데이터 @d01044f), 스킨 반영·확인 완료.
- 다른 과목: 데이터는 그대로 두고 스킨 CSS로 정리 → `backup/w1/mx/tbstyle.css`(mk_skin.py가 MX 블록에 style#amtb로 넣음). hfig 글자 그림(표·자료 상자·말풍선)은 바탕색 빼고 흰 바탕·회색 테두리·검은 글씨, 윤리/사회 도식 svg(marker #eah 있는 것)는 가는 검은 선. 지도(g.bm)·유물·국기·막대그래프·범례 색은 유지. 새 문제도 자동 적용.
- 2026-12-13 12:1x 스킨 반영 완료(apply_mx @807a1e3, 다른 thread 변경 보존 확인). 사이트 확인: 중1~고2 과목 정상, 고2 윤리 예상기출 hfig 48개 흰 바탕.
- 2026-12-13 형님 요청: 학년 누르면 첫 화면 1학기 1회고사. 스킨의 nowExam()을 `function nowExam(){return '1-1'}`로 바꿔 저장(날짜 계산 제거). 사이트 확인: 중1~고2 모두 1학기 1회고사로 열림. 학기가 바뀌면 이 값을 바꿀 것.

## 2026-12-14 수학 근호(√) 윗줄 끝까지 (브랜치 claude/project-thread-4mrfn6, 54moyc 위)
- 형님: "3학년 수학 근호 루트가 끝까지 연결이 안 돼 이상해" → `backup/w1/mx/mxfmt.js`에 rad(): √뒤 숫자·문자·(괄호) 내용을 `.amsq`(svg 체크 표시 + 윗줄 border-top)로 감쌈. √(…)²처럼 괄호 뒤 지수가 있으면 괄호까지 덮고, 아니면 괄호 뺌. 괄호 안 분수도 덮음. svg 그림 글자(√)도 적용.
- 수학 과목은 분수+근호, 다른 과목은 근호만(√ 있으면). CSS는 사이트 스타일에 눌리지 않게 !important.
- 반영: mk_skin.py skin d01044f… (데이터 그대로) → apply_mx.js로 MX 블록만 교체, 사이트 확인 완료. localStorage 백업은 용량 초과로 못 함(이전 블록은 git 9544137 mx_block.js).

## 2026-12-17 고1 한국사1·2 기출 보강 (브랜치 claude/project-thread-h81k29, 4mrfn6 위)
- 형님 자료: 자이스토리 내신 한국사1 직전문제(교사용, 13단원 131문항), 2021~2023 수능·모평 한국사 9회(180문항), 학교 한국사1 1-1~1-4 평가지, 학교 한국사2 기말 읽기자료 4편(광복~유신). 원문은 저장소에 넣지 않음.
- 홈피 내용 기준 예상: 직전문제 131문항 중 약 122문항 개념이 홈피에 있음(약 93%) → 빠진 것: 고려 2군 6위·주현군·주진군, 팔관회·연등회, 만권당·이제현, 개시·후시(책문 후시), 정묘호란 원인(모문룡), 고려 신분 변동, 신소설·신체시·창가·원각사, 조청 장정 양화진. 수능 선택지 단어 기준 홈피 적중 매우 높음(빠진 것: 팔만대장경·몽유도원도·덩이쇠·흑치상지 등 유물·그림 위주). 학교 평가지 빠진 것: 유향소·경재소, 병마절도사, 봉수제, 상경성 등. 한국사2 기말: 맥아더 포고령, 광복 직후 정당, 노덕술·반민 특위 습격, 국민 보도 연맹·거창 사건, 혁명 공약·중앙정보부.
- 보강: hs1q/y_A01~y_B12.py(새 54문항 + 요점 ADD 줄 + 요점 그림), hs2/y_K06~K08.py(새 8문항). mk_hs1/mk_hs2가 x_ 다음에 y_도 읽고 ADD를 요점·빈칸 끝에 붙임. 새 유물 그림 hs1q/relic2.py: 성덕 대왕 신종·반가 사유상·팔만대장경판·장경판전·덩이쇠·호우명 그릇·칠지도·세한도·인왕제색도·몽유도원도·명동 성당·덕수궁 석조전·연등회(국가유산청·백과사전 사진 구도 참고, 새로 그림).
- 결과: A1 495→539, B1 165→175, J2 330→338. 데이터 전용 커밋 @b1571d6bd95bad2d33a66e0318775073377fe3c8 (jsDelivr 50MB 회피, tqd_J1 포함), 스킨 스크립트 tskin/apply_hs1.js·apply_hs2.js 해시 갱신.
- 2026-12-17 스킨 반영 완료(형님 크롬 로그인 상태, apply_hs1 c={sdx:2,tq:2,blk:2}, apply_hs2 c={sdx:2,tq:2,blk:2,lab:1}). 실제 사이트 확인: sdx_hs1/hs2 @b1571d6, A1 539·B1 175·J2 338, A09 요점 그림 6. 이전 스킨 값은 그 탭 window.__orig1217(탭 닫으면 사라짐, 되돌리려면 apply 스크립트를 이전 해시로).

## 2026-12-17 문제 단계 자나기·만틀기·고기 (브랜치 claude/project-thread-e646l1, h81k29 위)
- 형님 지시: 기본·예상기출·심화 → **자나기**(자주 나오는 기출) · **만틀기**(많이 틀리는 기출) · **고기**(고난도 기출·킬러). 각 단계엔 그 성격의 문제만. 전 과목·전 학년, 새 문제도 항상 이 세 단계로.
- 스킨 블록 `backup/w1/lv/lv_block.js`(/*AMGI-LV*/, /*AMGI-TQ3*/ 바로 앞): TQD에 Proxy를 걸어 불러오는 모든 과목을 자동 분류. 내부 코드는 그대로 b=자나기, e=만틀기, h=고기(원래 단계는 q.t0). 다른 블록·오답노트·localStorage 키 영향 없음.
  - 규칙: q.lv('j'|'m'|'g')가 있으면 우선. 원래 심화 → 순서도·갑~병·ㄹ·서술형·긴 발문·그림+함정이면 고기, 아니면 만틀기. 함정 유형(부정형 발문, 〈보기〉 ㄱㄴㄷ, ㉠㉡·(가)(나) 짝, 순서, 갑·을 비교, 해설의 헷갈/혼동) 2개 이상 또는 예상기출+1개 → 만틀기. 빈출 별 ★★ 이상 → 자나기(별 없는 과목은 나머지 전부 자나기). 별 ★ 이하·함정 없음 → q.lx(형님 12-17 결정: 세 단계에서 빼고 오답노트·오늘의 10문제(10문제 중 1)에만, XM='hide'). 수학(키 M…)은 임시로 원래 단계 그대로(b→자나기, e·함정→만틀기, h→고기) — 수학 함정 유형 기준 다듬기 남음.
  - 단계 이름 아래 설명 줄(.lvd) 자동 삽입.
- 오늘의 10문제(plus_block.js, 실제 스킨본 @539b1ac 기준 수정): 자나기 4 · 만틀기 3 · 고기 2 · 덜 나오는 문제 1, 문제마다 단계 꼬리표.
- 시범 과목 고2 현대사회와 윤리 1회(E1): 단원마다 자나기 10↑·고기 8↑ 되도록 새 문항 17개(`backup/w1/eth/lv/{단원}.py`, lv 지정, 그림 문제: 강연자·답안지·수업 노트·대화·자율주행차 갈림길 그림). mk_eth.py가 lv/ 파일을 읽어 **맨 뒤에** 붙여 기존 문항 id 유지(오답노트 보존), lv 필드 전달. E1 544→561. 분류 결과 자나기 146 · 만틀기 188 · 고기 85 · 덜 나오는 142.
- 데이터 전용 커밋 @65851d8c46abb1ed3b50272ec5c1e5d82851b7c5 (tqd_E1.js, tqd_E2.js, plus_block.js). 스킨 스크립트 `backup/w1/tskin/apply_lv.js` (`python3 backup/w1/lv/mk_apply.py <해시> [파일들]`로 다시 만듦): LV 블록 넣기/교체, TN 맵 → 자나기·만틀기·고기, 오답노트 문구, tqd_E1·plus_block 해시 교체. c 값 정상 = {lv:1(처음)/2(교체), tn:1, txt:1, tqd_E1.js:2, tqd_E2.js:1~2, plus_block.js:1}. 실제 페이지 HTML로 모의 실행해 이 값 확인함.
- **2026-12-17 16:0x 스킨 반영 완료(형님 "올려")**: apply_lv c={lv:1→2, tn:1, txt:1, tqd_E1:1, tqd_E2:1, plus_block:1}, 데이터 @402db640541d632e55b0276d333d0c92e15dd3b4. 실제 사이트 확인: 고2 윤리 1회 자나기 16·만틀기 22·고기 8(첫 단원), 설명 줄 표시, E1 561·E2 458, 고1 한국사1 만틀기 정상, 오늘의 10문제 자나기4·만틀기3·고기2·덜 나오는1. plus_block에 pmFill() 추가: 스킨 안 TQ 맵의 tqd 주소를 읽어 PM에 없는 과목(E1·E2·Y·A1·M… 등)도 오늘의 10문제가 단계별 문제를 씀.
- 2026-12-17 16:1x 형님 요청 추가 반영(같은 LV 블록): ① 문제 풀 때 좌우 여백 없이 넓게(.wrap:has(#ptq) 여백 0, PC 6px·폰 0px, style#amlvw) ② 단계 제목을 '자주 나오는 기출문제'(자·나·기 28px 금색, 나머지 15px), '많이 틀리는 기출문제'(많·틀·기), '고난도 기출문제'(고·기). 버튼 이름은 자나기·만틀기·고기 그대로. 사이트 PC·폰(390px) 확인. 주의: 이 사이에 다른 스레드가 스킨을 저장하면서 넓은 화면 CSS가 한 번 빠졌음 → 스킨 고칠 땐 항상 편집 탭을 새로 열어 현재 값 위에 적용할 것.
- 반영 방법(다시 할 때): 편집 탭에서 raw.githubusercontent의 apply_lv.js를 fetch+eval → window.__lvc 확인 → `monaco.editor.getModels()[0].setValue(window.__ok)` → 적용. 백업 window.__bakLV.
- 시범 화면: project-files lv/preview_E1_3tiers.jpg, lv/preview_E1_jangagi_tail.jpg.
- **순서(형님 12-17 "저장"): 1학기 시험을 모두 먼저 끝내고 그다음 2학기.** 1학기 = E1·E2(고2 윤리), Y1·Y2(사회와 문화), A1·B1(한국사1), T(통합사회1, 다른 스레드 재제작 중), MA1·MA2·MC1·MC2·ME1·ME2(수학). 2학기 = W·H(중2 역사), o1·j·J1·J2(고1), MB·MD·MF, M2·S2 등.
- **순서(형님 12-17): 과목마다 자이스토리 작업을 먼저 하고, 그다음 기출문제 작업.** 모자란 단계를 채울 때도 자이스토리 e북 유형부터 참고하고 학교·수능 기출은 그 뒤에.
- E2(고2 윤리 1학기 2회)도 단원마다 자나기 10↑·고기 8↑로 채움: 새 29문항(`eth/lv/U11~V19.py`), 429→458. 〈보기〉 고르기는 `eth/lv/_kb.py` KB('ㄴㄷㄹ')로 보기·오답 해설 자동 생성(정답 조합을 여러 가지로, ㄱㄴㄷ 쏠림 방지).
- 다음(1학기 순서): 사회와 문화 Y1(자나기 1·만틀기 1·고기 12 모자람)·Y2(4·6·10). 자이스토리 사회와 문화 2027 e북 = book-sk.co.kr/upload/ebook/27adac/ (형님 크롬 로그인, 선생님 자료실 검색 POST SearchString). 쪽은 그림뿐(assets/page-images/page-c4a400ed-c2628c8c-NNNN.jpg, 241쪽, 3쪽에 단원별 문항 구성표). 고3 학평·수능 기출이 들어 있어 고난도·정답률 표시로 만틀기·고기 유형을 고른다. 그다음 1학기 수학(MA·MC·ME, 자이스토리 중등 e북 bcaa·bcac·bcae).
- 형님 자료: 수경출판사 자이스토리 e북은 국영수과사 전 과목 있음(선생님 자료실 검색).
- 남은 일: 다른 과목도 단원별 단계 개수 점검 후 모자란 단계 새 문제 채우기(같은 방식: 과목 폴더/lv/ + lv 필드), 수학 만틀기 기준.

## 2026-12-20 고2 미적분Ⅰ · 고3 확률과 통계 문제·강의 (브랜치 claude/project-thread-se7h58, 중등 수학 e646l1 위)
- 과목 키: CA1 = 고2 2학기 1회고사(미적분Ⅰ 01 함수의 극한 ~ 04 접선·평균값 정리, 145문제), CA2 = 고2 2학기 2회고사(05 증가·감소·극대·극소 ~ 09 정적분의 활용, 140문제), PS1 = 고3 1학기 1회고사(확통 01 여러 가지 순열 ~ 04 확률의 뜻과 활용, 123문제), PS2 = 고3 1학기 2회고사(05 조건부확률 ~ 09 통계적 추정, 131문제). 단원마다 그림 문제 11~22개, 서술형 2개. 확통을 고3에 둔 것은 임시(2027 자이스토리는 고2 표기) — 형님 확인 필요.
- 원본: backup/w1/hx/ca01~ca09.py, ps01~ps09.py (U, TIP, TRAP, NOTE, NF, a(...)), 그림 도구 hxlib.py(gr 함수 그래프·signtab·grid_path·pascal·urns·seats·bars_p·normal·ztab·ptable·dice·coins·chips·starbar·arrows_map·ptree·venn_disjoint), 강의 vid_hx.py(수악중독 2022개정 미적분 I·확률과 통계 + 설레는 수학, 111개, 모두 퍼가기 허용 확인).
- 빌드: `cd backup/w1/hx && python3 build.py CA1` (CA2·PS1·PS2도). mxlib는 /home/claude/w1 심볼릭 링크 경로로 불러옴(`ln -s /home/user/amgissam-data/backup/w1 /home/claude/w1`).
- 올리기: `bash backup/w1/hx/publish.sh "메시지"` → 루트 tqd_CA1·CA2·PS1·PS2.js, sdx_hx.js, 데이터 전용 커밋(ours 병합), backup/w1/tskin/apply_hx.js·hx_block.js 생성 후 푸시. 현재 데이터 커밋 d16f5728b90da3f0e6f8947144525a8dbae28af3.
- 2026-12-20 14:26(KST) 스킨 반영 완료(형님 카카오 QR 로그인, c={sdx:1,tq:1,blk:1,lab:1,ch:1}, 데이터 @951f0d0e). 확통은 형님 OK로 '확률과 통계' 과목 버튼으로 고2 2학기(2-1·2-2)와 고3 1학기(1-1·1-2) 두 곳에 둠, 미적분Ⅰ은 고2 2학기 '수학'. 실제 사이트에서 영상·문제·그림 확인. 이어서 대수 스레드가 apply_al.js 적용 예정.
- 다시 반영하는 법: 스킨 편집 화면에서 raw apply_hx.js를 fetch+eval → c 확인(sdx·tq·blk·lab·ch) → `monaco.editor.getModels()[0].setValue(window.__ok)` → 적용. /*AMGI-HX*/ 블록, TQ 맵, sdx_hx.js 태그(sdx_mx.js 다음), 단원 라벨 정규식 앞에 `/^(CA|PS)[12]$/.test(cur)||` 추가, AMGI-VID의 CH에 sak(수악중독)이 없으면 추가. 영상은 실행 중 window.__amgiVID에 더함(대수 AL과 같은 방식, 같이 적용해도 충돌 없음).
- 확인: 실제 사이트 HTML에 apply_hx.js를 적용해 브라우저에서 띄워 봄 → 고2 2학기 1회고사·고3 1학기 2회고사에 '수학'이 생기고, 동영상 강의·문제·그림·분수 표시 정상.
- 참고: 지금 사이트의 라벨 정규식은 `/^(M[A-F]|LB|GZ)[12]$/`로 바뀌어 있어 대수 apply_al.js의 lab 치환(옛 `/^M[A-F][12]$/` 기준)은 0이 나올 수 있음 → AL도 slice(2)가 필요하면 같은 방식으로 앞에 붙이면 됨.
- 기출 보강(1차): 각 단원 끝 '# 기출 유형 보강' 묶음에 수능·모평·학평 빈출 유형을 새로 쓴 문제 3~4개씩(확통 32, 미적분Ⅰ 28) 추가, 정답은 파이썬으로 전수 검산.
- 남은 일: 스킨 반영 → 형님이 주는 학교 기출로 2차 보강.
## 2026-12-17 고등 수학 동영상 강의 (브랜치 claude/project-thread-uflwu0)
- 형님: "수학은 개념정리 필요 없고 무료 인강" → 고1 수학을 중등 수학처럼 '동영상 강의'만 있는 과목으로 추가. 고등 수학 문제는 아직 없음.
- 키: Q1 고1 1학기 1회(공통수학1 01~05: 다항식의 연산·항등식과 나머지정리·인수분해·복소수·이차방정식), Q2 1학기 2회(06~11: 이차방정식과 이차함수·여러 가지 방정식·여러 가지 부등식·경우의 수·순열과 조합·행렬), Q3 2학기 1회(공통수학2 01~04: 평면좌표·직선·원·도형의 이동), Q4 2학기 2회(05~08: 집합·명제·함수·유리함수와 무리함수). 19단원, 영상 129편.
- 영상: EBSi 정승제 '고1 수학 개념 끝장내기'(공식 채널, @EBS_i) 28 · 수학 훈련소 개념원리 공통수학1·2(22개정) 88 · 설레는 수학(@1200math) 단원 정리 13. oEmbed 129/129 퍼가기 확인, 실제 재생 확인.
- 파일: `backup/w1/hmv/` hmv_data.py(목록+TODAY 기본 문제), vid_tmpl.js(중등 템플릿 + 채널 ebsi·sel + VONLY), vid_data_mid.json(중등 영상 그대로), mk_hmv.py → hmv_block.js(/*AMGI-HMV*/: C.Q1~Q4, SD.Q*(notes만, qs 빈 배열), DATA['고1'][시험]['수학'], Q.Q*), vid_block.js(/*AMGI-VID*/ 전체 교체), apply_hmv.js.
- 반영: 편집 탭에서 raw.githubusercontent의 apply_hmv.js를 fetch+eval → c={hmv:1|2, vid:1} → setValue(window.__ok) → '적용'은 JS click이 안 먹어서 마우스로 클릭. 백업 window.__bakHMV. 스킨 적용 커밋 adfb65f.
- VONLY(Q1~Q4): 메뉴는 '동영상 강의' 하나만, '이 단원 문제 풀기' 숨기고 "이 단원 문제는 준비 중이에요" 표시. 다른 과목으로 가면 메뉴 원래대로(확인).
- 주의: SD[키].qs가 비면 첫 화면 TODAY quiz()가 멈춤 → Q 맵에 기본 문제(TODAY)를 넣어 해결. 나중에 고등 수학 문제 세트를 만들면 VONLY에서 빼고 qs/TQ 연결, TODAY는 지워도 됨.
- AMGI-VID를 다시 만들 때는 이 폴더의 mk_hmv.py로(중등 vid_data_mid.json + 고등) 만들어야 고등 영상이 안 빠짐.
- 제안(형님 확인 필요): 고등 수학 문제(자이스토리 공통수학1·2)는 별도 순서로.

## 2026-12-20 고2 대수 문제·강의 (브랜치 claude/project-thread-wc2p3c, e646l1 + uflwu0 위)
- 과목 키: AL1 = 고2 1학기 1회고사(지수·로그·지수함수와 로그함수·활용, AL01~AL04, 138문제), AL2 = 고2 1학기 2회고사(삼각함수·그래프·활용·등차등비·수열의 합·수학적 귀납법, AL05~AL10, 184문제). 단원마다 그림 문제 14~18개, 서술형 2개.
- 원본: backup/w1/al/al01~al10.py(U, TIP, TRAP, NOTE, a(...)), 그림 도구 alfig.py(plot·ucircle·tri·poly_fig·seqbox·dots 등), 강의 영상 vid_al.py(수악중독 대수 재생목록 중심, 86개).
- 빌드: `cd backup/w1/al && python3 build_al.py AL1` (AL2도 같은 방법). 고2 대수는 mxlib.NOGEN=True(오답 보기를 최대 2개까지만 같은 간격으로 보충, 엉뚱한 숫자 금지).
- 올리기: `bash backup/w1/al/publish.sh "메시지"` → 루트 tqd_AL1.js·tqd_AL2.js·sdx_al.js, 데이터 전용 커밋(ours 병합), 스킨 스크립트 backup/w1/tskin/apply_al.js 생성 후 푸시. 현재 데이터 커밋 54dbe796e732190f6757ee334694b93a80ab15c1.
- 스킨 반영(로그인 필요, 아직 안 함): 스킨 편집 화면에서 raw apply_al.js를 fetch+eval → 결과 c 확인 → `monaco.editor.getModels()[0].setValue(window.__ok)` → 적용. /*AMGI-AL*/ 블록, TQ 맵, AMGI-VID의 CH에 sak(수악중독), 단원 라벨 정규식에 AL[12] 추가.
- 다른 스레드: 미적분I·확통(키 CA1/CA2/PS1/PS2, 폴더 backup/w1/hx, 블록 /*AMGI-HX*/)과 같은 VID 방식 공유.
- 2026-12-20 기출 점수 검사·보강: 자이스토리 e북 단원별 '1등급 마스터'(수능·모평·학평 고난도) 유형과 비교해 빠진 유형 31문제를 각 al0X.py 끝 '# ---- 기출 보강' 아래에 새 숫자로 추가(AL1 155, AL2 202). 추가 유형: 거듭제곱근 조건·자연수 최소, 지수 대소, 상용로그 정수 부분 f(2n), 2ˣ=5ʸ=10ᶻ 보기, y=x 대칭 지수·로그 교점, 로그 부등식 개수, 부채꼴+반원, 원 굴리기, 삼각 부등식 정수 개수, 외접원 반지름 비, 등차 aₙaₙ₊₁ ≥ 0, 등차·등비 연계, Σ log 소거, 경우로 나뉜 귀납적 정의(수능형) 등.
- **2026-12-20 05:3x UTC 스킨 반영 완료**(apply_al.js @6df3efd, c={sdx:1,tq:1,blk:1,lab:1,ch:-1}, HX 적용 직후 순서대로). 실제 사이트 확인: 고2 1학기 1회·2회에 '수학' 버튼, 단원 칩 01~04·05~10, 자나기·만틀기·고기 문제와 그림, 동영상 강의(수악중독) 표시. 이전 스킨 값은 편집 탭 window.__bakAL2.
- 남은 일: 학교 기출(형님 자료)이 오면 같은 방식으로 한 번 더 검사.

## 2026-12-20 수학 서식: 거듭제곱근 지수·분수 지수 (브랜치 claude/project-thread-wc2p3c)
- 형님: "지수의 분수표현을 고쳐주고 루트위에 제곱근숫자 위치를 잘 잡아줘" → `backup/w1/mx/mxfmt.js` 수정.
  - `³√x`처럼 √ 바로 앞 위첨자(⁰~⁹ⁿᵐ)는 거듭제곱근 지수로 보고 `.amsq.amix` + `.ri`로 근호 왼쪽 위 갈고리 위에 배치.
  - `<sup>2⁄3</sup>`처럼 ⁄(분수 슬래시)는 수학 과목에서 작은 세로 분수 `.amfr.amsf`로 표시.
- 반영: MX 블록 안 mxfmt 부분만 바꾸는 `backup/w1/mx/apply_fmt.js`(@c973624) 실행 후 적용. 사이트 확인: 고2 1학기 1회 수학 자나기 amix 62개·amsf 19개 정상. 미적분·확통 데이터엔 해당 표기 없음.

## 2026-12-21 고1 공통수학 문제·강의 (브랜치 claude/project-thread-wn3ihf, se7h58 + wc2p3c 위)
- 키 CM1 = 고1 1학기(다항식의 연산·항등식과 나머지정리·인수분해·복소수·이차방정식) 178문제, CM2 = 고1 2학기(이차방정식과 이차함수·여러 가지 방정식·여러 가지 부등식·경우의 수·순열과 조합·행렬) 182문제. 단원마다 그림 문제 14~21개, 요점 그림 포함.
- 파일: backup/w1/hx/cmlib.py(행렬·조립제법·길·영역·i/ω 순환 등 그림 함수), cm01.py~cm11.py. build.py / vid_hx.py(hmv Q1→CM1, Q2→CM2 영상) / mk_skin_hx.py(CFG·PLACE CM1→고1 1-1, CM2→고1 1-2, 단원 라벨 정규식 `/^(CA|PS|CM)[12]$/`) / publish.sh 수정.
- 데이터 커밋 72e676303e84e9979c88283a481275688873f245, tskin/apply_hx.js·hx_block.js 갱신(0556d1b). 로컬 모의 적용 확인: 고1 1학기 → 수학 버튼, 핵심요점정리 영상+요점, 자나기·만틀기 그림 표시, 빈칸 숨김, "자이스토리" 문구 없음.
- 2026-12-21 스킨 반영 완료(형님 로그인). 실제 사이트: 고1 1학기 1회고사 → 수학 = CM1(01~05), 1학기 2회고사 → 수학 = CM2(06~11). (공통수학1 전체가 1학기 과목이라 2회고사에 뒷단원이 들어감.)
- 기출 보강: 자이스토리 2027 공통수학1 e북(book-sk.co.kr/upload/ebook/27acab/, 369쪽, 이미지 번호 = 책 쪽수, 차례 4~5쪽, 단원마다 '1등급 고난도 스토리') 유형을 참고해 각 cm0X.py 끝 '# ---- 기출 보강 (2026-12-21' 아래에 45문제 새로 씀(그림 16). CM1 202, CM2 203. 데이터 8dbd1f17, apply_hx @e7ee141 반영·사이트 확인 완료.
- 2학기 공통수학2 완료: 키 CN1(고1 2-1: cn01 평면좌표·cn02 직선·cn03 원·cn04 도형의 이동, 141문제, 그림 75) / CN2(고1 2-2: cn05 집합의 뜻·cn06 집합의 연산·cn07 명제·cn08 함수·cn09 유리식과 유리함수·cn10 무리식과 무리함수, 180문제, 그림 94). 그림 도구 hx/cnlib.py(cp 좌표평면, venn 색칠, nline 수직선). 각 단원 끝에 '기출 보강' 3문제(e북 27acac 1등급 고난도 쪽: A28 B55 C90 D126 E153 F178 G216 H252 I286 J309 유형 참고).
- 영상: vid_hx.py에서 hmv Q3→CN1, Q4는 제목으로 CN05~CN10에 나눔. mk_skin_hx 정규식 `/^(CA|PS|CM|CN)[12]$/`(옛 CM 정규식 자동 교체).
- 오답 바로잡기 번호(wr)는 1부터, 1 = 정답 칸. cm02·cm04·cm05·cm08에서 {1: …}로 잘못 쓴 것 고침(정답 칸에 오답 설명이 붙어 있었음).
- 데이터 259ce2ea, apply_hx @78c4fc6 스킨 반영·사이트 확인(고1 2학기 1회고사 → 수학 → 01 평면좌표 그림 문제 표시).
- 다음: 오늘의 10문제 CM/CN 미추가. 고1 수학 끝 → 다른 과목 순서는 위 계획대로.
- 문제 원문은 저장소에 넣지 않음(발문·수치·그림 새로 씀).

## 2026-12-21 고2 사회와 문화 단계 보강 (브랜치 claude/project-thread-dixwg8, wn3ihf 위)
- 고2 1학기 과목(윤리·사회와 문화·생명·지구·대수)은 모두 홈피에 있음 → 남은 1학기 일로 사회와 문화 Y1·Y2 단계 보강(인수인계 12-17 '다음' 항목).
- 자이스토리 사회와 문화 2027 e북(27adac, 이미지 번호 = 책 쪽 + 2) 단원 A~N 고난도·1등급 유형(연구 사례 분석, 부양비·노령화 지수 계산, 세대 간 이동 표, 빈곤선 계산, 성별 임금 그래프 등)을 참고해 새로 씀. 원문은 저장소에 넣지 않음.
- 파일: `backup/w1/soc/lv/Y01~Y14.py`(lv 'j'/'m'/'g' 지정, 도우미 `lv/_h.py`: J·M·G·KQ). mk_soc.py가 eth처럼 lv/를 읽어 맨 뒤에 붙임(기존 문항 id 그대로, 확인함).
- 결과: Y1 276→343(+67), Y2 278→321(+43), 새 문항 110개 중 그림 103. 단원별 자나기 11~23·만틀기 10~18·고기 8~11.
- 데이터 전용 커밋 @8fc25b806718c2c57421d4514033b24d9351432d. 스킨은 tqd_Y1·tqd_Y2·sdx_soc 주소 해시만 048bc85 → 8fc25b8로 바꿔 적용(편집 탭 window.__bakSOC1221 백업). 2026-12-21 사이트 확인: 1회 Ⅰ-1 자나기 18·만틀기 18·고기 10, 2회 Ⅳ-1 고기 10(세대 간 이동 표 그림 정상).
- 남은 일: 사회와 문화 기출(학평·모평·학교) 점수 검사, 오늘의 10문제 Y1/Y2.
- 2026-12-21 기출 점수 검사: 평가원 2027학년도 수능·9월 모평 사회·문화(suneung.re.kr 기출문제 게시판 zip → 브라우저에서 JSZip+pdf.js로 글자 추출, 원문은 저장소에 넣지 않음) 40문항을 홈피 문제·요점과 비교. 개념 기준 적중 약 85%(수능 20문항 중 완전 15·부분 3·없음 2). 빠진 것: 문화의 속성(총체성·학습성·공유성·축적성), 문화 이해 태도(자문화 중심주의·사대주의·극단적 상대주의), 세계화와 다국적 기업(보편 가치 확산 vs 정책 자율성), 사회 보장 수혜자 계산, 다단계 실험 설계, 자녀 기준 세대 간 이동 표, 중첩된 사회적 소수자.
- 보강: lv/Y02·Y10~Y14 끝 '# ---- 기출 보강' 9문제(_r=2로 앞 문항 id 유지) + Y10 요점 '▶ 문화 이해 태도와 문화의 속성 (통합사회 연계)'. Y1 344, Y2 329. 데이터 @54cc8a2a1268c8cd54f3376b11ded416c16f6bf2 스킨 반영·사이트 확인.
- 참고: 2026년 고2 학평은 통합사회 시험이라 2022 개정 사회와 문화 학평 기출은 없음. 남은 것은 학교 기출(형님 자료).
- 스킨 편집 화면에서 setValue만 하면 '적용' 버튼이 꺼져 있을 수 있음 → 편집기에 한 번 클릭 후 End·스페이스·백스페이스를 눌러 변경 표시 후 '적용'.

## 2026-12-21 중등 과학 중1~3 문제·요점 (브랜치 claude/project-thread-yysp61)
- 중등 과학 자이스토리가 없어 교과서(22개정) 단원 기준으로 직접 작성. 문제 원본 `backup/w1/msci/{A..F}NN.py`(_h.py: J/M/G 자나기·만틀기·고기, KQ 〈보기〉(항목 수만큼 ㄱㄴㄷ 선택지, KBn), SV 서술형, F 그림), 그림 도구 scilib.py(eth/lv의 socfig 확장).
- 키: SA/SB 중1, SC/SD 중2, SE/SF 중3 (1 = 1학기, 2 = 2학기 / 1·2 = 1회·2회). 단원 id 'S'+모듈(예 SD07). 모듈 A=중1 1학기, B=중1 2학기, C=중2 1학기, D=중2 2학기, E=중3 1학기, F=중3 2학기.
- 빌드: `cd backup/w1/msci && python3 mk_msci.py SD2 D07 D08 ...`(오류·그림 수 출력), 미리보기 `python3 pv.py D09` → /tmp/pv/D09_N.png. 반영: 저장소 루트에서 `bash backup/w1/msci/publish.sh "메시지"`(데이터 전용 커밋+ours 병합, 스킨 스크립트 갱신, 푸시, DATA 해시 출력).
- 스킨: 편집 탭에서 raw `backup/w1/tskin/apply_msci.js`를 **커밋 해시 경로**로 fetch·eval(브랜치 경로는 raw 캐시로 옛 파일이 올 수 있음) → window.__ok에 새 DATA 해시·AMGI-MSCI 1개 확인 → setValue → 적용 → alert Return.
- 같은 칸에 예전 과학 자료가 있으면 지우지 않고 뒤에 두고 이름을 '과학(이전 자료)'로 바꿔 탭으로 보인다.
- 현재(데이터 @216185f): 중1 428, 중2 1학기 271, 중2 2학기 212(1회 96·2회 116), 중3 328 → 1,239문제. 사이트 확인 완료.
- 기출 점검: /mnt/project-files 의 오투 600제·26년 중2 2학기 기말 모의고사 hwp를 olefile로 글자 추출(BodyText 레코드 tag 67)해 우리 문제에 없는 핵심어를 찾아 D08·D09·D11·D12 보강(니크롬선, 자석 인력·척력, ×자기장 힘 방향, 알루미늄 막대, 스피커, 실제 별 등급표, 은하 모양). 5709cd7d…hwp는 15개정(비열) 시험이라 제외.
- 그림 문제 보강(12-21): 8개 이하였던 A09·C13·C14·E01·E02·E03·E09·F08·F09를 12~14개로(각 5~7문제 추가, 이온 모형 전자 껍질 2·8·나머지로 수정). 중3 1학기 120, 2학기 1회 88, 2회 89, 중1 1학기 2회 139, 중2 1학기 2회 137.
- 오투 zip 대조(12-21): /mnt/project-files 의 22개정 중2-2 오투 zip 3개(요점정리·대단원평가·벼락치기)를 olefile로 글자 추출 → 우리 문제에 없는 말 찾기. 22개정 새 용어(작은창자=소장, 큰창자=대장, 숨관=기관, 숨관가지=기관지, 허파(꽈리)=폐(포), 토리=사구체, 허파순환, 콩팥겉질·속질·깔때기)를 요점에 [22개정 용어] 줄과 괄호로 함께 표기하고 소화·호흡 그림 이름표도 바꿈. 빠진 실험(시금칫잎 조각, 유리종 촛불, 비닐봉지 석회수, 껍질 고리 벗기기, 셀로판 튜브, 뷰렛 성분, 콩팥 단면, 도체·부도체·반도체, 대전열 표) 문제 추가.
- 그림 문제(12-21): 전 단원 14개 이상(64단원). scilib.cycle6(mono=True)는 화살표 색 없이(열 출입 정답 노출 방지). 데이터 @3834dfb, 스킨 반영·사이트 확인. 총 1,445문제(중1 491, 중2 549, 중3 405).
- 남은 일: 14개 단원을 15개로, 중1·중3 학교 기출 받으면 점수 검사.

## 2026-12-24 고2 국어: 화법과 언어 · 문학 (브랜치 claude/project-thread-hsn5by, 형님 "고2 국어 자이스토리 화법과언어 문학완성 정리해서 홈피올려줘")
- 자이스토리 「화법과 언어」·「문학 완성」 차례와 유형만 참고해 새로 씀(원문·그림은 저장소에 없음). 원본 `backup/w1/kor2/` E01~E12(화법과 언어), F01~F11(문학), 도우미 `_h.py`, 문학 그림 `_lit.py`.
- 키: KE1(1학기 1회)·KE2(1학기 2회) = 화법과 언어, KF1·KF2 = 문학. 문제 수 KE1 132 · KE2 164 · KF1 112 · KF2 123 = 531.
- 문학 지문: 고전과 저작권이 끝난 작품, 또는 새로 쓴 글. 저작권이 남은 현대 작품은 작품 정리만.
- 빌드: `cd backup/w1/kor2 && python3 mk_kor.py KE2 E06 … E12` → 미리보기 `python3 pv.py E11`(/tmp/pv) → `bash publish.sh "메시지"`(DATA 해시 출력). 주의: NOTE의 ▶ 제목에는 {{ }}를 쓰지 않는다(NFIG 제목과 맞지 않음).
- 옛한글: `fonts/oldhangul.woff2`(Noto Serif KR 일부, OFL) + `oldfont.js`. 첫가끝 자모가 있는 글에만 적용.
- 스킨: 편집 탭에서 raw `backup/w1/tskin/apply_kor.js`를 커밋 해시 경로로 fetch·eval → c={sdx:1,tq:1,lab:1,blk:1} 확인 → setValue(window.__ok) → 적용. 실제 사이트 복사본(390px 폭)으로 버튼·요점·3단계·오늘의 10문제·넘침 확인함.
- 기출 비교: 형님 자료(중세 국어 기말대비, 하늘고 2-1 기말 문학 문제)의 유형과 대조. 빠졌던 ㅎ 종성 체언·부사격/서술격 조사·8종성법·ㆍ의 소실·관형격 서술형(E11 7문제), 창작 구상·시어 비교(F02), 소설→시나리오 각색(F11)을 보강.
- 남은 일: 스킨 반영(티스토리 로그인 필요), 학평·모평·수능 국어와 문항별 점수 검사.
