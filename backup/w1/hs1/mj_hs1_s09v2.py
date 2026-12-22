# 09곡 v2 (12-22): 12·13곡과 같은 기준으로 다시(주인공 없이 사건 위주, 08곡 톤 sref 약하게, 밝은 조명, 다양한 샷)
# 사실: 민정 문서(서원경 부근 4개 촌, 사람·소·말·뽕나무·잣나무 수, 3년마다 촌주 작성), 신문왕 관료전(687)·녹읍 폐지(689), 전시과(전지+시지, 수조권),
# 벽란도(예성강, 아라비아 상인), 건원중보(996 철전)·은병(우리 땅 모양 은병), 과전법(1391 경기), 직전법(세조), 관수관급제(성종), 세종 공법(전분 6등·연분 9등),
# 방납(대신 내 주고 비싸게 받음), 대동법(1608, 공납을 쌀·옷감·동전으로, 공인 등장), 영정법(1635), 균역법(1750, 군포 2필→1필), 모내기법·이모작, 상품 작물(인삼·담배·면화),
# 송상·경강상인·만상·내상, 도고(독점), 신해통공(1791 금난전권 폐지), 상평통보, 장시·보부상, 덕대(광산 경영)
import json,re
from mj_hs1_s12v4 import TAIL,REF,BAN
S=[
('01','인트로 세금 정리','aerial drone shot from high above, golden terraced rice fields and a large Joseon village in autumn harvest, long lines of farmers carrying sacks of rice, rolls of white cloth and baskets of local goods on their backs along a road to a government storehouse with a tiled roof, layered misty mountains, bright morning sun'),
('02','조세 공물 역','split screen divided into three vertical panels: left panel farmers pouring rice into a big wooden measuring box at a tax office, middle panel villagers bringing baskets of dried fish, ginseng and handmade paper as local goods, right panel strong young men carrying stones to build a stone wall for the state'),
('03','민정 문서 촌주','high angle shot over a desk, a Silla village chief in a simple robe sitting on a straw mat under a tree writing on a long paper scroll with a brush, in front of him villagers lining up with cows, horses and mulberry tree saplings to be counted, a small village of thatched houses behind'),
('04','관료전 녹읍 폐지','low angle shot, King Sinmun of Silla in a golden crown and red royal robe standing on palace steps, ordering officials to take back a big village land map from greedy aristocrats in fine robes who look shocked, while new officials happily receive small plots of farmland deeds, Gyeongju palace and pagoda behind'),
('05','전시과 전지 시지','wide shot split in two halves: on the left a green rice paddy field labeled by wooden stakes, on the right a forest where workers gather dry branches and timber, in the middle a Goryeo official in a blue robe receiving sacks of grain and bundles of timber from farmers, the land itself stays with the farmers'),
('06','벽란도 아라비아 상인','eye-level shot on a busy wooden river port of Byeokrando on the Yeseong river in Goryeo, Arab merchants in turbans and long robes trading glass bottles, spices and ivory with Goryeo merchants who offer celadon pottery, silk and ginseng, big sailing ships with square sails in the harbor'),
('07','건원중보 은병','extreme close-up shot on a Goryeo market counter, a round iron coin with a square hole and a shiny silver vase shaped like the Korean peninsula placed side by side, behind them puzzled merchants still trading with rice and cloth instead of money, a bustling Kaesong market'),
('08','과전법 직전법','over-the-shoulder shot, early Joseon officials in black hats measuring rice fields near the capital with long ropes and wooden stakes, a high official handing a land document only to an official in uniform, while a retired old official with a white beard frowns holding nothing'),
('09','세종 공법','side view shot, King Sejong of Joseon in a red royal robe walking along a rice field with officials, one official checking the soil richness and another judging the harvest size by looking at the rice ears, farmers bowing and smiling, clear autumn sky'),
('10','방납 폐단','eye-level close shot, a sly middleman merchant in fancy clothes blocking a tax office door and refusing a farmer basket of dried persimmons, then selling his own basket to the crying farmer for a big pile of coins, in the background exhausted farmer families leaving the village with bundles on their backs'),
('11','영정법 대동법','high angle shot over a royal storehouse courtyard of the Seonhyecheong office, farmers happily pouring sacks of rice and rolls of cotton cloth into storage instead of many different local goods, a clerk writing records, licensed merchants carrying the goods out on carts to buy what the palace needs'),
('12','균역법 공인','low angle shot, King Yeongjo of Joseon in a red royal robe at the palace gate holding up one roll of white cotton cloth while an official cuts a second roll away, crowds of common men cheering with raised hands, and a licensed merchant with a ledger bowing'),
('13','모내기법 이모작','low drone shot gliding over flooded rice paddies in late spring, rows of farmers in straw hats bending and transplanting green rice seedlings in perfect lines, on the next terrace golden barley being harvested, workers singing, mountains and blue sky reflected in the water'),
('14','광작 상품 작물','wide shot, one rich farmer proudly standing in a huge farm, his fields growing ginseng under shade roofs, broad tobacco leaves and white cotton bolls, hired workers busy harvesting, merchants arriving with carts and money pouches'),
('15','송상 경강상인 만상 내상','split screen into four panels: a Kaesong merchant counting ginseng, river merchants on boats loaded with rice on the Han River, a merchant caravan crossing the northern border river to trade with Qing, a merchant at Busan port trading with Japanese merchants'),
('16','도고 독점','eye-level shot in a Joseon market, a fat greedy wholesale merchant sitting on top of a giant pile of rice and goods with a satisfied grin, holding a big padlock key to his storehouse, while small merchants and customers stand in front with empty baskets complaining about high prices'),
('17','신해통공 상평통보','high angle shot over the Jongno market street of Hanyang, King Jeongjo of Joseon in a red royal robe watching from a pavilion as small private street merchants freely set up stalls everywhere, people paying with round bronze coins with a square hole, the busy happy street full of goods'),
('18','장시 보부상','tracking side shot, traveling peddlers in round straw hats with cotton balls on the brim carrying wooden A-frame racks and cloth bundles on their backs, walking in a line along a country road to a lively five-day village market in a valley, villagers greeting them'),
('19','광산 덕대','low angle shot at the entrance of a mountain mine, a mine manager in a short coat and black hat holding a ledger and paying wages to a group of hired miners with lanterns and pickaxes, carts of shining ore coming out of the tunnel, a merchant investor watching'),
('20','정리 피날레','aerial drone shot at golden sunset over a prosperous late Joseon market town on a river, busy market streets, boats loaded with rice, farmers in green rice fields, peddlers on the roads, round bronze coins glittering in a merchant hand in the foreground, hopeful bright atmosphere'),
]
out=[]
for n,l,p in S:
    body='a wide cinematic scene of Korean history: '+p+TAIL
    m=re.search(BAN,body,re.I)
    assert not m,(n,m.group(0))
    out.append(['09-'+n,l,body+REF])
json.dump(out,open('mj_hs1_s09v2.json','w'),ensure_ascii=False,indent=1);print(len(out),max(len(x[2]) for x in out))
