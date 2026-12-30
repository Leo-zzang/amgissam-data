# 15곡 숏츠 세로 그림 + 숏츠 썸네일(w1 눈 산성의 왕). python3 vert_15.py <커밋> → mj_15v.json
import json,sys
B=f"https://raw.githubusercontent.com/Leo-zzang/amgissam-data/{sys.argv[1]}/backup/w1/hs1v2/video/img15/"
SA="officials wear authentic Joseon Korean samo hats (a stiff black two-step rounded cap with two flat oval black wings pointing sideways) and plain solid color round-neck Joseon danryeong robes with one square crane badge on the chest"
KI="the Korean king wears an authentic Joseon black ikseongwan cap with two small wings standing up at the back and a red gonryongpo robe with a round gold dragon badge"
N="--no text, letters, Chinese hanfu, Ming dynasty, wuxia, crossed collar robe on officials, long loose hair, ponytail, tall cone hat, short modern hair"
G="blockbuster Korean historical film still, strong golden rim light, vivid saturated colors, razor sharp photorealistic detail"
T=", open sky or background in the upper third, bright light, vivid clear colors, sharp rich detail, museum accurate Joseon dynasty costume, tidy handsome Korean faces"
V=[('01','01_0',"a young Korean king in a red dragon robe points and directs workers who rebuild a burned wooden palace gate at sunrise, officials study a plan on a table"),
('02','02_1',"a Korean king in a red dragon robe and officials in red and blue robes write in a big book while farmers pour golden grain, village with thatched roofs"),
('03','03_0',"a messenger in a red robe on a black horse rides through a palace gate holding up a golden scroll, officials hurry behind him"),
('04','04_0',"a Korean king in a red dragon robe leans over a map by candle light and whispers to a general in studded armor and a helmet"),
('05','05_1',"an old Korean general in black studded armor and a helmet raises one hand to stop his men on a snowy hill, long lines of riders far behind"),
('06','06_0',"a Korean king in a red dragon robe sits on his throne and holds out both open palms, one envoy in red on the left and one envoy in blue with a fur hat on the right both pull at him"),
('07','07_1',"peaceful Korean spring village, a farmer plows a field with a brown ox, women in hanbok carry baskets on their heads, pink blossoms"),
('12','12_1',"a new Korean king in a red dragon robe walks up wide stone palace steps, long rows of officials bow in the yard"),
('27','27_1',"big old iron cannons on wooden wheels in the snow with bright smoke, soldiers in armor beside them, a Korean mountain fortress wall far behind"),
('33','33_1',"a Korean king in a red dragon robe on a white horse watches a long line of soldiers in blue uniforms training with old muskets, white smoke, field with banners"),
('43','43_1',"many Korean officials in red and blue robes crowd around a big table full of papers in a wooden hall, clerks carry stacks of books")]
D={'v'+k:f"{B}{n}.jpg tall vertical cinematic film still, {t}{T}. {KI if k in('01','02','04','06','12','33') else SA if k in('03','43') else ''} --ar 9:16 --style raw --v 7 --iw 0.8 {N}" for k,n,t in V}
D['w1']=f"tall vertical film still, a proud strikingly handsome young Korean king looks straight at the viewer, waist up in the middle of the frame with his whole hat visible, standing on a snowy stone fortress wall at blue dusk with falling snow. {KI}. a long line of torches runs along the winding Korean mountain fortress wall behind him, open dark blue sky in the upper third, {G} --ar 9:16 --style raw --v 8.1 {N}"
json.dump(D,open('mj_15v.json','w'),indent=1);print(len(D),max(len(v) for v in D.values()))
