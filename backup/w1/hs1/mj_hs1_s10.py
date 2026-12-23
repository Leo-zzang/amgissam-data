# 10곡 신분제와 사회 (2026-12-14): 역사 인물 가운데, 듀오는 중간 크기 조연(ow 15), 배경 멋있게
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 15 --ar 16:9 --v 7"
S=[
('01','인트로 신분 정리','breathtaking drone shot over a Silla royal capital Gyeongju at sunrise with tiered palace roofs, noble mansions and common houses arranged in clear rings around the palace, misty mountains','standing on a hill in the foreground pointing at the city'),
('02','골품제 성골 진골 육두품','a Silla court ceremony where nobles stand in strict rows by rank wearing robes of purple, red, blue and yellow, a king on a golden throne in Gyeongju palace','holding colored robe ribbons in four colors'),
('03','관등 승진 한계 집 수레 옷','a Silla street where a noble rides a decorated ox cart past a small modest house, people dressed by rank, a ladder-like stone stairway ending at a low gate','measuring the height of a fence with their hands'),
('04','육두품 설총 최치원','a scholarly Silla noble in simple robes writing poems by lamplight in a mountain hermitage, scrolls and books around him, a calm pine forest and a waterfall outside','grinding ink beside the scholar'),
('05','신라 말 반신라 호족','a late Silla countryside where a confident local lord in fine silk robes welcomes a scholar at the gate of his walled manor, villagers gathering, autumn hills','opening the manor gate'),
('06','고려 네 신분','a Goryeo town scene showing four groups of people together: noble officials in silk, clerks with record books, farmers with hoes, and humble craftsmen, celadon shops and tiled roofs','pointing at each group with a small stick'),
('07','고려 백정 일반 농민','Goryeo common farmers happily plowing rice fields with oxen and paying grain tax at a village storehouse, green hills and a clear sky','leading a small ox by a rope'),
('08','조선 백정 구분','a Joseon village edge where humble craftsmen weave willow baskets and make leather shoes in a small workshop while other villagers pass by, quiet late afternoon light','holding a woven willow basket'),
('09','중류층 서리 남반 향리','Goryeo middle class officials: clerks copying records in a government office, palace attendants carrying trays, and a local administrator reading a register in a county yard','carrying a stack of record books'),
('10','향 부곡 소','a remote Goryeo special village where workers make paper, charcoal and pottery in workshops, heavy loads of tax goods piled at the entrance, a narrow road leading out','carrying a small roll of paper'),
('11','고려 여성 균분 상속 호주 재가','a Goryeo family gathering where a mother as head of the household divides land documents equally among her sons and daughters, everyone smiling, a sunny courtyard','receiving a land document with a bow'),
('12','양천제 반상제','a Joseon town square where a magistrate reads a decree while people of four classes stand apart: yangban in black hats, middle class clerks, commoner farmers and humble servants','holding a small black gat hat'),
('13','서얼 중인 잡과','a Joseon national exam hall for technical officials where interpreters, doctors and astronomers take tests with books of foreign languages, medicine and star charts','holding a star chart'),
('14','일천즉천 노비','a Joseon noble household where servants carry water jars and bundles of dry branches while a stern registrar writes their names in a family record book, a gloomy courtyard','helping carry a water jar'),
('15','노비종모법 영조','King Yeongjo in red royal robes in a palace hall announcing a new law, officials bowing, a mother and child in the courtyard looking hopeful','smiling at the mother and child'),
('16','공명첩 납속 족보 위조','a wealthy Joseon merchant paying sacks of rice to an official and receiving a blank title paper, a scribe secretly copying a family genealogy book by candlelight','peeking at the genealogy book'),
('17','서얼 통청 중인 소청 공노비 해방','a crowd of Joseon middle class men and illegitimate sons of nobles submitting a petition scroll at the palace gate, and freed public servants walking out of a government office joyfully','holding the end of the long petition scroll'),
('18','향전 구향 신향','a tense meeting in a Joseon village hall where old yangban families and newly rich families argue over seats, a calm moderator in the middle, lanterns','sitting quietly at the edge with a fan'),
('19','친영 장자 상속 부계 족보','a Joseon wedding procession where the bride travels to the groom house in a palanquin, and the eldest son receiving the family ancestral tablet in a shrine','carrying a small wedding goose figure'),
('20','정리 피날레','panoramic view of a Korean village at sunset showing Silla, Goryeo and Joseon houses side by side along a river like a timeline, people of all classes waving together','waving goodbye on a stone bridge'),
]
T=", the historical people of this event are the main subject in the center, realistic humans in historically accurate Joseon costumes, two cute 3D vinyl chibi figurine helpers of medium size, about one third of the frame height, standing on the ground near the edge of the frame, a red-haired girl and a brown-haired boy in late Joseon hanbok, {a}, life-size scale on the ground, breathtaking cinematic background with rich detail and depth, epic natural scenery and real Korean architecture, golden hour or dramatic light, museum-quality detail, realistic documentary photo style, no text, no letters"
out=[]
for n,l,sc,a in S:
    p="a wide photorealistic scene of Korean history: "+sc+T.format(a=a)+REF
    body=p.split(' --')[0]
    hit=re.findall(BAN,body,re.I)+re.findall(r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag',body,re.I)
    if hit: print('BAN',n,hit)
    out.append(["10-"+n,l,p])
json.dump(out,open('mj_hs1_s10.json','w'),ensure_ascii=False,indent=1)
json.dump([[a,c] for a,b,c in out],open('q_hs1_s10.json','w'),ensure_ascii=False)
print(len(out))
