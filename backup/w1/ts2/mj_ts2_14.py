import json,re,sys
sys.path.insert(0,'.')
src=open('mj_ts2.py').read()
BAN=re.search(r"BAN=(r'.*?')\n",src).group(1); BAN=eval(BAN)
HEAD="a wide photorealistic scene: "
TAIL=(", cinematic detail, in the far background two very tiny chibi figurines, a red-haired girl in red armor and a brown-haired boy in green armor, {g}, barely noticeable, strong chiaroscuro lighting, no text, no letters, no flags"
 " --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 3 --ar 16:9 --v 7")
S=[
("01","사람은 어디에 모여 살까","a breathtaking view of planet Earth at night from orbit, glowing city lights clustered along rivers and coasts, dark empty deserts and polar areas","floating with a tiny telescope"),
("02","기후·지형·토양","high aerial drone shot looking straight down on a fertile river plain in bright sunshine, a winding river, patchwork of dark soil fields and a busy farming village","walking along the riverbank"),
("03","벼농사 지역에 빽빽이","low angle shot from inside a flooded rice paddy at water level, green terraced paddies in Bali rising up, farmers in conical hats planting rice, a duck family proudly marching in a straight line between the rows","carrying a rice seedling basket"),
("04","산업 혁명 이후 사회·경제적 요인","sweeping crane shot over a busy nineteenth century industrial town, red brick factories, steam trains and workers walking to the gates at sunrise","pushing a small cart"),
("05","도시로 도시로","dramatic drone shot at dusk diving over a huge megacity like Seoul, glowing highways like rivers of light, crowds streaming out of a train station","waving from a bus window"),
("06","건조·한랭·고산엔 드문드문","ultra wide panoramic shot of a vast empty Sahara desert with one tiny camel caravan, one camel wearing sunglasses and looking bored","riding a camel far away"),
("07","흡인 요인","eye level tracking shot through a bright welcoming job fair in a glass city hall, smiling recruiters, newcomers arriving with luggage, a university tower and green park outside","holding a welcome balloon"),
("08","배출 요인","dramatic low angle shot under a harsh sun of a dry cracked village field with an empty well, families packing belongings onto a cart to leave, long shadows","helping lift a bag"),
("09","개도국에서 선진국으로","over the shoulder shot from behind adult workers looking through a giant airport window at airplanes and a modern skyline, luggage carts, hopeful faces reflected in the glass","pushing a luggage trolley"),
("10","난민 · 정치적 이동","high angle drone shot of a calm refugee welcome center with rows of white tents, volunteers handing out blankets and hot soup to families, kind faces","handing out blankets"),
("11","들어온 곳은 문화가 다양","top down overhead shot of a long shared dining table in a London street market covered with dishes from many countries, many hands reaching to share food","tasting a dumpling"),
("12","떠나온 곳엔 송금","cozy close up shot inside a small village post office, a happy grandmother holding an envelope and video calling her grandson abroad on a phone, her cat trying to lick the phone screen","holding the phone up"),
("13","유소년·청장년·노년층","wide drone shot of a sunny city park with three areas: kids on a playground, young adults jogging and working on laptops, elderly people playing chess on benches","playing on the swing"),
("14","부양비 계산","side view of a giant wooden seesaw in a schoolyard, a crowd of young adult workers on one side lifting up children and grandparents on the other side, a teacher pointing with a ruler","balancing the seesaw"),
("15","노령화 지수","low angle shot of a giant balance scale in a town square, one pan piled with grandparents' walking canes tipping down, the other pan with a few children's toys going up, citizens watching curiously","holding a toy"),
("16","고령화·고령·초고령 사회","fisheye wide shot of a grand three level stone staircase in an old European town, more cheerful elderly people on each higher step, a grandma doing a skateboard trick at the top while friends cheer","carrying a cake"),
("17","피라미드형 · 아래가 넓어","high angle shot of a lively village school yard in Africa crowded with many happy children in uniforms playing, few elderly people resting under a big tree","playing tag with kids"),
("18","종형에서 방추형","quiet cinematic long shot of a Japanese town street in cherry blossom season, many elderly people strolling, a nearly empty small playground with only one child on a slide","pushing the empty swing"),
("19","저출산 고령화 대책","split screen composition, left a bright modern daycare center with parents dropping off babies, right a senior cafe where a grandpa barista on roller skates serves coffee","serving coffee"),
("20","인구 급증 · 가족계획과 경제 성장","epic golden hour drone shot rising over a bustling South Asian city with new apartment buildings, schools and a growing market, families walking to work and school, hopeful mood","waving from a rooftop"),
]
o=[]
for n,ly,sc,g in S:
    p=HEAD+sc+TAIL.format(g=g)
    h=re.findall(BAN,p.split(' --sref')[0],re.I)
    if h: print('BAN',n,h)
    o.append(["14-"+n,ly,p])
NG=(" --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 20 --ar 16:9 --v 7")
for n,ly,sc in [
 ("NG1","NG · 논에서 꽈당","funny blooper behind the scenes shot: a cute 3D vinyl chibi girl with bright red bob hair in shiny red armor slipped and sat down in a muddy rice paddy, mud on her cheek, laughing, a cute chibi boy with short chestnut brown hair in light green armor holding his belly laughing, a duck staring at them, a blank film clapperboard on the ground, photorealistic background, no text, no letters"),
 ("NG2","NG · 시소에서 붕","funny blooper behind the scenes shot: a cute 3D vinyl chibi boy with short chestnut brown hair in light green armor launched into the air from a big wooden seesaw with a surprised face, a cute chibi girl with bright red bob hair in shiny red armor sitting on the other end eating a donut, a film crew with a boom microphone laughing, photorealistic schoolyard, no text, no letters"),
]:
    h=re.findall(BAN,sc,re.I)
    if h: print('BAN',n,h)
    o.append(["14-"+n,ly,sc+NG])
json.dump(o,open('mj_ts2_14.json','w'),ensure_ascii=False,indent=0)
print(len(o),'ok')
