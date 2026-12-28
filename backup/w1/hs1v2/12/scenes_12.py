# 12곡 장면 문장 → mj_12.json. 키 h12_번호. 조선 초기 복식(왕 붉은 곤룡포·익선관, 태조만 푸른 곤룡포, 관리 단령·사모, 백성 흰 무명옷·상투).
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C='cinematic film still, '
T=', everyone caught in the middle of the action, Korean men with neat topknots, light skin and East Asian faces, %s, vivid clear colors, sharp rich detail, museum accurate Korean costume reconstruction, 15th century early Joseon dynasty Korea --ar 16:9 --style raw --v 7%s --no text, letters, Chinese hanfu, Manchu queue, beaded crown, european castle, short hair, bowl cut, bangs, modern haircut%s'
DAY='bright sunlight';NIGHT='luminous warm light with clear visible faces'
CAP='a black silk cap with two small upright wings at the back'
K='in a deep red silk robe with a round gold dragon emblem on the chest and '+CAP
TJ=f'a tall strong Korean king in his fifties with a grey beard in a deep blue silk robe with a round gold dragon emblem on the chest and {CAP}'
OF='Korean officials in red and blue round collar robes and black caps with flat side wings'
WH='Korean villagers in plain white cotton clothes with topknots and headbands'
KG='a gentle handsome Korean king in his thirties '+K
NB='Korean noblemen in fine silk robes with topknots and soft black gauze indoor caps'
S={
'01':(f'warm lively scene from slightly above, three wise old white bearded ministers in red round collar robes and black caps with flat side wings sitting around one low round table, talking with hands and all pressing their palms on the same big sheet of paper, sunlight through paper doors',DAY),
'02':('wide high view down a grand ancient Korean avenue in front of a palace gate, three long tiled office buildings on the left and three on the right, hundreds of officials in red and blue robes hurrying in and out with scrolls and boxes',DAY),
'03':('funny lively scene in a government office, a strict official in a red robe pointing at one happy young man in a long line of nervous candidates in white clothes, a clerk hanging name tags on a big wooden board',DAY),
'04':('busy storehouse yard, officials in blue robes counting with bamboo counting sticks, farmers pouring golden rice from sacks into big square wooden boxes, mountains of rice sacks behind',DAY),
'05':('splendid outdoor palace ceremony, Korean officials in red robes welcoming foreign envoys on a carpeted stone terrace with gift boxes and open umbrellas, rows of examinees in white writing on mats in the background',DAY),
'06':('dynamic scene on a stone fortress wall, a strong handsome Korean general in dark scale armor and a round helmet raising his arm, rows of soldiers in padded armor drilling with tall flags in the yard below, wind and dust',DAY),
'07':('dramatic court scene in an open wooden office hall, a stern judge official in a red robe leaning forward over a low desk and pointing down, a frightened thief in torn white clothes kneeling in the sandy yard with a stolen silver jar in front of him, guards with long wooden staffs',DAY),
'08':('lively building site by a clear river, workers in white cotton clothes raising a big stone arch bridge with ropes and wooden frames, carpenters lifting roof beams of a new house, an official in a blue robe holding a building plan',DAY),
'09':(f'heroic close view, a brave breathtakingly handsome young Korean official in his twenties in a blue round collar robe and a black cap with flat side wings kneeling in the rain before a palace gate holding up a white letter with both hands, looking up straight at the viewer, golden light breaking through the clouds','D*'),
'10':('majestic drone view of a huge palace courtyard, hundreds of Korean officials in red and blue robes bowing at the same time in perfect rows toward the king on the high terrace of a great hall, incense smoke, blue mountains behind',DAY),
'11':(f'funny speedy scene in a palace corridor, a young secretary official in a blue robe running at full speed with a tall wobbling pile of royal letters in his arms, letters flying behind him, {KG} waving from the doorway',DAY),
'12':(f'fast night scene, royal officers in dark red robes and round black hats bursting through the wooden gate of a grand mansion with torches, a startled nobleman conspirator in purple silk dropping a secret letter',NIGHT),
'13':(f'three proud Korean officials in blue, red and green round collar robes and black caps with flat side wings striding side by side up a palace stair, each lifting an open book or letter, wind in their sleeves, seen from a low angle',DAY),
'14':(f'warm close scene in a royal chamber, {KG} whispering behind his hand to a young secretary official in a blue robe who writes very fast with a brush, five more secretaries lined up behind waiting for letters',DAY),
'15':('tense scene in an open yard at dusk, a rich corrupt minister in a fine red silk robe kneeling on a straw mat with his black hat lying beside him, a stern royal judge official standing on the wooden porch above reading a long scroll aloud, torches and guards with long wooden staffs',NIGHT),
'16':('funny detective scene, a sharp eyed inspector official in a blue robe peeking around a wooden pillar while a greedy fat official in a red robe secretly hides silver bars and silk under his robe, side view',DAY),
'17':(f'dramatic funny scene in a throne hall, a stubborn old official with a white beard in a blue robe lying flat with his arms spread to block the way of {KG}, the king holding his forehead, shocked officials around',DAY),
'18':(f'quiet warm evening lesson, {KG} and a kind scholar official in a blue robe sitting face to face at a low table with a big open book between them, the scholar explaining with raised finger, the king nodding, candles, wall of old books',NIGHT),
'19':('powerful scene, three officials in blue, red and green robes together holding back a huge heavy wooden door with their shoulders while a greedy minister in a gold and purple silk robe tries to push through from the other side',DAY),
'20':('lively view over an old walled capital city, night watchmen and officials in blue robes sweeping a wide market street, guiding ox carts and repairing a gutter, thousands of tiled roofs and a big city gate behind',DAY),
'21':('calm bright scene in a wooden archive hall, serious historian officials in blue robes writing on long paper with brushes, others drying hundreds of open old books in the sunlight and wind on the wooden floor',DAY),
'22':('beautiful autumn scene, a big wooden lecture hall under two giant golden ginkgo trees, a hundred young men scholars in pale blue robes and black cloth caps sitting on mats in the yard reading aloud, golden leaves raining down',DAY),
'23':('charming scene at a small country school hall with a tiled roof among green hills, an old teacher with a white beard pointing at a hanging scroll, village young men in white robes repeating after him, one dozing off',DAY),
'24':('epic drone view of a long parade of a Korean governor riding in an open palanquin through green mountain country, flags, musicians, soldiers and officials, a big walled provincial town and eight winding roads spreading into the distance',DAY),
'25':('cheerful wide scene at a palace gate in the morning, dozens of new magistrates in blue robes on horses galloping out in all directions on many roads at the same time, waving goodbye, dust in golden light',DAY),
'26':('funny clear scene at a crossroads with a wooden village gate, a magistrate in a blue robe on a horse sadly turning away while his old mother and relatives in white cotton clothes wave from their home village, an officer pointing him to a far road',DAY),
'27':('clear busy scene on the wooden porch of a local government office, one tired magistrate in a blue robe in the middle, on his left farmers bringing rice sacks, on his right two villagers arguing loudly, in front of him soldiers saluting',DAY),
'28':('funny scene in a local office yard, a magistrate in a blue robe sitting on the porch giving orders with a fan, six busy local clerks in plain pale robes and small black hats running around with record books, brushes and keys',DAY),
'29':('contrast scene, a once proud local chief in faded old silk bowing low before a young magistrate in a blue robe on a high porch, an empty big old house behind him with a broken gate',DAY),
'30':(f'lively meeting in a country hall with an open wooden floor, {NB} with white beards sitting in a circle, one handing advice on paper to a young magistrate in a blue robe, another watching him with narrowed eyes',DAY),
'31':('heartwarming village scene, neighbours in white cotton clothes repairing the thatched roof of a poor old grandmother together, passing straw bundles hand to hand, one man reading a promise paper aloud under a big old tree',DAY),
'32':('beautiful view of a Confucian academy with tiled roofs by a clear stream and tall red pine trees, scholars in white robes and black cloth caps discussing and reading on the open wooden floor of the lecture hall, morning mist',DAY),
'33':('joyful scene at a public notice wall, young Korean men scholars in pale robes with topknots cheering and jumping, two friends hugging, one lifted on shoulders holding a white certificate paper up in the air',DAY),
'34':('funny touching night scene in a small dormitory room, tired young men scholars in white robes studying by candle light, one fast asleep with his face on an open book, piles of books, snow outside the window',NIGHT),
'35':('huge drone view of a palace courtyard filled with hundreds of examinees in white robes sitting on straw mats in exact rows writing on long paper, big white sun tents, officials in blue walking between the rows',DAY),
'36':(f'glorious parade scene, a breathtakingly handsome young Korean man in his twenties in a green silk robe and a black cap decorated with tall paper flowers riding a white horse through a cheering crowd, petals raining down, looking at the viewer with a bright smile','D*'),
'37':('dynamic action view, a strong handsome Korean man in a blue military robe on a galloping horse at full speed drawing a long bow toward a round target, dust flying, judges and a cheering crowd on a stand behind',DAY),
'38':('fascinating workshop scene, on the left a doctor in a pale robe feeling the pulse of a patient, on the right an astronomer turning a big bronze globe of the stars, in the middle an interpreter talking with two foreign merchants',DAY),
'39':('warm scene in an old medicine house, a kind Korean doctor in a pale robe checking the pulse of a sick farmer, hundreds of small wooden herb drawers behind, assistants grinding herbs, steam from clay pots in sunbeams',DAY),
'40':('funny clear scene at a palace office gate, a spoiled young nobleman in fancy silk proudly pointing at the portrait of his grandfather, a strict official in a blue robe stopping him with an open palm, behind him scholars with books walking straight in',DAY),
'41':('gentle scene at a small thatched cottage in the mountains, a royal messenger in a blue robe bowing and offering a letter with both hands to a surprised poor scholar in patched white clothes who is chopping vegetables, villagers smiling',DAY),
'42':('sad beautiful scene, a talented young Korean man in his twenties in plain dark clothes standing outside a closed exam gate in the rain with a rolled paper in his hand, through the gap happy examinees in white robes walking inside',DAY),
'43':('majestic view of a stone beacon platform with five round chimneys on a mountain ridge, one tall column of white smoke rising into the blue morning sky, watchmen feeding straw into the oven, more beacons with smoke on far ridges',DAY),
'44':('spectacular night view, five bright orange fires glowing on five stone chimneys of a mountain beacon, watchmen shouting and running, a chain of tiny lights on far mountain tops leading toward a big city below, starry sky',NIGHT),
'45':('clear lively street scene, on one side a proud nobleman in a white silk robe and black hat on a donkey with a servant, on the other side a farmer and his wife in white cotton clothes bowing very low to the ground, side view',DAY),
'46':('funny clear family portrait in action in a village street, a nobleman reading a book on a porch, a doctor carrying a medicine box, a farmer pushing an ox cart, a servant carrying firewood on an A shaped back frame, all crossing one square at the same moment, seen from above',DAY),
'47':('solemn family ceremony in a wooden hall, an adult eldest son in white robes bowing deeply before a table full of food, fruits and candles, a big ring of storehouse keys on his belt, his younger brothers and sisters standing behind at a distance',DAY),
'48':('clear split scene, on the left officials in green Goryeo robes counting coins and grain with an abacus, on the right three Joseon officials in blue robes and black caps with flat side wings speaking boldly to a king with raised letters',DAY),
'49':('wide drone view of many small villages between green mountains, bright flags with a magistrate on horseback arriving in every single village at the same time, farmers looking up, winding roads connecting them all',DAY),
'50':('hopeful wide scene at golden sunrise, an old minister, a young king in a red dragon robe, a scholar and a farmer pulling one long thick rope together to lift a huge wooden roof beam, laughing, sunbeams through dust',DAY)}
REF='https://cdn.midjourney.com/0892dd26-1d40-4ee0-8149-6f9c8e678c35/0_3.png '
D={}
for k,(t,l) in S.items():
    st='*' in l;D['h12_'+k]=(REF if st else '')+C+t+T%({'N*':NIGHT,'D*':DAY}.get(l,l),' --iw 0.35 --s 250' if st else '',', selfie' if st else '')
json.dump(D,open('mj_12.json','w'),indent=1)
b='war |battle|kill|blood|sword|weapon|burn|attack|enemy|conquer|invad|child|boys|explosi|slave|naked|bare'.split('|')
print(len(D),[(k,x) for k,v in D.items() for x in b if x in v.lower()])
