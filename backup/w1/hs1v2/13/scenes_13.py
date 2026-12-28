# 13곡 장면 문장 → mj_13.json. 키 h13_번호. 조선 초기 복식(왕 붉은 곤룡포·익선관, 태조만 푸른 곤룡포, 관리 단령·사모, 백성 흰 무명옷·상투).
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C='cinematic film still, '
T=', everyone caught in the middle of the action, Korean men with neat topknots, light skin and East Asian faces, %s, vivid clear colors, sharp rich detail, museum accurate Korean costume reconstruction, 16th century Joseon dynasty Korea --ar 16:9 --style raw --v 7%s --no text, letters, Chinese hanfu, Manchu queue, beaded crown, european castle, short hair, bowl cut, bangs, modern haircut%s'
DAY='bright sunlight';NIGHT='luminous warm light with clear visible faces'
CAP='a black silk cap with two small upright wings at the back'
K='in a deep red silk robe with a round gold dragon emblem on the chest and '+CAP
TJ=f'a tall strong Korean king in his fifties with a grey beard in a deep blue silk robe with a round gold dragon emblem on the chest and {CAP}'
OF='Korean officials in red and blue round collar robes and black caps with flat side wings'
WH='Korean villagers in plain white cotton clothes with topknots and headbands'
KG='a gentle handsome Korean king in his thirties '+K
NB='Korean noblemen in fine silk robes with topknots and soft black gauze indoor caps'
CO='a black gauze cap with flat side wings'
JG='a breathtakingly handsome young Korean official in his thirties with clear eyes in a bright blue round collar robe with an embroidered crane square on the chest and '+CO
YS='a tall handsome but fierce Korean king in his twenties '+K
SC='Korean scholars in plain white and pale blue robes with topknots and black cloth caps'
LADY='elegant Joseon court dress with a long silk jacket and wide skirt, black hair in a neat low braided bun with a jade hairpin'
S={
'01':('loud rich banquet in a grand mansion garden, fat old Korean ministers in red silk robes laughing over tables full of food, servants carrying silk rolls and treasure boxes, one minister proudly raising a golden medal plate, lanterns and a lotus pond',DAY),
'02':('drone view of endless golden rice fields, a rich old minister in a red silk robe standing on a pavilion and stretching both arms toward all the land as if to say it is mine, dozens of farmers in white bowing in the fields, long lines of ox carts with rice sacks',DAY),
'03':(f'peaceful bright country scene, {SC} reading books under a big old tree beside rice fields, one walking behind an ox with a book in his hand, thatched cottages and green hills',DAY),
'04':('warm scene in a small country study hall, an old wise teacher with a white beard handing a thick old book with both hands to a kneeling young scholar, rows of scholars waiting behind him, plum blossoms outside the open doors, mountains',DAY),
'05':('bright palace courtyard scene, a kind old Korean scholar with a white beard in a blue official robe leading a line of young scholars in pale blue robes up the stone stair toward a red throne hall, officials turning around in surprise, spring flowers',DAY),
'06':('dramatic debate scene seen from the side in a palace hall, three young officials in blue robes stepping forward and pointing at a fat old minister in a red silk robe who drops his fan and turns red, papers with long lists in their hands',DAY),
'07':(f'symbolic stormy scene on a palace stair, a violent wind throwing black hats, books and white papers into the sky, {SC} covering their faces and holding on to each other, dark clouds with a strip of golden sunlight',DAY),
'08':(f'dramatic scene in a dark red throne hall, {YS} sweeping a whole pile of letters off the table with his sleeve, papers flying everywhere, frightened officials in blue pressing their foreheads to the floor, seen from the side','strong warm sunlight through tall doors'),
'09':(f'heroic scene in a palace courtyard, {JG} striding forward with a long white scroll unrolling in the wind from his raised hand, young officials running behind him with determined faces, low angle',DAY),
'10':('clear symbolic drone view of a palace courtyard split in the middle, a big crowd of Korean officials in blue robes walking away to the right and a big crowd in red robes walking away to the left, one empty wooden chair standing alone in the middle',DAY),
'11':('quiet secret scene in a wooden archive room, a young serious Korean historian official in a blue robe writing on long paper with a brush, looking over his shoulder, shelves full of old books, sunbeams with dust',DAY),
'12':('close touching scene, a young Korean historian official in a blue robe carefully copying an old letter from his white bearded teacher into a big open history book, a soft see through image of the smiling old teacher standing behind him in light',NIGHT),
'13':('sad beautiful scene at a wide misty river, an ancient young Chinese style emperor in white robes standing alone on a small boat looking back, on the river bank an old Korean scholar writing a poem with tears, reeds and pale sunrise',DAY),
'14':('tense scene in a palace hall seen from the side, a sly old minister in a red silk robe on his knees holding up an open history book with both hands and pointing at one page, other red robed ministers whispering behind their sleeves, a blue robed young historian turning pale in the doorway',DAY),
'15':('heartbreaking scene, a breathtakingly beautiful Korean queen in her twenties in plain white silk clothes walking out alone through a huge red palace gate, one hand holding a white silk handkerchief, court ladies bowing and crying behind her, falling petals, black hair in a neat low braided bun','F'),
'16':(f'powerful emotional scene at night, {YS} kneeling on the floor and pressing an old white silk handkerchief to his face, candles blown sideways, shadows of terrified old ministers in red and young officials in blue all backing away together on both sides',NIGHT),
'17':('thrilling night scene, a column of Korean generals and officials with hundreds of torches rushing through an open palace gate, horses, flags in the wind, a big full moon above the tiled roofs',NIGHT),
'18':(f'bright morning coronation scene, a surprised gentle young Korean king {K} being led by the arms up the throne hall stair by cheering generals and ministers, long lines of officials throwing up their arms, sunrise light',DAY),
'19':(f'warm scene in a palace garden pavilion, {KG} pouring tea for {JG}, the two leaning over one open book and talking eagerly, old red robed ministers watching jealously from far behind a tree',DAY),
'20':(f'lively scene in a palace courtyard, {JG} welcoming a line of plain country scholars in white robes with simple bundles on their backs, a clerk reading recommendation letters, scholars smiling in surprise at the big palace',DAY),
'21':('clear scene of closing an old shrine, officials in blue robes carrying out bronze incense pots, star flags and painted wooden altars from a red shrine hall, two surprised old priests in pale yellow robes with tall hats standing at the gate, smoke of incense fading',DAY),
'22':('heartwarming wide village scene, a handsome young scholar in a pale blue robe reading a small book aloud under a big old tree, villagers in white cotton clothes of all ages listening, others helping to carry an old man over a stream and repairing a neighbour house',DAY),
'23':(f'dramatic funny scene in a palace hall, {JG} drawing a long brush line across a huge hanging list of names, fat old ministers in red silk robes in a row whose golden medal plates are being taken off their belts by clerks, their mouths wide open in shock',DAY),
'24':('dark comic scene in a secret back room, five angry old ministers in red silk robes around one candle grinding their teeth and bending their heads together, one breaking a wooden brush in his hand, big shadows on the paper wall',NIGHT),
'25':('mysterious night garden scene, a pretty young court lady in her twenties in a green silk jacket and dark blue skirt with a neat braided bun painting honey on a big green leaf with a thin brush, tiny caterpillars crawling on the leaf, a sly old minister in red watching from behind a rock, lanterns','F'),
'26':('macro view in a sunny palace garden, a big green mulberry leaf with holes eaten by small caterpillars held up against the sunlight by a shocked pretty Korean court lady in her twenties, blurred palace roof behind, sunlight shining through the holes of the leaf','F'),
'27':('sad snowy scene, a calm handsome young Korean official in plain white clothes with a topknot walking away on a snowy mountain road between two guards, looking back once, crying students in white bowing deeply in the snow, a far palace roof',DAY),
'28':('clear symbolic scene, two rich Korean ministers in splendid silk robes, one in red and one in dark purple, pulling the same golden throne chair from both sides with all their strength, their followers pulling behind them like a rope game, a young king watching helplessly from the stair',DAY),
'29':('tense face to face scene in a rainy palace courtyard, on the left a proud middle aged minister in a red silk robe with his followers holding umbrellas, on the right a sly middle aged minister in a dark purple silk robe with his followers, staring at each other from close distance, side view',DAY),
'30':('dramatic scene in a throne hall, a sly minister in a dark purple silk robe laughing with open arms in the middle, behind a thin bamboo curtain the shape of a powerful queen mother in a golden silk dress, on the floor many scattered black official hats, sad scholars in white led out of the door',DAY),
'31':(f'inspiring winter scene, {SC} walking uphill together through deep snow and strong wind with books held to their chests, helping one who fell to stand up, a tall green pine tree and a bright sunrise ahead',DAY),
'32':('beautiful morning scene at a Confucian academy with an open wooden lecture hall, a teacher with a grey beard teaching with a pointing stick, twenty scholars in white robes and black cloth caps reading in chorus, red pine trees and a clear stream',DAY),
'33':('lively village meeting under a huge old tree, a scholar in a pale blue robe reading village promises from a long paper, farmers in white cotton clothes nodding and shaking hands, two men who had a quarrel hugging each other, others sharing rice bowls',DAY),
'34':('building scene in a pine forest by a stream, a kind middle aged Korean official in a red round collar robe with rolled up sleeves lifting a wooden pillar together with scholars and carpenters, the first academy hall with a new tiled roof half finished',DAY),
'35':('proud ceremony scene, scholars and an official in a blue robe lifting a big blank black wooden sign board with a gold frame up to the front of an academy hall with ropes and ladders, a white bearded great scholar smiling below, books piled as royal gifts',DAY),
'36':(f'majestic bright scene, big red palace doors opening wide and hundreds of {SC} walking in with books through golden sunlight, fat old red robed ministers leaving through a small side door in the corner, drone view',DAY),
'37':('funny clear scene in a palace office, one young low ranking Korean official in a blue robe sitting at a simple desk with a big seal box, a long line of rich old high ministers in red silk robes bowing to him politely with smiles',DAY),
'38':('clear scene in an office, a young official in a blue robe putting small wooden name tags one by one on a big wall board, three candidates in blue robes watching with sweating faces, a small quarrel at the door between two men who both want his chair',DAY),
'39':('heated debate scene in a round palace hall, older officials in red robes on the left making a calming gesture with their hands, younger officials in blue robes on the right standing up and hitting the table, papers in the air, seen from above',DAY),
'40':('bright morning scene on the east side of an old walled capital with the rising sun, a confident handsome young Korean official in a blue robe walking out of a modest tiled house, a crowd of young officials in blue gathering behind him, long golden light',DAY),
'41':('sunset scene on the west side of an old walled capital with the low orange sun behind the mountain, a dignified older Korean official in a red robe standing at the gate of a grand tiled mansion, a group of older officials in red gathering around him',DAY),
'42':(f'beautiful mountain valley scene with a small academy by a river, a gentle great old scholar with a long white beard walking and teaching along the stream, a long line of young {SC} following him and writing, green pine cliffs',DAY),
'43':('calm scene in a riverside pavilion, two great middle aged Korean scholars in white robes and tall black horsehair hats talking over one open book and laughing, young students around them listening, wide blue river and willow trees',DAY),
'44':(f'symbolic drone view of a crowd of Korean officials in blue robes at a fork of a mountain road, half of them turning to a sunny green southern valley and half turning to a snowy northern mountain, two leaders waving goodbye to each other',DAY),
'45':('hopeful golden scene on a wide wooden floor, a red robed older official and a blue robed younger official who had been arguing now pouring tea for each other and laughing, scholars of both sides sitting together in one big circle, sunbeams',DAY),
'46':(f'close heroic view, {JG} standing in a swirl of big green leaves and golden sunbeams in a palace garden, holding a long white scroll to his chest, looking straight at the viewer with strong shining eyes, robe and leaves flying in the wind','D*'),
'47':(f'epic wide view, four black storm clouds over an old palace breaking apart and big sunbeams falling on a small group of {SC} standing on a cliff with books and robes in the wind, seen from behind',DAY)}
S['23s']=('funny clear scene in a palace hall seen from the side, a clerk in a blue robe pulling a big golden medal plate out of the hands of a fat old minister in a red silk robe who holds on to it with all his strength, two more old ministers in red already empty handed and crying behind him, on the wall a long white paper list with thick black lines painted across it',DAY)
S['35s']=('festive wide scene seen from the side, two carpenters on tall wooden ladders hanging a long dark lacquered wooden nameplate under the tiled roof eaves of a Korean Confucian academy, scholars in white robes and wide black horsehair hats below pointing up and cheering, a royal messenger in a red robe with bundles of old books as gifts in the courtyard, pine trees',DAY)
S['38s']=('wide scene seen from the side in a palace office, a young official in a blue robe and black winged gauze hat sitting on the floor at a low desk handing an appointment scroll to an official kneeling in front of him, a long line of other hopeful officials in blue robes and black winged gauze hats waiting behind, two of them pushing each other',DAY)
REF='https://cdn.midjourney.com/0892dd26-1d40-4ee0-8149-6f9c8e678c35/0_3.png '
D={}
for k,(t,l) in S.items():
    x=C+t+T%({'F':DAY,'D*':DAY}.get(l,l),' --s 250' if '*' in l else '',', selfie' if '*' in l else '')
    if l=='F': x=x.replace('Korean men with neat topknots','Korean people with '+LADY+' for the women')
    D['h13_'+k]=x
json.dump(D,open('mj_13.json','w'),indent=1)
b='war |battle|kill|blood|sword|weapon|burn|attack|enemy|conquer|invad|child|boys|explosi|slave|naked|bare|dead|poison|execut'.split('|')
print(len(D),[(k,x) for k,v in D.items() for x in b if x in v.lower()])
