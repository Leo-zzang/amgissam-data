# 한국사1 새 01곡 (주인공 없이, 사실적인 그림 + 오른쪽 실제 자료 카드)
- 가사 lyrics_01.md, 장면 scenes_01.py → mj_01.json, 작업 ID·고른 번호 jobs_01.txt, 카드 합성 card.py, 유물 사진·출처 relics/credits.tsv
- 배운 점: sref·oref 없이 `--style raw`, 앞에 "cinematic film still", 꼬리말에 "Korean people with black hair and East Asian faces"를 넣어야 서양인 얼굴이 안 나온다. 움집은 "squat dome, low like haystacks, thatch lying on the ground, small straw cap"이라야 암사동 모양이 된다.
- 유물 사진은 Commons를 크롬으로 열어 화면을 저장해 가져온다(컨테이너는 위키미디어가 막힘). cdn.midjourney.com은 컨테이너에서 받아진다.
- 결과: project-files/hanguksa1/songs_v2/01/
- 자막 80px(형님 확정, 새 20곡 모두). 빗살무늬 토기는 MJ가 모양을 못 그려 pot.py로 실제 사진을 합성.
- 고르기 페이지: https://claude.ai/artifact/8FSuT4CUDmijjCZTxDrSY1 (slug 3ab458f5-1d99-473d-bf1f-bc082ac9c4d2, db picks/s01new). build_picker.py → mkpage.py로 다시 만듦. picker/img는 올리지 않음(작업 ID로 다시 받기).
- 다음: 형님 선택 → 영상 → 노래.
- 노래 스타일(형님 선택 12-26): B. 국악 힙합 — 거문고·대금+808 베이스, 100bpm, 남자 랩+여자 후렴. 문구는 project-files/hanguksa1/songs_v2/01/01곡_Suno입력_국악힙합.md. 영상 완성 뒤 최신 가사로 생성.
- 12-26 6장(06~10·14) 다시 그림: scenes_01r.py, 이유 redo_why.json, 고르기 https://claude.ai/artifact/KmzzrdXyvBWfwwrAFFiMCJ (slug 980cf6c8-7848-4283-8ee5-341e005ecc27, db picks/s01redo). 나머지 14장 확정(12번만 2번 그림).
- 영상: ../video/ (build_01.py → cfg_01.json → rend.js, 틀 render.html). 노래 전이라 한 줄 4.8초. 노래가 나오면 줄마다 시작 시각을 al_01.json(46개 배열)로 넣고 다시 뽑는다. 미리보기 project-files/hanguksa1/songs_v2/01/영상/.

## 노래와 완성본 (2026-12-26)
- 형님 선택: 후보 1 (suno a8f4b87d, 3:36, 좋아요 확인). Studio 내보내기 8ba8b175 → 01곡_노래_국악힙합.mp3
- 자막 시각: video/al_01.json. 렌더: `DUR=216.4 python3 build_01.py` 후 rend.js 4구간 병렬(1080p 약 5분), concat -c copy, 노래 합치기.
- 검수: 음성 인식(faster-whisper medium)으로 전체 가사와 줄 시작 시각 대조.
- Suno 요령: 스타일 칸은 타이핑하면 글자가 빠지므로 form_input, 옵션 '지속' 3:40, 86bpm, 첫 줄을 [Verse 1] 안에 두면 긴 앞 연주가 준다.
