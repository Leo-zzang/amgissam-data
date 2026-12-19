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

## Midjourney 사용 규칙 (2026-12-19 형님 지시)
- **Fast 시간은 동영상 만들 때만 쓴다.** 이미지는 모두 Relax 모드로 그린다.
- 움직이는 영상은 5분 영상 5~6편이면 충분하다(Fast는 그 분량에 맞춰 아껴 둔다).

## 주기율송 영화판 진행 (2026-12-19)
- 콘티: Claude Doc https://claude.ai/artifact/TxjgJ5yZZz37qcQKkoNUi8 (약 5분 20초, 물 스타일, 원소 히어로 소환, 주인공 마무리 엔딩).
- 그림: /mnt/project-files/periodic_song/ (heroes_v2/final 원소 히어로 20명 확정, img_entrance 등장·마무리 장면).
- 주인공 갑옷은 홈피 첫 화면(guard4 여·guard5 남: 검은 강철 + 금 리벳·금 메달, 남 청록빛 + 초록 목도리) 기준, 여자 빨강은 연하게. 얼굴 기준 E4b https://cdn.midjourney.com/fb92f09a-a11c-4fc9-970d-ce44913b8d58/0_0.png
- 노래는 영상이 끝난 뒤 영상에 맞춰 마지막에 만든다.

## 그림 고르기 페이지 규칙 추가 (2026-12-19 형님 지시)
- 형님이 고른 뒤에는 **선택 안 한 그림은 지우고 고른 그림만 남겨서** 다시 보여 드린다(페이지와 저장 폴더 모두). 다시 만들기 표시된 장면은 새 그림으로 바꿔 넣는다.
- 주기율송 주인공 기준 확정(12-19 형님): D5_4 https://cdn.midjourney.com/65ce5a3c-8356-4115-aa86-b8d4dd4300c3/0_3.png , D6_1 https://cdn.midjourney.com/a80f13ae-6e4b-45c5-ad7a-d1ed5b5f63ba/0_0.png (여 홈피 얼굴, 남 매끈한 얼굴 + 홈피 갑옷). 선택 기록 /mnt/project-files/periodic_song/img_entrance/main_ref.json
