# 02곡 장면: 부여~가야(초기 철기~6세기). 주인공 없음, 오른쪽 1/3은 자료 카드 자리.
# 옷 근거: 삼국지 동이전(부여 흰 베옷 큰 소매 도포와 바지·가죽신, 가는 모피와 금은 장식 / 삼한 상투·구슬·베옷 / 옥저·동예 옷은 고구려와 비슷), 고구려 무용총 벽화(엉덩이 길이 저고리·검은 깃과 도련·허리띠·통바지·조우관)
import json
T=", ancient Korean people with black hair and East Asian faces, calm empty background on the right side of the frame, bright natural sunlight, vivid clear colors, sharp rich detail, museum accurate historical reconstruction --ar 16:9 --style raw --v 7"
BUY="wearing plain white coarse woven knee length coats with wide sleeves, loose white trousers and leather boots, hair tied in a simple topknot"
GOG="wearing hip length wrapped jackets with black trimmed collars and hems tied by a cloth belt, loose baggy trousers gathered at the ankles, like Goguryeo tomb murals"
SAM="wearing simple coarse undyed hemp wrapped tunics and trousers with rope belts, bare topknots, glass and jade bead necklaces"
S=[
("01","새 나라의 시작, 만주 쑹화강 벌판의 부여","sweeping aerial drone shot at golden sunrise over a vast flat Manchurian river plain, a winding wide river, hundreds of horses galloping across green grass, on a low hill a round earthen walled fort with wooden log palisade and thatched wooden houses inside"),
("02","마가·우가·저가·구가와 사출도","heroic wide shot of four noble chieftains of ancient Buyeo standing side by side on a grassy hill, fur trimmed white coats and tall felt hats with small gold ornaments, the first beside a horse, the second beside a brown ox, the third beside black pigs, the fourth beside big hunting dogs, behind them four dirt roads spreading out to four distant villages"),
("03","십이월 제천 행사 영고","night winter festival in a snowy field, a huge bonfire with flying sparks, joyful people "+BUY+" dancing in a big ring and beating large round leather drums, breath in cold air, starry sky"),
("04","순장","solemn royal funeral seen from a high angle, a large wooden coffin being lowered into a deep square earth tomb lined with logs, rows of quiet attendants in white mourning clothes kneeling with bowed heads beside the tomb, jade and bronze treasures on a wooden tray, soft light"),
("05","훔치면 열두 배, 1책 12법","slightly funny courtroom scene outdoors, an embarrassed man in plain white hemp clothes scratching his head while leading a long line of twelve brown cows on ropes to a surprised farmer who lost one cow, a village chief pointing at the line, earthen village street with thatched wooden houses"),
("06","흉년이 들면 왕에게 책임","dramatic low angle shot in a dry cracked field with withered millet, angry chieftains in fur trimmed white coats pointing at a worried king with a small gold ornament on his tall hat who lowers his head, dusty hot sky"),
("07","주몽, 졸본에 고구려를 세우다","epic wide shot, a young heroic horseman archer leading a small band of riders across a shallow sparkling river, "+GOG+", behind them a huge flat topped mountain with sheer vertical rock cliffs, the first mountain fortress of Goguryeo, morning light"),
("08","5부 연맹, 제가 회의","interior of a large wooden hall with thick red brown pillars, five clan leaders seated in a circle on floor mats in serious discussion, "+GOG+", black caps with two upright bird feathers, one of them raising his hand to speak, sunbeams through lattice window"),
("09","서옥제","evening courtyard of an ancient Goguryeo timber house, a young adult bridegroom kneeling and bowing politely at the gate in front of his smiling father in law and mother in law, holding a cloth bundle, a tiny newly built wooden cottage standing behind the big main house, warm lamp light, "+GOG),
("10","시월 제천 행사 동맹","autumn harvest festival in front of a huge natural cave arch on a mountain, a row of dancers with very long swinging sleeves and polka dot jackets like the Goguryeo dancers mural, musicians, colorful autumn leaves, crowd cheering, "+GOG),
("11","정복과 부경 창고","ancient Goguryeo village, a small log cabin style storehouse raised high on four wooden posts with a ladder, men carrying sacks of grain up the ladder, armored horsemen returning with loaded carts behind, "+GOG),
("12","옥저, 소금과 해산물 공납","east coast beach with blue sea and white waves, a long line of tired people carrying straw bundles of salt and dried fish on wooden back frames up a mountain path, a mounted official with two feathers in his cap waiting, "+GOG),
("13","옥저 가족 공동 무덤","quiet hillside by the sea, a very long wooden burial chamber made of big logs with a small door at one end, a family in plain white clothes placing a clay jar of rice hanging beside the door and bowing together, soft morning light"),
("14","동예의 책화","ancient mountain village border at a small stream marked by a stone pile and wooden posts, an apologetic trespassing hunter handing over the rope of an ox and a horse to stern villagers with folded arms, green mountains, "+GOG),
("15","단궁·과하마·반어피","close side view, a smiling archer with a short birch wood bow riding a very small pony that passes easily under the low branches of an apple tree, spotted sealskin hanging on a wooden rack beside, seaside village behind, "+GOG),
("16","삼한의 신지·읍차와 벼농사","high angle view of wide green flooded rice paddies and a large old earthen reservoir dam with calm water, dozens of farmers planting rice in rows, two chieftains with long bead necklaces watching from the dam, "+SAM),
("17","천군과 소도","mysterious low angle shot, a tall wooden pole with carved wooden birds on top and bronze bells and a drum hanging from it, a priest in a long white robe raising a bronze eight pointed rattle, a man who ran away hiding safely behind him, two chieftains with spears standing helplessly outside a straw rope boundary, giant sacred tree, "+SAM),
("18","오월·시월 계절제","dozens of people holding hands and dancing in a long line stamping the earth together, singing around a big wooden pole in a harvested rice field, baskets of rice and jars of drink, golden autumn afternoon, "+SAM),
("19","변한의 덩이쇠 수출","busy ancient southern Korean harbor, workers loading flat dumbbell shaped iron ingots tied in bundles of ten onto big wooden plank boats with oars, glowing iron furnace with smoke at the left, foreign merchants inspecting an iron ingot, blue sea and islands, "+SAM),
("20","김수로왕의 금관가야","majestic scene at an ancient Gimhae seaside palace terrace, a dignified king with a thin gilt bronze crown and a wide sleeved wrapped jacket and trousers, beside him Gaya cavalry in riveted iron plate cuirasses and iron helmets on armored horses, big trading boats in the harbor below"),
("21","광개토 대왕의 남쪽 원정","dust storm on a southern plain, a great wave of Goguryeo heavy cavalry with iron scale armor on both riders and horses and long lances charging in from the left, Gaya soldiers in riveted iron plate cuirasses retreating to a hill fort, dramatic side light"),
("22","고령 대가야가 뒤를 이어","aerial drone shot of a green mountain ridge lined with many huge round grassy burial mounds in a row, below it a valley town with thatched and wooden houses and an iron workshop, a king in a gold crown with a lotus bud shaped top standing on the ridge with his officials, sunrise"),
("23","신라의 병합","solemn ceremony, the last king of Geumgwan Gaya with his queen and three grown sons bowing and offering a wooden chest of treasures to a Silla king in a tall gold crown with tree shaped branches seated on a wooden throne, officials in plain wrapped jackets in rows"),
("24","우륵의 가야금","a calm old musician in a simple white wrapped robe sitting on a flat rock by a river cliff, playing a long twelve string wooden zither laid across his knees, pine tree, three young students listening, golden river light"),
]
BAN=['war ','blood','kill','dead','corpse','slave','sword','attack','battle','weapon','burn']
P={k:'cinematic film still, '+p+T for k,_,p in S}
if __name__=='__main__':
    for k,p in P.items():
        b=[w for w in BAN if w in p.lower()]
        if b: print(k,b)
    json.dump(P,open('mj_02.json','w'),indent=1);print(len(P),max(map(len,P.values())))
