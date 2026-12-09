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
