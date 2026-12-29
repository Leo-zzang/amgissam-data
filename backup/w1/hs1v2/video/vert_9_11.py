# 09·11곡 숏츠 세로 그림: 고른 가로 그림을 이미지 프롬프트로 넣고 9:16으로 다시 그린다. → NN/mj_NNv.json, NN/vert_names.json
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
OFF='officials wear plain round collar robes in purple, red and green and a black gauze official hat that hides all of their hair'
JOF='officials wear round collar robes in red, blue and green and a black gauze hat that hides all of their hair'
V={'09':('Goryeo dynasty',[
('01n_1',"plump cheerful civil officials in purple, red and green silk robes sit in the warm front row on a palace porch, behind them soldiers in iron armor and round iron helmets sit on the cold ground in the snow, "+OFF),
('02_0',"funny night banquet, a young smiling official in a purple robe holds a candle under the long black beard of a big general in dark armor and a round iron helmet, thin smoke rises from the beard, the general opens his eyes and mouth wide in shock"),
('03_3',"a furious general in dark iron armor and a round iron helmet strides down the steps of a country pavilion at night, officials in purple and red robes hurry away, soldiers with torches, sparks in the air"),
('04_0',"a strikingly handsome strong Korean general in dark iron armor, a round iron helmet with a red tassel and a red cape rides a white horse toward the viewer with a fierce brave look, soldiers with torches and red banners behind him"),
('05n_3',"four Korean generals in iron armor, red coats and round iron helmets walk one after another down the wide steps of a palace hall toward the viewer, a carved wooden chair behind them"),
('06n_2',"a powerful calm Korean lord with a grey beard in a purple silk robe and a black gauze hat walks through a palace corridor toward the viewer, generals in armor and round iron helmets bow their heads on both sides"),
('07n_3',"two long rows of Korean generals in iron armor and round iron helmets sit on the floor on both sides of a long low table with a map in a bright wooden hall, seen from above"),
('08n_0',"a determined Korean official in a dark green robe and a wide black hat rides a brown horse up a mountain road and points forward, soldiers with blue banners follow him past thatched houses"),
('10_0',"a stern handsome Korean lord in a black silk robe sits behind a desk with high stacks of papers, rows of officials with papers behind him, tall shelves of books, "+OFF),
('14s_0',"high drone view of three columns of Korean soldiers, one in blue with blue banners, one in red with red banners, one in yellow with yellow banners, joining together on a green field by the sea"),
('15_0',"two strong handsome Korean brothers in rough hemp clothes and wide cloth headwraps that hide all of their hair stand side by side on a hill and shout with raised fists, hundreds of village men with hoes cheer behind them"),
('22_0',"high view of a long line of wooden boats carrying a Korean king in a golden yellow robe and his officials over a wide green sea strait toward an island with a stone wall, many white seagulls fly around"),
('24s_0',"a brave handsome young Korean buddhist monk with a shaved head in a grey robe and a dark red sash draws a big wooden bow and aims past the viewer, mountain fortress and villagers in white behind him")]),
'11':('early Joseon dynasty',[
('01_2',"a proud Korean king with a short grey beard in a blue royal robe with a round golden dragon emblem and a black silk royal cap raises both fists in joy on palace steps, soldiers in red coats and round iron helmets with blue banners behind him"),
('02s_2',"a Korean king in a blue royal robe with a round golden dragon emblem and a black silk royal cap writes with a huge brush on a big white paper on the floor, kneeling officials watch, "+JOF),
('03_3',"drone view of a long royal procession with a wooden palanquin and people in white and red clothes walking along a river toward green land under high grey granite mountains"),
('04_2',"high drone view of a very long Korean royal shrine building with a dark grey tiled roof and red wooden columns, a line of officials in red robes walks over the wide stone yard, pine forest"),
('05_2',"a Korean king in a blue royal robe with a round golden dragon emblem and a black silk royal cap puts a wooden bowl full of golden grain on a square stone altar in a pine forest, officials in red and blue behind him"),
('06_3',"a joyful handsome Korean scholar official in a blue robe and a black gauze hat opens both arms wide on the building site of a big palace, carpenters lift wooden beams, tiled roofs behind him"),
('07s_3',"a confident Korean minister in a dark blue robe and a black gauze hat stands at a long table with a big city plan and explains it, officials in red robes on both sides look at the plan, "+JOF),
('08n_3',"a strong handsome Korean king in a red royal robe with a round golden dragon emblem and a black royal hat rides a brown horse through a palace yard toward the viewer, a minister in a blue robe walks beside him and reports, long rows of officials on both sides, "+JOF),
('09s_0',"a kind smiling handsome Korean king in a red royal robe with golden dragon emblems and a black silk royal cap reads a big open book at night, warm glowing lights float around him, scholars in blue robes behind him"),
('10_3',"a stern strong Korean king with a black beard in a dark red royal robe with a round golden dragon emblem and a black silk royal cap looks straight at the viewer, officials stand far behind him in the palace yard"),
('11_2',"a happy handsome young adult Korean king in a red royal robe with a round golden dragon emblem and a black silk royal cap raises a finished old book high in one hand, cheering officials behind him, "+JOF)])}
for n,(era,L) in V.items():
    J={}
    for l in open(f'{n}/jobs_{n}.txt'):
        q=l.split()
        if len(q)==2 and l[0]!='#':J[q[0]]=q[1]
    T=f", open calm sky or background in the upper third, vivid clear colors, bright light, sharp rich detail, museum accurate {era} costume reconstruction, traditional Korea, tidy Korean faces"
    D={}
    for i,(k,t) in enumerate(L,1):
        a,b=k.split('_')
        D[f'{n}_V{i:02d}']=f"https://cdn.midjourney.com/{J[a]}/0_{b}.png tall vertical cinematic film still, {t}{T} --ar 9:16 --style raw --v 7 --iw 0.8 --no text, letters, Chinese hanfu, wuxia, loose long hair, ponytail, hair bun, short hair, modern haircut"
    json.dump(D,open(f'{n}/mj_{n}v.json','w'),indent=1);json.dump([k for k,_ in L],open(f'{n}/vert_names.json','w'));print(n,len(D))
json.dump({**json.load(open('09/mj_09v.json')),**json.load(open('11/mj_11v.json'))},open('video/mj_v9_11.json','w'),indent=1)
