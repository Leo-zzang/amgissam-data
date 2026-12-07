import json,re
src=open('mj_ts2_1516.py').read()
exec(src.split("S={")[0])
REF2=" --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60"
big=", photorealistic background, strong chiaroscuro lighting, no text, no letters, no flags"+REF+" --ow 15 --ar 16:9 --v 7"
P=[
("14-14c","형님: 주인공들이 받치고 그 위에 노인들",HEAD+f"low angle shot in a sunny town street, {G} and {B} standing side by side in the center, together lifting a big wooden platform high above their heads with determined cheerful faces, on top of the platform many smiling grandparents sit drinking tea and waving, townspeople clapping around them"+big),
("14-15c","형님: 항아리 모양 인구표를 주인공이 가리킴",HEAD+f"eye level shot in a bright classroom, a giant population chart on the wall made of stacked horizontal colored wooden bars forming an urn shape, narrow at the bottom, widest in the upper middle, {G} pointing at the narrow bottom bars with a long wooden pointer, {B} beside her nodding with a surprised face, students watching"+big),
("14-16c","형님: 초고령·고령·젊은이 함께 마라톤",HEAD+"wide tracking shot of a city marathon on a sunny riverside road, very old runners with white hair, older runners and young runners all jogging together side by side smiling, a grandmother high-fiving a young runner, crowds cheering with balloons"+TAIL.format(g="cheering at the roadside")),
("14-17c2","형님: 시골 장터 야채·수레·뭉게구름·바오밥",HEAD+"wide shot of a lively rural village market in Kenya, farmers selling colorful fresh vegetables on wooden stalls, wooden carts rolling along the dirt road, a giant baobab tree, big fluffy cumulus clouds in a bright blue sky, young families with many children shopping"+TAIL.format(g="buying a basket of vegetables")),
("14-NG2c","형님: 낙타에서 떨어져 스태프가 들것·의료장비로 치료",f"funny blooper behind the scenes shot in the Sahara desert: {B} wearing sunglasses lying on a stretcher on the sand after slipping off a camel, laughing with a small bandage on his knee, film crew staff in vests rushing around him with a first aid kit and medical bag, {G} fanning him, the camel looking innocent, a blank film clapperboard on the sand"+NGT),
("16-02c","형님: 주인공 없이, 아기를 쌍둥이로",HEAD+"medium shot centered on a young mother and father smiling looking at twin babies sleeping side by side in a wooden cradle by a window that shows a green forest and clean city, cinematic detail, soft morning light, strong chiaroscuro lighting, no text, no letters, no flags"+REF2+" --ar 16:9 --v 7"),
("16-NG2c","형님: F1처럼 수리복 스태프가 바퀴 수리",f"funny blooper behind the scenes shot: a giant wooden tricycle with a fallen front wheel on a park road, a team of film crew staff in matching racing pit crew jumpsuits and helmets swarming around it like a racing pit stop, quickly fixing the wheel with tools, {B} and {G} watching amazed holding juice boxes, a blank film clapperboard"+NGT),
]
for k,l,p in P:
    h=re.findall(BAN,p.split(' --sref')[0],re.I)
    if h: print('BAN',k,h)
json.dump([list(x) for x in P],open('redo_1207.json','w'),ensure_ascii=False,indent=0)
print(len(P))
