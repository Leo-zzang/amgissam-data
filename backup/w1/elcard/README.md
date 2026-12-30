# 원소 영웅 카드 (2026-12-30)
- 원본: index.html·data.js(미리보기 페이지), build.py가 elcard/elcard.js를 만든다. 그림: elcard/img/1~20.jpg
- 홈페이지: 스킨 </head> 앞에 `<script defer src=".../amgissam-data@<커밋>/elcard/elcard.js">` 한 줄.
- 고1 통합과학(N1)·중2 과학(SC1·SC2) 메뉴 줄(#modes) 안에 영웅카드 버튼(div)을 넣는다. 과목을 늘리려면 KEYS에 추가.
- 과학 첫 화면(핵심요점정리) 위 주기율송·화학결합송 칸(#elSongs): N1·SC2. 곡을 바꾸려면 build.py의 SONGS·SONGKEYS.
- 되돌리기: 스킨에서 elcard.js 줄 삭제.
- 디자인(12-30 형님): 글씨는 주아체, 배경은 바다(img/sea.jpg·water.jpg). 적용 커밋은 스킨의 elcard.js 줄에서 확인.
