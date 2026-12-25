# 한국사1 새 01곡 (주인공 없이, 사실적인 그림 + 오른쪽 실제 자료 카드)
- 가사 lyrics_01.md, 장면 scenes_01.py → mj_01.json, 작업 ID·고른 번호 jobs_01.txt, 카드 합성 card.py, 유물 사진·출처 relics/credits.tsv
- 배운 점: sref·oref 없이 `--style raw`, 앞에 "cinematic film still", 꼬리말에 "Korean people with black hair and East Asian faces"를 넣어야 서양인 얼굴이 안 나온다. 움집은 "squat dome, low like haystacks, thatch lying on the ground, small straw cap"이라야 암사동 모양이 된다.
- 유물 사진은 Commons를 크롬으로 열어 화면을 저장해 가져온다(컨테이너는 위키미디어가 막힘). cdn.midjourney.com은 컨테이너에서 받아진다.
- 결과: project-files/hanguksa1/songs_v2/01/
- 자막 80px(형님 확정, 새 20곡 모두). 빗살무늬 토기는 MJ가 모양을 못 그려 pot.py로 실제 사진을 합성.
- 고르기 페이지: https://claude.ai/artifact/8FSuT4CUDmijjCZTxDrSY1 (slug 3ab458f5-1d99-473d-bf1f-bc082ac9c4d2, db picks/s01new). build_picker.py → mkpage.py로 다시 만듦. picker/img는 올리지 않음(작업 ID로 다시 받기).
- 다음: 형님 선택 → 영상 → 노래.
- 노래 스타일(형님 선택 12-26): B. 국악 힙합 — 거문고·대금+808 베이스, 100bpm, 남자 랩+여자 후렴. 문구는 project-files/hanguksa1/songs_v2/01/01곡_Suno입력_국악힙합.md. 영상 완성 뒤 최신 가사로 생성.
