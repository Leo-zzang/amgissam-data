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

## 형님이 좋아한 노래 스타일 (2026-12-27, 다른 학년·매 학기 암기송에서도 쓰기)
공통: Suno v6.1, 고급 모드, 길이 3:40. 제외: `gugak, korean traditional instruments, trot, long intro, long instrumental solo, heavy autotune, mumbling vocals`
- **펑크 힙합** ("3번 아주좋아 다른 학년에서 매학기 암기송에서 사용해줘 저장") 견본 5c094a7d-d24f-48dc-8090-855f9b34547e, 한국사1 03곡에 씀. 밝고 신나는 가사, 정리·암기 위주 단원에 어울림.
  `Funky old school party hip-hop, 100 bpm, vocals start immediately within the first 3 seconds, groovy slap bass, tight funk guitar, bold brass section stabs and boom bap drums, charismatic playful male rapper with every Korean word clearly pronounced, soulful powerful female chorus with a super catchy easy hook, call and response crowd shouts, dance along retro block party feeling, vocals much louder than instrumental, no instrumental breaks between sections`
- **오케스트라 힙합** ("1번도 좋아 다음에 어울리는 가사에 적용해주고 매학년 암기송으로 제작해줘 저장") 견본 824c5ae4-c238-4dfa-962a-e4562530c99b. 전쟁·통일·건국처럼 웅장한 가사에 어울림.
  `Epic orchestral hip-hop, 92 bpm, vocals start immediately within the first 3 seconds, heroic brass and staccato strings over hard trap drums and deep 808 bass, confident young male rap verses at a relaxed pace with every Korean word clearly pronounced, soaring powerful female sung chorus with a very catchy easy hook, stadium crowd chants, thrilling movie battle feeling but bright and fun, vocals much louder than instrumental, no instrumental breaks between sections`
- 같은 장르만 이어 쓰지 말고 곡마다 돌아가며 쓴다.

## 역사 암기송 썸네일 확정 모양 (2026-12-27 형님 "좋아")
- 롱폼: 왼쪽 위 빨간 붓칠 두 줄(첫 줄 "고1 한국사 1", 둘째 줄 "노래로 외우는", 글씨 크기 같게), 그 아래 검은 붓글씨 제목을 크게. 말은 조금 가려도 되고 주인공 얼굴은 가리지 않는다. 제목이 길면 세 줄.
  `cd w1/hs1v2/video; node thumb_long.js /절대/그림.jpg "고1 한국사1" "줄1|줄2|줄3" 출력.jpg "side=1000&y=160&f=338&lh=.73&v=du"` (두 줄 제목은 `side=850&y=215&v=du`)
- 숏츠: `thumb_short.js 그림 "고1 한국사1" "한 줄 제목" "" "노래로 외우는" 출력.jpg` (제목 한 줄, 말 다리까지 보이게)
- 그림은 롱폼에 나오는 것 중 갑옷·기마·눈 마주침처럼 멋진 것으로, 공개 전에 건다. 유튜브 맞춤 썸네일은 하루 개수 한도가 있다.

## 숏츠 자막 위치 v7 (2026-12-27 형님 "오키", 한국사1 1~5번과 앞으로 모든 숏츠)
- 예전 자리(아래 235px)는 인스타·틱톡·유튜브의 아이디·설명글과 겹쳐 복잡해 보였다. 자막 아래 끝을 1490px쯤(bottom 430px), 오른쪽 150px은 앱 단추 자리로 비운다. 한 줄 그대로, 길면 글씨만 조금 줄인다. 위쪽 문구·유물 카드 자리는 그대로.
- `render_short.html`은 설정에 `v7:1`이 있으면 이 모양이고, `build_short.py`가 기본으로 넣는다. 전후 비교: 프로젝트 `shorts_layout/숏츠_자막위치_고치기전후.jpg`.
- 노래는 3분 30초 안팎으로 만든다(6번 곡부터, 12-27 형님).

## 연대표·Suno 가사 입력 (2026-12-27)
- **숏츠 썸네일의 "노래로 외우는"은 둥근 빨간 띠가 아니라 롱폼 썸네일과 같은 빨간 붓칠+금빛 붓글씨**(형님 12-28). `video/thumb_short.html`에 이미 들어 있다. 유튜브 1번 숏츠는 예전 썸네일 그대로 두고 2번부터 새 모양을 쓴다.
- **연대표는 화면 왼쪽에서 아래로 내려온다**(형님 12-27). 모든 연도와 사건 이름을 끝까지 남기고 화살표로 잇는다. 지금 연대는 크게+빨간 점, 지나간 연대는 80% 크기·불투명도 .62, 배경은 25% 투명. `video/render.html`의 tlV, 설정 `tlw` 1250. 7번부터 모두 같다.
- **고려 이전 남자 머리는 상투·관모**, 단발 금지(형님 12-27). 그림 문장 끝에 topknot, `--no short hair, bowl cut, bangs, modern haircut`를 넣는다.
- 수노 영상(클링)은 얼굴이 크게 나온 그림을 "Impersonation"으로 막을 때가 있다. 그때는 같은 그림을 다시 넣지 말고 멀리서 본 다른 장면으로 만든다.
- Suno 고급 모드 가사 칸은 textarea가 아니라 `[contenteditable=true]`라서 붙여넣기(paste) 이벤트로 넣어야 한다. 값만 바꾸면 가사 없는 연주곡이 나온다. 넣은 뒤 글자 수를 꼭 확인한다. 길이 칸 4:10에 84~90bpm이면 3:20~3:45로 나온다.

- 12-28 14곡 임진왜란: 국악풍 이야기+노래 9막 5분, 구글 Flow 무료 동영상 15편+움직이는 그림. 구상안 https://claude.ai/artifact/U5BCmT13HYXzYqY9wNCJBy , 대본 hs1v2/14/script_14.txt, 첫 그림 14/first/. 형님 확인 기다림. Flow 무료 5편은 매일 16:50 갱신.
- 12-28 14곡: 형님이 1번 노래와 구상을 "좋아". 롱폼 1차본 완성(`/mnt/project-files/hanguksa1/songs_v2/14/영상/imjin_draft1.mp4`, 설정 video/build_14.py). 구글 동영상은 `video/clip14/번호/`에 24fps 프레임으로 넣는다(05는 2배 느리게).
- 구글 Flow 그림: Nano Banana 3이 한도에 걸리면 설정에서 **Nano Banana 2.1**로 바꾸면 계속 나온다(0크레딧). 동영상 크레딧 50은 계정 하나로 모든 스레드가 나눠 쓴다. 일본·중국 장면 문장에는 "Joseon Korea"를 넣지 말 것(한옥과 조선 사람이 섞임).
- 다음 순서 9~15번: 숏츠 세로 그림은 Flow에서 원래 그림을 참고로 넣고 9:16으로 다시 그리면 된다.

## 그림 만들기 규칙 (2026-12-28 형님)
- 미드저니: 필터에 걸린 그림은 문장을 바꿔서도 **다시 넣지 않는다**(다시 만드는 것 금지). 거절이 나오면 바로 멈추고 알린다. 3개를 넣고 다 끝난 다음에 다음 3개. 속도가 문제가 안 되면 빠르게 해도 된다.
- 구글 Flow: 12-28에 3시간 남짓 300장 넘게 연달아 넣어 막혔음. 12-29 형님 "천천히 해봐" → 한 번에 한 개만 넣고 끝난 뒤 다음 것(그림 2번·동영상 1번 경고 없이 됨, 동영상 하루 50크레딧: Veo 3.1 Lite 720p 8초=10(하루 5편, 이걸 쓰기), Omni 1.2 Flash 720p=24·360p=8). 경고가 다시 나오면 바로 멈추고 알리기, 우회 금지.
- 배 위의 북은 북틀에 세워 매달고, 전투 장면 사람은 투구를 쓴다. 거북선은 용머리 입에서 대포를 쏜다.

## 한국사1 15~19곡 진행 (2026-12-28 밤)
- 15·16·17: 그림·노래 후보 완성, 고르기 페이지를 형님께 보냄(고르기와 Suno 좋아요 기다리는 중).
- 18: 그림 50장면(01~26 구글, 27~50 미드저니), 노래 4개 완성(18/suno_18.md). 고르기 페이지 picks/s18new.
- 19: 가사·유물·그림 문장(19/mj_19.json) 완성, 미드저니 Relax로 3개씩 만드는 중. 고르기 틀 19/build_picker.py(good.json에 보여 줄 순서).
- 미드저니 그림은 https://cdn.midjourney.com/<작업id>/0_0~3.webp 를 컨테이너에서 curl로 바로 받을 수 있다.
- 미드저니 문장은 "wide shot, full scene"으로 시작하고 "nobody looks at the camera"를 넣어야 셀카처럼 나오지 않는다.
- 형님도 같은 미드저니를 쓰신다. 형님이 쓰는 탭은 건드리지 말고 따로 연 탭에서만 작업한다.
- 19곡(2026-12-28 밤): 46장면 고르기 페이지 완성. 38·41은 미드저니 필터 거절이라 다시 넣지 않기. 자세한 것은 19/suno_19.md.
- 20곡(2026-12-28 저녁): 가사, 노래 4개, 고르기 페이지(59장면, 앞 곡 그림 다시 쓰기) 완성. 형님 고르기·좋아요 기다림. 20/suno_20.md.

### 한국사1 09·10곡 다시 그리기 (12-28)
- 09: 형님이 고른 25장면 `09/picks_09.json`, 다시 그린 13장면 고르기 https://claude.ai/artifact/WHhv4bf1wKUGCyBdjnnCSH (picks/s09redo, 후보 이름 `redo_09.json`). 노래 좋아요 기다림.
- 10: 형님이 고른 7장면 `10/picks_10.json`, 남은 36장면(새 그림 21) 고르기 https://claude.ai/artifact/P4omReY62aFBr3CqXn5oqV (slug b2b11a34-d8d8-4406-8a76-8f1d9b8d2824, picks/s10redo, 후보 이름 `redo_10.json`). 노래는 6c14475d로 정해짐.
- 옷 문장(중국풍·긴 머리 방지)은 `10/scenes_10r.py`의 OFF/ARM/FOLK/KING/MON/B를 다음 곡에도 쓴다. 20곡은 09·10에서 새로 고른 그림으로 바꾼다.
- 11~13곡 살펴봄: 중국풍 6장면(12의 38, 13의 01·11·12·24·30)만 다시 그려 고르기 페이지에 넣음(문장 `13/scenes_13r.py`). 형님 고르기·노래 좋아요 기다림.
- **12-29 00:55 형님**: 전체적으로 중국식 옷과 머리 묶음이 많으니 시대에 맞는 우리 옷으로. 15·16·17곡과 18곡 앞쪽(01~25)은 괜찮음. 11·12·13·15·18·19곡 48장면을 `redo2/scenes.py`로 다시 그리는 중(작업 id는 `redo2/jobs.txt`). 10곡은 다시 그린 25장면 고르기(같은 주소, picks/s10re2).

### 2026-12-29 새벽: redo2 다시 그리기 끝
- 48장면 모두 완성(거절 0). 18곡 34번(주막)은 주모가 갓을 써서 34b로 한 번 더 그림. 작업 id `backup/w1/hs1v2/redo2/jobs.txt`, 그림 `/mnt/project-files/hanguksa1/songs_v2/redo2/`.
- 11·12·13·15·18·19·20곡 고르기 페이지를 새 그림으로 갱신함(주소 그대로). 20곡은 09·10의 고른 그림·다시 그린 그림도 따라가게 build_picker 수정.
- 배운 점: 여성에게 'hat that hides all of their hair' 문장이 섞이면 갓을 씀 → 여성은 'hair parted in the center, pinned low at the nape with a silver hairpin' 와 '--no woman wearing hat'.
- 기다리는 것: 09(picks/s09redo + 노래), 10(picks/s10re2, 노래는 좋아요 있음), 11~13·15~20 고르기와 노래, 14곡 가마 그림.

## 12-28 밤 (한국사1 9·10·11 고르기 끝, 10 영상)
- 9번(38장면)·10번(43)·11번(44) 고르기 모두 저장: `hs1v2/NN/picks_NN.json`.
- 9번·11번 노래: Suno 좋아요 기다림(후보 링크 보내 드림). 좋아요가 생기면 바로 영상.
- 10번 "원 간섭기와 고려의 멸망": 노래 195초, 가사 52줄 빠짐없음. 롱폼 `video/build_10.py`(DUR=195), 숏츠 `build_short.py 10 6.4 48.9`, 썸네일 `thumbs/hs1_10_*.jpg`, 유튜브 글 `10/youtube_10.md`.
- 미드저니 Fast hour가 다 됨(2027-01-23 새로 채워짐). 구매 금지 → 움직이는 장면은 그림 한 장으로 직접 만든다(`video/fx_wihwado_10.py`).
- 12-29: 9번 노래 다시(오케스트라 록·브라스 펑크, 09/suno_09.md), 11번 소울 팝 다시(11/suno_11.md) → 좋아요 기다림. 숏츠 세로 그림은 두 곡 모두 끝(video/vert09, vert11).
- 12-29 노래 확정: 11번 = 소울 팝 1번(47e5f894, 213.7초), 9번 = 브라스 펑크 힙합(7392f819, 216.1초). 두 곡 모두 가사 빠짐없음. 롱폼 `video/build_11.py`·`build_09.py`(DUR=216.1), 숏츠 `build_short.py 11 0 43.2`·`09 14.7 65.6`, 움직이는 장면 `fx_wangja_11.py`·`fx_hwang_09.py`, 썸네일 `thumbs/hs1_09_*`·`hs1_11_*`. 완성본은 프로젝트 파일 songs_v2/NN/영상/올릴것.

## 12-29 오후 (시대에 맞는 옷, 9·11·12번 영상)
- 옷 기준: 고려 곡은 고려 옷·고려 투구(리벳 둥근 투구+사슬 목가리개), 조선 곡은 조선 관복(사모·단령·흉배)·조선 투구(검은 옻칠+금 막대+붉은 술, 두정갑). 문장은 `12/redo8.py`의 SA·KI·YU·CO·T·N(미드저니 v8.1 raw).
- 9번: 썸네일·제목 화면을 고려 장수+전투 배경으로(`video/thumb_bg_09.py`). 썸네일에는 배경(사건 장면)이 꼭 있어야 함(형님).
- 11번: 신하 장면 9개를 바꿔(`11/picks_11k.json`) 롱폼 다시 뽑음(DUR=213.7). 숏츠는 그대로.
- 12번: `DUR=222.3 python3 build_12.py`(그림 `12/picks_12v.json`), 꽃비 장면 `fx_petal_12.py`, 숏츠 `build_short.py 12 7.3 51.1`, 노래는 일렉트로 스윙 0c5c836f(형님 좋아요 전이라 임시). 유튜브 글 `12/youtube_12.md`. 형님 확인 기다림.
- 13번 29장면(p), 19번 9장면(q)을 조선 옷으로 다시 그림(거절 0). 고르기 페이지 13·19·20 갱신(주소 그대로).
- 기다리는 것: 04·05 파일을 유튜브 스튜디오에 올려 주시기, 06~12 공개 승인, 13·15~20 고르기와 노래 좋아요, 14번 가마 그림.

## 2026-12-29 저녁: 4·5번 롱폼이 옛 파일로 공개됨
- 원인: 연대표를 세로로 고친 뒤 형님 PC Downloads의 `hs1_04_long_new.mp4`, `hs1_05_long_new.mp4`가 고치기 전 파일(가로 연대표)로 남아 있었고, 그 파일이 유튜브에 올라가 공개됐다. 다른 곡(2·3·6~12번) PC 파일은 크기가 프로젝트 파일과 같음을 확인했다. 1번 롱폼도 가로 연대표(연대 3개라 내용은 다 보임).
- **올리기 전 확인**: PC 파일 크기를 `올릴것/` 파일과 비교하고, 스튜디오 초안 영상의 뒷부분 화면에서 세로 연대표를 눈으로 확인한 뒤 공개한다.
- 시작 화면에 "노래로 외우는" 붓칠 한 줄 추가: cfg `intro5.sub`(4·5번 적용). 바꿔 올리기는 형님 카드 답 기다림.
- 9번 새 투구 썸네일, 12번 새 얼굴 썸네일(face/), 12번 새 노래 후보(12/suno_12.md): 형님 확인 기다림.
- 9번 썸네일: 물감 빼기(형님), 주인공은 잘생기거나 멋있게(모든 곡). 새 시안 3개(09/jobs_09.txt) 고르기 기다림. 4·5번 고친 파일은 PC에 hs1_04_long_fix.mp4, hs1_05_long_fix.mp4. 바꿔 올리기 승인됨(새로 공개, 옛 영상 비공개, 숏츠 관련 동영상·설명 주소·재생목록 새로).
- 9번 썸네일: 형님이 직접 보내신 물감 장수 그림 2장(가로=롱폼, 세로=숏츠)을 그대로 쓴 시안(songs_v2/09/영상/썸네일시안/형님그림_*.jpg). '좋아' 뒤 올릴것·thumbs·롱폼 제목 화면 교체.
- 12-29 4·5번 롱폼 바꿔 올리기 끝: 새 04 https://youtu.be/rfn5sxNYDi4 , 새 05 https://youtu.be/WAL0MrbL9OY (공개, 세로 연대표 확인). 옛 04 E-Hthz1Sn_s·05 IC2zwPxBdtg는 비공개+재생목록에서 뺌. 숏츠 관련 동영상·설명 주소도 새 것.
- 12-29 9번: 형님 "좋아". 롱폼 제목 화면·썸네일 모두 형님 그림, "노래로 외우는" 넣음(23602506바이트), 올릴것·PC 교체 끝. 공개 승인은 아직.
- 12-29 12번 썸네일: 형님 "장원급제 사진은 처음사진으로" → 새 얼굴 시안 안 씀. 처음 썸네일(thumbs/hs1_12_*)·제목 화면·장면 그대로. 노래 번호(1~4) 기다림. 다시 뽑을 때 제목 화면에 '노래로 외우는'만 추가(build_12.py에 넣어 둠).
- 12-29 형님 "노래 목소리가 거의 똑같은 것 같아" → 13·15~20번을 곡마다 다른 목소리로 새로 만듦(voice/mk.py, 후보는 각 suno_NN.md 끝). 앞으로 새 곡은 앞 곡들과 성별·나이·음색·창법이 겹치지 않게, 스타일 문장 맨 앞에 목소리를 쓰고 Suno 스타일 영향 80%.
- 12-29 12번: 3번 노래(여)로 롱폼·숏츠 다시 만들어 올릴것·PC에 넣음. 공개 승인 아직.

### 12-29 저녁 (한국사1 13·15~20)
- 13: 노래 ad525684 확정, 15: d56e59da + 끝부분 이어 만들기(72daaf72) 확정. 노래 파일 songs_v2/NN/노래_NN_확정.mp3. 영상 설정 video/build_13.py, build_15.py(뒷부분 공용 build_tail.py). 추천 그림 롱폼·썸네일 초안은 songs_v2/NN/영상/. 형님 그림 고르기(picks/s13new, s15new) 기다림 → picks_NN.json 만들고 --img로 다시.
- 16~20: 형님 "다시"(18은 "2번으로 호소력 깊은 목소리로") → 새 후보 4곡씩, suno_NN.md 맨 아래 순서가 형님께 보낸 번호.
- Suno 만들기 주의: 가사 칸은 전체 선택 뒤 0.6초 기다렸다가 붙여넣어야 앞 가사가 안 남는다. 다운로드 메뉴는 ⋯ 누르고 3초 기다린다.

- 12-29 썸네일(형님 "약하네"): 센 그림 공식은 hs1v2/thumb_v2_13_15.py의 G·SA2·KI2·AR2(--v 8.1). 시안 13-1·13-2·15-1·15-2·14-1·14-2를 보여 드리고 번호를 기다리는 중. 고르신 그림은 롱폼에도 넣기. 14번 롱폼 4차본 imjin_draft4.mp4(가마 장면). 13번 이후 그림은 형님이 아직 고르지 않으심 → 완성본은 고르신 뒤에.- 12-29 밤 14번: 형님이 14-1·14-2 마음에 안 드심 → 14-3(칼)·14-4(거북선 포격)·14-5(불화살) 시안 대기. 명량 불화살 동영상 추가(clip14/37), 롱폼 5차본 imjin_draft5.mp4. 구글 동영상 무료 크레딧은 매일 16:50 갱신, Veo 3.1 Lite로 하루 5편. 시작 화면 그림은 video/img14/19s.jpg(고르신 썸네일로 바꾸기).
- 14번 썸네일 확정 14-4(거북선 포격, thumbs/hs1_14_long.jpg·hs1_14_shorts.jpg), 롱폼 6차본·숏츠 imjin_s3. 롱폼을 보여 드릴 때는 20MB 안쪽 폰용(960x540)도 같이 만들기. 12-30 16:50 뒤 구글 동영상 2편(거북선 포격·행주 대첩) 넣고 최종본.

- 12-30 13번 완성본을 보여 드림(`/mnt/project-files/hanguksa1/songs_v2/13/영상/사림_롱폼_1080p.mp4`, `사림_롱폼_폰용.mp4`, `사림_숏츠.mp4`). 고르신 그림 `13/picks_13.json`, 움직이는 장면 video/fx_torch_13.py(17장면 횃불), 유튜브 글 13/youtube_13.md, 시작 화면·썸네일은 임시로 13-1(13-2 고르시면 build_13.py의 TI를 바꿔 다시 뽑기). 좋다고 하시면 AV1·올릴것·PC. 시작 화면 제목이 얼굴을 가리면 build에 LOW5=1(제목을 아래 가운데로).
- 12-30 형님 "롱폼 제목이 금방 사라지는것 같아": 시작 화면 제목은 **첫 가사가 시작될 때까지** 보인다(build_tail.py가 자동, 13번 5.9초·14번 5.85초·15번 7.6초). 원인은 intro5.js의 아래 제목(LOW5)이 매 프레임 작아지던 것(고침). 한 화면만 찍은 스틸로는 안 보이니 **시작 6초는 실제 영상 프레임으로 확인**할 것. 6~12번은 4초 그대로(형님께 여쭤 둠).
- 12-30 13번 썸네일 VS 시안 2개 보여 드림(video/thumb_vs.js: a=금빛 붓글씨, b=빨강·파랑; 파일 13/영상/썸네일_13_VS_1·2.jpg). 번호를 고르시면 썸네일·롱폼 시작 화면·숏츠 썸네일에 넣기.
- 12-30 형님이 VS 시안을 보시고 "안 어울리네" → 13번 썸네일은 VS 없는 13-1로 둔다. 영상·썸네일 그대로.
- (위 줄 정정) 형님은 VS를 원하심: 자리는 제목 바로 위, 조금 작게, 다른 색감. 시안 4개(썸네일_13_VS색_1~4.jpg: k 검정, w 흰색, r 빨강, s 은빛; `thumb_vs.js 바탕 출력 k|w|r|s 50 62 370`) 번호 기다림.
- 12-30 형님 "s자가 5자로 보여" → VS 글씨체를 Protest Revolution(video/fonts/vs.woff2)으로. `thumb_vs.js 바탕 출력 k|w|r|s 50 61.5 235`. 시안 썸네일_13_VS_색_시안_2.jpg(1 검정 2 흰색 3 빨강 4 은빛) 번호 기다림. East Sea Dokdo의 영문 S는 5처럼 보이니 쓰지 않기.
- 12-30 13번 큰 제목 확정: **"동인 VS 서인"** 한 줄(위쪽 VS 없음, 제목 속 VS만 빨간 붓글씨). 그림은 좌우 뒤집어 왼쪽 푸른 옷=동인, 오른쪽 붉은 옷=서인. 썸네일 video/thumbs/hs1_13_long·shorts.jpg, 롱폼 13/영상/사림_롱폼_1080p.mp4(폰용_3차). thumb_long·thumb_short·intro5는 제목에 VS가 있으면 자동으로 빨간 글씨. build의 TITLE5=시작 화면 제목만 따로. 형님 "좋아" 기다림.
- 12-30 13번 형님 "좋아"로 확정. PC Downloads에 hs1_13_long_new.mp4·hs1_13_shorts_new.mp4·썸네일 2장 넣음. 형님이 스튜디오에 올리고 "올렸어" 하시면 공개. (프로젝트 폴더는 저장된 mp4에 5,875바이트를 덧붙이므로 크기가 조금 달라도 정상)
- 12-30 15번 완성본을 보여 드림(15/영상/광해군_롱폼_1080p.mp4·폰용, 광해군_숏츠.mp4·폰용, 썸네일_15_두장.jpg; 썸네일 15-1). 고르기 15/picks_15.json, video/build_15.py, 눈 장면 fx_snow_15.py, 숏츠 구간 7.9~50.9, 유튜브 글 15/youtube_15.md. "좋아" 하시면 AV1(/tmp/w/o13/a15.mp4)·숏츠·썸네일을 올릴것·PC에.
- 12-30 16번 고르기 16/picks_16.json, 롱폼 틀 video/build_16.py(시각은 추정), 불 장면 fx_fire_16.py, 썸네일 시안 songs_v2/썸네일_시안_16.jpg(추천 16-1 장희빈 VS 인현 왕후). 노래 번호 기다림.
- 12-30 15번 썸네일: 형님 "15번 약해"(15-1), "15-3 갓이 이상해 15-5 내용과 안맞음" → 사모로 고친 15-3(주전 VS 주화)·15-4(조선 VS 청나라) 번호 기다림(썸네일_시안_15_새그림→_모자고침.jpg). 15-3으로 롱폼을 미리 뽑아 둠(확정 전). 16번 썸네일은 16-1 확정("장희빈은 좋네"), 16-2는 뺌.
- 12-30 15번 썸네일 15-3(주전 VS 주화) 형님 "좋아"로 확정. 시작 화면·숏츠 썸네일 같은 그림. 15/영상/올릴것/ 4개와 PC Downloads(hs1_15_*_new.mp4). 형님이 스튜디오에 올리고 "올렸어" 하시면 공개.
- 12-30 14번 최종본: Veo 3.1 Lite 5편(19s·08·23·27·29, 원본은 14/영상/구글동영상/) 경고 없이 만듦, clip14/에 넣음(깃에는 없음). 14/영상/임진왜란_최종_1080p·폰용.mp4 보여 드림, "좋아" 기다림. 올릴것/ 4개. Flow 그림은 위쪽 돋보기 검색에 장면 영어 문장을 넣으면 바로 나온다. 애니메이션 설정은 매번 Omni 360p로 돌아가니 Veo 3.1 - Lite(10크레딧)로 바꾸기.
- 12-30 형님 "내일까지 임진왜란 5개만 더 추가하자" → 12-31 16:55 예약: 14번에 동영상 5편 더(07 동래성, 28 평양성, 34 칠천량, 42 종전, 51 마지막 거북선). 그 뒤 최종본 다시. 16번에 쓸 후보: 08_1, 16_0, 38_1, 39_0, 33_0.
- 6번부터 유튜브에 공개할 때마다 홈페이지 고1 한국사1 암기송에도 한 줄 추가: 티스토리 스킨 /*A1SONG-END*/ 앞. 방법 /mnt/project-files/chem_bond_song/home/홈피_암기송_넣는법.md. 스킨을 고치기 전에 원소 영웅 카드 스레드(cmsg_01Tw6qkLXZDSqdyHVwWDJc2XSoWpQ7Vk2meBENdi3NX9bS)에 먼저 물어보기(12-30 화학결합송 쪽 알림).
- 12-30 6·7번 썸네일은 그대로("숏츠 썸네일 없는것 만들고"는 예전 숏츠 이야기). thumb_v4_06_07.py는 안 씀. 형님이 4개 파일을 올렸다고 하시면 thumbs/hs1_06·07_*.jpg와 youtube_06·07.md로 공개.
- 12-30 19시 06·07 유튜브 공개 완료: 06 롱폼 cAuUiz_G3ek 숏츠 JQDx301hQOo, 07 롱폼 WSpnl1NUbEc 숏츠 fQjpvIpuMIE (썸네일 경고 없음). 인스타·틱톡 스레드에 알림. 홈피 암기송에도 6·7번 넣고 화면 확인함. 다음 공개는 08·09.
