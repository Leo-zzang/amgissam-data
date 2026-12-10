import wfig as F
def india(dots=(), arrows=(), extra=()):
    return F.wmap('india', {'영': ['IND', 'PAK', 'BGD']}, dots=list(dots), arrows=list(arrows), labels=list(extra), W=340)
SALT = dict(dots=[(72.58, 23.02, '아마다바드'), (72.8, 20.9, '단디', 6, 10)], arrows=[((72.58, 23.02), (72.8, 20.95))])
def wa(g, extra=(), dots=()):
    return F.wmap('westasia', g, labels=list(extra), dots=list(dots), W=400)
FIG = {
 0: F.person('폭력이 아니라 진리와 사랑의 힘으로 영국에 맞서야 합니다.', '(가)', hat='없음', coat='#f2efe6'),
 1: F.wmap('china', {'청': ['CHN']}, dots=[(116.4, 39.9, '베이징'), (117.0, 36.6, '산둥반도')], W=380),
 2: F.person('술탄제를 없애고 로마자를 쓰는 근대 국가를 세우자!', '(가)', hat='군모', coat='#3d5a3d'),
 3: india(**SALT),
 6: wa({'#ffe7c2': ['ISR', 'PSX', 'JOR']}, dots=[(35.2, 31.8, '팔레스타인')]),
 7: F.wmap('seasia', {'#e9b8d9': ['IDN']}, labels=[(113, -1, '(가)', 13)], W=380),
 8: wa({'#e9b8d9': ['EGY']}, extra=[(29.5, 26.5, '(가)', 13)], dots=[(32.5, 30.5, '수에즈 운하')]),
 10: ('replace', F.person('폭력은 짐승의 법이고, 비폭력은 인간의 법입니다.', '(가)', hat='없음', coat='#f2efe6')),
 11: F.wmap('china', {'청': ['CHN']}, dots=[(116.4, 39.9, '베이징'), (117.0, 36.6, '산둥반도')], W=380),
 13: wa({'#ffe7c2': ['ISR', 'PSX']}, dots=[(35.2, 31.8, '팔레스타인')], extra=[(42, 29, '아랍인', 12)]),
 18: ('replace', F.wmap('africa', {'프': ['DZA', 'MAR', 'TUN']}, labels=[(2, 28, '알제리', 11), (-7, 31.5, '모로코', 10), (9.6, 34, '튀니지', 10)], W=380)),
 20: wa({'#e9b8d9': ['TUR']}, extra=[(34, 39, '(가)', 13)]),
 30: F.wmap('westasia', {'#e9b8d9': ['IND', 'PAK'], '#ffe08a': ['TUR']}, labels=[(70, 26, '(가)', 13), (34, 39, '(나)', 13)], W=420),
 32: F.wmap('asia', {'영': ['IND'], '프': ['VNM'], '네': ['IDN'], '미': ['PHL']}, labels=[(79, 21, '인도', 11), (106, 16, '베트남', 10), (114, -1, '인도네시아', 10), (122, 13, '필리핀', 10)], W=460),
 34: india(**SALT),
}
NOTEFIG = [F.wmap('asia', {'영': ['IND'], '프': ['VNM'], '네': ['IDN'], '#f6d27a': ['TUR'], '청': ['CHN']},
  labels=[(79, 21, '인도: 간디', 11), (106, 16, '베트남: 호찌민', 10), (114, -1, '인도네시아: 수카르노', 10), (34, 39, '튀르키예: 케말', 10), (105, 35, '중국: 5·4 운동', 11)], W=480),
 india(extra=[(78, 25, '소금 행진(1930)', 11)], **SALT)]
