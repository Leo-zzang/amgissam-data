import wfig as F
A = ['DEU', 'AUT', 'HUN', 'ITA']; B = ['GBR', 'FRA', 'RUS']
def eu(la='(가) 진영', lb='(나) 진영', extra=(), lines=(), dots=(), arrows=()):
    return F.wmap('europe', {'#f4a6a6': A, '#9cc3f0': B}, labels=list(extra), lines=list(lines), dots=list(dots), arrows=list(arrows), W=420,
                  legend=[('#f4a6a6', la), ('#9cc3f0', lb)] if la else None)
BAL = {'#ffe08a': ['SRB', 'BIH', 'MNE', 'KOS', 'MKD', 'ALB', 'BGR', 'GRC', 'ROU', 'HRV', 'SVN'], '#f4a6a6': ['AUT', 'HUN'], '#c9b3e6': ['TUR']}
def bal(dots=(), extra=()):
    return F.wmap('balkan', BAL, dots=list(dots), labels=list(extra), W=400)
WEST = [((4.0, 51.2), (6.2, 49.5), '#c0392b'), ((6.2, 49.5), (7.4, 47.6), '#c0392b')]
EAST = [((21.0, 55.5), (24.0, 50.5), '#1f5fa8'), ((24.0, 50.5), (26.5, 46.0), '#1f5fa8')]
FIG = {
 0: eu(),
 1: bal(dots=[(18.41, 43.86, '★')], extra=[(17.8, 44.6, '보스니아', 10)]),
 2: bal(extra=[(21, 44, '세르비아', 10), (25, 42.7, '불가리아', 10), (22, 39.5, '그리스', 10), (16.5, 47.6, '오스트리아·헝가리', 10), (33, 39, '오스만 제국', 10)]),
 3: eu(extra=[(1.5, 48.2, '서부 전선', 11)], lines=WEST),
 5: F.person('조국이 당신을 필요로 합니다! 지금 바로 입대하십시오!', '전쟁 포스터', hat='군모', coat='#3d5a3d'),
 10: eu(),
 11: bal(dots=[(18.41, 43.86, '사라예보')]),
 13: bal(extra=[(21, 43.5, '이 지역', 13)]),
 18: eu(la='', extra=[(37, 56, '11월 혁명(1917)', 11)], lines=WEST),
 20: eu(la='', extra=[(1.5, 48.2, '서부 전선', 11), (28.5, 53, '동부 전선', 11)], lines=WEST + EAST),
 23: ('replace', F.timeline([('사라예보 사건', '1914'), ('(가)', ''), ('러시아 전쟁 이탈', '1918.3'), ('독일 항복', '1918.11')], W=440)),
 28: F.wmap('world', {'#f4a6a6': ['DEU'], '#f7e39c': ['USA'], '#ffd0a0': ['MEX']}, arrows=[((13.4, 52.5), (-99.1, 19.4))], dots=[(13.4, 52.5, '베를린'), (-99.1, 19.4, '멕시코')], W=460),
 29: F.wmap('westasia', {'#e9b8d9': ['TUR']}, labels=[(34, 39, '(가)', 13)], W=400),
 31: eu(la='', extra=[(37, 56, '러시아 혁명(1917)', 11)], lines=WEST),
 33: F.wmap('world', {'#9cc3f0': ['GBR', 'FRA', 'RUS', 'USA', 'JPN', 'IND', 'CAN', 'AUS'], '#f4a6a6': ['DEU', 'AUT', 'HUN', 'TUR', 'BGR']}, W=460, legend=[('#9cc3f0', '연합국과 그 식민지·자치령 일부'), ('#f4a6a6', '동맹국')]),
}
NOTEFIG = [eu('3국 동맹(독·오·이)', '3국 협상(영·프·러)', lines=WEST + EAST, extra=[(1.5, 48.2, '서부 전선', 11), (28.5, 53, '동부 전선', 11)]),
 bal(dots=[(18.41, 43.86, '사라예보')], extra=[(21, 44, '세르비아', 10), (33, 39, '오스만 제국', 10)]),
 F.timeline([('사라예보 사건', '1914'), ('미국 참전', '1917.4'), ('러시아 이탈', '1918.3'), ('독일 항복', '1918.11')], title='제1차 세계 대전 전개')]
