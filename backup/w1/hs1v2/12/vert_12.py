# 12곡: 다시 그리는 16번(가로 3종) + 숏츠·썸네일 세로 그림. → mj_12v.json, vert_names.json
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
J={}
for l in open('jobs_12.txt'):
    q=l.split()
    if len(q)==2 and l[0]!='#':J[q[0]]=q[1]
OF='officials wear plain round collar robes in red, blue and green and a black gauze hat with side wings that hides all of their hair'
T=", bright sunlight, vivid clear colors, sharp rich detail, museum accurate early Joseon dynasty costume reconstruction, traditional Korea, tidy Korean faces"
N="--no text, letters, Chinese hanfu, wuxia, loose long hair, ponytail, hair bun, short hair, modern haircut"
D={}
W=["a handsome sharp eyed young adult Korean royal inspector in a blue robe holds up a paper lantern in a dark storehouse and discovers a shocked rich official in a red robe hugging a big wooden chest full of silver bars, light falls on the shining silver, low angle, "+OF,
"seen from inside a storehouse, two strict handsome Korean royal inspectors in blue robes push the wooden doors wide open, bright sunlight streams in, a frightened official in a red robe drops a tray of silver bars on the floor, "+OF,
"a row of strict Korean royal inspectors in blue robes stand on palace steps, their handsome young adult leader steps forward with wide open eyes and holds out one palm to stop a sneaking official in a red robe who hides a silk bundle behind his back, side view, "+OF]
for i,t in enumerate(W): D[f'w16{"abc"[i]}']=f"cinematic film still, {t}{T} --ar 16:9 --style raw --v 7 {N}"
V=[('01_2',"three old Korean ministers in red silk robes with white beards sit close around a small low table in a wooden palace hall and talk seriously, seen from the front, "+OF),
('02_3',"high view down a very long straight wide palace avenue in old Seoul with tiled government halls on both sides, officials in red and blue robes walk toward the great palace gate and a high mountain at the end"),
('03_0',"a cheerful handsome Korean official in a red robe points at a wooden notice board, happy young men in white robes and black hats who were chosen for office cheer behind him, "+OF),
('04_0',"Korean officials in blue robes stand behind a long row of wooden boxes full of rice and measure the grain, high piles of straw rice sacks behind them, "+OF),
('05_2',"a line of Korean officials in red robes walk over a long red carpet in a palace yard to welcome foreign guests, red parasols, tall flag poles, green willow trees, "+OF),
('06_2',"a strikingly handsome Korean general in dark iron armor and a round iron helmet raises one fist on a stone fortress wall, hundreds of soldiers with blue banners cheer behind him"),
('07s_3',"a stern Korean judge in a red robe sits high on the steps of a wooden government office and points forward, guards stand on both sides, two men in white clothes and white headbands kneel in the yard with their backs to the viewer, "+OF),
('08_2',"cheerful Korean carpenters in white clothes and white headbands lift a huge wooden beam together with ropes at a tall palace building site, blue sky"),
('10_1',"high drone view of hundreds of Korean officials in long rows of red, blue and green robes in the wide stone yard of a grand palace hall, high mountain behind, morning mist"),
('11s_0',"funny scene, three handsome young adult Korean royal secretaries in bright blue robes run through a palace corridor toward the viewer with their arms full of paper scrolls, papers fly in the air, "+OF),
('12_3',"night, a group of stern Korean royal guards in dark red coats and round black felt hats with torches walk through a big wooden gate toward the viewer, warm torch light"),
('13_1',"three handsome Korean officials, one in a red robe, one in a blue robe, one in a green robe, walk side by side down wide palace steps toward the viewer with papers in their hands, "+OF),
('09s_1',"a brave handsome young adult Korean official in a blue robe with a silver crane emblem raises a paper scroll high with both arms in a palace yard, sun behind him, "+OF),
('36_1',"a strikingly handsome young adult Korean scholar who won first place in the state exam, in a green silk robe and a black gauze hat decorated with tall paper flowers, rides a white horse toward the viewer and smiles, pink flower petals rain down, a cheering crowd in white clothes and black hats")]
for i,(k,t) in enumerate(V,1):
    a,b=k.split('_');D[f'x{i:02d}']=f"https://cdn.midjourney.com/{J[a]}/0_{b}.png tall vertical cinematic film still, {t}, open sky or background in the upper third{T} --ar 9:16 --style raw --v 7 --iw 0.8 {N}"
D['x15']=f"tall vertical movie poster photo, close waist up view of a strikingly handsome young adult Korean scholar who won first place in the state exam, green silk robe, black gauze hat decorated with tall colorful paper flowers that hides all of his hair, riding a white horse, he looks straight at the viewer with a proud bright smile, pink flower petals rain down, cheering crowd and palace gate behind him, open sky in the upper third{T} --ar 9:16 --style raw --v 7 {N}"
json.dump(D,open('mj_12v.json','w'),indent=1);json.dump([k for k,_ in V]+['36z'],open('vert_names.json','w'));print(len(D))
