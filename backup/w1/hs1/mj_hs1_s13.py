# 13곡 1회고사 연대표송 (2026-12-20): 전쟁·정변 장면은 평화적 상징(지도·기념비·회의)으로
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 15 --ar 16:9 --v 7"
S=[
('01','인트로 선사부터 개항까지','a long glowing timeline path winding across a misty Korean mountain valley at sunrise, with stone age huts, a bronze age dolmen, an ancient palace, a Goryeo temple and a Joseon palace placed in order along the path','walking along the path holding a scroll map'),
('02','고조선 위만 멸망 여러 나라','a bronze age dolmen on a grassy hill with an ancient Gojoseon chieftain in bronze ornaments, a bronze mirror and a set of bronze bells displayed on a stone altar, villages of several early states in the valleys beyond','placing a wildflower on the dolmen'),
('03','소수림왕 불교 장수왕 평양','a Goguryeo king in red robes welcoming a Buddhist monk at a palace gate, then a grand royal procession moving to the new capital Pyongyang along the Daedong River','carrying a small lotus lantern'),
('04','법흥왕 불교 공인 진흥왕 한강','a Silla king in a golden crown raising a stone monument on a mountain ridge overlooking the wide Han River, Silla officials bowing','holding a measuring rope beside the monument'),
('05','살수 안시성','a vast ancient Goguryeo mountain fortress of stone on a cliff above a river at dusk, a calm Goguryeo general in red robes standing on the ramparts looking at a huge empty plain, peaceful but majestic','peeking over the stone wall'),
('06','삼국 통일 발해 건국','a Silla king and Balhae founder Dae Joyeong shown as two grand palaces facing each other across a map-like landscape, north and south, both kings standing proudly before their halls','holding up a big paper map of the peninsula'),
('07','고려 건국 후삼국 통일','Wang Geon, the Goryeo founder, in a yellow royal robe receiving bows from two other regional lords in a grand hall of Gaegyeong, three groups uniting into one','clapping happily at the side'),
('08','녹읍 폐지 청해진','Jang Bogo standing on the deck of a large trading ship at Cheonghaejin harbor with many merchant ships from Tang and Japan, busy sea trade under blue sky','carrying a bundle of silk'),
('09','노비안검법 과거제','a Goryeo king Gwangjong freeing a long line of happy people with documents, and in the next courtyard young scholars sitting a civil service exam at low desks','handing out brushes to the scholars'),
('10','서희 강동 6주 귀주','the Goryeo diplomat Seo Hui calmly negotiating at a tent table with a Khitan envoy, a map of six northern regions spread on the table, both sides polite','holding the corner of the map'),
('11','동북 9성 이자겸 묘청','a Goryeo general building new northern castle walls with workers in snowy mountains, and a monk Myocheong pointing to the old western capital Pyongyang','carrying a small stone block'),
('12','무신 정변 최충헌','stern Goryeo officers in plain dark robes taking over a palace council hall while scholar officials in tall black hats step aside quietly, tense but calm mood','tiptoeing past the officials'),
('13','강화 천도 삼별초 공민왕','the Goryeo royal court moving by boats across the strait to Ganghwa island, then King Gongmin and Queen Noguk in Goryeo royal robes standing together in a palace garden','rowing a small boat'),
('14','위화도 과전법 조선','General Yi Seong-gye on horseback turning back at Wihwado river island, then crowned as the first Joseon king in front of a new palace in Hanyang','holding the reins of a small pony'),
('15','6조 직계제 훈민정음 경국대전','King Sejong in a red royal robe with a dragon emblem showing a newly made Korean alphabet book to delighted scholars, a thick law code book on the desk','reading the alphabet book together'),
('16','동인 서인 임진왜란','Confucian officials divided into two groups east and west in a palace courtyard, and beyond them Admiral Yi Sun-sin standing proudly in front of a turtle ship at a calm harbor','saluting the turtle ship'),
('17','인조반정 정묘 병자 균역법','a Joseon king walking down from Namhansanseong mountain fortress in deep snow with officials, then King Yeongjo reducing cloth tax for happy farmers','holding an umbrella against the snow'),
('18','정조 규장각 홍경래 임술','King Jeongjo in a red royal robe in the Gyujanggak royal library with young scholars and stacks of books, and outside farmers gathered with petitions','stacking books on a shelf'),
('19','병인 신미양요 강화도 조약','Ganghwa island coastline with old stone fortresses, foreign sailing ships and steamships passing far offshore, and on shore officials signing a treaty in a pavilion','watching the ships with a spyglass'),
('20','임오군란 갑신정변 피날레','a grand sunset over Seoul with Joseon palace roofs, a new post office building, and a giant glowing timeline from ancient times to the late Joseon era arching across the sky like a rainbow','cheering with both arms up'),
]
T=", the historical people of this event are the main subject in the center, realistic humans in historically accurate Korean costumes, two cute 3D vinyl chibi figurine helpers of medium size, about one third of the frame height, standing on the ground near the edge of the frame, a red-haired girl and a brown-haired boy in late Joseon hanbok, {a}, life-size scale on the ground, breathtaking cinematic background with rich detail and depth, epic natural scenery and real Korean architecture, golden hour or dramatic light, museum-quality detail, realistic documentary photo style, no text, no letters"
SUB=r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag|spear|sword|army|soldier|military|troop|execut|prison|banner|armor|tomb raid|invad|mongol'
out=[]
for n,l,sc,a in S:
    p="a wide photorealistic scene of Korean history: "+sc+T.format(a=a)+REF
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(SUB,body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["13-"+n,l,p])
json.dump(out,open('mj_hs1_s13.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s13.json','w'),ensure_ascii=False)
print(len(out))
