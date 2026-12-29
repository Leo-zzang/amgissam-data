# 13곡 신하 옷을 조선 관복(사모·단령)으로 다시 그리기(12-29 형님). 문장은 12/redo8.py와 같다.
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('../12/redo8.py').read().split("S={",1)[0]
exec(src.replace("os.chdir(os.path.dirname(os.path.abspath(__file__)))",""))
KY="the Korean king wears an authentic Joseon red gonryongpo robe with a round gold dragon badge on the chest and shoulders and a black ikseongwan cap with two small wings standing up at the back"
S={
'01':"a king hands a gold plaque to a line of proud smiling officials in red robes who step forward one by one in a sunny palace yard, servants carry chests of silk and rice behind them, high side view. "+KY+". "+SA,
'02':"a rich proud official in a red robe seen from behind stands on a pavilion terrace with both arms spread wide over endless golden rice fields and many farmers at work below, drone like high view. "+SA+". "+CO,
'05':"a kind white-bearded scholar official in a blue robe walks up palace steps leading six handsome young officials in blue robes, the young king at the top opens his arms to welcome them. "+KY+". "+SA,
'06':"three brave handsome young officials in blue robes point and argue at one sweating fat old minister in a red robe who steps back, palace yard, low side view. "+SA,
'08':"an angry handsome young king sits on a wooden throne and throws papers into the air, frightened officials in red robes bow their heads on both sides, dark palace hall with one beam of sunlight. "+KY+". "+SA,
'09':"a handsome young official in a bright blue robe shouts with passion and raises one paper scroll high, other young officials in blue robes behind him raise their fists too, sunny palace yard, low angle close shot. "+SA,
'10':"drone view straight from above, a palace stone yard, one empty wooden chair in the middle, a crowd of officials in blue robes on the left side and a crowd of officials in red robes on the right side stare at the chair and point at each other. "+SA,
'11':"a serious handsome young historian official in a blue robe writes with a brush in a quiet archive room at night full of old books, warm lamp light on his face, two officials whisper behind the shelf. "+SA,
'14':"three sly old officials in red robes kneel before the king and hold up an old open book and point at one page, the king leans forward with a shocked angry face, palace hall. "+KY+". "+SA,
'16':"a young king covers his face with one hand and weeps over an old white silk cloth in his other hand, candles around him, worried officials in red robes stand in the dark behind. "+KY+". "+SA,
'18':"a new young king with a shy bright smile stands at the top of palace steps in golden morning sun, hundreds of officials in red and blue robes in rows bow to him in the big stone yard, wide shot from behind the king's shoulder. "+KY+". "+SA,
'19':"the smiling young king and one handsome young official in a blue robe sit across a low table with an open book and laugh together like friends, sunny palace garden pavilion. "+KY+". "+SA,
'20':"cheerful handsome young scholars in white robes walk through a palace gate, an old official in a red robe points at them one by one with a happy smile and hands them blue robes. "+SA+". "+YU,
'21':"young officials in blue robes close the big wooden doors of an old shrine together and carry out incense burners and bronze bells, an old shrine keeper looks on, autumn trees. "+SA,
'23':"a determined handsome young official in a blue robe crosses out lines with a brush on a very long paper list on a table, angry old officials in red robes reach out their hands to stop him, close low view. "+SA,
'24':"four old officials in red and dark green robes sit in a circle around one small candle at night and whisper with angry eyes and clenched fists, warm strong light and shadow. "+SA,
'28':"two powerful officials, one in a red robe and one in a purple robe, pull hard from both sides on one empty golden wooden throne, officials behind each of them help pull, funny tense scene in a palace yard. "+SA,
'29':"two proud officials face each other nose to nose on palace steps, a big man in a red robe on the left and a thin sly man in a purple robe on the right, their followers stand behind them, side view. "+SA,
'30':"a sly official in a purple robe walks forward alone down palace steps with a winning smile, officials in blue robes kneel on both sides with their heads down, storm clouds and a beam of sunlight. "+SA,
'35':"an old white-bearded scholar and villagers cheer as two carpenters lift a new long blank wooden name board under the roof of a village academy, an official in a red robe claps, pine trees. "+SA+". "+YU,
'36':"big red palace gates swing open and a bright crowd of smiling young officials in blue robes walks in toward the viewer with sunlight behind them. "+SA,
'37':"a calm young low ranking official in a dark blue robe sits at a small desk with a brush, a long line of much older high officials in red robes bend toward him and smile nervously, funny scene. "+SA,
'38':"a handsome young official in a blue robe hands a paper to one of several hopeful officials in blue robes standing in a row, side view, sunny office yard. "+SA,
'39':"officials in blue robes on one side and officials in red robes on the other side of a long table argue loudly and wave papers, loose papers fly in the air, palace meeting hall, low view along the table. "+SA,
'40':"a handsome energetic young official in a blue robe walks out of a tiled wooden house in the glow of sunrise, many young officials in blue robes follow him with bright faces. "+SA,
'41':"a dignified older official in a red robe stands in front of a big tiled wooden house in the glow of sunset, older officials in red robes gather around him. "+SA,
'44':"one big group of officials in blue robes splits into two lines on a forked mountain road, their two leaders look back at each other and point in different ways, high drone like view, autumn trees. "+SA,
'45':"an official in a red robe and an official in a blue robe who were rivals pour tea for each other and laugh, their friends in white, red and blue robes clap around them, sunny wooden hall. "+SA,
'46':"very handsome young official in a bright blue robe looks straight at the viewer with a brave warm smile among yellow maple leaves, other officials behind him, close portrait shot, strong sunlight on his face. "+SA,
}
json.dump({k:f"wide cinematic film still, {v}. {T} --ar 16:9 --style raw --v 8.1 {N}" for k,v in S.items()},open('mj_13k.json','w'),ensure_ascii=False,indent=1)
print(len(S))
