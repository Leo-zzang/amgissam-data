# 형님 말씀(12-29 00:55 "중국식 의상과 머리묶음이 너무 많아 조선전통의상으로")에 맞춰 11·12·13·15·18·19곡에서 머리 묶음·긴 머리가 드러난 장면 다시 그리기.
# 이름: 곡_장면. 10/scenes_10q.py, 13/scenes_13r.py에서 잘 나온 조선풍 문장을 쓴다.
import json
OFF='officials wear plain round collar robes in red, blue and green with a black leather belt and a black winged gauze official hat that hides all of their hair'
FOLK='common men wear white hemp jackets and white trousers tied at the ankle and a white cloth headband that covers all of their hair'
GAT='gentlemen wear white long coats and black wide brim horsehair hats that hide all of their hair'
WOM='women wear short jackets and long full skirts with neat parted hair in a low knot'
KING='a handsome Joseon king in a crimson dragon robe and a black winged king hat'
B='plain Korean wooden hall with white plaster walls, white paper doors, a polished wooden floor and a grey tiled roof'
V='Korean village with thatched roof houses'
T=lambda p,*w,l='bright sunlight':'cinematic film still, wide shot, full scene, '+p+', everyone busy in the middle of the action and nobody looks at the camera, '+', '.join(w)+', tidy Korean faces, '+l+', vivid clear colors, sharp rich detail, museum accurate Joseon dynasty costume reconstruction, traditional Korea --ar 16:9 --style raw --v 7 --no text, letters, Chinese hanfu, wuxia, loose long hair, ponytail, hair bun, bare head, lattice window, paper lantern, short hair, modern haircut'
P={
# 11 조선의 건국
'11_08':T('a handsome strong Joseon king in his thirties in a crimson dragon robe and a black winged king hat rides a brown horse out of a palace gate and points ahead, rows of officials on both sides bow, heroic low angle',OFF),
'11_14':T('soldiers pile round iron helmets and grey armor into a big heap in a palace yard, a worried noble in a purple robe and a black hat holds his head with both hands, an official with a list counts the pile, side view',OFF),
'11_17':T('a poor farmer hits a big red drum that hangs in a wooden frame under a tiled roof pavilion in front of a palace gate, guards in blue coats and black hats run to listen, townspeople watch, side view',FOLK),
'11_26':T('an official in a blue robe and a black wide brim hat stands in a green rice field and writes in a small book with a brush, an old farmer beside him shows him a rice plant and explains with his hand, other farmers listen, side view',FOLK),
'11_27':T('in the yard of a thatched house a grown son in a white coat and a black wide brim hat kneels and feeds his smiling white haired old mother with a spoon, neighbors watch and nod, an open picture book lies beside them, side view',WOM),
'11_31':T('a line of officials at a long table in a government yard, a clerk hands a folded land paper to a working official in a blue robe, an old retired official with a white beard walks away with empty hands, side view',OFF),
'11_35':T('an official in a blue robe steps between a greedy landlord in a purple coat who grabs a rice sack and a farmer who holds the sack tight, he raises his open palm to stop the landlord, side view, comic',GAT,FOLK,V),
'11_38':T('an old Korean admiral with a white beard in grey iron scale armor and a round iron helmet stands on the front deck of a wooden Korean flat deck ship and points to a green island ahead, many wooden Korean ships with square sails follow, high angle side view','sailors wear blue coats and black felt hats'),
# 12 통치 제도
'12_23':T('an old Korean teacher with a white beard in a white coat and a black horsehair hat points with a stick at an open book on a low desk and laughs, twenty young adult students in light blue coats and black cloth caps sit on the wooden floor of a tiled roof school hall and read aloud, side view',B),
'12_33':T('young Korean scholars in white coats and black wide brim hats jump with joy in front of a wall with a long paper list, one of them holds up a white folded certificate, friends hug him, side view',GAT),
'12_34':T('night study in a Korean dormitory room, five young adult scholars in light blue coats and black cloth caps sit at low desks with open paper books, one falls asleep on his book, a friend laughs and wakes him with a fan, side view',B,l='warm oil lamp light with clear visible faces'),
'12_37':T('a strong young Korean officer in a blue military coat and a black felt hat with a red tassel shoots an arrow at a round target from a galloping brown horse in a wide exam field, judges in red robes watch from a white tent, dynamic side view',OFF),
'12_39':T('in a Korean medicine room with a wall of small wooden drawers a doctor in a light blue coat and a black horsehair hat feels the wrist of an old man on a floor mat, beside them an interpreter in a green robe talks with a foreign merchant, side view',B),
'12_42':T('rainy dusk, a young Korean man in a dark blue coat and a black wide brim hat stands alone outside a big wooden exam gate that a guard closes in front of him with an open palm, inside the gate other scholars in white walk to a bright hall, seen from behind and the side',GAT,l='soft rainy light with warm light from the gate'),
'12_47':T('Korean ancestral ceremony on the wooden floor of a tiled roof house, the eldest son in a white coat and a black horsehair hat kneels in front of a low table with fruit and rice bowls and pours a cup, younger brothers and sisters stand behind him, side view',GAT,B),
'12_50':T('Joseon officials in blue and red robes and farmers in white pull a thick rope together in a sunny village yard and laugh, dynamic side view',OFF,FOLK,V),
# 13 사화와 붕당
'13_04':T('an old Korean teacher with a white beard in a white coat and a black horsehair hat hands an old thread bound book with both hands to a young adult scholar who kneels in front of him, other scholars sit in rows on the wooden floor, pink plum blossoms outside the open door, side view',GAT,B),
'13_13':T('misty river at dawn, a sad young ancient king in a plain dark robe with a flat black ceremonial crown stands alone on a small wooden boat and looks back, tall reeds, men on the shore kneel and bow with their heads down, wide side view',GAT,l='soft golden morning mist'),
'13_21':T('Joseon officials carry an incense burner, candle stands and a wooden name board out of a small old shrine building and two guards close its red wooden doors with a wooden bar, a young official in a blue robe with a paper in his hand gives the order, side view',OFF),
'13_22':T('under a big old tree in a village a smiling young scholar in a light blue coat and a black wide brim hat reads aloud from an open book, farmers and women sit on straw mats around him and listen, side view',FOLK,WOM,V),
'13_27':T('snowy palace yard, a young official in plain white clothes and a white cloth headband walks away through a big gate between two guards in blue coats and black felt hats, scholars in white kneel in the snow on both sides and weep, side view',GAT,l='cold bright winter light'),
'13_29':T('two powerful Joseon ministers, one in a red robe and one in a purple robe, stand face to face in a palace yard and point at each other in anger, their followers in blue and green robes argue behind them, side view',OFF),
'13_40':T('sunrise at the east side of an old Korean town, a young Joseon official in a blue robe walks out of his tiled roof house and many young officials in blue follow him and wave, side view',OFF,l='golden sunrise light from behind the houses'),
'13_42':T('an old Korean scholar with a long white beard in a white coat and a black horsehair hat sits on a flat rock beside a clear mountain stream with an open book, a half circle of young adult students in light blue coats sit around him and listen, side view',GAT),
# 15 두 차례 호란
'15_40':T('a brave Korean fisherman in white clothes and a white cloth headband stands at the front of a wooden rowing boat and points at two tall rocky islands in the blue sea, ten rowers in white pull the oars, seagulls, side view',FOLK),
# 18 경제와 신분
'18_28':T('at a busy Korean harbor a Korean merchant in a blue coat and a black wide brim hat trades ginseng roots and white silk for silver bars and copper with Japanese merchants in kimono over a wooden table, wooden ships behind them, side view',GAT),
'18_30':T('a fat rich Korean merchant in a purple silk coat and a black wide brim hat sits on a mountain of rice sacks inside a storehouse and holds the key, poor townspeople outside the half open door beg with empty bowls, side view',FOLK),
'18_31':T('a Korean brassware workshop, craftsmen hammer shiny golden brass bowls on anvils near a furnace, a merchant in a white coat and a black wide brim hat pays with a string of coins, side view',FOLK),
'18_32':T('entrance of a mountain mine, a Korean mine manager in a brown coat and a black wide brim hat holds a paper plan and points into the tunnel, workers carry baskets of silver ore out on their backs, side view',FOLK),
'18_33':T('Korean market street, a smiling merchant in a white coat and a black wide brim hat pours a string of round bronze coins with a square hole onto a wooden table, a woman gives him a roll of cotton cloth, other people count coins, side view',FOLK,WOM),
'18_34':T('evening at a thatched roof Korean roadside tavern, the smiling hostess in a white jacket and a blue skirt ladles hot soup from a big iron pot, travelers in black wide brim hats sit on a wooden bench table and pay with bronze coins, side view',GAT,WOM,l='warm lamp light and orange dusk'),
'18_36':T('a rich farmer in a village yard pushes three rice sacks to a government clerk in a blue robe and gets a white certificate paper with an empty space for a name, he laughs and holds it up, neighbors stare, side view',FOLK,V),
'18_37':T('night in a Korean room, a poor old gentleman in a worn white coat and a black horsehair hat secretly sells a thick old family book to a rich farmer who pays with strings of coins, one lamp on the low table between them, side view',B,l='warm oil lamp light with clear visible faces'),
'18_39':T('a Korean mother in a white jacket and a grey skirt and her grown son in white walk out of a big tiled roof gate and jump with joy hand in hand, neighbors welcome them, side view',FOLK,WOM),
'18_40':T('in a palace yard officials throw old thread bound register books into a bonfire, a crowd of freed men and women in white raise both arms and cry with joy, high angle view',OFF,FOLK,WOM),
'18_41':T('in a village meeting yard two groups of Korean gentlemen argue face to face, the old group in worn white coats and the new rich group in shiny blue silk coats, one hits a paper list on a low table, side view',GAT,V),
'18_43':T('a beautiful sad Korean widow in her thirties in plain white hanbok with neat parted hair in a low knot with a wooden hairpin sits alone on the wooden porch of a tiled roof house and looks at a pair of empty shoes, side view',l='soft evening light'),
'18_48':T('a Korean scholar in a white coat and a black wide brim hat shows an open book with a drawing of a wagon to craftsmen who build a big wooden wheel in a village workshop, he points at the wheel, side view',FOLK),
# 19 흥선 대원군
'19_15':T('a village grain storehouse, farmers scoop rice from a big wooden box into the sacks of their neighbors, a village elder in a white coat and a black horsehair hat writes in a book, everybody smiles, side view',FOLK,WOM,V),
'19_16':T('two officials in blue robes and black wide brim hats stretch a long measuring rope across a hidden rice field behind a bamboo grove, a surprised landlord in a purple coat tries to hide a sign, side view',GAT),
'19_22':T('a Korean mint workshop, workers pour glowing melted bronze into coin molds and others pile up large round bronze coins with a square hole, an official in a blue robe watches, side view',FOLK),
'19_23':T('a Korean merchant in a market holds one large bronze coin with a square hole in one hand and compares it with a huge pile of a hundred small coins on a wooden scale, people around him stare with wide eyes, side view, comic',GAT,FOLK),
'19_24':T('a poor Korean housewife in a market offers a whole basket of coins to a rice seller who gives her only one tiny bowl of rice, she is shocked, other shoppers shake their heads, side view, comic',FOLK,WOM),
'19_31':T('wide river in front of an old Korean fortress wall, a black nineteenth century sailing steamship with smoke comes close, a crowd of Korean townspeople in white on the river bank points at it with surprise, seen from behind and the side',FOLK,GAT),
'19_33':T('Korean soldiers in blue coats and black felt hats stand on a stone sea fort and look out at five large nineteenth century sailing steamships on the blue sea, an officer points at them, seen from the side',GAT),
'19_44':T('a brave old Korean general in blue iron scale armor and a round iron helmet stands on a stone sea fort beside a big plain yellow flag and raises his arm, rows of soldiers in white clothes and black felt hats stand firm behind him, the sea below, heroic low angle side view'),
'19_46':T('a busy crossroad in old Seoul, workers pull ropes and raise a tall smooth stone tablet, a proud minister in a purple robe and a black horsehair hat watches with folded arms, townspeople look up, side view',FOLK,GAT),
'19_47':T('a tall smooth stone tablet stands on a green cliff above the sea, Korean villagers in white look at it, far away on the horizon a foreign sailing ship turns back, seen from behind and the side',FOLK,GAT,l='golden evening light'),
}
json.dump(P,open('redo2/mj.json','w'),indent=0);print(len(P),max(map(len,P.values())))
