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

## 티스토리 로그인 (2026-12-17 확인)
- 형님 PC의 **Chrome(Claude in Chrome 확장)** 에 티스토리 카카오 로그인이 유지되어 있음 → `mcp__claude-in-chrome__*` 도구로 `https://amgissam.tistory.com/manage` 를 열면 바로 관리 페이지가 뜬다(로그인 불필요).
- Claude 데스크톱 앱 내장 브라우저는 클라우드 스레드에서 열리지 않았음(“browser pane is not available”). 티스토리 작업은 Chrome 확장으로 한다.
- 로그인이 풀려 있으면: 형님이 Chrome에서 https://www.tistory.com/auth/login → 카카오 로그인 → **로그인 상태 유지** 체크를 한 번만 해 주시면 됨. 비밀번호·인증코드는 Claude가 대신 입력하지 않는다.


## 2026-12-17 고1~3 전 과목 현황표 + 생명과학·지구과학 고2로 이동 (브랜치 claude/project-thread-aiquh4)
- 현황표 페이지: https://claude.ai/artifact/Hpjd7n59kcwHp1PuSoAMF6 , 데이터·집계 스크립트 `backup/status/` (status.csv, priority.csv, final.py, mk.py, README.md).
- **작업 순서 규칙(형님 지시 12-17): 과목마다 자이스토리 작업을 먼저 하고, 기출문제 작업(점수 검사·보강)은 그다음.** 1학기 먼저 끝내고 2학기.
- 추천 순서: 1단계 자이스토리 = 통합사회1(T 재제작 중) → 1학기 2회 통합사회 새로 → 통합사회2 o1 재제작·o2 요점그림·별 → 고2 생명·지구 자이스토리 보강 → 고3 윤리와 사상 보강 → 고2 2학기. 2단계 기출 = 통합과학 N/P, 통합사회, 한국사2 J1(1등급만들기 510제), 고2 사문·윤리·생명·지구. 3순위 = 고3 생명·지구 수능형, 오늘의 10문제 새 키 18개, 새 선택과목, 고3 2학기.
- **생명과학(LS1/LS2)·지구과학(Z1/Z2) 고3 → 고2 1학기 1회·2회로 이동(형님 "오키" 12-17).** 고3에는 나중에 수능형(자나기·만틀기·고기) 문제를 새로 둔다. 스킨의 /*AMGI-BIO*/·/*AMGI-GEO*/ 블록 줄에서 '고3'을 모두 '고2'로 바꿔(각 11곳: C.g·short·title, DATA['고2'], GRADES) 적용. 이전 스킨 값은 편집 탭 window.__bakMOVE1217. 사이트 확인: 고2 1학기 1회 윤리·사문·지구과학 7·생명과학 8단원, 2회 윤리·사문·지구과학 7·생명과학 7단원 / 고3 1학기는 윤리와 사상만.
- **주의**: apply_bio.js·apply_geo.js를 다시 돌릴 때는 이 브랜치의 `backup/w1/tskin/apply_bio.js`, `apply_geo.js`(EB 안 고3→고2로 고친 판)를 써야 고3으로 되돌아가지 않는다. 버튼 켜기(c.btn) 부분은 고3 그대로(고3 윤리와 사상 때문에 필요).
- **자이스토리 e북(수경출판사, book-sk.co.kr, 형님 크롬 로그인)은 국·영·수·과·사 전 과목 있음(형님 12-17).**
- **고2 2학기 과목(12-17 결정, 형님은 학교 편성을 모름 → 기준으로 정함)**: 세계시민과 지리·세계사·물리학·화학. 근거: 2022 개정 일반선택 사회 4(세계시민과 지리·세계사·사회와 문화·현대사회와 윤리)·과학 4(물리학·화학·생명과학·지구과학), 기본 4학점·학기 단위 편성(경기도교육청 편성·운영 기준) → 1학기 4과목 외 나머지 4과목. 옛 고2 2-2 p·r·b(요점만)는 새 과목 넣을 때 정리. 1학기 다 끝난 뒤 진행.
- 국영수(뒤 순서, 4순위): 수학은 개념정리 대신 무료 강의 영상([고등 수학 무료 강의 넣기] 스레드, 고1 공통수학부터 진행 중). 국어(문법·고전시·현대시 개념)·영어(수능 단어·숙어·어법)는 사회·과학 1학기 끝난 뒤 하는 안, 형님 확정 대기.

## 2026-12-17 고2 생명과학·지구과학 자이스토리 단원 구성으로 새로 만듦 (브랜치 claude/project-thread-xa3pow)
- 형님 "아니 만들어줘", "오키 그림 잘그리고". 예전 LS1/LS2/Z1/Z2(교과서 목차)는 오답노트 보존용으로 스킨 TQ·C에 그대로 두고, 새 키로 교체: DATA['고2']['1-1'] 생명과학=LB1, 지구과학=GZ1 / ['1-2'] LB2, GZ2.
- 시험 범위(쪽수 균형, 보통 학교 기준): 생명과학 1회 A~J(Ⅰ 생명 시스템 ~ Ⅱ-J 사람의 신경계), 2회 K~R(항상성 ~ Ⅲ 유전과 진화). 지구과학 1회 A~H(Ⅰ 대기와 해양 ~ Ⅱ-H 지질 시대), 2회 I~Q(마그마와 화성암 ~ Ⅲ 우주). 외계 행성 문제는 e북 목차에 없어 뺐다.
- 소스: backup/w1/xs/ (LB01~LB18.py, GZ01~GZ17.py, xlib.py 공용 도우미, xfig.py 새 그림, georx.py 옛 단원 나누기 기준, mk_xs.py 빌드, pv.py 미리보기, mk_skin.py, publish.sh).
  - 빌드: `cd backup/w1/xs && XS_SUBJ=bio python3 mk_xs.py LB1 LB01 … LB10` (LB2 = LB11~LB18), `XS_SUBJ=geo python3 mk_xs.py GZ1 GZ01 … GZ08` (GZ2 = GZ09~GZ17) → out/
  - 올리기: `bash backup/w1/xs/publish.sh "메시지"` (루트 tqd_LB1/LB2/GZ1/GZ2.js·sdx_xs.js, 데이터 전용 커밋 + ours 병합, tskin/apply_xs.js 생성, 푸시). 편집 탭에서 raw.githubusercontent의 **커밋 해시 주소**로 apply_xs.js fetch+eval (브랜치 주소는 캐시로 옛 파일이 올 수 있음) → c 확인 → setValue(window.__ok) → 적용.
  - 블록 /*AMGI-XS*/ (AMGI-BIO·GEO 뒤, AMGI-HOOK 앞). 단원 번호 라벨은 /^(M[A-F]|LB|GZ)[12]$/면 uid.slice(2).
- 현재 데이터 @91b7bedd5d616b2b44ed1622da517dae803d4868. 문제 수: LB1 379·LB2 385·GZ1 418·GZ2 260. 단원마다 자나기 ≥10·고기 ≥8, 그림 문제 14~48, 요점 그림 2~12(이름 붙은 그림).
- 사이트 확인: 고2 1학기 1회·2회 생명과학·지구과학 단원 목록, 요점 그림, 자나기·만틀기·고기, 오늘의 10문제(새 문제 나옴) 확인.
- 다음: 기출 점수 검사(형님 학교 기출 자료 필요).
