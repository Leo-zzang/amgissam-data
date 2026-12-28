# 18곡 세금과 경제의 변화 그림 문장(구글 Flow Nano Banana 2.1, 16:9). 자료: relics/ (김홍도 풍속도첩)
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P0='Photorealistic epic cinematic movie still, Joseon Korea in the 1700s. '
E0=' Everyone is an adult with light skin and an East Asian face, caught in the middle of the action, nobody poses for the camera. Men have topknots or period hats, women have long hair in a low braided bun, nobody has short hair. Museum accurate Joseon Korean clothing and architecture, not Chinese. Bright clear light, vivid rich colors, sharp detail, IMAX epic scale. No blood, no text, no letters, no modern objects.'
KR='a deep red silk robe with a round gold dragon emblem on the chest and a black silk cap with two small upright wings at the back'
OF='Korean officials in red and blue round collar robes with embroidered chest squares and black gauze hats with flat side wings'
VIL='Korean farmers in plain white cotton clothes with topknots and white headbands'
TC='a tax clerk in a dark blue coat and a black horsehair hat'
MER='Korean merchants in neat blue and grey coats and black horsehair hats'
COIN='round brass coins with square holes on strings'
S={
'01':'Village square in autumn, a farmer carries a rice sack, another one carries dried fish and honey jars, a third one carries a shovel for public work, all three stand in one line before '+TC+' at a low desk, thatched houses.',
'02':'Golden rice field, '+VIL+' cut rice with sickles while '+TC+' counts the rice bundles with a brush and a book.',
'03':'Hundreds of '+VIL+' carry big stones and push earth with wooden shovels to repair a stone fortress wall, sweat and dust, low angle, strong sun.',
'04':'A village far from the sea, a farmer family desperately searches an empty basket while '+TC+' demands a big fish as tribute, mountains all around, slightly funny.',
'05':'A sly middleman in a shiny silk coat gives one small abalone box to an official with one hand and with the other hand drags away five rice sacks from a crying farmer, courtyard scene.',
'06':'Scholars and '+OF+' in a bright palace office discuss tax reform around a table with rice, cloth and coins, one old official with a white beard points at the rice.',
'07':'Split scene, on the left a storm bends a poor rice field, on the right golden rice in sunshine, in the middle a farmer pays exactly the same four small wooden measures of rice to a clerk.',
'08':'Close shot, '+TC+' levels rice in a square wooden measuring box with a flat stick, four full boxes in a row, a farmer nods in relief.',
'09':VIL[0].upper()+VIL[1:]+' cheerfully load white rice sacks, rolls of hemp cloth and '+COIN+' on an ox cart instead of special local products, autumn morning.',
'10':'A rich landowner in a silk robe with wide rice fields grumbles as he hands over many rice sacks, next to him a poor farmer without land walks free with empty hands and a big smile, comic contrast.',
'11':'King Gwanghae, a handsome Korean king in his thirties in '+KR+' looks from a palace pavilion over the fields of Gyeonggi province at sunrise, an official kneels with a scroll.',
'12':'Kim Yuk, an old Korean official with a long white beard in a deep blue robe and a black cloth cap, bends to talk with farmers in a field and shows them a tax document, warm light.',
'13':'Drone view, dozens of Korean wooden sail boats loaded with white rice sacks sail down a wide river toward the capital at sunrise.',
'14':'A government supplier merchant buys paper, straw mats, honey, ceramics and fish in a crowded market with '+COIN+', servants load a cart, lively bright scene.',
'15':'Craftsmen workshop street, a merchant orders brass bowls, a blacksmith hammers red hot iron with flying sparks, a potter turns a wheel, busy sunny lane.',
'16':'King Yeongjo, a lean Korean king in his fifties with a long thin grey beard in '+KR+' stands on the palace gate terrace and asks a crowd of '+VIL+' about the cloth tax, they raise their hands.',
'17':'A weaving farm wife proudly holds up one white roll of cotton cloth, the second roll stays on her shelf, her husband dances in the yard with joy, sunlight.',
'18':'A landowner in a silk robe pours rice from his sack into a state measuring box with a sour face while '+TC+' writes it down, wide rice fields behind.',
'19':'A rich commoner in new fancy clothes proudly receives a military officer black hat with a red tassel from an official and pays with a roll of cloth, neighbors giggle, humorous.',
'20':'Rice transplanting in early summer, a long line of '+VIL+' and women bend in a flooded paddy and plant green seedlings in time to a drummer, mirror water reflects mountains, wide shot.',
'21':'Two seasons in one farm, the front half of the field is golden barley being harvested while behind it farmers already plow the wet paddy with an ox, early summer.',
'22':'One strong farmer stands on a hill like a boss and looks proudly over a huge rice field with many workers planting, low angle, morning sun.',
'23':'Commercial crop field, farmers dig big ginseng roots under straw shades, next to it green tobacco leaves hang to dry and bright red peppers cover straw mats, vivid colors.',
'24':'White cotton field in full bloom, Korean women in simple skirts pick cotton into baskets and laugh, blue autumn sky.',
'25':'A landless farmer with only a back carrier waits at a crossroad at dawn with other workers, a rich farmer points at them to hire for the day, long shadows.',
'26':'Gaeseong merchants in white coats and black hats weigh precious red ginseng on a hand scale in a tile roofed shop, stacked wooden boxes, warm light.',
'27':'Snowy border bridge near Uiju, Korean merchants trade ginseng for silk with Qing merchants with shaved foreheads and long braids, pack horses and mules, breath in cold air.',
'28':'Dongnae port in Busan, Korean merchants exchange ginseng and rice for silver and copper bars with Japanese merchants in kimono with chonmage hair, wooden ships in the blue harbor.',
'29':'Han river ferry port, big Korean wooden sail ships with brown sails unload rice, salt and fish, muscular porters with back carriers run over planks, tile roofed storehouses, busy wide shot.',
'30':'A rich monopoly merchant in a purple silk coat sits on a mountain of rice sacks and hats in his dark storehouse and laughs, outside angry people wave coins at the closed door, satirical.',
'31':'A pottery and brass workshop, craftsmen receive a bag of coins and raw materials from a merchant and work on dozens of shining brass bowls, sparks and sunlight.',
'32':'Torch lit silver mine entrance in a mountain, a mine manager in a leather vest and headband points at a map and orders many Korean miners with baskets and pickaxes, dust, dynamic.',
'33':'Extreme close up of a hand pouring a stream of shiny round brass coins with square holes into another hand, coins bounce and shine in the sunlight, busy market blurred behind.',
'34':'A cheerful Korean tavern with a thatched roof, travelers and peddlers eat hot soup with rice and pay the smiling innkeeper woman with '+COIN+', evening lanterns.',
'35':'Peddlers with giant loads of pots, baskets and cloth on wooden back carriers walk in a line over a misty mountain pass at sunrise, a small dog runs along.',
'36':'A government official holds out a blank certificate paper to a proud rich farmer who brings sacks of rice on an ox cart, a clerk dips a brush to write his name, funny expression.',
'37':'Night room, a poor nobleman in a worn robe sadly sells his thick family genealogy book to a rich commoner who counts '+COIN+', candle light.',
'38':'A market where suddenly almost everyone wears tall black noble hats, a real old nobleman scratches his head in confusion, bright comic crowd scene.',
'39':'A Korean mother in clean commoner clothes walks out of a noble house gate hand in hand with her grown son, both free and crying with joy, morning sun.',
'40':'In 1801 in front of a palace gate, officials burn big piles of slave registers in a fire, hundreds of freed government servants in white weep and hug each other, sparks rise.',
'41':'Two groups of village noblemen, old ones in worn white robes and new rich ones in shiny colorful silk robes, argue nose to nose in the yard of a local school, one hat flies off, comic drama.',
'42':'Ancestral ceremony in a tile roofed house, only the eldest son in a white robe bows in the center before the ritual table, younger brothers and sisters stand far behind with sad faces.',
'43':'A beautiful young Korean widow in white sits alone at a window of a big quiet house at dusk and looks at a pair of wild geese in the sky, melancholy light.',
'44':'Korean practical scholars in white robes and black horsehair hats leave their dusty books and walk into a sunny rice field to measure land and talk with farmers.',
'45':'Jeong Yak-yong, a gentle wise Korean scholar in his forties with a thin black beard in a white robe and a tall black square horsehair hat, draws a plan of a shared village field on the ground with a stick, farmers sit around him.',
'46':'Park Ji-won, a big stout Korean scholar in his forties with a thick beard in a blue travel robe and a black horsehair hat, stands amazed on a brick road in Qing China as big mule wagons roll past, his servant holds the horse.',
'47':'Korean scholars test a new wooden wagon with big wheels on a village road, villagers push and cheer as it easily carries a mountain of goods, dust and sun.',
'48':'Workers build a brick kiln and a water wheel together in a Korean village while a small lively scholar with a short beard shows an open book with drawings, bright day.',
'49':'Drone view of a huge busy Joseon market town at a river, streets full of people, colorful cloths, boats, ox carts, tile and thatched roofs, golden light.',
'50':'Epic dynamic low angle, a young handsome Korean merchant in a blue coat and black horsehair hat throws a handful of shiny brass coins with square holes high in the air in a crowded market, coins fly toward the camera, sunlight, joyful faces.',
}
json.dump({k:{'p':P0+t+E0} for k,t in S.items()},open('fl_18.json','w'),ensure_ascii=False,indent=0)
print(len(S))
