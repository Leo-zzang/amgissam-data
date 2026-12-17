# 지도 요점정리 숏츠 (2026-12-17 시안)
- 지도: Natural Earth 10m (prep.py → map.js), 폰트: Noto Sans CJK KR Black (~/dl/kr-Black.otf)
- 장면 대본: s625.js(6·25 전선 변화, 60초), simjin.js(임진왜란, 63초). engine.js가 render(t) 그림.
- 렌더: `node rend.js s625.js /tmp/v/625 video` → `python3 audio.py /tmp/v/625.sfx.json 60 625.wav 523.25 118` → ffmpeg 합치기
- 스틸 확인: `node rend.js s625.js /tmp/st/a "5,17.5"`
- 결과: 프로젝트 폴더 map_shorts/
