# 03곡 장면: 고구려와 백제. 주인공 없음, 오른쪽 1/3은 자료 카드 자리. 형님 메모(12-26): 기념사진처럼 서 있지 말고 가사 내용을 행동으로, 왕은 잘생긴 얼굴을 가까이.
# 옷 근거: 고구려 고분벽화(무용총 점무늬 저고리·검은 깃, 새깃 관모, 쌍영총·삼실총 찰갑 말탄 무사), 당서의 고구려 왕 흰 비단관·백제 왕 자주색 큰 소매 옷과 검은 비단관의 금꽃 장식·6품 위 은꽃 장식, 무령왕릉 금제 관식
import json
T=", ancient Korean people with black hair and East Asian faces, calm empty background on the right side of the frame, bright sunlight, vivid clear colors, sharp rich detail, museum accurate 5th century Three Kingdoms of Korea reconstruction --ar 16:9 --style raw --v 7 --no text, letters"
GO="wearing a short belted coat with bold polka dots and a thick black border on collar cuffs and hem, loose trousers, costume of the 5th century Goguryeo Muyongchong tomb mural"
GK="wearing a white silk crown cap with thin gold trim and a short belted red coat with a thick black border on collar and cuffs, gold plated leather belt"
GR="Goguryeo horsemen in small iron plate lamellar armor and round iron helmets with a feather on top, horses also in lamellar armor, like Goguryeo tomb murals"
BK="wearing a wide sleeved deep purple silk coat, blue silk trousers, white leather belt and a small black silk cap with two flame shaped gold flower ornaments standing at the sides"
# 12-26: 예전 문구는 조선 관복·갓처럼 나와 바꿈(양직공도 백제 사신: 무릎 길이 저고리, 넓은 바지, 작은 관)
BO="wearing short knee length wrap jackets in purple, red or blue with a broad dark contrasting border on collar cuffs and hem, wide baggy trousers gathered at the ankles, black boots, tiny soft round black caps with one silver leaf flower, like the Baekje envoy in the 6th century Liang dynasty portrait scroll"
PE="wearing simple undyed hemp wrapped jackets, loose trousers and rope belts, small topknots, bare heads"
S=[
('01','왕위 계승, 중앙 집권 국가',f"close up of an ancient Goguryeo coronation, a proud old king placing a white silk crown cap on the head of his strikingly handsome son in his twenties who kneels with shining eyes, {GO}, plain wooden hall, sunbeams"),
('02','태조왕의 옥저 정복',f"sweeping drone shot of hundreds of galloping {GR}, pouring down a green mountain pass to a blue east coast bay with a small thatched fishing village, dust and sea spray"),
('03','고국천왕의 진대법',f"warm spring scene at a raised log granary, a kind minister pouring golden grain from a wooden measure into the open sack of a grateful young mother, men passing heavy grain sacks down a ladder hand to hand, long line of smiling poor farmers, the minister {GO}, farmers {PE}"),
('04','미천왕, 낙랑군을 몰아냄',f"dynamic low angle shot, {GR} bursting through the broken wooden gate of an earthen walled town, foreign clerks running away with bundles of bamboo scrolls dropping on the road, dust in the sunlight"),
('05','고국원왕과 평양성',f"dramatic scene on top of a stone fortress wall above a wide river, a brave bearded Goguryeo king pointing forward and shouting to his men in heavy rain, storm wind, {GK}, soldiers with wooden shields running along the wall behind him"),
('06','소수림왕, 불교와 태학',f"close up inside a bright wooden hall, a traveling monk in a brown patched robe handing a small shining gilt bronze Buddha statue to a handsome young king who receives it with both hands, {GK}, incense smoke in sunbeams"),
('07','태학에서 공부하는 학생',f"lively ancient school in a wooden pavilion, a dozen good looking young men sitting on floor mats at low tables, reading bamboo scrolls aloud, one dozing off and being nudged by his friend, a white bearded teacher walking between them, all {GO}"),
('08','광개토 대왕, 영락',f"heroic low angle medium close up, a strikingly handsome king in his twenties with sharp eyes riding a black armored horse at full gallop and raising one arm to lead his army, golden lamellar armor, red cape flying, {GR} behind him, vast Manchurian plain, golden sunlight"),
('09','신라를 도와 왜를 물리침',f"wide action shot at a southern beach, {GR} charging along the shore in splashing water, small wooden boats with frightened sailors hurriedly rowing away to the open sea, Silla villagers cheering from the pine hill"),
('10','호우명 그릇',f"close up in a glowing bronze workshop, an expert old craftsman polishing a round lidded bronze bowl with cloth, his young apprentice holding a lamp close and smiling in wonder, sparks and warm light, {PE}"),
('11','장수왕의 평양 천도',f"grand moving scene, a long parade of ox carts loaded with chests, families, horses and people crossing a wooden bridge over a wide blue river toward a new white walled palace city with red pillars at the foot of a mountain, high drone angle, people {GO}"),
('12','장수왕의 한성 함락',f"tense dawn scene, a great wave of {GR} riding with torches toward a long high earthen wall fortress beside the wide Han river, Baekje people hurrying onto rafts at the riverside, orange sky and mist"),
('13','충주 고구려비',f"dynamic teamwork scene on a green river hill, a dozen strong men pulling ropes and pushing with logs to raise a tall rough stone pillar into the ground, a stonecutter with a hammer and chisel shouting directions, {PE}, wide river valley behind"),
('14','온조, 한강에 백제를 세움',f"hopeful sunrise scene, a handsome young leader jumping off a log raft onto the green bank of the wide Han river and pointing at the land, families unloading bundles and men already hammering wooden posts, white cranes flying, {PE}"),
('15','고이왕의 6좌평과 공복',f"bright palace courtyard seen from a high angle, six ministers in purple hurrying up the steps with scrolls to a waiting king, rows of men in red and blue bowing as they pass, {BO}, the king {BK}"),
('16','근초고왕의 전성기',f"heroic medium close up, a strikingly handsome confident Baekje king in his thirties leaning over a wooden table map with small wooden ships and horses, sweeping his arm across it as young generals nod with excitement, {BK}, sunbeams through the wooden hall"),
('17','왜에 보낸 칠지도',f"close up of two hands presenting a long ceremonial iron treasure with six small side branches like a tree and gold inlay, lying on red silk, a Baekje envoy with a proud smile and an amazed island king leaning in, wooden ship and blue sea behind, envoy {BO}"),
('18','침류왕, 불교 수용',f"joyful arrival at a harbor, a foreign monk with a warm smile stepping off a big wooden ship carrying sutra scrolls, a young Baekje king walking quickly to meet him and taking his hand, lotus flowers thrown by the crowd, king {BK}"),
('19','나제 동맹',f"close up of a firm hand clasp between two handsome young envoys leaning toward each other on a mountain fortress, one in a purple coat of Baekje with a black silk cap, one in a yellow brown coat of Silla with a pointed birch bark cap, cheering soldiers of both sides behind, wind and flags without marks"),
('20','웅진 천도',f"emotional wide shot in autumn rain, a young Baekje king on a horse leading tired people and ox carts up to a mountain fortress on a cliff above a bending river, an old man helped by a soldier, people {PE}, king {BK}"),
('21','무령왕, 22담로와 남조 교류',f"medium close up, a strikingly handsome warm king with a gentle smile putting his hand on the shoulder of a young prince who is leaving on a mission, more princes mounting horses and boarding a ship at the harbor behind, {BK}"),
('22','성왕의 사비 천도',f"dynamic scene on a hill above a wide river plain, a handsome energetic king spreading a big plan drawing in the wind and pointing at the new city being built below with straight roads, a wooden pagoda in scaffolding and hundreds of workers, {BK}"),
('23','관산성에서 전사',f"sad moonlit mountain road, a lone Baekje king riding fast with only a few horsemen through a dark narrow valley, worried face looking back, cold blue fog, his purple coat flying, {BK}, silhouettes on the ridge above"),
('24','귀족 회의, 정사암',f"men around a huge flat rock on a river cliff in a heated discussion, one placing a sealed wooden box on top of the rock, others leaning in and raising hands, river wind, {BO}"),
('25','금동 대향로',f"close up of an artisan carefully setting a small phoenix on top of a gleaming gilt bronze incense burner shaped like a mountain with tiny animals on a lotus and dragon base, fragrant smoke rising from it, amazed young monk watching, warm light, {PE}"),
('26','삼국 문화, 아스카로',f"lively building site of a wooden five story pagoda on a green plain, Baekje craftsmen teaching young local carpenters how to fit wooden brackets, a painter showing a colorful Buddhist painting to excited students, cherry blossoms, {PE}"),
]
BAN=['war ','blood','kill','dead','corpse','slave','sword','attack','battle','weapon','burn','invad','conquer']
P={k:'cinematic film still, '+p+T for k,_,p in S}
if __name__=='__main__':
    for k,p in P.items():
        b=[w for w in BAN if w in p.lower().replace('incense burner','')]
        if b: print(k,b)
    json.dump(P,open('mj_03.json','w'),indent=1);print(len(P),max(map(len,P.values())))
