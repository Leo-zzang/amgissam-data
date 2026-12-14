# 09곡 수취 체제와 경제 (2026-12-13): 역사 인물 가운데, 듀오는 중간 크기 조연(ow 15), 배경 멋있게
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 15 --ar 16:9 --v 7"
S=[
('01','인트로 세금 정리','breathtaking drone shot over golden terraced rice fields and a Joseon village at harvest time, farmers carrying bundles of rice along paths, layered misty mountains at sunrise','standing on a field ridge in the foreground waving'),
('02','조세 공물 역','a Joseon county office yard where farmers bring three kinds of tribute: sacks of rice, baskets of local specialties like dried fish and ginseng, and young men lining up for public labor, clerks writing records','helping carry a small basket of dried persimmons'),
('03','민정 문서 촌주','a Silla village headman with a scroll and brush counting people, cows, horses and mulberry trees in a peaceful village near Seowongyeong, thatched houses and green hills','counting cows on their fingers next to the headman'),
('04','관료전 녹읍 폐지','a Silla king in a golden palace hall handing official salary land documents to bowing officials while proud noblemen frown, golden crowns and red pillars','holding a stack of land documents'),
('05','전시과 전지 시지','Goryeo officials receiving rights to collect harvest from rice fields and timber forests, a clerk pointing to a field on one side and a forest on the other, autumn countryside','holding a bundle of dry branches and a sheaf of rice'),
('06','벽란도 아라비아 상인','the busy international port of Byeongnando on the Yeseong river with Arabian merchants in turbans, Song Chinese traders and Goryeo merchants exchanging celadon, silk and spices, large wooden ships','carrying a small celadon vase carefully'),
('07','건원중보 은병','a Goryeo market where a merchant proudly shows round coins and a silver bottle-shaped currency but villagers still trade rice and cloth instead, puzzled faces','holding a big coin up to the light'),
('08','과전법 직전법','early Joseon officials at a land registry office handing out field documents for land around Hanyang in Gyeonggi province, rows of record books, a map of fields','stamping a document with a red seal'),
('09','세종 공법','King Sejong in blue royal robes with scholars measuring rice fields of different quality and weather with measuring rods and charts, golden harvest fields','holding one end of a measuring rope'),
('10','방납 폐단','tired farmers in a cold village forced to buy expensive tribute goods from greedy middlemen at a stall piled with goods at high prices, a family leaving their house with bundles','looking upset next to the price board with no letters'),
('11','영정법 대동법','Joseon officials collecting tax rice by the amount of land, farmers happily bringing rice, cloth and coins instead of tribute goods to a large storehouse, a clear autumn sky','pushing a small cart of rice bags'),
('12','균역법 공인','a busy Joseon government storehouse where licensed tribute merchants buy goods for the royal court with the collected rice and cloth, carts and porters everywhere','checking a list beside the merchants'),
('13','모내기법 이모작','breathtaking view of farmers transplanting rice seedlings in flooded paddies in a long row in early summer, mountains reflected in the water, barley being harvested in nearby fields','planting rice seedlings in the water with rolled up pants'),
('14','광작 상품 작물','a large Joseon farm with fields of ginseng under shade roofs, tobacco and cotton plants, a rich farmer counting coins while workers harvest','holding a big ginseng root proudly'),
('15','송상 경강상인 만상 내상','merchant boats crowded on the Han river at Mapo with Gyeonggang merchants unloading rice and salt, merchants from Kaesong with ledgers, lively riverside storehouses','rolling a barrel along the dock'),
('16','도고 독점','a wealthy wholesale merchant in a big storehouse full of goods he bought up, small traders waiting outside looking worried, lantern light','peeking at the huge piles of goods'),
('17','신해통공 상평통보','a lively Hanyang market street where small merchants freely sell their goods and customers pay with Sangpyeong Tongbo coins strung on cords, morning sun on tiled roofs','paying with a string of coins'),
('18','장시 보부상','traveling peddlers with large wooden back frames walking on a mountain road to a rural five-day market, colorful stalls, villagers, autumn trees','carrying tiny back frames on their shoulders'),
('19','광산 덕대','a Joseon mining site in the mountains where a mining manager directs hired miners carrying baskets of ore and silver, wooden tunnels and torches','wearing small miner helmets holding a lantern'),
('20','정리 피날레','panoramic view of a prosperous Joseon market town at sunset with farmers, merchants and officials together, rice fields and boats on the river, glowing mountains','waving goodbye at the front of the market'),
]
T=", the historical people of this event are the main subject in the center, realistic humans in historically accurate Joseon costumes, two cute 3D vinyl chibi figurine helpers of medium size, about one third of the frame height, standing on the ground near the edge of the frame, a red-haired girl and a brown-haired boy in late Joseon hanbok, {a}, life-size scale on the ground, breathtaking cinematic background with rich detail and depth, epic natural scenery and real Korean architecture, golden hour or dramatic light, museum-quality detail, realistic documentary photo style, no text, no letters"
out=[]
for n,l,sc,a in S:
    p="a wide photorealistic scene of Korean history: "+sc+T.format(a=a)+REF
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag',body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["09-"+n,l,p])
json.dump(out,open('mj_hs1_s09.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s09.json','w'),ensure_ascii=False)
print(len(out))
