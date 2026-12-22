# 12곡 v4 (12-22 형님 고르기: 01·18·19만 OK, 나머지 "가사내용과 잘 어울리지 않아 좀더 명확하게") 
# 자료 확인: 척화비(洋夷侵犯 非戰則和 主和賣國, 1871 전국 건립), 정족산성 양헌수 포수 매복(1866), 광성보 어재연 수자기(1871),
# 제너럴셔먼호 대동강 좌초(1866), 외규장각 의궤 약탈(1866), 오페르트 남연군묘(덕산, 석회층, 1868), 보빙사 아서 대통령 큰절(1883 뉴욕), 우정총국 개국 축하연(1884)
# 원칙: 한 장면 = 외울 단어 하나, 그 사물·행동을 화면 가운데 크게, 가까운 구도
import json,re
TAIL=", the historical people are the main subject in the center with lively expressions and dynamic gestures, realistic humans in historically accurate costumes, stylized 3D animated feature film look, wide cinematic shot, breathtaking background with rich detail, real Korean scenery and architecture, dramatic light, no text, no letters"
TAIL_TXT=TAIL.replace(", no text, no letters","")
REF=" --ar 16:9 --v 7"
S=[
('02','대원군 왕권 강화 비변사 축소 의정부 삼군부','medium shot of the Heungseon regent, an older man with a thin grey beard in a dark navy silk robe and wide black gat, standing in front of a Joseon government office and pointing firmly as workers carry away an old dusty wooden signboard and lift up two big shiny new wooden signboards on two grand office gates, officials bowing, strong royal power',TAIL),
('03','세도 가문 몰아내고 대전회통','the Heungseon regent in a dark navy silk robe and black gat sitting at a low desk in a palace hall, proudly holding up a thick new bound law book with both hands, while behind him a group of arrogant rich noble officials in fancy silk robes are being shown out of the hall door by palace guards, their faces shocked',TAIL),
('04','서원 47개만 남기고 만동묘 철폐','a mountain valley Confucian shrine with an old tiled gate, royal officials nailing long wooden planks across the closed shrine gate, a sealed official notice hanging on it, Confucian scholars in white robes and black gat kneeling and crying out in protest in front of the gate, autumn mountains',TAIL),
('05','호포제 양반도 군포','close shot of a proud yangban nobleman in a black gat and fine white robe grumpily carrying a heavy roll of white cotton cloth on his shoulder to a tax office counter for the first time, a clerk with a brush and ledger smiling, behind him poor farmers who also carry cloth laughing in surprise',TAIL),
('06','경복궁 중건 원납전 당백전','the main throne hall of the main royal palace of Seoul being rebuilt with a giant wooden scaffold, hundreds of workers pulling huge pine logs with ropes and carrying roof tiles on their backs, foremen shouting, Bugaksan mountain behind, sunny dusty construction site',TAIL),
('07','물가 상승 원성','a Joseon village market where a frowning farmer pours a big pile of large new bronze coins onto a rice seller counter and gets only one small bowl of rice, angry villagers around him raising fists and shouting complaints, a rice seller shrugging',TAIL),
('08','병인양요 양헌수 정족산성','Jeongjoksanseong stone fortress gate on a forested mountain of Ganghwa island in autumn, a calm Joseon commander with a white beard in a blue official robe and black gat standing on the wall raising his hand, Joseon mountain hunters in straw hats crouching behind the stone wall, French marines in blue coats and white caps running away down the hill in panic',TAIL),
('09','신미양요 어재연 광성보','Gwangseongbo coastal fort on a rocky cliff of Ganghwa island, a brave Joseon general in a padded cotton vest and black hat standing in front of a huge square yellow cloth standard with one big black character, his men in thick padded white cotton vests holding the line, an American steamship and small landing boats in the misty strait below, tense dramatic sky',TAIL_TXT+", no other text"),
('10','척화비 문을 꽉 닫았어','close shot of a tall grey granite stone stele standing in a town square, its face carved with a vertical column of large Chinese characters, the Heungseon regent in a dark navy robe and black gat standing beside it with his hand on the stone, behind it a huge wooden city gate being shut by workers and locked with a big iron bar',TAIL_TXT),
('11','제너럴셔먼호 대동강','a black-hulled western two-masted schooner stuck tilted on a muddy sandbar in the wide Daedong River at low tide, its sailors stranded on the deck, Pyongyang city walls and an old pavilion on the riverbank, crowds of Joseon people in white clothes gathering on the bank and in small wooden boats, an official in a red robe pointing',TAIL),
('12','외규장각 의궤','French sailors in blue navy uniforms carrying stacks of large silk-covered royal books out of a small traditional Korean royal library building on Ganghwa island, one book open showing a colorful painted royal procession scroll inside, a Joseon librarian in a white robe reaching out sadly, their sailing ships waiting at the shore',TAIL),
('13','오페르트 도굴 미수','night on a hillside royal grave mound at Deoksan, foreign treasure hunters in western coats and boots digging with shovels and pickaxes but hitting a very hard white lime layer, their shovels bending, frustrated faces, villagers with lanterns running up the hill',TAIL),
('14','운요호 강화도 조약','split scene: left half a black-hulled Japanese steamship anchored off the rocky coast of Ganghwa island, right half inside a Joseon pavilion where a Joseon official in a red robe and a Japanese envoy in a black western uniform sit across a low table and sign a treaty document, tense faces',TAIL),
('15','부산 원산 인천 개항','drone shot of a busy newly opened Joseon port with three wooden piers, foreign steamships and Joseon sailing boats side by side, porters carrying crates and rice sacks, new western-style storehouses beside old tiled roofs, Joseon officials checking cargo',TAIL),
('16','조미 수호 통상 조약 청 알선','a white tent on the beach of Jemulpo in 1882, a Joseon minister in a red official robe and an American naval officer in a dark blue uniform shaking hands over a signed treaty on a small table, a Qing Chinese official in a long robe and round hat standing between them with a smile like a matchmaker, American ship at sea behind',TAIL),
('17','수신사 영선사 보빙사','a grand New York hotel parlor in 1883, a group of Joseon envoys in black gat and blue silk robes kneeling and bowing deeply all the way to the carpet in a traditional Korean deep bow before a surprised American president with grey side whiskers in a black suit, American officials watching amazed',TAIL),
('20','갑신정변 우정총국','the opening banquet of the first Korean post office in Seoul at night, a single-story tiled-roof hanok office building with paper lanterns, Joseon reform officials in silk robes and foreign diplomats in western suits raising cups at a long banquet table, a young reformer standing up with a determined look, letters and envelopes on the table',TAIL),
]
BAN=r'war|fire|burn|smoke|blood|kill|gun|weapon|slave|bomb|high school|riot|rebel|revolt|flag|spear|sword|army|soldier|military|troop|execut|prison|banner|armor|teen|chain|chibi|child|torch|tomb raid|invad'
out=[]
for n,l,sc,t in S:
    p="a wide cinematic scene of Korean history: "+sc+t+REF
    hit=re.findall(BAN,p.split(' --')[0],re.I)
    if hit: print('BAN',n,hit)
    out.append(["12-"+n,l,p])
json.dump(out,open('mj_hs1_s12v4.json','w'),ensure_ascii=False,indent=1)
print(len(out))
