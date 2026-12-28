# 10곡 숏츠 세로 그림: 고른 가로 그림을 이미지 프롬프트로 넣고 9:16으로 다시 그린다. → mj_10v.json, vert_names.json
import json
J=dict(l.split() for l in open('10/jobs_10.txt') if l.strip() and l[0]!='#')
OFF='officials wear plain round collar robes in purple, red and green and a black gauze official hat that hides all of their hair'
V=[('01n_0',"a proud young Mongol envoy in a brown fur hat and a golden robe with a blue fur collar rides a black horse through a Korean palace yard, two Korean officials ride beside him, "+OFF),
('02s_1',"seen from behind, an overseer in white points at hundreds of workers in white hemp clothes and white headbands who carry long wooden beams on a beach shipyard, half built big wooden ships, turquoise bay"),
('03s_0',"big wooden sailing ships with square mat sails tilt on huge turquoise storm waves, sailors hold the ropes on the deck, white foam and sunbeams through dark clouds"),
('04n_3',"an angry Mongol envoy in a fur hat and a dark blue fur trimmed robe sits at a desk with papers in a red pillared Korean hall, four worried Korean officials stand behind him, "+OFF),
('05n_1',"soldiers in fur hats and long coats stand guard at a Korean stone fortress gate with a grey tiled roof in high snowy mountains, one big blue banner on the wall, travelers walk away through the snow"),
('06_3',"high drone view of a large herd of brown and white horses and riders in white running over green Jeju island grassland with black stone walls, a wide green volcano and blue sea behind"),
('07n_0',"a strikingly handsome young Korean king in a golden yellow round collar robe and a black gauze hat rides a white horse out of a stone fortress gate in the snow and raises one arm in joy, cheering soldiers in iron armor and round iron helmets on both sides"),
('08n_0',"a sad young Korean king in a golden yellow round collar robe and a black gauze hat stands on a wooden palace terrace beside a golden royal seat that servants carry away, officials look down, "+OFF),
('09_0',"a greedy Korean noble in a purple silk robe and a black hat opens both arms wide in the middle of a golden rice field, farmers in simple hemp clothes and white headbands stand on both sides and look at him"),
('10_0',"a strikingly handsome strong Korean general in dark iron scale armor with a red cape and a round iron helmet rides a dark brown horse toward the viewer with a fierce brave look, soldiers with red banners behind him, splashing river water"),
('10_3',"close heroic portrait of a strikingly handsome strong Korean general in dark iron scale armor with a red cape and a round iron helmet with a red tassel, he looks straight at the viewer with a brave look, red banners and horsemen behind him, golden side light")]
N=", open calm sky or background in the upper third, vivid clear colors, sharp rich detail, museum accurate Goryeo dynasty costume reconstruction, traditional Korea, tidy Korean faces"
D={}
for i,(k,t) in enumerate(V,1):
    a,b=k.split('_');D[f'10_V{i:02d}']=f"https://cdn.midjourney.com/{J[a]}/0_{b}.png tall vertical cinematic film still, {t}{N} --ar 9:16 --style raw --v 7 --iw 0.8 --no text, letters, Chinese hanfu, wuxia, loose long hair, ponytail, hair bun, short hair, modern haircut"
json.dump(D,open('10/mj_10v.json','w'),indent=1);json.dump([k for k,_ in V],open('10/vert_names.json','w'));print(len(D))
