# 02곡 (2026-12-12): 모든 장면에 주인공 듀오, 시대 의상, 재미 요소
import json,re,sys
sys.path.insert(0,'.')
import mj_hs1_a as m
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 25 --ar 16:9 --v 7"
D={
'01':("Goguryeo scholar robes with polka-dot jackets","the girl proudly holding a law scroll while the boy bows so deeply to the monk that his topknot hat falls off"),
'02':("Goguryeo travel robes with feathered caps","both craning their necks up at the giant stele, the boy leaning back so far he tips over and the girl catches him"),
'03':("Goguryeo travel robes","riding on top of a moving wagon full of luggage, the boy hugging a wobbly pile of boxes and a chicken sitting on his head"),
'04':("Baekje silk robes with wide sleeves","on the ship deck carrying a stack of books, the boy seasick and green-faced holding the rail while the girl waves at the sea"),
'05':("Baekje royal robes with gold crown ornaments","holding small lanterns, the boy startled by the little stone guardian beast and hiding behind the girl"),
'06':("Baekje work clothes and headbands","carrying building stones for the new capital, the girl directing with a tiny wooden plan board while the boy balances a stone on his head"),
'07':("Silla sailor clothes with headbands","on the ship pushing a big wooden lion statue, the boy roaring like a lion to scare the islanders while the girl giggles"),
'08':("Silla court robes","catching falling white petals in their hands, the boy sneezing because a petal landed on his nose"),
'09':("colorful Silla youth-corps silk outfits with feathered hats","hiking with the youth corps, the boy out of breath with a huge backpack while the girl reaches the summit first and cheers"),
'10':("Gaya blacksmith aprons and headbands","the girl hammering a glowing iron plate while the boy carries a stack of iron ingots and wobbles"),
'11':("Silla envoy robes with tall black hats","standing behind the envoy holding the letter box, the boy staring wide-eyed at the shiny dragon throne"),
'12':("Baekje commoner robes","standing on the cliff looking at the many ships in the fog, the boy using a rolled-up paper as a telescope"),
'13':("Silla guard uniforms with leather vests","waving goodbye from the riverside camp as the ships sail away, the boy doing a little victory dance"),
'14':("Silla court robes","standing on the beach rocks at sunrise bowing respectfully, a big wave splashing the boy while the girl stays dry"),
'15':("Unified Silla official robes","the girl handing out salary land papers while the boy helps farmers and gets a big hug from a grateful grandmother"),
'16':("Unified Silla guard uniforms with colored collars","standing at the end of the lined-up guards, the boy wearing a collar of a different color by mistake and looking around in panic"),
'17':("Unified Silla student robes","reading Confucian books at the academy, the boy dozing off on an open book while the girl taps his shoulder"),
'18':("Balhae fur-trimmed robes and caps","admiring the tall stone lantern, the boy trying to peek inside the lantern while the girl points at the trading ships"),
'19':("rich local lord robes","standing with the followers on the hilltop fortress, the boy wearing an oversized lord hat that covers his eyes"),
'20':("Goryeo court robes","walking in the ceremony carrying a cushion with a royal seal, the boy tripping on his long robe while the girl steadies the seal"),
}
out=[]
for n,label,sc,h in m.S['02']:
    c,a=D[n]
    sc=sc.replace('toward','to').replace('young hwarang youths','young Silla flower-youth corps members')
    p=("a wide photorealistic scene of Korean history: "+sc+", the two main characters are cute 3D vinyl chibi figurines standing life-size on the ground in the mid-ground, a red-haired girl and a brown-haired boy, wearing "+c+", "+a+", all other people are realistic humans, historically accurate costumes and architecture, museum-quality cinematic detail, realistic documentary photo style like a museum reconstruction, natural light, no text, no letters"+REF)
    hit=re.findall(BAN,p.split(' --')[0],re.I)
    if hit: print('BAN',n,hit)
    out.append(["02-"+n,label,p])
json.dump(out,open('mj_hs1_s02_duo.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s02.json','w'),ensure_ascii=False)
print(len(out))
