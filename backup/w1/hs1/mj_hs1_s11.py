# 11곡 사상과 문화 (2026-12-14): 역사 인물 가운데, 듀오는 중간 크기 조연(ow 15), 배경 멋있게
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 15 --ar 16:9 --v 7"
S=[
('01','인트로 문화 여행','a grand Korean temple courtyard at sunrise where people gather around a glowing gilt bronze incense vessel on a stone altar, an old printed book and a large folding map of Korea displayed on wooden stands nearby','opening a folding paper map together'),
('02','백제 산수무늬 벽돌 금동대향로','Baekje artisans in a bright workshop polishing a tall gilt bronze incense vessel decorated with mountains, immortals and a phoenix on top, stacks of landscape-pattern clay bricks around them, Buyeo hills outside','holding a soft polishing cloth'),
('03','고구려 강서대묘 사신도','inside a Goguryeo stone tomb chamber lit by oil lamps, painters finishing colorful murals of a blue dragon, a white tiger, a red phoenix and a black turtle with a snake on the four walls','holding a small oil lamp up for the painters'),
('04','무령왕릉 벽돌무덤 남조 영향','Baekje builders constructing the arched brick tomb of King Muryeong with lotus-pattern bricks, a visiting merchant from southern China showing a brick design scroll, green Gongju hills','passing a lotus-pattern brick'),
('05','신라 돌무지덧널무덤 금관','huge round grassy royal tomb mounds of Silla in Gyeongju at dawn, a cutaway view showing a wooden chamber under heaped stones where a shining golden crown with tree-shaped ornaments rests safely','peeking at the golden crown in amazement'),
('06','임신서기석 아스카 문화','two young Silla scholars carving their study vow into a flat river stone with Confucian books beside them, and in the background a wooden ship carrying monks and a Buddha statue sails to the Asuka coast of Japan','reading an open Confucian book'),
('07','원효 일심 아미타','the monk Wonhyo in a simple grey robe joyfully singing and dancing with a gourd among common villagers in a Silla market, farmers and merchants clapping and chanting together','clapping along with the villagers'),
('08','의상 화엄 부석사','the monk Uisang standing calmly in front of the Muryangsujeon hall of Buseoksa temple on a mountain ridge, rows of peaceful monks, layered blue mountains at sunset','bowing politely beside the temple steps'),
('09','선종 승탑 도선 풍수','a late Silla Seon monk meditating in a mountain temple beside an elegant carved stone stupa, a local lord offering rice sacks, and the monk Doseon reading the shape of mountains and rivers with a compass','holding a geomancy compass'),
('10','발해 이불병좌상','a Balhae temple hall with a stone statue of two Buddhas seated side by side, monks in fur-trimmed robes bowing, snowy northern mountains through the open doors','carrying a basket of lotus flowers'),
('11','고려 국자감 향교 최충 구재학당','a Goryeo national academy courtyard where young students study Confucian classics in rows, and an old master scholar Choe Chung teaching in a private school with nine small halls','carrying stacks of books for the students'),
('12','안향 성리학 도입','the Goryeo scholar An Hyang returning home on horseback from Yuan Beijing with boxes of Neo-Confucian books, a portrait scroll of a sage carried by attendants, city gate of Gaegyeong','leading the horse by its reins'),
('13','의천 천태종 지눌 수선사','the monk Uicheon lecturing to two groups of monks joining hands in a Goryeo temple hall, and the monk Jinul meditating with a quiet community at Songgwangsa in green mountains','sitting quietly on meditation cushions'),
('14','삼국사기 김부식 삼국유사 일연','the Goryeo scholar Kim Busik sitting on a chair at a desk writing a history book in a palace library, and the monk Iryeon writing old legends with a mural of the legendary founding king of ancient Korea on the wall of a mountain temple','standing on the floor beside the desk sorting scrolls'),
('15','팔만대장경','Haeinsa temple where Goryeo craftsmen carefully carve thousands of wooden printing blocks of Buddhist scriptures, long wooden storage halls with slatted windows, misty Gayasan mountains','carrying a wooden printing block'),
('16','직지 금속 활자','Goryeo printers at Heungdeoksa temple casting tiny metal type, inking a printing plate and lifting a fresh page of the Jikji book, golden workshop light','holding up a freshly printed page'),
('17','이황 성학십도 이이 성학집요','the scholar Yi Hwang teaching students at Dosan Seowon by a calm river with a folding screen of ten diagrams, and the scholar Yi I presenting a reform book to the king in the palace','holding a folding screen panel'),
('18','세종 훈민정음 측우기 자격루','King Sejong in a palace courtyard with scholars presenting the new Korean alphabet on paper, a bronze rain gauge and a large automatic water clock beside them, a grand Joseon royal palace','reading the new alphabet paper with delight'),
('19','실학 대동여지도 진경산수','the mapmaker Kim Jeong-ho walking over mountain ridges with a measuring cord and a large woodblock map of Korea, Silhak scholars discussing farming and trade below, a painter sketching Inwangsan mountain','helping unroll the big map'),
('20','정리 피날레 한글소설 판소리 탈춤','a lively Joseon village festival at sunset with a pansori singer and drummer, masked dancers, people reading Korean alphabet novels, lanterns and a timeline of ancient tombs, temples and palaces in the distance','waving goodbye beside the masked dancers'),
]
T=", the historical people of this event are the main subject in the center, realistic humans in historically accurate Korean costumes, two cute 3D vinyl chibi figurine helpers of medium size, about one third of the frame height, standing on the ground near the edge of the frame, a red-haired girl and a brown-haired boy in late Joseon hanbok, {a}, life-size scale on the ground, breathtaking cinematic background with rich detail and depth, epic natural scenery and real Korean architecture, golden hour or dramatic light, museum-quality detail, realistic documentary photo style, no text, no letters"
SUB=r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag|spear|sword|army|soldier|military|troop|execut|prison|banner|armor|tomb raid|invad|mongol'
out=[]
for n,l,sc,a in S:
    p="a wide photorealistic scene of Korean history: "+sc+T.format(a=a)+REF
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(SUB,body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["11-"+n,l,p])
json.dump(out,open('mj_hs1_s11.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s11.json','w'),ensure_ascii=False)
print(len(out))
