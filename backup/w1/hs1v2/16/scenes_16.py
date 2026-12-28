# 16곡 예송·환국과 탕평 그림 문장(구글 Flow Nano Banana 2.1, 16:9). 자료: relics/
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P0='Photorealistic epic cinematic movie still, Joseon Korea in the 1600s and 1700s. '
E0=' Everyone is an adult with light skin and an East Asian face, caught in the middle of the action, nobody poses for the camera. Men have topknots or period hats, women have long hair in a low braided bun, nobody has short hair. Museum accurate Joseon Korean clothing and architecture, not Chinese. Bright clear light, vivid rich colors, sharp detail, IMAX epic scale. No blood, no text, no letters, no modern objects.'
CAP='a black silk cap with two small upright wings at the back'
KR='a deep red silk robe with a round gold dragon emblem on the chest and '+CAP
SJ='King Sukjong, a handsome commanding Korean king in his thirties with a sharp gaze and a short black beard, in '+KR
YJ='King Yeongjo, a lean wise Korean king in his fifties with a long thin grey beard, in '+KR
JJ='King Jeongjo, a very handsome sturdy scholarly Korean king in his early thirties with a neat short beard, in '+KR
OF='Korean officials in red and blue round collar robes with embroidered chest squares and black gauze hats with flat side wings'
KS='Korean royal guards in black felt hats with red tassels and dark blue uniforms'
VIL='Korean villagers in plain white cotton clothes with topknots'
SO='Song Si-yeol, a big broad Korean scholar with a long white beard in a pale robe with wide black edges and a tall black cloth hat'
MU='Korean officials in mourning clothes, plain undyed hemp robes and white hats'
JH='Lady Jang, a breathtakingly beautiful Korean royal consort in her late twenties with a low braided bun and a jade hairpin, in an elegant green silk court jacket and a red silk skirt'
IH='Queen Inhyeon, a graceful gentle beautiful Korean queen in her late twenties with a low braided bun, in a plain white jacket and a pale jade skirt'
SH='black wide brimmed horsehair hats and white scholar robes'
S={
'01':'Royal funeral of a Korean king in 1659, a huge decorated wooden bier is carried by hundreds of men in white hemp through the palace gate at dawn, white banners without writing, '+MU+' walk behind weeping.',
'02':'Quiet palace room, a dignified Korean queen dowager in her thirties in a plain white hemp mourning dress sits on a cushion and looks at a folded white mourning robe held out by two court ladies, behind the paper doors shadows of officials argue.',
'03':'In a palace hall '+SO+' raises one finger firmly while arguing, behind him a row of '+MU+' nod, an open thick law book on the low desk.',
'04':'Heo Mok, a thin old Korean official with a long white beard and very long white eyebrows in a pale red robe and black gauze hat with flat side wings, stands up and holds up three fingers, behind him southern officials shout in agreement, tense palace hall.',
'05':'High angle view, two groups of Korean officials in white mourning robes face each other across a long palace hall floor and argue loudly with waving sleeves, a young king sits on the throne between them holding his forehead.',
'06':'A folded white hemp mourning robe is pulled from both ends by two groups of Korean officials like a tug of war in a palace courtyard, sleeves fluttering, dramatic low angle, slightly funny.',
'07':'One group of Korean officials in blue robes walks proudly through the palace gate laughing, while another group in white robes walks out the opposite way with bundles, seen from above, long morning shadows.',
'08':SJ+' rises from the throne and sweeps his arm, '+OF+' on one side fall back in shock, wind blows papers through the hall, very dynamic low angle.',
'09':'Drone view of the great palace courtyard, a crowd of red robed Korean officials runs out of the left gate while a crowd of blue robed officials rushes in through the right gate, like two rivers, strong sun.',
'10':'Rainy day in 1680, a big oiled canvas royal tent stands over a feast in the garden of a nobleman house, '+KS+' suddenly arrive, an old Korean official drops his wine cup in fear.',
'11':'Korean officials in white clothes without hats are led away by '+KS+' through a palace gate in the rain, other officials in red robes watch from under the roof.',
'12':JH+' smiles warmly and holds a baby wrapped in golden silk near a sunny palace window, '+SJ+' leans in and looks at the baby with joy.',
'13':SO+' kneels in the palace yard holding a long petition scroll with both hands against the king, '+SJ+' stands above on the stone terrace and points away angrily, autumn leaves blow.',
'14':JH+' in a splendid royal queen ceremonial robe and big black braided ceremonial hair with gold ornaments walks up the palace stone stairs, court ladies hold her long robe, golden light.',
'15':IH+' leaves the palace alone in a plain small white sedan chair through a side gate, common people in white kneel along the road and cry.',
'16':IH+' returns to the palace in a beautiful royal sedan chair in spring, cherry blossoms fly, court ladies run out crying with joy, '+SJ+' comes down the stairs to meet her.',
'17':'Night palace corridor, '+JH+' looks back over her shoulder with cold tearful eyes as candles go out one by one, dramatic light and shadow.',
'18':'Three wooden official name boards without writing spin and fall like dominoes on a palace floor, behind them red robed and blue robed Korean officials push each other away from one empty official chair, dynamic low angle.',
'19':'Two Korean noblemen of the same party face each other nose to nose over a low table, an older one slams his fist on the table and a younger one opens his palms calmly, scholars in '+SH+' split into two sides behind them.',
'20':SO+' teaches strict students in a mountain school by a stream, he strikes the open book with a fan, students in '+SH+' bow their heads.',
'21':'Yun Jeung, a gentle old Korean scholar with a white beard in a white robe and a tall black square horsehair hat, pours tea and talks softly with scholars on the wooden porch of a tile roofed house by a lotus pond, summer light.',
'22':'A crowded palace office where Korean officials of only one party in the same red robes happily sit in every seat, a lonely official in blue stands outside the door with no seat.',
'23':'A great wooden palace pillar cracks while Korean officials fight around it, dust falls from the roof, the young king holds the pillar with both hands, dramatic symbolic scene.',
'24':YJ+' stands between two groups of '+OF+' and joins the hands of one official from each side, warm sunlight falls through the open doors.',
'25':'In front of the Seonggyungwan royal academy gate, stonemasons raise a tall grey stone monument with ropes, '+YJ+' watches with his hand on the stone, students in light blue robes and black cloth hats gather around, blue sky.',
'26':YJ+' and officials from both parties in red and blue robes share one big table with a dish of mung bean jelly with four colors of vegetables, everybody laughs, warm bright palace hall.',
'27':'Workers take down the wooden gate of a private Confucian academy in a mountain village and carry away the pillars, angry scholars in '+SH+' wave their arms, a royal official checks a scroll.',
'28':YJ+' takes a bundle of appointment papers from a young official in green and puts it on his own desk, two rival officials behind stop arguing and stare.',
'29':'A Korean farmer family in white happily stacks one roll of white cotton cloth before a tax officer in a village yard, the wife hugs the second roll that they can keep, '+VIL+' cheer, golden autumn.',
'30':YJ+' stands at the palace gate steps and talks with '+VIL+' who kneel and tell him about heavy cloth tax, he listens bending forward with worry.',
'31':'Royal printing office, Korean craftsmen in white brush black ink on wooden printing blocks and lift fresh pages, tall stacks of new blue covered books, sunbeams, a scholar checks a page.',
'32':YJ+' orders cruel wooden punishment tools to be thrown into a big fire in the palace yard, guards carry them, prisoners in white bow with tears of thanks.',
'33':'A poor Korean man in white cotton clothes with a topknot strikes a huge painted drum hanging in a wooden pavilion by the palace gate with all his strength, dust jumps from the drum skin, guards turn around surprised, low angle.',
'34':'Young '+JJ+' walks up the throne hall stairs on his coronation day, stops and looks up at the sky with tears in his eyes, thousands of officials bow in the courtyard, morning sun.',
'35':'Drone view of the Kyujanggak library, a two story wooden pavilion on stone terraces above a square lotus pond in the palace garden, scholars carry stacks of books up the stone stairs, spring morning.',
'36':JJ+' reads and debates with young Korean scholars around a long table full of open books at night by candle light inside a wooden library, everyone leans in excited.',
'37':JJ+' stands like a teacher in front of rows of young officials sitting on the floor at low desks and checks one paper with a red brush, one official sweats nervously, funny and bright.',
'38':'Elite royal guard training at sunrise, Korean warriors in black felt hats and dark blue uniforms with red sashes swing curved swords on galloping horses, '+JJ+' in golden scale armor draws a bow on a horse in front, dust and sun flare.',
'39':'Building Suwon Hwaseong fortress in 1795, a tall four legged wooden crane with pulleys and two big winding wheels lifts a huge stone block, workers in white turn the wheels, brick and stone walls rise behind.',
'40':'Majestic drone view of Suwon Hwaseong fortress, a two story gate with a round brick outer wall, long stone wall with brick towers over green hills, a long royal procession with colorful flags enters, blue sky.',
'41':JJ+' warmly gives a book and a hand to a surprised humble young scholar in a worn white robe at the library door, high born officials whisper behind.',
'42':'Three Korean scholars in white robes and black horsehair hats, one short and stout with a thick beard, one very thin, one tall and handsome, work together among mountains of books in a sunny library, comparing pages and laughing.',
'43':'Busy open street market in Hanyang, happy Korean small merchants in white spread fish, fruit, pottery, cotton and straw shoes on mats, customers bargain, tile roofed shops behind, bright noon, wide shot.',
'44':'Big shop merchants in blue robes angrily try to fold up a small street stall, a royal officer in a red robe steps between them and stops them with an open hand, the street seller woman holds her basket relieved.',
'45':JJ+' receives a tall stack of thick blue covered law books on a red lacquer table in the throne hall, '+OF+' bow, warm daylight.',
'46':'Summer 1800, an empty throne in a dark palace hall with one ray of light, a king red robe lies folded on the seat, officials in white mourning clothes cry in the background.',
'47':'A few powerful Korean noblemen in rich red robes sit around a table in a dark mansion and divide official seals among themselves, a very young adult king sits far behind them alone and small on the throne.',
'48':'Officials of red robes and blue robes push one heavy boat together off the river bank with '+VIL+', sunrise on the Han river, everyone smiles and shouts, spray of water.',
'49':'Epic portrait, '+JJ+' in golden scale armor on a white horse looks straight ahead in front of the Hwaseong fortress gate, behind him cavalry with colorful flags gallop, sun flare, very dynamic.',
}
json.dump({k:{'p':P0+t+E0} for k,t in S.items()},open('fl_16.json','w'),ensure_ascii=False,indent=0)
print(len(S))
