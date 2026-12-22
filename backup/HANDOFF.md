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

## 2026-12-22 고2 대수 기출 보강 2차
- 형님 자료: 대수 단원별 평가원·교육청 기출 hwp 7개(125문항). 원문은 저장소에 넣지 않음(유형 분석용).
- 빠진 유형 35문항 새로 씀(각 al0?.py 끝 "기출 보강 2차"): 거듭제곱근 실근 개수, 근과 계수+로그, [log] 합, 상용로그 실생활, 평행이동 역함수, 로그 그래프 넓이, 절댓값 로그부등식, 일차함수 그래프+지수부등식, 삼각 방정식 실근 조건, 그래프 대칭, 내접원, 원에 내접하는 사각형, 넓이 비, 공통항, Sₙ→aₙ, 등차·등비 조합, Σ 지워지는 합, 주기 수열, 나머지 수열, 귀납적 정의 등.
- AL1 167문항, AL2 225문항, 오류 0. DATA 5cbbc5d, 스킨 스크립트 apply_al.js @0baf1d8.
- 보강 3차(같은 날): 형님 자료 대단원 평가 3·수준별 문제 18·중단원 평가 7 (원문 저장소 제외). 빠진 유형 50문항 새로 씀(al0?.py 끝 "기출 보강 3차"; 그림 4: 곡선-선분, sin x = x/4π, 세 원 외접, 원뿔 전개도).
- AL1 182, AL2 260, 오류 0. DATA 3a4cbc6, apply_al.js(backup/w1/tskin) @9c52e10. 2026-12-22 07:1x UTC 스킨 적용 완료(AMGI-AL·HX·MX 유지 확인). apply_al.js는 window.__ok만 만들므로 setValue(window.__ok) 후 적용 클릭.

## 2026-12-22 형님 다운로드 자료(1등급만들기·한끝 등 답지)와 비교해 고1 다섯 과목 보강 (브랜치 claude/project-thread-qury36)
- 방법: 받은 자료의 핵심어를 홈피 문제·요점과 대조 → 빠진 내용·유형만 새 문제(발문·선지·숫자 모두 새로 씀)와 요점 줄·그림으로 추가. 원문은 저장소에 넣지 않음.
- 결과(모두 사이트 반영·폰 폭 확인): 통합과학1 +101(@7f44ed4c), 한국사1 +69(@347e7c47), 통합과학2 +63(@d0d12f19), 한국사2 +57(@f9db3615), 통합사회2 +113(o1 320→409, o2 420→444).
- 파일: 통합과학 `isc/add/`·`isc/ids_*.json`, 한국사 `hs1q/z_*.py`·`hs2/z_*.py`·`ids_*.json`, 통합사회2 `so2/`(s01~s16.py 문제·ADD 요점 줄·NFIG 요점 그림, base_o1/o2.js = 보강 전 데이터, 고치지 말 것).
- **이미 올린 문항 id는 바꾸지 않는다**(학생 오답노트·기록이 id에 묶임). 한국사·통합과학은 ids_*.json이 지켜 주고, 통합사회2는 `o01_a0` 꼴로 s 파일 순서대로 번호가 붙으니 새 문항은 Q 맨 뒤에만 붙인다.
- **새 문항에는 lv(j 자나기·m 만틀기·g 고기)를 꼭 넣는다.** 별이 있는 과목에서 별 0~1개인 문항은 lv가 없으면 숨겨진다. 통합사회2는 별이 없는 과목이라 별을 붙이지 않는다(하나라도 붙으면 나머지가 숨겨짐).
- 올리기: `bash backup/w1/publish.sh 폴더 "루트 데이터 파일들" "메시지" [스킨 스크립트]` → 나온 HEAD의 tskin/apply_*.js를 스킨 편집 화면에서 실행 → setValue(window.__ok) → 적용. 통합사회2는 `so2 "tqd_o1.js tqd_o2.js sdx_so2.js"`, 블록 /*AMGI-SO2*/, 백업 window.__bakSO2.
- 지도: wfig.wmap은 바탕 나라를 따로 불러오므로 사이트에서 비어 보일 수 있음 → so2/_s.py의 region()처럼 바탕을 그림 안에 넣는다. Natural Earth 50m 파일은 /tmp/geo/countries50.geojson.
- 통합사회2 2회고사 요점 이름표가 '고1 한국사'로 잘못 나오던 것도 SO2 블록에서 고침.
