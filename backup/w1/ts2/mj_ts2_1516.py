import json,re
src=open('mj_ts2.py').read()
BAN=eval(re.search(r"BAN=(r'.*?')\n",src).group(1))
HEAD="a wide photorealistic scene: "
REF=" --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png"
TAIL=(", cinematic detail, in the far background two very tiny chibi figurines, a red-haired girl in red armor and a brown-haired boy in green armor, {g}, barely noticeable, strong chiaroscuro lighting, no text, no letters, no flags"+REF+" --ow 3 --ar 16:9 --v 7")
NGT=", photorealistic background, no text, no letters"+REF+" --ow 20 --ar 16:9 --v 7"
G="a cute 3D vinyl chibi girl with bright red bob hair in shiny red armor"
B="a cute 3D vinyl chibi boy with short chestnut brown hair in light green armor"
S={'15':[
("01","유한성 · 언젠가 바닥나","close up shot of a giant antique hourglass standing in a desert, instead of sand it is filled with tiny shiny black oil drops and coal pieces trickling down, golden sunset","peeking at the hourglass"),
("02","편재성 · 몰려 있어","high aerial drone shot over the Persian Gulf coast at sunset, dozens of oil rigs and pipelines clustered in one glittering area of the sea, empty sea elsewhere","waving from a boat"),
("03","가변성 · 셰일 가스","low angle shot of a modern shale gas drilling site on the Texas prairie, engineers in helmets cheering around a gas well, a cowboy on a horse looking amazed","holding a helmet"),
("04","석탄 다음 석유 다음 천연가스","side tracking shot of three trains in a row on parallel tracks, an old coal steam locomotive, a diesel oil train, and a sleek modern blue gas-powered train, people waving","waving from the last train"),
("05","석탄 · 증기 기관과 제철","dramatic interior wide shot of a nineteenth century steel mill, glowing orange molten iron pouring, coal heaps and a giant steam engine wheel, workers in leather aprons","shoveling coal"),
("06","석유 · 수송과 석유 화학","split screen composition, left a busy highway full of trucks and airplanes above, right a bright factory turning oil into colorful plastic toys and clothes on conveyor belts","holding a plastic duck"),
("07","천연가스 · 냉동 액화","low angle shot of a giant LNG tanker ship with round white tanks docking at a frosty port, icy mist around the pipes, a penguin standing on the dock looking at home","waving at the penguin"),
("08","쓰는 양은 석유 > 석탄 > 천연가스","playful award ceremony in a stadium, three giant barrels standing on three stepped blocks of different heights, the black oil barrel on the tallest block, a coal cart in second, a blue gas tank in third, confetti","throwing confetti"),
("09","석탄은 고르게 · 이동 적어","sweeping drone shot over many small coal mines spread across green hills of different countries, short local train lines between them","pushing a mine cart"),
("10","석유는 국제 이동 최다","top down map-like drone view of the ocean with dozens of huge oil tankers sailing in long lines from the Middle East toward Asia, Europe and America","steering a tiny boat"),
("11","자원 민족주의 · OPEC","eye level shot of a grand meeting room in Vienna, oil ministers in traditional robes and suits around a round table turning a big valve wheel to slow the flow","holding a coffee tray"),
("12","카스피해","golden hour drone shot of oil platforms on the calm Caspian Sea, five coastlines meeting around it, boats of different countries circling","fishing with a small rod"),
("13","남중국해 · 북극해","split screen composition, left turquoise South China Sea reefs with patrol boats far apart, right an icy Arctic Ocean with an icebreaker ship cutting through ice, a polar bear watching curiously","holding binoculars"),
("14","나일강 · 물 분쟁","high aerial shot of the Nile river winding through desert with a huge modern dam, green farmland along the river, farmers looking upstream worried","carrying a water jar"),
("15","원자력 · 장점","clean wide shot of a power plant with large white cooling towers by the sea under a blue sky, a family of seagulls lined up on the fence","holding a light bulb"),
("16","원자력 · 숙제","moody low key shot inside an underground storage tunnel with rows of sealed yellow barrels, a researcher in a white suit checking them with a clipboard","holding a clipboard"),
("17","태양광 · 풍력","dramatic drone shot over a sea of solar panels in a desert and tall white wind turbines on hills behind them at sunrise, a sheep napping in the shade of a solar panel","cleaning a solar panel"),
("18","지열 · 아이슬란드","wide shot of a geothermal power plant in Iceland with white steam rising from the ground, a hot blue lagoon where people relax, volcanic mountains","relaxing in the lagoon"),
("19","조력 · 조차 큰 바닷가","low tide wide shot of a tidal power barrage across a bay, water rushing through the gates, mud flats with crabs, fishermen watching","digging for clams"),
("20","자원 걱정 없는 내일","epic sunrise drone shot rising over a green future city with solar roofs, wind turbines, hydrogen buses and electric trains, people walking happily","waving from a rooftop"),
],'16':[
("01","지금 우리, 미래의 우리","heartwarming wide shot of a grandmother and a young child planting a small tree together on a green hill at sunrise, a valley with a clean river below","watering the tree"),
("02","미래 세대의 몫","over the shoulder shot of a young couple looking at a baby sleeping in a cradle by a window that shows a green forest and clean city","tucking a blanket"),
("03","환경·경제·사회 세 바퀴","low angle shot of a giant wooden tricycle rolling along a country road, its three wheels decorated as a leafy tree wheel, a golden coin wheel and a holding-hands wheel, people riding together","pedaling"),
("04","세대 간 · 세대 내 형평성","split screen composition, left a grandparent handing a seedling to a grandchild, right children of a rich city and a poor village sharing books at one table","handing out books"),
("05","2015 SDGs · 17개 목표","high angle shot of a grand hall in New York with seventeen giant colorful glowing cubes arranged in a circle, delegates of every country admiring them","stacking a cube"),
("06","교토 의정서","sweeping drone shot over the old temples and red maple trees of Kyoto in autumn, a modern conference hall among them with delegates arriving","holding a maple leaf"),
("07","탄소 배출권 거래제","eye level shot of a busy futuristic marketplace where business people trade glowing green bubbles in glass jars at stalls, a teacher explaining with a smile","carrying a glass jar"),
("08","파리 협정","golden hour drone shot of Paris with a giant ring of people from every nation holding hands around the Eiffel Tower park","holding hands in the ring"),
("09","온실가스 · 지구가 더워","dramatic close up shot of a giant globe sweating and holding a small electric fan, sitting on a beach chair under a huge red sun, people around fanning it","fanning the globe"),
("10","해수면 상승 · 빙하","low angle shot of a huge glacier wall cracking into the sea in Greenland, a cruise ship far away, a confused seal sitting on a tiny ice floe","rowing a kayak"),
("11","영구 동토층 · 고산 식물","wide shot of Siberian tundra where the ground is melting into puddles and houses lean sideways, and high mountain flowers climbing a steep alpine slope","measuring with a ruler"),
("12","투발루 · 기후 난민","aerial drone shot of the tiny low coral island nation of Tuvalu, waves reaching the houses, families moving belongings to a boat, palm trees","helping carry a bag"),
("13","몬트리올 · 람사르 · 바젤","split screen in three parts, a blue sky ozone layer glowing over Montreal, a wetland full of birds, and cargo ships with sealed waste containers being inspected","pointing at birds"),
("14","대중교통 · 로컬 푸드","top down overhead shot of a farmers market next to a bus stop, fresh vegetables in baskets, people with cloth bags getting off a green bus","carrying a vegetable basket"),
("15","국가의 노력","high aerial drone shot of a city where workers install solar panels on every roof and plant trees along the streets, a government building with a green roof garden","planting a tree"),
("16","델파이 기법","cozy eye level shot of a round table where wise experts in glasses write answers on cards again and again, piles of envelopes, a parrot repeating the questions","collecting envelopes"),
("17","시나리오 기법","dramatic wide shot of a fork in a road on a hill splitting into three paths toward three different future cities, sunny, rainy and green, travelers deciding","reading a map"),
("18","AI · 사물 인터넷 · 빅데이터","futuristic smart home kitchen where a fridge, lamps and robot vacuum talk to each other with glowing lines, a robot vacuum carrying a sleeping cat","waving at the robot"),
("19","개인 정보 · 정보 격차","split screen composition, left a young woman covering a phone screen from a peeking crowd, right a grandpa learning to use a tablet with a patient volunteer","teaching the grandpa"),
("20","세계 시민","epic sunrise drone shot over a hill where people of every nation, age and skin color plant trees and clean a beach together, doves overhead","waving"),
]}
NG={'15':[
("NG1","NG · 기름 범벅",f"funny blooper behind the scenes shot: {G} slipped on a puddle of black oil and is lying on her back with legs up, {B} trying to help but also slipping, a penguin sliding past them happily, a blank film clapperboard on the ground"),
("NG2","NG · 풍차에 빙글",f"funny blooper behind the scenes shot: {B} holding onto a slowly turning wind turbine blade with a dizzy face, {G} below eating ice cream and waving, a film crew with a boom microphone laughing"),
],'16':[
("NG1","NG · 녹는 빙하",f"funny blooper behind the scenes shot: {G} standing on a small melting ice floe with a surprised face while a seal steals her snack, {B} laughing in a kayak nearby, a blank film clapperboard floating"),
("NG2","NG · 세발자전거",f"funny blooper behind the scenes shot: {B} and {G} on a giant wooden tricycle that fell into a pile of autumn leaves, leaves all over their armor, both laughing, a film crew with a boom microphone laughing"),
]}
out=[]
for k in ['15','16']:
    for n,ly,sc,g in S[k]:
        p=HEAD+sc+TAIL.format(g=g)
        h=re.findall(BAN,p.split(' --sref')[0],re.I)
        if h: print('BAN',k,n,h)
        out.append([k+"-"+n,ly,p])
    for n,ly,sc in NG[k]:
        p=sc+NGT
        h=re.findall(BAN,p.split(' --sref')[0],re.I)
        if h: print('BAN',k,n,h)
        out.append([k+"-"+n,ly,p])
json.dump(out,open('mj_ts2_1516.json','w'),ensure_ascii=False,indent=0)
print(len(out))
