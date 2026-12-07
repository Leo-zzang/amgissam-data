import json,re
# 통합사회2 2회고사 1묶음(11~13): 빨간 갑옷 소녀 + 녹색 갑옷 소년 (형님 선택 2026-12-02, 기준 그림 79291c40 0_2)
HEAD="cute 3D vinyl figure chibi style scene. "
GUIDE=(". at the {side} edge, small but clearly visible: a tiny chibi girl with bright red bob hair wearing shiny red armor with gold trim and a small red cape {a},"
       " and a tiny chibi boy with short chestnut brown hair wearing light green armor with a green scarf, no hat, round human ears {b}")
TAIL=(", the scene fills the frame and the two guides stay small, photorealistic real-location background, strong chiaroscuro lighting, bright hopeful mood, no text, no letters, no flags"
 " --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 20 --ar 16:9 --v 7")
BAN=r'\b(war|battle|attack|invad|conquer|gun|rifle|cannon|sword|bayonet|weapon|blood|kill|dead|death|corpse|massacre|execut|guillotine|slave|chain|whip|opium|drug|burn|fire|bomb|riot|loot|shoot|assassin|violen|nazi|swastika|holocaust|nuclear|atomic|explos|missile|terror|prison|jail|soldier|army|troop|military|black.shirt|dark shirts|toothbrush|side-parted|brown uniform|podium|red banner|pearl harbor|smoke|parading|march toward|suitcase|teen|high school|freshm|skin detail|photorealistic (photo|portrait) of)'
S={
'12':[
("01","전쟁만 없으면 평화일까","a quiet green valley at dawn where a long line of old rusty tractors has been turned into flower planters, villagers of many countries planting flowers in them, doves flying","left","holding a watering can","releasing a dove"),
("02","소극적 평화","a calm city street on the first quiet morning of peace, shops reopening their shutters, people sweeping the street and hanging laundry, a quiet blue sky","right","sweeping with a small broom","opening a shop shutter"),
("03","직접적 폭력이 없는 상태","a peaceful border river bridge at sunrise, people from both banks walking across to shake hands in the middle","left","waving from the bridge rail","shaking hands with a child"),
("04","구조적 폭력","a split scene, left side a shiny new school full of students, right side children in a dusty village carrying water jars instead of going to school, a long road between them","right","carrying a water jar","holding an open notebook"),
("05","차별이 여전히 계속되면","a job interview hall where one applicant is kindly welcomed and another identical applicant is quietly turned away at the door, a sad face, other people looking puzzled","left","holding the door open","pointing at the unfair sign-free desk"),
("06","갈퉁의 적극적 평화","a wise old professor with white beard at a big chalkboard drawing three circles labeled only with simple icons (fist, gear, speech bubble), students listening in a sunlit lecture hall","right","holding chalk","taking notes"),
("07","직접적·구조적·문화적 폭력이 모두 사라질 때","a sunny town festival where people of every skin color, age and wheelchair users dance together in the square, food stalls and lanterns","left","dancing","handing out snacks"),
("08","분쟁의 원인 · 영토와 자원","a big table map of the world in a museum hall, small glowing pins on islands, oil fields and rivers, visitors leaning over to look","right","pointing at an island pin","holding a magnifying glass"),
("09","카슈미르","the snowy Himalayan valley of Kashmir with a calm lake and wooden houseboats, a mosque dome and a Hindu temple roof on opposite shores of the lake","left","rowing a tiny boat","looking at the mountains"),
("10","팔레스타인","the old city of Jerusalem at golden hour seen from a hill, stone walls, a golden dome, crowded narrow alleys","right","holding a map","shading eyes from the sun"),
("11","쿠릴 열도 · 카스피해","a split scene, left side misty volcanic Kuril islands in a cold sea, right side oil platforms on the calm Caspian Sea at sunset","left","holding binoculars","holding a compass"),
("12","남중국해 섬들","tiny coral islands in a turquoise South China Sea, fishing boats around, a lighthouse on a reef","right","fishing with a small rod","waving from a boat"),
("13","행위 주체 · 국가","a grand government building with many national leaders in suits arriving by car and greeting each other on red carpet steps","left","holding an umbrella for someone","checking a list"),
("14","정부 간 국제기구 · 국제 연합","the United Nations General Assembly hall in New York, delegates of many nations seated in rows raising voting cards, the big gold emblem wall","right","handing out headphones","raising a card"),
("15","세계 무역 기구","a bright modern conference room in Geneva, trade delegates shaking hands over a table with containers models and documents","left","carrying documents","holding a model container"),
("16","국경 없는 의사회","a tent clinic in a dusty refugee camp, doctors and nurses in white vests treating patients kindly, children waiting in line with smiles","right","handing a bandage","holding a medicine box"),
("17","그린피스 · 국제 앰네스티","a small activist boat in front of a huge whaling ship on the open ocean, volunteers holding blank banners, and a candle vigil in a city square","left","holding a candle","holding a blank banner"),
("18","다국적 기업과 개인도 주체","a famous peace prize hall in Oslo, a humble young laureate receiving a medal on stage, a global company headquarters seen through tall windows","right","clapping","holding a bouquet"),
("19","정부면 국제기구, 민간이면 NGO","a fun quiz show stage with two big buttons, one button with a government building icon and one with a hands-holding icon, contestants buzzing in","left","pressing a buzzer","cheering"),
("20","모두 함께 만드는 세계 평화","a huge circle of people of every nation holding hands around a giant blooming globe on a green hill at sunrise, doves overhead","right","holding hands in the circle","waving"),
],
'11':[
("01","지구가 하나의 마을","a giant glowing globe floating above a busy village square where people from every continent trade fruit, phones and packages","left","holding a parcel","waving to the crowd"),
("02","국경을 넘어 오가는 상품과 사람","a huge modern airport hall and cargo terminal, travelers of many countries with luggage and conveyor belts of packages","right","pushing a luggage cart","holding a passport"),
("03","하나의 생활권","a family dinner table where food from many countries is served together, a smartphone video call with relatives abroad","left","holding chopsticks","waving at the phone screen"),
("04","지역화","a cozy Korean local market street with handmade goods proudly displayed, foreign tourists taking photos","right","selling a jar","taking a photo"),
("05","보성 녹차 · 이천 쌀","the green terraced tea fields of Boseong in morning mist, tea pickers in straw hats, and golden Icheon rice fields beside","left","picking tea leaves","holding a rice bowl"),
("06","함평 나비 축제 · 장소 마케팅","the Hampyeong butterfly festival, thousands of colorful butterflies over flower fields, families with cameras, a big butterfly sculpture","right","catching a butterfly gently","holding a festival balloon"),
("07","지역 브랜드","a modern city plaza with a big friendly city mascot statue and a giant logo-shaped flower bed, citizens taking selfies","left","hugging the mascot","taking a selfie"),
("08","세계 도시 · 뉴욕 런던 도쿄","a dreamy panorama collage of New York skyline, London Tower Bridge and Tokyo tower at dusk merged into one glowing city","right","looking through a telescope","holding a globe"),
("09","본사와 국제기구, 금융","a gleaming glass skyscraper lobby of a global company headquarters, business people walking, stock market screens with green and red charts (no numbers)","left","carrying a briefcase","pointing at a chart"),
("10","다국적 기업","a world map on a big glass wall with glowing lines connecting offices, factories and stores across continents","right","drawing a line on the map","holding a marker"),
("11","본사는 선진국 대도시","a CEO meeting in a top floor boardroom overlooking Manhattan at night","left","serving coffee","holding a tablet"),
("12","연구소는 기술 인력 많은 곳","a bright research lab in Silicon Valley, engineers testing new gadgets and robots, whiteboards full of drawings","right","testing a tiny robot","holding a circuit board"),
("13","공장은 임금 싼 개발 도상국","a big clean factory near Hanoi, rows of workers assembling phones on long tables, trucks at the loading dock","left","carrying a box","checking a clipboard"),
("14","산업 공동화","an old empty factory town in a developed country, closed gates, rusty machines, quiet streets with a few people walking","right","looking sad","sweeping leaves"),
("15","세계화의 그림자 · 빈부 격차","a split scene, left side a rich glittering shopping mall, right side a poor village with tin roofs, a long road between","left","sharing an apple","carrying a water jar"),
("16","문화의 획일화","a street in an old traditional town where every shop has turned into the same fast food and coffee brand, an elder in traditional clothes looking puzzled","right","holding a traditional fan","looking puzzled"),
("17","국제기구 협력 · 공정 무역","a fair trade cocoa farm in Ghana, smiling farmers weighing cocoa beans while a buyer pays them fairly, sunny forest","left","weighing beans","giving a thumbs up"),
("18","문화 다양성 존중","a colorful multicultural festival with dancers in hanbok, kimono, sari and kente cloth dancing together on one stage","right","dancing","playing a small drum"),
("19","세계시민 의식","students of many countries planting trees together on a hillside, recycling bins and solar panels nearby","left","planting a sapling","carrying a watering can"),
("20","세계화의 빛과 그림자를 함께","a huge balance scale on a hill at sunset, one pan holding shiny goods and the other holding a small village and forest, people looking thoughtfully","right","balancing the scale","holding an open book"),
],
'13':[
("01","하나였던 우리","a beautiful wide view of the whole Korean peninsula from the sky at dawn, mountains and rivers continuous from south to north","left","looking at the map","pointing north"),
("02","광복의 기쁨","Seoul 1945, a huge happy crowd hugging and waving white handkerchiefs in front of an old stone city gate, confetti in the air","right","waving a handkerchief","clapping"),
("03","미군정과 소군정","a quiet train station in 1945 Korea where a long railway track is suddenly blocked by a striped barrier, travelers waiting confused","left","holding a train ticket","looking puzzled"),
("04","모스크바 3국 외상 회의 · 신탁 통치","a snowy Moscow meeting hall 1945, three diplomats in coats signing papers at a long table, Korean newspapers on a stand outside","right","holding a newspaper","reading a letter"),
("05","남북에 따로 선 정부","two separate government buildings facing each other across a river at night, each with its own lights, an empty bridge between","left","holding a lantern","looking across the river"),
("06","전쟁이 남긴 상처 · 이산가족","an emotional family reunion hall, elderly people in hanbok hugging and crying with joy, old photographs in their hands","right","handing a tissue","holding an old photo"),
("07","분단 비용과 통일 비용","a big two-pan scale in a hall, one pan full of heavy old iron gates and fences, the other pan with building blocks for bridges and schools, an accountant thinking","left","counting coins","holding a calculator"),
("08","1972 칠사 공동 성명","a 1972 television studio broadcast, families gathered around an old TV set in a living room watching the news with hopeful faces","right","adjusting the TV antenna","sitting on the floor"),
("09","통일 3대 원칙","three glowing stepping stones across a calm river, a crowd preparing to step across together, morning light","left","stepping on a stone","holding a rope"),
("10","1991 남북 기본 합의서","a formal signing room 1991, two delegations shaking hands across a long table after signing, flashbulbs","right","holding the pen tray","smiling"),
("11","2000 첫 남북 정상 회담","an airport tarmac 2000, two leaders in suits shaking hands kindly under a clear sky, a crowd waving flowers","left","holding flowers","cheering"),
("12","2018 판문점 선언","a small blue building at Panmunjom 2018, two leaders stepping over a low concrete line together holding hands, spring trees","right","planting a tree","holding a shovel"),
("13","이산가족이 만나는 미래","a bright future railway station with a train departing north, families with gifts boarding happily","left","waving from the train","carrying a gift box"),
("14","동북공정","an old museum hall with a giant Goguryeo tomb mural replica and Balhae artifacts, a visitor guide explaining the true history to students","right","holding a history book","pointing at the mural"),
("15","독도는 우리 땅","Dokdo islands in the East Sea on a clear sunny day, seagulls, a lighthouse, waves crashing on rocks","left","waving from a rock","watching seagulls"),
("16","센카쿠 열도","small rocky uninhabited islands in the East China Sea under dramatic clouds, two patrol boats far apart on the horizon","right","holding binoculars","looking at the sea"),
("17","쿠릴 열도","foggy volcanic islands of the Kuril group with snowy peaks and cold waves, a small fishing village","left","holding a fishing net","wearing a scarf"),
("18","공동 역사 연구 · 민간 교류","Korean, Chinese and Japanese students studying old documents together at a long library table, smiling and sharing snacks","right","sharing snacks","holding a magnifying glass"),
("19","평화 유지군 · 공적 개발 원조","Korean peacekeepers in blue helmets helping rebuild a school in a sunny African village, and aid trucks unloading rice and medicine","left","carrying a schoolbag","handing out rice"),
("20","세계 평화에 함께하는 대한민국","a hopeful sunrise over the reunited Korean peninsula seen from a mountain top, people of all ages holding hands along the ridge","right","holding hands","waving"),
],
}
out={}
for k,v in S.items():
    o=[]
    for n,ly,sc,side,a,b in v:
        p=HEAD+sc+GUIDE.format(side=side,a=a,b=b)+TAIL
        h=re.findall(BAN,p.split(' --sref')[0],re.I)
        if h: print('BAN',k,n,h)
        o.append([n,ly,p])
    out[k]=o
json.dump(out,open('mj_ts2.json','w'),ensure_ascii=False,indent=0)
print({k:len(v) for k,v in out.items()})
