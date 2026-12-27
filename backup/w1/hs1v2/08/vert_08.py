# 08곡 숏츠 세로 그림: 고른 가로 그림을 이미지 프롬프트로 넣고 9:16으로 다시 그린다. → mj_08v.json, vert_names.json
import json
J=dict(l.split() for l in open('08/jobs_08.txt'))
V=[('25_0',"a stern Korean general in dark lamellar armor and iron helmet and a proud Korean nobleman in a purple silk robe with a black topknot walking side by side straight toward the viewer through a palace yard at night, faces brightly lit by rows of tall torches, soldiers behind them, a grand tiled palace roof glowing orange"),
('01s_2',"two smiling envoys at a busy harbour, a Chinese official in a crimson silk robe holding a pale green celadon jar and a Korean official in a sky blue silk robe holding books, a big wooden sailing ship behind them"),
('02_0',"seen from behind, an endless column of fur clad Khitan horsemen with dark banners riding over snow toward high white mountains"),
('03r_2',"side view of a calm handsome Korean diplomat in a purple silk robe and black gauze cap raising one finger and smiling, sitting at a low table with small bowls face to face with a big angry Khitan general in red brown fur"),
('04s_1',"a Korean diplomat in a purple silk robe and black gauze cap pointing proudly to the north, a surprised Khitan general in fur beside him, an old stone wall on a mountain behind"),
('05s_0',"a laughing Korean official in a purple silk robe and black cap waving, happy officials and soldiers streaming out of an old stone fortress gate with a grey tiled roof on a green hill, a wide blue river behind"),
('06s_1',"a handsome frightened Korean king in a golden yellow silk robe and black gauze cap galloping on a brown horse toward the viewer through snow with loyal soldiers, a palace glowing orange under smoke behind them"),
('07ls_2',"a young Korean king in a golden yellow silk robe and black gauze cap sitting alone high in a small red lacquered palanquin with golden curtains, open sides and a small flat roof, carried on long poles on the shoulders of soldiers and bearers in white hemp clothes walking through snow toward the viewer, a long line of soldiers and snowy hills behind"),
('08_0',"a white bearded old Korean general in lamellar armor riding a black horse through a shallow mountain river, water spraying, his horsemen behind him"),
('09_2',"a white bearded old Korean general in lamellar armor and a crimson cape galloping on a white horse straight at the viewer, crimson banners and horsemen behind him"),
('10_2',"high view of thousands of Korean horsemen with blue banners crossing a wide golden plain toward mountains, sunbeams through dark clouds"),
('11s_1',"a white bearded old Korean general in iron helmet and lamellar armor on a white horse pointing forward and shouting, horsemen with blue banners charging behind him over snow"),
('12s_1',"hundreds of Korean workers in white hemp clothes carrying wooden poles and stones along a long grey stone wall over green mountains down to a turquoise sea"),
('13_0',"a strikingly handsome young Korean general with a black topknot in lamellar armor with white fur collar and a blue cape riding a black horse straight at the viewer in falling snow, armored horsemen with blue banners behind him"),
('18_3',"a lone Korean general in dark armor standing on a snowy cliff by the northern sea, a long line of soldiers marching to a wooden fort with a tiled pavilion among pine trees, blue banners"),
('21_3',"a big Jurchen envoy in golden silk and fur holding out a white scroll to the viewer in a red pillared throne hall, unhappy Korean officials in purple and crimson robes with black gauze caps around him"),
('20_0',"a laughing Jurchen chief in a golden robe and white fur spreading both arms wide before cheering people, tall torches and yellow banners"),
('28_0',"a Korean monk with a completely shaven head in a dark grey robe and an official in a golden brown robe pointing with a wooden staff at the green mountains above a river town, officials in crimson robes and black caps around them"),
('29ts_2',"a cheering Korean monk with a completely shaven head in a dark red robe raising both arms and a laughing young Korean king with a black topknot in a golden yellow silk robe holding a black imperial crown with hanging strings of beads, smiling soldiers in lamellar armor behind them, palace steps")]
N=", full bodies visible from head to foot, open calm sky or background in the upper third, vivid clear colors, sharp rich detail, museum accurate reconstruction, 11th century Goryeo Korea, East Asian faces"
D={}
for i,(k,t) in enumerate(V,1):
    a,b=k.split('_');D[f'h08_V{i:02d}']=f"https://cdn.midjourney.com/{J[a]}/0_{b}.png tall vertical cinematic film still, {t}{N} --ar 9:16 --style raw --v 7 --iw 0.8 --no text, letters, hanbok skirt, brimmed hat, short hair, bowl cut, bangs, modern haircut"
json.dump(D,open('08/mj_08v.json','w'),indent=1);json.dump([k for k,_ in V],open('08/vert_names.json','w'))
b='war |battle|kill|blood|sword|weapon|burn|attack|enemy|conquer|invad|child|boys'.split('|')
print(len(D),[(k,x) for k,v in D.items() for x in b if x in v.lower()])
