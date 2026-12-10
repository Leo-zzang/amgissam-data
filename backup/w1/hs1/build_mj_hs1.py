import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
BAN=r'\b(war|battle|attack|invad|conquer|gun|rifle|cannon|sword|bayonet|weapon|blood|kill|dead|death|corpse|massacre|execut|guillotine|slave|chain|whip|opium|drug|burn|fire|bomb|riot|loot|shoot|assassin|violen|nazi|swastika|holocaust|nuclear|atomic|explos|missile|terror|prison|jail|soldier|army|troop|military|black.shirt|dark shirts|toothbrush|side-parted|brown uniform|podium|red banner|pearl harbor|smoke|parading|march toward|suitcase|teen|high school|freshm|skin detail|photorealistic (photo|portrait) of|spear|arrow|flag|banner)'
HEAD="a wide photorealistic scene of Korean history: "
REF=" --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png"
TAIL=(", historically accurate costumes and architecture, museum-quality cinematic detail, in the far background two very tiny chibi figurines, a red-haired girl in red armor and a brown-haired boy in green armor, {g}, barely noticeable, strong chiaroscuro lighting, no text, no letters"+REF+" --ow 3 --ar 16:9 --v 7")
NGT=", photorealistic background, no text, no letters"+REF+" --ow 20 --ar 16:9 --v 7"
G="a cute 3D vinyl chibi girl with bright red bob hair in shiny red armor"
B="a cute 3D vinyl chibi boy with short chestnut brown hair in light green armor"
NG=[("NG1","NG · 고인돌 꽈당",f"funny blooper behind the scenes shot: {G} and {B} trying to push a giant foam prop stone that topples onto a soft mat, a film crew with a boom microphone laughing, a blank film clapperboard"),
("NG2","NG · 한복 소매",f"funny blooper behind the scenes shot: {B} tangled in very long Joseon robe sleeves while {G} laughs holding a gat hat that is too big, a blank film clapperboard on the floor")]
S={}
for f in ['mj_hs1_a.py','mj_hs1_b.py']:
    g={}; exec(open(os.path.join(D,f)).read(),g); S.update(g['S'])
out=[];bad=0
for k in sorted(S):
    for n,ly,sc,h in S[k]:
        p=HEAD+sc+TAIL.format(g=h)
        m=re.findall(BAN,p.split(' --sref')[0],re.I)
        if m: print('BAN',k,n,m);bad+=1
        out.append([k+"-"+n,ly,p])
    if k!='13':
        for n,ly,sc in NG: out.append([k+"-"+n,ly,sc+NGT])
json.dump(out,open(os.path.join(D,'mj_hs1.json'),'w'),ensure_ascii=False,indent=0)
print(len(out),'bad',bad,{k:len(v) for k,v in S.items()})
