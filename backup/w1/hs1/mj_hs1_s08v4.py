# 08곡 v4 (2026-12-21 형님 OK 새 설정): 한 장면=외울 단어 하나=동작 하나, 기억 소품 크게, 인물 가운데 표정·몸짓,
# 12-21 형님: 얼굴 고정(ow 60), 키는 어른과 같게.
# 주인공 둘은 사건에 직접 참여(화면 1/4, 가장자리), 웃음 포인트 3~5, 구도 섞기. 3단계 oref 84ce905c 0_1.
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/84ce905c-8c1f-4967-8f0a-feed586b65a3/0_1.png --ow 35 --ar 16:9 --v 7"
S=[
('01','인트로 지켜 낸 우리 땅','dynamic low angle shot of four Korean heroes of different eras walking together to the camera on a cliff above the east sea at sunrise, a Goguryeo general, a Goryeo diplomat with a scroll, a Goryeo monk and a Joseon admiral, wind blowing their robes, epic sky','striding along with them and pointing ahead excitedly'),
('02','을지문덕 살수','the Goguryeo general Eulji Mundeok on a riverbank raising his arm high as a signal, a wooden river dam bursting open and a huge wave of river water rushing down the Salsu river, a crowd of foreign horsemen in the shallow river looking up in panic','pulling hard on the thick rope of the dam gate with all their strength, faces straining'),
('03','당 태종 안시성','inside the Ansi fortress gate, Goguryeo defenders in dark lamellar coats bracing a giant wooden gate shut with long beams, outside a huge earthen mound is being piled up by a foreign host far below, storm clouds','pushing their backs against the giant wooden gate with gritted teeth and feet sliding'),
('04','나당 동맹·당항성','a Silla envoy and a Tang official in a grand hall shaking hands happily over a map of the Korean peninsula and the yellow sea, a model ship sailing from Danghangseong harbor on the map','holding the two ends of the long map up proudly'),
('05','장보고 청해진','the merchant leader Jang Bogo standing on the prow of a big trading ship pointing to a sea chart spread on a barrel, a bustling Cheonghaejin harbor with celadon pots, silk rolls and crates being loaded, turquoise sea','carrying a wobbly tower of stacked ceramic crates, about to tip over'),
('06','발해 무왕·문왕','split composition: left side a Balhae king Mu leading horsemen boarding ships to the Shandong coast, right side a smiling Balhae king Mun in a palace hall exchanging gifts with Silla envoys on a long friendship road through snowy mountains','on the friendship road carrying a gift box with a big ribbon'),
('07','서희 담판 강동 6주','inside a large felt tent, the wise Goryeo diplomat Seo Hui talking with confident hand gestures, the Khitan commander across the low table nodding and sweating while pushing six small model fortresses across the table to Seo Hui','counting the six model fortresses on their fingers with wide eyes, holding up six fingers'),
('08','강감찬 귀주 대첩','the elderly white-bearded Goryeo general Gang Gam-chan on a hill sweeping a commander baton ahead, a strong wind blowing from behind him, rows of Goryeo horsemen charging across the Gwiju plain with flying dust, dramatic sunlight','holding onto their hats against the strong wind behind the general'),
('09','천리장성·나성','aerial drone shot of a long stone wall winding like a dragon across the northern mountains of Goryeo, many workers passing stones hand to hand in a long human line, autumn colors','in the human line passing a heavy stone, the boy almost dropping it'),
('10','윤관 별무반','the Goryeo general Yun Gwan on a platform reviewing three clearly different columns marching past: a column of horsemen, a column of foot guards, and a column of monks in grey robes, snowy northeast mountains and a new fortress','pointing at the three columns one by one and counting one two three on their fingers'),
('11','이자겸 금 사대','a proud Goryeo noble Yi Ja-gyeom in rich robes bowing low to accept a scroll from a Jurchen Jin envoy in fur hats, Goryeo officials behind him frowning and covering their faces in disbelief','peeking from behind a pillar with jaws dropped'),
('12','최우 강화도 천도','a fleet of royal boats loaded with court belongings, chests and scrolls crossing a misty sea strait to green Ganghwa island, the powerful ruler Choe U standing on the lead boat pointing to the island','sitting on top of a big pile of luggage in a small boat, rowing hard'),
('13','김윤후 처인성','the monk Kim Yun-hu in grey robes on the low earthen wall of Cheoin fortress raising a bow to the sky as a foreign commander on horseback falls back far away, farmers cheering beside him','cheering and jumping with the farmers, tossing straw hats in the air'),
('14','팔만대장경','monks carving wooden printing blocks in a mountain temple workshop at Haeinsa, a huge mountain of stacked wooden blocks reaching the ceiling, long wooden shelves of Janggyeong Panjeon behind','straining to hold up the leaning tower of wooden blocks so it does not fall'),
('15','삼별초 강화 진도 제주','top-down view of the sea showing a dotted route of sailing ships linking three islands in order: Ganghwa, Jindo and Jeju with Hallasan volcano, sunset light','standing on the bow of the lead ship pointing at the three islands in order'),
('16','사대교린 사군 육진','split composition: left side Joseon envoys bowing politely with tribute to a Ming court, right side Joseon builders raising four forts and six garrisons of stone along the Tumen and Amnok rivers in the far north','holding a big blueprint showing four plus six small forts'),
('17','삼포 개항','aerial view of three busy Joseon harbors on the south coast side by side, Busanpo, Jepo and Yeompo, Japanese trading ships unloading copper and buying cotton cloth, markets full of people','running between the harbors carrying bundles of cotton cloth'),
('18','임진왜란 이순신·행주','the admiral Yi Sun-sin on the deck of a turtle ship giving orders with a fan as panokseon ships spread in a crane wing formation on a sparkling sea near Hansan island, a dragon head on the bow of the turtle ship','hanging onto the dragon head of the turtle ship with wind in their hair'),
('19','남한산성 주화 주전','King Injo on a wooden throne in snowy Namhansanseong, two ministers arguing in front of him, one pointing to the left with an open palm for peace talks and one pointing to the right with a fist for resistance, cold blue light','split between the two ministers, the girl pointing left and the boy pointing right, arguing with each other'),
('20','통신사 피날레','a grand Joseon Tongsinsa envoy procession in colorful robes marching through an Edo town street, Japanese townspeople lining up eagerly to receive calligraphy and paintings from the Joseon scholars, cherry blossoms and Mount Fuji','handing out rolled calligraphy scrolls to the eager crowd'),
]
T=", the historical people of this event are the main subject in the center with lively expressions and dynamic gestures, realistic humans in historically accurate costumes, two stylized 3D animated young heroes of normal adult height, as tall as the historical people beside them, at the side of the frame actively taking part in the event, a girl with hot pink bob hair and red scarf and a boy with dark brown hair, green scarf and broad strong shoulders, both in dark steel plate outfits with gold filigree trim and gold round medallions and black leather boots, same faces and outfits as the reference, {a}, life-size scale on the ground, funny and memorable storytelling moment, breathtaking cinematic background with rich detail, real Korean scenery and architecture, dramatic light, no text, no letters"
out=[]
B2=r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag|spear|sword|army|soldier|military|troop|execut|prison|banner|armor|chibi|child|teen'
for n,l,sc,a in S:
    p="a wide cinematic scene of Korean history: "+sc+T.format(a=a)+REF
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(B2,body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["08-"+n,l,p])
json.dump(out,open('mj_hs1_s08v4.json','w'),ensure_ascii=False,indent=1)
print(len(out))
