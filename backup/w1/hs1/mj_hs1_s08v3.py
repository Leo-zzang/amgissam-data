# 08곡 대외 관계 v3 (2026-12-21): 3단계 주인공(갑옷·전신 84ce905c idx1)으로 다시. 원본 v2 설명: (2026-12-13): 역사 인물 가운데, 듀오는 중간 크기 조연(ow 15), 배경 멋있게
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/84ce905c-8c1f-4967-8f0a-feed586b65a3/0_1.png --ow 20 --ar 16:9 --v 7"
S=[
('01','인트로 지켜 낸 우리 땅','breathtaking high drone shot over the rugged east coast of Korea at sunrise, an ancient stone mountain fortress on a ridge above the sea, layered misty mountains and crashing waves','standing on a rocky cliff edge in the foreground looking at the view'),
('02','을지문덕 살수','a calm Goguryeo general in a dark lamellar plate coat on a white horse on a high cliff above the wide Salsu river at dawn, a vast foreign camp of tents spread across the far bank, mist on the water','peeking over the cliff edge beside the horse'),
('03','안시성','the Goguryeo Ansi mountain fortress with massive stone walls on a steep hill, determined defenders in dark lamellar coats standing firm along the walls, a huge foreign camp and an earthen mound far below, dramatic storm clouds','standing behind a stone parapet holding up a small shield'),
('04','장보고 청해진','the merchant leader Jang Bogo standing on the busy wooden pier of Cheonghaejin port on Wando island, large wooden trading ships with sails, sailors carrying ceramics and silk, turquoise sea and green islands','carrying a small crate of ceramics on the pier'),
('05','발해 신라도 친선','a Balhae king in a grand wooden palace hall in snowy Sanggyeong kindly greeting envoys from Silla and Tang with gifts, red pillars and fur rugs, snow falling outside','holding a gift box with a ribbon at the side'),
('06','서희 담판','the wise Goryeo diplomat Seo Hui sitting calmly across a low table from a Khitan commander inside a large felt tent, a map of the northern rivers spread between them, soft lantern light','holding the corner of the map to keep it flat'),
('07','강감찬 귀주','the elderly white-bearded Goryeo general Gang Gam-chan on horseback on a hill overlooking the wide Gwiju plain, rows of Goryeo horsemen in bright lamellar coats below, strong wind and dramatic sunlight through clouds','standing beside the horse holding the reins'),
('08','천리장성','breathtaking drone shot of a long stone wall winding for miles across the northern mountains of Goryeo, workers carrying stones to finish it, autumn colors and golden light','sitting on the wall in the foreground eating rice balls'),
('09','윤관 별무반 동북 구성','the Goryeo general Yun Gwan in a dark lamellar plate coat standing before three special units of horsemen, foot guards and monks in grey robes in front of a newly built fortress in snowy northeast mountains','standing in the front row trying to look brave'),
('10','이자겸 금 사대','a proud Goryeo noble Yi Ja-gyeom in rich robes bowing to accept a scroll from a Jurchen Jin envoy in fur hats inside a Goryeo palace hall, other officials frowning behind','looking shocked behind a pillar'),
('11','강화도 천도','a long line of royal court boats crossing the misty sea strait to Ganghwa island, officials and families carrying belongings, the green island fortress walls ahead','rowing a tiny boat beside the big ships'),
('12','김윤후 처인성','the monk Kim Yun-hu in grey robes standing firm on the low earthen walls of Cheoin fortress with farmers and villagers beside him, a vast plain and gathering clouds','holding a wooden pole and standing guard next to the farmers'),
('13','팔만대장경','monks carefully carving thousands of wooden printing blocks in a mountain temple workshop, the Janggyeong Panjeon storage halls of Haeinsa with long wooden shelves, misty Gayasan mountain','carrying a wooden block with both hands'),
('14','삼별초 진도 제주','Goryeo ships with sails leaving Ganghwa and sailing to Jindo and Jeju island, volcanic Hallasan mountain and black stone walls of a fortress on the Jeju coast, dramatic sunset sea','waving from the bow of the leading ship'),
('15','사대교린 사군 육진','Joseon officials led by general Kim Jong-seo building new stone forts along the Tumen river in the far north, autumn birch forests and wide river valley, workers lifting stones','holding a blueprint scroll on the riverbank'),
('16','삼포 개항','the busy Busanpo harbor of Joseon with Japanese merchant ships unloading goods, Joseon officials checking trade, markets with pottery and cotton, sunny sea and mountains','trading a little bag of cotton at a stall'),
('17','이순신 한산도','the admiral Yi Sun-sin in a dark navy commander uniform standing on the deck of a turtle ship near Hansan island, panokseon ships spread in a crane wing formation on a sparkling sea, dramatic clouds','standing at the side of the deck holding a spyglass'),
('18','행주 의병','Haengju mountain fortress on a hill above the Han river, brave Joseon women carrying stones in their aprons to the defenders on the walls, general Gwon Yul directing them','carrying a small stone in a tiny apron'),
('19','병자호란 남한산성','King Injo in winter robes inside snowy Namhansanseong fortress listening to two groups of officials arguing, one urging peace talks and one urging resistance, cold blue light','sitting on a snowy step with worried faces'),
('20','통신사 피날레','a grand Joseon envoy procession of Tongsinsa officials in colorful robes marching through an Edo town street lined with cheering Japanese crowds, cherry blossoms and Mount Fuji in the distance','marching at the front of the procession waving'),
]
T=", the historical people of this event are the main subject in the center, realistic humans in historically accurate costumes, two stylized 3D animated young helpers of medium size, about one third of the frame height, standing on the ground near the edge of the frame, a girl with hot pink bob hair and red scarf and a boy with dark brown hair, green scarf and broad strong shoulders, both in dark steel plate outfits with gold filigree trim and gold round medallions and black leather boots, same faces and outfits as the reference, {a}, life-size scale on the ground, breathtaking cinematic background with rich detail and depth, epic natural scenery and real Korean architecture, golden hour or dramatic light, museum-quality detail, realistic documentary photo style, no text, no letters"
out=[]
for n,l,sc,a in S:
    p="a wide photorealistic scene of Korean history: "+sc+T.format(a=a)+REF
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag|spear|sword|army|soldier|military|troop|execut|prison|banner|armor|chibi|child',body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["08-"+n,l,p])
json.dump(out,open('mj_hs1_s08v3.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s08v3.json','w'),ensure_ascii=False)
print(len(out))
