import json,re
G="helper detail: {h}. the girl guide is a small apricot curly-haired toy poodle puppy in a red beret, navy explorer jacket with brass buttons and a brown leather satchel; the boy guide is a small golden Jindo puppy with pointy ears and a curled tail, brass flying goggles on its forehead, mustard jacket and green scarf; both wear a touch of {c}"
T=(", the historical event is the main subject filling the center, the two puppy guides are small at the edge helping, cute 3D vinyl figure chibi style with big sparkly eyes, photorealistic detailed real-location background, strong chiaroscuro lighting, life-size on real ground, no diorama, no text, no letters, no flags, no modern suits"
 " --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/2474327d-a7d7-4e7b-b884-211e177e723a/0_3.png --ow 15 --ar 16:9 --v 7")
EDO="Edo-period Japanese costume"; MEI="Meiji-era costume"
S=[
("21","개항 뒤 불만 폭발, 존왕양이","Kyoto 1863, a crowded street beside a vermilion shrine gate at dusk, angry townspeople and young samurai in hakama raising paper lanterns and shouting together, empty rice barrels outside shops, worried merchants closing wooden shutters","the Jindo guide holds a lantern high, the poodle guide comforts a crying merchant",EDO,""),
("22","양복·단발·태양력 문명개화, 식산흥업, 학교","Ginza brick street in Tokyo 1877, gas street lamps, people in a mix of kimono and new Western suits and dresses, a barber cutting off a samurai topknot on the sidewalk, a shop selling big wall calendars, children with school bags running into a new Western-style wooden elementary school","the poodle guide holds a mirror for the man with the new haircut, the Jindo guide carries school books",MEI,"a Shiba Inu puppy wears a tiny bowler hat"),
("23","홋카이도 개척, 류큐는 오키나와현으로","split composition, left side snowy Hokkaido plains in the 1870s with settlers in fur coats building wooden farmhouses and plowing fields under mountains, right side the red Shuri Castle in Okinawa under tropical sun where Ryukyu court officials in colorful robes sadly hand over a seal to Meiji officials","the Jindo guide shovels snow on the left side, the poodle guide holds a hibiscus flower on the right side","Meiji-era and Ryukyu costume",""),
]
BAN=r'\b(war|battle|attack|invad|conquer|gun|rifle|cannon|sword|bayonet|weapon|blood|kill|dead|death|corpse|massacre|execut|guillotine|slave|chain|whip|opium|drug|smok(e|ing) (pipe|opium)|burn|fire|bomb|riot|loot|child labor)'
out=[];md=['# 08 추가 장면 3장','','형님이 한 장씩 붙여 넣어 주세요 (장당 1분 이상 간격, Relax 가능).','']
for n,ly,scene,h,c,fun in S:
    p=scene+('. funny detail: '+fun if fun else '')+'. '+G.format(h=h,c=c)+T
    body=p.split(' --sref')[0]
    hits=re.findall(BAN,body,re.I)
    if hits: print('BAN',n,hits)
    out.append(['08_'+n,p]);md+=[f'## 08-{n} · {ly}','',p,'']
json.dump(out,open('mj08_add.json','w'),ensure_ascii=False,indent=0)
open('mj08_add_paste.md','w').write('\n'.join(md))
print(len(out))
