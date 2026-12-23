# 암기쌤 작업 인수인계 (2026-12-07)

새 대화에서는 이 저장소를 받아(`git clone https://github.com/Leo-zzang/amgissam-data`) `backup/w1/`을 작업 폴더로 복원해서 쓴다. 규칙은 '암기쌤' 스킬(amgissam-roadmap, amgissam-history-song-video)을 따른다.

## 바로 할 일
1. **티스토리 반영**(형님 로그인 필요): 편집 탭(amgissam.tistory.com/manage/design/skin/edit#/source/html)에서 `backup/w1/tskin/apply_pending.js` 실행 → 결과 카운트 확인 → `monaco.editor.getModels()[0].setValue(window.__ok)` → alert/confirm 덮어쓰고 '적용' 클릭 → 실제 사이트 확인.
   - 반영 내용: 중2 역사② 한국사 H08~H17(400문제, 암기송 08~17), 고1 T01~T07·o01~o08·j01~j06, 요점정리 줄 정렬·▶ 소제목·W/H 라벨, sdx8/plus 해시 갱신.
2. **Suno 곡 생성**: 통합사회2 09·10·14·15·16·17·18·19 (가사 `backup/w1/ts2/suno_s*.md`). 형님 OK 받음. Suno 보관함엔 11~13만 있음. Ctrl+A 금지. 곡마다 두 버전 → 길이·가사 정확도 비교표 → 형님 좋아요.
3. **그림**: 09·10·14·15·16 Midjourney 완료(작업 ID `backup/w1/ts2/jobs_t*.txt`, 다운로드 `getmj2.sh`). 선택: `picks_t1416.json`, `picks_t0910R.json`, 고르기 페이지 https://claude.ai/artifact/DFAwStT3LuoaF6SxNmJBWB. 17·18·19 그림 아직(4분 간격, 금지어 검사).
4. 영상: render_w1.html/render_w1v3.html, recv_ts4.py, asm_v.py, rend_cred.py(크레딧), 연대표 자막 포함. 업로드 기록 `night_1130.md`.

**문제·자료 만드는 방법 전체: [backup/METHOD_문제제작.md](METHOD_문제제작.md)** (기출 검증, 단원 세트, 해설, 별 1~5개, 지도·연대표, 문제 화면, 반영 절차)

## Suno 곡 길이 (2026-12-10 형님 지적, 필수)
- Suno 생성 전 고급 옵션에서 **곡 길이 3:45**를 반드시 설정한다. 빼먹으면 v6가 3분 안팎으로 만든다(12-10 한국사1 13곡 전부 2:30~3:30으로 나온 원인).

## 데이터 구조
- 문제 원본: `backup/w1/hist/{키}??.py` → `python3 mk_hist.py {과목키} 단원...` → tqd_{키}.js + sdx_{키}.json → 저장소 루트에 커밋, sdx8.js에 SDX·LYX 병합.
- 홈페이지 로그: `backup/w1/tskin/README_data.md`.
- 저장소 루트 파일은 jsDelivr `@커밋해시`로 서비스.

## 표준 작업 방식 (2026-12-09 형님 지시 "저장")
모든 과목·시험을 아래 순서로 만든다.
1. 범위 확인: 교과서 목차 + 학교 기출로 시험 범위를 정하고 형님께 짧게 보고.
2. 단원별 세트: 핵심내용정리(17~21줄) = 빈칸넣기(같은 내용, 핵심어·구분점·서술형 키워드를 비움) + 기본 10 · 예상기출 20 · 심화 10(서술형 2, 채점 기준). 해설은 자료 분석·정답 이유·오답 바로잡기.
3. 기출 검증 루프: 형님이 올린 학교 기출을 우리 자료(요점·빈칸·문제)만 보고 풀어 문항별로 "자료로 풀림/못 풂"을 판정 → 학교별 예상 점수 보고 → 못 푼 개념·유형을 요점·빈칸·문제에 보완 → 다시 채점. 고득점이 나올 때까지 반복. 기출 문항·지문은 그대로 옮기지 않고 출제 포인트만 반영.
4. 암기송: 검증이 끝난 핵심내용정리를 가사의 기준으로 삼아 암기송을 만든다(가사·요점·빈칸·문제가 같은 용어).
5. 홈페이지: 저장소에 올리고 미리보기로 형님 검토 → 로그인 후 반영.

## 진행 중: 고1 1학기 한국사1 (2022 개정)
- 키 A(1회고사) 단원 A01~A06, 키 B(2회고사) B07~B12. 원본 backup/w1/hist/A??.py, 빌드 `python3 mk_hist.py A A01 ...` (/home/claude/w1 → backup/w1 링크 필요).
- 기출(형님 업로드, 2025 목동·여의도여·상계, 2024, 2026, 2021 천상고, 평가 1-2~1-4) 분석: 중간 범위 = 선사~조선 정치(Ⅰ) + 대외 항쟁 일부, 목동고는 근대(개항~동학)까지.
- 문항 활용 방침(2026-12-09 형님 지시 "저장"): 기출·문제집 문항은 보기와 문제를 조금 바꿔서 활용해도 된다(형님 판단: 기출도 완전 창작은 드묾). 다만 공개 홈페이지이므로 실제 작업에선 발문·선지 문장을 다시 쓰고 순서·자료를 바꿔 원문과 거의 같은 복제는 피한다(사료 원문 인용은 가능).

## 문제·해설 기준 추가 (2026-12-09 형님 지시)
- **해설은 자세히**: [자료 분석] 자료의 어느 단서로 무엇을 알아내는지 → [정답 이유] → [오답 바로잡기] 보기마다 틀린 이유와 옳게 고친 문장 → [함정·비교] 자주 헷갈리는 구분. 한 줄짜리 오답 해설 금지.
- **지도는 깔끔하게 직접 그린다**: 지도 문항은 글 설명 대신 SVG 지도(Natural Earth 해안선 + 영역 색칠 + 지명·화살표). 생성기 /tmp/gen/kmap.py → 원본은 backup/w1/hist/kmap.py로 보관.
- **홈페이지 문제만 풀어도 공부가 끝나게**: 요점정리의 모든 핵심어({{빈칸}})가 문제(보기·해설 포함)에 최소 1번 이상 나오게 자동 점검하고, 해설에 관련 개념 요약을 넣는다.
- **빈출 별 5단계**(2026-12-09 최종): ★1~2 · ★★3~4 · ★★★5~6 · ★★★★7~8 · ★★★★★9개교↑, 금색 #F5A623, 문구 없음. 자세한 건 METHOD_문제제작.md.
- 연대표: A4 한 장, 아기자기하게, 빈출 사건은 별로 강조.

## 2026-12-09 21:30 고1 한국사1 홈페이지 반영 완료 (형님 "올려줘")
- 데이터: sdx8.js = 실제 스킨 최신본(@7044e04, 다른 스레드의 T 새 문제 포함) + SDX.A·B·LYX → @064d7505. tqd_A.js·tqd_B.js 같은 커밋. plus_block = 실제 스킨본(@ee98659) + T 새 해시 + PM A·B → @e6a66200.
- 스킨: /*AMGI-A1*/ 블록(C.A·C.B nosong, DATA 고1 1-1·1-2 '한국사1', ★빈출 범례 #ptq·#pnote 자동 삽입)을 /*AMGI-HOOK*/ 앞에, TQ 맵 A·B 추가, sdx8·plus 해시 교체. 스크립트 backup/w1/tskin/apply_A1.js, 블록 a1_block.js.
- 확인: 요점정리·범례·예상기출(SVG 지도·자세한 해설)·빈칸(A·B)·심화(B) 정상. 시험용으로 누른 오답 기록은 지움.
- 주의: 브랜치가 여러 개라 sdx8·plus를 갱신할 땐 실제 스킨에 걸린 해시의 파일을 기준으로 병합할 것(되돌림 방지).

## 2026-12-10 13:00 반영 완료 (형님 "오키") — 아래 내용 적용됨, 스크립트 backup/w1/tskin/apply_A3.js
- 데이터 @0572cbe: 별 5단계 tqd_A/B·sdx8(SDX.A·B, LYX), 지그재그 연대표 새 그림 img/hanguksa1_1hoe_timeline.jpg/pdf.
- 스킨에 할 일: a1_block.js(LEG 5단계, TL 이미지 해시 → 0572cbe)로 /*AMGI-A1*/ 교체, tqfix_block.js를 /*AMGI-TQ3*/ 블록 뒤에 추가, TQ 맵 A·B와 sdx8 해시 → 0572cbe.

## 2026-12-10 13:20 휴대폰 인쇄 수정 (형님 "핸드폰에서 안돼")
- /*AMGI-PRFIX*/ 블록(backup/w1/tskin/prfix_block.js, 적용 스크립트 apply_A4.js)을 /*AMGI-MFIG*/ 앞에 추가.
- 휴대폰에서 '인쇄 · PDF 저장'을 누르면 빈 팝업(about:blank) 대신 실제 페이지(blob)로 인쇄용 화면을 새 탭에 연다. 카카오톡·네이버 앱 안 브라우저면 크롬·사파리로 열라고 안내. PC는 그대로.

## 작업 원칙 (2026-12-10 형님 지시 "멈춰있으면 다음 진행해야지 저장", "모두 다 진행해")
- 형님 확인을 기다리며 멈추지 않는다. 결정이 필요한 것은 추천안으로 먼저 진행하고, 무엇을 골랐는지 짧게 알린다(되돌릴 수 없는 일만 기다림).

## 고1 한국사1 1회고사 암기송 (2026-12-10 시작) — backup/w1/hs1/
- 장면 목록 문서: https://claude.ai/artifact/6CxXagJrixV2fBANaeSHwV (13곡: 01 선사~여러 나라, 02 삼국~남북국, 03 고려 체제, 04 고려 정치 변동, 05 조선 건국·통치·사림, 06 붕당·환국, 07 탕평·세도, 08 대외 관계, 09 수취·경제, 10 신분·사회, 11 사상·문화, 12 흥선 대원군·개항, 13 연대표송)
- 추천안으로 진행(형님 답 없을 때 기본): 13곡, 주인공은 먼 배경에 아주 작게(--ow 3), 지도·제도 도식은 MJ 대신 SVG(kmap.py)로 직접.
- 가사: lyrics_hs1_01_04.md, lyrics_hs1_05_08.md, lyrics_hs1_09_13.md (요점정리 A01~A09와 같은 용어).
- MJ 프롬프트: mj_hs1_a.py·mj_hs1_b.py → build_mj_hs1.py → mj_hs1.json (221장, 금지어 검사 0건; warm·firewood·burner처럼 단어 속 war/fire/burn도 걸리니 주의).
- Suno 13곡 생성 완료(2026-12-10 17:2x, v6, 곡마다 2개). ID·길이(초): 01 46cbb15f 180 / 5d0423d3 173 · 02 2f7f0fb8 186 / b6865e55 195 · 03 1ff701a7 179 / ba49abce 174 · 04 53d7bed2 152 / 8c3e1e35 172 · 05 2d576cee 177 / c9156a6d 162 · 06 099411e7 181 / 21126a8d 160 · 07 ca34433a 180 / f4a7a84c 168 · 08 1d7badfe 170 / ac1fc849 194 · 09 2bf85ff1 150 / af43eb5b 182 · 10 57ed6320 159 / 9553a66d 160 · 11 20c7928c 186 / 5b6daa89 184 · 12 6be5ba4c 192 / e9d83cac 210 · 13 11cf60d1 202 / fdfeae60 199. 모두 3:30 미만 → 형님 좋아요 후 짧으면 Extend 제안.
- Suno 입력 방법: 가사 칸은 contenteditable(.lyrics-editor-content). 가사 칸 휴지통으로 비우고 → ClipboardEvent paste로 넣기, 스타일·제목은 value setter. suno_hs1.json을 raw.githubusercontent에서 fetch. UI가 영어로 바뀌면 제목 placeholder가 'Song Title (Optional)'.
- MJ 1일차: 01~03곡 60장(q_hs1_d1.json) 러너(runner_hs1.js, localStorage amgi_hs1_*) 17:27 시작, 150초 간격 한 장씩, 경고 시 자동 정지. 04~13은 다음 날부터 하루 3곡.
- 12-10 18:1x MJ 스타일 시험(01-01): ① sref+oref+듀오 → 전부 치비 피규어(학습용 X) ② sref만 → 만화풍 ③ sref·oref·듀오 모두 뺌 + 'realistic documentary photo style like a museum reconstruction, natural light' → 사실적 학습 자료형. ③ 기본으로 진행(mj_hs1_real.json). 형님 12-10: 주인공을 다 빼라는 게 아니라 내용 위주, 주인공은 필수 아님 → 곡마다 05·10·15·20 장면에만 듀오를 아주 작게(oref ow 3), NG 2장은 살림(예전 방식). 비교 그림 project-files hanguksa1/songs/mj_style_test_01.jpg. 1일차 큐 q_hs1_d1b.json(01-02~03-14 53장 + NG 6장), 러너 로그 키 amgi_hs1b_*.
- **MJ 제출 방식 (2026-12-10 형님 지시 "저장")**: 한 곡씩 만든다(첫 곡 완성 후 다음 곡). 이미지는 한 번에 3개씩 넣고(장 사이 약 25초), 3개가 모두 완성되면 다음 3개를 넣는다. 경고·캡차가 보이면 즉시 정지. 러너 runner_hs1c.js(localStorage amgi_hs1c_*), 01곡 큐 q_hs1_s01.json(01-02~01-20 + NG 2장, 01-01은 시험 때 완성).

### hs1 01곡 그림 고르기 (2026-12-10)
- 고르기 페이지: https://claude.ai/artifact/31MTSpQ9cJZeSnBRP2cTFv (slug 103ee23d-440b-4eb8-8551-96bf5a766f51), 결과는 db 문서 picks/s01 (state JSON: {장면번호:{p:[1..4],re,msg}}) → db_get으로 읽기
- 소스: backup/w1/hs1/picker_s01/ (img/01-NN_k.webp 88장, MJ 640px 썸네일)
- 다음: 형님 선택 확인 → 다시 만들기 장면 재제출 → 02곡 그림(3장씩)

### hs1 그림 방침 변경 (2026-12-10 19:11 형님 지시, 필수)
- "주인공 캐릭터가 안 나오니 이상하다": **모든 장면에 주인공 듀오(빨간머리 소녀·갈색머리 소년 치비)를 등장**시킨다. 가운데~중간 거리, 실제 크기로 잘 보이게.
- **의상은 장면 시대·내용에 맞게 변경**(구석기 털옷, 부여 털모자 등), **재미 요소를 군데군데** 넣는다.
- 01곡 20장면 전부 다시 만든다(기존 01곡 그림 폐기, NG 2장은 유지). 프롬프트: mj_hs1_s01_duo.py → q_hs1_s01b.json (oref 79291c40…/0_2.png --ow 25, 다른 사람은 실사).
- 02곡 이후도 같은 방식으로 프롬프트를 다시 짠다(mj_hs1_real.json의 '아주 작게 배경' 방식 폐기).
- 12-10 19:45 스타일 테스트: ow25(주인공 기준 그대로, 사람도 치비) / ow10(비슷) / oref 없음(얼굴 매번 달라짐). 추천 ow25로 진행 중, 형님 결정 카드 대기. 비교 이미지 /mnt/project-files/hanguksa1/songs/hs1_duo_test_01.jpg. runner_hs1d.js(API로 3장 완성 확인 후 다음 3장), 잡 ID는 MJ 탭 localStorage amgi_hs1d_jobs.
- 12-10 21:04 형님: 1줄(ow25, 모두 치비) 확정 + "주인공 옷은 내용에 맞게 바뀌어야" → 다음 프롬프트부터 의상 문구를 앞쪽에 강하게("dressed in X instead of armor"). 01곡 주인공 버전 20장면 완료, 고르기 페이지 같은 링크로 갱신(db 문서 picks/s01b, 소스 picker_s01b/). 잡 ID: MJ 탭 localStorage amgi_hs1d_jobs.
- 12-10 21:26 형님 01곡 선택 완료 → backup/w1/hs1/picks_s01b.txt. 02·NG1·NG2 다시 만들기 제출(q_hs1_s01c.json).

## NG·크레딧 (2026-12-10 21:27 형님 지시, 필수)
- NG 장면은 혼자 정하지 말고, 곡마다 NG 아이디어(어느 장면의 어떤 실수인지)를 형님과 같이 먼저 정한 뒤 그린다. 예: 01곡 NG1 = 08장면 호랑이가 늦어서 빼고 찍다가 감독에게 혼남, NG2 = 11장면 눈이 너무 와서 촬영 중단.
- 영상 끝 크레딧(오늘의 출연진·한 일·오늘의 교훈 등)도 올리기 전에 내용을 형님께 보여 드리고 검사받은 뒤 넣는다.
- 12-10 21:28 형님 제안: 유물 실물 사진(공공누리·퍼블릭 도메인, 예: Wikimedia Commons "Korea-Neolithic.age-Pot-01.jpg")을 찾아 MJ 이미지 프롬프트로 넣고 실사로 유지 + 주인공 넣기. 01-02로 시험 중(--iw 1 강가 장면, --iw 2 박물관 진열장 실사 + 주인공). 효과 좋으면 장면마다 유물 사진 먼저 찾기.

## 유물 실물 사진 카드 (2026-12-10 21:40 형님 확정)
- 장면 그림은 MJ(주인공 치비 + 실사 배경)로 그리고, 영상에서 그림 한쪽에 **진짜 유물 사진을 카드처럼** 띄운다(정확한 모양 보여주기).
- 사진은 공공누리 1유형·퍼블릭 도메인·CC BY/BY-SA만 쓰고 출처·라이선스를 기록한다(backup/w1/hs1/relics/ 목록).
- MJ 이미지 프롬프트로 실물 사진을 넣는 방식은 모양이 바뀌어(빗살무늬 토기 밑이 둥글게) 보조로만 쓴다.
- 12-10 21:56 형님: **고르기 페이지에는 이미 고른 장면은 빼고, 다시 그린(아직 안 고른) 장면만 올린다.** picker index.html의 SHOW 목록으로 표시할 장면만 지정.
- 01곡 선택 확정: NG1=2. 02·NG2 재제작 중(NG2 = 11장면 집 마루에서 함박눈 폭설로 못 나가는 장면).
- 12-10 22:11 NG2(마루 함박눈) 새로 그림, 02는 MJ가 뾰족한 빗살무늬 토기를 못 그림(참고사진 넣어도 둥글게) → 실물 사진 카드로 보완. 합성 시도는 붙인 티가 나서 보류.
- 12-11 09:51 02 재제작 2안(들고 가기/모래에 박기) 게시. MJ가 V자를 거꾸로(뾰족한 쪽 위) 그리는 경우 많음. 1안 1번이 가장 가까움.
- 12-11 10:38 02 c/d: 'amphora without handles, pointed end facing down buried in sand' 표현으로 바로 선 토기 나옴(밑은 모래에 묻혀 안 보임). 주의: 02c 프롬프트에 campfire/burning(금지어) 실수로 들어갔으나 경고 없음. 다음부터 BAN 검사 후 제출.
- 12-11 10:41 형님 참고 링크: https://suno.com/s/yYyLFdVlvPlg9EAB (Suno 훅 'SILK' by NØX, 노래 '명주' song af2cf0ad, 3:15). 세로 화면 가운데 큰 흰 글씨 가사 한 줄씩. 용도 확인 카드 대기(추천: 숏츠 자막 방식).

### 참고 곡 스타일 (2026-12-11 형님 선택: 노래 분위기·장르 참고)
- 출처: Suno 'SILK' by NØX (song af2cf0ad-0654-447d-9c74-d986e7411ce0, 3:14, v6)
- 원 스타일 요지: 134 BPM, F# minor, dark vogue house + UK garage swing, 베이스/드럼 인트로, 밝고 맑은 고음 남성 테너(탄탄한 흉성, 정확한 랩, 긴 레가토, 깨끗한 벨팅, 자연스러운 화음), 댄스 브레이크, 페이드아웃 없이 딱 끝남.
- 암기송용 스타일 문구(초안): "134 BPM, F# minor, dark vogue house with UK garage swing, punchy bass and crisp drums, 1-bar intro under 3 seconds, bright clear high male tenor lead with solid chest voice, precise rhythmic rap verses, long legato chorus, clean powerful belting, natural harmonies, vocals louder than the beat, short dance break, decisive ending, no fade out"
- 참고곡 2: Obviously \\ m37r0 (Electroclash + UK bass + bass house, 반복 훅) → music_reuse.md
- 참고곡 3: Black Box (EDM·일렉트로닉 록·고딕) → music_reuse.md
- 참고곡 4: Dentist (실험적 랩·인더스트리얼) → music_reuse.md
- 참고곡 5: 카케구루이 (얼터너티브 팝·트랩) → music_reuse.md
- 참고곡 6: Diamonus (딥·멜로딕 하우스 124BPM, 몽환 여성 보컬) → music_reuse.md
- 참고곡 7: Smoooth (K-pop·글리치·일렉트로닉) → music_reuse.md
- 참고곡 8: Qué Hartura, Madre Mía (라틴 트랩·플라멩코 팝·테크노) → music_reuse.md
- (12-11 형님) 지금 곡은 다시 만들지 않는다. 다음번 새 곡 만들 때 참고(곡 길이 3:45 필수, 간주 3초 이내 규칙 유지).

## 역사 자료 사진 참고 (2026-12-11 11:10 형님 지시, 필수)
- 이제부터 장면을 그리기 전에 **실제 역사 자료(유물·유적 사진)를 검색**하고, 그 사진을 MJ 이미지 프롬프트(참고 그림, --iw 1~1.5)로 넣어 **거의 똑같이** 그린다.
- 참고 사진은 공공누리·퍼블릭 도메인·CC 자료를 우선 쓰고(Wikimedia Commons, e뮤지엄), 장면별 출처를 relics/credits.tsv에 남긴다.
- 프롬프트에 사진 속 모양을 구체적으로 적는다(예: V자 몸통, 뾰족한 밑이 아래, 입구 위). MJ가 모양을 바꾸면 사진 카드로 보완.
- 적용: 01곡 남은 장면 + 02곡부터 모든 곡.
- 12-11 12:07 형님: 01-02는 f4c539c3 0_0(강변·움집·작은 토기)로 확정 → 01곡 그림 선택 끝. 원본 PNG 25장(1456x816): /mnt/project-files/hanguksa1/songs/s01_img/ (01-NN_k.png, 05·07·11은 2장씩, NG1_2, NG2_1). 이미지 프롬프트(--iw)는 실물 사진의 진열대·스튜디오까지 따라오므로, 장면용은 글로만 묘사가 낫다. 'earthenware'도 war 포함 금지어.
- 12-11 Suno 01곡 좋아요: 46cbb15f-5aad-40a7-bd2e-da46be0ce204 (3:00). 길이 결정 카드(추천: 그대로) 대기. mp3는 cdn1.suno.ai가 컨테이너 차단·브라우저 받기도 자동 차단 → 형님이 Suno에서 MP3 받기(다운로드 폴더) 요청.
- 12-11 13:5x 한국사1 01곡 롱폼 제작: 형님 "끝에 구독은 빼고 암기쌤 홈페이지에 예상기출문제 있으니 풀어보라는 말 넣어줘". 노래는 160.0초('구독하고 같이 외워요' 앞)에서 끊고 크레딧 끝 문구를 '예상 기출문제 풀어 보세요!'로(endcred.html C.endText, rend_cred.py ENDTXT). 가사 시간은 Suno aligned_lyrics API(studio-api /api/gen/{id}/aligned_lyrics/v2, 브라우저 __session 쿠키)로 받음 → ASR 불필요. 파일: hs1/build_cfg_hs1_01.py → cfghs1_01.json, render_hs1.html(실제 유물 카드 .rel, 오른쪽 아래 2줄 30px, tlx 연대표 추가), rec_hs1.py, hs1/snap_hs1.py. 작업 폴더는 /home/claude/w1 → backup/w1 심볼릭 링크, img/seg/out/aud는 .gitignore. MP3: project-files hanguksa1/songs/audio/hs1_01.mp3(Suno 다운로드 1회 사용).
- 12-11 14:50 형님: 크레딧 '오늘의 교훈'은 옛 속담 대신 **요즘 신세대식 교훈**으로, 곡마다 다르게. 목록 rend_cred.py LESSONS_NEW(13개, 한국사1 01~13곡 순서: 01 '갓생은 오늘 한 줄부터', 02 '미루면 시험이 날 미룬다', …). 새 과목·시험도 이 방식, 목록이 모자라면 같은 말투로 더 만들어 형님께 보여 드린 뒤 추가.
- 12-11 형님: 실제 유물 카드가 기울어 보임 → render_hs1.html .rel 회전(1.5deg) 제거. 카드는 반듯하게.
- 12-11 18:32 형님: 참고곡 2번(Obviously)·9번(끝났어요)을 다음 새 암기송 만들 때 **먼저** 쓸 스타일로 지정.
- 12-11 23:55 형님: MJ 하루 60장 한도 없앰. 3장씩 넣고 3장이 완성되면 바로 다음 3장(경고·캡차 시 즉시 정지는 그대로).
- 12-12 00:07 숏츠 세로 그림 10장면(01곡 2.6~60.6초 구간) MJ 프레임 재구성(9:16, 이미지 폭 약 134%로 키워 가운데, 프롬프트 'a tall vertical … :' + 배경 설명) 완료, 경고 0. 잡ID hs1/vert_s01.json vjobs, 원본 project-files hanguksa1/songs/s01_vert/. 고르기 페이지 = 같은 아티팩트(31MTSpQ9cJZeSnBRP2cTFv) index.html 교체(가로 고르기는 index_h.html), db picks/s01v.
- 12-12 00:55 한국사1 01곡 숏츠(v4 레이아웃, 58초 = 2.6~50.6초 48초 + 세로 크레딧 10초, 소리는 원곡 2.6초부터) 완성: project-files hanguksa1/songs/video/hs1_01_shorts.mp4, 표지 cover_hs1_01.jpg. 세로 그림 선택은 형님이 '다 똑같다'고 하셔서 제가 고름(02는 k1, 07_4 대신 07_1 k2, 05는 위쪽 지붕 틀을 '선택' 영역 편집으로 바꾼 cbb320e6 0_1). 렌더 파일 hs1/shorts/(rend.js, vcfg.json, render_w1v4.html=btp1o7 브랜치 것). 틱톡·인스타 예약은 [틱톡 숏츠 하단 자막 정리하기] 스레드가 담당.
- 12-12 11:0x 형님 "좋아요 없는 노래는 다시 만들어줘": 좋아요 있음 01 46cbb15f·02 b6865e55·03 ba49abce·04 53d7bed2·05 2d576cee·06 21126a8d·07 f4a7a84c·10 9553a66d. 없음 08·09·11·12·13 → 참고곡 스타일(Obviously=08·11·13, 끝났어요=09·12, hs1/suno_hs1_redo.json)로 3:45 재생성. 새 ID: 08 c7554a22/f268eaa6, 09 3d7afce6/ce30f9a3, 11 d37b97ec/9d3c2004, 12 2b30bbfe/9c4d4433, 13 a6062326/b2e78386 (약 3:45). 형님 좋아요 대기. Suno 길이 칸 = 더 많은 옵션 > Duration(지속) Custom → 3:45.
- 12-12 11:5x 한국사1 02곡 듀오 그림 20장 완료(3장씩, 경고 0). 프롬프트 hs1/mj_hs1_s02_duo.py(hwarang·toward 금지어 회피). MJ id: 01 ad887e6a, 02 9f89be1f, 03 fce0fdc6, 04 7bc3bbde, 05 fb9fa4b3, 06 3f18bdb0, 07 8b9d4f34, 08 d6e2783b, 09 52dda344, 10 0b1357bc, 11 2e35a648, 12 0ce295b6, 13 e7127a02, 14 06f69538, 15 d076e247, 16 df40157b, 17 c1566b78, 18 7cd75e8a, 19 a2026e9c, 20 7590933a. 고르기 페이지 hs1/picker_s02 → 아티팩트 6840736a (https://claude.ai/artifact/DsfHx3Aq7JxCM6ZbavcMrK), db picks/s02. 형님 선택 대기.
- 12-12 12:56 형님: "하루에 롱폼 2개씩 올리도록 하자" → 유튜브 롱폼 업로드는 하루 2편(시험 순서대로). 
- 12-12 12:55 형님 02곡 그림 선택: hs1/picks_s02.txt (06·18은 2장씩).
- 12-12 13:0x 02곡 롱폼 완성: Suno b6865e55(좋아요, 3:15) MP3 다운로드(남은 다운로드 3회, 12/24 갱신), aligned_lyrics로 싱크, END=177.3. hs1/build_cfg_hs1_02.py → cfghs1_02.json, 그림 img/hs1_02/*.jpg, 실물 카드 rel_02-02/04/05/06/08/09/10/14(Commons). NG: 사자탈 a98ed830 0_0, 대왕암 물벼락 3bd6e57b 0_2 (형님 선택). CAST/ENDTXT hs1_02 추가. 결과 project-files video/hs1_02_longform.mp4(3:08). 크레딧 형님 확인 대기.
- 12-12 13:1x Suno 다운로드 한도: Premier 60/월, 이번 기간 57 사용(3 남음, 12/24 갱신). **한도 안 쓰는 방법(확인함)**: suno.com/studio → 노래를 편집하세요 → 곡 검색 → 열려 있는 → 단일 트랙 → 내보내다 > Full Song → 보관함에 새 클립(type studio_export, is_download_unlocked=true) 생김 → 그 곡 페이지 ⋯ > Download > MP3 > Download. 사용량 57 그대로(03곡으로 확인: 새 클립 2d4b7c3d, 2:54). 앞으로 Suno MP3는 이 방법으로 받는다.
- 12-12 13:24 형님 지시(작업 순서, 계속 적용): 좋아요 누른 곡은 모두 Studio 방식으로 MP3 받기 → 곡마다 롱폼·숏츠 완성 → 다음 곡 이미지 만들기 → 저장. 이 순서로 계속 이어 간다.
- MJ 프롬프트 주의: 'toward', 'warm', 'upward/downward'에 war 글자 포함(세로 늘리기 접두어에도 있음, 경고는 아직 없음). 새 문장에는 to/golden 등으로 바꿔 쓴다.
- 12-12 13:26 형님 이미지 규칙(03곡부터): "이미지는 가사내용에 맞추어 만들어주고 드론샷 등 필요할때 적절하게 지루하지 않게 넣어주고 가끔 귀여운 캐릭터 넣어줘". → 장면은 가사 사건 중심, 드론샷·로우앵글·위에서 보기 등을 곡 안에서 적절히 섞기, 귀여운 캐릭터(동물 조연 등)는 가끔.
- 12-12 04:40 스튜디오 방식 MP3 받기 완료: 01~07·10 (좋아요 곡 전부). 04 152.8s, 05 176.4s, 06 159.6s, 07 168.5s, 10 160.4s. aud/shs1_NN.mp3 + project audio/hs1_NN.mp3. Suno 다운로드 사용량 그대로 57/60. 07은 첫 Download 클릭이 안 먹어서 한 번 더 누름(파일 생겼는지 꼭 확인). 08·09·11·12·13은 형님 좋아요 대기.
- 02 숏츠 세로 그림 10장 모두 제출 완료(06_1 마지막, 경고 없음).
- 12-12 04:45 한국사1 02곡 숏츠 완성: video/hs1_02_shorts.mp4 (58초 = 1.2~49.2초 48초 + 세로 크레딧 10초, 소리는 원곡 1.2초부터, 끝 2초 페이드), cover_hs1_02.jpg, 프레임 hs1_02_shorts_frames.jpg. 세로 그림은 제가 고름(hs1/vert_s02.json). render_w1v4.html에 실제 유물 카드(오른쪽 위, top 340) 추가 — 01 숏츠에는 유물 카드 없음.
- 03곡 장면 20개 프롬프트: hs1/mj_hs1_s03_duo.py → mj_hs1_s03_duo.json, q_hs1_s03.json (가사 순서, 드론샷 01·07·11·12, 동물 01 강아지·07 고양이·12 거위·16 생쥐·19 토끼). 03-01~03 제출(04:43, 경고 없음).
- 03 NG(형님 선택 12-12): 주판 동전탑 와르르 + 두루마리 칭칭. 프롬프트 hs1/q_hs1_s03_ng.json
- 12-12 05:56 03곡 장면 20장 + NG 2장 완성(경고 0, Relax). job id: hs1/jobs_s03.txt. 고르기 페이지 hs1/picker_s03 → 아티팩트 285d36ef-6b77-4556-ae5c-0516505b00f0 (https://claude.ai/artifact/5z6JHkwDfVXa6GH7e2cuBu), db picks/s03. 주의: 드론샷 프롬프트(07·11·12)는 oref 때문에 눈높이 구도로 나옴. 주의: MJ 탭이 이동하면 window._mkzip 등 사라짐(zip 전 다시 정의). 원본 PNG는 고른 뒤 받기.
- 12-12 06:40 형님 새 아이디어: NG 이미지 대신 '직업탐방 유머 시리즈'(위 거창한 직업명 / 가운데 그림 / 아래 '= 진짜 이름'). 목록: 다중 컴퓨터시스템 오퍼레이팅 매니저=PC방 알바, 인체 수분 밸런스 공급 책임자=생수 배달원, 수직 이동형 인력 운송 전문가=엘리베이터 안내원, 식품 온도 유지 및 조리 품질 관리자=라면 끓이는 사람, 폐기물 자원 순환 관리사=쓰레기 수거원, 야간 보안 환경 모니터링 요원=편의점 야간 알바, 수중세라믹관리사=접시닦이. 시안 틀 project songs/job/job_mock_01.jpg (/tmp/job/job.html). 형님 OK면 다음 곡부터 NG 대신 사용. 접시닦이 MJ 그림은 형님 허락 대기(자동 모드가 제출 막음).
- 06:50 직업탐방 시안 #1 완성: project songs/job/job_sample_01.jpg (MJ 3b44f89f 0_0, 원본 img/job/dish_*.png, 틀 hs1/job_card.html). 형님 OK 대기. 주의: 주인공이 조리대 위에 서 있음(실제로 쓸 땐 바닥에 서게 다시 그리기).
- 06:50 형님: 아래 이름에 등호(=) 빼기 → 반영(job_sample_01b.jpg).
- 12-12 08:10 형님 03 선택(hs1/picks_s03.txt) → 원본 img/hs1_03/*.jpg, 유물 rel_03-11 만월대(CC BY-SA 4.0 Eternal and life), rel_03-19 청자 매병(PD Daderot). cfg hs1/build_cfg_hs1_03.py(스튜디오 내보내기 2d4b7c3d aligned_lyrics, END 165.2). 03 롱폼 렌더 중.
- 02 NG 교체(형님: 탈 얼굴·눈 이상) → NG1=a98ed830 0_1, NG2=3bd6e57b 0_0. 02 롱폼·숏츠 다시 조립 완료.
- 유튜브: 형님 "롱폼은 유튜브 올려줘". 영상 25MB 넘어 형님 PC로 못 보냄 → 형님이 파일 선택. 제목·설명 hs1/yt_hs1.md. Studio 업로드 창 탭 1422918161.
- 08:20 한국사1 03곡 롱폼 완성: video/hs1_03_longform.mp4 (175.8초 = 노래 165.2 + 크레딧 10). 프레임 hs1_03_longform_frames.jpg, 크레딧 cred_hs1_03.jpg (형님 확인 대기). 연도 918·956·958·982, 유물 만월대(65.8초)·청자 매병(122.6초). 다음: 03 숏츠(세로 그림).

## 2026-12-13 04곡(고려의 정치 변동) 이미지 시작
- hs1/mj_hs1_s04_duo.py → q_hs1_s04.json (20장, 금지어 0). 3장씩 window._submit 제출 중. 잡 id는 hs1/jobs_s04.txt.
- 남은 확인: 02·03 크레딧 형님 확인, 유튜브 01 파일 선택(형님), 04 NG(또는 직업탐방 카드) 결정.
- 12-13 09:3x 형님 좋아요 확인: 09 ce30f9a3, 12 9c4d4433, 13 a6062326·b2e78386(둘 다). 08·11은 좋아요 없음 → 이번엔 끝났어요 스타일(08 여성=09 스타일, 11 남성=12 스타일), 3:45로 재생성: 08 9f5cd7a6/ef007c8c, 11 0872efe3/b096beaa. 형님 좋아요 대기.
- Suno 플레이리스트 '고1 한국사1 1회고사 | 노래로 암기 01~13' (609cc814-427b-472b-91e6-29dbc6446646) 생성, 좋아요 곡 11개(01~07·09·10·12·13a6062326) 순서대로 넣음. 08·11은 좋아요 후 추가. API: POST studio-api /api/playlist/create/ {name}, /api/playlist/update_clips/ {update_type:'add',metadata:{clip_ids},playlist_id}.
- 12-13 09:5x 형님: 11은 B(b096beaa) 확정 → 플레이리스트 10 다음에 넣음(현재 01~07·09~13). 08은 "허스키한 재즈 호소력있는" → 재즈팝 허스키 여성 보컬로 재생성: 08 0f93cf36/3f2c9fe0. 좋아요 후 플레이리스트 07 다음에 넣기(remove는 metadata:{indexes:[0-based]}, 토큰은 Clerk.session.getToken()).
- 12-13 09:58 형님 08은 재즈 B(3f2c9fe0) 확정. 플레이리스트 01~13 순서 완성(13은 a6062326). 다음: 08·09·11·12·13 Studio 방식 MP3 받기.
- 12-13 10:1x Studio 방식 MP3 받기: 08(내보내기 5ddf4209) 09(790bb2c9) 12(99657b1f) 13(07c556c4) → aud/shs1_NN.mp3 + project audio, 모두 224.5s. 11B(b096beaa)는 Studio 검색에 아직 안 떠서 나중에. 다운로드는 이동 직후 바로 누르면 안 받아짐 → 2초 기다린 뒤 클릭, 8초 후 Downloads 확인.
- MJ 04: 04-13 bec04bb6, 04-14 b7e7f003 완료, 04-15 진행 중. 다음 _Q4all.slice(15,18), 그다음 18~19.
- 12-13 10:2x 11B Studio 내보내기 46c3200c → MP3 받음(aud/shs1_11.mp3). 이제 13곡 MP3 전부 확보.
- 12-13 10:35 04곡 20장 MJ 완료(경고 0, jobs_s04.txt). 선택 페이지 picker_s04 → 아티팩트 c5bd71cd-f7d6-49ab-9688-50301acf1152 (https://claude.ai/artifact/RREQyHU81i5EaCF3hxKJF3), db picks/s04. 04 NG 미정(직업탐방 카드 여부 형님 결정 대기).
- 12-13 11:15 형님 결정: 04곡 NG 자리 = 직업탐방 카드 1장(수중세라믹관리사=접시닦이). 기존 그림은 조리대 위라 바닥에 서게 다시 그림(MJ 제출, 경고 없음). 다음 곡부터 직업 하나씩.
- 12-13 11:3x 04 직업탐방 카드 완성: MJ 434c3d3c 0_3(바닥/발판), project songs/job/job_hs1_04.jpg, img/hs1_04_JOB.jpg. 크레딧에서 NG 자리에 넣기(rend_cred에 카드 1장 지원 필요).
- 12-13 14:3x 형님 04 picks 받음(picks_s04.txt, 06은 다시 만들기 → top-down 재그림 제출). build_cfg_hs1_04.py(aligned 1aaa070f, END 140.9, 30장면, 연도 1126/1170/1176/1198/1356/1388, 실물 공민왕·노국공주 초상 113.4s). rend_cred CAST/ENDTXT hs1_04 추가, 직업탐방 카드는 img1(크레딧 앞), img2=04-16_3. 05곡 MJ 시작(jobs_s05.txt).

## 2026-12-13 06:00 UTC hs1 04 롱폼 완성 / 05 MJ 진행
- 04 롱폼 빈 화면 원인: seg/cfghs1_04_006.mp4가 옛 cfg로 남아 있었음(rec_hs1.py는 있는 세그먼트 건너뜀). 지우고 재렌더 → 정상. out/hs1_04_longform.mp4 151.5s, 프로젝트 songs/video/에 복사. 크레딧 형님 확인 대기.
- 05-06..08 id 기록(jobs_s05.txt), _Q5.slice(8,11) 제출.

## 2026-12-13 06:15 UTC 형님 요청 반영
- 04 롱폼 수정: 짧은 장면 합쳐 최소 ~4.5초(30→22장면), 유물 카드(공민왕 초상) 111.75~121.4로 길게, 크레딧/NG/교훈 화면 빼고 직업탐방(접시닦이) 카드 8초(천천히 확대)만. asm_hs1.py가 cred 길이를 ffprobe로 읽게 바꿈. build_cfg는 hs1/ 안에서 실행(../cfg 경로).
- 형님: "이미지가 전부 주인공 위주라 지루. 내용 관련 인물이 가운데, 주인공은 조연" → mj_hs1_s05b.py/q_hs1_s05b.json(ow 10, 듀오는 구석 작게). 05-12부터 이 방식. 앞으로 모든 곡 이 방식. 롱폼 엔딩은 직업 카드만.

## 2026-12-13 08:20 UTC 유튜브 업로드 준비
- 형님 "롱폼 다 됐으면 올려줘". 01~03도 04처럼 NG·크레딧 빼고 다시 조립(asm_hs1.py: seg/cred 없으면 끝 1초 페이드+1.5초 검정). 옛 크레딧은 seg/old_cred_*, out/old_*.
- 오늘 01·02 업로드: 영상 25MB 넘어 PC로 못 보냄 → 형님이 파일 선택 대기. YouTube Studio 탭 1422918401(업로드 창 열림). 03·04는 내일.
- 05 MJ: 15~17 제출(ow10). 18~20은 window._Q5b ow 5로 바꿔 둠(인물 중심 더 강하게).
- 10:5x 형님: 02가 두 번 올라감 → 확인해 보니 유튜브 초안 2개 모두 옛 02(3:08, NG·크레딧 있음). 첨부 카드가 처음 저장본을 열어서 생긴 일. 새 파일은 video/hs1_0N_longform_v2.mp4로 다시 첨부(같은 이름 재첨부 금지!). 01은 아직 업로드 안 됨. 초안 2개 삭제는 형님 결정 대기.
- 11:00 형님 OK로 옛 02 초안 2개 영구 삭제. 유튜브 공개: 01 https://youtu.be/Vf5FLzzyb1s, 02 https://youtu.be/RmOuRjO3m4g (재생목록 '[고1] 한국사 암기송', 아동용 아님). 01 설명 맨 위에 '다음 곡 02' 링크. 내일 03·04(v2 파일, 03 설명에 처음부터=01, 02 설명에 다음 곡=03 추가).
- 05 MJ 20장 완료(jobs_s05.txt). 고르기 페이지 hs1/picker_s05 → 아티팩트 bbd8d4e0-d71e-4a52-955c-0bd658c35ae3 (https://claude.ai/artifact/QCNqs6nk7JFidwdYhMRvpA), db picks/s05.
- 11:4x 형님 05 선택(hs1/picks_s05.txt): 18·19 다시(책상 위·캐릭터 너무 작음) → q_hs1_s05r.json(ow 15, 캐릭터 중간 크기·오른쪽 앞 바닥) 제출. 직업탐방 #2 PC방 알바(다중 컴퓨터시스템 오퍼레이팅 매니저) 그림 1장 제출.
- 05 원본 img/hs1_05/*.jpg(18장), 유물 rel_05-05 호패(Daderot PD), rel_05-07 훈민정음 해례본(Kbarends PD). cfg hs1/build_cfg_hs1_05.py(스튜디오 내보내기 5cb5f6c1 aligned_lyrics, END 156.45). 18r·19r 들어오면 img/hs1_05/05-18r.jpg, 05-19r.jpg로 저장 후 렌더.
- 11:43 형님 직업탐방 목록 추가 → hs1/job_list.md (07은 '수직 이동 컨시어지'로 이름 바꿈, 11~13 고깃집 불판·양파 까기·개 산책)
- 16:xx 05 다시: 18r 541a311e 0_1, 19r 3dc1dd03 0_1, 직업 #2 PC방 2001d057 0_1(제가 고름). 직업 카드 hs1/job5.html → img/hs1_05_JOB.jpg. 05 롱폼 완성 out/hs1_05_longform.mp4(165s) → project video/.
- 06 시작: hs1/mj_hs1_s06.py → q_hs1_s06.json (역사 인물 중심, 듀오 중간 크기 ow15, 배경 멋있게). 탭 그룹이 바뀌어 window._submit 없어짐 → MJ 입력창에 execCommand('insertText')+Enter로 한 장씩 제출(15초 간격). 06-01~03 제출 16:0x.
- 16:2x 06-04~06 기록, 06-07~09 제출
- 16:3x 06-07~09 기록, 06-10~12 제출
- 16:4x 06-10~12 기록, 06-13~15 제출
- 16:5x 06-13~15 기록, 06-16~18 제출
- 17:1x 06 MJ 20장 완료(경고 0, jobs_s06.txt). 고르기 페이지 hs1/picker_s06 → 아티팩트 111ae1bf-8aad-424b-be5c-6069c5b953fb (https://claude.ai/artifact/37WSQrPvLLYrjsQ1ELtY98), db picks/s06.

## 2026-12-14 04:3x UTC
- 형님 "이미지 계속 만들고 있니" → 06 picks 아직 없음(db picks/s06 비어 있음). 07곡(탕평과 세도 정치) 시작: hs1/mj_hs1_s07.py → q_hs1_s07.json. 새 MJ 탭에서 입력창 방식으로 07-01~03 제출. 오늘 유튜브 03·04 업로드(형님 파일 선택 필요, v2 파일).

## 2026-12-14 05:53 UTC — 07곡 MJ 20장 완료
- jobs: w1/hs1/jobs_s07.txt (20개, 경고 0)
- 고르기 페이지: w1/hs1/picker_s07, artifact b118d3c6-6ebf-4f2a-9af4-caa965ba9a8e (https://claude.ai/artifact/NsPGtzSg22oL9EAHeyKaqT), db picks/s07
- 대기: 06·07 형님 선택 (db picks/s06, picks/s07)
- 12-14 15:2x KST 형님 06 선택(hs1/picks_s06.txt, 2장 고른 장면 있음). 원본 img/hs1_06/*.jpg(24장). 유물 rel_06-09 송시열 초상(국보, NMK, PD) 49.8~57.5 간주 구간. cfg hs1/build_cfg_hs1_06.py(aligned e5a1c9f3-02fa-4a51-b0cc-00779967d1a3, END 142.2, 25장면). 06-06(속오군) 2.x초밖에 안 돼서 뺌. 직업탐방 #3 생수 배달원 4c10b95e 0_3 → hs1/job6.html → img/hs1_06_JOB.jpg. 롱폼 out/hs1_06_longform.mp4(150.8s) → project video/.
- 12-14 15:4x KST 형님 07 선택(hs1/picks_s07.txt). 05·18은 다시 그림(q_hs1_s07r.json) → 05r 924ee75a 0_2, 18r d2fc6b19 0_2(제가 고름). 직업탐방 #4 엘리베이터 안내원 5e58b7a9 0_2 → hs1/job7.html. cfg hs1/build_cfg_hs1_07.py(aligned a81a8fe7-9296-4861-b23c-f8ea20c71481, END 153.4, 24장면, 유물 탕평비 CC0 34.7~42.8). 롱폼 out/hs1_07_longform.mp4(162s) → project video/.
- 06 롱폼 완성(150.8s) → project video/hs1_06_longform.mp4.
- 다음: 08곡 MJ(형님 요청 시), 유튜브 03·04 업로드(파일 선택은 형님).
- 12-14 17:0x KST 형님 상시 지시(저장): "말 안 해도 이미지 계속 만들어줘" → 한 곡 끝나면 묻지 않고 다음 곡 MJ 이미지 20장 + 고르기 페이지까지 계속 진행. 08곡 프롬프트 hs1/mj_hs1_s08.py → q_hs1_s08.json.
- 12-14 17:3x KST 형님: "03곡도 직업탐방 넣어줘, '시험 전에 한 번 더 / 구독하고 같이 외워요' 빼고 다른 문구" → hs1/end_fix.py: 노래를 '시험 전에' 줄 앞(audEnd)에서 끊고 화면 자막 '외운 만큼 점수 된다! 예상 기출문제로 확인해 봐요' 3초. asm_hs1.py는 audEnd로 오디오 자름. build_cfg_hs1_03~07 끝에 end_fix 호출. 직업탐방 번호 다시: 03 #1 줄서기 알바(대기열 점유 대행 전문가, hs1/job3.html, MJ 그림 필요) · 04 #2 · 05 #3 · 06 #4 · 07 #5. 01·02는 이미 유튜브 공개라 그대로(형님 확인 필요).
- 12-14 18:00 KST 형님: '만든것은 그냥두고' → 이미 올린 01·02는 그대로 둠.
- 12-14 18:2x KST 형님: 03·04 뒤(끝 문구·직업 카드)에 음악 없음 → hs1/tail_bgm.py: 가장 긴 간주 구간을 이어 붙여 배경음악, asm_hs1.py에서 audEnd 있으면 crossfade로 깔고 끝 2초 페이드. 03·04 v4, 05~07 v3.
- 12-14 18:4x KST 08 MJ 20장 완료(jobs_s08.txt), 고르기 페이지 picker_s08 → 4f996215-1268-4437-95de-a0f47a202e46 (https://claude.ai/artifact/Aq6aDDJG6USAQixwEuhghT), db picks/s08. 09곡 MJ 시작(mj_hs1_s09.py, 09-01~03 제출).
- 형님: 03·04 노래 다시(앞부분 그대로, 끝에 '외운 만큼 점수' + '[직업 이름]은 어떤 직업일까요?') → Suno 연장(Extend)으로 '시험 전에' 앞에서 이어 부르기. 03·04 유튜브 업로드 보류.

## 12-14 퀴즈 끝화면
- hs1/make_quiz.py NN '직업' '정답' img.jpg → seg/cred_hs1_NN_L.mp4 (9.2s: 질문 0s → 그림 1.8s → 정답 4.6s). 직업탐방 카드 대체. 샘플 04 만듦.

## 12-14 09:52 형님 확정·저장: 곡 끝 교훈 가사 + 퀴즈 끝 화면 (앞으로 모든 곡 기본)
- **가사 끝**: '시험 전에 한 번 더 / 구독하고…' 대신 공부에 도움 되는 교훈 2줄을 부른다. 노래 안에 직업 질문은 넣지 않는다.
- **이미 만든 곡(03~13)**: 앞부분 그대로, Suno Extend로 audEnd(시험 전에 줄 시작) 지점부터 교훈 2줄만 새로 부르게 해서 다시 만든다.
- **확정 교훈 7개(돌려쓰기)**: 
  1. 뿌리가 깊으면 흔들리지 않아 / 기본 개념부터 단단하게
  2. 넘어져도 다시 일어나면 돼 / 틀린 문제가 나를 키워 줘
  3. 혼자보다 함께 묻고 답하면 / 기억은 두 배로 오래 가
  4. 끝까지 지켜 낸 그 마음으로 / 마지막 문제까지 포기하지 마
  5. 한꺼번에보다 매일 조금씩 / 작은 복습이 큰 점수 돼
  6. 출발선은 달라도 괜찮아 / 오늘의 노력이 내일을 바꿔
  7. 세상은 계속 변하니까 / 새로운 것도 겁내지 마
  곡 배정: 03=1, 04=2, 05=5, 06=3, 07=6, 08=4, 09=5, 10=6, 11=1, 12=7, 13=4 (hs1/lessons_hs1.md 최종).
- **끝 화면(직업탐방 카드 대체)**: '직업탐방' 글자 없음. "○○○는 어떤 직업일까요?" 질문 먼저 → 1.8초 뒤 그림 서서히 → 4.6초 뒤 그림 아래 "정답: ○○" (9.2초). hs1/make_quiz.py NN '직업' '정답' img.jpg → seg/cred_hs1_NN_L.mp4. 샘플 project-files hanguksa1/songs/video/quiz_end_sample_04.mp4.
- 다음: 03부터 Suno Extend(03 export 2d4b7c3d, 02:37.0부터).
- 12-14 10:2x 03·04 교훈 연장 완료: Suno Extend(03 157.0 → 클립 64456a67, 내보내기 8a9b252a / 04 136.6 → b1364764, 내보내기 e38eb562). 원본 aud/orig/, 새 aud/shs1_03.mp3(180.5s)·04(157.7s)=원본 앞+연장(40ms 크로스페이드). cfg는 hs1/lesson_end.py(교훈 2줄 자막, songFull=1 → asm이 노래를 끝까지 깔고 퀴즈 카드 뒤 2.5s 페이드). 퀴즈 카드 03 '대기열 점유 대행 전문가→줄서기 알바', 04 '수중 세라믹 관리사→접시닦이'. 결과 video/hs1_03_longform_v5, hs1_04_longform_v5.
- Suno 연장 팁: Extend 패널 가사칸은 이전 가사가 자동으로 들어감 → 끝 클릭 후 BackSpace로 지우고 입력(트래시 아이콘·JS insertText 안 먹음). 새 클립은 제목이 비어 Studio 검색 안 됨 → set_metadata로 제목 넣고, 곡 페이지 ⋯ > Edit > Open in Studio > Single track > Export > Full Song. 다운로드는 Download 창이 뜬 걸 확인하고 누른 뒤 10초 기다림.
- 12-14 10:3x 형님 03·04 v5 "오키". 05·06·07도 같은 방식 완료: 연장 05 b316f350(154.32, 내보내기 025ffcf8), 06 2336a2cf(137.0, cf55d2c1), 07 68ee46fa(149.12, e91c7d87). 퀴즈 05 다중 컴퓨터시스템 오퍼레이팅 매니저→PC방 알바, 06 인체 수분 밸런스 공급 책임자→생수 배달원, 07 수직 이동 컨시어지→엘리베이터 안내원. 결과 video/hs1_05~07_longform_v4. lesson_end.py는 '시험 전에/구독하고' 줄도 지움.
- 다음: 08~13 (아직 롱폼 없음 → 곡 Extend 먼저: 08 5ddf4209, 09 790bb2c9, 10 4eb76fbb, 11 46c3200c, 12 99657b1f, 13 07c556c4; '시험 전에' 시작 시각은 aligned_lyrics로). 교훈 08 끝까지/09 매일 조금씩/10 출발선/11 뿌리/12 세상은 변하니까/13 끝까지.
- 12-14 10:4x 08~13 연장 시작 지점('시험' 시작-0.1): 08 186.8, 09 209.5, 10 143.7, 11 194.5, 12 195.8, 13 193.2. 연장 클립: 08 b07957ab/3603aac1, 09 3768f758/00fdc378. 가사칸 팁: 빈칸이 되면 자동으로 원래 가사가 돌아옴 → ctrl+Home 후 새 가사 먼저 입력, 그 뒤 Delete로 남은 옛 가사 지우기.
- 08~13 연장 클립(두 개씩): 08 b07957ab/3603aac1, 09 3768f758/00fdc378, 10 22c9525d/c8fc6d65, 11 4c4be5be/5504060c, 12 29734e0b/52035548, 13 b6cfab5a/d5a85dc7. 다음: 가사 확인 후 하나씩 골라 제목 붙이고 Studio 내보내기·다운로드.
- 12-14 유튜브: 03 v5 https://youtu.be/J1VSI6pwVh0 , 04 v5 https://youtu.be/_f0tx0k1XJo 공개(재생목록 [고1] 한국사 암기송, 아동용 아님, 설명 맨 위 '▶ 이전 곡'). 다음 업로드: 05·06.
- 12-14 03·04 숏츠 세로 그림 17장 MJ 프레임 재구성 제출 완료(경고 0). 결과 잡ID /tmp/vmap.txt → hs1/vert_s03.txt에 기록. cdn.midjourney.com은 컨테이너에서 403 → 브라우저에서 jpg로 바꿔 zip(vert_s03.zip, vert_s04.zip) 다운로드 후 stage.
- 12-14 03·04 숏츠 완성: video/hs1_03_shorts.mp4 (57.2초 = 0.4~48.4초 + 세로 퀴즈 9.2초), hs1_04_shorts.mp4 (2.3~50.3초 + 퀴즈), 프레임 시트 *_shorts_frames.jpg. 크레딧 없음, 끝은 세로 퀴즈(hs1/quizV.html, make_quizV.py → seg/credV_hs1_NN.mp4). vcfg: hs1/shorts/build_vcfg_0304.py(→/tmp/rr2/vcfg_NN.json), rend.js는 VCFG 환경변수로 설정 파일 지정, 4조각 병렬 렌더 후 concat. 고른 번호 hs1/vert_s0304_picks.json.
- **세로 늘리기 새 방법(12-14 확정)**: 9:16 선택 후 오른쪽 아래 핸들 (874,479)→(1013,557)로 약 140% 키우고 몸통 (700,400)→(631,361)로 가운데. 프롬프트는 'a tall vertical photorealistic scene, extended above with more sky and background and below with plain empty paved ground: ' + 원래 프롬프트에서 'the two main characters …'(다음 ', all other people' 앞까지) 문장 삭제. 117%로 작게 넣고 주인공 문장을 남기면 아래에 주인공이 한 번 더 그려짐(17장 중 9장 재작업).
- MJ 결과 받기: cdn.midjourney.com은 컨테이너 403 → MJ 탭 JS로 fetch→canvas jpg→zip(_mkzip) 다운로드 → device_stage_files. 페이지 이동 시 함수 다시 정의.
- 12-14 11:4x 09곡 MJ 20장 모두 제출(경고 0, jobs_s09.txt). 다음: 잡ID 모으기(/imagine 스크롤, 프롬프트 앞부분 매칭) → picker_s09 → 10곡.
- 12-14 21:0x KST 09-20은 대기열 초과로 처음 제출 실패 → 재제출 5db01392(jobs_s09.txt 정정). 09곡 고르기 페이지 picker_s09 → 8fdfbdbe-c7d0-401f-b574-99dda69b488a (https://claude.ai/artifact/JmSQejAK1u5HTBcDNHnjcD), db picks/s09. 10곡 10-01~06 제출(같은 계정 다른 작업 때문에 relax 대기열이 차므로 대기열 1 이하일 때만 한 장씩).
- "다시 만들어줘"는 홈피 첫 화면 오토바이 그림 이야기(다른 스레드). 03·04 숏츠 배포는 형님 확인 대기.
- 12-14 21:3x KST 10곡 MJ 20장 완료(jobs_s10.txt, 10-06은 대기열에서 빠져 재제출). 고르기 페이지 picker_s10 → da54ff31-d5c3-4099-8fba-56d1a23a2a46 (https://claude.ai/artifact/TxiMSbb8Qm9WaZCRpT8pTo), db picks/s10.
- 11곡 프롬프트 준비 완료(mj_hs1_s11.py/json, 금지어 통과). 오늘 MJ 사용량(09·10곡 40장 + 숏츠 세로 약 25장)이 하루 한도(최대 60장)에 닿아 11곡 제출은 다음 날(12-15)부터. 주입 스크립트 형식은 /tmp/inj11.js와 같음(_t11(i) → Return, 대기열 1 이하일 때만).
- 주의: relax 대기열은 같은 계정 다른 작업과 공유. 대기열이 차면 "대기열에 프롬프트가 너무 많습니다"가 뜨고 제출이 버려짐(경고 아님) → 대기열 1 이하일 때만 넣고, 끝나면 빠진 장면을 확인해 다시 넣기. 검사 정규식의 moderat는 프롬프트 속 'moderator'와 겹치니 프롬프트 줄은 빼고 검사.
- 12-15 형님 참고용 Suno 훅 2개(작업 지시 아님): GH::ST "Neurotronium"(어두운 사이버펑크 그림+전자음악, suno.com/s/bkpI57Do7mluWGyg), "Level Up"(검은 배경에 노란 하트 파티클 세로 클립, suno.com/s/iSDrZog4Uw6tkrnP). + "Old World, New World"(세로, 낡은 골목에서 사방치기하는 아이 일러스트에 음파 효과, suno.com/s/a1vHdKqbnRUykpdE). + "NO MIRROR-GISELLE (5.5)"(어두운 청록 톤 실사 뮤비풍 영상, suno.com/s/eLqUhXGNOmZGfauZ). + "ECLIPSE — LIGHTS OFF, EYES ON"(세로, 걸그룹 앨범 커버풍 흑백 톤 + 가운데 한글 가사 자막 + 큰 영문 타이틀, suno.com/s/xIkH90Sm2rDSoAqF). + "TO WHOM IT MAY"(사람이 고전 게임하는 홈비디오 실사 클립, suno.com/s/mQFn6AL8Er1wysB3). + 같은 곡 전체 페이지(suno.com/s/GTUzixLBBKmQGIzE), 스타일 "90년대 분위기 120bpm 블루스 힙합 트랩", 3:17. + "Simulation (Hyperdine 리믹스)"(일렉트로 인더스트리얼, 약 4분 16초, 어두운 사이버 여성 커버, suno.com/s/vWgVeKX3ts6Z5fEi). + "I'll Be Back"(by hic, 스파게티 웨스턴+인더스트리얼 록+시네마틱, 휘파람 인트로, 4:37, suno.com/s/AM0BAQXNsGjabWLF). + "We Are GentleFreaks"(NovaCraft, 아카펠라·R&B·비트박스·보코더·하모나이저, 3:36, 사이키델릭 커버, suno.com/s/HKxV7NHwSmCyYGj3). + "부딪히다 (Run into it)"(Navi, 실험적 얼터너티브 포크·글리치 일렉트로니카·아트 팝, 3:47, suno.com/s/lcJhWMwdMDMfd2NU). + "내 안에 너, 어떻게 지내?"(유진, 국악·랩·발라드, 감성 수채화 방 커버, 약 2:5x, suno.com/s/htSVY5aiHuqXZTyu). + "저기 그녀가 바람을 불어넣네"(TO WHOM IT MAY와 같은 만든이, 레게톤·드릴, 약 1:5x, suno.com/s/X3ZslQ9EEpTJhdQq). + "ERROR 404: SAME NOT FOUND"(namu, 하이퍼팝·인더스트리얼 일렉트로닉 팝, 로봇 보컬, 3:36, suno.com/s/szFJfw2jUEW3hWjK). 숏츠·훅 스타일 참고로 기억.
- 12-15 15:39 KST 형님 09곡 선택 받음 → w1/hs1/picks_s09.json (13번은 재전송 기준 4번 하나, 20번은 2장). 고르기 페이지 복사 라벨이 '04-'로 고정돼 있던 것 09/10 페이지에서 수정.
- 12-15 형님 10곡 선택도 받음 → w1/hs1/picks_s10.json (08·12번은 2장).
- 12-15 16:1x KST 11곡 MJ 20장 완료(jobs_s11.txt, 경고 없음). 고르기 페이지 picker_s11 → 9f65da45-bcd0-466b-b06b-3ef3e25f1147 (https://claude.ai/artifact/Lgd3Nw32k3SzersbiU1v5U), db picks/s11. 다음: 12곡 프롬프트(12-16 제출).
- 12-15 17:0x KST 형님 11곡 선택 → w1/hs1/picks_s11.json. 다시 만들기 5장(15·16·17·18·20) 형님 구도대로 재생성(jobs_s11.txt의 r), picker_s11 해당 장면 그림 교체(v=7). 형님 재선택 대기.
- 12-15 18:2x KST 11곡 재선택 반영(15=4,16=1,20=4). 17·18 2차 재생성(17 손잡기+인사, 18 곤룡포+양옆 따봉), picker_s11 v=8. 형님 17·18 선택 대기.
- 12-15 20:0x 형님 11곡 최종 선택 저장(17=1 s판, 18=4 s판). 12곡 프롬프트 준비(mj_hs1_s12.py, 전쟁·박해·도굴 장면은 평화적 상징, 금지어 통과) → 12-16 제출.
- 12-15 22:1x KST 유튜브 05 롱폼 공개 https://youtu.be/xKATiuzStts (재생목록 [고1] 한국사 암기송). 06 업로드 창 열어 둠(형님 파일 선택). 01~04 숏츠는 형님 PC Downloads에 넣음(hs1_0N_shorts.mp4), 05·06 숏츠는 아직 없음.
- 12-15 22:15 KST 유튜브 06 롱폼 공개 https://youtu.be/sgBtPjYTfeY (재생목록 [고1] 한국사 암기송). 오늘 롱폼 2곡 완료. 다음 롱폼: 07·08. 형님: 숏츠(01~04)는 12-16에 올리기, 12-16 00시(KST) 이후 12곡 MJ 이미지 계속(mj_hs1_s12.json).
- 12-16 01:0x KST 12곡 MJ 20장 제출(경고 0). 12-09(외규장각)만 '시작 중'에서 안 끝남(jobs_s12.txt PENDING) — 재제출하지 말고 끝나면 picker에 추가(img/12-09_N.webp, v 올리기). 고르기 페이지 picker_s12 → 60d8cd15-7845-425c-a854-d534138e0ac6 (https://claude.ai/artifact/CxdJCMJcueDoQhBxjw8qem), db picks/s12. 페이지 MJ 헬퍼: q12c.js 방식(/tmp, 공통 P/M/T + 장면).
- 12-19 숏츠 화면 구도 v5 확정(형님 OK, 다른 스레드): 다음 숏츠부터 적용. 규칙 /mnt/project-files/shorts_layout/숏츠_구도_v5_규칙.md, 시안 구도정리안_원본화면.jpg, 예시 layout_v5_mock.html. 맨 위 230px 비움 → 노란 딱지·큰 제목·작은 주소, 연도·핵심어 top 520px 한 줄, 가사 자막 bottom 430px 두 줄(핵심어 금색), 1500px 아래 비움.
- 12-20 19:0x KST 13곡(연대표송) MJ 20장 제출(경고 0, mj_hs1_s13.py, 전쟁 장면은 평화적 상징). jobs_s13.txt. 주의: 스크레이퍼가 같은 계정 다른 사람 작업까지 잡을 수 있음(13-01 후보 4개 중 8e558fa8만 우리 것) → 후보가 여럿이면 받아서 눈으로 확인. 고르기 페이지 picker_s13 → 77dd51bf-97a5-40ea-ae2f-3571a21e2e46 (https://claude.ai/artifact/FoUrSaL1JaFAAJYFjAoAXw), db picks/s13. 형님 선택 대기: 08(picks/s08 비어 있음), 12(02·06만), 13. 12-09는 여전히 없음.

## 2026-12-21 08곡 3단계 주인공으로 다시 (v3)
- 3단계 기준: char_growth/final_picks.md 하단 참고. 상반신 G9_2_body130, 전신 I11_2_body130(로컬 편집본). MJ oref는 84ce905c idx1(0_1.png, 전신·장화) 사용.
- 프롬프트 mj_hs1_s08v3.py/json (armor 금지어 → lamellar coat 등, teen/chibi 안 씀). 20장 경고 없이 완료(12-21 새벽). MJ 사용 12-21: 편집 8 + 08곡 80 = 88장(20+2잡)... 잡 기준 22.
- jobs_s08v3.txt, 고르기 페이지 picker_s08v3: https://claude.ai/artifact/5cyLwmvqVTTLetBucSg4Ar (db picks/s08v3)
- 12-21 형님 지시: MJ 하루 한도 없음(Relax로 천천히). 한 장씩·2분 30초 간격·경고 즉시 중단은 그대로.
- 12-21 새 그림 설정(형님 OK): 한 장면=외울 단어 하나=동작 하나, 기억 소품 크게, 인물 가운데 표정·몸짓, 주인공은 사건에 직접 참여, 웃음 3~5. 문서 https://claude.ai/artifact/LEvTJ5aBd4RztpHiuBLEVE · 08곡 v4 mj_hs1_s08v4.json

## 12-21 08곡 그림 새 방식 (형님 선택: 사건 먼저, 주인공 나중)
- oref ow 60/35로 함께 그리면 주인공이 사건을 덮음 → 사건만 먼저 그림(mj_hs1_s08v5_event_test.json, oref 없음, 오른쪽 1/3 비움)
- 그다음 작업 페이지 편집기 → '추가'(레퍼런스 이미지) 기록 맨 앞의 주인공 전신(backup/chars/stage3_duo_fullbody.jpg = 어깨 넓힌 최종본) 선택 → "add the two young heroes from the reference image, same faces, hair and outfits, at normal adult height, on the right side ..., keep everything else the same"
- 얼굴이 가장 고르게 나옴. 기록: backup/w1/hs1/jobs_s08v4_test.txt, 그림 /mnt/project-files/hs1_s08v4/
- 12-21 형님 결정: 주인공은 특별 장면(2~3장)만, 나머지는 가사 장면만. 역사 사실을 찾아보고 실제 모습에 맞춰 그림. 영상은 화면 맨 위에 연대표 이어 붙이기.
- 08곡 v5 20장면 완료: picker_s08v5 (db picks/s08v5), 프롬프트 mj_hs1_s08v5.json, 작업 ID jobs_s08v4_test.txt
- 12-21 20:0x KST 08곡 그림 최종 확정(picks_s08v5.txt) → /mnt/project-files/hs1_s08v4/final/08-NN.jpg (16=4칸 글자없음, 17·17b, 18=이순신 정면). 다음: 08 노래(연장 클립 b07957ab/3603aac1 가사 확인·선택·Studio 내보내기) → 롱폼(맨 위 연대표 포함).
- 12-22 17:3x KST 08 롱폼 완성: 교훈 연장 b07957ab(제목 '…교훈 A') → Studio 내보내기 f9986f19 → aud/shs1_08.mp3 = 원본(aud/orig/shs1_08.mp3) 186.84초 + 연장(40ms 크로스페이드) 216.0s. cfg hs1/build_cfg_hs1_08.py(장면 28, 맨 위 연대표 612→1636, tlx 1426·1597·1636). 08-17b는 그림 안에 재생 버튼 모양이 있어 뺌. 직업탐방 #6 라면 끓이는 사람(고온 면류 수화 처리 전문가) MJ dbba2776 0_2 → hs1/job8.jpg, make_quiz. 결과 out/hs1_08_longform.mp4 212.3s → project hanguksa1/songs/video/. 유튜브 업로드(07·08) 형님 파일 선택 대기. 올리면 홈피 스레드에 주소 전달(스킨 /*AMGI-A1SONG*/ S 배열, tskin/README_data.md).
- 12-22 형님: "12번 13번도 주인공이 계속 서있네 주인공없이 가사내용에 맞는 내용으로 기억에 남게 멋있고 재밌는 내용으로 다시 만들어줘" → hs1/mj_hs1_s12v2.py·s13v2.py(08 v5 꼬리말 + 08 고른 그림 sref). 12v2 한 장씩 넣는 중(2분 30초 간격, 경고 확인).
- 12-22 18:2x 12v2 1차 20장(jobs_s12v2.txt, 경고 0) 실패: 08 고른 그림 2장 sref --sw 100을 붙였더니 20장이 모두 위에서 내려다본 비슷한 군중 그림(소품·장면 구분 안 됨). sref 빼고 08 v5 꼬리말 그대로로 다시(s12v2·s13v2 수정). 화학결합송 스레드가 MJ 10장 넣는 중 → 끝났다는 연락 오면 12 2차 → 13.
- 08 미리보기(핸드폰용 540p) 아티팩트 https://claude.ai/artifact/RVhBAZnFMJApeY7qpGNkux
- 12-22 20:0x 다른 스레드 전달: 형님 지시로 앞으로 릴스·숏츠에 ① 첫 화면 학년+훅 문구 ② 친구에게 보내기 ③ 시리즈 번호·다음 편 안내. render_w1v2/v3.html에 들어감(브랜치 claude/project-thread-ngturf, PR 9). cfg 값 grade·hook·series·next·sh_end. 캡션 양식 backup/w1/STYLE_GUIDE.md 맨 아래. 한국사1 숏츠 만들 때 render_v.html에 같은 블록 옮겨 적용.
- 12-22 20:4x 12곡 2차(sref 없음) 20장 → 고르기 아티팩트 https://claude.ai/artifact/7qRzP1k3CiqkBGHXNvJYT5 (slug 3759eee1-4156-47fa-9833-9fd42c9646dc, db picks/s12v3, jobs_s12v3.txt). 주의: 작업 id 긁을 때 innerText 길이>200 되는 가장 가까운 조상만 봐야 함(멀리 올라가면 옆 작업 글이 섞여 다른 스레드 그림이 잡힘 → 12-03이 화학 그림으로 잘못 들어갔다 고침). 13곡 넣는 중.

## 2026-12-22 12곡 3차(v4) 완료
- 17장(02~17,20) MJ 제출, 경고 없음. 잡 ID: backup/w1/hs1/jobs_s12v4.txt
- 고르기 페이지 3차: https://claude.ai/artifact/CpRXcFCpbFqWvHuuKsPj8R (slug 5fb39923-34a2-480a-a2a8-0983b8cd6866, db picks/s12v4), 01·18·19는 2차 선택 유지
- 스크랩 팁: 프롬프트 본문 60~100자 구간으로 매칭(_scr), 앞부분은 공통 접두라 안 맞음
- 13곡 v3(mj_hs1_s13v3.json) 제출 중: 13-01~03 완료
- 13곡 v3 20장 제출 완료(경고 없음). 잡 ID: backup/w1/hs1/jobs_s13v3.txt
- 13곡 고르기 페이지 3차: https://claude.ai/artifact/3Mz4bjjEJ3Ra9gooJWZ9pX (slug 13205186-73f4-4b20-9a8e-a9072f7ba0d4, db picks/s13v3)
- 다음: 형님 선택 받으면 12·13 cfg/롱폼. 척화비는 실제 문구 PIL 덧씌우기.

## 2026-12-23 16:xx KST 13곡 롱폼 + 시작 화면 붓글씨
- 13곡 롱폼 완성: 교훈 연장 b6cfab5a(제목 '한국사1 연대표송 13 교훈 A') → Studio 내보내기 a63b63b3 → aud/shs1_13.mp3 = orig 193.24s + 연장(40ms). al_hs1_13.json, hs1/build_cfg_hs1_13.py(25장면, 가사 연도마다 tlx 49개), 퀴즈 job13 '반려견 유산소 퍼스널 트레이너→개 산책 알바'. out/hs1_13_longform.mp4 219.4s, 미리보기 아티팩트 KDKH79fyC1r4Jo7xJ8Dv1V에 추가.
- 13 고른 그림: 14=d4a24bab k3, 16e=5fa578c5 k1(거북선), 16w=3cca0242 k2(아타케부네). 14c 태조 즉위는 형님 '어좌는 궁 안' → 근정전 안 어좌·일월오봉도로 다시 그리는 중(나오면 105.3s 장면에 추가).
- MJ 이미지 프롬프트에 위키미디어 근정전 사진(원본·썸네일) 넣으면 '올바르지 않은 이미지 링크'로 실패. 어진 --oref는 됨. Gemini 무료 이미지 한도 소진(12-23).
- 시작 화면 새 시안(형님 선택 진행 중): 과목 = 조선궁서체(@noonnu/chosun-gs, 영상·UCC 사용 가능) 금빛 입체 + 빨간 붓칠(stroke.png, 글자 길이 맞춤), 제목 = East Sea Dokdo 진한 검정 입체 + 흰 빛, 둘 다 -4도. 목업 /tmp/bf/t5.html, 시안 https://claude.ai/artifact/3hAzqfHf5KaD8oG7C5uPFh. 형님 OK 후 07곡부터 적용.
- 12-23 17:3x 시작 화면 확정 = 6-나(형님 "앞으로 2번째 내용으로 시작"): intro5.js 기본값 style 4(과목·제목 East Sea Dokdo, 과목 금빛 입체+빨간 붓칠 fonts/stroke.png, 제목 진한 검정 입체+흰 빛, skewX -12도, 숫자 앞 .14em). 01~06 cfg는 intro5 지정이 없어서 다시 렌더하면 새 화면이 됨 → 01~06을 옛 모습으로 다시 뽑을 일 있으면 cfg에 intro5:{style:1,border:'2'} 넣기. 공용 설정 /mnt/project-files/title_style/(README·intro5.js·글꼴·붓칠). 07~13 seg 000만 다시 렌더.
- 13곡: 1392 태조 즉위 = 형님 Gemini 그림(img/hs1_13v3/13-14g.jpg, 왕 쪽 줌인 zin), 바로 뒤 한양 건설 14_3, 1414는 15_1. render_hs1.html에 장면 zin=[origin,배율] 추가.
- 12-23 23:3x KST 07·08 롱폼 PC 다운로드\yt1223에 넣음(25MB 넘어 24MB 조각으로 보내고 PC에서 합침, MD5 확인). 유튜브는 형님이 내일 PC에서 '파일 선택'만 하시면 제가 제목·설명(hs1/yt_hs1.md 07·08) 채움. 이 스레드의 PC 화면 제어는 Chrome이 '읽기 전용'이라 파일 창 조작 불가.
- 12-23 07 숏츠 완성: hs1_07_shorts_1223.mp4(57.2초 = 2.3~50.3초 + 세로 퀴즈 엘리베이터 안내원) → project video/1223/, PC yt1223. 새 틀 hs1/shorts/render_hs1v5.html(v5 구도: 노란 딱지·큰 제목·주소/친구 보내기 6초 교대, 훅 첫 4초, 다음 편 카드 끝 6초, 유물 카드 top 660) + build_vcfg_v5.py(번호 시작 길이 훅 다음편) + rend.js(RHTML 환경변수). 세로 그림 hs1/vert_s07.txt.
- 중요(세로 그림): 프레임 재구성 프롬프트에 원래 장면 문장을 넣으면 아래쪽에 주인공이 한 번 더 그려짐. "keep the original scene unchanged in the middle, the new area above is ..., the new area below is empty ... with nobody standing there" 처럼 새로 생기는 부분만 쓰기.
- 12-24 00:0x KST 08 숏츠 완성: hs1_08_shorts_1223.mp4(57.2초 = 2.2~50.2초 + 세로 퀴즈 라면) → project video/1223/, PC yt1223. 세로 그림 hs1/vert_s08.txt. 오늘 MJ 약 34장 사용 → 09~13 숏츠(세로 약 32장)는 다음 날부터. 장면 목록: 09(01_0,17_0,02_0,02_2,03_3) 10(01~08b) 11(01~06) 12(01,15,02~06) 13(01~06).
- 주의(12-23): /mnt/project-files에 mp4를 복사하면 컨테이너 구조가 바뀜(크기 +5875바이트, MD5 다름). 영상·소리 스트림 해시는 같으니 내용은 같음. 조각 나눌 때는 원본(/home/claude/w1/out)에서 split, MD5 비교도 원본 기준으로.
- 12-24 PC yt1223에 09·10 롱폼 합침(원본 MD5 일치: 09 8dead0ca…, 10 dd43633c…). 11~13 조각은 parts/에 준비됨.
- 12-23 17:30 09~13 숏츠 완성(각 57.2초, 세로 그림 = 롱폼 그림 MJ 9:16 재구성) → project video/1223/hs1_NN_shorts_1223.mp4, PC yt1223. 11~13 롱폼도 PC yt1223에 합본(MD5 원본과 일치), 조각은 yt1223/parts_backup_20261223. 세로 그림 기록 hs1/vert_s0910.txt·vert_s1113.json. 09·11 숏츠는 25MB 넘어서 crf 23으로 다시 인코딩. MJ 고해상도 받기: cdn .../0_k_2048_N.webp(816x1456 원본 크기, 빠름). yt_hs1.md에 09~13·숏츠 공통 제목/설명 추가. 남은 일: 형님이 PC에서 파일 선택 → 제목·설명·재생목록 입력, 하루 롱폼 2곡(07·08부터).
