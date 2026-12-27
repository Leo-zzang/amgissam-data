# 07곡 숏츠 세로 그림: 고른 가로 그림을 이미지 프롬프트로 넣고 9:16으로 다시 그린다. → mj_07v.json, vert_names.json
import json
J=dict(l.split() for l in open('07/jobs_07.txt'))
V=[('01r_0',"a strong Korean king in a golden yellow silk robe with a black topknot standing in the center and gripping a big knot of thick ropes in both fists, rival warlords in fur coats and dark iron lamellar armor on both sides pulling their ropes hard, palace courtyard"),
('02r_0',"a laughing Korean king in a golden yellow robe with a black topknot and dark headband opening both arms wide among big grain sacks, happy farmers cheering behind him, golden rice husks flying"),
('03r_0',"a cheerful king in a golden yellow robe opening his arms on a hill with laughing old generals in dark lamellar armor beside him, wide green fields and a river far below them"),
('04r_0',"a handsome Korean king in a golden yellow silk robe with a black topknot and headband hugging a weary prince in a torn dusty crimson robe, light snow, a long line of tired refugee families with ox carts at a wooden city gate behind them"),
('05r_3',"a dignified white haired old man in a white silk robe walking into a country office yard, local clerks in purple and red robes and black gauze caps bowing and offering a basket of yellow fruit, a proud rooster in front"),
('07_3',"a handsome young man in a fine blue robe with a black topknot sitting on a white horse and turning back to wave goodbye with a brave smile, guards leading the way through an old stone wall gate, dawn light"),
('08_0',"high drone view of a long column of horsemen with blue banners marching north along a wide shining blue river below an old low stone fortress on a cliff, distant mountains"),
('06_2',"a strikingly handsome Korean king in golden iron lamellar armor with a black topknot and a long blue cape galloping on a white horse straight at the viewer through a shallow river, horsemen with blue banners behind him, water spraying"),
('09_2',"a white bearded old king in a golden yellow silk robe and black gauze cap sitting and reading a long scroll aloud, princes in white robes and black gauze caps kneeling and listening with tears, warm candle light, red pillars"),
('11_1',"freed Korean men and women in plain hemp clothes with topknots cheering with both fists in the air around a big bronze brazier with orange flames in a sunny government yard"),
('13r_3',"high view of hundreds of scholars in white robes and black caps sitting on straw mats in neat rows writing with brushes in a huge sunny palace courtyard, an examiner in a red robe walking between the rows, pine covered mountain behind"),
('16_0',"a white haired old minister in a red robe unrolling an enormously long scroll across the floor of a bright throne hall toward a young king in a golden yellow robe, officials in red, green and purple robes watching"),
('17r_2',"a young Korean king in a golden yellow silk robe and black gauze cap standing before a long line of governors in red round collar robes and black gauze caps, each with a saddled brown horse, palace gate behind")]
N=", full bodies visible from head to foot, open calm sky or background in the upper third, bright sunlight, vivid clear colors, sharp rich detail, museum accurate reconstruction, 10th century Goryeo Korea, ancient Korean people with topknots and East Asian faces"
D={}
for i,(k,t) in enumerate(V,1):
    a,b=k.split('_');D[f'h07_V{i:02d}']=f"https://cdn.midjourney.com/{J[a]}/0_{b}.png tall vertical cinematic film still, {t}{N} --ar 9:16 --style raw --v 7 --iw 0.8 --no text, letters, hanbok skirt, brimmed hat, short hair, bowl cut, bangs, modern haircut"
json.dump(D,open('07/mj_07v.json','w'),indent=1);json.dump([k for k,_ in V],open('07/vert_names.json','w'))
b='war |battle|kill|blood|sword|weapon|burn|attack|enemy|conquer|invad|child|boys'.split('|')
print(len(D),[(k,x) for k,v in D.items() for x in b if x in v.lower()])
