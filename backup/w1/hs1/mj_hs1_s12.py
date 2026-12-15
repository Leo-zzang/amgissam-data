# 12곡 흥선 대원군과 개항 (2026-12-15): 전쟁·박해·도굴·군란 장면은 평화적 상징으로 바꿈
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 15 --ar 16:9 --v 7"
S=[
('01','인트로 대원군 개항','a grand view of the main royal palace of Seoul under reconstruction at sunrise with wooden scaffolding, an older regent in a dark silk robe and wide black gat standing on a stone terrace, foreign steamships faintly visible on the far sea horizon','pointing at the distant ships in surprise'),
('02','대원군 왕권 강화 비변사 의정부 대전회통','the regent, an older man in a dark silk robe and wide black gat, presiding over a government council hall where officials present a thick new law book, strong confident posture','carrying a heavy law book with both arms'),
('03','서원 47개만 남기고 만동묘','royal officials closing the wooden gate of a Confucian academy in the mountains with a sealed notice, Confucian scholars in white robes looking disappointed, autumn leaves','peeking from behind a pine tree'),
('04','호포제 양반도 군포','a county office yard where both yangban in black gat hats and common farmers line up together to hand over bolts of cloth as tax, a clerk recording on a ledger','helping stack bolts of cloth'),
('05','사창제 마을 곡식','a village granary managed by villagers themselves, farmers lending and returning sacks of rice under a thatched storehouse, golden autumn fields','handing out a small sack of rice'),
('06','경복궁 중건 원납전 당백전','huge reconstruction of the main royal palace of Seoul with hundreds of carpenters and stone masons, wooden cranes and scaffolding, piles of large bronze coins on a cart nearby','rolling a giant bronze coin'),
('07','물가 상승 원성','a crowded Joseon market where merchants frown at prices, a customer holding a pile of heavy coins that buys only a little rice, villagers grumbling','holding an empty rice bowl with a puzzled face'),
('08','병인양요 양헌수 정족산성','Jeongjoksanseong mountain fortress on Ganghwa island at dawn, a calm Joseon commander and guards in traditional uniforms standing on the stone walls watching tall French sailing ships far below in the bay, misty sea','looking through a brass spyglass'),
('09','외규장각 의궤','the royal library Oegyujanggak on Ganghwa island, foreign sailors carrying boxes of beautiful royal books down to a sailing ship, Joseon librarians reaching out sadly','holding one royal book tightly to protect it'),
('10','신미양요 어재연 광성보','Gwangseongbo fortress on a rocky cliff over a narrow sea strait, a determined Joseon commander standing on the walls, an American steamship in the misty strait below, dramatic clouds','standing firmly beside the stone wall'),
('11','척화비 통상 수교 거부','a tall plain stone stele being raised in a town square by workers with ropes, the regent watching with folded arms, townspeople gathering, the stone surface plain and blank','pulling a rope together'),
('12','제너럴셔먼호 대동강','a western merchant steamship stuck on a sandbar in the Daedong River at Pyongyang, curious villagers watching from the riverbank and city walls','pointing at the steamship'),
('13','오페르트 도굴 미수','a moonlit royal tomb mound in the countryside where foreign adventurers with shovels are surprised by angry villagers holding lanterns who stop them','holding up a lantern bravely'),
('14','운요호 강화도 조약','a Japanese steamship anchored off Ganghwa island, and in a pavilion on shore Joseon and Japanese officials sitting at a long table signing a treaty, tense faces','watching the signing from the pavilion steps'),
('15','부산 원산 인천 개항','a busy newly opened Joseon harbor with sailing ships and steamships, merchants unloading crates and bales, storehouses and a customs house, sunny sea','carrying a small wooden crate'),
('16','조미 수호 통상 조약 최혜국','a tent on the seashore at Jemulpo where a Joseon official and an American naval officer sign a treaty, a Qing Chinese official standing between them as mediator','holding the ink stone for the signers'),
('17','수신사 영선사 보빙사','Joseon envoys in traditional robes and gat hats visiting a modern nineteenth century American city with steam trains and tall buildings, looking amazed','looking up at a steam train in amazement'),
('18','통리기무아문 별기군','a new modern-style royal guard unit in western-style uniforms practicing drills in a palace yard with a foreign instructor, Joseon officials watching from a pavilion','marching along playfully at the end of the line'),
('19','위정척사 영남 만인소','thousands of Confucian scholars in white robes and black gat hats kneeling in rows before a palace gate presenting an extremely long petition scroll','holding the end of the long petition scroll'),
('20','정리 피날레 우정총국','Incheon harbor at sunset with old Korean sailing boats and new steamships side by side, a new post office building with a crowd celebrating its opening, royal palace roofs in the distance','waving goodbye on the pier'),
]
T=", the historical people of this event are the main subject in the center, realistic humans in historically accurate Korean costumes, two cute 3D vinyl chibi figurine helpers of medium size, about one third of the frame height, standing on the ground near the edge of the frame, a red-haired girl and a brown-haired boy in late Joseon hanbok, {a}, life-size scale on the ground, breathtaking cinematic background with rich detail and depth, epic natural scenery and real Korean architecture, golden hour or dramatic light, museum-quality detail, realistic documentary photo style, no text, no letters"
SUB=r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag|spear|sword|army|soldier|military|troop|execut|prison|banner|armor|tomb raid|invad|mongol'
out=[]
for n,l,sc,a in S:
    p="a wide photorealistic scene of Korean history: "+sc+T.format(a=a)+REF
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(SUB,body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["12-"+n,l,p])
json.dump(out,open('mj_hs1_s12.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s12.json','w'),ensure_ascii=False)
print(len(out))
