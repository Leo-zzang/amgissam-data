# 지도 요점정리 숏츠 (2026-12-17 시안)
- 지도: Natural Earth 10m (prep.py → map.js), 폰트: Noto Sans CJK KR Black (~/dl/kr-Black.otf)
- 장면 대본: s625.js(6·25 전선 변화, 60초), simjin.js(임진왜란, 63초). engine.js가 render(t) 그림.
- 렌더: `node rend.js s625.js /tmp/v/625 video` → `python3 audio.py /tmp/v/625.sfx.json 60 625.wav 523.25 118` → ffmpeg 합치기
- 스틸 확인: `node rend.js s625.js /tmp/st/a "5,17.5"`
- 결과: 프로젝트 폴더 map_shorts/

## v2 (영화식, 12-17)
- 지형: `python3 fetch.py 9 118.5 133.5 31.5 45` + `fetch.py 11 125.8 129.4 34.1 35.5` (AWS terrarium) → `python3 terrain.py modern|old` → base_*.jpg, coast_*.jpg
- 폰트: Black Han Sans(bhs.ttf), 나눔붓(brush.ttf) — google/fonts 저장소
- `node rend2.js s625v2.js /tmp/v2/625 video` → `python3 audio2.py /tmp/v2/625.sfx.json 56 625.wav 293.66 92`
- 장비 그림: SCRIPT.sprites{tank_r,tank_b,ship,plane,turtle,panok,jship: 'png경로'} 넣으면 벡터 임시 그림 대신 사용 (MJ 내일)
