# 11곡 v2 (12-22): 08곡 톤으로 다시(주인공 없이 사건 위주, sref 약하게, 밝은 조명, 다양한 샷)
# 사실: 백제 산수무늬 벽돌·금동 대향로(신선 세계), 강서대묘 사신도(청룡·백호·주작·현무), 무령왕릉(벽돌무덤, 남조 영향), 신라 돌무지덧널무덤(금관),
# 임신서기석(두 젊은이가 유교 경전 공부 맹세), 아스카 문화, 원효(일심·아미타 신앙, 대중 불교), 의상(화엄, 부석사), 선종 9산·승탑, 도선 풍수지리, 발해 이불병좌상,
# 국자감·향교, 최충 9재 학당, 안향 성리학, 의천 천태종, 지눌 수선사, 삼국사기(김부식 1145)·삼국유사(일연), 팔만대장경, 직지(1377 청주 흥덕사),
# 이황 성학십도·이이 성학집요, 훈민정음·삼강행실도·칠정산·측우기·자격루, 조선왕조실록, 실학, 대동여지도, 진경산수·풍속화, 동학, 한글 소설·판소리·탈춤
import json,re
from mj_hs1_s12v4 import TAIL,REF,BAN
S=[
('01','인트로 문화 여행','aerial drone shot at sunrise flying over a timeline of Korean heritage across mountains: an ancient stone pagoda, a mountain temple with colorful roofs, a royal palace, a Confucian academy and a busy village festival, all glowing in soft morning light'),
('02','백제 산수무늬 벽돌 금동대향로','extreme close-up low angle shot, a magnificent gilt bronze incense holder of Baekje shaped like a lotus and mystical mountains with a phoenix on top, glowing golden in soft museum light, behind it a decorated clay brick showing mountains and clouds'),
('03','고구려 강서대묘 사신도','eye-level wide shot inside an ancient Goguryeo stone tomb chamber, four colorful mural paintings on the walls: a blue dragon, a white tiger, a red phoenix and a black turtle with a snake, lit by a soft lantern held by a researcher'),
('04','무령왕릉 벽돌무덤 남조 영향','low angle shot inside a vaulted brick tomb chamber of Baekje King Muryeong, arched walls made of patterned lotus bricks, gold ornaments and a crown decoration glowing on a stone platform, archaeologists in 1971 brushing dust with soft brushes'),
('05','신라 돌무지덧널무덤 금관','high angle cross section view of a giant round Silla burial mound in Gyeongju, showing a wooden chamber covered by a thick pile of river stones and earth, a shining golden crown with tree-shaped ornaments resting safely inside, green grass mound on top'),
('06','임신서기석 아스카 문화','split screen in two halves: left half two young Silla men in noble youth robes carving a vow into a small stone tablet under a tree, right half Korean craftsmen teaching Japanese workers to build a wooden pagoda and a temple in ancient Asuka Japan'),
('07','원효 일심 아미타','eye-level shot, the monk Wonhyo in a grey robe with a gourd, dancing and singing joyfully in a village market among common people, farmers, merchants and elders smiling and joining hands, simple chant of faith for everyone'),
('08','의상 화엄 부석사','aerial drone shot of Buseoksa temple on a mountain slope in autumn, the old wooden Muryangsujeon hall with gentle curved roof, the monk Uisang in a grey robe standing on a big floating rock, endless blue mountain ridges in the background'),
('09','선종 승탑 도선 풍수','side view shot on a quiet mountain temple ground, a carved octagonal stone stupa of a Zen master, a local lord in a fur coat offering support to monks meditating, and the monk Doseon pointing at the mountains and rivers with a compass and map'),
('10','발해 이불병좌상','extreme close-up eye-level shot, a Balhae stone Buddha sculpture with two seated Buddhas side by side under a shared halo, soft side light showing carved details, a snowy northern temple courtyard blurred behind'),
('11','고려 국자감 향교 최충 구재학당','high angle shot of a Goryeo national academy courtyard in Kaesong, rows of students in white robes reading books at low desks, and a famous old scholar teaching a crowd of young students in a private academy with nine rooms nearby'),
('12','안향 성리학 도입','low angle shot, the Goryeo scholar An Hyang in a blue official robe returning from Yuan China on horseback, carrying precious Neo-Confucian books and a portrait of Zhu Xi, welcomed by young scholars bowing at the city gate'),
('13','의천 천태종 지눌 수선사','split screen in two halves: left half the royal monk Uicheon in a red robe joining hands of two groups of monks to unite them, right half the monk Jinul meditating with fellow monks in a mountain temple called Suseonsa, calm and focused'),
('14','삼국사기 김부식 삼국유사 일연','split screen in two halves: left half the Goryeo official Kim Bu-sik in a formal robe writing a thick history book at a palace desk, right half the old monk Iryeon in a grey robe writing a book of old legends in a mountain temple, a mythical bear and tiger faintly drawn in the clouds above him'),
('15','팔만대장경','low angle shot inside the Janggyeong Panjeon storage hall of Haeinsa temple, endless tall wooden shelves filled with thousands of carved woodblocks of the Tripitaka Koreana, sunlight streaming through the lattice windows, a monk carefully carrying one block'),
('16','직지 금속 활자','extreme close-up shot in a Goryeo temple workshop in Cheongju in 1377, monks setting small metal movable type letters into a frame and pressing paper onto it, a printed book with old characters lying beside, shiny metal type pieces in a tray'),
('17','이황 성학십도 이이 성학집요','split screen in two halves: left half the scholar Yi Hwang in white robe presenting ten beautiful diagram scrolls to the young king, right half the scholar Yi I in a blue robe explaining a book of practical reforms to the king, both in a palace hall'),
('18','세종 훈민정음 측우기 자격루','high angle shot in the palace courtyard, King Sejong in a red royal robe surrounded by scholars holding a new book of the Korean alphabet, a bronze rain gauge on a stone stand and a large automatic water clock with bronze jars and wooden figures in the background'),
('19','실학 대동여지도 진경산수','wide shot, a late Joseon scholar studying a huge detailed folding map of the whole Korean peninsula spread on the floor, a painter beside him painting the real Inwangsan mountain after rain, and a genre painter sketching villagers wrestling and dancing'),
('20','정리 피날레 한글소설 판소리 탈춤','eye-level shot at a lively late Joseon village festival at sunset, masked dancers performing a mask dance, a pansori singer with a fan and a drummer, villagers reading a Korean novel aloud and laughing, colorful lanterns and smiling faces'),
]
out=[]
for n,l,p in S:
    body='a wide cinematic scene of Korean history: '+p+TAIL
    m=re.search(BAN,body,re.I)
    assert not m,(n,m.group(0))
    out.append(['11-'+n,l,body+REF])
json.dump(out,open('mj_hs1_s11v2.json','w'),ensure_ascii=False,indent=1);print(len(out),max(len(x[2]) for x in out))
