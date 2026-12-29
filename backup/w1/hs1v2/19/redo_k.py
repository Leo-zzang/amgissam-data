# 19곡 신하·대원군 옷을 조선식으로 다시(12-29 형님)
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('../12/redo8.py').read().split("S={",1)[0]
exec(src.replace("os.chdir(os.path.dirname(os.path.abspath(__file__)))",""))
DW="the regent is a strong bearded man in his forties in an authentic Joseon dark red danryeong robe with a round gold badge on the chest and a black samo hat with two flat wings"
S={
'01':"a slim gentle nineteen year old new Korean king sits on a wooden throne in a sunny palace hall, his father the regent stands close beside him with one hand on the armrest, officials bow. "+KI+". "+DW+". "+SA,
'02':"the regent walks forward with strong steps through a big palace gate, wind moves his wide sleeves, officials step aside and bow on both sides, low angle. "+DW+". "+SA,
'04':"the regent smiles and puts a black official hat on the head of a happy young scholar in a white robe, other hopeful scholars of all ages wait in line behind him, sunny palace yard. "+DW+". "+SA,
'05':"officials in blue robes push the heavy wooden doors of an old government office closed together, a few old officials in red robes walk out of the yard with sad faces, autumn leaves on the ground. "+SA,
'06':"officials in red robes and military officials in blue robes shake hands across a long table with maps, two office buildings behind them, bright morning. "+SA,
'19':"the regent points at a big drawing of a palace on a table and speaks with passion, carpenters and officials lean in to look, a building site with tall wooden frames behind them. "+DW+". "+SA,
'21':"a worried rich man in a white robe drops coins into a big wooden chest while a stern official in a blue robe holds out his open hand, other people wait in line with money bags, funny scene. "+SA+". "+YU,
'42':"the furious regent stands up and points forward with a shout, papers fly off the table, shocked officials in blue robes step back, palace hall with strong side light. "+DW+". "+SA,
'50':"the regent stands alone on the stone terrace of a huge palace and looks at the sunset sky, wide low view, rows of officials far below in the yard. "+DW+". "+SA,
}
json.dump({k:f"wide cinematic film still, {v}. {T} --ar 16:9 --style raw --v 8.1 {N}" for k,v in S.items()},open('mj_19k.json','w'),ensure_ascii=False,indent=1)
print(len(S))
