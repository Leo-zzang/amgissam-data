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

## 실사 캐릭터 (2026-12-09 형님 결정)
- 홈피 두 주인공(guard4 빨강 단발 소녀, guard7 고글·녹색 스카프 소년)을 Midjourney로 실사화. 형님 선택: **A3** = https://cdn.midjourney.com/ca56175b-e28a-4ac7-bc03-5c227f0f00ae/0_2.png
  - 주인공 얼굴이 바뀌면 안 됨 → 둘이 나오는 그림은 A3를 `--oref`(얼굴 기준)로 넣는다.
  - **여자 주인공 머리색은 핑크로 바꿀 예정**(형님 지시). 프롬프트에 'pink bob hair'로 쓴다.
- 악역 4명: 판타지 악당안(마녀·졸음 대왕 등)은 형님이 '이상하다'고 해서 폐기. **일진·조폭 느낌 + 주인공처럼 갑옷**으로 간다.
  - 갑옷 색: 악역은 검정·짙은 회색 갑옷으로 통일, 포인트 색으로 구분. 일진 대장 = 검정+보라, 일진 언니 = 짙은 회색+남색, 덩치 행동대장 = 무광 검정+짙은 금색, 동네 보스 = 흑철+은색.
  - 핑크·빨강·초록은 주인공 색이라 악역에 쓰지 않는다.
  - 경고 방지: 무기·폭력·담배·문신·gang/mafia/bully/chain 단어 금지, 손은 주머니·팔짱('empty hands'). 그래도 MJ가 칼을 넣는 경우가 있어 결과에서 걸러 낸다.
- 프롬프트·결과: 프로젝트 파일 real_duo/ (villain3_armor_prompts.json 등).
- **악역 확정 (2026-12-09 형님 선택)**: 원본 그림
  - 일진 대장 K1-1: https://cdn.midjourney.com/463a8b87-d01a-4566-ac45-8cb589d94948/0_0.png
  - 일진 언니 K2-1: https://cdn.midjourney.com/042c3391-81fd-4eef-b6cd-b1042297e5d2/0_0.png
  - 덩치 행동대장 K3-3: https://cdn.midjourney.com/ae8d56d3-7ba8-4cf7-933e-5858730a1f47/0_2.png
  - 동네 보스 K4-2: https://cdn.midjourney.com/2b0201c3-dd56-4aa2-840d-d33c50d305b3/0_1.png
  - 이후 악역이 나오는 그림은 각자 위 그림을 --oref로 넣어 얼굴을 고정한다. 미리보기: 프로젝트 파일 real_duo/final/
