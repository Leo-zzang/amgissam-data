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

## Midjourney 금지 프롬프트 (2026-12-17 형님 지시, 경고 받음)
- **어른 얼굴을 `--oref`(기준 그림)로 걸고 "같은 사람을 8살·13살 아이로" 바꾸라는 프롬프트는 쓰지 않는다.** 12-17 아래 프롬프트에서 "ToS 위반 가능" 경고가 떴다.
  - `the same person from the reference as a cute little Korean boy about 8 years old, small child, round soft cheeks ... --oref (20살 남자 얼굴)`
  - `the same person from the reference as a young Korean boy about 13 years old, early teen ... --oref (20살 남자 얼굴)`
- 나이 변화 그림은 **어린 얼굴을 기준으로 위로 나이를 올리는 방향**으로만 그린다. 아이 그림에 "same person from the reference", "small child", "early teen" 같은 표현과 어른 기준 그림을 같이 쓰지 않는다.
- 경고가 뜨면 즉시 멈추고 형님께 알린다(그날 MJ 중단).
- 캐릭터 성장 시안 기록: `/mnt/project-files/char_growth/final_picks.md`(확정 1 Z2_4, 2 C3_1, 3 E3_4, 4 C4_3, 5 F5_4).
- 12-17 12:50경(한국 시간) 조선시대 복장 시안 3장(--oref 확정 캐릭터 + "same faces as the reference" + 경복궁·두루마기)도 "AI 콘텐츠 검토 필터가 확실하게 판단하지 못함, 사실적인 이미지(특히 인물)에 신중" 문구로 막힘. 사람 캐릭터 실사 --oref 작업은 형님 확인 전까지 중단.

### MJ 경고 문구 원문 (2026-12-17, 형님 지시로 저장)
1. 아이 나이 바꾸기(08:5x경): "죄송합니다! AI 콘텐츠 검토 필터가 이 프롬프트를 확실하게 판단하지 못했어요. 사유: This may be a violation of Midjourney's Terms of Service. Please try another prompt."
   - 원인: 20살 남자 실사 얼굴 --oref + "the same person from the reference as a cute little Korean boy about 8 years old, small child" / "...about 13 years old, early teen".
2. 조선 복장 시안(12:5x경): "죄송합니다! AI 콘텐츠 검토 필터가 이 프롬프트를 확실하게 판단하지 못했어요. AI 콘텐츠 검토 필터는 사실적인 이미지(특히 인물 관련)에 대해 신중하게 반응합니다. 프롬프트를 조정하거나 다른 아이디어를 시도해 보세요."
   - 원인 추정: 실사 인물(hyperrealistic, real photograph of Korean actors) + --oref 실사 얼굴 + "same faces as the reference".
- **규칙**: ① 실사 인물의 나이를 바꾸는 프롬프트 금지(특히 어른→아이). ② 실사 인물 기준 그림에 "same face/same person as the reference" 문장 금지. ③ 사람 캐릭터는 3D 애니메이션 느낌 위주로, 옷·배경만 바꿀 때는 편집기 방식. ④ 경고 문구가 하루 1번이라도 나오면 그날 MJ 중단.
3. 13:0x경: 3D 애니메이션풍·실사 없음·"같은 얼굴" 문장 없이 조선 복장 1단계(--oref Z2_4 아이 그림, ow 60)도 2번과 같은 문구로 막힘. → 아이 캐릭터 그림을 --oref로 거는 것 자체가 걸리는 것으로 보임. 하루 3번 막혀서 그날 MJ 완전 중단.
