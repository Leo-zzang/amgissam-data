# 03곡 (2026-12-12): 가사 순서대로 20장, 드론샷 등 구도 섞기, 가끔 귀여운 동물, 모든 장면에 듀오
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 25 --ar 16:9 --v 7"
# 번호, 가사, 장면, 의상, 듀오 행동
S=[
('01','인트로 고려 체제 정리해','high drone shot at sunrise over the Goryeo capital Gaegyeong, Manwoldae palace stone terraces climbing Songaksan mountain, tiled roofs and morning mist',
 'Goryeo travel robes','standing on a grassy ridge in the foreground pointing at the palace, a fluffy white puppy wagging its tail beside them'),
('02','태조 왕건 호족과 혼인','colorful Goryeo royal wedding in Gaegyeong palace courtyard, the king in red robes and many local lords\' families attending with gifts',
 'Goryeo festival silk robes','carrying a big basket of wedding rice cakes, the boy sneaking a bite while the girl gives him a look'),
('03','왕씨 성을 내려 주며 포섭','low angle shot of the king on palace stairs handing a royal name scroll to a kneeling local lord in fine robes, his family smiling behind him',
 'Goryeo palace attendant robes','holding the scroll tray, the boy mouthing the new name to himself and practicing a deep bow'),
('04','사심관 기인 견제','split screen composition, left an official traveling back to his hometown Gyeongju on horseback, right sons of local lords living in rooms in the capital',
 'Goryeo travel robes','one on each side of the split, the girl riding a tiny donkey on the left and the boy carrying a homesick lord\'s son\'s pillow on the right'),
('05','북진 정책 서경 훈요 십조','old king writing a ten-article scroll by candlelight, through the open window the walls of the western capital Pyongyang along the Daedong river',
 'Goryeo court robes','holding the candle steady, the boy counting the articles on his fingers and running out of fingers'),
('06','광종 노비안검법','busy government office where officials examine piles of old servant documents and hand freedom papers to joyful commoners',
 'Goryeo clerk robes','the girl stamping freedom papers while the boy is hugged by a happy family jumping for joy'),
('07','호족 힘 줄고 재정 늘어나','top down drone shot of a royal storehouse yard filling up with rows of grain sacks and bolts of silk, workers pushing carts in',
 'Goryeo worker clothes with headbands','pushing a cart piled with grain sacks, a chubby orange cat riding on top of the sacks'),
('08','쌍기 과거제 시작','overhead shot of a Goryeo civil service exam yard, hundreds of candidates in white robes writing at low desks under a giant tree',
 'white exam candidate robes','sitting at low desks among the candidates, the boy nervously chewing his brush while the girl writes confidently'),
('09','공복 칭제건원','row of Goryeo officials in four colors of official robes, purple, crimson, light red and green, lined up in front of a palace hall, the king on a raised throne above',
 'green junior official robes','standing at the end of the row, the boy holding up a purple robe to himself in a mirror and the girl shaking her head'),
('10','성종 최승로 시무 28조','respectful scene of an elderly scholar presenting a very long scroll of reform proposals to a young king in a quiet palace room, the scroll unrolling across the floor',
 'Goryeo scholar robes','carrying the far end of the long scroll, the boy tangled in the unrolling paper'),
('11','2성 6부 중앙 관제','wide drone shot of a grand Goryeo government quarter with two large main halls and six smaller ministry buildings around a stone courtyard, officials walking between them',
 'Goryeo official robes','running between the halls with armfuls of documents, the girl leading with a tiny map'),
('12','12목 지방관 파견','drone shot at dawn of officials on horseback leaving the capital gate and splitting onto twelve roads into green valleys',
 'Goryeo travel robes with straw hats','riding together on one horse waving goodbye, a goose waddling after them'),
('13','중서문하성 중추원 왕명 출납','dramatic over the shoulder view of a royal secretary carrying a sealed king\'s order down a long palace corridor lined with red pillars',
 'Goryeo palace messenger robes','running ahead to open the heavy doors, the boy out of breath'),
('14','삼사 곡식 화폐 회계','busy accounting office with clerks counting grain sacks and copper coins on abacuses, ledgers piled high',
 'Goryeo clerk robes','the girl flicking abacus beads super fast while the boy balances a tower of copper coins that is about to tip'),
('15','도병마사 국방 회의','eye level shot of senior ministers seated at a long table in a candlelit Goryeo hall discussing national defense over a large map without text',
 'Goryeo official robes','pouring tea for the ministers, the boy peeking at the big map on tiptoe'),
('16','식목도감 법과 제도','calm hall where ministers write and stamp law books, stacks of bound volumes reaching the ceiling',
 'Goryeo scribe robes','climbing a little wooden ladder to shelve a heavy law book, a tiny mouse reading a book on the top shelf'),
('17','대간 서경 간쟁 봉박','tense palace hall where an official kneels before the king holding a petition scroll up high, the king listening seriously',
 'Goryeo junior censor robes','kneeling behind the official copying his pose, the boy\'s hat slipping over his eyes'),
('18','5도 양계 향리 실무','small Goryeo county office in a mountain valley with no magistrate, local clerks handling papers and villagers lining up, a frontier fortress on the far northern ridge',
 'Goryeo local clerk robes','helping the clerks hand out papers, the girl writing while the boy carries a basket of persimmons from a villager'),
('19','향 부곡 소 주민','small craft village where workers make paper, ink sticks and celadon pottery, tax collectors carrying away heavy loads',
 'Goryeo craft worker aprons','shaping a celadon bowl at the potter\'s wheel, the boy\'s bowl collapsing while a curious rabbit watches'),
('20','음서 공음전 문벌 귀족','noble Goryeo mansion where a father in official robes hands his official hat to his son, wide inherited rice fields beyond under golden evening light',
 'Goryeo servant robes','holding the cushion for the hat, the boy trying the hat on first and the girl pulling it off'),
]
out=[]
for n,label,sc,c,a in S:
    p=("a wide photorealistic scene of Korean history: "+sc+", the two main characters are cute 3D vinyl chibi figurines standing life-size on the ground in the mid-ground, a red-haired girl and a brown-haired boy, wearing "+c+", "+a+", all other people are realistic humans, historically accurate costumes and architecture, museum-quality cinematic detail, realistic documentary photo style like a museum reconstruction, natural light, no text, no letters"+REF)
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school',body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["03-"+n,label,p])
json.dump(out,open('mj_hs1_s03_duo.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s03.json','w'),ensure_ascii=False)
print(len(out))
