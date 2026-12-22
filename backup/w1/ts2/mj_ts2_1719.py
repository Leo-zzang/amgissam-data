import json,re
src=open('mj_ts2_1516.py').read()
exec(src.split("S={")[0])  # BAN, HEAD, REF, TAIL, NGT, G, B
S={'17':[
("01","헷갈리면 짝꿍으로","playful wide shot of a sunny school courtyard where pairs of students in matching colored sneakers walk side by side holding hands, a big tree with paired swings","pushing a swing"),
("02","소극적 평화","calm eye level shot of a quiet village square at dawn, a pair of white doves landing on an old well, empty and peaceful streets, but a tall grey fence still splits the square","feeding the doves"),
("03","적극적 평화","bright wide shot of the same village square with the grey fence removed, children of every background sharing lunch at one long table, doctors and teachers walking among them","passing bread"),
("04","정부 간 국제기구","high angle shot of a grand round hall in New York, delegates of many countries in formal clothes sitting at long curved desks with headphones","pouring water"),
("05","비정부 기구","low angle shot of volunteers in matching green vests rowing an inflatable boat toward a whale, and doctors in white coats unloading medical boxes from a jeep in a desert village","carrying a medical box"),
("06","분단 비용","split screen composition, left a long fence across green mountains with patrol towers, right a leaking golden coin jar dripping coins into a crack in the ground","catching coins with a bucket"),
("07","통일 비용과 편익","eye level shot of workers building a new railway bridge between two valleys, a short pile of coins spent on one side and an endless river of golden coins flowing from the finished bridge","waving a lantern"),
("08","세계화와 지역화","drone shot of a giant globe-shaped market where one small village tea stall in the middle sends tea boxes on conveyor belts to every continent","stacking tea boxes"),
("09","글로컬라이제이션","fun over the shoulder shot of a fast food restaurant in Korea serving a burger with a bulgogi patty and a side of kimchi, smiling customers","holding a tray"),
("10","본사와 공장","split screen composition, left a shiny glass headquarters tower in a big city with suits at a meeting, right a busy factory floor in a tropical country with workers assembling sneakers","carrying a sneaker box"),
("11","주주와 채권자","eye level shot of a cozy bakery where a smiling owner gives a slice of cake to a shareholder holding a certificate, while a lender with an IOU note receives coins with interest","counting coins"),
("12","예금은 안전, 주식은 수익","split screen composition, left a sturdy bank vault with neat piggy banks, right a wild roller coaster shaped like a stock chart with cheering and screaming riders","riding the roller coaster"),
("13","유한·편재·가변","three panel composition, an hourglass draining oil, a single bright desert spot full of oil rigs, a rocky cliff turning into a shale gas well","pointing at the hourglass"),
("14","부양비와 노령화 지수","playful wide shot of a seesaw in a park, a group of young adults lifting children and grandparents on the other side, a squirrel acting as referee","holding the seesaw"),
("15","피라미드형과 방추형","side by side shot of two giant topiary hedges in a garden, one shaped like a wide-bottom pyramid with many small kids playing around it, one shaped like a spindle with grandparents on benches","trimming the hedge"),
("16","세대 간·세대 내 형평성","gentle wide shot of a grandfather handing a seed box to a grandchild on a hill, and below two classmates from different towns sharing one umbrella","holding the seed box"),
("17","델파이와 시나리오","cozy eye level shot of wise experts passing answer cards round and round a table, while a wall shows three painted paths to three different future cities","collecting cards"),
("18","교토와 파리","split screen composition, left a small group of delegates in a Kyoto temple garden, right a huge ring of people from every nation holding hands around the Eiffel Tower","holding hands in the ring"),
("19","몬트리올·람사르","split screen composition, left a glowing blue ozone shield over Montreal city, right a wetland full of cranes and frogs at sunrise","watching cranes"),
("20","시험장에서 떠올려","bright wide shot of a calm exam hall with students smiling confidently while writing, soft sunlight from tall windows, a tiny bird on the windowsill","peeking from the window"),
],'18':[
("01","문제 나갑니다","dazzling wide shot of a TV quiz show studio with colorful buzzers, an excited audience","pressing a buzzer"),
("02","세계화","high aerial drone shot of a giant airport and container port at night, airplanes and cargo ships connecting glowing lines between continents","waving a light stick"),
("03","지역화","wide shot of a lively local festival in a Korean village, lanterns, mud festival fun with tourists from many countries laughing","throwing mud"),
("04","글로컬라이제이션","eye level shot of a coffee shop in Seoul serving a matcha latte and red bean bread, foreign tourists taking photos of the menu","holding a latte"),
("05","지리적 표시제","sweeping drone shot over the green tea terraces of Boseong in morning mist, farmers picking leaves with baskets","picking tea leaves"),
("06","다국적 기업 본사","low angle shot of a giant glass skyscraper headquarters in New York, business people with briefcases walking in, a pigeon in a tiny tie","holding a briefcase"),
("07","생산 공장 · 개발 도상국","wide shot of a big clean factory in Vietnam with workers assembling smartphones on long tables under bright lights","carrying a box"),
("08","산업 공동화","moody wide shot of an empty old factory in a quiet town, closed gates, rusty machines, a cat sleeping on a conveyor belt","sweeping the floor"),
("09","소극적 평화","calm dawn shot of a quiet border field where tents are packed away, a dove lands on a closed gate","releasing a dove"),
("10","적극적 평화","bright wide shot of a community where a new school, clinic and water well are opening, children running into classrooms","cutting a ribbon"),
("11","칸트 · 영구 평화론","cozy candlelit study in old Konigsberg, a thoughtful philosopher in an eighteenth century wig writing with a quill, books piled high","holding a candle"),
("12","정부 간 국제기구 · 비정부 기구","split screen composition, left national delegates around a round table, right volunteers in green vests planting mangroves on a beach","planting a mangrove"),
("13","안전 보장 이사회","eye level shot of a grand horseshoe-shaped table in a bright council chamber, five large chairs highlighted, delegates raising hands to vote","raising a hand"),
("14","국제 사법 재판소","majestic wide shot of the Peace Palace in The Hague, judges in black robes walking up the steps, two delegations shaking hands","holding a scroll"),
("15","7·4 남북 공동 성명","vintage nineteen seventies style shot of two delegations at a long table signing a paper, old cameras flashing, soft film grain","handing a pen"),
("16","6·15 남북 공동 선언","gentle wide shot of two leaders in suits holding raised clasped hands at an airport runway in 2000, a crowd cheering with flowers","holding flowers"),
("17","분단 비용과 통일 편익","split screen composition, left a long fence through green mountains, right a new railway carrying families and goods through the same mountains","waving from the train"),
("18","동북공정과 독도","majestic drone shot of Dokdo islets in the East Sea at sunrise with seabirds, an old scholar on a boat reading an ancient book","holding an old map"),
("19","공적 개발 원조","heartwarming shot of Korean volunteers building a school and handing out textbooks in an African village, kids cheering","handing out textbooks"),
("20","평화 유지 활동","wide shot of blue-helmeted peacekeepers helping villagers rebuild houses and fix a water pump, children waving","fixing the water pump"),
],'19':[
("01","Ⅴ단원 문제 나갑니다","dazzling wide shot of a hip hop quiz show stage with neon lights, a big round buzzer and an audience waving glow sticks","pressing a buzzer"),
("02","사회 경제적 요인","drone shot of a nineteenth century industrial city growing around a train station, factories and new homes, crowds arriving","carrying a backpack"),
("03","흡인 요인","bright eye level shot of a modern city welcoming newcomers, job fair booths, a shiny university campus and parks","handing a flyer"),
("04","배출 요인","dusty wide shot of a dry cracked farmland with a family packing a cart to leave, a thin cow watching","patting the cow"),
("05","난민","gentle wide shot of a welcoming tent camp on a green hill where volunteers serve hot soup to families, a child hugging a teddy bear","serving soup"),
("06","고령화 사회 7%","wide shot of a sunny park where many grandparents do morning exercises together, a few kids running around","stretching"),
("07","고령 사회 14%","eye level shot of a busy senior center with grandparents playing board games, painting and dancing","pouring tea"),
("08","초고령 사회 20%","playful top down shot of a crosswalk full of grandparents with walking sticks crossing, a single young person helping, cars waiting patiently","helping cross"),
("09","피라미드형 · 개발 도상국","giant topiary hedge shaped like a wide pyramid in a lively village, dozens of children climbing and playing at its base","climbing the hedge"),
("10","방추형 · 선진국","giant topiary hedge shaped like a spindle in a quiet city park, grandparents on benches around it and only a few children","trimming the hedge"),
("11","유한성","close up shot of a huge antique hourglass in a desert filled with shiny black oil drops trickling down","peeking at the hourglass"),
("12","편재성","aerial drone shot over the Persian Gulf with oil rigs clustered in one glittering spot of the sea, empty water elsewhere","waving from a boat"),
("13","가변성","low angle shot of a shale gas drilling site on the prairie, engineers cheering as a grey rock turns valuable","holding a helmet"),
("14","석유 · 국제 이동 최다","top down drone view of the ocean with lines of huge tankers sailing from the Middle East to every continent","steering a tiny boat"),
("15","천연가스 · 냉동 액화","low angle shot of a huge LNG tanker with round white tanks docking at a frosty port, a penguin on the dock","waving at the penguin"),
("16","자원 민족주의","eye level shot of oil ministers around a round table slowly turning a giant valve wheel to slow the flow from a pipeline","holding a coffee tray"),
("17","지속가능한 발전 · SDGs","high angle shot of a grand hall with seventeen giant colorful glowing cubes arranged in a circle, delegates admiring them","stacking a cube"),
("18","교토 의정서 · 파리 협정","split screen composition, left delegates in a Kyoto temple garden with red maple leaves, right a ring of people of every nation holding hands around the Eiffel Tower","holding a maple leaf"),
("19","몬트리올 · 람사르 · 델파이 · 시나리오","four panel composition, ozone shield over Montreal, wetland cranes, experts passing answer cards, a road splitting into three future cities","reading a map"),
("20","세계 시민","epic sunrise drone shot over a hill where people of every nation and age plant trees and clean a beach together, doves overhead","waving"),
]}
NG={'17':[
("NG1","NG · 짝꿍 바뀜",f"funny blooper behind the scenes shot: {G} and {B} accidentally wearing each other's armor helmets that are too big, bumping into each other, a film crew with a boom microphone laughing, a blank film clapperboard"),
("NG2","NG · 시소 꽈당",f"funny blooper behind the scenes shot: {B} flying up off a seesaw with a surprised face while {G} sits heavily on the other side eating a donut, a squirrel staff member covering its eyes"),
],'18':[
("NG1","NG · 부저 고장",f"funny blooper behind the scenes shot: {G} pressing a giant quiz buzzer that sprays confetti into her face, {B} laughing so hard he falls off his stool, a blank film clapperboard on the floor"),
("NG2","NG · 녹차밭 미끄럼",f"funny blooper behind the scenes shot: {B} slipping down a misty green tea terrace on his bottom with a basket of tea leaves flying, {G} chasing with a camera, staff running"),
],'19':[
("NG1","NG · 모래시계",f"funny blooper behind the scenes shot: {G} stuck inside a giant hourglass full of colorful candy, {B} trying to flip it over, a film crew with a boom microphone laughing"),
("NG2","NG · 펭귄 따라가기",f"funny blooper behind the scenes shot: {B} and {G} waddling in a line behind a group of penguins on a frosty dock, imitating them, the director with a megaphone laughing, a blank film clapperboard"),
]}
out=[];bad=0
for k in ['17','18','19']:
    for n,ly,sc,g in S[k]:
        p=HEAD+sc+TAIL.format(g=g)
        h=re.findall(BAN,p.split(' --sref')[0],re.I)
        if h: print('BAN',k,n,h);bad+=1
        out.append([k+"-"+n,ly,p])
    for n,ly,sc in NG[k]:
        p=sc+NGT
        h=re.findall(BAN,p.split(' --sref')[0],re.I)
        if h: print('BAN',k,n,h);bad+=1
        out.append([k+"-"+n,ly,p])
json.dump(out,open('mj_ts2_1719.json','w'),ensure_ascii=False,indent=0)
print(len(out),'bad',bad)
