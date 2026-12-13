# 06곡 붕당과 환국 (2026-12-13): 역사 인물 가운데, 듀오는 중간 크기 조연(ow 15), 배경 멋있게
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 15 --ar 16:9 --v 7"
S=[
('01','인트로','high drone shot over Joseon Hanyang at golden hour, Changdeok Palace roofs among autumn trees, misty layered mountains and the Han river glowing in the distance','standing on a rocky ridge in the foreground pointing at the palace'),
('02','비변사 최고 기구','senior Joseon officials in red and blue robes gathered around a huge painted map of the northern borders in a grand candle-lit council hall with tall wooden pillars','holding a lantern over the map'),
('03','의정부 육조 약해짐','split screen composition, left an empty quiet council hall covered in dust with a single sleepy clerk, right a crowded busy council hall full of officials handing scrolls to one chief minister','the girl peeking into the empty hall and the boy carrying a tall stack of scrolls to the busy hall'),
('04','훈련도감 월급','royal guards in red uniforms and black hats lining up in a training yard to receive sacks of rice as their monthly pay from a clerk at a wooden gate, palace walls and pine mountains behind','helping carry a small rice sack together'),
('05','오군영','sweeping drone shot of Hanyang city walls winding over green hills in spring, five guard camps with tiled roofs placed around the capital, cherry blossoms and morning mist','sitting on the city wall in the foreground counting the camps on their fingers'),
('06','속오군','a Joseon village square where a nobleman in a gat, farmers and servants stand together in one long line practicing a local defense drill with wooden staffs, thatched houses and golden rice fields behind','standing at the end of the line holding tiny wooden staffs, a puppy joining the line'),
('07','광해군 중립 외교','a thoughtful king in red royal robes standing in the middle of a palace hall between a Ming envoy in red silk on the left and a Later Jin envoy in a fur hat on the right, both bowing, dramatic window light','balancing a long wooden scale between the two envoys'),
('08','1623 인조반정','at night a group of officials in dark robes holding paper lanterns walking quickly through the great gate of Changdeok Palace to place a new king on the throne, full moon and glowing gate roof','tiptoeing behind them with their own small lantern'),
('09','서인 남인 공론','two groups of scholar officials in white and blue robes debating politely in an open pavilion above a lotus pond, willow trees and mountains reflected in the water','sitting on the pavilion steps writing notes'),
('10','현종 예송','a royal memorial hall where officials in plain hemp mourning robes argue respectfully in two rows before a young king, plain white cloth curtains and incense mist','standing by a pillar holding a calendar scroll'),
('11','자의 대비 상복','an elderly queen dowager in plain white hemp robes seated on a cushion, officials in front of her holding up one finger and three fingers to argue about mourning years, soft candle light','holding up their own fingers with puzzled faces'),
('12','서인 신권 남인 왕권','split screen composition, left scholars bowing deeply to a large book of rites on a stand, right officials bowing deeply to the royal throne, symmetrical palace architecture','the girl standing on the book side and the boy on the throne side'),
('13','숙종 환국','a young strong king in red robes pointing decisively while one group of officials walks out of the palace hall with heads down and another group walks in proudly, dramatic sunbeams','pressed against the door frame watching with big eyes'),
('14','일당 전제화 왕권','low angle shot of a king seated high on a golden throne under a painted sun and moon screen, rows of officials in identical robes kneeling below in perfect lines','kneeling at the very end of the row peeking up'),
('15','노론 소론 분열','a group of officials in a palace garden splitting into two groups walking down two different stone paths at a fork, autumn maple trees and a misty pond','standing at the fork looking at both ways'),
('16','이조 전랑 인사권','officials in a ministry office all reaching for one important personnel register scroll at the same time, scattered papers and brush pots','trying to catch the falling papers'),
('17','나라 흔들','drone shot of Hanyang under dark storm clouds with a beam of light breaking through onto the palace, wind bending the pines on the mountains','holding onto their hats against the wind on a hilltop'),
('18','서원 붕당 근거지','Dosan Seowon Confucian academy in autumn mountains, scholars in white robes arriving with books and gathering on wooden verandas, golden ginkgo trees','sweeping ginkgo leaves at the academy gate, a kitten playing in the leaves'),
('19','산림 큰 선비','an old respected scholar with a long white beard in a mountain hermitage among pine trees and a waterfall, young scholars bowing to visit him','pouring tea for the visitors'),
('20','붕당 흐름 정리','panoramic view of a grand palace courtyard at sunset with the king, officials of different groups and scholars all standing together in harmony, Bugaksan mountain glowing behind','waving goodbye at the front of the courtyard'),
]
T=", the historical people of this event are the main subject in the center, realistic humans in historically accurate Joseon costumes, two cute 3D vinyl chibi figurine helpers of medium size, about one third of the frame height, standing on the ground near the edge of the frame, a red-haired girl and a brown-haired boy in late Joseon hanbok, {a}, life-size scale on the ground, breathtaking cinematic background with rich detail and depth, epic natural scenery and real Korean architecture, golden hour or dramatic light, museum-quality detail, realistic documentary photo style, no text, no letters"
out=[]
for n,l,sc,a in S:
    p="a wide photorealistic scene of Korean history: "+sc+T.format(a=a)+REF
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag',body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["06-"+n,l,p])
json.dump(out,open('mj_hs1_s06.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s06.json','w'),ensure_ascii=False)
print(len(out))
