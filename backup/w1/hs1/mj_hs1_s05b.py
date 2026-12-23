# 05곡 (2026-12-13): 가사 순서대로 20장, 드론샷 섞기, 가끔 귀여운 동물, 역사 인물 중심, 듀오는 구석 조연(형님 12-13)
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 10 --ar 16:9 --v 7"
S=[
('01','인트로 조선 시작','high drone shot at sunrise over early Joseon Hanyang, Gyeongbok Palace newly built below Bugaksan mountain, city walls winding over green hills',
 'early Joseon travel hanbok','standing on a rock on the mountain ridge in the foreground waving at the new capital, a baby magpie perched on the girl\'s hand'),
('02','이성계와 신진 사대부','a dignified general in red royal robes meeting a group of scholar-officials in white robes and black gat hats in a pine forest pavilion',
 'early Joseon scholar robes','pouring tea for the meeting, the boy spilling a little and blushing'),
('03','정도전 조선경국전 한양 천도','a wise scholar unrolling a huge map of the new capital Hanyang on a wooden floor, officials gathered around pointing at palace sites',
 'early Joseon clerk robes','holding the corners of the giant map, the girl pointing at the palace spot'),
('04','태종 육조 직계제','a stern king on the throne receiving reports directly from six ministers kneeling in a row in a palace hall',
 'early Joseon palace attendant robes','standing at the side holding six document scrolls, the boy counting them on his fingers'),
('05','호패법 16세 이상 남자','a village government office where young men line up to receive small wooden name tags hung on cords',
 'early Joseon village clothes','proudly showing their own little wooden name tags, a curious puppy sniffing the tag'),
('06','세종 의정부 서사제','a kind king smiling in a bright palace hall while three senior ministers in red robes discuss documents with him at a low table',
 'early Joseon court robes','serving cups of tea, both smiling at the friendly harmony'),
('07','집현전 훈민정음','scholars at work late at night in the Jiphyeonjeon hall, candlelight, stacks of books, a king studying the shapes of the mouth and tongue with them',
 'early Joseon scholar robes','sitting at a small desk practicing writing, the girl showing her neat paper with a big smile'),
('08','사군 육진 북쪽 국경','drone shot of the northern frontier along the Amnok and Duman rivers in autumn, new stone fortresses on ridges, settlers building villages',
 'thick padded hanbok with fur hats','standing on a hill holding a map of the north, a baby deer peeking out from behind them'),
('09','성종 경국대전 완성','a young king receiving a thick completed law book from bowing officials in a grand palace hall, golden light',
 'early Joseon court robes','carrying the heavy book together on a silk cushion, the boy wobbling under its weight'),
('10','홍문관 경연','a royal study session where the king sits across from scholars reading the classics together at low desks',
 'early Joseon scholar robes','sitting in the back row, the boy nodding off while the girl nudges him awake'),
('11','의정부 육조 승정원 의금부','split screen composition, left three high ministers in council, right a royal secretariat clerk running with a royal order',
 'early Joseon clerk robes','the girl taking notes in the council side and the boy running with a scroll on the secretariat side'),
('12','삼사 사헌부 사간원 홍문관','low angle shot of three officials boldly presenting written advice to the king in a palace courtyard, other officials watching in surprise',
 'early Joseon official robes','standing behind the three officials holding up their own tiny scroll of advice'),
('13','고려 삼사 회계 vs 조선 삼사 언론','split screen composition, left a Goryeo accounting office with abacus and grain sacks, right Joseon officials speaking up before the king',
 'half Goryeo half Joseon mixed outfits','the boy counting coins on the left side and the girl raising her hand to speak on the right side'),
('14','팔도 관찰사 수령 파견','drone shot of a long road through green Joseon countryside, a governor\'s procession with a palanquin heading to a provincial town',
 'early Joseon travel hanbok','walking beside the palanquin carrying a plain wooden signpost, a baby pony trotting with them'),
('15','향리 유향소','a county office yard where a magistrate works with local clerks, and local yangban elders meet in a nearby hall',
 'early Joseon clerk robes','carrying ink and paper between the two buildings, the boy tripping on his long sleeves'),
('16','과거 문과 무과 잡과','a grand civil service exam held in a palace courtyard, hundreds of candidates in white robes writing on long papers under umbrellas',
 'early Joseon student robes','sitting among the candidates writing, the girl concentrating and the boy chewing his brush'),
('17','상피제 임기제','a magistrate leaving a town at the end of his term, villagers waving goodbye, a new magistrate arriving from the other side of the road',
 'early Joseon village clothes','waving goodbye with the villagers, a little goat stealing the boy\'s straw hat'),
('18','훈구와 사림','split screen composition, left rich meritorious officials in silk feasting in a mansion, right humble rural scholars reading books in a simple countryside study',
 'early Joseon scholar robes','the girl reading with the rural scholars on the right and the boy peeking at the feast on the left'),
('19','사화와 조광조 서원 향약','a quiet Confucian academy seowon in autumn mountains, scholars gathering to read and villagers making a community pledge together',
 'early Joseon scholar robes','sweeping fallen leaves in the academy courtyard, a fluffy kitten chasing the leaves'),
('20','붕당 동인 서인','split screen composition, a palace corridor where two groups of officials in robes stand facing east and west in a friendly but stubborn standoff',
 'early Joseon official robes','standing in the middle between the two groups shrugging with puzzled faces'),

]
out=[]
for n,label,sc,c,a in S:
    p=("a wide photorealistic scene of Korean history: "+sc+", the historical people of this event are the clear main subject, large and expressive in the center of the frame, realistic humans in historically accurate costumes, two tiny cute 3D vinyl chibi figurine helpers in a lower corner at the edge of the frame as a small supporting role, a red-haired girl and a brown-haired boy, wearing "+c+", "+a+", standing on the ground, historically accurate architecture, museum-quality cinematic detail, realistic documentary photo style like a museum reconstruction, natural light, no text, no letters"+REF)
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt',body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["05-"+n,label,p])
json.dump(out,open('mj_hs1_s05b.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s05b.json','w'),ensure_ascii=False)
print(len(out))
