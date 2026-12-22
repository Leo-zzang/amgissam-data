# 2026-11-30 스킨 용량 정리
- 스킨 HTML이 약 1MB에 가까워져 적용이 안 됨 → 새 과목 데이터(SD/LY)를 외부 파일 images/sdx.js 로 분리
- sdx.js = window.SDX{s,c,o,j,v,x,y,z} + window.LYX (스킨: <script src=".../images/sdx.js?v=1">)
- 새 과목 추가: 로컬에서 sdx.js 다시 만들어 업로드 → 스킨의 ?v= 번호 올리기 (캐시)
- 키: s 중2과학, c 고1통과, o 고1통사, j 고1한국사 일제, v 중2도덕, x 중2기가, y 중1과학, z 중1사회
- 2026-12-01 추가: p 고2 사회와 문화(Ⅳ~Ⅴ, p01~p06), r 고2 현대사회와 윤리(Ⅳ~Ⅵ, r01~r06), b 고2 생명과학(Ⅱ-3~Ⅲ, b01~b06) — 각 단원 20문제 + 빈칸(LYX)
  · 원본: g2_notes.py, g2_qp.py, g2_qr.py, g2_qb.py
  · 2026-12-01 19:30 반영 완료: sdx.js 업로드(?v=6), GRADES·DATA에 고2 추가, C.p/C.r/C.b(nosong), 첫 화면 고2 버튼 활성화 (백업 localStorage amgiSkinBackupG2)
- 2026-12-01 20:00 중1 국어 출판사별(2회고사=3·4단원) 9종 추가: a 천재노미숙, d 천재정호웅, e 미래엔신유식, f 미래엔민병곤, g 비상박현숙, i 비상박영민, l 지학사서혁, q 창비이도영, t 해냄강양희 (노트 id K{교과서}{단원}{소단원})
  · 원본: k1_mod.py(개념 모듈), k1_build.py → k1_data.json / 스킨: C.a~C.t, DATA['중1']['2-2'] 추가, 스크립트 sdx2.js?v=1 (sdx.js는 미사용) / 백업 localStorage amgiSkinBackupK1
  · 동아(남궁민) 1-2 목차 못 찾아 보류
- 2026-12-01 20:00 중1 2학기 1회고사 국어 비상 2종: G 박현숙(1·2단원, L0xx), I 박영민(1·2단원, L1xx) → DATA['중1']['2-1'] / sdx3.js?v=1
  · 과목 버튼: '국어 ▾' 하나로 묶고 누르면 출판사 버튼 줄 표시(이름이 '국어 '로 시작하는 과목 자동 묶음, 마지막 선택 LS amgi-kpub) / 백업 amgiSkinBackupK2
  · 원본: k1_mod2.py(성장·진솔·요약·정보글 추가), k1_build1.py
- 2026-12-02 고1 통합사회1(2022 개정) 1학기 1회고사 Ⅰ~Ⅲ: 키 T, 노트 T01~T07(소단원 7개) 각 20문제 + 빈칸 → sdx4.js(= sdx3 + T)
  · 원본: ../ts1/t1_notes.py, t1_q.py / 스킨 추가분 ../ts1/t1_skin.json (C.T 정의 + DATA['고1']['1-1'] 통합사회)
  · 노래 가사: ../ts1/suno_t01~03.md (통합사회 1회고사 15곡 계획 중 1~3)
- 2026-12-02 14:55 스킨 적용: sdx4.js(키 T 통합사회1 1회고사), C.T + DATA['고1']['1-1'] 통합사회, 한국사16 영상 sDqJOkIxV-Q, 중2 2-2 역사 화면에 연대표 버튼 5개.
  · 스킨 파일: amgi_tl.html(휴대폰 연대표, 그림 base64 내장), amgi_tl_world/korea.pdf(A4 글자+빈칸), amgi_tl_world_pic/korea_pic.pdf(그림 연대표). 원본 /home/claude/tl
  · 스킨 파일 총용량 20MB 한도 도달 — 안 쓰는 sdx.js·sdx2.js·amgi_timeline.html 삭제 필요(형님 허락 대기).
  · 백업: localStorage amgiSkinBackupTL. 적용 시 alert을 덮어써야 탭이 안 멈춤(window.alert=…).
  · 14:58 sdx.js·sdx2.js·amgi_timeline.html 삭제 완료. sdx3.js 미사용(삭제 후보).
- 2026-12-03 18:30 고1 2학기 1회/2회 분리 + 심화문제 버튼 + 문제풀이 흰 시험지(나눔명조)
  · 스킨 코드: /*AMGI-SPLIT*/ (let mode 앞) — SD/C에 c1(c01~06)·c2(c07~16)·o1(o01~08)·o2(o09~16) 생성, DATA['고1']['2-1']=통합사회 o1·통합과학 c1, ['2-2'] o2·c2
  · /*AMGI-HARD*/ 심화문제 버튼(문제풀이 옆, HARD 맵에 있는 과목만 표시): HARD={c1:hard_c1.html,c2:hard_c2.html,o2:hard_o2.html,o1:''(준비 중)}
  · /*AMGI-EXAMPAPER*/ CSS (#pquiz 흰바탕·검정·나눔명조, .modes.m5)
  · 스킨 파일 images/hard_c1.html, hard_c2.html, hard_o2.html (원본 ../hardweb, 시험지 스타일)
  · 백업 localStorage amgiSkinBackupHard. 심화 추가 시 hardweb 파일 갱신 후 같은 이름으로 재업로드, o1 생기면 HARD.o1 채우기
  · 12-03 19:55 AMGI-QZ2: 문제풀이 버튼색 남색(#3f5f95), 문제번호 .qn, 보기 굵게, 인쇄버튼 우상단, 과목 클릭 시 modes 위로 스크롤(900ms), .panel min-height, m5는 보이는 버튼 5개일 때만 (백업 amgiSkinBackupQZ2)
  · 12-03 20:05 2회고사 심화 통합본 업로드: hard_o2.html(통사2 Ⅲ-3~Ⅴ 40문제 = t2_hard_2b 25 + t2_hard_iv 15), hard_c2.html(통과2 06~13 40문제 = tg2_hard_ii1 15 + tg2_hard_ii2 25). 빌드: hardweb/mkgen.py. HARD 맵 ?v=2 (파일 갱신 시 v 올리기)
  · 12-03 20:10 AMGI-QZ3: 문제풀이 버튼 흰색+금테(#c9a227)+그림자, 모든 테두리 금색, 인쇄버튼 작게(11px), 그만하기 밑줄 제거, 진행바 금색 (백업 amgiSkinBackupQZ3)
  · 12-03 20:12 AMGI-QZ4: 문제 푸는 중(.qcard 있을 때) 메뉴 버튼줄(.modes) 고정 해제 → 문제 위에 안 겹침 (백업 amgiSkinBackupQZ4)
  · 12-03 20:15 오답노트 '오답만 풀기'(#wgo)·'목록 보기'(#wls)도 흰색+금테로 (QZ4 블록)
  · 12-03 20:18 AMGI-QZ5: 메뉴 버튼(핵심요점정리 줄) 누르면 항상 그 줄이 화면 맨 위(헤더 아래 70px)로 스크롤, #modesAnchor 기준 (백업 amgiSkinBackupQZ5)
  · 12-03 20:25 AMGI-QZ6: 문제 푸는 중 메뉴줄·학년/시험/과목 줄 숨김, 문제 영역 화면 폭 가득(.wrap max-width 해제), 시작 시 문제 맨 위로·그만하기 시 메뉴줄 위로 스크롤, 과목 클릭 스크롤은 #modesAnchor 기준 (백업 amgiSkinBackupQZ6)
  · 12-03 20:30 PC(900px 이상)에서는 문제 푸는 화면 폭 880px 가운데 정렬, 휴대폰은 화면 가득 유지
  · 12-03 20:38 심화 페이지 3개에 '✕ 나가기' 버튼(오른쪽 위 고정, 창 닫기→안 되면 amgissam.com으로). mkgen.py add_exit. HARD ?v=3
  · 12-03 20:45 AMGI-TOP: 스크롤 위치를 고정 70px 대신 화면 맨 위 고정 헤더 높이로 자동 계산(__amgiTop, 헤더 없으면 6px). 휴대폰에서 버튼줄이 맨 위에 딱 붙도록 (백업 amgiSkinBackupTop)
- 2026-12-03 23:10 중2 수학 2학기 2회고사(닮음의 활용~확률): 키 M, 노트 M01~M06, 단원당 20문제(120) + 빈칸 62 → sdx5.js(= sdx4 + M), 심화 60(hard_m2.html, 단원당 10). 스킨: sdx4→sdx5 ?v=1, split 블록에 C.M + DATA['중2']['2-2']['수학'], HARD.M, 중2 카드 문구에 수학. 백업 localStorage amgiSkinBackupM2 (오래된 백업 2~8, 20~23 정리). 원본 m2/m2_notes.py, m2_q.py, m2_hard.py
  · sdx4.js는 이제 미사용(삭제 후보, 형님 허락 필요). 스킨 용량 20MB 한도 주의.
  · 2026-12-03 23:10 형님 허락으로 스킨에서 sdx4.js 삭제 완료. 남은 sdx3.js(1.1MB)는 미사용 삭제 후보.
- 2026-12-03 23:30 중2 수학 그림 추가: 개념 문제 제거(기본 24문제·심화 5문제를 계산·도형 문제로 교체), 문제 그림 61개(기본) + 34개(심화), 해설 그림(보조선·닮은 삼각형 색칠·답 빨간색). figlib.py/figs.py/specs.py → figs.json.
  · sdx6.js = sdx5 + window.MFIG(문제→[문제그림,해설그림]). 스킨 /*AMGI-MFIG*/ (HARD 줄 뒤): #pquiz MutationObserver로 h3 아래 그림, #qx2 해설에 그림 + '→' 줄바꿈. hard_m2.html?v=2(그림 포함). sdx5.js 미사용(삭제 후보).
  · 2026-12-03 23:28 형님 허락으로 sdx3.js·sdx5.js 삭제. 현재 데이터 파일은 sdx6.js 하나.
- 2026-12-04 00:00 중2 수학 난이도 상향(형님: "너무 쉬워"): 기본 120문제 → 학교 시험 중·상 2단계 문제로 전면 교체, 심화 60 → 학교 시험 고난도(보조선·넓이비·복합) 전면 교체. 제곱근(√) 답 제거(중3 범위). 그림 기본 67 + 심화 38(figs2.py, specs.py).
  · sdx7.js(?v=1) + hard_m2.html?v=3 적용·확인. sdx6.js 미사용(삭제 후보). 내일: 기출비(cafe.naver.com/michiexam) 참고해 유형·난이도 점검(원문 복제 금지, 새 문제로).
  · 2026-12-04 00:02 형님 허락으로 sdx6.js 삭제. 현재 데이터 파일은 sdx7.js 하나.
- 2026-12-04 13:32 형님 기준: 개념문제 제외는 수학만. 암기과목은 개념 물어도 되나 기출처럼(자료해석·비교·ㄱㄴㄷ·사례). 기출 확인 후 문제+빈칸 전면 개편(지금은 수준 이하).
- 2026-12-04 13:33 형님: 문제를 기초문제 / 예상기출문제 / 심화문제 3단계로 분류. 홈페이지 문제 메뉴도 3개로.
- 2026-12-04 14:16 형님 자료 업로드: 통합사회 기출분석문제집(문제 dec9feed 144p+해설 74e2c1cf 72p), 통합과학 미래엔 평가문제집(02f106c3 196p 스캔), 해설(5c9ec25a 84p), 1등급만들기 통합과학 2학기(99p), 손필기 PDF(b381b159 14p)+노트 이미지 9장(01산화환원~15신재생), 2021 공항고 중간(2015과정, 참고만). 복사본 /home/claude/gc, /home/claude/gk. 유형·난이도 분석용, 원문 복제 금지.
- 새 문제 데이터: /home/claude/w1/tq/{key}.py (tier b=기초 e=예상기출 h=심화)
- 2026-12-04 15:00 통합사회2 2회고사 단계별 문제 tq_o2.html(?v=1) 업로드: o09~o13 각 40문제(기초10/예상기출20/심화10, 서술형2). 생성기 ../tq/tqgen.py, 데이터 ../tq/o09~o13.py. 스킨 /*AMGI-TQ*/ (AMGI-MFIG 앞): HARD에 TQ 덮어쓰기 + 심화문제 버튼 이름 '단계별 문제'. 백업 amgiSkinBackupTQ. 갱신 시 tq_o2.html 재업로드 + ?v 올리기.
- 형님 추가 자료: 중2 수학 참고 PDF(51e8b355, 136p → /home/claude/gk/m2_ref.pdf), 마더텅 통사2 PDF(26873462, 글꼴 인코딩 문제로 읽기 불가)

## 2026-12-04 통합사회2 2회고사 단계별 문제 완성
- tq_o2.html: o09~o16 8단원 × 40문항(기초10/예상기출20/심화10, 서술형 2) = 320문항, [정답] 일치 검사 0오류
- 업로드 images/tq_o2.html (322.8 kB), 스킨 AMGI-TQ → tq_o2.html?v=2 적용 확인
- 다음: o2 빈칸 넣기 개편 → 통합과학2(c07~c16)
- 16:05 빈칸 개편 o09~o16(원본 lyx_o2.py, 단원당 17~22줄, ▶핵심/구분/계산/서술형) → sdx8.js 생성(= sdx7 + 새 LYX). 업로드·스킨 sdx7.js→sdx8.js 교체는 크롬 연결 끊겨 대기 중.
- 17:xx sdx8.js 업로드·스킨 sdx7.js→sdx8.js?v=1 적용 확인(빈칸 o09~o16 새 버전 노출). 백업 localStorage amgiSkinBackupLYX. sdx7.js 미사용(삭제 후보, 허락 필요). 스킨 용량 약 19.5/20MB.
- 통합과학2 단계별 문제: tq/c07.py, c08.py, c09.py 완료(각 40). tqgen.py에 c2 키 추가 → tq_c2.html
- 16:25 형님 허락으로 sdx7.js 삭제. 현재 데이터 파일은 sdx8.js 하나.
- 2026-12-04 17:0x 통합과학2 2회고사 단계별 문제 완성: tq/c07~c16.py(각 40, 총 400) → tq_c2.html 업로드, 스킨 AMGI-TQ: {o2:'tq_o2.html?v=3', c2:'tq_c2.html?v=1'} 적용·확인. 백업 localStorage amgiSkinBackupTQ2.
  · tqgen: c2 키 추가, ' – ' 들어간 짝짓기 선지는 회전 허용, 해설의 곱셈 ×는 빨간 표시 안 함(fmtEx 수정). o2도 재빌드(v=3).
  · 참고 자료: 미래엔 통합과학2 평가문제집(02f106c3) 유형만 분석, 문제는 모두 새로 작성.
- 다음: c2 빈칸(LYX c07~c16) 개편 + 핵심요점정리에 형님 필기 이미지 반영.
- 17:00 통합과학 c07~c16 빈칸 개편(원본 lyx_c2.py, 형님 필기 08/09·11·13·15 반영) → sdx8.js 같은 이름으로 교체 업로드, 스킨 sdx8.js?v=2 적용·확인. 이전본 백업 tskin/sdx8_v1_backup.js(로컬).
- 19:0x 형님 "다 지우고 새로 만들어줘" → 2회고사 o09~o16, c07~c16의 문제풀이(SDX.qs, 단원당 20) 전부 새 문항으로 교체(qs_o2a/b.py, qs_c2a/b.py, 360문항), 핵심요점정리(notes pts/memo)를 새 빈칸 내용 기준으로 교체. sdx8.js 교체 업로드, 스킨 sdx8.js?v=3. 이전본 sdx8_v2_backup.js(로컬).
- 20:xx 통합과학 1회고사(c01~c06) 완성: tq/c01~c06.py(각 40, 240문항) → tq_c1.html 업로드, 스킨 TQ에 c1:'tq_c1.html?v=1' 추가. 빈칸(lyx_c1.py)·핵심요점정리·문제풀이(qs_c1.py 120문항) 교체 → sdx8.js?v=4. 백업 sdx8_v3_backup.js(로컬). 형님 필기(01 산화환원, 02 산과염기, 03 중화, 05 지질시대) 반영.
- 21:0x 형님 지시: 문제풀이 버튼 삭제 → 기본·예상기출·심화 3버튼(홈페이지 안에서 쭉 스크롤, 다음 버튼 없음), 오답 세 단계 통합 저장. 스킨 /*AMGI-TQ3*/ (AMGI-TQ 대체, 원본 tskin/tq3_block.js, 스킨 파일 images/tq3_block.js 참고본), 데이터 images/tqd_o2.js·tqd_c1.js·tqd_c2.js. localStorage 키: tq3-u-/tq3-d-/tq3-w-{과목}. 백업 localStorage amgiSkinBackupTQ3.
  · 적용 과목: o2, c1, c2. o1·중학 과목은 아직 예전 방식 → 같은 형식으로 순차 전환(형님: 모든 시험 통일).
- 22:xx 고1 한국사2 2학기 2회고사(K06~K11) 완성: tq/K06~K11.py(각 40, 240문항, 1등급만들기 한국사2 해설로 사실 대조) → tqd_K2.js(TQD["K"]). 핵심요점정리·빈칸 lyx_K2.py → sdx8.js SDX.K/LYX K06~K11. 스킨 /*AMGI-K2*/(C.K 과목명 '한국사2', DATA 고1 2-2 '한국사2'=['K','h'](h=암기송 15곡 탭), 2-1 '한국사2'=['j'], '한국사'·'한국사 일제강점기' 항목 제거), TQ 맵에 K 추가. 백업 localStorage amgiSkinBackupK2, 로컬 sdx8_v4_backup.js.
  · 주의: 스킨의 sdx8 버전이 v=2로 되돌아가 있던 것 발견(이전 v=3·v=4 편집이 덮어써짐) → v=6으로 올림. 앞으로 스킨 편집 전 현재 값을 먼저 확인할 것.
  · tqgen: '→' 순서형 선지와 '4·19 혁명'처럼 숫자로 시작하는 이름 선지도 회전 허용(정답 번호 고르게).
- 2026-12-05 16:30 중2 과학 2학기 2회고사(Ⅶ·Ⅷ, S06~S12) 완성(배포 대기): tq/S06~S12.py(각 40, 280문항, sfix.arrange로 고정 보기 정답 분산) → tq_S2.html, tqd_S2.js(TQD["S"]). 핵심요점정리·빈칸 lyx_S2.py → sdx8.js SDX.S(notes 7 + qs 70)·LYX S06~S12 (백업 sdx8_v5_backup.js). 스킨 블록 s2_block.js(/*AMGI-S2*/: C.S, DATA 중2 2-2 과학=['S'], 2-1 과학=['s'] 이전 자료). 적용 방법: tqd_S2.js·sdx8.js 업로드 → 스킨 HTML에 s2_block을 /*AMGI-TQ3*/ 앞에 삽입, TQ 맵에 S:'tqd_S2.js?v=1', sdx8.js?v=6→7. 로컬(/tmp/home_test.html) 시험 통과. 티스토리 로그아웃 상태라 배포 못 함(형님 로그인 필요). 참고 자료: 중학과학2 HWP 32개(sci2/hwp/*.txt, hwptxt.py로 추출).
- 2026-12-06 14:1x 중2 과학 2회고사 배포 완료. 스킨 20MB 한도 초과로 sdx8.js는 GitHub로 이전: 저장소 Leo-zzang/amgissam-data(공개, /home/claude/amgissam-data), 스킨 src = https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@<커밋해시>/sdx8.js (현재 94481812…). 갱신: 저장소에 커밋·푸시 → 스킨의 @해시를 새 커밋으로 교체(태그 푸시는 프록시에서 막힘). tqd_S2.js는 티스토리 images에 업로드됨(저장소에도 사본). 백업 localStorage amgiSkinBackupS2, amgiSkinBackupGH. 옛 tq_o2/c1/c2.html 삭제는 형님 허락 받았으나 이번엔 불필요해 보류. 실제 사이트 확인: 핵심요점정리·기본문제·SDX.S 7/70·LYX S06~S12 정상.
- 2026-12-06 14:25 가비아 DNS(amgissam.com): 형님 허락으로 A @ 27.0.236.139 삭제(원래 www 없는 주소는 인증서 오류로 안 열렸음). 가비아 포워딩은 www까지 A 121.254.178.231로 바꾸려 해서 저장 안 하고 취소. 현재 레코드: CNAME www → host.tistory.io. 만 남음(홈페이지 정상). 되돌리려면 A @ 27.0.236.139 다시 추가. 대안: GitHub Pages로 apex → www 리다이렉트(형님 Pages 켜기 필요).
- 2026-12-06 15:40 홈페이지 활성화 1차: 구글 애널리틱스 G-GZ6LGTZQKN(<head> 바로 뒤 gtag), 의견 설문지(구글폼 FORM 링크, 응답은 형님 구글폼 '응답' 탭), 스킨 /*AMGI-HOOK*/(TQ3 앞, window.__amgi={cur,setMode,img}), plus_block.js(GitHub amgissam-data, jsDelivr @커밋해시로 <head>에 defer 로드): 💬의견 버튼(왼쪽 아래), 📅 시험 D-day(학생이 날짜 입력, #nowt 옆), 🎯 오늘의 10문제(날짜+과목 시드, TQ 과목은 틀리면 오답노트 저장, 나머지는 SDX.qs), 📕 복습할 문제 N개 버튼, 인쇄 꼬리말 QR(utm_source=print). 주의: 홈 화면 CSS가 body 직속 요소를 숨김 → #amfb#amfb 식으로 우선순위 올림. PM 맵(plus_block)과 TQ 맵(스킨) 둘 다 갱신할 것. 홈화면 추가(showInstall)는 원래 있음.
- 2026-12-06 16:00 중2 수학 2학기 2회고사(키 M) 통일 형식 전환: tq/mk_M2.py → tqd_M2.js(240 = 단원당 기본10[m2/m2_basic.py 새로 60] + 예상기출20[m2_q] + 심화10[m2_hard, 마지막 2개 서술형]), 문제·해설 그림(figs.json + m2_basic fig), 정답 분포 균등 회전. GitHub(amgissam-data)에 두고 스킨 TQ 맵 M:'https://cdn.jsdelivr.net/gh/...@커밋/tqd_M2.js', TQ3 load가 http 주소면 IMGBASE 생략하도록 수정. 참고: 개념플러스유형 2-2 교사용부록(유형·난이도만 참고). 핵심요점정리·빈칸(SDX.M, LYX)은 예전 것 → 통일 형식(17~21줄)으로 개편 필요.
- 2026-12-06 엔딩 크레딧 마지막 4.5초에 '문제로 확인! www.amgissam.com' CTA 카드 추가(endcred.html #cta, 백업 endcred_pre_cta.html). 앞으로 만드는 영상부터 적용.
- 2026-12-06 17:00 활성화 2차: 구글 서치콘솔 등록(애널리틱스로 소유 확인, sitemap.xml 제출 성공 26페이지, 홈 이미 색인됨, /rss는 가져올 수 없음 상태). 네이버 서치어드바이저는 브라우저 도구에서 접속 차단 → 형님 직접(메타태그 받으면 스킨 <head>에 넣기). 블로그 새 글 3개 공개 발행(posts/mkpost2.py, batch2.json: 중2 과학 Ⅶ, Ⅷ, 중2 수학) — 티스토리 에디터가 <svg> 제거하므로 그림 문제는 글에 넣지 않음. 유튜브 설명란 홈페이지 링크에 utm(utm_source=youtube&utm_medium=desc&utm_campaign=영상ID) 일괄 변경 진행(Studio 탭 iframe 루프, window.__utmRes). 홈페이지 링크가 없는 영상(nourl)은 별도 추가 필요.
- 2026-12-06 18:05 중2 역사 과목 분리: /*AMGI-HIST*/(HOOK 앞) DATA 중2 2-2 '역사'(m) → '역사① 세계사'(w) + '역사② 한국사'(k), C.w/C.k name·short 변경. /*AMGI-HIST2*/(SPLIT 앞) SD.w/SD.k = SD.m에서 w·k 접두어로 분리, C.w/C.k eps n을 'w01'/'k01'로. renderNotes의 lab/sub 조건에 w·k 추가. 실제 사이트 4개 메뉴 모두 확인. 남은 일: 홈페이지 세계사는 7곡(요점 8)만 있음(유튜브 역사① 17곡), 오늘의 10문제는 w/k 데이터가 스킨 내부 SD라 '준비 중'으로 나옴.
- 2026-12-06 중2 역사① 세계사 2학기 2회고사(W09~W17, 360문제) 배포 완료. hist/W??.py → mk_hist.py → tqd_W.js(저장소 @14cf83da), sdx8.js에 SDX.W·LYX W09~W17 추가(@677fbc45), plus_block PM에 W(@f4333fee). 스킨: /*AMGI-W*/ 블록(C.W, 암기송 09~17 yt/ytimg 연결)을 /*AMGI-HOOK*/ 앞에, HIST 블록 '역사① 세계사'=['W','w'], TQ 맵 W 추가. 백업 window.__bakW(편집 탭). 실제 사이트 확인: 요점정리·기본·예상기출·심화·빈칸·암기송·오늘의 10문제 정상.
- 2026-12-06 22:xx 중2 역사② 한국사 2학기 2회고사(H08~H17, 400문제) 완성: hist/H??.py → tqd_H.js, sdx8.js SDX.H·LYX H08~H17 (저장소 @4addc4ca, W 정답 분산 재빌드 포함), plus_block PM H 추가(@bf15a386). mk_hist.py: 정답이 맨 앞이 아니면 wr에 없는 번호를 정답으로 인식, 순서 나열 보기도 정답 위치 분산. 요점정리 줄 정렬·▶ 소제목·W/H 라벨 수정은 티스토리 로그아웃으로 미적용 → 로그인 후 tskin/apply_pending.js를 편집 탭에서 실행(카운트 확인) 후 monaco setValue(window.__ok) + 적용. h_block.js = C.H(암기송 08~17 연결), DATA 역사② 한국사=['H','k'].
- 2026-12-06 23:xx 고1 옛 형식 3개 시험 3단계로 개편: T01~T07(통합사회1 1학기 1회, 280), o01~o08(통합사회2 2학기 1회, 320), j01~j06(한국사2 2학기 1회, 240). hist/*.py → tqd_T/o1/j.js, sdx8.js SDX.T·SDX.o(o01~o08 교체)·SDX.j·LYX 교체 (저장소 @763be592), plus_block PM T/o1/j (@aa7306ef). 스킨 적용은 로그인 후 tskin/apply_pending.js (sdx8·plus 해시, TQ 맵 W·H·T·o1·j, AMGI-H 블록, 역사② ['H','k'], 요점정리 줄 정렬 CSS·li.sec·W/H 라벨).

- 12-07 15:xx 중2 수학 2회고사(키 M) 전면 교체(형님 지시: 교사용부록 기준, 기존 문제 삭제, 요점정리·빈칸 대신 공식·개념 정리): backup/w1/m2n/u1~u6.py(자료 유형·순서 따른 숫자 변형 240 = 단원당 기본10·예상20·심화10, 서술형 2) → build.py → tqd_M2.js, formula.py → SDX.M.notes, SDX.M.qs 180, MFIG 41, LYX M01~M06 삭제 (@17bf8f4). plus_block: M일 때 1번 탭 "공식·개념 정리", 빈칸 버튼 숨김 (@0217093). 스킨 hash 교체·적용, 실제 사이트 확인. 옛 문제는 커밋 e47b802, 스킨 백업 IndexedDB amgiBackup/skin_20261207_beforeM.
- 2026-12-09 14:40 스킨 /*AMGI-O2SONG*/ (AMGI-HOOK 앞): 고1 통합사회 2학기 2회고사(o2) nosong 해제 + 암기송 카드 연결 o09 ekf3f-ZGi4s, o10 uJAWEzrSKmY, o14 3YufRAwK9I0, o15 67GvsH3uq3Q, o16 XFyyBOPVeV8 (롱폼). o11~o13은 영상 없음(카드만 보임, 누르면 반응 없음) → 곡 나오면 L 맵에 추가. 백업 IndexedDB amgiBackup/skin_20261209_beforeO2song. 라이브 확인 완료.
- 2026-12-22 16:2x 스킨 /*AMGI-O2SONG*/ 갱신(대수 스레드 16:11 반영본 위): 통합사회2 2회고사 암기송 카드 o17 헷갈리는 개념 짝꿍송(L 9P7X64dgmrw, 숏츠 V3USoty58jk), o18 Ⅳ단원 문답송(P252ivXNG2o / uiD2AjKaqWU), o19 Ⅴ단원 문답송(0Fyqn-DSmeQ / oEM_VREXTio) 추가(eps push, sh·shid로 '1분 쇼츠' 버튼, total=eps 수 → 11곡). 백업 IndexedDB amgiBackup(store s)/skin_20261222_beforeO2song1719. 라이브 확인 완료.
- 2026-12-22 17:2x 고1 한국사1(1회고사, 키 A1) 암기송 탭 연결: 새 블록 /*AMGI-A1SONG*/ (AMGI-HOOK 바로 앞). C.A1·C.A에 songs(곡 카드 As01~As06: 01 Vf5FLzzyb1s, 02 RmOuRjO3m4g, 03 J1VSI6pwVh0, 04 _f0tx0k1XJo, 05 xKATiuzStts, 06 sgBtPjYTfeY)와 songTotal 13. 단원(eps A01~A09)과 곡 수가 달라서 eps는 그대로 두고(nosong 유지 → 요점정리 라벨 그대로) 본체 6곳을 songs 우선으로 수정: 곡 카드 forEach, '곧 공개' 개수, ptot·쇼츠 몰아보기 ids, 암기송 탭 숨김 조건(nosong&&!songs), resume(c.songs면 eps 대신), prog 분모(songTotal). 07곡부터는 블록의 S 배열에 ['07','유튜브ID','단원','제목'] 한 줄 추가(숏츠 주소 생기면 sh·shid 추가). 백업 IndexedDB amgiBackup/skin_20261222_beforeA1song. 라이브 확인(6곡 카드 + 곧 공개 7개, / 13곡).
