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
