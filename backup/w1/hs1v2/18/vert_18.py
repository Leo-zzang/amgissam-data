# 18곡 숏츠 세로 그림(1절+후렴) + 숏츠 썸네일(w1). python3 vert_18.py <img18이 있는 커밋> → mj_18v.json
import json,sys
B=f"https://raw.githubusercontent.com/Leo-zzang/amgissam-data/{sys.argv[1]}/backup/w1/hs1v2/video/img18/"
SA="officials wear authentic Joseon Korean samo hats (a stiff black two-step rounded cap with no brim and two flat oval black wings pointing sideways) and plain round-neck Joseon danryeong robes with one square crane badge on the chest"
N="--no text, letters, Chinese hanfu, Ming dynasty, wuxia, long loose hair, ponytail, tall cone hat, short modern hair"
T=", open sky or background in the upper third, bright light, vivid clear colors, sharp rich detail, museum accurate Joseon dynasty costume, tidy handsome Korean faces"
V=[('w1','50_2',"a very handsome young Korean merchant with a big joyful laugh in a black horsehair gat hat and a blue silk coat tosses a handful of round brass coins with square holes toward the viewer, coins fly and sparkle all around, a crowded Joseon market street behind him, strong golden rim light"),
('01','01_1',"Korean farmers in cotton clothes line up in a village, one carries a rice sack, one carries small jars, one carries a shovel, a clerk in a black hat writes at a low table"),
('02','02_1',"Korean farmers in white harvest a golden rice field, a tax clerk in a black hat counts rice bundles at a small table"),
('04','04_0',"a poor Korean farmer in white shows an empty basket, a stern tax clerk in a dark blue coat and black hat holds a paper and points, villagers watch"),
('05','05_0',"a greedy Korean merchant in a green silk coat hands a money pouch to an official on a wooden porch, a poor farmer in white kneels and pleads beside a cart of straw sacks"),
('06','06_1',"Korean officials in red and blue robes lean over a long table full of rice bowls, cotton rolls and coins and discuss"),
('09','09_0',"Korean villagers in white load rolls of cotton and rice sacks on an ox cart in an autumn village"),
('28','28_n1',"Korean merchants in black horsehair hats and blue and white coats trade over wooden boxes of goods in a crowded market"),
('17','17_0',"a smiling Korean woman lifts one roll of white cotton cloth on a farmhouse porch, her husband in white dances with joy with both arms up"),
('35','35_2',"Korean peddlers with huge loads of baskets and pots on wooden back frames walk over a misty mountain pass at sunrise, a small white dog runs with them"),
('34','34_n2',"a beautiful Korean tavern lady in a white jacket and blue skirt serves hot soup at a thatched roof inn in the evening, merchants in black hats sit and smile, warm lantern light")]
D={('w1' if k=='w1' else 'v'+k):f"{B}{n}.jpg tall vertical cinematic film still, {t}{T}. {SA if k=='06' else ''} --ar 9:16 --style raw --v 7 --iw 0.8 {N}" for k,n,t in V}
json.dump(D,open('mj_18v.json','w'),indent=1);print(len(D),max(len(v) for v in D.values()))
