"""고2 대수 동영상 강의 (형님 2026-12-20 "대수학도 동영상 넣어줘").
sak=수악중독 '(2022개정) 대수' 완강 75편, hun=수학 훈련소 개념원리 대수(22개정, 올라오는 중), sel=설레는 수학 단원 한 번에 정리.
VID[과목키][단원번호] = [(영상ID, 제목, 채널)]"""
S,H,L='sak','hun','sel'
VID={
'AL1':{
 '01':[('jVeIQ0iMkf4','거듭제곱과 지수법칙',S),('t9gFa-9L_0o','거듭제곱근',S),('Jg3KeYluCbM','거듭제곱근의 성질',S),('sM5AZvk7MzY','정수 지수로의 확장',S),('9CjhJwTCvU8','유리수 지수로의 확장',S),('rRBCkRICnho','실수 지수로의 확장',S),
       ('xYE_1evFmsY','거듭제곱과 거듭제곱근 (개념원리)',H),('1YBxkhCWHCw','지수의 확장 (개념원리)',H),('0ZOBVZ78lzM','지수 연습문제 (개념원리)',H),('dhPgUqlqIKk','지수·로그 40분에 끝내기',L)],
 '02':[('Ld1_Ze8pbNs','로그의 정의',S),('2kXtSEf9whg','로그의 성질',S),('oOTbBjTI2Ak','로그의 밑의 변환 · 지수에 로그가 있을 때',S),('WSrLXtgCT_4','상용로그',S),('F2ggP4a7-Es','(보너스) 상용로그의 정수 부분과 소수 부분',S),
       ('jBrikaM1-TQ','로그 (개념원리)',H),('dXT6sW7ckUA','로그의 성질 (개념원리)',H),('dhPgUqlqIKk','지수·로그 40분에 끝내기',L)],
 '03':[('AIIePQq6AmQ','지수함수와 그 그래프',S),('Vw9k14s1KSc','지수함수 그래프의 평행이동과 대칭이동',S),('-XxOH_oo7GA','지수함수로 수의 대소 비교',S),('GhJF4PJRVDw','지수함수의 최대와 최소',S),
       ('u6OBSN6VRuw','로그함수',S),('QrvLbgWI3bA','로그함수의 평행이동과 대칭이동',S),('4QTYEfPyVg4','로그함수로 수의 대소 비교',S),('zA4TpBVHx2o','로그함수의 최대와 최소',S),('AtWEHqQVKfA','지수함수와 로그함수 35분에 끝내기',L)],
 '04':[('XWowlZ4_Faw','지수방정식',S),('0YCMh1on20s','지수부등식',S),('hqSyCkY2JK0','로그방정식',S),('nYFPJPXiseg','로그부등식',S),('AtWEHqQVKfA','지수함수와 로그함수 35분에 끝내기',L)]},
'AL2':{
 '05':[('snHwhbSZS6Y','일반각',S),('T7SNDh74Vz0','(보너스) 두 동경의 위치 관계',S),('3GPZPg9z420','호도법',S),('pgt37rkIWeo','부채꼴의 호의 길이와 넓이',S),('mLUpc48TToE','삼각비',S),('2yoV8pselTY','삼각함수',S),('hWfCsV_zuP4','삼각함수 값의 부호',S),('Y0vewPXdrII','삼각함수 사이의 관계',S),('8xY2Sa7Yu4w','삼각함수 그래프부터 코사인법칙까지 한 번에',L)],
 '06':[('xspHhW67Om0','주기함수',S),('Cwb7x1tWleI','y = sin θ의 그래프',S),('MXkeXhlxRBU','y = cos θ의 그래프',S),('vNG6DBN3-ZI','π/2 ± θ, π ± θ의 사인·코사인',S),('hvFcMkba4zo','y = a sin bx, y = a cos bx의 그래프',S),('0r9DP-Y7tTM','y = a sin(bx + c) + d의 그래프',S),
       ('4f4y_Vy0bo0','y = tan θ의 그래프',S),('S-ymyZIsYno','π/2 ± θ, π ± θ의 탄젠트',S),('BGOQCT0A-KU','y = a tan(bx + c) + d의 그래프',S),('rvh4DoTmlbs','(n/2)π ± θ의 삼각함수',S),('DrFVKleD8GU','삼각함수가 포함된 식의 최대·최소',S),('8xY2Sa7Yu4w','삼각함수 그래프부터 코사인법칙까지 한 번에',L)],
 '07':[('GvD4wpL3v24','삼각방정식',S),('h1ZpeLCNijw','삼각부등식',S),('TvWafS9QvK8','사인법칙',S),('mlJBkkLhB6U','코사인법칙',S),('j1kTOwEN2tk','삼각형의 넓이',S),('iDCDLv9vkhI','사각형의 넓이',S),('j-y2ONstWYc','(보너스) 헤론의 공식',S),('8xY2Sa7Yu4w','삼각함수 그래프부터 코사인법칙까지 한 번에',L)],
 '08':[('Fqb7TY2Jtr4','수열',S),('ie6eBubisd4','등차수열',S),('sGlAA52ihXw','등차중항',S),('jDPd1ZU3ptw','등차수열의 합',S),('Xp49pLWN8Jc','수열의 합과 일반항 사이의 관계',S),('vhswKlS7jqQ','등비수열',S),('5h9OxsM2LQE','등비중항',S),('e8fZhLcYr4Y','등비수열의 합',S),('FjdsdLLAUSY','등비수열의 합과 일반항',S),('wBvAieIXocU','(보너스) 원리합계',S),('f74zjqN72W4','수열 전체 한 번에',L)],
 '09':[('MHgtHgIpUfU','합의 기호 Σ',S),('NcsSj_P_3eU','Σ의 성질',S),('G3ESYlomGpA','자연수 거듭제곱의 합',S),('2exU9q9vvsw','분수꼴 · 분모에 근호가 있는 수열의 합',S),('TEpglae_rOw','수열의 합과 일반항 관계 활용',S),('JtyAiGS9tLw','(보너스) 군수열',S),('4K7uhbK3iBU','(보너스) 등차×등비 꼴 수열의 합',S),('f74zjqN72W4','수열 전체 한 번에',L)],
 '10':[('MgBXAduNhz4','수열의 귀납적 정의',S),('XNOHT8enRxQ','여러 가지 수열의 귀납적 정의',S),('Pbg2kHj74dY','(보너스) a(n+1) = p·a(n) + q 꼴',S),('3XzXeP7AjJU','(보너스) 피보나치 수열',S),('lrRtT-ToVsE','수학적 귀납법',S),('f74zjqN72W4','수열 전체 한 번에',L)]}}
CH={'sak':['수악중독','https://www.youtube.com/@SAJD']}
