# 12-29 형님 "썸네일이 약하네": 13·15 썸네일용 그림. 주인공은 오른쪽에 크게, 왼쪽은 글씨 자리.
import json
REF="https://cdn.midjourney.com/cc3e98aa-ec09-4d6d-b918-d20bb4233844/0_2.png"
F="strikingly handsome clean young Korean actor face, sharp jawline, fierce shining eyes looking straight at the viewer, face large and sharp"
R="epic Korean historical film poster, low angle close shot, hero large on the right half of the frame, darker calm area on the left third, dramatic golden rim light, vivid clear colors, sharp photorealistic detail"
SA="black Joseon samo hat with two flat oval side wings, plain blue round-neck Joseon danryeong robe with one square crane badge on the chest and a stiff belt"
KI="black Joseon ikseongwan royal cap with two small upright wings, red Joseon gonryongpo royal robe with a round gold dragon badge on the chest and shoulders"
AR="black lacquered Joseon helmet with a gold ridge and a red tassel on top, red velvet Joseon dujeonggap coat armor covered with rows of round brass studs"
N="--no text, letters, Chinese hanfu, wuxia, long hair, hair bun, ponytail, tall cone hat, beard"
S={
'13t1':f"a brave young Joseon Korean official raising one arm with a paper scroll in his fist, {F}, wearing a {SA}, behind him two huge crowds of officials, one side all in red robes and one side all in blue robes, rush toward each other in a stormy palace yard, hundreds of papers whirling in the wind, lightning in the dark sky",
'13t2':f"two rival young Joseon Korean officials stand face to face very close, noses almost touching, glaring with burning eyes, both strikingly handsome Korean actor faces with sharp jawlines, one in a deep red danryeong robe and one in a bright blue danryeong robe, both wearing black Joseon samo hats with two flat oval side wings and a square crane badge on the chest, flying papers and golden sparks between them, Joseon palace gate behind, red light on one side and blue light on the other side",
'13t3':f"a furious young Joseon Korean king strides forward down the palace steps, {F}, wearing a {KI}, burning paper scrolls and glowing embers swirl around him in the night, rows of kneeling officials in red and blue robes far behind",
'15t1':f"a heroic young Joseon Korean general on a rearing black horse gallops toward the viewer through deep snow, {F}, wearing a {AR}, snow spray and breath mist, a huge line of cavalry with banners on the white mountain ridge behind him, cold blue morning light with a golden sun",
'15t2':f"a proud young Joseon Korean king stands on a snowy stone fortress wall at dusk, {F}, wearing a {KI} with snowflakes on the shoulders, wind lifts his wide sleeves, long rows of torches on the winding mountain fortress wall and countless campfires in the snowy valley behind him",
'15t3':f"a calm powerful young Joseon Korean king holds out both open palms to stop two armies, {F}, wearing a {KI}, on his left side far behind soldiers with red banners, on his right side far behind riders with blue banners, snow and dust clouds rising, bright sun breaking through dark clouds",
}
json.dump({k:f"{R}, {v} --ar 16:9 --style raw --v 7 --s 250 --sref {REF} --sw 60 {N}" for k,v in S.items()},open('mj_thumb2.json','w'),ensure_ascii=False,indent=1)
# 둘째 판(v8.1): 첫 판은 얼굴은 멋있지만 모자·옷이 중국풍이라 조선 옷 문장으로 다시
SA2="authentic Joseon Korean samo hat (a stiff black two-step rounded cap with two flat oval black wings pointing sideways at the back), a plain solid color round-neck Joseon danryeong robe with a small white inner collar, one square embroidered crane badge on the chest, like a real Joseon official portrait"
KI2="authentic Joseon black ikseongwan cap with two small wings standing up at the back, authentic Joseon red gonryongpo robe with a round gold dragon badge on the chest and shoulders and a small white inner collar"
AR2="authentic Joseon Korean helmet, a smooth black lacquered iron bowl with thin gold ridges and a tall spike with a red tassel on top and red studded cloth flaps beside the cheeks, red velvet Joseon dujeonggap coat armor covered with neat rows of small round brass studs"
G="blockbuster Korean historical movie poster, extremely handsome young Korean leading actor, clean shaven smooth skin, sharp jawline, intense shining eyes, face large and brightly lit, strong golden rim light, vivid saturated colors, razor sharp photorealistic detail"
N2="--no text, letters, Chinese hanfu, Ming dynasty, wuxia, crossed collar robe, hair bun, long loose hair, tall cone hat, dirt on face"
U={
'13u1':f"two rival handsome young Joseon Korean officials face each other in close side profile, almost nose to nose, glaring with burning anger, left man in a bright red robe, right man in a bright blue robe, both wearing {SA2}. white papers whirl through the air between them, hundreds of red robed officials behind the left man and hundreds of blue robed officials behind the right man, stormy golden sky over a Joseon palace gate, {G}",
'13u2':f"a brave young Joseon Korean official on the right side of the frame looks straight at the viewer and thrusts a paper scroll forward toward the camera, he wears a bright blue {SA2}. behind him angry old officials in red robes point fingers at him, white papers fly everywhere, dark storm clouds with golden light, low angle, {G}",
'15u1':f"a heroic young Joseon Korean general on the right side of the frame rides a white horse straight at the viewer at full gallop, powder snow explodes under the hooves, he wears {AR2}. a wide line of Joseon riders with red banners behind him, snowy mountains, bright blue sky and low golden sun, low angle, {G}",
'15u2':f"a proud young Joseon Korean king on the right side of the frame turns his head and looks straight at the viewer, standing on a snowy stone fortress wall at blue dusk with falling snow, he wears {KI2}. a long line of torches runs along the winding Korean mountain fortress wall behind him, soldiers in black felt hats, waist up, {G}",
}
json.dump({k:f"{v} --ar 16:9 --style raw --v 8.1 {N2}" for k,v in U.items()},open('mj_thumb3.json','w'),ensure_ascii=False,indent=1)
# 14곡(임진왜란)도 같은 느낌으로
YI=f"a heroic Joseon Korean admiral with a short neat beard, handsome commanding face, looks straight at the viewer, he wears {AR2}"
G4=G.replace(', clean shaven smooth skin','').replace('young ','')
W={
'14u1':f"{YI}, standing on the deck on the right side of the frame. behind him on the left a huge wooden Joseon turtle ship with a carved dragon head and an iron spiked roof breaks through giant waves, white smoke bursts from the dragon mouth, sea spray everywhere, dramatic golden storm sky, low angle, waist up, {G4}",
'14u2':f"a huge wooden Joseon turtle ship with a carved dragon head at the bow and a low rounded iron spiked roof charges straight at the viewer through giant waves on the right side of the frame, thick white smoke and orange glow pour out of the dragon mouth, sea spray explodes, a fleet of Joseon panokseon ships behind, dramatic golden storm sky, very low angle, blockbuster historical movie poster, vivid saturated colors, razor sharp photorealistic detail",
'14u3':f"{YI}, pointing forward with one arm on the deck of a wooden Joseon warship, waist up, large in the lower two thirds of the tall frame. behind him a huge wooden turtle ship with a carved dragon head breaks through giant waves, sea spray, open dramatic golden storm sky in the upper third, {G4}",
}
json.dump({k:f"{v} --ar {'9:16' if k=='14u3' else '16:9'} --style raw --v 8.1 {N2}" for k,v in W.items()},open('mj_thumb4.json','w'),ensure_ascii=False,indent=1)
