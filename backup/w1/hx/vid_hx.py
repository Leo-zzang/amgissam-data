"""미적분Ⅰ·확률과 통계 동영상 강의 (형님 "미적분과 확통도 해주고 무료 동영상도 넣어줘").
sak = 수악중독 (2022개정) 미적분 I · 확률과 통계 재생목록, sel = 설레는 수학 단원 정리.
VID[과목키][단원번호] = [(영상ID, 제목, 채널)]"""
S, L = 'sak', 'sel'
VID = {
'CA1': {
 '01': [('NkjXaMnG9Kc', '함수의 수렴과 극한', S), ('hnaeSOUkkhA', '함수의 발산', S), ('L6vXea-KTQw', '좌극한과 우극한', S), ('2qlXex3H8PY', '함수의 극한에 대한 성질', S),
        ('uDCYvlbf2Y4', '극한의 오해와 진실', S), ('l6RDnYxwD38', '여러 가지 함수의 극한값', S), ('TGn7JuZokgs', '미정계수의 결정', S), ('I_MQJl7P8yY', '함수의 극한의 대소 관계', S), ('PW_pGH5Mnfc', '극한과 연속 한 번에 정리', L)],
 '02': [('tAXPUEZVvFE', '구간', S), ('xepH3DMRVTU', '함수의 연속과 불연속', S), ('-UiaAb259bs', '연속함수', S), ('8R1rB6oOONg', '연속함수의 성질', S),
        ('YUgkngMcgnI', '최대·최소 정리', S), ('6zWEEXoa86g', '사잇값 정리', S), ('PW_pGH5Mnfc', '극한과 연속 한 번에 정리', L)],
 '03': [('Nr54eS4zOQk', '평균변화율', S), ('Mndy8yK1kOw', '미분계수', S), ('DYsHxRyA-Qg', '미분계수의 기하학적 의미', S), ('UJwPodQGNIQ', '미분가능성과 연속성', S),
        ('Y_zEdPqWRD8', '도함수', S), ('atLccrMP4OY', '실수배·합·차의 미분법', S), ('To8qTmyWdx0', '곱의 미분법', S), ('hDUdtrPl35w', '미분 한 번에 정리', L)],
 '04': [('_Vl4d0Rak8U', '접선의 방정식', S), ('6GSk8aQemZ4', '롤의 정리', S), ('-Z5Tf0bEowY', '평균값 정리', S), ('tLunm0qnAfE', '미분의 활용 한 번에 정리', L)]},
'CA2': {
 '05': [('98-KKVLYpyM', '함수의 증가와 감소', S), ('Dw-Db1ezYyo', '함수의 극대와 극소', S), ('r2n1YiN0HSU', '극대·극소의 판정', S), ('aFEuoi1eQXA', '함수의 그래프', S), ('CoTLVYkWve4', '함수의 최대와 최소', S),
        ('iKo3fR2UvoQ', '(심화) 삼차함수의 점대칭', S), ('ge2Fyw0sN5U', '(심화) 삼차함수의 개형', S), ('T6s4z5qBYfg', '(심화) 극댓값과 극솟값의 차', S), ('tLunm0qnAfE', '미분의 활용 한 번에 정리', L)],
 '06': [('DknL4XoC-oo', '방정식의 실근', S), ('Ec6rH67pb6k', '부등식의 증명', S), ('jvD2olq3F5Q', '속도와 가속도', S), ('tLunm0qnAfE', '미분의 활용 한 번에 정리', L)],
 '07': [('Y9CDYKiKj6w', '부정적분', S), ('eCOOr54LBJk', '부정적분의 계산', S), ('wQdN1fYD5B8', '부정적분부터 정적분의 활용까지 정리', L)],
 '08': [('huz-OB-gg3k', '정적분', S), ('okn3VISfeZ4', '정적분과 미분의 관계', S), ('CpA9Yt2jVsw', '부정적분과 정적분의 관계', S), ('obLpnLHliy0', '실수배·합·차의 정적분', S),
        ('IcL-Iyqi7PQ', '나누어진 구간의 정적분', S), ('wQdN1fYD5B8', '부정적분부터 정적분의 활용까지 정리', L)],
 '09': [('oo5KoBjjK8k', '곡선과 x축 사이의 넓이', S), ('UZhTTSG3rzA', '두 곡선 사이의 넓이', S), ('pjuSFJovQos', '위치와 위치의 변화량', S), ('kDziLNHhvPg', '움직인 거리', S),
        ('ECLJQXdWZCs', '(심화) 이차함수와 x축 사이의 넓이', S), ('uKLENB7NK9E', '(심화) 이차함수와 직선 사이의 넓이', S), ('2N59XQzqitE', '(심화) 삼차함수와 접선 사이의 넓이', S), ('wQdN1fYD5B8', '부정적분부터 정적분의 활용까지 정리', L)]},
'PS1': {
 '01': [('JMfDYbRFryE', '중복순열', S), ('NAUBa2c2Jzs', '같은 것이 있는 순열', S), ('sqUGG9VJ7xQ', '중복순열', L), ('PuEjmHykzi4', '같은 것이 있는 순열', L), ('mUBG0zdCstY', '최단 경로의 수', L)],
 '02': [('95JU_NNJw2w', '중복조합', S), ('5wheQyQxGOc', '중복조합', L)],
 '03': [('z5eQ_qqC6a0', '이항정리', S), ('Xpvvs4wql_0', '이항계수의 성질', S), ('sLVNqWqPUAg', '파스칼의 삼각형', S), ('b20TUnTcKMQ', '파스칼의 삼각형의 성질', S), ('qbQgXEreQ2c', '이항정리', L), ('tISXnbNF6Qc', '파스칼의 삼각형', L)],
 '04': [('GF0WhKqMdy0', '시행과 사건 · 배반사건 · 여사건', S), ('GYUaDsLFu1M', '수학적 확률과 통계적 확률', S), ('9UB2tica8us', '확률의 기본 성질', S), ('D0NqluptDHA', '확률의 덧셈정리', S), ('Bk2pYyWBMO8', '여사건의 확률', S),
        ('M7r4HOspQdk', '확률의 뜻', L), ('qBpkFfnRkEw', '확률의 덧셈정리', L), ('cZzog6QrCUo', '여사건의 확률', L)]},
'PS2': {
 '05': [('02tIKoJuRMw', '조건부확률', S), ('QcgMWT_sgCo', '확률의 곱셈정리', S), ('eJQAHMv1Ei0', '사건의 독립과 종속', S), ('xusWNHNOd30', '조건부확률', L), ('UBEmEAMtTqk', '확률의 곱셈정리', L), ('YpV50N_0Ppg', '독립과 종속', L)],
 '06': [('Z4xxJxuwHWk', '독립시행의 확률', S), ('4tF2LjgU2_c', '독립시행의 확률', L)],
 '07': [('EpL3Wt6PZgA', '확률변수', S), ('_u8RRj0ONB0', '이산확률변수와 확률분포', S), ('orUQN334LN4', '기댓값(평균)', S), ('Nrpx1Wn_OGE', '분산과 표준편차', S), ('QqBC7ejoEUw', '평균·분산의 성질', S),
        ('wtsl5KRxqBA', '이항분포', S), ('Ei-KnyIFbiM', '이항분포의 평균과 분산', S), ('GHNtQsFY_P8', '큰수의 법칙', S), ('ghuey5RcApY', '확률변수와 확률분포', L), ('0RQTrZcQsF0', '이산확률변수의 평균·분산', L), ('27yRJGDc8Fg', '이항분포', L)],
 '08': [('pJRwX-dmbYw', '연속확률변수와 확률밀도함수', S), ('3nZfUUY_zjQ', '정규분포', S), ('cWsLVDipu6w', '표준정규분포', S), ('uN4xz7vJufc', '정규분포의 표준화', S), ('2QFAf_VRYeQ', '이항분포와 정규분포의 관계', S),
        ('CRwbU4j72Ts', '확률밀도함수', L), ('Ktlw0LeI11c', '정규분포 기초', L), ('EfJ36Qd6LfA', '정규분포의 성질', L), ('0wAecx6eNZw', '이항분포와 정규분포', L)],
 '09': [('ycX3S5Zkpjw', '모집단과 표본', S), ('jwhIxaTGe-4', '모평균과 표본평균', S), ('TRYaLb6cViY', '표본평균의 분포', S), ('PgXerQWVmwE', '모평균의 추정', S), ('_UrFlm1mZ74', '모비율과 표본비율', S), ('JU62NS3y40Y', '모비율의 추정', S),
        ('s_hmpArC3qw', '표본평균의 분포', L), ('RQskAuRYey4', '모평균의 추정', L), ('04bPmpNhNd4', '모비율의 추정', L)]}}
CH = {'sak': ['수악중독', 'https://www.youtube.com/@SAJD']}

# 고1 공통수학1 (CM1·CM2): 고1 동영상 강의 목록(hmv_data의 Q1·Q2)을 그대로 씀 — EBSi·수학 훈련소·설레는 수학
import sys as _s, os as _o
_s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..', 'hmv'))
from hmv_data import COURSES as _HC
for _k, _src in (('CM1', 'Q1'), ('CM2', 'Q2')):
    _c = [c for c in _HC if c[0] == _src][0]
    VID[_k] = {u[0]: [tuple(v) for v in u[4]] for u in _c[4]}

# 고1 공통수학2 (CN1·CN2): hmv_data의 Q3·Q4. Q4는 단원 묶음이 달라 제목으로 나눔
_q3 = [c for c in _HC if c[0] == 'Q3'][0]
VID['CN1'] = {u[0]: [tuple(v) for v in u[4]] for u in _q3[4]}
_q4 = {u[0]: [tuple(v) for v in u[4]] for u in [c for c in _HC if c[0] == 'Q4'][0][4]}
_s5 = _q4['05']; _s8 = _q4['08']
VID['CN2'] = {'05': [v for v in _s5 if any(w in v[1] for w in ('뜻', '부분집합', '포함', '한 번에'))],
              '06': [v for v in _s5 if any(w in v[1] for w in ('연산', '합집합', '원소의 개수', '한 번에'))],
              '07': _q4['06'], '08': _q4['07'],
              '09': [v for v in _s8 if '유리' in v[1]],
              '10': [v for v in _s8 if '무리' in v[1]]}
