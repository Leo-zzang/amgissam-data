# 암기쌤 시작 화면 제목 스타일 (2026-12-23 형님)

확정(2026-12-23 형님 '앞으로 2번째 내용으로 시작'): 6-나 = 과목·제목 모두 East Sea Dokdo. 과목 금빛 입체 + 빨간 붓칠, 숫자 살짝 띄움, 글자만 기울임꼴. 예시 sample_6na.jpg.
실제 영상 코드: intro5.js 의 style 4 (#i5.v4) — 암기송 render_hs1.html 이 이걸 씀. fonts/esd.woff, fonts/stroke.png 필요.

파일
- t7.html: 목업. 사용 t7.html?f=CG|E&c=g&s=과목&tag=라벨 (bg.jpg를 같은 폴더에 두면 배경)
- stroke.png: 빨간 붓칠 (1500x260, 색 #8C0E16, 과목 글자 길이에 맞춰 100%x100%로 늘림)
- chosungs-normal.woff: 조선궁서체 (조선일보 무료 글꼴, 영상·UCC 사용 가능 https://www.sandollcloud.com/font/FREE/6221.html)
- esd.woff: East Sea Dokdo (Google Fonts, OFL)

값
- 과목 줄(.sw): inline-block, padding 62px 160px 70px, background stroke.png center/100% 100%, 수평(돌리지 않음)
- 과목 글자(.s i): East Sea Dokdo 150px, line-height .95 (조선궁서체 6-가는 안 씀), transform skewX(-12deg)
  금빛 linear-gradient(180deg,#FFF6DC 0%,#F3D9A0 55%,#D9AE62 100%) 글자 채움
  입체: drop-shadow(1px 1px 0 #6b3a12) (2px 2px 0 #5a300e) (3px 3px 0 #4a270b) (4px 5px 4px rgba(0,0,0,.7))
  숫자 앞 띄움: 마지막 숫자를 <span style="margin-left:.14em">로 (한국사1 → 한국사 1 느낌, 공백보다 좁게)
- 제목(.t): East Sea Dokdo 300px, #000, skewX(-12deg), line-height 1.0
  입체+흰 빛: text-shadow 2px 2px 0 #3a3a3a, 4px 4px 0 #2e2e2e, 6px 6px 0 #222, 8px 9px 6px rgba(0,0,0,.6), 0 0 14px #fff, 0 0 28px #fff, 0 0 50px rgba(255,255,255,.95), 0 0 80px rgba(255,255,255,.75)
- 배치: 가운데 세로 정렬, 과목 아래 margin 10px, 제목 margin-top -10px
- 제목 줄이 1780px보다 넓으면 그 줄만 글자 크기를 줄임 (intro5.js)
