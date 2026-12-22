# 12곡 흥선 대원군과 개항 v2 (12-22 형님: 주인공 빼고 가사 장면 위주, 기억에 남게 멋있고 재밌게). 08 v5 방식 + 08 고른 그림 sref
import json,re
TAIL=", the historical people are the main subject in the center with lively expressions and dynamic gestures, realistic humans in historically accurate costumes, stylized 3D animated feature film look, wide cinematic shot, breathtaking background with rich detail, real Korean scenery and architecture, dramatic light, painterly cinematic illustration, rich golden colors, no text, no letters"
REF=" --sref https://cdn.midjourney.com/858bf319-ff2a-4abc-8347-7045cd90ce24/0_0.png https://cdn.midjourney.com/53fcf5f7-ad8a-4dba-a40f-0ba857cbe77e/0_0.png --sw 100 --ar 16:9 --v 7"
S=[
('01','인트로 문이 열린다','low angle shot of a giant old wooden palace gate of Joseon slowly swinging open onto a bright sea at sunrise, an older regent in a dark silk robe and wide black gat standing in the gateway with arms crossed, foreign steamships small on the horizon'),
('02','대원군 왕권 강화 의정부 삼군부','an older regent in a dark silk robe and wide black gat raising a large golden royal seal high in a grand council hall, rows of officials bowing deeply, two signboard pavilions behind him, strong confident posture'),
('03','세도 가문 몰아내고 대전회통','the older regent in a dark silk robe sweeping a pile of fancy noble family name plaques off a table with one arm, and with the other hand slamming down a thick new law book, surprised nobles stepping back'),
('04','서원 47개만 남기고 만동묘 철폐','top-down view of a huge painted map of Joseon on a palace floor covered with hundreds of tiny Confucian academy models, officials sweeping most of them into baskets, only a few small academy models left standing on the map'),
('05','호포제 양반도 군포','a county office yard where proud yangban nobles in black gat hats grumpily carry heavy bolts of white cotton cloth on their backs to pay tax for the first time, common farmers behind them grinning, a clerk checking a ledger, funny contrast'),
('06','경복궁 중건 원납전 당백전','huge reconstruction of the main royal palace of Seoul with hundreds of carpenters and stone masons on wooden scaffolding, workers rolling a single giant bronze coin as big as a cart wheel through the gate'),
('07','물가 상승 원성','a crowded Joseon rice market where a man pushes a whole wheelbarrow full of bronze coins and receives only one tiny bag of rice, the merchant shrugging, villagers grumbling with comic shocked faces'),
('08','병인양요 양헌수 정족산성','Jeongjoksanseong mountain fortress on Ganghwa island at dawn, a calm Joseon commander in traditional uniform standing on the stone wall with his guards, tall French sailing ships retreating far below in the misty bay'),
('09','신미양요 어재연 광성보','Gwangseongbo fortress on a rocky cliff over a narrow sea strait, a determined Joseon commander standing firm on the walls, an American steamship in the misty strait below, dramatic clouds'),
('10','척화비 문을 꽉 닫았어','workers raising a tall plain stone stele in a town square with ropes, behind them a giant wooden gate of the country being shut tight with a huge iron bolt, townspeople watching, the stele surface plain and blank, a cat sitting on top of the stele'),
('11','제너럴셔먼호 대동강','a western merchant steamship stuck on a sandbar in the wide Daedong River at Pyongyang, its sailors scratching their heads, curious villagers and officials watching from the riverbank and city walls'),
('12','외규장각 의궤','the royal library Oegyujanggak on Ganghwa island, foreign sailors carrying beautiful royal books with silk covers down to a sailing ship, Joseon librarians reaching out sadly, one royal book glowing'),
('13','오페르트 도굴 미수','a moonlit royal tomb mound in the countryside where foreign adventurers with shovels freeze in surprise as angry villagers holding many lanterns appear over the hill and chase them away'),
('14','운요호 강화도 조약','split scene: on the left a Japanese steamship anchored off Ganghwa island, on the right a pavilion on shore where Joseon and Japanese officials sit at a long table signing a treaty with tense faces'),
('15','부산 원산 인천 개항','drone shot of a busy newly opened Joseon harbor with sailing ships and steamships, merchants unloading crates and bales, three harbor lanterns glowing on a big map board at the pier'),
('16','조미 수호 통상 조약 청 알선','a tent on the seashore at Jemulpo where a Joseon official and an American naval officer shake hands over a treaty, a Qing Chinese official in the middle smiling as the matchmaker'),
('17','수신사 영선사 보빙사','Joseon envoys in traditional robes and black gat hats visiting an 1880s American city, staring up amazed at a roaring steam train, one envoy holding his hat as the wind blows'),
('18','통리기무아문 별기군','a new modern-style royal guard unit in neat western-style uniforms marching in a palace yard with a foreign instructor, Joseon officials watching in wonder from a pavilion'),
('19','위정척사 영남 만인소','thousands of Confucian scholars in white robes and black gat hats kneeling in rows before a palace gate presenting an extremely long petition scroll that stretches across the whole courtyard'),
('20','갑신정변 우정총국','the grand opening banquet of the first Korean post office building at night, lanterns glowing, officials in robes and western suits raising cups, letters and envelopes flying in the air'),
]
BAN=r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag|spear|sword|army|soldier|military|troop|execut|prison|banner|armor|teen|chain|chibi|child|tomb raid|invad'
out=[]
for n,l,sc in S:
    p="a wide cinematic scene of Korean history: "+sc+TAIL+REF
    hit=re.findall(BAN,p.split(' --')[0],re.I)
    if hit: print('BAN',n,hit)
    out.append(["12-"+n,l,p])
json.dump(out,open('mj_hs1_s12v2.json','w'),ensure_ascii=False,indent=1)
print(len(out))
