# 15곡 광해군과 호란 그림 문장(구글 Flow Nano Banana 2.1, 16:9). 0=조선, 1=밖(명·청·일본). 자료: relics/
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P0='Photorealistic epic cinematic movie still, Joseon Korea in the 1600s. '
P1='Photorealistic epic cinematic movie still, 1600s. '
E0=' Everyone is an adult with light skin and an East Asian face, caught in the middle of the action, nobody poses for the camera. Museum accurate Joseon Korean clothing and architecture, not Chinese. Bright clear light, vivid rich colors, sharp detail, IMAX epic scale. No blood, no text, no letters, no modern objects.'
E1=' Everyone is an adult, caught in the middle of the action, nobody poses for the camera. Museum accurate clothing, armor and architecture. Bright clear light, vivid rich colors, sharp detail, IMAX epic scale. No blood, no text, no letters, no modern objects.'
CAP='a black silk cap with two small upright wings at the back'
KR='a deep red silk robe with a round gold dragon emblem on the chest and '+CAP
GH='King Gwanghae, a very handsome sharp eyed Korean king in his late thirties with a short black beard, in '+KR
IJ='King Injo, a Korean king in his early forties with a neat black beard, in '+KR
HJ='King Hyojong, a tall strong handsome Korean king in his early thirties with a short beard, in '+KR
OF='Korean officials in red and blue round collar robes with embroidered chest squares and black gauze hats with flat side wings'
KS='Korean soldiers in black felt hats with red tassels and dark blue cotton uniforms'
VIL='Korean villagers in plain white cotton clothes with topknots'
QG='Manchu warriors in blue and white studded padded armor and pointed iron helmets with red tassels on horses'
HT='the Qing emperor Hong Taiji, a heavy strong man in his forties with a mustache, in a dark blue silk robe and a red tasseled round fur hat'
CH='Choe Myeong-gil, a calm wise Korean official in his fifties with a grey beard in a blue round collar robe and black gauze hat with flat side wings'
KM='Kim Sang-heon, a stern thin old Korean official with a long white beard in a red round collar robe and black gauze hat with flat side wings'
SO='Song Si-yeol, a big broad Korean scholar in his early fifties with a grey beard in a pale grey scholar robe with wide black edges and a tall black cloth hat'
S={
'01':(0,GH+' walks out of a half burned palace gate at sunrise and points at a ruined city, '+OF+' unroll building plans, carpenters raise new wooden pillars and '+VIL+' carry roof tiles.'),
'02':(0,GH+' and three '+OF+' lean over a land register on a village threshing floor, farmers pour rice grain into wooden measuring boxes, one farmer laughs with relief, autumn sun.'),
'03':(0,'A Ming Chinese envoy in a red round collar robe rides fast through the palace gate holding a sealed yellow scroll high, dust, surprised '+OF+' run beside his horse, '+GH+' watches from the stone terrace.'),
'04':(0,'Close shot at night in a palace room lit by candles, '+GH+' whispers a secret to a loyal Korean general in black studded armor kneeling before him and points at a map of Manchuria, tense faces.'),
'05':(1,'Snowy Manchurian hills in 1619, a Korean general in a black studded brigandine coat and iron helmet lowers his sword and raises an open hand to stop his Korean matchlock soldiers, facing thousands of '+QG+' on the ridge, wind and snow dust.'),
'06':(0,'Clever split composition seen from above: '+GH+' sits calmly in the middle of a long wooden hall, on his left a Ming Chinese envoy in red leans in and pulls his sleeve, on his right a Manchu envoy in dark blue with a red tasseled fur hat holds out a letter, the king holds up both palms evenly.'),
'07':(0,'Peaceful Korean countryside in spring, '+VIL+' plow a field with an ox, women in simple cotton skirts laugh carrying lunch baskets on their heads, on the far border hill the campfire smoke of two foreign armies rises.'),
'08':(0,'Night inside a dark palace, a sad beautiful Korean queen dowager in her thirties in a white mourning court dress with a low braided bun is led behind a heavy wooden gate by palace guards, she reaches out one hand toward the closing gate, moonlight and lanterns.'),
'09':(0,'Secret night meeting in a noble house, Korean noblemen in white and blue robes with topknots put their hands together over a table with a map and swords, one candle lights their determined faces.'),
'10':(0,'Spring night in 1623, hundreds of Korean soldiers and noblemen with torches burst through the great gate of Changdeok palace, a general in red studded armor on a black horse leads them, sparks flying, dramatic low angle.'),
'11':(0,GH+' without his cap, now in plain white clothes with a topknot, is taken away in a small open wooden sedan chair through a silent crowd at dawn, he looks back at the palace one last time.'),
'12':(0,IJ+' climbs the stone steps to the throne hall while '+OF+' bow deeply in long rows on the stone courtyard, morning sun behind the great roof.'),
'13':(0,IJ+' and '+OF+' bow toward the west in front of a Ming Chinese envoy in a red robe, while at the side gate guards push back a Manchu envoy in dark blue who throws down his gift box angrily.'),
'14':(0,'Close up in a hall, one Korean official warmly holds both hands of a Ming Chinese envoy, while behind them another Korean official slams the wooden door shut in the face of a Manchu envoy in a red tasseled fur hat.'),
'15':(1,'A rocky island off the northwest coast of Korea in winter sun, a Ming Chinese general in golden scale armor plants a big plain red banner while Chinese junk ships unload soldiers and boxes, worried Korean fishermen in white watch.'),
'16':(0,'Winter 1627, endless '+QG+' gallop across a frozen wide river toward Korea, ice cracks and snow flies toward the camera, very low angle, blue winter sky.'),
'17':(0,'Snowy mountain fortress Yonggol, a brave Korean militia leader in his forties in white clothes and simple leather armor stands on the stone wall and pushes a big log down, '+VIL+' throw stones, Manchu soldiers climb below.'),
'18':(0,'Snowy pine forest ambush, a Korean militia leader in white with a black horsehair hat draws a bow, farmers with spears jump out from behind snow covered trees onto a supply column of Manchu horses.'),
'19':(0,'Winter ceremony at an altar on Ganghwa island, a Korean official in red and a Manchu prince in dark blue with a red tasseled fur hat raise wine bowls together above a small incense altar, both armies watch, sea behind.'),
'20':(1,'Grand coronation in 1636 in Mukden palace, '+HT+' sits on a golden throne on a high terrace, thousands of '+QG+' and generals raise their arms, big plain yellow and white banners, blue sky.'),
'21':(0,'A proud Manchu envoy in dark blue robe and red tasseled fur hat stands in the Joseon throne hall and pushes a letter forward demanding a bow, angry '+OF+' jump up shouting, '+IJ+' grips the arm of the throne.'),
'22':(0,'Debate in a snowy fortress hall, '+CH+' kneels before the king and holds up a peace letter with both hands, pleading, snow blows through the open doors, cold candle light.'),
'23':(0,'Dramatic scene, '+KM+' tears a peace letter in half with both hands, tears in his eyes, paper pieces fly, '+CH+' kneels on the floor and gathers the torn pieces.'),
'24':(0,'December 1636, a huge army of '+QG+' charges down a snowy valley toward a Korean village, '+VIL+' run away over a snowy field with bundles, wide aerial view.'),
'25':(0,'Snowy night, '+IJ+' wrapped in a fur coat rides a white horse up a steep icy mountain path to Namhansanseong fortress, '+OF+' push the horse from behind and slip in the snow, stone gate with torches above.'),
'26':(0,'Drone view of Namhansanseong, a long stone mountain fortress wall in deep snow at blue dawn, a few cold Korean soldiers with straw mats on their shoulders warm their hands at small fires on the wall, tens of thousands of Qing tents and campfires surround the mountain below.'),
'27':(0,'Qing soldiers fire big black iron cannons on wooden wheels from a snowy hill, smoke and flashes, stones fly from the Korean fortress wall in the distance, Korean soldiers take cover.'),
'28':(0,'Winter 1637 at Samjeondo riverside, seen from behind and far away, a Korean king in a plain dark blue robe kneels alone on a mat on frozen ground before a tall nine step earthen platform with a yellow tent, '+HT+' sits on top, rows of Qing banners, silent snow, sad mood.'),
'29':(0,'Korean officials in blue robes kneel on frozen ground behind their king and cry covering their faces with their sleeves, snow falling, Qing cavalry legs in the foreground, emotional close shot.'),
'30':(0,'A long sad line of Korean people in white walks through a snowy plain toward the north, a young Korean crown prince and his younger brother in blue robes on horses look back at the mountains, a mother holds her grown daughter, Manchu riders beside them.'),
'31':(0,HJ+' returns to the palace courtyard, stops and clenches his fist looking north, '+OF+' bow, wind blows his robe, strong morning light.'),
'32':(0,HJ+' and '+SO+' lean over a large painted map of the north by candle light, the scholar points strongly at Manchuria, the king puts his hand on his sword.'),
'33':(0,'Huge training field of the Joseon army, '+HJ+' on a white horse inspects lines of '+KS+' firing matchlock guns at straw targets, cavalry practice behind, white smoke in the sun.'),
'34':(1,'1658 on the wide Amur river, Korean matchlock soldiers in dark blue uniforms and black felt hats with red tassels fire in a line from river boats at Russian Cossack wooden sail boats, white smoke, birch forest, summer light.'),
'35':(1,'Low angle close up of a Korean sharpshooter in his thirties in a black felt hat with a red tassel aiming a long matchlock gun on a river boat, surprised bearded Russian Cossacks in fur hats and red coats on the far boat.'),
'36':(0,'Korean scholars in pale grey robes with wide black edges and black hats carry a wooden memorial tablet up the stone stairs to a small new shrine in a green mountain valley with a clear stream, incense smoke, an old white bearded scholar leads them.'),
'37':(1,'A long Korean envoy caravan enters the busy market street of Qing Beijing, Korean officials in blue robes and wide black horsehair hats on horses look amazed at glass lenses, clocks, camels, brick houses and Qing merchants with shaved foreheads and long braids.'),
'38':(0,'Korean scholars in white robes and black horsehair hats build a new water wheel by a stream in a Korean village, one holds an open book with drawings, farmers cheer as water flows into the rice field, bright summer.'),
'39':(0,'High windy ridge of Baekdu mountain in 1712 with a big blue crater lake behind, Korean officials and Qing officials with shaved foreheads and braids set up a waist high grey stone marker, stonemasons with hammers, clouds below.'),
'40':(0,'A strong handsome Korean fisherman in his thirties in white clothes and a topknot stands at the bow of a wooden boat and points at the two rocky peaks of Dokdo island, Korean fishermen row behind him, Japanese fishing boats turn away, seagulls, bright blue sea.'),
'41':(1,'Inside a Japanese lord hall with tatami floor in 1696, the same strong Korean fisherman in a blue Korean robe and wide black hat stands and strikes a map of an island with his finger, Japanese officials in kimono with chonmage hair look at each other embarrassed.'),
'42':(0,'Drone view of a palace parade ground, five big groups of Korean soldiers in neat square blocks, each group with a different plain color banner red, blue, white, black and yellow, matchlock men, archers and swordsmen, a commander on a platform waves a flag.'),
'43':(0,'A crowded meeting in the Border Defense Council hall, many old high '+OF+' sit in a circle around piles of documents and all talk at once, clerks run in with more scrolls, warm daylight.'),
'44':(0,'An empty quiet large government office with dust in the sunbeams, one bored young Korean official in a green round collar robe yawns alone at a low desk, through the open door a line of officials with scrolls walks to a busy hall next door.'),
'45':(0,'Sunrise on the wall of Namhansanseong in spring, azaleas in bloom, a Korean father in white and his grown son look over the wide peaceful land, river and villages with morning smoke, eagle in the sky.'),
}
json.dump({k:{'p':(P1 if a else P0)+t+(E1 if a else E0)} for k,(a,t) in S.items()},open('fl_15.json','w'),ensure_ascii=False,indent=0)
print(len(S),max(len(t) for a,t in S.values()))
