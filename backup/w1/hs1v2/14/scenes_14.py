# 14곡 임진왜란 그림 문장 (구글 Flow Nano Banana, 16:9). ref=참고 그림 이름
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P='Photorealistic epic cinematic movie still, Joseon Korea in the 1590s. '
E=' Everyone is an adult and caught in the middle of the action, nobody poses for the camera. Museum accurate Joseon Korean clothing, armor and architecture, not Chinese. Bright clear light, vivid rich colors, sharp detail, IMAX epic scale. No blood, no text, no letters, no modern objects.'
KS='Korean soldiers in black felt hats with red tassels and dark blue cotton uniforms'
JP='Japanese Sengoku samurai soldiers in lacquered armor and conical iron hats with tall narrow banners on their backs'
OF='Korean officials in red and blue round collar robes with embroidered chest squares and black gauze hats with flat side wings'
GEN='brass studded long red brigandine coat and a tall iron helmet with a red tassel'
VIL='Korean villagers in plain white cotton clothes with topknots'
PAN='two story wooden Korean panokseon warships with a small command pavilion on deck and long oars'
YI='The same admiral as in the reference image, a dignified handsome Korean admiral in his late forties with a short black beard,'
S={
'01':'Drone view of a peaceful wide valley at golden hour, thatched cottages, golden rice fields, '+VIL+' harvesting and laughing, an ox cart on the road, green mountains.',
'02':'A Korean harbor town in 1510 at dusk, a crowd of angry Japanese harbor residents in kimono with torches rushing out of wooden warehouses along the pier, surprised '+KS+' running to stop them, fishing boats rocking.',
'03':'An urgent night meeting in a wooden palace hall, '+OF+' leaning over a huge painted map of the Korean coast on a low table, one old minister pointing at the southern sea, candle light, faces clear.',
'04':'High balcony of a golden Japanese castle, a small proud old Japanese warlord in a gorgeous gold and black kimono sweeps his folding fan toward the sea, kneeling samurai lords behind him, hundreds of ships gathering in the bay below.',
'05':'Low angle from the sea at dawn, a huge fleet of hundreds of large Japanese atakebune warships with box shaped wooden castles and white sails with simple round crests coming out of thick golden fog toward the viewer.',
'06':'On a stone fortress wall above Busan harbor, a brave Korean commander in a black '+GEN.replace('red brigandine','black brigandine')+' draws a horn bow beside '+KS+' shooting arrows, the bay behind full of Japanese ships.',
'07':'A calm dignified Korean magistrate in a red official robe over armor and a black gauze hat with flat side wings stands upright in a wooden gate tower, a sea of '+JP+' climbing toward the stone wall below, wind and flags.',
'08':'A great charge of Korean heavy cavalry in '+GEN+'s galloping along a wide river bank, water splashing high, led by a fierce general pointing his sword forward, reed fields, mountains, low angle wide shot.',
'09':'Sunset at a wide river below a cliff, a lone riderless white horse standing in shallow water among fallen torn Korean flags, helmets and broken spears, endless Japanese banners on the far hill, sad and quiet.',
'10':'Heavy rain at night, a Korean king in a deep red silk robe with a round gold dragon emblem and a black silk cap with two small upright wings rides a white horse with a bowed head, '+OF+' and servants with paper lanterns and torches walk in mud behind him, a dark palace gate behind them, faces clearly lit.',
'11':'Drone view of the great two story stone gate of old Seoul with a tiled roof, a long river of '+JP+' marching through the empty main street, abandoned houses, gray morning.',
'12':'Extreme close up of a giant Korean war drum on a ship deck at sunrise, a strong Korean drummer in dark blue swings two wooden sticks, dust and water drops jump off the drum skin, golden sea behind.',
'14':PAN+' in a bright blue bay firing cannons in a line with white smoke, Japanese ships with broken masts turning away, Korean sailors in dark blue raising their arms and cheering in the foreground.',
'17':'Japanese cargo ships loaded with rice sacks turning back in panic in a narrow blue strait, a line of '+PAN+' blocks the way across the whole picture, seen from a cliff with pine trees.',
'18':'Endless golden rice fields of southwest Korea under a bright blue sky, happy '+VIL+' carrying rice sheaves, on the far sea a few Korean warships stand guard.',
'19':YI+' in the red studded armor and helmet stands at the bow of his ship at sunrise, close up, wind in his red helmet tassel, sea spray, burning eyes looking to the horizon.',
'20':'A large training ground in front of a palace wall, three groups of Korean soldiers training at the same time: left group firing matchlock guns with white smoke, middle group drawing bows, right group swinging long swords and spears, an officer waving a flag, high angle.',
'21':'Wide view of a brand new giant white Japanese castle keep on stone walls beside a moat in Edo, a powerful heavy Japanese lord in black formal kimono on a white horse leads rows of bowing samurai over a wooden bridge, spring sun.',
'22':'Thousands of Jurchen Manchu horsemen in blue and white padded armor and pointed helmets riding over a green Manchurian plain with big plain colored banners, a strong middle aged leader in front, dust and sunlight.',
'23':'In a village square at sunrise '+VIL+' throw down their hoes and lift bamboo spears, bows and farm tools, an old scholar in a white robe and black horsehair hat shouts from a stone step, women hand out rice balls.',
'24':'A handsome fierce Korean righteous army leader in a flowing bright red coat and black wide brimmed hat on a galloping white horse charges out of a misty reed swamp by a river, '+VIL+' with bows run behind him, Japanese soldiers fall back.',
'25':'Two dignified Korean scholars in white robes and black wide brimmed horsehair hats lead hundreds of farmers in white with spears and plain flags across a mountain pass at sunrise, wind, low angle.',
'26':'An old Korean Buddhist monk with a shaved head and long white beard in a gray robe and red kasaya raises his wooden staff in front of a mountain temple, hundreds of shaved head monks in gray robes with spears and staffs run down the stone stairs.',
'27':'Fierce defense of a long Korean stone fortress above a blue river, a commander in '+GEN+' points from the wall, soldiers shoot arrows, women and men in white pass stones and pour steaming water from kettles, ladders below.',
'28':'Snowy winter morning, Korean soldiers in dark blue and Ming Chinese soldiers in red padded armor charge together toward a big fortress gate with a tiled roof, cannons fire, snow and smoke fly, wide epic shot.',
'29':'On a steep green hill fortress with wooden palisades a gray bearded Korean general in '+GEN+' swings his sword down as a command, a wooden fire arrow cart hwacha launches hundreds of arrows with white smoke trails into the blue sky.',
'30':'Korean women in white and pale blue clothes with neat braided buns carry stones in their aprons up a hill fortress and hand them to soldiers at the palisade, smoke and sunlight, strong determined faces.',
'31':'A tense peace talk in a large tent, a Ming Chinese envoy in a red official robe and a Japanese samurai lord in kimono face each other over a table with a map, a Korean official in blue stands behind with a worried angry face.',
'33':'A Japanese army lands again on a wide Korean beach at stormy dusk, hundreds of boats, '+JP+' running through shallow water, villagers on the hill run away with bundles.',
'34':'Night storm at sea, many Korean panokseon warships scattered in huge black waves, masts broken, some ships glowing with fire far away, lightning, torn flags, dramatic wide shot.',
'35':YI+' now in plain white cotton clothes and a black horsehair hat, walks alone on a rainy country road, villagers in white kneel and hold his sleeves with tears and hope.',
'36':'Exactly thirteen Korean panokseon warships lined up in one row in a calm harbor at sunrise, seen from a hill, the admiral from the reference image in red armor stands with his back to us looking at them.',
'37':'Extreme rushing sea strait between two rocky islands, huge whirlpools and white roaring rapids like a river, dark green water, seen from low above the surface, dramatic light.',
'38':'Drone view of a narrow sea strait, thirteen Korean panokseon warships stand in one brave line across the water at the bottom, facing more than a hundred Japanese warships packed at the top of the picture, strong white currents between them, morning sun.',
'39':'Japanese atakebune warships spin and crash into each other in a wild whirlpool, white foam and broken masts, a Korean panokseon with cannon smoke pushes forward at the right side.',
'40':'A cold blue winter dawn sea before sunrise, countless Korean and Ming warships with lanterns and torches moving in fog, orange light on the horizon, snow capped islands, quiet and tragic.',
'41':'Seen from behind, the admiral from the reference image in red armor leans on the ship rail in golden dawn light, a young officer catches him and quickly takes the drum sticks to keep beating the drum, sailors look back with tears.',
'42':'The war has ended: bright morning, a calm shining sea with small boats, Korean soldiers and villagers in white hug each other on the beach, flags lowered, sunbeams through clouds.',
'43':'A wide abandoned rice field full of weeds, collapsed thatched cottages, a few tired '+VIL+' looking at the dry land, a lonely old tree, soft light.',
'44':'In a village courtyard a Korean official in a blue robe hands a large official certificate paper with one empty space to a rich farmer in white who holds a heavy sack of rice, clerks collect rice sacks, curious villagers.',
'46':'Korean potters in white clothes with topknots work at a climbing kiln in a green Japanese mountain village, one lifts a glowing white porcelain jar with blue painting, Japanese people in kimono look amazed.',
'47':'A quiet tatami room in Japan with a garden, Japanese scholars in dark kimono sit around an old Korean book bound with red thread, the teacher turns a page with deep respect, cherry blossoms, sunlight.',
'49':'A Korean ship arrives at Busan harbor, hundreds of returned Korean captives in white run down the plank and hug their crying families, a Korean official in a red robe watches with a smile, bright spring day.',
'50':'A long grand Korean royal envoy procession through an old Japanese town street, an envoy in a red robe on a sedan chair, musicians in yellow robes with long trumpets and drums, a big dragon flag, Japanese townspeople in kimono crowd both sides and cheer, bright day.',
'51':'The turtle ship exactly like the reference image sails away toward a huge golden sunset, seen from behind at sea level, long shining water, seagulls, peaceful and majestic.',
'52':'A peaceful Korean seaside village in the evening, thatched houses with cooking smoke, fishermen in white pull a net and laugh, an old fortress wall and a warship at anchor stand guard, golden light.'}
R={'19':'A','35':'A','36':'A','41':'A','51':'T'}
json.dump({k:{'p':P+v+E,'ref':R.get(k,'')} for k,v in S.items()},open('fl_14.json','w'),ensure_ascii=False,indent=1)
print(len(S))
