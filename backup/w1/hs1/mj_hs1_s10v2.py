# 10곡 v2 (12-22): 08곡 톤으로 다시(주인공 없이 사건 위주, sref 약하게, 밝은 조명, 다양한 샷)
# 사실: 골품제(성골·진골·6두품, 관등 승진 상한, 집 크기·수레·옷 색 제한), 6두품 아찬까지, 설총·최치원, 신라 말 반신라·호족 연결,
# 고려 신분(귀족·중류층·양민·천민), 고려 백정=일반 농민 / 조선 백정=도살업 천민, 중류층(서리·남반·향리·하급 장교), 향·부곡·소(양인이나 세금 많고 이주 제한),
# 고려 여성(자녀 균분 상속, 출생순 호적, 여성 호주, 재가 자유), 조선 양천제·반상제, 서얼 문과 제한, 중인(역관·의관, 잡과), 일천즉천, 노비종모법(영조 1731),
# 공명첩·납속, 족보 위조, 서얼 통청·중인 소청, 공노비 해방(1801 순조), 향전(구향·신향), 친영·장자 상속·부계 족보·재가 금지
import json,re
from mj_hs1_s12v4 import TAIL,REF,BAN
S=[
('01','인트로 신분 정리','aerial drone shot from high above, a grand Joseon town seen from a hill at golden morning, big tiled-roof mansions of noble families on the upper slope, middle houses of clerks and interpreters, thatched farmhouses of commoners in the fields below, a clear layered view of different classes of society'),
('02','골품제 성골 진골 육두품','low angle shot of a tall stone staircase in a Silla palace in Gyeongju, aristocrats in different colored silk robes standing on different steps by rank, royal nobles in purple at the very top, others in red, blue and yellow on the lower steps, a golden crown glowing above'),
('03','관등 승진 한계 집 수레 옷','split screen into three panels: a huge mansion next to a small house, a decorated ox cart next to a plain cart, a purple silk robe next to a plain yellow robe, Silla people comparing them with envy, Gyeongju streets'),
('04','육두품 설총 최치원','side view shot, a brilliant Silla scholar in a simple dark robe sitting by a window writing poems with a brush at night by lamp light, piles of books and scrolls, another scholar teaching young students Confucian classics, the scholars look determined but sad'),
('05','신라 말 반신라 호족','eye-level shot, a late Silla scholar in a dark robe shaking hands with a powerful local lord in a fur-trimmed coat in front of a mountain fortress gate, local people gathering behind them, a declining Gyeongju palace far away in the haze'),
('06','고려 네 신분','high angle shot over a Goryeo city square, four groups of people clearly arranged: noble aristocrats in silk robes on a raised terrace, clerks and petty officials with ledgers in the middle, farmers with hoes and rice baskets in front, servants carrying loads at the side, Kaesong mountains behind'),
('07','고려 백정 일반 농민','wide shot in bright spring, Goryeo farmers in plain white clothes happily plowing a rice field with an ox, carrying seed baskets and wearing straw hats, a peaceful village with willow trees, ordinary free farmers'),
('08','조선 백정 구분','split screen in two halves: left half a Goryeo era free farmer plowing a field with an ox in sunshine, right half a Joseon era outcast leatherworker making shoes and leather goods in a small workshop at the edge of a village, both men turning to look at each other'),
('09','중류층 서리 남반 향리','over-the-shoulder shot, inside a Goryeo local government office, clerks in plain official hats writing tax records with brushes at low desks, a local official checking village registers, palace attendants carrying documents, busy bright office'),
('10','향 부곡 소','high angle shot, a special Goryeo craft village of So where artisans make celadon pottery, paper and metal goods, villagers carrying heavy tribute goods to an official counting them, a wooden village gate with officials checking people leaving, mountain valley'),
('11','고려 여성 균분 상속 호주 재가','eye-level shot in a Goryeo noble house courtyard, a mother dividing family land documents and silk rolls equally among her sons and daughters who sit side by side smiling, a woman head of household writing her name in the family register, bright sunny atmosphere'),
('12','양천제 반상제','split screen in two halves: left half a royal law scroll dividing people into two big groups, free commoners and lowborn servants, right half the real society with four groups standing in rows, yangban nobles in black gat, middle class officials, commoner farmers and servants'),
('13','서얼 중인 잡과','side view shot, a Joseon examination hall where an interpreter takes a foreign language test and a medical officer studies herbal medicine books, while a frustrated son of a concubine in a white robe is stopped at the gate of the civil service exam hall'),
('14','일천즉천 노비','eye-level shot, a Joseon servant family in plain clothes holding their baby in front of a noble house, an official with a register writing the baby name under the servant list, the commoner father looking sad, the noble watching from the veranda'),
('15','노비종모법 영조','low angle shot, King Yeongjo of Joseon in a red royal robe on the palace steps announcing a new law, holding a scroll, a commoner mother holding her baby smiling with relief, officials writing the baby into the free commoner register'),
('16','공명첩 납속 족보 위조','eye-level shot inside a rich farmhouse in late Joseon, a newly rich farmer happily paying a sack of rice to a government official who hands him a blank official title certificate, in the corner a man secretly copying a fake noble family genealogy book by candle light'),
('17','서얼 통청 중인 소청 공노비 해방','high angle shot of a palace courtyard, officials tearing up thick old government servant registers and tossing the torn pages into the wind, freed government servants in plain clothes cheering and hugging, in the background scholars and middle class officials kneeling with petition scrolls at the gate'),
('18','향전 구향 신향','eye-level shot inside a village Confucian hall, old noble families in white robes and black gat arguing loudly across a long table with newly rich families in fine new silk robes, each side pointing at a village council register, villagers peeking through the door'),
('19','친영 장자 상속 부계 족보','side view shot, a late Joseon wedding where the bride in a colorful bridal robe rides a palanquin to the groom house, in the next room a father handing the family genealogy book and the house keys only to his eldest son while daughters watch quietly'),
('20','정리 피날레','aerial drone shot at golden sunset over a Joseon village festival, people of all classes, nobles, clerks, farmers and craftsmen, dancing and celebrating together in a big circle in the village square, lanterns and colorful clothes, hopeful bright atmosphere'),
]
out=[]
for n,l,p in S:
    body='a wide cinematic scene of Korean history: '+p+TAIL
    m=re.search(BAN,body,re.I)
    assert not m,(n,m.group(0))
    out.append(['10-'+n,l,body+REF])
json.dump(out,open('mj_hs1_s10v2.json','w'),ensure_ascii=False,indent=1);print(len(out),max(len(x[2]) for x in out))
