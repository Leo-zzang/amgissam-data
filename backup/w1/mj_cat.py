import json,re,sys
HEAD="all characters are cute 3D vinyl chibi animals, no humans. "
GUIDE=". far at the {side} edge, very small in the corner: a tiny ginger orange tabby kitten girl in a red beret {a} and a tiny black and white tuxedo kitten boy with brass goggles and green scarf {b}"
TAIL=(", the historical scene fills the frame, photorealistic real-location background, strong chiaroscuro lighting, no text, no letters, no flags"
 " --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/15bfe323-916f-484e-8c85-ae82418a3cf3/0_1.png --ow 5 --ar 16:9 --v 7")
BAN=r'\b(war|battle|attack|invad|conquer|gun|rifle|cannon|sword|bayonet|weapon|blood|kill|dead|death|corpse|massacre|execut|guillotine|slave|chain|whip|opium|drug|burn|fire|bomb|riot|loot|shoot|assassin|violen|nazi|swastika|holocaust|nuclear|atomic|explos)'
S={'12':[
("01","민족 자결주의의 희망","a sunrise over a crowded Asian harbor city in 1919, many animals of Asia and Africa in traditional clothes looking up hopefully at a bright dawn sky, paper lanterns","left","pointing at the sunrise","holding a lantern"),
("02","1919 5·4 운동","Tiananmen gate in Beijing May 1919, a big peaceful crowd of Pekingese and Shiba-like student dogs and cats in long gowns raising paper banners without letters and raising paws together","right","handing out leaflets","raising a paw"),
("03","산둥반도를 돌려 달라","a coastal Shandong harbor town 1919, local cats and dogs pointing at foreign dachshund and Shiba Inu officials on a pier, a map of a peninsula on a crate","left","holding the map","looking worried"),
("04","쑨원의 국민당","a Guangzhou meeting hall 1924, a dignified panda in a dark tunic suit with a neat moustache giving a speech, many cat and dog party members listening","right","pouring tea","taking notes"),
("05","제1차 국공 합작","a Guangzhou courtyard 1924, a panda leader in a tunic suit and a young red fox leader in a plain cap shaking paws in front of two groups of animals","left","clapping","holding a bouquet"),
("06","장제스의 북벌","a long column of soldier dogs in grey uniforms marching north along a dusty road through Chinese hills 1926, a stern bald eagle general on a horse","right","carrying a canteen","holding a compass"),
("07","대장정","a long line of tired red fox and cat soldiers in grey caps crossing snowy mountains and an old iron bridge over a gorge in China 1935, wind and snow","left","helping a tired fox","holding a walking stick"),
("08","제2차 국공 합작","a misty Chinese mountain town 1937, the panda leader and the red fox leader standing side by side facing the same direction, both groups of animals behind them","right","shaking paws","nodding"),
("09","롤럿법과 영국의 약속 위반","a colonial courthouse in India 1919, stern British bulldog officials in white uniforms arresting Indian cats and dogs without a trial, a crowd outside looking upset","left","holding an umbrella","looking upset"),
("10","간디의 비폭력·불복종","a quiet Indian village square 1920, a thin old gentle monkey with round glasses in a simple white wrap sitting at a spinning wheel, many cats and dogs sitting peacefully around him","right","spinning thread","sitting quietly"),
("11","영국 물건 불매","an Indian street 1921, cats and dogs piling up imported British cloth bundles and refusing to buy, a bulldog merchant looking shocked, home-spun white cloth on display","left","carrying home-spun cloth","shaking its head"),
("12","소금 행진","a long peaceful procession of cats and dogs in white cloth following the thin old monkey with a walking stick along a dusty road to the sea at Dandi 1930, palm trees","right","walking with a stick","carrying a water jar"),
("13","소금을 직접 만들어","a sunny beach at Dandi India 1930, the thin old monkey in white scooping up a handful of salt crystals from the shore, cats and dogs gathering salt in pans","left","holding a pan of salt","tasting salt and making a face"),
("14","네루와 완전 독립","a big Indian National Congress meeting tent 1929, a young elegant leopard in a white cap and long coat raising a paw while giving a speech, crowds cheering","right","waving a paper fan","cheering"),
("15","무스타파 케말과 튀르키예 공화국","the Grand National Assembly hall in Ankara 1923, a confident grey wolf in a dark suit with a stern gaze standing at the podium, cat and dog deputies applauding","left","holding a ballot","clapping"),
("16","술탄제 폐지 · 정교 분리 · 새 문자","a Turkish classroom 1928, the grey wolf leader in a suit writing new Latin alphabet letters on a chalkboard, cats and dogs in fezzes and modern hats learning","right","holding chalk","raising a paw"),
("17","이집트 독립 · 이란 개혁","a split scene, left side Egyptian cats in tarbooshes celebrating in front of a Cairo street and the pyramids, right side a Persian cat shah in a military coat opening a new railway in Tehran 1920s","left","waving a palm leaf","holding a train ticket"),
("18","사우디아라비아 · 범아프리카 회의","a split scene, left side a desert palace with an Arabian camel king in robes in 1932, right side a Paris conference room 1919 with African lion and antelope delegates in suits talking around a table","right","serving coffee","carrying papers"),
("19","호찌민 · 수카르노","a split scene, left side a lean Vietnamese tiger in a simple tunic with a wispy goatee writing at a jungle desk, right side an Indonesian orangutan in a black peci cap giving a passionate speech to a crowd in Bandung 1927","left","holding a lamp","raising a paw"),
("20","민족 운동 · 정리","a grand sunrise over a map of Asia and Africa painted on a hillside, many animals of different nations in traditional costumes holding paws in a long row","right","waving happily","holding a lantern")],
'13':[
("01","1929 뉴욕 주가 폭락","Wall Street New York October 1929, crowds of panicked dogs and cats in suits and fedoras outside the stock exchange building with stock ticker tape everywhere on the street","left","holding ticker tape","covering its eyes"),
("02","은행 · 공장 문 닫아","a closed bank with locked doors and a closed factory in 1930 America, worried dogs and cats in coats lining up in front of the bank, a sign board without letters","right","knocking on the door","looking worried"),
("03","실업자들","a long bread line of tired dogs and cats in old coats and flat caps on a gray New York street 1931, steam from a soup kitchen","left","handing out bread","holding a soup bowl"),
("04","대공황이 세계로","a giant old globe in a dim office 1930, cracks spreading across the continents like ice, worried animal bankers from many countries staring at it","right","holding a magnifying glass","pointing at a crack"),
("05","루스벨트의 뉴딜","a sunny construction site of the Hoover Dam 1933, a cheerful beagle president in a fedora and cape with round glasses on a viewing stand, thousands of dog and cat workers building the dam","left","carrying a lunch box","holding a blueprint"),
("06","정부가 일자리를 만들어","dog and cat workers in overalls planting trees, building roads and bridges in 1934 American countryside, a government truck delivering tools","right","planting a sapling","pushing a wheelbarrow"),
("07","블록 경제","a harbor with a huge wall built of giant toy blocks around British and French bulldog and cat merchants and their colonial ships, other nations' ships turned away outside the wall","left","stacking a block","peeking over the wall"),
("08","가진 것 없는 나라들의 불만","a gloomy meeting of a dachshund, an Italian greyhound and a Shiba Inu sitting around a small empty table looking jealously at a big feast table across the room","right","holding an empty plate","looking jealous"),
("09","전체주의","a huge stone plaza in the 1930s, thousands of identical gray animal figures standing in perfect rows, one tiny cat holding a different colored umbrella being frowned at","left","hiding behind a pillar","covering its mouth"),
("10","무솔리니와 파시스트당","Rome 1922, a bald stern bulldog in a black shirt with his jaw thrust forward giving a speech from a balcony to rows of black-shirted dogs, the Colosseum behind","right","peeking from a window","looking nervous"),
("11","로마 진군","a long march of black-shirted dogs toward Rome 1922 on a rainy road, ancient arches ahead","left","holding an umbrella","walking cautiously"),
("12","히틀러와 나치당","Berlin 1933, a stern dachshund with a small toothbrush moustache and side-parted hair in a brown uniform shouting at a podium, huge crowds of dogs in rows, red banners without symbols","right","covering its ears","looking worried"),
("13","유대인 차별 · 국제 연맹 탈퇴","a German street 1935 at night, shop windows of a cat merchant family closed and painted gray, sad cat families walking away carrying suitcases, a Geneva door being slammed in the distance","left","comforting a sad cat","carrying a suitcase"),
("14","일본 군부 · 만주 사변","the Manchurian plain 1931, Shiba Inu army officers in khaki uniforms standing beside a railway track with a broken rail, a steam train approaching","right","looking at the broken rail","holding a lantern"),
("15","만주국 · 국제 연맹 탈퇴","the League of Nations hall Geneva 1933, a Shiba Inu diplomat walking out of the assembly hall with his nose in the air, other animal delegates staring","left","holding the door","shrugging"),
("16","1937 중일 전쟁","the Marco Polo Bridge near Beijing 1937 at night, Shiba Inu soldiers and panda soldiers facing each other across the old stone bridge with many stone lion statues, tense standoff, lanterns","right","hiding behind a stone lion","holding a lantern"),
("17","에티오피아 · 라인란트","a split scene, left side Italian greyhound soldiers marching into Ethiopian highlands 1935, right side dachshund soldiers marching across a Rhine river bridge 1936","left","holding binoculars","looking worried"),
("18","스페인 내전","a Spanish town square 1937 split by a barricade of furniture, two groups of animals facing each other, a dachshund and an Italian greyhound in dark coats helping one side","right","peeking from behind a cart","holding a flag pole without a flag"),
("19","추축국 결성","a grand hall in Berlin 1937, the dachshund leader, the bulldog leader in black and a Shiba Inu diplomat shaking paws in a triangle, cold dramatic light","left","holding a quill","looking worried"),
("20","뮌헨 회담 · 유화 정책","Munich 1938, a tall thin British bulldog prime minister with an umbrella and a moustache holding up a paper with a smile, a dachshund leader smirking behind him, a map of Czechoslovakia on the table","right","holding an umbrella","shaking its head")],
'14':[
("01","1939 독소 불가침 조약","a Moscow office 1939, a dachshund diplomat and a big brown bear diplomat with a thick moustache secretly shaking paws over a document, a map of Poland on the table, cold light","left","peeking from behind a curtain","holding the ink pot"),
("02","폴란드 침공 · 선전 포고","the Polish border 1939 at dawn, long columns of grey armored vehicles crossing a wooden border barrier into Polish fields, Polish cats watching from a village","right","hiding behind a haystack","covering its ears"),
("03","전격전","fast grey tanks and planes racing across the European plains 1940 like lightning, lightning bolts in the dark sky","left","holding its beret","holding binoculars"),
("04","1940 파리 함락","Paris June 1940, grey-uniformed dachshund soldiers parading under the Arc de Triomphe, sad French cats watching from windows","right","comforting a sad cat","looking down"),
("05","처칠과 영국","London 1940, a determined round British bulldog prime minister with a cigar shape held like a pen and a bowler hat making a V sign in front of the Houses of Parliament, searchlights in the night sky","left","holding a teacup","making a V sign"),
("06","독일의 소련 침공","the snowy Russian plains 1941, long grey columns of dachshund soldiers marching east in heavy snow, a big brown bear army waiting in white coats on the horizon","right","wrapping a scarf","shivering"),
("07","진주만","Pearl Harbor Hawaii December 1941 morning, grey American navy ships in the harbor with thick black smoke rising, planes in the sky, palm trees","left","pointing at the sky","covering its eyes"),
("08","추축국 vs 연합국","a split scene, left side the dachshund, the black-shirted bulldog and the Shiba Inu leaders standing together, right side a British bulldog, an American beagle, a Russian bear and a Chinese panda leader standing together","right","holding a map","pointing at the right side"),
("09","대동아 공영권","a Southeast Asian port 1942, Shiba Inu officers giving speeches about friendship while local cats and monkeys carry heavy sacks of rubber and rice onto ships","left","carrying a light sack","looking suspicious"),
("10","1942 미드웨이 해전","the vast Pacific Ocean near Midway 1942, American aircraft carriers and planes over the sea, smoke columns far away on the horizon","right","holding a telescope","waving a signal flag without letters"),
("11","스탈린그라드","the ruined snowy city of Stalingrad 1942, bear soldiers in white winter coats defending a factory, grey dachshund soldiers shivering in the snow","left","holding a blanket","wrapping a scarf"),
("12","1943 이탈리아 항복","a Sicilian beach 1943, Allied landing boats with beagle and bulldog soldiers coming ashore, Italian greyhound soldiers raising white handkerchiefs","right","waving a white handkerchief","smiling"),
("13","1944 노르망디 상륙 작전","Normandy beach June 1944 at dawn, hundreds of landing boats and ships, beagle, bulldog and Canadian moose soldiers wading ashore through the waves, grey sky","left","holding a lifebuoy","holding a helmet"),
("14","파리 해방 · 독일 항복","Paris August 1944, joyful French cats and Allied dog soldiers celebrating on the Champs-Elysees, flowers thrown from windows","right","throwing flowers","cheering"),
("15","히로시마 · 나가사키","the quiet ruined domed building of Hiroshima at dawn in late 1945, thousands of colorful paper cranes hanging on strings, silent animals bowing their heads","left","holding paws together","bowing its head"),
("16","1945 일본 항복 · 광복","Seoul August 1945, joyful Korean Jindo dogs and cats in white hanbok cheering and raising paws in front of a traditional palace gate","right","jumping with joy","cheering"),
("17","카이로 · 얄타 · 포츠담 회담","a split scene of three meetings, Cairo with pyramids, Yalta palace by the Black Sea, Potsdam palace, the beagle, bulldog, bear and panda leaders sitting at tables","left","holding documents","pouring tea"),
("18","카이로 회담 · 한국 독립 약속","Cairo 1943, a garden villa with pyramids behind, the American beagle president, the British bulldog prime minister and the Chinese panda leader sitting in wicker chairs signing a declaration","right","holding the pen","smiling"),
("19","전쟁의 상처","a quiet ruined city at dusk 1945, empty streets, a single flower growing from rubble, small candles placed in memory, cats and dogs bowing their heads","left","placing a candle","bowing its head"),
("20","제2차 세계 대전 · 정리","a calm sunrise over a peaceful green field with doves, a large old map of the world spread on the grass, animals of many nations sitting together quietly","right","releasing a white dove","rolling up the map")]}
def build(k):
    out=[]
    for n,ly,sc,side,a,b in S[k]:
        p=sc+GUIDE.format(side=side,a=a,b=b)
        h=re.findall(BAN,p,re.I)
        if h: print('BAN',k,n,h)
        out.append([n,ly,p])
    return out
if __name__=='__main__':
    A={k:build(k) for k in S};json.dump(A,open('mj_cat.json','w'),ensure_ascii=False)
    json.dump({k:{'P':[x[2] for x in v],'L':[x[1] for x in v]} for k,v in A.items()},open('/tmp/mjcat.json','w'),ensure_ascii=False)
