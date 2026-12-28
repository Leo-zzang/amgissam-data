# 구글 그림 한도 때 MJ Relax 로 그리는 장면(배·이순신 없는 것만)
import json,importlib.util,re
C='cinematic film still, '
T=', everyone caught in the middle of the action, %s, vivid clear colors, sharp rich detail, museum accurate costume reconstruction, late 16th century --ar 16:9 --style raw --v 7 --no text, letters, modern clothes, Manchu queue on Koreans, short hair, bangs'
VIL='Korean villagers in plain white cotton clothes with neat topknots'
S={
'18':('endless golden rice fields under a bright blue sky, happy '+VIL+' carrying rice sheaves on wooden back frames and laughing, calm blue sea and islands far away, drone view','bright sunlight'),
'21':('a giant brand new white Japanese castle keep on high stone walls beside a wide moat, a powerful heavy Japanese lord in black formal kimono on a white horse leading long rows of samurai retainers over a wooden bridge, spring cherry trees','bright spring sun'),
'22':('thousands of Jurchen horsemen in blue and white padded coats and pointed fur trimmed helmets riding across a wide green Manchurian plain with big plain colored banners, a strong middle aged leader in front, dust, low angle','golden sunlight'),
'23':('in a village square at sunrise '+VIL+' raising farm tools, bamboo poles and torches, an old Korean scholar in a white robe and a wide brimmed black horsehair hat calling out from a stone step, women in white handing out rice balls','bright golden morning light'),
'31':('tense talks inside a large tent, a Ming Chinese envoy in a red official robe and a Japanese lord in a dark kimono facing each other over a table with a painted map, a Korean official in a blue round collar robe and black gauze hat standing behind with a worried face','luminous warm light with clear visible faces'),
'43':('wide abandoned rice field full of tall weeds, collapsed thatched cottages, a few tired '+VIL+' looking over the dry cracked land, one lonely old tree','soft bright light'),
'44':('a village courtyard, a Korean official in a blue round collar robe and black gauze hat handing a large blank paper certificate to a rich smiling farmer in white who holds a heavy rice sack, clerks stacking rice sacks, curious villagers with topknots','bright sunlight'),
'46':('Korean potters in white clothes with topknots working at a long climbing kiln in a green mountain village in Japan, one lifting a glowing white porcelain jar with blue flower painting, Japanese villagers in kimono looking amazed','bright sunlight'),
'47':('quiet tatami room open to a garden, Japanese scholars in dark kimono sitting around one old thick Korean book bound with red thread, the teacher turning a page with deep respect, cherry blossoms outside','bright soft daylight'),
'49':('a wooden Korean ship at a harbor pier, hundreds of returning Koreans in white running down the plank and hugging their crying families, a Korean official in a red round collar robe and black gauze hat smiling, hills and tiled gate behind','bright spring sunlight'),
'50':('long grand Korean royal envoy procession through an old Japanese town street, an envoy in a red robe on an open sedan chair, Korean musicians in yellow robes with long brass trumpets and drums, a huge dragon flag, townspeople in kimono crowding both sides, high angle','bright sunlight'),
'52':('peaceful Korean seaside village in the evening, thatched houses with cooking smoke, fishermen in white pulling a net together and laughing, old stone fortress wall on the hill, calm shining sea','golden light'),
}
D={'h14_'+k:C+v+T%l for k,(v,l) in S.items()}
json.dump(D,open('mj_14.json','w'),indent=1)
b='war |battle|kill|blood|sword|weapon|burn|attack|enemy|conquer|invad|child|boys|explosi|slave|naked|dead|poison|execut'.split('|')
print(len(D),[(k,x) for k,v in D.items() for x in b if x in v.lower()])
