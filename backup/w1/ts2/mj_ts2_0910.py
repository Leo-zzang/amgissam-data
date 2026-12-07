import json,re
src=open('mj_ts2.py').read()
BAN=eval(re.search(r"BAN=(r'.*?')\n",src).group(1))
HEAD="a wide photorealistic scene: "
REF=" --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png"
TAIL=(", cinematic detail, in the far background two very tiny chibi figurines, a red-haired girl in red armor and a brown-haired boy in green armor, {g}, barely noticeable, strong chiaroscuro lighting, no text, no letters, no flags"+REF+" --ow 3 --ar 16:9 --v 7")
NGT=", photorealistic background, no text, no letters"+REF+" --ow 20 --ar 16:9 --v 7"
G="a cute 3D vinyl chibi girl with bright red bob hair in shiny red armor"
B="a cute 3D vinyl chibi boy with short chestnut brown hair in light green armor"
S={'09':[
("01","내 돈 지키는 노래","cozy eye level shot of a bright neighborhood bank lobby with honey colored wood, customers at counters, a big round vault door open in the back glowing gold","holding a piggy bank"),
("02","금융 자산 · 실물 자산","split screen composition, left a desk with a bank book, stock certificates and a laptop chart, right a small house, a gold bar and a car in a driveway","counting coins"),
("03","안전성","low angle shot of a giant steel safe in a vault guarded by a calm security guard, a hamster sleeping peacefully on top of the safe","polishing the safe"),
("04","수익성","dramatic crane shot over a busy stock exchange floor, traders cheering at giant green rising charts on screens, confetti","throwing confetti"),
("05","유동성","close up shot of an ATM machine spitting out cash to a happy customer, and next to it a man trying to pay for coffee with a heavy painting and a house key","holding a coffee cup"),
("06","안전성과 수익성은 시소","side view of a giant golden seesaw in a park, a safe box on one end down low and a rocket on the other end flying high, bankers watching","sitting on the seesaw"),
("07","예금 · 예금자 보호","soft eye level shot of a grandma depositing money at a bank counter, a friendly clerk handing her a bank book, a protective glass dome shimmering over the coins","holding an umbrella"),
("08","주식 · 시세 차익과 배당금","wide shot of a company shareholders meeting in a big hall, owners of shares smiling as a small chocolate coin bonus is handed out, a factory visible through the window","eating a chocolate coin"),
("09","채권 · 차용 증서","close up over the shoulder shot of a government official signing a fancy paper certificate with a wax seal and handing it to an investor, coins exchanged","holding a wax seal"),
("10","주주는 주인 · 채권자는 빌려준 사람","split screen composition, left a proud owner walking through her own bakery, right a lender waiting at the door with an envelope","carrying bread"),
("11","직접 투자 · 간접 투자","split screen composition, left a person buying shares on a laptop alone, right a fund manager team in suits handling money for a long line of people","typing on a laptop"),
("12","보험","dramatic shot of a sudden rain storm over a street where only one family stays dry under a giant golden umbrella held by an insurance agent","holding the umbrella pole"),
("13","신용 점수 뚝","playful shot of a giant glowing scoreboard gauge in a city plaza dropping down, a sheepish man holding an unpaid bill, a dog covering its eyes with its paws","patting the dog"),
("14","계란을 한 바구니에 담지 마","top down overhead shot of a farmer carefully putting eggs into many different colorful baskets in a sunny farmyard, one chicken supervising with a serious face","carrying a basket"),
("15","분산 투자 · 포트폴리오","high angle shot of a beautiful market stall where a vendor arranges gold coins, fruit, small houses models and plant pots into a balanced pie shaped display","arranging the display"),
("16","생애 주기","sweeping tracking shot along a long winding road through four seasons, a baby, a student, a working adult and an elderly person walking along it in order","walking along the road"),
("17","중장년기 소득 최고","low angle shot of a busy office worker at a peak of a green hill holding a big basket of golden apples, sunset, coworkers cheering below","picking apples"),
("18","노년기 대비","cozy wide shot of a happy elderly couple in a garden cottage, reading and watering plants, a small treasure chest of savings on the porch","watering plants"),
("19","기대 수명 · 연금","fisheye shot of a lively senior birthday party with a cake with many candles, a grandpa doing a breakdance move while friends cheer","carrying the cake"),
("20","재무 설계로 든든하게","epic golden hour drone shot over a calm town where families walk to the bank, the park and school, a river reflecting the sunset","waving from a bridge"),
],'10':[
("01","잘하는 걸 골라서 바꿔 쓰자","sweeping drone shot over a huge harbor with colorful container ships arriving from every direction, cranes lifting containers at sunrise","waving from a container"),
("02","국제 분업","split screen composition, left a Brazilian coffee farm with pickers, right a Korean semiconductor factory with workers in white suits, a ship connecting them","holding a coffee bean"),
("03","특화","close up shot of a master baker in a small bakery making only perfect croissants, shelves full of croissants only, customers lining up","holding a croissant"),
("04","절대 우위","dramatic low angle shot of a fast robotic factory producing many cars quickly next to an old small workshop making one car slowly","pushing a tire"),
("05","비교 우위 · 기회비용","eye level shot of a lawyer who types fast but hires an assistant to type while she meets clients, a clock on the wall, a calm office","carrying files"),
("06","둘 다 절대 우위라도","playful wide shot of a super talented chef who can cook and wash dishes faster than anyone, still choosing to cook while a helper washes dishes","washing a plate"),
("07","특화하고 교환하면","top down overhead shot of two farmers trading baskets across a wooden fence, one with apples and one with fish, both smiling","holding a fish"),
("08","X재 기회비용 = 포기한 Y재","close up shot of a girl at a dessert shop choosing between a cake and an ice cream, the ice cream fading away like a ghost as she picks the cake","eating the cake"),
("09","기회비용은 역수","symmetrical mirror composition of two workshops facing each other across a river, one making shoes and one making hats, their reflections swapped in the water","waving across the river"),
("10","교환 비율은 그 사이","eye level shot of a lively market where two merchants shake hands at a balance scale in the middle, goods on both sides balanced","holding the scale"),
("11","생산 가능 곡선","cheerful classroom with a giant curved wooden slide shaped like a curve, students sliding down, a teacher pointing, one student standing outside the curve with extra snacks","sliding down"),
("12","소비자의 선택 폭 확대","fisheye shot of a huge supermarket aisle with fruit and goods from every country, families with carts amazed, a kid with a mango bigger than his head","pushing a cart"),
("13","약한 산업 위축","moody wide shot of a small old shoe factory with few workers looking sadly at a truck full of cheap imported shoes passing by","polishing a shoe"),
("14","자유 무역","golden hour drone shot of a wide open border road with no gates, trucks flowing freely between two green countries","waving from a truck"),
("15","보호 무역 · 관세","low angle shot of a tall toll gate on a mountain pass where trucks wait in a long line and a toll officer collects heavy coins","holding a coin bag"),
("16","WTO","high angle shot of a modern glass conference hall by Lake Geneva, trade delegates of many countries discussing at a big round table","handing out water"),
("17","FTA","close up shot of two business leaders shaking hands and cutting a ribbon on a bridge between two ports, a cargo ship sailing under the bridge","holding scissors"),
("18","공정 무역","soft eye level shot of a cocoa farmer in Ghana receiving fair payment and smiling with her children, cocoa pods in baskets","carrying cocoa pods"),
("19","전체 생산량 증가","sweeping crane shot over a giant storage hall full of goods stacked high to the ceiling, forklifts moving, a cat sleeping on top of the tallest box","driving a forklift"),
("20","모두가 웃는 무역","epic sunrise drone shot over a global harbor festival where people of many countries exchange gifts on the docks, ships with colorful lights","waving"),
]}
NG={'09':[
("NG1","NG · 돼지 저금통",f"funny blooper behind the scenes shot: {G} trying to shake coins out of a huge piggy bank and getting stuck with her head inside it, {B} laughing and pulling her legs, a blank film clapperboard on the ground"),
("NG2","NG · 계란 와장창",f"funny blooper behind the scenes shot: {B} slipped while carrying many egg baskets and eggs are flying in the air, {G} catching one egg in her helmet with a proud face, a chicken staring, a film crew with a boom microphone laughing"),
],'10':[
("NG1","NG · 컨테이너에 갇힘",f"funny blooper behind the scenes shot: {G} peeking out of a shipping container door with bananas all over her armor, {B} laughing on the dock holding a banana, a blank film clapperboard on the ground"),
("NG2","NG · 생선 vs 사과",f"funny blooper behind the scenes shot: {B} hit softly on the cheek by a flying fish while trading at a fence, {G} biting an apple with a shocked face, a film crew with a boom microphone laughing"),
]}
out=[]
for k in ['09','10']:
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
json.dump(out,open('mj_ts2_0910.json','w'),ensure_ascii=False,indent=0)
print(len(out))
