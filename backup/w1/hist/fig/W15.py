import wfig as F
USSR = ['RUS', 'UKR', 'BLR', 'KAZ', 'UZB', 'TKM', 'KGZ', 'TJK', 'GEO', 'ARM', 'AZE', 'EST', 'LVA', 'LTU', 'MDA']
EAST = ['POL', 'CZE', 'SVK', 'HUN', 'ROU', 'BGR']
WEST = ['GBR', 'FRA', 'ITA', 'BEL', 'NLD', 'NOR', 'DNK', 'PRT', 'LUX', 'ISL']
BORDER = [((10.9, 54.0), (11.0, 52.0), '#c0392b'), ((11.0, 52.0), (10.2, 50.6), '#c0392b'), ((10.2, 50.6), (12.1, 50.3), '#c0392b')]
def de(dots=(), extra=(), arrows=()):
    return F.wmap('germany', {'#9cc3f0': [], '#c9b3e6': ['DEU']}, lines=BORDER, dots=list(dots), labels=list(extra), arrows=list(arrows), W=380)
def kor(extra=()):
    return F.wmap('eastasia', {'#f7e39c': ['KOR'], '#f4a6a6': ['PRK']}, lines=[((124.5, 38), (129.5, 38), '#c0392b')], labels=list(extra), W=380)
FIG = {
 0: F.wmap('world', {'#9cc3f0': ['USA'], '#f4a6a6': USSR}, labels=[(-100, 40, '(가)', 13), (90, 62, '(나)', 13)], W=460),
 1: F.wmap('europe', {'#9cc3f0': WEST + ['DEU']}, arrows=[((-11, 50), (-3, 48)), ((-11, 45), (-6, 43))], W=420),
 2: F.wmap('europe', {'#e9b8d9': WEST}, labels=[(0, 46, '(가) 가입국 일부', 11)], W=420),
 3: de(dots=[(13.4, 52.52, '베를린')]),
 6: F.wmap('africa', {'#ffe08a': ['CMR', 'SEN', 'TGO', 'MDG', 'COD', 'SOM', 'BEN', 'NER', 'BFA', 'CIV', 'TCD', 'CAF', 'COG', 'GAB', 'MLI', 'NGA', 'MRT']}, W=380, legend=[('#ffe08a', '1960년에 독립한 나라')]),
 7: F.wmap('westasia', {'#e9b8d9': ['ISR']}, dots=[(35.2, 31.8, '(가)')], W=400),
 8: F.person('수에즈 운하는 이집트인의 것이다. 운하를 국유화한다!', '(가)', hat='없음', coat='#3d5a3d'),
 9: F.wmap('china', {'#f4a6a6': ['CHN'], '#9cc3f0': ['TWN']}, labels=[(105, 34, '(가)', 14), (121, 23.5, '타이완', 10)], W=380),
 15: ('replace', de(dots=[(13.4, 52.52, '베를린')], extra=[(8.2, 50.5, '서독', 13), (13, 51.5, '동독', 13)])),
 19: ('replace', F.person('수에즈 운하는 이집트인의 피와 땀으로 만든 것이다. 이제 이집트가 운하를 되찾는다!', '(가)', hat='없음', coat='#3d5a3d')),
 20: de(dots=[(13.4, 52.52, '서베를린'), (8.68, 50.11, '프랑크푸르트')], arrows=[((8.68, 50.11), (13.2, 52.4), '#1f5fa8')], extra=[(13, 51.3, '소련 점령지', 11)]),
 23: ('replace', F.timeline([('트루먼 독트린', '1947'), ('쿠바 미사일 위기', '1962')], segs=['', '(가)', ''], W=360)),
 29: kor(extra=[(127, 38.5, '38도선', 10)]),
 32: de(extra=[(8.2, 50.5, '서독', 13), (13, 51.5, '동독', 13)]),
 34: F.wmap('westasia', {'#e9b8d9': ['ISR', 'PSX']}, labels=[(35, 31, '(가)', 12)], W=400),
}
NOTEFIG = [F.wmap('europe', {'#9cc3f0': WEST + ['DEU'], '#f4a6a6': EAST + USSR}, lines=[((10.9, 54.6), (13.8, 48.8), '#222'), ((13.8, 48.8), (16.5, 46.5), '#222')], W=420,
  legend=[('#9cc3f0', '자본주의 진영(NATO·마셜 계획)'), ('#f4a6a6', '공산주의 진영(바르샤바 조약 기구·코메콘)')], labels=[(15, 52, '철의 장막', 11)]),
 F.timeline([('트루먼 독트린', '1947'), ('베를린 봉쇄', '1948'), ('NATO', '1949'), ('6·25 전쟁', '1950'), ('반둥 회의', '1955'), ('베를린 장벽', '1961'), ('쿠바 위기', '1962')], W=520, title='냉전의 전개')]
