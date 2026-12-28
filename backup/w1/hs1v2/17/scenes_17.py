# 17곡 세도 정치와 농민 봉기 그림 문장(구글 Flow Nano Banana 2.1, 16:9). 자료: relics/
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P0='Photorealistic epic cinematic movie still, Joseon Korea in the 1800s. '
E0=' Everyone is an adult with light skin and an East Asian face, caught in the middle of the action, nobody poses for the camera. Men have topknots or period hats, women have long hair in a low braided bun, nobody has short hair. Museum accurate Joseon Korean clothing and architecture, not Chinese. Bright clear light, vivid rich colors, sharp detail, IMAX epic scale. No blood, no text, no letters, no modern objects.'
CAP='a black silk cap with two small upright wings at the back'
KR='a deep red silk robe with a round gold dragon emblem on the chest and '+CAP
OF='Korean officials in red and blue round collar robes with embroidered chest squares and black gauze hats with flat side wings'
NB='powerful Korean noblemen in shiny silk robes and wide black horsehair hats'
KS='Korean soldiers in black felt hats with red tassels and dark blue uniforms'
VIL='Korean farmers in worn plain white cotton clothes with topknots and white headbands'
HK='Hong Gyeong-rae, a handsome fierce Korean rebel leader in his early thirties with a topknot and a short beard, in a dark blue coat with leather armor'
YG='Yu Gye-chun, a brave Korean farmer leader in his forties with a white headband and a short beard in white cotton clothes'
JY='Jeong Yak-yong, a gentle wise Korean scholar in his forties with a thin black beard in a white scholar robe and a tall black square horsehair hat'
CJ='Choe Je-u, a calm bright eyed Korean religious teacher in his late thirties with a long black beard in a pale robe and a black horsehair hat'
S={
'01':'A nineteen year old new king of Korea in '+KR+' looks lost and small on a huge throne, tall '+OF+' lean over him from both sides, low light from the doors, seen from behind the officials.',
'02':'Three empty royal red robes with gold dragon emblems hang in a row in a dark palace hall while candles burn down one after another, a servant sweeps dry leaves, melancholy sunbeams.',
'03':'A splendid royal wedding procession enters the palace, a beautiful young Korean queen in a green ceremonial robe and gold hair ornaments, behind her a row of '+NB+' from her family smile and bow with ambition.',
'04':NB[0].upper()+NB[1:]+' sit around a table and move wooden game pieces on a painted map of Korea, the biggest man puts his hand over the whole map, dramatic top down view.',
'05':'Powerful '+OF+' from one family sit in every seat of the Border Defense Council hall, laughing with wine cups on piles of documents, a poor honest official stands outside in the rain.',
'06':'Night back room, a fat rich Korean man in a silk robe pushes a wooden box full of string coins across a table to a smiling official, who hands him an official black gauze hat with side wings, candle light, satirical.',
'07':'Skinny '+VIL+' stand in front of an almost empty rice jar in a thatched farmhouse yard, a tax officer in a black hat carries away the last sack, a wife covers her face.',
'08':'A crooked Korean tax clerk secretly stretches a measuring rope across a rice field to make it look bigger, an old farmer points at the rope in protest, golden autumn field.',
'09':'Village yard, tax officers in black hats and dark clothes pile up many rolls of white cotton cloth on a cart, a tired woman weaves at a wooden loom beside, '+VIL+' look down.',
'10':'A government grain storehouse, a clerk pours rice mixed with sand and chaff into a farmer bag with a sly smile, another clerk holds a huge measuring box to take back much more, contrast.',
'11':'An exhausted farmer in white bends under a gigantic stack of rice sacks on a wooden back carrier like a mountain, a thin clerk on top still adds one more sack, symbolic low angle, slightly funny.',
'12':'A Korean farmer family with bundles on their heads and backs walks up a foggy mountain path at dawn, looking back at their thatched village far below, emotional wide shot.',
'13':'Mountain slash and burn field, families in white hoe the steep black soil next to a tiny log hut, smoke and golden sunbeams through tall pine trees, wide view.',
'14':'A young Korean mother holds her baby tightly wrapped in white cloth, a tax clerk in a black hat points his brush at the baby and writes in a book, neighbors in white protest behind.',
'15':'A tax clerk with a book stands by a small round grass grave mound on a hill and holds out his hand for tax, a mourning son in hemp clothes points at the grave in disbelief, sunset, bitter satire.',
'16':JY+' walks through a poor village on a rainy day and stops, shocked and with tears, before a crying woman in front of the county office gate.',
'17':JY+' writes a poem with a brush by candle light in a small thatched cottage at night, tears fall on the paper, rain outside the open door.',
'18':'Snowy northern town, a talented scholar from Pyeongan in a worn white robe is pushed away from the palace exam gate by officials in silk, he clenches his fist, snow falls.',
'19':HK+' stands on a big rock in a snowy mountain valley at dawn and raises his sword, thousands of men in white with torches and spears shout below.',
'20':'Inside a gold mine lit by torches, sweaty Korean miners in rough white clothes with topknots put down their pickaxes and join hands with '+HK+', sparks and dust.',
'21':'Snowy night in winter 1811, '+HK+' on a black horse leads a wild charge of farmers and miners with torches through a wooden town gate, snow flies, very dynamic low angle.',
'22':'Drone view of a frozen wide river in a white winter landscape, a long line of rebels with plain red and blue banners crosses the ice toward small walled towns.',
'23':'Jeongju fortress on a snowy hill under siege, rebels in white and blue on the stone wall push away ladders, a huge ring of '+KS+' with tents and banners surrounds the hill.',
'24':'A tunnel explosion under the north wall of a stone Korean fortress at dawn in spring, stones and dust fly into the sky, '+KS+' wait behind earth walls, wide shot.',
'25':'Broken fortress wall at quiet sunset, a torn plain banner stands in the rubble, a single red azalea blooms between the stones, smoke in the distance.',
'26':'A greedy Korean military commander in a colorful armor robe and a red tasseled black hat sits on a high chair and counts coins, soldiers carry rice sacks from crying '+VIL+' into his storehouse.',
'27':YG+' speaks from a wooden cart in a crowded village market at night, hundreds of '+VIL+' with torches listen and raise their fists.',
'28':'Epic wide shot, thousands of '+VIL+' with bamboo sticks and farm tools march along the river toward Jinju fortress at sunrise, '+YG+' in the front, dust and golden light.',
'29':'Farmers in white throw tax books into a big bonfire in front of a county office, sparks fly into the night sky, a clerk runs away losing his hat, cheering faces.',
'30':'Drone view of a green Korean valley at dusk, on hill after hill signal bonfires light up one by one toward the horizon, villagers in white with torches flow along the roads like rivers of light.',
'31':'Park Gyu-su, a serious kind Korean royal inspector in his fifties with a neat grey beard in a pale blue robe and black gauze hat with flat side wings, kneels down to listen to an old farmer in Jinju and takes notes, '+VIL+' gather around.',
'32':'Korean officials in blue robes hang up a big wooden board and open the door of a new government office full of documents, farmers in white bow with hope, morning light.',
'33':'The same kind of government office a few months later, empty with cobwebs and dust, an old farmer in white sits on the steps with his head down, autumn leaves blow through the open door.',
'34':'Secret night in a thatched house, '+VIL+' lean close around an oil lamp over an old worn book with strange star drawings, an old man whispers a prophecy, wonder in their eyes.',
'35':'Farm women and men in white pray with candles in front of a giant stone Maitreya Buddha statue with a tall square stone hat on a misty hillside at dawn.',
'36':CJ+' stands in a deep green mountain valley near Gyeongju by a waterfall pavilion and looks up as strong light breaks through the clouds, leaves whirl around him.',
'37':CJ+' sits on a straw mat in a farm yard as an equal among nobles, farmers and servants and pours water for an old servant woman first, everyone is surprised and smiles.',
'38':'Choe Si-hyeong, a humble thin Korean man in his fifties with a long beard in white clothes, prints books with carved wooden blocks in a hidden mountain hut, followers hang fresh pages on ropes, lamp light.',
'39':'Night road, a traveling teacher with a bundle on his back hands a small book to a farmer couple in a rice field, fireflies, farmers in white bow to each other as equals.',
'40':'Korean scholars in white robes and black horsehair hats study a world map and a small telescope brought from Beijing in a sunny room, amazed faces, books piled up.',
'41':'Secret Catholic gathering in a tile roofed house at night, Korean nobles and commoners sit together on the floor around a small wooden cross with candles, a noble lady holds hands with a servant woman.',
'42':'An old strict Korean nobleman in mourning clothes points angrily at an empty ancestral ritual table without wooden tablets, his son in a white robe kneels quietly holding a small wooden cross.',
'43':'Winter 1801, Korean Catholic believers in white clothes tied with ropes walk calmly between '+KS+' through a silent snowy street, people watch from behind walls, one old woman reaches out her hand.',
'44':'A Korean farmer woman in white with a low braided bun, strong and beautiful, stands up first in a crowd that sits with bowed heads in front of the county office, others behind her start to stand up, sunlight on her face.',
'45':'Hundreds of hands of Korean farmers in white sleeves push open a giant wooden government gate together, bright sunlight bursts through the gap, view from inside.',
'46':'Epic movie poster like shot, '+HK+' on a rearing black horse in a snow storm looks straight ahead with a burning torch, behind him a sea of torches and banners, sparks, very dynamic.',
}
json.dump({k:{'p':P0+t+E0} for k,t in S.items()},open('fl_17.json','w'),ensure_ascii=False,indent=0)
print(len(S))
