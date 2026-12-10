from cute import *
P=person
KR='#c1121f'  # 곤룡포 빨강
def S(*a,bg='#fff'): return svg(''.join(a),bg)
SC=[
 # 선사·고조선
 S(ground('#d8c39a'),boar(74,74,.9),P(38,42,1.05,hr='cave',bt='fur',pr='axe',mood='open'),bg='#fdf0d5'),
 S(ground('#c9e4a5'),P(36,42,1.05,hr='bun',hc='#6b4226',bt='fur',pr='pot'),hut(80,70,.8),bg='#eef8e0'),
 S(ground('#d8e2dc'),dolmen(70,72,1.1),P(32,40,1,hr='top',bt='hanbok',bc='#9c6644',pr='dagger',mood='smile'),bg='#f1f5f9'),
 S(ground('#c9e4a5'),bear(78,72,.8),P(40,40,1.05,hr='top',bd='white',bt='robe',bc='#7b6ad0',ht='band',pr='dagger'),bg='#fff4e0'),
 S(ground('#e0d0b0'),P(42,40,1.05,hr='top',ht='band',bd='mus',bt='armor',bc='#7f5539',pr='sword',mood='angry'),fire(82,74,.7),bg='#fbe9e0'),
 S(ground('#c9e4a5'),P(28,44,.85,hr='top',bt='hanbok',bc='#bc6c25',pr='rice'),P(70,44,.85,hr='white',bd='white',bt='monk',pr='',mood='smile',flip=True),drum(86,28,.7),bg='#f5ecff'),
 # 삼국
 S(castle(76,40,.9),rider(36,56,.95,ht='crown',bd='mus',bt='armor',bc='#e9c46a',pr='flag'),bg='#e8f2ff'),
 S(P(40,42,1.05,ht='crown',bt='robe',bc='#7b6ad0',pr='lotus'),star(80,22,1.2),star(86,40,.8),bg='#fff0f6'),
 S(ground('#d8e2dc'),rider(42,52,1.05,ht='helmet',bt='armor',bc='#c1121f',pr='spear',mood='angry'),bg='#ffe8e8'),
 S(ground('#c9e4a5'),palace(66,50,.85),arrowU(26,30,.0),P(26,46,.8,ht='crown',bd='mus',bt='robe',bc='#c1121f',pr='flag'),bg='#fff7e0'),
 S(P(40,42,1.05,ht='gold',bt='robe',bc='#2a9d8f',pr='law'),stele(82,64,.7,'佛'),bg='#e7f8f5'),
 S(waves(82),ship(64,70,.8,sail='#ffe8a3'),P(28,42,.85,ht='crown',bt='robe',bc='#264653',pr='flagb'),bg='#e3f2fd'),
 S(waves(84,'#90caf9'),mountain(78,64,.6,False),stele(84,40,.55,'眞'),P(36,42,1.05,ht='gold',bt='armor',bc='#2a9d8f',pr='flag'),bg='#eef6ff'),
 S(waves(76),rider(40,48,.9,ht='helmet',bd='long',bt='armor',bc='#457b9d',pr='sword',mood='angry'),bg='#e0f4ff'),
 S(waves(84),ship(26,72,.6,sail='#ccc',flag='#555'),P(64,42,1,ht='helmet',bt='armor',bc='#2a9d8f',pr='flag'),star(84,18,1.1),bg='#e6fff4'),
 # 남북국
 S(ground('#c9e4a5'),P(40,42,1.05,ht='gold',bt='robe',bc='#c1121f',pr='rice'),bags(80,72,.8),bg='#fff8e1'),
 S(ground('#d8e2dc'),mountain(74,60,.8),P(36,42,1.05,ht='helmet',bd='long',bt='armor',bc='#6d597a',pr='flag'),tiger(80,24,.6),bg='#f3efff'),
 S(waves(80),ship(56,68,.95,hull='#6d597a',sail='#fff',flag='#c1121f'),bg='#e3f2fd'),
 S(waves(82),island(74,74,.8),P(36,40,1,ht='helmet',bt='armor',bc='#1d4e89',pr='flagb'),ship(82,58,.4),bg='#e3f9ff'),
 S(P(30,44,.8,ht='crown',bt='armor',bc='#bc4749',pr='sword',mood='angry'),P(70,44,.8,ht='crown',bt='armor',bc='#2b2d42',pr='spear',mood='angry',patch=True,flip=True),bg='#fff0e6'),
 S(P(50,42,1.05,ht='ikseon',bd='long',bt='robe',bc='#c1121f',pr='flag'),star(18,24,1),star(82,24,1),star(84,60,.8),bg='#fff7e0'),
 # 고려
 S(P(40,42,1.05,ht='ikseon',bt='robe',bc='#c1121f',pr='scroll'),P(80,58,.55,hr='top',bt='hanbok',bc='#adb5bd',mood='smile',flip=True),bg='#e9f5ff'),
 S(P(40,42,1.05,ht='gat',bd='long',bt='hanbok',bc='#f1faee',pr='scroll'),P(80,52,.6,ht='ikseon',bt='robe',bc='#c1121f',flip=True),bg='#f6f8ea'),
 S(P(30,44,.85,ht='gat',bd='long',bt='hanbok',bc='#a8dadc',mood='open'),P(72,44,.85,ht='helmet',bt='armor',bc='#6c757d',mood='sad',flip=True),prop('speech').replace('translate','translate') if False else '<g transform="translate(-12,28) scale(.9)">'+prop('speech').replace('고구려!','강동6주')+'</g>',bg='#eef9ff'),
 S(ground('#d8e2dc'),P(40,40,1.05,hr='white',bd='white',ht='helmet',bt='armor',bc='#e9c46a',pr='sword'),star(82,28,1.2),bg='#fff3e0'),
 S(ground('#e9e5d0'),rider(42,52,1.05,ht='helmet',bd='mus',bt='armor',bc='#386641',pr='spear'),castle(86,40,.5),bg='#eef8e0'),
 S(palace(70,60,.75),P(32,42,.95,hr='bald',bt='monk',pr='',mood='open'),'<text x="74" y="34" font-size="12" text-anchor="middle" fill="#2b4c7e" font-weight="700">西京</text>',bg='#f0f4ff'),
 S(P(40,42,1.05,ht='helmet',bd='mus',bt='armor',bc='#6c757d',pr='sword',mood='angry'),P(80,58,.55,ht='gat',bt='hanbok',bc='#f1faee',mood='sad',flip=True),bg='#fff0f0'),
 S(waves(80),island(50,70,1),castle(50,52,.7),P(84,40,.55,hr='bald',bt='monk',pr='bow',flip=True),bg='#e3f2fd'),
 S(waves(84),ship(70,72,.6,flag='#c1121f'),P(32,40,.95,ht='helmet',bt='armor',bc='#c1121f',pr='flag',mood='angry'),bg='#fff0e6'),
 S(P(40,42,1.05,ht='ikseon',bt='robe',bc='#c1121f',pr='sword'),chain(80,30,1.2),bg='#eef8f0'),
 S(ground('#c9e4a5'),rider(52,52,1,ht='helmet',bd='long',bt='armor',bc='#2a9d8f',pr='bow',flip=True),arrowU(18,20,.8),bg='#e8f7ff'),
 S(ground('#c9e4a5'),P(36,42,1,hr='top',bt='hanbok',bc='#bc6c25',pr='sickle'),sprout(72,74,1),sprout(86,78,.7),scroll2(80,32,.8,'田'),bg='#f2fbe8'),
 # 조선 전기
 S(palace(62,58,.95),P(26,46,.75,ht='ikseon',bd='long',bt='robe',bc='#c1121f',pr='sword'),bg='#fff7e0'),
 S(P(40,42,1.05,ht='ikseon',bt='robe',bc='#c1121f',pr='hopae'),'<g font-size="8" font-weight="700" fill="#555">'+''.join(f'<rect x="72" y="{14+i*11}" width="20" height="9" rx="2" fill="#e9ecef" stroke="#adb5bd"/><text x="82" y="{21+i*11}" text-anchor="middle">{t}</text>' for i,t in enumerate('吏戶禮兵刑工'))+'</g>',bg='#f8f0ff'),
 S(P(40,42,1.1,ht='ikseon',bd='long',bt='robe',bc='#c1121f',pr='book'),star(84,20,1),bg='#fff7e0'),
 S(P(40,42,1.05,ht='ikseon',bt='robe',bc='#c1121f',pr='law'),bg='#f3f0ff'),
 S(P(40,42,1.05,ht='gat',bd='mus',bt='hanbok',bc='#f1faee',pr='scroll',mood='sad'),'<g fill="#e76f51">'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="3" ry="1.8" transform="rotate(30 {x} {y})"/>' for x,y in [(78,20),(86,40),(72,56),(88,70)])+'</g>',bg='#fff4ea'),
 S(waves(80),turtleship(46,70,1.05),P(78,34,.55,ht='helmet',bd='long',bt='armor',bc='#1d4e89',pr='sword',flip=True),bg='#e3f2fd'),
 # 조선 후기
 S(P(36,42,1.05,ht='ikseon',bt='robe',bc='#c1121f',pr='bowl'),bags(80,70,.75),bg='#fff8e1'),
 S(snow(),ground('#fff'),P(40,42,1.05,ht='ikseon',bt='robe',bc='#577590',pr='',mood='sad'),castle(84,62,.6,'#e9ecef','#577590'),bg='#e3f0ff'),
 S(P(40,42,1.05,ht='ikseon',bt='robe',bc='#c1121f',pr=''),'<g transform="translate(80,34)"><path d="M-10,0 A10,10 0 1,1 0,10" stroke="#2a9d8f" stroke-width="3" fill="none"/><path d="M-4,12 L2,10 L-2,5Z" fill="#2a9d8f"/><circle cx="-8" cy="-16" r="4" fill="#e63946"/><circle cx="8" cy="-16" r="4" fill="#1d4e89"/></g>',bg='#effaf6'),
 S(mountain(50,62,1.3,True),'<ellipse cx="50" cy="44" rx="7" ry="2.4" fill="#74c0fc"/>',stele(74,76,.7,'定'),bg='#e8f4ff'),
 S(P(36,42,1.05,ht='ikseon',bd='long',bt='robe',bc='#c1121f',pr='scale'),'<rect x="70" y="58" width="22" height="16" rx="2" fill="#f1e3c8" stroke="#b08968"/><text x="81" y="70" font-size="9" text-anchor="middle" fill="#7f5539" font-weight="700">½</text>',bg='#fff7e0'),
 S(castle(76,64,.8),P(34,42,1,ht='ikseon',bt='robe',bc='#c1121f',pr='book'),bg='#f0f7ff'),
 S(ground('#e0d0b0'),P(40,42,1.05,ht='band',bd='mus',bt='hanbok',bc='#f1faee',pr='torch',mood='angry'),fire(82,70,.8),bg='#ffece0'),
 S(P(36,42,1.05,ht='gat',bd='long',bt='hanbok',bc='#f1faee',pr='scroll'),sun(80,28,.9,'人'),bg='#fffbe6'),
 S(ground('#e0d0b0'),P(28,46,.8,ht='band',bt='hanbok',bc='#f1faee',pr='sickle',mood='angry'),P(68,46,.8,ht='band',bt='hanbok',bc='#f1faee',pr='hammer',mood='angry',flip=True),bg='#fff0e6'),
 # 개항기
 S(palace(64,56,.95),P(26,46,.75,ht='gat',bd='mus',bt='robe',bc='#7b2d26',pr='hammer'),bg='#fff7e0'),
 S(waves(80),ship(66,68,.85,hull='#495057',sail='#fff',flag='#1d4e89',smoke=False),P(26,44,.7,ht='helmet',bt='armor',bc='#c1121f',pr='bow'),bg='#e8f0ff'),
 S(stele(36,62,1.3,'斥'),ship(78,64,.5,hull='#495057',flag='#1d4e89'),waves(86),bg='#fff5f5'),
 S(scroll2(30,48,1.3,'約'),ship(74,64,.75,hull='#343a40',sail='#e9ecef',flag='#c1121f',smoke=True),waves(84),bg='#f4f4f4'),
 S(fire(76,68,1),P(36,42,1.05,ht='band',bt='armor',bc='#6c757d',pr='spear',mood='angry'),bg='#fff0e6'),
 S(fire(80,40,.7),envelope(76,66,1.1),P(32,42,.95,ht='western',bt='suit',bc='#1d3557',pr='sword',mood='angry'),bg='#eef4ff'),
]
assert len(SC)==54,len(SC)
