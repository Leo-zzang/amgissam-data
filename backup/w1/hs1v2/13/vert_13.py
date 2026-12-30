# 13곡: 01 훈구 다시 그리기(가로 3종, v8.1) + 숏츠 세로 그림. → mj_13v.json, vert_names.json(세로 번호→고른 가로 그림)
import json,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'..')
J={}
for l in open('jobs_13.txt'):
    q=l.split()
    if len(q)>=2 and l[0]!='#':J[q[0]]=q[1]
SA="every official wears an authentic Joseon Korean samo hat (a stiff black two-step rounded cap with two flat oval black wings pointing sideways at the back), a plain solid color round-neck Joseon danryeong robe with a small white inner collar, one square embroidered crane badge on the chest, like a real Joseon official portrait"
KI="the Korean king wears an authentic Joseon black ikseongwan cap with two small wings standing up at the back and a red gonryongpo robe with a round gold dragon badge"
G="blockbuster Korean historical film still, handsome Korean faces, strong golden rim light, vivid clear colors, razor sharp photorealistic detail, tiled Joseon palace architecture"
N="--no text, letters, Chinese hanfu, Ming dynasty, wuxia, crossed collar robe on officials, hair bun, long loose hair, ponytail, tall cone hat, short modern hair"
D={}
W=["a powerful middle aged king with a strong gaze stands at the top of wide palace steps and hands a big golden award scroll down to a proud kneeling minister in a red robe, below them open chests full of gold and rolls of silk, rows of smiling ministers in red robes wait for their turn, seen over the king's shoulder, warm sunrise light",
"night, torch light, a powerful prince in a red dragon robe strides through a huge open palace gate straight toward the viewer, a tight group of determined ministers in red robes follows close behind him with torches and lanterns, long shadows on the stone yard, low angle",
"three proud ministers in red robes walk side by side out of a palace hall toward the viewer and raise golden award scrolls high above their heads with triumphant smiles, servants behind them carry chests of silk and gold, the king watches from his throne far behind in the hall, low angle, bright sun"]
for i,t in enumerate(W):D[f'a{i+1}']=f"{t}. {KI}. {SA}. {G} --ar 16:9 --style raw --v 8.1 {N}"
T=", bright light, vivid clear colors, sharp rich detail, museum accurate Joseon dynasty costume, tidy handsome Korean faces"
V=[('02','p02_1',"a proud Korean minister in a dark red robe seen from behind spreads both arms wide on a high wooden pavilion and looks down over endless golden rice fields full of working farmers"),
('03','03_1',"two handsome young Korean scholars in white coats and black hats read books under a huge old tree beside green rice fields, more scholars walk behind them"),
('04','04n_1',"an old Korean teacher and a young scholar in white coats bow over a book in a wooden study hall, rows of students in white behind them, pink blossoms outside"),
('05','p05_1',"young Korean officials in blue robes climb wide palace steps toward a king in red who waits at the top in front of a grand hall, seen from behind"),
('06','p06_0',"three brave handsome young Korean officials in blue robes point and argue at an old minister in a red robe in a palace yard"),
('07','07_0',"Korean scholars in white coats run toward the viewer on a wooden bridge while books and papers fly in a dark storm with golden light"),
('08','p08_1',"an angry young Korean king in a red dragon robe sits on his throne in a dark hall, one beam of light falls on him, ministers in red bow low on both sides"),
('09','p09_3',"a strikingly handsome young Korean official in a bright blue robe shouts and holds paper scrolls high with both arms, other young officials cheer behind him, blue sky"),
('10','p10_0',"view straight down on a palace stone yard, one empty wooden chair in the middle, a crowd of officials in blue robes below and a crowd of officials in red robes above stare at the chair")]
for k,n,t in V:
    a,b=n.rsplit('_',1);p=f"https://cdn.midjourney.com/{J[a]}/0_{b}.png " if a in J else '';D['v'+k]=f"{p}tall vertical cinematic film still, {t}, open sky or background in the upper third{T}. {SA if k not in('03','04','07') else ''} --ar 9:16 --style raw {'--v 7 --iw 0.8' if p else '--v 8.1'} {N}"
D['v01']=f"tall vertical film still, the open sky fills the upper third, {W[2]}. {SA}. {G} --ar 9:16 --style raw --v 8.1 {N}"
D['w1']=f"tall vertical movie poster, two rival handsome young Joseon Korean officials face each other in close side profile, almost nose to nose, glaring with burning anger, left man in a bright red robe, right man in a bright blue robe, their hats fully visible in the middle of the frame, white papers whirl through the air, hundreds of red robed officials behind the left man and hundreds of blue robed officials behind the right man, open stormy golden sky in the upper third above a Joseon palace gate. {SA}. {G} --ar 9:16 --style raw --v 8.1 {N}"
json.dump(D,open('mj_13v.json','w'),indent=1);json.dump({k:n for k,n,_ in V},open('vert_names.json','w'));print(len(D),{k:len(v) for k,v in D.items()})
