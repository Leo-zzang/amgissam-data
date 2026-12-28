# 19곡 흥선 대원군 그림 문장(미드저니 v7, Relax, 16:9). 필터에 걸릴 말(싸움·대포·칼·불·죽음)은 처음부터 쓰지 않고 상징 장면으로 그린다.
import json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P0='cinematic film still, wide shot, full scene, '
E0=', everyone busy in the middle of the action and nobody looks at the camera, Korean men with neat topknots, light skin and East Asian faces, bright sunlight, vivid clear colors, sharp rich detail, museum accurate Korean costume reconstruction, 1860s Joseon dynasty Korea --ar 16:9 --style raw --v 7 --no text, letters, Chinese hanfu, Manchu queue, beaded crown, european castle, short hair, bowl cut, bangs, modern haircut'
DW='Heungseon Daewongun, a small sharp eyed Korean regent in his mid forties with a thin black beard in a deep purple silk robe and a tall black horsehair hat,'
KR='a deep red silk robe with a round gold dragon emblem on the chest and a black silk cap with two small upright wings at the back'
OF='Korean officials in red and blue round collar robes and black gauze hats with flat side wings'
YB='Korean noblemen in white robes and wide black horsehair hats'
VIL='Korean farmers in plain white cotton clothes with topknots and white headbands'
KS='Korean guards in dark blue uniforms and black felt hats with red tassels'
FR='French sailors of the 1860s in dark blue jackets and white trousers'
S={
'01':'a palace throne hall, a young adult new king in '+KR+' sits on a high red throne while '+DW+' stands close beside him, rows of officials bow deeply',
'02':DW+' walks alone with long steps through a huge open palace gate toward the sunrise, his robe flies in the wind, officials step aside, low angle',
'03':'proud old '+YB+' leave a big tile roofed mansion with their servants carrying heavy chests, palace officials close the gate behind them',
'04':DW+' hands an official black gauze hat to a surprised poor scholar in a patched white robe in a palace yard, other scholars wait in line',
'05':OF+' carry tables and bookshelves out of an old government hall and close its heavy wooden doors, autumn leaves on the steps',
'06':'two grand palace halls side by side, on the left '+OF+' discuss papers, on the right Korean generals in blue armor robes study a map, seen from above',
'07':'a bright palace library, many scholars copy and bind a huge new law book, stacks of blue covered books, sunbeams and dust',
'08':KS+' close the wooden gate of a small mountain shrine with a long beam, '+YB+' beg with raised hands, pine forest',
'09':'workers take down the tile roof of a Confucian academy, tiles slide down in dust, farmers clap in front, '+YB+' cry in the yard',
'10':'hundreds of '+YB+' kneel in rows in front of a huge palace gate in protest with long white paper scrolls on the ground, drone view',
'11':'inside a Confucian academy greedy '+YB+' feast at tables full of food while poor '+VIL+' carry in rice sacks, before the reform',
'12':'one quiet old Confucian academy with a tile roof stands safe among green mountains and a river, scholars read under a big tree, golden light, drone view',
'13':'a Korean nobleman in a white robe and wide black horsehair hat unwillingly hands a roll of white cotton cloth to a tax clerk while farmers behind him giggle, village yard, humorous',
'14':'a long tax line in a village where rich noblemen in silk robes and poor farmers in white cotton stand mixed in the same line, each with a roll of cloth, a clerk counts',
'15':'villagers open a wooden village granary together and share rice with a big wooden measure, an old village leader writes in a book, happy faces, morning sun',
'16':OF+' measure a hidden green rice field in a mountain valley with long ropes and poles, an embarrassed rich landowner hides behind a tree, humorous',
'17':'the overgrown empty stone foundations of an old palace with weeds and broken pillars in moonlight, a lone fox walks by, behind it the city of Hanyang and mountains',
'18':'gigantic construction site of a Korean royal palace, thousands of workers in white raise a huge red wooden pillar with ropes and pulleys, dust and sun, epic drone view',
'19':DW+' unrolls a large palace plan on a wooden table at a palace construction site, carpenters and stone masons gather around him',
'20':'rows of workers push a giant granite block on wooden rollers toward a palace gate, singing and pulling thick ropes, low angle',
'21':'a rich family in silk clothes unwillingly drops strings of brass coins into a huge wooden donation chest in front of '+OF+', long line behind them',
'22':'a mint workshop, craftsmen pour glowing melted brass into coin molds, big round brass coins with square holes pile up like a hill, sparks and steam',
'23':'extreme close up of one very big round brass coin with a square hole next to a hundred tiny coins on a wooden market table, a merchant scratches his head',
'24':'a chaotic Joseon market, a housewife pays a whole basket of brass coins for one small bag of rice, the merchant shrugs, shocked people around, comic',
'25':'tired '+VIL+' march out of their village with shovels and back carriers to work at a palace site, wives and mothers wave goodbye at dawn',
'26':'woodcutters cut tall pine trees around a noble family grave mound on a hill, '+YB+' run up the hill and wave their sleeves in anger',
'27':'the finished magnificent Gyeongbokgung palace main hall Geunjeongjeon on its two level stone terrace with blue mountains behind, hundreds of officials stand in rows, sunrise, drone view',
'28':'a French priest with a long brown beard in a Korean white mourning robe and a wide bamboo hat prays with Korean villagers in a small candle lit thatched room at night',
'29':'a steep cliff over the Han river at red dusk, a wooden rosary and a small wooden cross lie on the rock, white cranes fly away, melancholy',
'30':'families in white cotton clothes hide in a deep forest cave with candles and pray together in silence, worried faces, soft light',
'31':'a black 1860s American merchant schooner with two masts and a smoking funnel sails up the wide Daedong river, crowds of Koreans in white watch from the walls of Pyongyang',
'32':'Park Gyu-su, a dignified old Korean governor with a white beard in a red official robe and a black gauze hat stands on a river wall and points at the river, townspeople pull many small boats full of dry straw',
'33':'seven grey 1860s French steam ships with masts and smoke near the coast of Ganghwa island, Korean fishermen in white point at them from the beach',
'34':FR+' climb out of rowing boats on a muddy island beach in the morning fog, a Korean stone gate with a tile roof on the hill above',
'35':'Korean hunters in white cotton clothes and brown fur hats wait silently behind the stone wall of a mountain fortress gate, a brave commander in blue raises his hand, autumn forest',
'36':'Yang Heon-su, a brave Korean commander in his fifties with a grey beard in a dark blue robe and a black felt hat with red tassel leads hunters in small boats across a dark strait at night under the moon',
'37':FR+' hurry back down a mountain path in autumn leaves, cheerful Korean hunters wave and shout from the fortress gate above',
'38':FR+' carry beautiful old green silk covered royal books and wooden chests out of a small Korean palace library to a boat, scattered pages in the wind',
'39':'close shot of an open old Korean royal ceremony book with colorful painted procession of tiny officials and horses, a white gloved hand turns the page, dark museum light',
'40':'a German merchant with a mustache in a brown coat and top hat holds a lantern and a shovel on a grassy royal grave mound at night, his helpers dig in panic, sea fog, comic adventure',
'41':'angry Korean villagers with torches run up a hill at night, a German merchant in a top hat and his helpers run away to a steam boat on the beach, comic',
'42':DW+' jumps up from his desk with a very angry face and points forward, papers fly, frightened officials bow low, dramatic side light',
'43':'five big 1870s American naval steam ships with tall masts anchor in front of green Ganghwa island, small white landing boats row to the shore in a line, drone view',
'44':'General Eo Jae-yeon, a heroic Korean general in his late forties with a black beard in blue scale armor and a round iron helmet with a red plume stands on a coastal stone fortress wall, his men in thick white padded cotton armor behind him, a huge yellow flag flies in the wind, sea behind',
'45':'a huge torn yellow square Korean general flag flies alone over a quiet stone coastal fortress at sunset, sea wind, dramatic clouds',
'46':'stone masons set up a tall grey stone monument in the middle of a busy Jongno street in Hanyang with ropes, crowds in white watch, '+DW+' nods',
'47':'a tall grey stone monument at a coastal village road, Korean villagers look at it, a foreign steam ship turns away far on the horizon, golden evening',
'48':'giant wooden gates of a Korean fortress close slowly while a bright modern world of steam trains and ships shines through the narrow gap, a young scholar looks back at the light, symbolic',
'49':'a wise Korean grandfather in a white robe and black horsehair hat teaches young adult students with a globe on the wooden floor of a sunny tile roofed house, open doors to green mountains',
'50':'epic low angle, '+DW+' stands on the high stone terrace of Gyeongbokgung palace, his purple robe and long sleeves fly in the wind, thousands of officials in red and blue bow behind him, golden sunrise, dramatic clouds',
}
BAN=r'\b(war|battle|attack|invade|kill|dead|death|blood|gun|rifle|cannon|sword|weapon|execut\w*|slave|burn\w*|fire|bomb|riot|corpse|child|children|boy|girl|kid)\b'
O={}
for k,t in S.items():
    p=P0+t+E0
    m=re.findall(BAN,p,re.I)
    if m: print('금지어',k,m)
    O['h19_'+k]=p
json.dump(O,open('mj_19.json','w'),ensure_ascii=False,indent=0);print(len(O),max(map(len,O.values())))
