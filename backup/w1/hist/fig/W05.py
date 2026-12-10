import wfig as F
COL = {'영': ['EGY', 'SDN', 'SDS', 'UGA', 'KEN', 'ZMB', 'ZWE', 'BWA', 'ZAF', 'NGA', 'GHA', 'SLE', 'MWI'],
       '프': ['DZA', 'TUN', 'MAR', 'MRT', 'MLI', 'NER', 'TCD', 'SEN', 'GIN', 'CIV', 'BFA', 'BEN', 'GAB', 'COG', 'CAF', 'MDG', 'DJI'],
       '독': ['NAM', 'TZA', 'CMR', 'TGO'], '이': ['LBY', 'ERI', 'SOM'], '벨': ['COD'], '포': ['AGO', 'MOZ', 'GNB'], '독립': ['ETH', 'LBR']}
def africa(hide=None, lab=True, arrows=True, extra=()):
    g = {k: v for k, v in COL.items()}
    labels = []
    if hide:
        for key, mark in hide.items():
            g['#e9b8d9' if mark == '(가)' else '#ffe08a'] = g.pop(key)
    ar = [((31, 30), (25, -30), '#c0392b'), ((-5, 14), (40, 11), '#1f5fa8')] if arrows else []
    leg = [(k, {'영': '영국', '프': '프랑스', '독': '독일', '이': '이탈리아', '벨': '벨기에', '포': '포르투갈', '독립': '독립국'}[k]) for k in g if k in COL] if lab else None
    return F.wmap('africa', g, arrows=ar, labels=list(extra), legend=leg, W=380)
SEA = {'영': ['MMR', 'MYS', 'BRN'], '프': ['VNM', 'LAO', 'KHM'], '네': ['IDN'], '미': ['PHL'], '독립': ['THA']}
def seasia(mark=None, labels=()):
    g = dict(SEA)
    if mark:
        for k, m in mark.items(): g[{'(가)': '#e9b8d9', '(나)': '#ffe08a'}[m]] = g.pop(k)
    return F.wmap('seasia', g, labels=list(labels), legend=[(k, {'영': '영국', '프': '프랑스', '네': '네덜란드', '미': '미국', '독립': '독립 유지'}[k]) for k in g if k in SEA], W=380)
FIG = {
 2: africa(arrows=True, extra=[(31, 31.5, '카이로', 10), (19, -36, '케이프타운', 10)]),
 3: africa(extra=[(32.5, 9.8, '★', 16)]),
 5: seasia(),
 7: F.wmap('westasia', {'#c9b3e6': ['DEU'], '#eee8da': []}, dots=[(28.98, 41.0, '비잔티움(이스탄불)'), (44.4, 33.3, '바그다드')], lines=[((28.98, 41.0), (44.4, 33.3), '#7b3fa0')], W=380),
 9: seasia(),
 10: F.flow(['산업 혁명', '생산품 증가', '*( ㉠ ) 확보 필요', '해외 식민지 쟁탈'], title='제국주의 등장 배경'),
 14: ('replace', africa(hide={'영': '(가)'}, lab=False, arrows=False)),
 15: africa(extra=[(32.5, 9.8, '★', 16)]),
 16: africa(extra=[(39, 9, '(가)', 13)]),
 17: seasia(mark={'독립': '(가)'}, labels=[(101, 15, '(가)', 13)]),
 18: ('replace', africa(hide={'벨': '(가)'}, lab=False, arrows=False, extra=[(23, -2, '(가)', 13)])),
 23: seasia(mark={'프': '(가)', '네': '(나)'}, labels=[(105.5, 16, '(가)', 13), (111, -2.5, '(나)', 13)]),
 24: ('replace', africa(hide={'프': '(가)', '영': '(나)'}, lab=False, arrows=False, extra=[(2, 22, '(가)', 13), (32, 18, '(나)', 13)])),
 27: F.wmap('world', {}, dots=[(31.2, 30.0, '카이로'), (18.4, -33.9, '케이프타운'), (88.4, 22.6, '콜카타'), (13.4, 52.5, '베를린'), (29.0, 41.0, '비잔티움'), (44.4, 33.3, '바그다드')],
     lines=[((31.2, 30), (18.4, -33.9), '#c0392b'), ((31.2, 30), (88.4, 22.6), '#c0392b'), ((13.4, 52.5), (29, 41), '#7b3fa0'), ((29, 41), (44.4, 33.3), '#7b3fa0')], W=460, legend=[('#c0392b', '(가)'), ('#7b3fa0', '(나)')]),
 30: F.chart([('식민지 비율', '#c0392b', [10, 90])], ['1880년', '1914년'], ymax=100, unit='(%)', title='아프리카 땅 중 유럽 식민지 비율', kind='bar'),
 34: F.wmap('world', {'영': ['MMR', 'MYS'], '프': ['MDG'], '미': ['PHL'], '독립': ['ETH']}, labels=[(96, 23, '(가)', 11), (47, -19, '(나)', 11), (122, 13, '(다)', 11), (39, 9, '(라)', 11)], W=460),
 36: africa(),
}
NOTEFIG = [africa(extra=[(31, 31.5, '카이로', 10), (19, -36, '케이프타운', 10), (32.5, 9.8, '파쇼다', 10)]), seasia(labels=[(101, 15, '타이', 11)]),
 F.flow(['산업 혁명 → 원료·시장 필요', '사회 진화론·인종주의', '*제국주의 식민지 쟁탈', '아프리카·아시아 분할'], title='제국주의의 등장')]
