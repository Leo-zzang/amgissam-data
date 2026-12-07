import json,re
HEAD="all characters are cute 3D vinyl chibi animals, no humans. "
GUIDE=". far in the {side} background, very small: a tiny ginger orange tabby kitten girl in a red beret {a} and a tiny black and white tuxedo kitten boy with brass goggles and green scarf {b}"
TAIL=(", the historical activity fills the frame, photorealistic real-location background, strong chiaroscuro lighting, no text, no letters, no flags"
 " --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/15bfe323-916f-484e-8c85-ae82418a3cf3/0_1.png --ow 3 --ar 16:9 --v 7")
BAN=r'\b(war|battle|attack|invad|conquer|gun|rifle|cannon|sword|bayonet|weapon|blood|kill|dead|death|corpse|massacre|execut|guillotine|slave|chain|whip|opium|drug|burn|fire|bomb|riot|loot|shoot|assassin|violen|nazi|swastika|holocaust|nuclear|atomic|explos|missile|terror|prison|jail|soldier|army|troop|military|black.shirt|dark shirts|toothbrush|side-parted|brown uniform|podium|red banner|pearl harbor|smoke|parading|march toward|suitcase)'
S={'15':[
("01","1945 국제 연합","the United Nations headquarters in New York 1945, delegates of many animal nations in suits taking their seats in a big round assembly hall and signing a charter one by one at a long table","left","handing out pens","carrying papers"),
("02","미국 대 소련, 차가운 대립","a frosty winter chessboard plaza between two grand buildings, a bald eagle statesman in a grey suit and a big brown bear statesman in a fur coat staring at each other across a giant chessboard, icy breath, frost on the pieces","right","holding a cup of cocoa","rubbing paws for warmth"),
("03","자유 진영 · 공산 진영","an aerial view of a big world map laid on a hall floor 1947, animal diplomats in blue coats standing on one half and animal diplomats in grey coats standing on the other half, a white line between them","left","measuring the line","peeking over the line"),
("04","트루먼 독트린 · 마셜 계획","a busy European harbor 1948, cranes unloading huge crates of food, machines and building materials from big American cargo ships, beaver and dog workers rebuilding houses and bridges with cheerful faces","right","carrying a sack of flour","holding a hammer"),
("05","코민포름 · 코메콘","a grand Moscow meeting hall 1949, bear and husky delegates in grey suits sitting around a long table signing trade papers, factory chimneys and onion domes seen through the windows","left","pouring tea from a samovar","stacking papers"),
("06","베를린 봉쇄와 공수","Tempelhof airport in Berlin 1948, big propeller cargo planes landing one after another, dog and cat workers unloading sacks of flour and coal, children animals waving at the sky as tiny candy parachutes float down","right","catching a candy parachute","waving at the plane"),
("07","독일 분단 · 나토 대 바르샤바","a long wooden fence across a German meadow 1949, on one side animals in blue coats forming a circle holding paws, on the other side animals in grey coats forming another circle, both groups glancing across","left","peeking through the fence","holding a lantern"),
("08","1949 중화 인민 공화국","Tiananmen gate in Beijing October 1949, a huge crowd of panda and cat citizens in plain blue clothes gathered in the square, red lanterns hanging, paper confetti","right","holding a red lantern","clapping"),
("09","국민당은 타이완으로","a misty harbor in 1949, crowded old steamships with panda families carrying suitcases and trunks leaving across the strait toward a green island on the horizon","left","carrying a suitcase","waving goodbye"),
("10","1950 6·25 전쟁","a snowy Korean mountain road 1951, a long line of refugee Jindo dog families in white hanbok carrying bundles on their backs crossing a broken iron bridge over a frozen river","right","helping carry a bundle","holding a small puppy's paw"),
("11","1953 정전 협정","a plain wooden hut at Panmunjom 1953, animal delegates in two groups sitting across a long green table signing papers in silence, a quiet hillside outside","left","holding the ink pot","peeking from the doorway"),
("12","1961 베를린 장벽","Berlin 1961, dog and cat construction workers stacking a long concrete wall across a city street, families of animals on both sides reaching their paws over to each other sadly","right","handing a flower over the wall","looking sad"),
("13","쿠바 미사일 위기","a tense night sea near Cuba 1962, a line of grey navy ships blocking cargo ships on the dark ocean, a bald eagle and a brown bear on two phones in two offices sweating nervously, split scene","left","holding a red telephone","wiping sweat"),
("14","베트남 전쟁","a humid Vietnamese jungle river 1968, helicopters far in the misty sky, tiger and monkey villagers in conical hats paddling boats loaded with rice through green rice paddies","right","paddling a little boat","wearing a conical hat"),
("15","1960 아프리카의 해","a joyful African city square 1960, lion, giraffe, zebra and antelope citizens in colorful traditional clothes dancing and cheering at an independence celebration, drums and confetti, a new parliament building","left","playing a drum","dancing"),
("16","식민지를 벗고 독립","a ceremony on a sunny African harbor 1960, an old colonial governor bulldog handing over a big golden key to a proud lion leader in traditional robes, crowds cheering","right","carrying the key box","clapping"),
("17","1955 반둥 회의","the Merdeka building in Bandung Indonesia 1955, delegates of Asia and Africa (orangutan, leopard, panda, camel, lion) in suits and traditional clothes sitting around a long table in a bright hall, shaking paws","left","serving tea","taking notes"),
("18","평화 10원칙 · 비동맹","a beautiful garden of a conference palace 1961, animal leaders of many nations walking together side by side on a long path between two distant groups, a white dove flying above","right","releasing a dove","carrying a bouquet"),
("19","쿠바 혁명","Havana Cuba 1959, a big cheerful crowd of parrots, iguanas and cats in straw hats celebrating in the Malecon seaside street, classic cars, sugar cane trucks","left","holding a straw hat","riding on a classic car"),
("20","냉전과 제3 세계 · 정리","an epic dusk view from space-like height of a globe on a hill, blue-coated animals on one side and grey-coated animals on the other side, many colorful animals of Asia, Africa and Latin America standing in the middle holding paws","right","holding an open history book","waving")],
'16':[
("01","얼음이 녹는다, 냉전의 끝","a frozen river in early spring, ice cracking and melting in warm sunlight, a bald eagle and a brown bear on opposite banks stepping onto the melting ice toward each other cautiously","left","holding a little sun umbrella","pointing at the melting ice"),
("02","1969 닉슨 독트린","a White House style oval office 1969, a bald eagle president in a suit pointing at a big map of Asia while speaking to advisers, tea cups and papers on the desk","right","holding a globe","taking notes"),
("03","핑퐁 외교","a big sports hall in Beijing 1971, panda and eagle table tennis players in colorful jerseys playing a friendly ping-pong match, crowds clapping, a ping-pong ball flying","left","holding a ping-pong paddle","cheering"),
("04","데탕트","a cozy lounge 1972, a bald eagle statesman and a brown bear statesman sitting on a sofa signing an agreement, a big pile of toy rockets being boxed away by workers","right","putting toys into a box","pouring tea"),
("05","서독의 동방 정책","Erfurt in East Germany 1970, a German shepherd chancellor in a coat waving from a hotel window to a crowd of friendly dachshund citizens below","left","waving a hat","holding a candle"),
("06","덩샤오핑의 개혁 개방","Shenzhen 1980, a small panda leader in a grey tunic suit pointing at a model of a modern city, busy construction cranes and new factories rising from fields","right","holding a blueprint","carrying a hard hat"),
("07","검은 고양이 흰 고양이","a bright Chinese farm market 1980s, a black cat and a white cat both proudly catching mice in a grain storehouse, farmers and merchants clapping and selling vegetables","left","holding a basket of vegetables","laughing"),
("08","고르바초프의 개혁 · 개방","a Moscow Kremlin hall 1986, a friendly bear leader in a grey suit opening big wooden doors wide, sunlight streaming in, bear officials reading newspapers curiously","right","opening a window","reading a newspaper"),
("09","동유럽의 민주화","Gdansk shipyard in Poland 1980, crowds of dog and cat dock workers holding paws and singing at the shipyard gate, flowers stuck in the fence, giant ship cranes","left","handing out flowers","singing"),
("10","1989 베를린 장벽 붕괴","the Berlin Wall at night November 1989, joyful animals climbing on top of the concrete wall, hugging and dancing, others chipping pieces off with small hammers, sparkling lights in the sky","right","holding a small hammer","hugging a friend"),
("11","1990 독일 통일","the Brandenburg Gate in Berlin October 1990, a huge happy crowd of dogs and cats celebrating reunification, confetti and balloons, the gate lit up golden","left","holding a balloon","cheering"),
("12","1989 몰타 회담","a ship in a stormy harbor of Malta 1989, a bald eagle leader and a bear leader shaking paws warmly at a table in the ship cabin, waves outside the round windows","right","holding the table steady","pouring coffee"),
("13","1991 소련 해체","the Kremlin in Moscow December 1991 at night, a red banner without symbols being lowered from the flagpole, bear citizens watching quietly in the snow","left","holding a lantern","watching quietly"),
("14","독립 국가 연합","a round table meeting 1991 in a forest lodge, many bear and husky leaders of different new countries sitting in a circle signing an agreement","right","serving soup","carrying papers"),
("15","세계화 시대","a huge modern container harbor at sunset, giant cargo ships and cranes moving colorful containers, airplanes overhead, animals of many countries working together","left","driving a tiny forklift","holding a clipboard"),
("16","세계 무역 기구 WTO","Geneva 1995, a big modern conference hall with animal delegates of many nations in suits raising name cards and voting, translation headphones","right","handing out headphones","raising a card"),
("17","유럽 연합과 유로","Brussels 2002, cheerful animal citizens of many European nations at a market paying with shiny new coins and banknotes, a tall glass building behind","left","counting coins","holding a shopping bag"),
("18","NAFTA · APEC · FTA","a big round table meeting by the Pacific ocean, animal leaders of America, Asia and Oceania (eagle, kangaroo, panda, Shiba Inu, Jindo dog) shaking paws in a ring","right","serving coffee","holding papers"),
("19","빈부 격차의 그림자","a split scene, left side a shiny skyscraper city with rich animals shopping, right side a dusty poor village with thin animals carrying water jars, a long road between them","left","carrying a water jar","sharing bread"),
("20","냉전의 끝과 세계화 · 정리","a bright sunrise over a globe made of flowers on a hill, animals of every nation holding paws in a circle around it, ping-pong balls and broken pieces of a wall on the grass","right","holding an open history book","waving")],
'17':[
("01","모두가 평등하게","a sunny city park festival, animals of every color and kind holding paws in a long line and singing together, picnic blankets and balloons","left","holding a balloon","singing"),
("02","권위에 맞선 젊은이들","a 1960s university lecture hall, young animal students standing up and debating eagerly with an old stern owl professor, books everywhere","right","raising a paw","holding books"),
("03","1968 프랑스 학생 운동","the Latin Quarter in Paris May 1968, crowds of young cat and dog students marching peacefully with blank paper placards and flowers, the Sorbonne behind","left","holding a blank placard","handing out flowers"),
("04","흑인 민권 운동","Montgomery Alabama 1955, a calm brave black cat lady in a coat sitting on a bus seat refusing to move, other passengers watching, a city bus interior","right","sitting quietly","holding a bus ticket"),
("05","나에게는 꿈이 있다","the Lincoln Memorial in Washington 1963, a huge peaceful crowd of animals of every color gathered around the reflecting pool, a black labrador speaker at a microphone raising a paw","left","sitting on a shoulder to see","clapping"),
("06","1964 민권법","an oval office 1964, a tall eagle president signing a document at a desk surrounded by smiling animal civil rights leaders of many colors","right","holding the pen tray","smiling"),
("07","여성 운동","a 1970s city street, women animals (cats, rabbits, deer) in colorful outfits marching cheerfully with blank placards and flowers for equal rights","left","holding a blank placard","cheering"),
("08","전쟁 반대 · 평화를 외친 청년들","a big outdoor music festival 1969 on a grassy hill, young animals with flowers in their hair singing for peace, guitars, a painted van","right","playing a guitar","wearing a flower crown"),
("09","아파르트헤이트","a South African beach 1980, a sad scene of a fence dividing the beach, animals of different colors separated on two sides looking at each other","left","looking sad","peeking through the fence"),
("10","만델라, 27년 감옥","Robben Island 1980s, a calm old lion with grey mane in a simple shirt looking out to the sea from a small stone yard, gardening tomatoes patiently","right","watering the tomatoes","holding a book"),
("11","1994 첫 흑인 대통령","Pretoria Union Buildings 1994, a smiling old lion leader in a bright patterned shirt waving to an enormous joyful crowd of animals of all colors, jacaranda trees","left","waving","dancing"),
("12","대중문화가 세계로","a 1960s diner with a jukebox, young animals in jeans and leather jackets dancing rock and roll, a TV set showing a concert","right","dropping a coin in the jukebox","dancing"),
("13","인터넷 · 스마트폰 · 한류","a modern Seoul stadium concert at night, a huge crowd of animals from all over the world with glowing light sticks, everyone filming with smartphones","left","waving a light stick","filming with a phone"),
("14","기후 변화 · 지구 온난화","a melting Arctic ice shelf, polar bears and penguins standing on shrinking ice floes, a hot red sun, a lonely polar bear cub looking up","right","holding a sun umbrella over a penguin","holding a thermometer"),
("15","교토 의정서 · 파리 협정","Paris 2015, a bright conference hall with animal delegates of many nations standing and applauding together, a giant glowing green globe above the stage","left","holding a tiny potted plant","clapping"),
("16","분쟁과 난민","a refugee camp in a dry desert valley, white tents in rows, animal families carrying bundles arriving tired, volunteers handing out water and blankets","right","handing out blankets","carrying water"),
("17","핵 확산 금지 · 평화 유지군","a quiet village road, animal peacekeepers in sky-blue helmets and berets helping villagers rebuild a school and handing out food boxes","left","carrying a food box","painting the school wall"),
("18","남북문제 · 기아와 질병","a dusty village clinic in Africa, a doctor giraffe in a white coat vaccinating small animals in line, families waiting under a big acacia tree","right","holding a medicine box","comforting a little animal"),
("19","공정 무역 · NGO · 세계 시민","a colorful fair-trade market, animal farmers selling coffee beans and cocoa directly to smiling shoppers, volunteers with backpacks packing aid boxes","left","packing a box","sniffing coffee beans"),
("20","함께 사는 지구 · 정리","a beautiful green planet garden at sunrise, animals of every nation planting trees, picking up litter and sharing food together, clean river and windmills","right","planting a sapling","holding an open history book")]}
out={}
for k,v in S.items():
    o=[]
    for n,ly,sc,side,a,b in v:
        p=HEAD+sc+GUIDE.format(side=side,a=a,b=b)+TAIL
        h=re.findall(BAN,p.split(' --sref')[0],re.I)
        if h: print('BAN',k,n,h)
        o.append([n,ly,p])
    out[k]=o
json.dump(out,open('mj1517.json','w'),ensure_ascii=False)
print({k:len(v) for k,v in out.items()})
