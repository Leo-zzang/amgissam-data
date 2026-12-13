/*AMGI-VID*/
/* 중등 수학: 핵심요점정리 자리를 '동영상 강의'로 바꿈(형님 2026-12-13 "개념정리 다 없애고 동영상 강의, 화면 최대한 크게").
   VID[과목키][단원번호] = [[영상ID, 제목, 채널], ...]. 과목키가 VID에 있으면 그 과목은 영상만 보임(개념 글·그림 숨김). */
(function(){
  var CH={hun:['수학 훈련소','https://www.youtube.com/@%EC%88%98%ED%95%99%ED%9B%88%EB%A0%A8%EC%86%8C'],
          gar:['보고가람','https://www.youtube.com/@kkaramiii'],
          ebs:['EBS 중학프리미엄','https://www.youtube.com/@ebs6255'],
          ebl:['EBS Learning','https://www.youtube.com/@EBSLearning']};
  var VID={"MA1":{"01":[["iTP4udh9owM","소인수분해","hun"],["QK4U8a3Alvg","소인수분해로 약수 구하기","hun"],["qr5tbf2GSX0","소인수분해 한 번에 정리","gar"],["oYj_rwUpncM","에라토스테네스의 체 (5분)","ebs"]],"02":[["4NUcxgqy504","공약수와 최대공약수","hun"],["g_SQYVCLJHw","공배수와 최소공배수 ①","hun"],["E5cW9ITAQkQ","공배수와 최소공배수 ②","hun"],["0P81KYoTHB4","최대공약수와 최소공배수 한 번에 정리","gar"]],"03":[["CRlFbyoilmQ","정수와 유리수","hun"],["F2hxYqJEDuk","수의 대소 관계","hun"],["a0Z1sa8v0BA","정수와 유리수 한 번에 정리","gar"]],"04":[["a7AzEQ7ktFU","유리수의 덧셈과 뺄셈 ①","hun"],["IZa2rENE0eI","유리수의 덧셈과 뺄셈 ②","hun"],["w49SOn_Ihqs","유리수의 곱셈","hun"],["NFuO1TnFbvM","유리수의 나눗셈 ①","hun"],["yi7b6tzqjiA","유리수의 나눗셈 ②","hun"],["B86dBxmPz3c","유리수의 계산 정리 ①","gar"],["Vpf1iEBtvMQ","유리수의 계산 정리 ②","gar"],["huNbgZEBlWA","수직선으로 보는 정수의 덧셈 (5분)","ebs"]]},"MA2":{"05":[["5vVYVUjvoA8","문자의 사용 ①","hun"],["7Vk41o1_Tjw","문자의 사용 ②","hun"],["xHv7KQPWt1M","일차식의 계산 (1)","hun"],["Pc3iUhAKSkI","일차식의 계산 (2)-①","hun"],["xBTTXVtZ2Hs","일차식의 계산 (2)-②","hun"],["Sjt0D-wVenU","문자의 사용 정리","gar"],["_Bwq9ytxXYg","대입과 식의 계산 정리","gar"],["ppOUHETCRk4","일차식의 계산 (5분)","ebs"]],"06":[["ec1wlGET-S8","방정식과 그 해","hun"],["2as9RxEK-i0","일차방정식의 풀이 ①","hun"],["Mv9dp6tmBvA","일차방정식의 풀이 ②","hun"],["cCcCYyEE8ho","일차방정식 한 번에 정리","gar"],["BZt517OmkW0","저울이 풀어내는 방정식 (5분)","ebs"]],"07":[["YFKVBdKrVhs","일차방정식의 활용 (1)-①","hun"],["cBsQs6LCuYs","일차방정식의 활용 (1)-②","hun"],["lldn2qfJLTA","일차방정식의 활용 (2)","hun"],["c__FwEs5huc","일차방정식의 활용 정리","gar"],["WSwHMwZ_ii8","거리·속력·시간 (5분)","ebs"],["K9wCPpLcyxg","원가·정가·판매가 (5분)","ebs"],["MmHZTurBxJ8","시계 바늘이 이루는 각 (5분)","ebs"]],"08":[["b8bCl6uo4xs","순서쌍과 좌표","hun"],["jPXqfFxsm9k","그래프와 그 해석","hun"],["wq7BEYAG3OI","좌표평면과 그래프 정리","gar"],["_vP1PCAHwUk","점의 대칭이동 (5분)","ebs"]],"09":[["PRYZqbsTbAM","정비례","hun"],["Us0v5Q-dIG4","반비례 ①","hun"],["n4BERGJJjug","반비례 ②","hun"],["IEDvQd0FlW4","정비례 정리","gar"],["aSt1ftmJO-4","반비례 정리","gar"]]},"MB1":{"01":[["HGk4rbhoe0o","점, 선, 면","hun"],["8xne9yOUwbw","각","hun"],["dDvUgJ1GRzw","기본 도형 한 번에 정리","gar"]],"02":[["1G3G0Lw_-6g","두 직선의 위치 관계","hun"],["ZqtbJbl9x8o","직선과 평면의 위치 관계","hun"],["FAOrzZhq3WU","위치 관계 한 번에 정리","gar"]],"03":[["l25iIcZbjjo","평행선의 성질","hun"],["2PBwCe5YUzc","만날 수 없다는 것은 (5분)","ebs"],["Z35b5rxwSRI","종이접기의 숨은 비밀 (5분)","ebs"]],"04":[["qxeD8pPGQSY","기본 도형의 작도","hun"],["DCcUAtP-fCU","삼각형의 작도","hun"],["U93vaRWVyK4","삼각형의 합동","hun"],["MlOeZcKref8","작도와 합동 정리 ①","gar"],["hmp3BB1xkes","작도와 합동 정리 ②","gar"],["Q3rHGLe3pis","평행선의 작도 (5분)","ebs"]],"05":[["wgLZoDUtcWY","다각형","hun"],["GdQ8kq7YPtk","삼각형의 내각과 외각","hun"],["fLTg-plriFM","다각형의 내각과 외각","hun"],["dpzx8YwQm5E","다각형 한 번에 정리","gar"],["r8A7_4qDyQk","다각형의 대각선 수 (5분)","ebs"],["2BBGXBNKUr0","내각과 외각의 총합 (5분)","ebs"]],"06":[["UJKpN0L47s8","원과 부채꼴","hun"],["g-6_7JRPzpQ","호의 길이와 넓이 ①","hun"],["cMFVKM9t5Gg","호의 길이와 넓이 ②","hun"],["LsNW6gUXerI","원과 부채꼴 한 번에 정리","gar"]]},"MB2":{"07":[["0J9FD8o04yI","다면체","hun"],["fmQw1y5zXeU","정다면체","hun"],["VJarRodlH78","다면체와 회전체 한 번에 정리","gar"],["i_7LavMC664","주사위에 숨겨진 수학 (5분)","ebs"],["R8lyPqYQvQg","사이좋은 정다면체 (5분)","ebs"],["Vx1Pe52-47o","축구공에 숨은 수학 (5분)","ebs"]],"08":[["KKjRZc6DBGM","회전체","hun"],["VJarRodlH78","다면체와 회전체 한 번에 정리","gar"]],"09":[["UGRKS8dArwk","기둥의 겉넓이와 부피 ①","hun"],["MhVEBF0rvgo","기둥의 겉넓이와 부피 ②","hun"],["8SVaQThCC34","뿔의 겉넓이와 부피 ①","hun"],["B5tljJtmXQw","뿔의 겉넓이와 부피 ②","hun"],["zY4qKCvp5Yg","구의 겉넓이와 부피","hun"],["IFAe9YJlS1s","겉넓이와 부피 한 번에 정리","gar"],["mdeD-UZchb8","사과 껍질이 알려주는 수학 (5분)","ebs"]],"10":[["JFvOpGv1hzc","대푯값","hun"],["6zF1205hBBA","줄기와 잎 그림, 도수분포표 ①","hun"],["IY1UQV3Tj1A","줄기와 잎 그림, 도수분포표 ②","hun"],["rxWLTkQDIwY","히스토그램과 도수분포다각형 ①","hun"],["l5FcqjulhT8","히스토그램과 도수분포다각형 ②","hun"],["Vsg6PlBtUCg","자료의 정리와 해석 정리","gar"]],"11":[["VWOQd9IWIv0","상대도수와 그 그래프","hun"],["V1o18Zq6eJk","상대도수 정리","gar"]]},"MC1":{"01":[["2VYkx2oZFeQ","유리수와 소수","hun"],["3pnfeaKQJik","유한소수로 나타낼 수 있는 분수","hun"],["--oMGUsJfOY","순환소수를 분수로 나타내기","hun"],["-tLeQam3C2w","유리수와 소수 정리","gar"],["ietVotbsMqA","유리수와 순환소수 정리","gar"],["orhR8n7SzeU","달라 보이지만 같은 것들 (5분)","ebs"]],"02":[["2oOoVSpFR78","지수법칙 ①","hun"],["3sGFgo335Nw","지수법칙 ②","hun"],["fPVQQfRRCJA","단항식의 곱셈과 나눗셈","hun"],["PmWbVFUBBGI","다항식의 덧셈과 뺄셈","hun"],["kyrhoSGhUpA","단항식과 다항식의 곱셈과 나눗셈","hun"],["FlKCSjpWmT8","지수법칙 정리","gar"],["sOFex2K_B9Y","단항식의 곱셈·나눗셈 정리","gar"],["MT8fT5dt2nY","다항식의 계산 정리","gar"],["DiboMWcWYx0","밑이 같으면 벌어지는 일 ① (5분)","ebs"],["Zddso9BXqzM","밑이 같으면 벌어지는 일 ② (5분)","ebs"]],"03":[["hyYMil9vg9k","부등식과 그 성질","hun"],["SKEPjl2lOi0","일차부등식의 풀이","hun"],["ZwrT-DkD2dE","일차부등식의 활용 (1)","hun"],["iYxMiTj8fP8","일차부등식의 활용 (2)","hun"],["Nn6cPiBdaag","일차부등식 정리","gar"],["7h7ToaPrdlw","일차부등식의 활용 정리","gar"]]},"MC2":{"04":[["XjjVpXT7DQc","연립방정식과 그 해","hun"],["qrDR7l-sPxg","연립일차방정식의 풀이 ①","hun"],["pWHSZrSRyW4","연립일차방정식의 풀이 ②","hun"],["OPwKv1A22jg","연립일차방정식의 활용 (1)-①","hun"],["FoQEXcro49k","연립일차방정식의 활용 (1)-②","hun"],["q4_rcUw75HU","연립일차방정식의 활용 (2)","hun"],["J7yh5vcBq_k","연립일차방정식의 풀이 정리","gar"],["RR1a0HqAxbE","연립일차방정식의 활용 정리","gar"]],"05":[["ZBIAeqdaOtM","일차함수와 그 그래프 (1)","hun"],["FfFdS_U9CaM","일차함수와 그 그래프 (2)","hun"],["jiTq9gXTUpM","절편과 기울기","hun"],["oVopCbx9NFM","일차함수의 그래프의 성질","hun"],["-uCWzCE2CIQ","일차함수의 식 구하기","hun"],["A9lap3TAu9I","일차함수의 활용","hun"],["vCmlMkgHIzM","일차함수 정리 (1)","gar"],["Y_lCtbx2K_k","일차함수 정리 (2)","gar"],["5VXQAdIFIJc","일차함수 정리 (3)","gar"],["UVxx5IF2U68","절편이 주어진 직선 (5분)","ebs"],["akNzyx8als0","직선의 탄생 (5분)","ebs"]],"06":[["xtYzHUWHHcM","일차함수와 일차방정식","hun"],["vXlRNIDb94g","그래프와 연립방정식의 해","hun"],["Bj0YaKmNiiw","일차함수와 일차방정식 정리 (1)","gar"],["OeS0O5hLNxw","일차함수와 일차방정식 정리 (2)","gar"],["trUhF_HJdxs","일차함수와 일차방정식 정리 (3)","gar"],["Tq5M53TT03w","해의 개수와 두 그래프 (5분)","ebs"]]},"MD1":{"01":[["c7H-W_ZBx7w","이등변삼각형의 성질","gar"],["PJW7_za-mJI","직각삼각형의 성질","gar"]],"02":[["Zh7DSiwQ9mY","삼각형의 외심","gar"],["tZM0NOUXbuA","삼각형의 내심","gar"],["Y1WmHK6hIxU","분식집은 어디에 있어야 할까? 외심 (5분)","ebs"],["qk0qzyNqm5s","응급상황 119! 내심 (5분)","ebs"]],"03":[["lYUWCiuk7kA","평행사변형과 여러 가지 사각형","gar"]],"04":[["lYUWCiuk7kA","평행사변형과 여러 가지 사각형","gar"],["ujBpsh7-hlo","평행선과 넓이","gar"],["mi8bfbPxkYA","사각형 속에 사각형? (5분)","ebs"]]},"M":{"00":[["RMwRoEbpGlc","도형의 닮음 (1)","gar"],["B8qouWBTLvw","삼각형의 닮음","gar"],["0UVvRkQVZvg","직각삼각형의 닮음","gar"],["8KlU5ypxoOc","소인국에 간 걸리버, 닮음비 (5분)","ebs"]],"01":[["jbqSx8AYig4","평행선 사이의 선분의 길이의 비 ①","gar"],["nSAglQbcdvU","평행선 사이의 선분의 길이의 비 ②","gar"]],"02":[["nSAglQbcdvU","중점 연결과 무게중심","gar"],["g4xWhqoKqY8","삼각형의 배꼽, 무게중심 (5분)","ebs"],["mi8bfbPxkYA","중점을 연결한 사각형 (5분)","ebs"]],"03":[["GGcipZkG0jw","닮은 입체도형의 겉넓이의 비와 부피의 비","ebl"],["RMwRoEbpGlc","도형의 닮음 (1)","gar"],["8KlU5ypxoOc","닮음비 (5분)","ebs"]],"04":[["PJW7_za-mJI","피타고라스 정리","gar"],["PwgKzoYTSvU","피타고라스 정리의 활용","gar"],["hQq4nVQOSHA","세상을 뒤집은 수학 정리 (5분)","ebs"],["FjZBRZPw6So","피타고라스 정리의 증명 (5분)","ebs"]],"05":[["4PSd5FV0n38","경우의 수","gar"],["5PNNTXLGqF8","여러 가지 경우의 수","gar"]],"06":[["bzcUPkXjkiw","확률과 그 계산","gar"],["WVbElnRKRDA","몬티 홀 문제 (5분)","ebs"]]},"ME1":{"01":[["KJtcllCosSc","제곱근의 뜻과 표현","hun"],["OBqVLEV8rQ0","제곱근의 성질","hun"],["d-dP0WPr5Xo","무리수와 실수","hun"],["lKPdKd2Bd2o","제곱근과 실수 정리","gar"],["lnMM02XAuaI","무리수와 실수 정리 ①","gar"],["9ZiiJlQ13lU","무리수와 실수 정리 ②","gar"]],"02":[["ReQ3VS12DMY","제곱근의 곱셈과 나눗셈","hun"],["Xr_G7p_Iq98","제곱근의 덧셈과 뺄셈","hun"],["OSu3SMpU2og","제곱근의 값","hun"],["ThYemeZOGko","근호를 포함한 식의 계산 정리","gar"],["cLLKBt_F23s","분모의 유리화 (5분)","ebs"],["-0Ii4DGrqQI","√2+√3=? (5분)","ebs"]],"03":[["Eq672vZ-1GQ","다항식의 곱셈","hun"],["HOkl7WspG08","곱셈 공식의 응용","hun"],["KTo_JMcxdxE","인수분해","hun"],["6mXpW5yX9hY","인수분해의 응용","hun"],["jnfsaZcKYw8","다항식의 곱셈 정리 ①","gar"],["LsnUp5euvew","다항식의 곱셈 정리 ②","gar"],["K4SiTjqGwKI","인수분해 정리","gar"],["P1LrxMXi1Xs","멜빵 공식을 아시나요? (5분)","ebs"]]},"ME2":{"04":[["agA6mH6URpY","이차방정식과 그 해","hun"],["RlanSkW6tBw","인수분해를 이용한 풀이","hun"],["yuqsFOm5Uk4","제곱근을 이용한 풀이","hun"],["xlNEXM3jUvE","근의 공식","hun"],["1JyGUEzaomM","이차방정식의 응용","hun"],["sma5R9WlLQ8","이차방정식의 활용","hun"],["fka6xuhvteo","이차방정식의 풀이 정리","gar"],["Eu8RYYyCoUE","이차방정식의 활용 정리","gar"],["Wl7N-XVd9G8","황금비와 근의 공식 (5분)","ebs"]],"05":[["KVWM5ucWjDs","y=ax² 의 그래프","hun"],["VIwjD6Ns25o","y=ax²+q 의 그래프","hun"],["pA3AnPHrgfQ","y=a(x−p)² 의 그래프","hun"],["_afIGJfSSLo","y=a(x−p)²+q 의 그래프","hun"],["OKHyGDbaBoM","y=ax²+bx+c 의 그래프 (1)","hun"],["JYdwR6pBULE","y=ax²+bx+c 의 그래프 (2)","hun"],["O7Mvf_Ck07s","이차함수의 식 구하기","hun"],["yfdWgVcK_gk","이차함수 정리 (1)","gar"],["xnTVYlloxIE","이차함수 정리 (2)","gar"],["w9REXaRB4tw","이차함수의 식 구하기 정리","gar"],["z1hMwfQp2GI","이차함수 식의 두 얼굴 (5분)","ebs"],["F3JorLhN58Y","포물선의 대칭성 (5분)","ebs"]]},"MF1":{"01":[["iz2M0Bn5EQk","삼각비","gar"],["qJoiQkSTim8","30°, 45°, 60°의 삼각비 (5분)","ebs"],["FV8W9XcukU8","임의의 예각에 대한 삼각비 (5분)","ebs"]],"02":[["4P5u2VHYQvo","삼각비의 활용 ①","gar"],["_nk85byCmbs","삼각비의 활용 ②","gar"]],"03":[["6eMVLcfPtNk","원과 직선","gar"],["fSEn1vD4QPo","현의 수직이등분선 (5분)","ebs"],["jXwP84rDHJI","현의 길이 (5분)","ebs"]]},"MF2":{"04":[["JBjwI6EWFnw","원주각 ①","gar"],["0rFlkzryNPc","원주각 ②","gar"],["z9tl5WRb-0w","원주각과 호의 관계 (5분)","ebs"],["NTwMg-gskWc","원에 내접하는 사각형 (5분)","ebs"],["6WYasdmyYLU","접선과 현이 이루는 각 (5분)","ebs"]],"05":[["2zMkcmr9LoY","대푯값과 산포도, 상관관계","gar"],["u-2FBLSYkrw","국가대표는 어떻게 뽑을까? (5분)","ebs"]],"06":[["g-xfDqlyNQo","상자그림","gar"],["2zMkcmr9LoY","산점도와 상관관계","gar"]]}};
  window.__amgiVID=VID;
  var css=
'#pnote .amvid{max-width:none;margin:4px 0 14px!important;padding:12px!important;border:1.5px solid #c9a227;border-radius:14px;background:#fffdf6;box-shadow:0 3px 10px rgba(0,0,0,.08)}'+
'#pnote .amvid .vp{position:relative;width:100%;max-width:calc((100vh - 120px)*16/9);margin:0 auto;aspect-ratio:16/9;border-radius:10px;overflow:hidden;background:#000;cursor:pointer}'+
'#pnote .amvid .vp img{width:100%;height:100%;object-fit:cover;display:block;opacity:.92}'+
'#pnote .amvid .vp .pl{position:absolute;left:50%;top:50%;width:76px;height:54px;margin:-27px 0 0 -38px;border-radius:14px;background:#e62117;box-shadow:0 2px 8px rgba(0,0,0,.4)}'+
'#pnote .amvid .vp .pl:after{content:"";position:absolute;left:30px;top:16px;border-style:solid;border-width:11px 0 11px 19px;border-color:transparent transparent transparent #fff}'+
'#pnote .amvid .vp iframe{position:absolute;inset:0;width:100%;height:100%;border:0}'+
'#pnote .amvid .vn{margin:10px 0 0!important;font-size:16px;font-weight:700;color:#222}'+
'#pnote .amvid .vc{margin:3px 0 0!important;font-size:12px;color:#777}#pnote .amvid .vc a{color:#777}'+
'#pnote .amvid .vl{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}'+
'#pnote .amvid .vl button{font:inherit;font-size:13px;padding:7px 12px!important;margin:0!important;border-radius:18px;border:1px solid #c9a227;background:#fff;color:#333;cursor:pointer;text-align:left}'+
'#pnote .amvid .vl button.on{background:#3f5f95;border-color:#3f5f95;color:#fff}'+
'#pnote.amvidm .nb>*:not(.amvid):not(.nact){display:none!important}'+
'#pnote.amvidm [class^=amstar],#pnote.amvidm .amstarMX,#pnote.amvidm .ptop .pr,#pnote.amvidm summary .nh small{display:none!important}'+
'body.amvidb .modes button[data-m=note]{-webkit-text-fill-color:transparent}body.amvidb .modes button[data-m=note] i{-webkit-text-fill-color:currentColor}body.amvidb .modes button[data-m=note]::after{content:"동영상 강의";position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center;-webkit-text-fill-color:currentColor;pointer-events:none}'+
'#amgi-home #pnote.amvidm,#amgi-home #pnote.amvidm *:not(i),#amgi-home #pnote.amvidm .nt summary::after,#pnote.amvidm,#pnote.amvidm *:not(i){font-family:"Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif!important;letter-spacing:-.01em}'+
'#amgi-home #pnote.amvidm summary .nh b{font-size:21px!important;font-weight:700!important;color:#1d2b4a!important;line-height:1.4!important}#amgi-home #pnote.amvidm summary .nn{font-size:15px!important;font-weight:700!important}#amgi-home #pnote.amvidm summary .nh em{font-size:11px!important;font-weight:500!important;font-style:normal!important}#amgi-home #pnote.amvidm .ptop b{font-weight:700!important}'+
'#amgi-home #pnote .amvid .vn{font-size:16px!important;font-weight:700!important;color:#1d2b4a!important}#amgi-home #pnote .amvid .vl button{font-size:13px!important;font-weight:500!important}#amgi-home #pnote.amvidm .nact button{font-size:14px!important;font-weight:700!important}'+
'@media(max-width:640px){#amgi-home #pnote.amvidm details.nt .nb,#pnote.amvidm details.nt .nb{padding-left:0!important;padding-right:0!important}#pnote .amvid{padding:8px 0 10px!important;border-left:0!important;border-right:0!important;border-radius:0!important;box-shadow:none!important}#pnote .amvid .vp{border-radius:0!important;max-width:none!important}#pnote .amvid .vn,#pnote .amvid .vc,#pnote .amvid .vl{padding:0 10px}}';
  var st=document.getElementById('amvidcss');
  if(!st){st=document.createElement('style');st.id='amvidcss';document.head.appendChild(st);}
  st.textContent=css;
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function show(box,v,play){
    var vp=box.querySelector('.vp'),c=CH[v[2]]||CH.gar;
    vp.innerHTML=play
      ?'<iframe src="https://www.youtube-nocookie.com/embed/'+v[0]+'?autoplay=1&rel=0&playsinline=1" title="'+esc(v[1])+'" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>'
      :'<img loading="lazy" alt="'+esc(v[1])+'" src="https://i.ytimg.com/vi/'+v[0]+'/hqdefault.jpg"><span class="pl"></span>';
    vp.onclick=play?null:function(){show(box,v,true)};
    box.querySelector('.vn').textContent=v[1];
    box.querySelector('.vc').innerHTML='강의: <a href="'+c[1]+'" target="_blank" rel="noopener">'+esc(c[0])+'</a> · 유튜브 퍼가기';
  }
  function build(list){
    var box=document.createElement('div');box.className='amvid';
    box.innerHTML='<div class="vp"></div><div class="vn"></div><div class="vc"></div>'+
      (list.length>1?'<div class="vl">'+list.map(function(v,i){return '<button type="button" data-i="'+i+'"'+(i?'':' class="on"')+'>'+(i+1)+'. '+esc(v[1])+'</button>'}).join('')+'</div>':'');
    show(box,list[0],false);
    box.querySelectorAll('.vl button').forEach(function(b){b.onclick=function(){
      box.querySelectorAll('.vl button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');
      show(box,list[+b.dataset.i],true);
      var vp=box.querySelector('.vp'),r=vp.getBoundingClientRect();
      if(r.top<0||r.top>innerHeight*0.5)window.scrollTo({top:scrollY+r.top-(window.__amgiTop||60),behavior:'smooth'});}});
    return box;
  }
  var lastKey=null;
  function label(on){
    document.body.classList.toggle('amvidb',!!on);
    var p=document.getElementById('pnote'),t=p&&p.querySelector('.ptop b'),s=p&&p.querySelector('.ptop span');
    var T='동영상 강의',U='단원을 눌러 강의를 보세요 · 아래 버튼으로 다음 강의';
    if(t){if(t.textContent!==T)t.dataset.o=t.textContent;if(on&&t.textContent!==T)t.textContent=T;else if(!on&&t.textContent===T&&t.dataset.o)t.textContent=t.dataset.o;}
    if(s){if(s.textContent!==U)s.dataset.o=s.textContent;if(on&&s.textContent!==U)s.textContent=U;else if(!on&&s.textContent===U&&s.dataset.o)s.textContent=s.dataset.o;}
    if(on&&p)p.querySelectorAll('summary .nh b').forEach(function(x){var v=x.textContent;if(/ · 공식·개념 정리$/.test(v))x.textContent=v.replace(/ · 공식·개념 정리$/,'');});
  }
  function run(){
    var p=document.getElementById('pnote');if(!p)return;
    var key=window.__amgi&&__amgi.cur?__amgi.cur():null,m=VID[key];
    p.classList.toggle('amvidm',!!m);label(!!m);
    if(!m)return;
    var added=false;
    p.querySelectorAll('details.nt').forEach(function(d){
      var nn=d.querySelector('summary .nn'),nb=d.querySelector('.nb');
      if(!nn||!nb)return;
      var old=nb.querySelector('.amvid');
      if(old&&old.dataset.k===key)return;
      if(old)old.remove();
      var list=m[nn.textContent.trim()];
      if(list&&list.length){var b=build(list);b.dataset.k=key;nb.insertBefore(b,nb.firstChild);added=true;}
    });
    var nw=key!==lastKey;lastKey=key;
    if(nw||added){var d0=p.querySelector('details.nt');if(d0&&!p.querySelector('details.nt[open]'))d0.open=true;}
  }
  var p=document.getElementById('pnote');
  if(p&&window.MutationObserver){new MutationObserver(function(){run()}).observe(p,{childList:true});}
  setInterval(function(){var k=window.__amgi&&__amgi.cur?__amgi.cur():null;if(k!==lastKey)run();else label(!!VID[k]);},500);
  run();
})();
