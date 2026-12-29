# 11곡 가운데 신하 옷이 중국식으로 보이는 장면만 조선 관복으로 다시(12-29 형님)
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open('../12/redo8.py').read().split("S={",1)[0].replace("os.chdir(os.path.dirname(os.path.abspath(__file__)))",""))
S={
'06':"a wise strong bearded official in a blue robe stands before a brand new palace hall and opens both arms with a proud smile, carpenters in white work on the roof behind him, bright sun. "+SA+". "+CO,
'07':"a wise bearded official in a dark blue robe stands at the head of a long table covered with plans and explains with an open hand, officials in red robes on both sides listen and nod. "+SA,
'14':"officials in red and blue robes lay a big pile of old iron helmets and round shields down in a palace yard and walk away with empty hands, a strict king watches from the steps. "+KI+". "+SA,
'15':"six ministers in red robes stand in one line and hand papers straight to the king on his wooden throne, while three old officials in blue robes stand outside the door with empty hands. "+KI+". "+SA,
'16':"a busy market street, men of all ages in white clothes lift small wooden name tags that hang from their belts and show them to an official in a blue robe, some wear black gat hats, cheerful mood. "+SA+". "+CO,
'28':"a stern powerful man in a red robe with a gold badge stands with crossed arms beside an empty royal wooden throne, a sad slim nineteen year old young man in a plain white robe walks away through the palace door seen from behind. "+SA,
'30':"a big crowd of officials in red and blue robes squeezes together on one tiny patch of green field and argues, dry empty ground all around, funny high drone view. "+SA,
'31':"working officials in blue robes stand in line at a desk and receive paper land deeds with a smile, two old retired officials in white robes and black gat hats walk away with empty hands. "+SA,
'34':"government officials in blue robes stand between two groups, on the left farmers in white bring rice sacks, on the right officials in red robes receive rice sacks, big storehouse behind them, high side view. "+SA+". "+CO,
}
json.dump({k:f"wide cinematic film still, {v}. {T} --ar 16:9 --style raw --v 8.1 {N}" for k,v in S.items()},open('mj_11k.json','w'),ensure_ascii=False,indent=1);print(len(S))
