# 13곡 1회고사 연대표송 v2 (12-22 형님: 주인공 빼고 가사 장면 위주, 기억에 남게 멋있고 재밌게). 시대별 한 장면 = 외울 사건 하나
import json,re
TAIL=", the historical people are the main subject in the center with lively expressions and dynamic gestures, realistic humans in historically accurate costumes, cinematic painterly realism like a historical epic film, bright natural daylight, soft glowing light, clear vivid colors, rich detail, real Korean scenery and architecture, no text, no letters"
REF=" --sref https://cdn.midjourney.com/858bf319-ff2a-4abc-8347-7045cd90ce24/0_0.png https://cdn.midjourney.com/0f72f4d2-73cf-446c-86af-33f86914c972/0_3.png https://cdn.midjourney.com/53fcf5f7-ad8a-4dba-a40f-0ba857cbe77e/0_0.png https://cdn.midjourney.com/77d96821-db9b-4efc-9242-1ebc4b0791aa/0_2.png --sw 30 --ar 16:9 --v 7"  # 12-22 형님: 08 톤 유지·밝게·다양한 샷
S=[
('01','인트로 연도 따라 쭉','aerial drone shot, drone shot of a long glowing golden road winding across Korean mountains and rivers from a bronze age village in the distance to a Joseon harbor with steamships in the front, tiny travelers walking along it at sunrise'),
('02','고조선 위만 멸망','low angle shot, an ancient Gojoseon king in a bronze crown standing on a hill beside a huge bronze age stone dolmen, holding a bronze mirror that shines, villagers raising their hands below, misty valley'),
('03','여러 나라','high angle shot from above, five small ancient tribal villages of Buyeo, Goguryeo, Okjeo, Dongye and Samhan shown side by side across a valley like a living map, each with its own harvest festival and dancing people'),
('04','소수림왕 불교 장수왕 평양','side view shot, a Goguryeo king in a feathered hat welcoming a Buddhist monk carrying a golden Buddha statue at a palace gate, and behind them a royal procession moving to a new capital by a wide river'),
('05','법흥왕 불교 공인 진흥왕 한강','low angle heroic shot, a Silla king in a golden crown raising his hand on a hill above the wide Han River at sunrise, a Silla stone monument beside him, monks and officials cheering behind him'),
('06','살수 안시성','split scene: on the left a Goguryeo general on a horse on the bank of a river watching the water rush out of a broken dam, on the right a huge Goguryeo stone fortress on a mountain holding strong under a blue sky'),
('07','백제 고구려 멸망 삼국 통일','high angle shot, a Silla king in a golden crown fitting three different colored puzzle pieces shaped like the three kingdoms together on a giant stone map of Korea, officials around him amazed'),
('08','발해 건국','low angle shot from below, Dae Joyeong, a Balhae founder in a fur hat, standing on a snowy mountain ridge at Dongmosan raising his hand, his people building a new city with wooden walls below, northern sky'),
('09','고려 건국 후삼국 통일','eye-level shot, Wang Geon, Goryeo founder in a royal robe, joining the hands of two rival kings in a grand hall, three crowns placed together on a table, officials bowing'),
('10','노비안검법 과거제','side view shot, a Goryeo king tearing up a long scroll as freed servants cheer and walk out of a gate, while in the next courtyard young scholars write exam answers at low desks with brushes'),
('11','서희 귀주 무신 정변','over-the-shoulder shot, a Goryeo diplomat in a black official hat calmly talking with a Khitan general in a felt tent, pointing at six marked spots on a map, the general scratching his head'),
('12','강화 천도 삼별초','top-down aerial shot, top-down view of Goryeo royal boats carrying the court across a narrow sea strait to Ganghwa island, a palace on the island, sunset sea glittering'),
('13','공민왕 위화도 과전법','side view shot in the rain, a Goryeo general on a white horse turning his whole column of riders around on Wihwado river island in heavy rain, dramatic clouds, determined face'),
('14','조선 건국','low angle shot, King Taejo of Joseon in a red royal robe standing before the main royal palace of Seoul with Bugaksan mountain behind, crowds celebrating with lanterns, new dynasty dawn'),
('15','육조 직계제 훈민정음 경국대전','eye-level close shot, King Sejong in a red royal robe smiling and holding up a book of the new Korean alphabet in a palace library, scholars around him excited, a thick law book on the shelf'),
('16','동인 서인 임진왜란','split scene: on the left scholars in two groups arguing on opposite sides of a palace courtyard, on the right Admiral Yi Sun-sin in a red cloak standing on the deck of a turtle ship on the sea'),
('17','인조반정 정묘 병자','side view shot, a Joseon king in a dark robe walking through a snowy mountain fortress gate of Namhansanseong in winter, officials following with worried faces, snow falling'),
('18','균역법 정조 규장각','high angle shot, King Jeongjo in a red royal robe in the bright royal library Gyujanggak reading with young scholars, Suwon Hwaseong fortress visible through the window'),
('19','홍경래 임술 병인 신미양요','wide shot, crowds of Joseon farmers holding paper lanterns and long petition papers gathering in front of a county office at night with upset faces, and far beyond a misty sea with western sailing ships near a coastal fortress'),
('20','강화도 조약 임오 갑신 피날레','aerial drone shot, Incheon harbor at sunset with old Korean sailing boats and new steamships side by side, a new post office building in the town, people looking out at the sea with hope'),
]
BAN=r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag|spear|sword|army|soldier|military|troop|execut|prison|banner|armor|teen|chain|chibi|child|invad|torch'
out=[]
for n,l,sc in S:
    p="a wide cinematic scene of Korean history: "+sc+TAIL+REF
    hit=re.findall(BAN,p.split(' --')[0],re.I)
    if hit: print('BAN',n,hit)
    out.append(["13-"+n,l,p])
json.dump(out,open('mj_hs1_s13v3.json','w'),ensure_ascii=False,indent=1)
print(len(out))
