import json,re
src=open('mj_ts2_1516.py').read()
exec(src.split("S={")[0])
R=" --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 40 --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 10 --ar 16:9 --v 7"
END=", photorealistic background, strong chiaroscuro lighting, no text, no letters, no flags"+R
P=[
("14-14d","주인공이 받치고 위에 노인들",f"wide low angle shot, a big wooden platform raised high in the air like a stage, on top of the platform six clearly visible white-haired grandparents sitting in chairs drinking tea and smiling, the whole platform is held up from below by two small figures, {G} and {B}, standing underneath with arms raised straining, a town street behind"+END),
("14-15d","항아리형 인구표를 가리킴",f"eye level shot in a classroom, in the center a giant population graph shaped exactly like a clay urn jar: very narrow at the bottom, bulging widest in the upper middle, narrowing again at the top, built from horizontal colored bars stacked symmetrically, {G} points at the narrow bottom of the urn shape with a long wooden pointer, {B} watches"+END),
("14-NG2d","낙타에서 떨어져 들것·의료장비로 치료",f"funny blooper behind the scenes shot in the Sahara desert: a tall camel in the background looking innocent, {B} wearing sunglasses lying on a stretcher being carried by two film crew medics in white vests with medic armbands, another medic with a big first aid kit and bandages, {G} running beside fanning him, a film camera and a blank clapperboard on the sand, photorealistic background, no text, no letters"+R.replace('--ow 10','--ow 20')),
("16-NG2d","F1 피트크루처럼 바퀴 수리",f"funny blooper behind the scenes shot styled exactly like a Formula One pit stop: a giant wooden tricycle stopped on a park road with its front wheel off, six crew members in matching bright red racing suits and full-face racing helmets kneeling around it with power wrenches and car jacks, one crew member holding a lollipop sign, {B} and {G} sitting on the tricycle seat amazed holding juice boxes, a blank clapperboard, photorealistic background, no text, no letters"+R.replace('--ow 10','--ow 20')),
]
for k,l,p in P:
    h=re.findall(BAN,p.split(' --sref')[0],re.I)
    if h: print('BAN',k,h)
json.dump([list(x) for x in P],open('redo_1207b.json','w'),ensure_ascii=False,indent=0)
for k,l,p in P: print(k, p[:60])
