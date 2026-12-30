# 16곡 썸네일 그림(u1 장희빈과 인현 왕후 대립, u2 활 쏘는 정조) + 숏츠 세로 그림. python3 vert_16.py <img16이 있는 커밋> → mj_16v.json
import json,sys
B=f"https://raw.githubusercontent.com/Leo-zzang/amgissam-data/{sys.argv[1]}/backup/w1/hs1v2/video/img16/"
SA="officials wear authentic Joseon Korean samo hats (a stiff black two-step rounded cap with two flat oval black wings pointing sideways) and plain solid color round-neck Joseon danryeong robes with one square crane badge on the chest"
KI="the Korean king wears an authentic Joseon black ikseongwan cap with two small wings standing up at the back and a red gonryongpo robe with a round gold dragon badge"
N="--no text, letters, Chinese hanfu, Ming dynasty, wuxia, crossed collar robe on officials, long loose hair, ponytail, tall cone hat, short modern hair"
G="blockbuster Korean historical movie poster, strong golden rim light, vivid saturated colors, razor sharp photorealistic detail"
QA="authentic Joseon Korean royal court dress, short jade green dangui jacket with gold leaf patterns over a wide red silk skirt, hair parted in the center and neatly pinned in a low chignon with a long golden dragon binyeo hairpin"
QB="authentic Joseon Korean plain white silk jeogori jacket with a pale jade skirt, hair parted in the center and neatly pinned in a low chignon with a simple silver binyeo hairpin"
Q=f"two rival breathtakingly beautiful adult Korean queens in their late twenties face each other in close side profile, almost nose to nose, faces large and brightly lit, left queen glares with a proud cold smile, she wears {QA}. right queen looks back calm and strong with tears shining in her eyes, she wears {QB}. pink blossom petals and sparks whirl between them, behind the left queen rows of red robed officials with torches, behind the right queen rows of blue robed officials, stormy golden sky over a Joseon palace, {G}"
D={'u1':f"{Q} --ar 16:9 --style raw --v 8.1 {N}",
'u2':f"a handsome young Joseon Korean king on the right side of the frame gallops straight at the viewer on a black horse and draws a big Korean horn bow, fierce shining eyes, {KI}. riders with blue and red banners charge behind him, dust and golden sunlight, the stone walls of a Korean fortress behind, low angle, {G} --ar 16:9 --style raw --v 8.1 {N}",
'w1':f"tall vertical poster, open sky in the upper third, {Q} --ar 9:16 --style raw --v 8.1 {N}"}
T=", open sky or background in the upper third, bright light, vivid clear colors, sharp rich detail, museum accurate Joseon dynasty costume, tidy handsome Korean faces"
V=[('01','01_1',"a huge decorated royal funeral bier is carried by many Korean men in white mourning clothes through a palace gate at dawn, white banners"),
('02','02_1',"three Korean court women in quiet white and dark hanbok fold mourning clothes in a palace room, shadows of two arguing officials fall on the paper door behind them"),
('03','03_1',"an old Korean scholar official with a white beard in white mourning clothes and a black hat raises one finger and speaks firmly at a low desk, other scholars in white sit behind him"),
('04','04_0',"an old Korean minister with a long white beard in a pale red robe raises three fingers and speaks loudly in a palace hall, officials in blue and green robes sit behind him"),
('05','05_0',"two rows of Korean officials in white mourning clothes point at each other across a palace hall, the king sits on the throne far behind"),
('06','06_1',"Korean officials in blue robes on the left and officials in red robes on the right pull one white mourning coat like a tug of war in a palace yard"),
('07','07_1',"a line of Korean officials in blue robes walks in through a palace gate while a line of men in white clothes walks out, view from above"),
('25','25_1',"a Korean king in a red dragon robe watches workers raise a tall stone monument with ropes in front of a palace gate, officials and people cheer"),
('35','35_1',"a two storey Korean royal library pavilion on a hill above a square lotus pond, scholars in white coats walk up the steps, spring blossoms"),
('38','38_1',"a handsome young Korean king in a red dragon robe gallops on a black horse and draws a bow, soldiers on horses behind him, golden dust"),
('40','40_0',"a round Korean stone fortress gate with a tiled pavilion on top and a long wall over green hills, a colorful royal parade walks around it, view from above")]
for k,n,t in V: D['v'+k]=f"{B}{n}.jpg tall vertical cinematic film still, {t}{T}. {SA if k in('05','06','07','25') else KI if k=='38' else ''} --ar 9:16 --style raw --v 7 --iw 0.8 {N}"
json.dump(D,open('mj_16v.json','w'),indent=1);print(len(D),max(len(v) for v in D.values()))
