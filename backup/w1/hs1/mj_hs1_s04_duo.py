# 04곡 (2026-12-13): 가사 순서대로 20장, 드론샷 섞기, 가끔 귀여운 동물, 모든 장면에 듀오
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 25 --ar 16:9 --v 7"
S=[
('01','인트로 교정도감 정방','high drone shot at golden dusk over the Goryeo capital Gaegyeong, palace terraces on Songaksan mountain and three busy government offices glowing with lanterns',
 'Goryeo travel robes','standing on a grassy ridge in the foreground looking down at the capital, a fluffy baby owl sitting on the boy\'s head'),
('02','문벌 귀족 왕실과 혼인','grand Goryeo noble mansion beside the palace where a powerful family holds a lavish feast, the young king seated at the head looking uneasy',
 'Goryeo servant robes','carrying trays of rice cakes, the boy sneaking a peek at the nervous young king'),
('03','이자겸의 난 1126','palace courtyard at night in turmoil, lanterns swinging, court ladies and officials hurrying away, a proud old noble glaring from the palace stairs',
 'Goryeo palace attendant robes','hiding behind a big stone lantern, both peeking out with wide eyes'),
('04','묘청 서경 천도','split screen composition, left monks and officials admiring a new palace in Pyongyang by the Daedong river, right Gaegyeong officials led by an elderly scholar frowning in their palace',
 'Goryeo travel robes','one on each side of the split, the girl cheering on the Pyongyang side and the boy frowning with the Gaegyeong officials'),
('05','무신 정변 1170','tense banquet hall where officials in elegant civil robes laugh at stern officers in armor standing aside by the wall',
 'Goryeo servant robes','holding a wine jar between the two groups, the boy sweating nervously'),
('06','정중부 중방','candlelit council room where stern officers in armor sit around a low table making decisions',
 'Goryeo young officer outfits with leather vests','standing at the door taking notes, the boy trying to look serious with a fake drawn-on frown'),
('07','최충헌 교정도감','imposing mansion gate with a government office inside, clerks running with documents, guards in armor at the gate',
 'Goryeo clerk robes','running in with armfuls of documents, papers flying behind the boy'),
('08','최우 정방 인사','private study in a grand house where a strongman reviews a long list of appointments, nervous officials waiting outside the paper door',
 'Goryeo secretary robes','grinding ink for the strongman, the boy peeking at the list on tiptoe'),
('09','도방 삼별초','low angle shot of rows of elite guards in leather armor training with long wooden poles in a mansion courtyard at sunrise',
 'tiny guard outfits with headbands','copying the guards\' training moves with short sticks, the boy losing balance'),
('10','망이 망소이 명학소','small village of Myeonghak-so near Gongju, villagers gathering together with farm tools, defiant hopeful faces',
 'Goryeo village clothes','standing with the villagers, a fluffy puppy barking bravely beside them'),
('11','김사미 효심 남쪽','drone shot of green southern mountain valleys in Gyeongsang with a long line of farmers walking along a mountain path carrying farm tools',
 'Goryeo farmer clothes with straw hats','walking at the end of the line, a baby goat following the girl'),
('12','만적 왕후장상','early morning on a hill behind Gaegyeong, a crowd of servants gathering around a determined young servant leader, sharing a dream of equality',
 'Goryeo servant clothes','sitting in the front row listening, both raising a fist with shining eyes'),
('13','원 간섭기 부마국','colorful royal wedding in a Goryeo palace where a Goryeo crown prince marries a Mongol princess, Mongol guests in fur hats and Goryeo officials side by side',
 'Goryeo festival silk robes','holding the long wedding train, the boy wearing a borrowed Mongol fur hat that is far too big'),
('14','정동행성 다루가치','Goryeo government hall with Mongol-style officials in Yuan hats and robes giving orders, Goryeo officials bowing',
 'Goryeo clerk robes','carrying a heavy tray of documents, the boy bowing so low his hat falls off'),
('15','몽골풍 고려양','colorful market where Mongol-style headdresses and dumplings are sold on one side and Goryeo-style clothes are admired by Yuan ladies on the other',
 'half Mongol half Goryeo mixed outfits','the girl trying on a Mongol headdress while the boy eats a big dumpling, a baby pony nibbling his sleeve'),
('16','권문세족 대농장','drone shot of an enormous estate where mountains and rivers serve as its borders, rows of tenant farmers in golden rice fields',
 'Goryeo farmer clothes with straw hats','standing on a narrow field path, a family of ducklings crossing in front of them'),
('17','공민왕 반원 개혁','king taking off Mongol-style clothes and putting on Goryeo royal robes in a bright palace hall, officials cheering',
 'Goryeo court robes','helping hold the royal robe, the boy tossing a Mongol hat over his shoulder'),
('18','신돈 전민변정도감','government office where a monk official returns land documents and freedom papers to happy farmers and servants',
 'Goryeo clerk robes','handing out land papers, the girl hugging a grandma while the boy gets a pat on the head'),
('19','신진 사대부 성리학','calm Seonggyungwan hall in Gaegyeong with young scholars reading Neo-Confucian books in neat rows',
 'Goryeo scholar robes','studying at small desks, the boy secretly balancing a brush on his nose'),
('20','위화도 회군 1388','drone shot of Wihwado island in the Yalu River where a long column of men in old armor turns back south across a pontoon bridge in the rain',
 'Goryeo rain capes and straw hats','standing on the riverbank under a big lotus leaf umbrella, pointing south'),
]
out=[]
for n,label,sc,c,a in S:
    p=("a wide photorealistic scene of Korean history: "+sc+", the two main characters are cute 3D vinyl chibi figurines standing life-size on the ground in the mid-ground, a red-haired girl and a brown-haired boy, wearing "+c+", "+a+", all other people are realistic humans, historically accurate costumes and architecture, museum-quality cinematic detail, realistic documentary photo style like a museum reconstruction, natural light, no text, no letters"+REF)
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt',body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["04-"+n,label,p])
json.dump(out,open('mj_hs1_s04_duo.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s04.json','w'),ensure_ascii=False)
print(len(out))
