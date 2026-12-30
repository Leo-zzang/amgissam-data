# 17곡: 17-02 다시 만들기(k1·k2·k3) + 숏츠 세로 그림(1절+후렴). python3 vert_17.py <img17이 있는 커밋> → mj_17v.json
import json,sys
B=f"https://raw.githubusercontent.com/Leo-zzang/amgissam-data/{sys.argv[1]}/backup/w1/hs1v2/video/img17/"
SA="officials wear authentic Joseon Korean samo hats (a stiff black two-step rounded cap with no brim and two flat oval black wings pointing sideways) and plain round-neck Joseon danryeong robes with one square crane badge on the chest"
KI="each king wears an authentic Joseon black ikseongwan cap with two small wings standing up at the back and a red gonryongpo robe with a round gold dragon badge"
N="--no text, letters, Chinese hanfu, Ming dynasty, wuxia, long loose hair, ponytail, tall cone hat, short modern hair"
G="blockbuster Korean historical film still, bright golden sunlight, vivid rich colors, razor sharp photorealistic detail"
D={'k1':f"three handsome adult Joseon Korean kings of three generations sit on three thrones side by side in a palace hall and look trapped and powerless, {KI}. behind each throne old powerful Korean noblemen lean over the kings' shoulders and whisper with cunning smiles, {SA}, {G} --ar 16:9 --style raw --v 8.1 {N}",
'k2':f"three young Joseon Korean kings walk one behind another through a long row of open palace gates from the distance toward the viewer, winter snow behind the last king, red autumn leaves around the second king, spring blossoms around the first king, {KI}. old Korean officials bow on both sides but watch them with cold eyes, {SA}, {G} --ar 16:9 --style raw --v 8.1 {N}",
'w1':f"tall vertical film still, dark snowy sky in the upper third, face in the middle of the frame, a handsome fierce Korean rebel leader in his thirties with a neat topknot and short beard on a rearing black horse raises a burning torch and shouts, dark blue Joseon coat with a black leather armor vest, behind him hundreds of Korean farmers in thick cotton clothes with torches run through the snow, a stone fortress gate with a tiled roof behind, flying sparks and snow, blockbuster Korean historical film still, strong golden rim light, razor sharp photorealistic detail --ar 9:16 --style raw --v 8.1 {N}"}
T=", open sky or background in the upper third, bright light, vivid clear colors, sharp rich detail, museum accurate Joseon dynasty costume, tidy Korean faces"
V=[('01','01_1',"a lost young Korean king in a red dragon robe sits small on a huge golden throne, many officials in blue and red robes lean toward him from both sides, seen from behind the officials"),
('03','03_1',"a beautiful young Korean queen in a green ceremonial robe walks through a palace yard, a row of noblemen in silk robes behind her smile with ambition"),
('04','04_0',"a powerful Korean nobleman in a dark silk robe leans over a low table and puts his hand on a big painted map, other noblemen in blue, green and red robes sit around him, high angle"),
('05','05_1',"rows of Korean officials in red and blue robes laugh around low tables full of documents, one honest official stands outside in the rain"),
('06','06_1',"candle lit night room, a rich Korean man in a dark silk robe pushes a wooden box of coins across a table to a smiling official who holds out a black gauze hat"),
('07','07_0',"thin Korean farmers in white clothes stand beside an empty clay jar in a thatched farmhouse yard, a tax officer in a black hat walks away with a straw sack"),
('21','21_1',"a Korean rebel leader on a black horse rides through a wooden town gate on a snowy night, a crowd of farmers with torches runs behind him"),
('28','28_1',"a brave Korean farmer leader with a white headband points forward, thousands of farmers in white clothes with bamboo sticks march along a river at sunrise, a fortress behind"),
('29','29_1',"Korean farmers in white clothes throw books into a big bonfire in a government office yard at night, sparks fly into the sky"),
('08','08_1',"a Korean tax clerk in a black hat stretches a measuring rope across a golden rice field, an old farmer in white points and protests"),
('10','10_1',"a Korean clerk in a black hat tips a big wooden measuring box while another clerk pours rice into a farmer's bag in front of a grain storehouse")]
for k,n,t in V: D['v'+k]=f"{B}{n}.jpg tall vertical cinematic film still, {t}{T}. {SA if k in('01','03','04','05','06') else ''} --ar 9:16 --style raw --v 7 --iw 0.8 {N}"
json.dump(D,open('mj_17v.json','w'),indent=1);print(len(D),max(len(v) for v in D.values()))
