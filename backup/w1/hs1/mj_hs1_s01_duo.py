# 01곡 재제작 (2026-12-10 형님): 모든 장면에 주인공 듀오, 시대 의상, 재미 요소
import json,re,sys
sys.path.insert(0,'.')
import mj_hs1_a as m
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 25 --ar 16:9 --v 7"
# 장면번호: (의상, 듀오 행동 + 웃음 포인트)
D={
'01':("rough fur tunics and bone necklaces","the girl proudly showing a stone hand axe while the boy tries to crack a nut with one and it bounces off his head"),
'02':("simple woven hemp tunics","the girl carrying a pointed-bottom comb-pattern pot that keeps tipping over until the boy sticks it in the sand"),
'03':("hemp tunics with bone hairpins","the girl spinning thread with a spindle whorl while the boy is comically tangled in a long thread"),
'04':("plain hemp work clothes and straw hats","the girl cutting rice ears with a crescent stone knife while the boy carries a heavy rice basket with a tiny sparrow riding on top"),
'05':("hemp work clothes with headbands","both pulling a thick rope with the villagers, the boy straining with a red face and the girl cheering"),
'06':("ceremonial white robes with small bronze ornaments","the girl holding a bronze bell while the boy is blinded by the flash of the bronze mirror and shades his eyes"),
'07':("light ancient white robes with flowing sashes","the girl catching raindrops in a clay bowl while the boy's hair is blown wild by the wind spirit"),
'08':("hemp tunics","peeking into the cave holding a bundle of garlic and mugwort, the boy pinching his nose at the garlic smell"),
'09':("Gojoseon hemp robes with topknots","the girl carrying a grain sack while the boy acts as a tiny helper holding a sack that is bigger than himself"),
'10':("white Gojoseon robes with topknots","pushing a trade cart full of iron tools and silk, a goose stealing a silk ribbon from the cart"),
'11':("fur-lined Buyeo winter robes and fur hats","holding a lantern in the snow, the boy with a frosty runny nose and the girl offering him a fluffy fur scarf"),
'12':("Goguryeo patterned robes with polka-dot jackets","the girl sweeping the yard of the small cottage while the boy peeks over the fence holding a bouquet"),
'13':("Goguryeo patterned robes","the girl pouring tea for the chiefs while the boy dozes off sitting on a cushion in the corner"),
'14':("Okjeo hemp clothes with straw rain capes","the girl holding a rice pot while the boy is chased by a seagull holding a dried fish"),
'15':("Dongye hemp clothes","leading a small pony, the pony nibbling the boy's hair while the girl laughs, a short wooden bow on the boy's back"),
'16':("white ritual robes","the girl ringing a bronze bell while the boy covers his ears, a curious deer peeking from the trees"),
'17':("Samhan farmer clothes with flower crowns","dancing with the farmers at the harvest festival, the boy slipping in the mud of a paddy"),
'18':("Byeonhan work clothes and headbands","stacking iron ingots, the boy wobbling with a tall stack while the girl steadies it"),
'19':("hemp travel clothes with backpacks","walking along the path from the cave toward the kingdom village, the girl reading a map upside down"),
'20':("neat modern Korean school uniforms","sitting at desks in the exam hall smiling confidently, the boy secretly holding a stone hand axe as a lucky charm"),
}
out=[]
for n,label,sc,h in m.S['01']:
    c,a=D[n]
    p=("a wide photorealistic scene of Korean history: "+sc+", the two main characters are cute 3D vinyl chibi figurines standing life-size on the ground in the mid-ground, a red-haired girl and a brown-haired boy, wearing "+c+", "+a+", all other people are realistic humans, historically accurate costumes and architecture, museum-quality cinematic detail, realistic documentary photo style like a museum reconstruction, natural light, no text, no letters"+REF)
    hit=re.findall(BAN,p.split(' --')[0],re.I)
    if hit: print('BAN',n,hit)
    out.append(["01-"+n,label,p])
json.dump(out,open('mj_hs1_s01_duo.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s01b.json','w'),ensure_ascii=False)
print(len(out))
