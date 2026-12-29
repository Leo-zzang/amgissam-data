# 12곡 신하 옷을 조선식으로 다시(12-29 형님). 근거: 신숙주 초상(15세기 녹색 단령·흉배·사모), 브루클린 박물관 한익모 초상(사모·단령·띠).
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SA="every official wears an authentic Joseon Korean samo hat (a stiff black two-step rounded cap with two flat oval black wings pointing sideways at the back), a plain solid color round-neck Joseon danryeong robe with wide sleeves and a small white inner collar at the neck, one square embroidered crane badge on the chest and a stiff belt with square plaques, like a real Joseon official portrait"
KI="the Korean king wears an authentic Joseon red gonryongpo robe with a round gold dragon badge on the chest and shoulders and a black ikseongwan cap with two small wings standing up at the back"
YU="Joseon scholars wear plain white or pale jade robes with straight white collars and black horsehair gat hats with wide flat brims or black cloth scholar caps, all hair hidden"
CO="commoners wear plain white cotton jackets and trousers and white cloth headbands"
T="candid action moment from a big budget Korean historical film, handsome Korean faces, bright natural sunlight, vivid clear colors, sharp photorealistic detail, tiled Joseon palace architecture"
N="--no text, letters, Chinese hanfu, Ming dynasty, crossed collar robe on officials, wuxia, hair bun, long hair, tall cone hat"
S={
'01':"three old white-bearded state ministers in deep red robes sit close around a low wooden table in a palace hall, lean in and talk seriously over one paper. "+SA,
'03':"a cheerful handsome young official in a red robe points at a long wooden wall board full of name tablets, newly chosen young officials around him cheer and hug. "+SA,
'04':"officials in blue robes measure golden rice with a wooden box and write in account books beside high piles of straw rice sacks, one official pours the grain. "+SA,
'05':"officials in red robes bow and welcome foreign guests who walk over a long red carpet in a palace yard, red parasols and willow trees, slightly high side view. "+SA,
'07':"a stern judge in a red robe sits on the raised wooden porch of a government office and points forward, two men in white kneel in the yard seen from behind. "+SA+". "+CO,
'09':"a brave handsome young official in a blue robe steps out of a row of officials and raises a paper scroll high with both arms in a sunny palace yard, low angle. "+SA,
'11':"funny scene, three handsome young royal secretaries in bright blue robes run through a palace corridor toward the viewer with arms full of paper scrolls, papers fly in the air. "+SA,
'13':"three handsome officials, one in a red robe, one in a blue robe, one in a green robe, walk side by side down wide palace steps toward the viewer with papers in their hands, wind moves their sleeves. "+SA,
'14':"the king speaks and points while two handsome young royal secretaries in blue robes next to him write down every word with brushes on long paper, palace room with sunlight from paper windows. "+KI+". "+SA,
'15':"night trial in a palace yard lit by torches, a stern judge in a red robe stands on the steps, a guilty official in a white robe without a hat bows low on a straw mat seen from behind. "+SA,
'16':"a sharp eyed handsome inspector in a blue robe raises a round paper lantern in a dark storehouse and catches a shocked fat official in a red robe hugging a chest full of silver bars, wide open eyes. "+SA,
'17':"a brave old official in a blue robe holds out both palms and says no, the king beside him holds his forehead with one hand with a troubled face, officials watch in the background, palace yard. "+KI+". "+SA,
'18':"a wise official in a dark green robe opens a big old book and explains with one raised finger, the king leans in and listens, library full of books, warm candle light. "+KI+". "+SA,
'19':"funny scene, one greedy official in a purple robe tries to grab a big golden royal seal box on a table, three officials in red, blue and green robes hold his arms and stop him together. "+SA,
'21':"historians in blue robes write with brushes in a sunny archive room with high shelves of old books and long sheets of paper, one of them looks up, low side view. "+SA,
'27':"a smiling town magistrate in a blue robe sits on the porch of a country office, on his left officials count tax rice sacks, on his right soldiers with spears line up, village people wait. "+SA+". "+CO,
'28':"a local clerk in a plain grey robe and a small black square cap writes in a thick account book on a wooden porch, his father and his young adult son in the same clothes help him with papers. ",
}
D={k:f"wide cinematic film still, {v}. {T} --ar 16:9 --style raw --v 8.1 {N}" for k,v in S.items()}
S2={
'29':"a proud town magistrate in a blue robe walks down the steps of a country office, a local clerk in a plain grey robe and a small black square cap bows deeply before him, other clerks watch from the side. "+SA,
'30':"five country gentlemen sit in a circle on a wooden floor hall and discuss a paper, one of them points outside to the village, pine trees behind. "+YU,
'34':"young adult students read books by lamp light at long low tables at night, one student rubs his tired eyes and another laughs, wooden hall with paper doors. "+YU,
'36':"a strikingly handsome young adult first place winner of the state exam rides a white horse toward the viewer and smiles, he wears a green round-neck Joseon danryeong robe, a black samo hat with two oval wings decorated with two long thin stems of colorful paper flowers arching over his head, pink petals rain down, cheering crowd in white clothes and black gat hats",
'38':"three court astronomers around a big bronze celestial globe in a palace yard, one in a red robe turns the rings, one in a blue robe takes notes, one in a green robe points to the sky. "+SA,
'40':"a rich old minister in a purple robe pushes his spoiled young adult son toward a palace gate with a sack of gifts, a strict gate official in a red robe blocks them with one open palm. "+SA,
'41':"a kind official in a blue robe finds a wise poor scholar who works in a vegetable field and gives him a letter with both hands, the scholar is surprised, thatched house behind. "+SA+". The poor scholar wears a plain white cotton robe and a black gat hat",
'45':"side view of a village road, a gentleman in a white robe and a black gat hat rides a donkey, a farmer in white cotton jacket and trousers and a white headband greets him with a bow, market behind",
'46':"four different people of Joseon walk in one line on a sunny village road, a gentleman in a white robe and black gat hat, an interpreter in a pale blue robe and black gat hat, a farmer in white cotton clothes with a rice sack on an ox, a servant in plain brown cotton clothes with firewood on a wooden back frame",
'48':"three officials in green, blue and red robes speak out loudly at the same time with open mouths and raised hands toward the throne side, front view, funny brave faces, palace hall. "+SA,
'50':"officials in red and blue robes and village people in white cotton clothes pull one thick straw rope together in a big tug of war and laugh, dust flies, village behind. "+SA+". "+CO,
}
D.update({k:f"wide cinematic film still, {v}. {T} --ar 16:9 --style raw --v 8.1 {N}" for k,v in S2.items()})
json.dump(D,open('mj_12r8.json','w'),indent=1);print(len(D),max(map(len,D.values())))
