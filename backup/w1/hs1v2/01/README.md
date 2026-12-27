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

## 화면 확정 (2026-12-26 형님)
- 홈피 문구 두 줄(www.amgissam.com / 무료기출문제)은 오른쪽 위, 43·48px. 자료 카드가 뜨면 문구는 숨기고 카드가 사라지면 다시 나온다(render.html 끝 스크립트).
- 연대표: 배경 진하기 25%, 노란 연도 68px(지난 연도 50), 흰 사건 이름 50px(지난 것 38), 검은 테두리.
- 가사 자막: 80px, 아래에서 60px, 항상 한 줄. 긴 가사는 build의 SPLIT, 숏츠는 split_NN.json으로 노래 박자에 맞춰 둘로 나눈다.
- PC로 보내는 파일은 하나 25MB까지: 롱폼은 `ffmpeg -c:v libsvtav1 -preset 6 -b:v 725k -pix_fmt yuv420p10le -c:a aac -b:a 160k`(3분 36초 = 24MB, 4코어 약 10분).

## 유튜브 올리기 규칙 (2026-12-26 형님)
- 영상을 올릴 때 썸네일도 같이 올린다. 영상 파일과 롱폼·숏츠 썸네일을 같은 폴더에 넣고, 공개 전에 썸네일까지 건다.
- 롱폼 썸네일 = 관심을 끄는 멋지거나 예쁘거나 재미있는 그림(12-27 형님) + 왼쪽 6-나 붓글씨. `node thumb_long.js 그림 "고1 한국사1" "제목1|제목2" 출력.jpg`. 인물은 오른쪽에. 숏츠 썸네일 = 국제 무역 스타일(남색 바탕, 학년 글씨 크게).

## 숏츠 배치와 움직이는 장면 (12-26 형님 지시)
- 숏츠 문구는 v5 그대로(/mnt/project-files/shorts_layout/숏츠_구도_v5_규칙.md): 노란 딱지, 제목 68px, "amgissam.com · 예상기출·심화문제 무료". 처음부터 끝까지 보인다. 훅·친구 보내기·다음 편 문구는 넣지 않는다.
- (16:54~17:04 형님) 화면을 최대한 넓게: 문구는 왼쪽 맨 위, 유물 사진·표는 오른쪽 맨 위, 가사 자막은 아래(72px 한 줄). 기본 틀 render_short.html = 휴대폰에서 안 가려지는 자리(위 130px, 아래 235px), render_short_wide.html = 끝까지 붙인 것(위 28px, 아래 64px). 형님 선택 대기.
- 얼굴이 잘리지 않는 세로 그림(--ar 9:16)만 쓴다. 얼굴이 제목에 걸리면 그림을 아래로 내리고 하늘을 이어 붙인다.
- 숏츠에는 움직이는 영상이 없어도 된다. 롱폼에는 움직이는 멋진 장면을 하나씩 넣는다. 미드저니 Fast는 다른 데 쓰므로 여기 쓰지 않는다. 수노 영상 크레딧 600은 아껴 쓰고, 구글 Flow 무료 크레딧은 화학결합송이 먼저.
- 숏츠 썸네일: 곡에서 가장 멋진 그림(말 달리기·행사) + 남색, 학년 글씨 크게. `node thumb_short.js 그림 학년 제목1 제목2 "노래로 외우는" 출력.jpg`. 제목 위에 빨간 띠 "노래로 외우는", 제목 두 줄은 같은 흰색, 글자 크게(12-26 형님).
- 숏츠: `python3 build_short.py 번호 시작 끝` → `mk_short.sh 번호 시작 끝 노래.mp3 출력.mp4`
- 움직이는 장면 프레임은 `video/clip번호/장면/0001.jpg…`(24fps). 틀(render.html, render_short.html)은 scene.vf를 지원한다.
- 수노: 노래 크레딧과 영상 크레딧은 따로다(12-26 노래 11,386 / 영상 600 / 받기 59).
- 03 고르기 페이지: https://claude.ai/artifact/4cs9o9DTmthGpVzDeHC6FX (slug 1d4d5ae0-0536-431a-bd24-09234f2b6556, db picks/s03new). 그림은 one.html 안에 들어 있음
- 형님이 파일을 안 골라도 썸네일 거는 법(12-27): 크롬 MJ 그림 주소에서 `thumb_browser.js`(글자 윤곽은 `python3 video/thumb_paths.py 학년 문구 제목1 제목2`)를 실행 → tile(0~2)마다 screenshot → 스튜디오 페이지에 임시 file input을 만들어 upload_image → 캔버스로 합쳐 #file-loader에 넣기. 롱폼은 watch 화면 2.6초를 캔버스로 띄워 screenshot. 01 숏츠 그림 = MJ 0fccf9e9-…/0_1.png, 170px 내림.
- 유튜브 맞춤 썸네일은 하루 한도가 있다(12-27 새벽 1시 27분에 걸림). 01 숏츠는 썸네일을 건 뒤 공개(형님 카드).
- 썸네일 거는 가장 쉬운 법(12-27 확인): 썸네일을 `thumbs/`에 커밋·푸시 → 유튜브 스튜디오 페이지 JS에서 raw.githubusercontent.com 주소를 fetch → File → #file-loader에 넣고 change. 형님이 파일을 고르지 않아도 됨.

## 롱폼 썸네일 취향 (12-27 형님)
- 갑옷 입고 달려오는 주인공 + 뒤에 말 탄 여러 명 + **카메라와 눈 마주침** + 잘생김 + 다이내믹. 파란 옷에 고개 숙인 그림은 "별루".
- 배치: 얼굴 가운데 크게, 과목은 왼쪽 위 빨간 붓칠, 제목은 아래 한 줄(`video/thumb_long.html`).
- 3번 곡부터: 롱폼 장면을 그릴 때 썸네일로도 쓸 멋진 그림을 곡마다 1장 이상 넣고, 썸네일은 그 롱폼 그림으로 만든다.
- 그림: 01 = MJ 52387743…/0_0, 02 = MJ 0892dd26…/0_3
- (12-27 형님) 롱폼 썸네일 확정 배치: 과목 붓칠 아래 빨간 띠 "노래로 외우는", 제목은 왼쪽에 여러 줄, 인물·말은 오른쪽. **글씨가 말·얼굴을 가리지 않게.** 그림에 왼쪽 여백이 없으면 MJ 작업 페이지 → 프레임 재구성 → 왼쪽 위 손잡이로 그림을 0.7~0.75로 줄여 오른쪽에 두고 제출(왼쪽을 이어 그려 줌). `python3 thumb_prep.py 원본 thumbL/hs1_NN.jpg 배율 가로 세로 감마` → `node thumb_long.js 그림 "고1 한국사1" "줄1|줄2" 출력.jpg "side=850&y=270"`. 영상 시작 화면도 intro5.side=1로 같은 배치.
