# 07곡 다시 그리기(12-27 형님 고르기 결과). 머리는 상투·관모(민족문화대백과 상투 E0027380: 고려도경에 왕부터 서민까지 관·건·복두, '속발'=상투).
import json
HAIR=', every man has long black hair tied up in a topknot on the crown of the head'
N=HAIR+', ancient Korean people with light skin and East Asian faces, bright sunlight, vivid clear colors, sharp rich detail, museum accurate reconstruction, 10th century Goryeo dynasty Korea'
E=' --no text, letters, brimmed hat, hanbok skirt, colorful painted eaves, short hair, bowl cut, bangs, modern haircut'
R1='https://cdn.midjourney.com/0892dd26-1d40-4ee0-8149-6f9c8e678c35/0_3.png '
A=' --ar 16:9 --style raw --v 7'
S={
'01r':"dramatic wide shot in a sunny palace courtyard, in the center a strong handsome Korean king in a golden yellow silk robe and black gauze cap gripping a dozen thick ropes together in both fists, around him a dozen rival warlords in fur coats and iron lamellar armor each pulling his own rope hard in a different direction, straining and shouting, dust flying, a giant tug of war",
'04r':"emotional close scene at an open wooden city gate in light snow, a handsome Korean king in a golden yellow silk robe and black gauze cap hugging a weary Balhae prince in a torn dusty crimson robe tightly with both arms, behind them a long line of tired refugee families with bundles on their backs and ox carts coming in, townspeople running to give them bowls of steaming rice and blankets",
'17r':"impressive side view in a palace courtyard, a young Korean king in a golden yellow silk robe and black gauze cap handing a bronze official seal to the first of twelve governors standing in one long line, all twelve in the same red round collar robe, black leather belt and black gauze cap, each holding the reins of his own saddled horse, an open palace gate and a long road behind them",
'17s':"lively scene at the entrance of a country town with thatched roofs, a handsome Korean governor in a red round collar robe and black gauze cap arriving on a white horse with a bronze official seal held up high in one hand, the first governor ever sent to this town, surprised and happy villagers bowing, waving and running out of their houses, a local clerk nervously dusting off the office gate",
'33r':"funny contrast side view at a big wooden government gate, a smug lazy young Korean nobleman in purple silk and a black gauze cap lounging on an open wooden sedan chair and eating grapes while four servants carry him straight in through the gate, beside the gate a long line of exhausted poor scholars in white robes and black headbands holding tall piles of books and staring at him with open mouths",
'02r':"joyful scene in golden rice fields, a handsome Korean king in a golden yellow silk robe and black gauze cap pushing a big pile of nine grain sacks back to an old farmer and keeping only one small sack beside him, the farmer family jumping and throwing up their arms with delight, sunbeams and flying rice husks",
'18r':"lively bright scene in an open wooden school hall in autumn, handsome Korean students in their twenties in white scholar robes and black cloth caps sitting on the floor reading books aloud together, one of them raising his hand and laughing, an old teacher in a red robe and black gauze cap pointing at an open book, yellow ginkgo leaves blowing in",
'13r':"impressive high angle shot in a huge sunny palace courtyard with pine covered rocky mountain behind, hundreds of Korean scholars in white robes and black cloth caps with topknots sitting on straw mats in neat rows writing the first state examination with brushes on long paper, one biting his brush in panic, one asleep, an examiner in a red robe and black gauze cap walking between the rows",
'30r':"cheerful scene in curving terraced barley fields in spring, a happy Korean farmer in his thirties in simple undyed hemp clothes and a hemp headband guiding an ox and a wooden plough toward us, his wife with a braided bun carrying a lunch basket on her head, neighbours working and laughing behind, a brown dog running ahead",
}
H=", dynamic low angle"
P25="strikingly handsome Korean general in his late twenties, perfect face with sharp jawline, clear bright intense eyes and a faint confident smile, looking straight at the viewer, black topknot with a few loose strands blowing, polished dark iron lamellar armor with golden trim, white fur collar and long red cape flying, "
G={'25r':"epic movie poster shot, "+P25+"galloping on a black horse straight at the viewer along a snowy mountain pass, a great line of Goryeo horsemen in iron helmets with red banners right behind him, snow spraying in golden sunlight",
'25s':"epic movie poster shot, "+P25+"riding a white horse straight at the viewer on a snowy ridge beside a low rough stone wall, beacon smoke rising from the mountain peaks and a line of Goryeo horsemen with red banners behind him, sunrise light"}
D={'h07_'+k:'cinematic film still, '+v+N+A+E for k,v in S.items()}
D.update({'h07_'+k:R1+'cinematic film still, '+v+H+N+A+' --iw 0.35 --s 300'+E+', selfie' for k,v in G.items()})
json.dump(D,open('07/redo_07.json','w'),indent=1)
b='war |battle|kill|blood|sword|weapon|burn|attack|enemy|conquer|invad|child|boys'.split('|')
print(len(D),[(k,x) for k,v in D.items() for x in b if x in v.lower()])
