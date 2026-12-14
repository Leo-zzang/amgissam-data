# 07곡 탕평과 세도 정치 (2026-12-13): 역사 인물 가운데, 듀오는 중간 크기 조연(ow 15), 배경 멋있게
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 15 --ar 16:9 --v 7"
S=[
('01','인트로 탕평','high drone shot over Joseon Hanyang at sunrise, Changdeok Palace and the Seonggyungwan academy among autumn trees, layered misty mountains glowing gold','standing on a rocky ridge in the foreground pointing at the palace'),
('02','영조 탕평비','an elderly wise king in red royal robes unveiling a tall stone stele in front of the Seonggyungwan academy gate, scholars bowing around him, ginkgo trees in golden autumn','pulling away the cloth from the stele together'),
('03','서원 정리 이조 전랑 축소','royal officials closing the wooden gate of a small Confucian academy in the mountains and rolling up its signboard, local scholars watching with long faces, misty pine valley','carrying a small box of books out of the gate'),
('04','균역법 군포 반','a village tax office yard where an official cuts a bolt of hemp cloth in half with scissors and hands it back to smiling farmers, thatched houses and persimmon trees behind','holding the other half of the cloth with big grins'),
('05','속대전 강한 왕권','an elderly king seated on a throne holding a newly bound law book, officials from two groups kneeling quietly in perfect rows, golden morning light through latticed doors','standing at the side holding a brush and ink stone'),
('06','정조 규장각','a young scholarly king in red robes reading with scholar officials inside the Gyujanggak royal library at Changdeok Palace, towering bookshelves and a lotus pond seen through the doors','climbing a small ladder to fetch a book from the shelf'),
('07','초계문신제','young officials in green robes taking an exam before the king in a palace hall, the king smiling and checking their papers, candle light and painted screens','handing out fresh paper to the officials'),
('08','장용영 친위','royal guards in bright ceremonial uniforms marching in a grand parade along the walls of Suwon Hwaseong fortress, the king watching from the gate tower','marching at the end of the parade with tiny drums'),
('09','수원 화성 우뚝','breathtaking drone shot of Suwon Hwaseong fortress walls and gate towers at golden hour, the city inside glowing, autumn trees and blue mountains around','sitting on the fortress wall in the foreground waving'),
('10','서얼 검서관','scholar officials of humble birth in plain robes being welcomed into the royal library by the king, they bow deeply with joyful faces, stacks of books around','clapping happily beside the door'),
('11','신해통공','a lively Joseon market street in Hanyang where small merchants freely open their stalls selling cloth, pottery and vegetables, crowds of shoppers, tiled roofs and morning sun','carrying a basket of vegetables through the crowd'),
('12','대전통편','officials presenting a thick new law book to the king in a bright palace hall, symmetrical pillars and a painted sun and moon screen behind','holding the heavy book cover open together'),
('13','정조 한계 측근','the king in a quiet room surrounded only by a few close trusted officials whispering, other officials peeking from outside the paper doors, dramatic shadows','peeking through a hole in the paper door'),
('14','세도 정치 외척','a few wealthy in-law noblemen in luxurious silk robes gathered in a grand mansion hall around a council map, a very young king sitting small and lonely on a distant throne','standing next to the young king looking worried'),
('15','매관매직','an official at a dim mansion gate secretly receiving heavy bags of coins from a man who receives an official hat in return, lantern light and long shadows','hiding behind a stone lantern watching with shocked faces'),
('16','삼정 문란','tired farmers in a cold village yard handing over sacks of rice and bolts of cloth to stern officials, empty storehouses and bare winter trees','helping an old farmer carry a small sack'),
('17','홍경래 평안도','a large crowd of farmers and miners in winter clothes gathering on the snowy bank of the Cheongcheon river in Pyeongan province at dawn, a strong leader in a fur hat standing on a rock speaking','standing in the snow at the edge of the crowd with puzzled faces'),
('18','임술 진주','a crowd of farmers gathering in front of the gate of Jinju county office holding written petitions, Jinju fortress walls and the Nam river behind under a cloudy sky','holding up their own tiny petition paper'),
('19','안핵사 삼정이정청','a royal inspector official arriving on horseback at a village to listen to farmers, clerks setting up a new office to fix the tax system, calm spring light','handing the inspector a list of problems'),
('20','정리 피날레','panoramic view of Changdeok Palace courtyard at sunset with kings Yeongjo and Jeongjo, scholars and farmers standing together, glowing autumn mountains behind','waving goodbye at the front of the courtyard'),
]
T=", the historical people of this event are the main subject in the center, realistic humans in historically accurate Joseon costumes, two cute 3D vinyl chibi figurine helpers of medium size, about one third of the frame height, standing on the ground near the edge of the frame, a red-haired girl and a brown-haired boy in late Joseon hanbok, {a}, life-size scale on the ground, breathtaking cinematic background with rich detail and depth, epic natural scenery and real Korean architecture, golden hour or dramatic light, museum-quality detail, realistic documentary photo style, no text, no letters"
out=[]
for n,l,sc,a in S:
    p="a wide photorealistic scene of Korean history: "+sc+T.format(a=a)+REF
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag',body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["07-"+n,l,p])
json.dump(out,open('mj_hs1_s07.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s07.json','w'),ensure_ascii=False)
print(len(out))
