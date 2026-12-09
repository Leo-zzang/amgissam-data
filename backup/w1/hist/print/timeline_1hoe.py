import json,re
H=json.load(open('/home/user/amgissam-data/backup/w1/hist/hot.json'))['kw']; nz=lambda t: re.sub(r'[\s·ㆍ]','',t)
HN={nz(k):v for k,v in H.items()}
def lv(t):
    c=max([v for k,v in HN.items() if k in nz(t)] or [0]); return 3 if c>=8 else 2 if c>=4 else 1 if c>=1 else 0
ERAS=[
('선사·고조선·여러 나라','🪨','#fde2c8','#e08a3c',[
('약 70만 년 전','구석기: 뗀석기(주먹도끼), 이동 생활'),('BC 8000년경','신석기: 간석기·빗살무늬 토기, 농경·움집'),('BC 2000~1500','청동기: 고인돌, 계급·군장 등장'),
('BC 2333','고조선 건국(단군왕검, 제정일치)'),('BC 194','위만 집권 → 철기·중계 무역'),('BC 108','한의 침략으로 고조선 멸망'),
('초기 국가','부여 사출도·영고 / 고구려 서옥제 / 옥저 민며느리제 / 동예 책화 / 삼한 천군·소도')]),
('삼국과 가야','🏯','#d9ecff','#3d7fc4',[
('3세기','백제 고이왕: 관등·관복 정비'),('313','고구려 미천왕: 낙랑군 축출'),('371','백제 근초고왕: 평양성 공격'),('372','고구려 소수림왕: 불교 수용·태학(373 율령)'),
('400','광개토 대왕: 신라에 침입한 왜 격퇴'),('427','장수왕: 평양 천도(남진)'),('475','한성 함락 → 백제 웅진 천도'),('503·512','신라 지증왕: 국호 신라 / 우산국 복속'),
('520·527','법흥왕: 율령 반포 / 불교 공인'),('532','금관가야 병합'),('538','백제 성왕: 사비 천도·남부여'),('553·562','진흥왕: 한강 차지 / 대가야 정복'),
('612','살수 대첩(을지문덕)'),('645','안시성 전투'),('648','나당 동맹'),('660·668','백제 멸망 / 고구려 멸망'),('675·676','매소성 → 기벌포 승리, 삼국 통일')]),
('남북국','🏮','#e6dcf7','#7b56c2',[
('681','신문왕: 김흠돌의 난 진압'),('687·689','관료전 지급 / 녹읍 폐지'),('698','대조영, 발해 건국'),('732','발해 무왕: 장문휴 산둥 공격'),('8세기 후반','발해 문왕: 3성 6부 정비'),
('9세기 전반','발해 선왕: 해동성국'),('822','김헌창의 난'),('828','장보고, 청해진 설치'),('889','원종·애노의 난'),('900·901','후백제(견훤) / 후고구려(궁예)'),
('918·926','고려 건국 / 발해 멸망'),('927·930','공산 전투 패배 / 고창 전투 승리'),('935·936','신라 항복 / 일리천 → 후삼국 통일')]),
('고려','🐉','#d8f0dc','#3c9a56',[
('943','태조: 훈요 10조 (사심관·기인 제도)'),('956·958','광종: 노비안검법 / 과거제'),('982·983','성종: 시무 28조 / 12목 설치'),('993','거란 1차 침입, 서희 강동 6주'),
('1019','강감찬 귀주 대첩'),('1107','윤관 별무반, 동북 9성'),('1126','이자겸의 난'),('1135','묘청의 서경 천도 운동'),('1170','무신 정변'),
('1176·1198','망이·망소이의 난 / 만적의 난'),('1196','최충헌 집권(교정도감)'),('1232','강화도 천도, 처인성 승리'),('1270~1273','개경 환도, 삼별초 항쟁'),
('원 간섭기','부마국, 정동행성, 쌍성총관부, 관제 격하'),('1356','공민왕 반원 개혁(쌍성총관부 수복)'),('1366','신돈, 전민변정도감'),('1388·1391','위화도 회군 / 과전법')]),
('조선 전기','👑','#fff3bf','#c99a06',[
('1392·1394','조선 건국 / 한양 천도'),('1413·1414','태종: 호패법 / 6조 직계제'),('1419','이종무, 쓰시마섬 토벌'),('1436','세종: 의정부 서사제'),('1443','훈민정음 창제(1446 반포)'),
('15세기 전반','4군 6진 개척'),('1453','계유정난(세조)'),('1485','성종: 경국대전 완성'),('1498·1504','무오사화 / 갑자사화'),('1519','기묘사화(조광조, 현량과)'),
('1545','을사사화'),('1575','동인·서인 분당(이조 전랑)'),('1592','임진왜란: 한산도·진주·행주'),('1597','정유재란: 명량')]),
('조선 후기','📜','#ffe0e6','#d0506e',[
('1608','광해군: 대동법(경기도)'),('1623','인조반정 → 친명배금'),('1627·1636','정묘호란(형제) / 병자호란(군신)'),('1659·1674','예송(현종)'),('1680~1694','환국(숙종)'),
('1712','백두산정계비'),('1724','영조 즉위, 탕평책'),('1750','균역법'),('1776','정조 즉위, 규장각'),('1796','수원 화성 완공'),
('1811','홍경래의 난'),('1860','최제우, 동학 창시'),('1862','임술 농민 봉기, 삼정이정청'),('1863','흥선 대원군 집권(서원 정리·호포제)')]),
('흥선 대원군과 개항','⚓','#d6f3f1','#2a9d8f',[
('1863','흥선 대원군: 비변사 축소, 경복궁 중건(당백전·원납전)'),('1866','병인박해 → 병인양요(외규장각 도서 약탈) / 제너럴셔먼호'),('1868','오페르트 도굴 사건'),('1871','신미양요(어재연, 광성보) → 척화비'),
('1875·1876','운요호 사건 → 강화도 조약(부산·원산·인천, 해안 측량권)'),('1880·1881','통리기무아문·별기군 / 영선사·조사 시찰단 / 영남 만인소'),('1882','조미 조약(거중 조정·최혜국) / 임오군란 → 제물포 조약'),
('1884','갑신정변(14개조 정강) → 한성 조약·톈진 조약'),('1885','거문도 사건 → 한반도 중립화론')]),
]
THEMES=[('주제별 흐름: 경제·신분·문화','🧺','#fff0d9','#d9822b',[
('토지','녹읍(조세+노동력) → 관료전(신문왕) → 전시과(경종→목종→문종 현직) → 과전법(1391) → 직전법(세조) → 관수 관급제(성종)'),
('수취','세종 공법(전분 6등·연분 9등) → 영정법(인조, 4~6두) / 대동법(광해군, 공인) / 균역법(영조, 1필) → 호포제(대원군)'),
('상업','벽란도(고려) → 공인·사상(송상·경강상인·만상·내상), 신해통공(정조), 상평통보'),
('신분','골품제(신라) → 향·부곡·소, 백정=농민(고려) → 양천제·반상제(조선) → 공명첩·노비종모법·공노비 해방(1801)'),
('사상','원효(아미타)·의상(화엄) → 의천(교관겸수)·지눌(정혜쌍수) → 성리학(안향) → 이황·이이 → 실학(유형원·이익·정약용 / 박지원·박제가) → 동학(1860)'),
('역사서','삼국사기(1145) → 삼국유사·제왕운기(원 간섭기) → 동사강목·발해고(조선 후기)')])]
def row(y,t,c):
    s=lv(t); st=f'<span class="st s{s}">{"★"*s}</span>' if s else ''
    return f'<div class="r{" hot" if s==3 else ""}"><span class="dot" style="background:{c}"></span><b class="y">{y}</b><span class="t">{t}</span>{st}</div>'
cards=[]
for name,ic,bg,c,ev in ERAS:
    cards.append(f'<section class="era" style="background:{bg};border-color:{c}"><h2 style="color:{c}"><span class="ic">{ic}</span>{name}</h2><div class="line" style="border-color:{c}66">'+''.join(row(y,t,c) for y,t in ev)+'</div></section>')
for name,ic,bg,c,ev in THEMES:
    cards.append(f'<section class="era" style="background:{bg};border-color:{c}"><h2 style="color:{c}"><span class="ic">{ic}</span>{name}</h2><div class="line" style="border-color:{c}66">'+''.join(row(y,t,c) for y,t in ev)+'</div></section>')
L=cards[:4]; R=cards[4:]
TIPS=[('정묘호란','형제 관계(후금)','병자호란','군신 관계(청)'),('6조 직계제','태종·세조(왕권↑)','의정부 서사제','세종(조화)'),('고려 삼사','회계','조선 삼사','언론'),('서희','강동 6주(외교)','강감찬','귀주 대첩'),('의천','교종 중심 천태종','지눌','선종 중심 수선사'),('병인양요','프랑스(외규장각)','신미양요','미국(광성보)')]
TIP='<section class="era tip"><h2 style="color:#6b5b95;grid-column:1/3"><span class="ic">💡</span>헷갈림 짝꿍</h2>'+''.join(f'<div class="pr"><span class="a"><b>{a}</b> {b}</span><span class="vs">vs</span><span class="a"><b>{c}</b> {d}</span></div>' for a,b,c,d in TIPS)+'</section>'
html=f'''<!DOCTYPE html><html lang="ko"><meta charset="utf-8"><style>
@font-face{{font-family:Jua;src:url(file:///tmp/font/Jua-Regular.ttf)}}
@font-face{{font-family:Gowun;src:url(file:///tmp/font/GowunDodum-Regular.ttf)}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:Gowun,sans-serif;color:#333}}
.page{{width:210mm;height:297mm;padding:6mm 7mm 5mm;background:#fffdf7;background-image:radial-gradient(#f3e9d2 1px,transparent 1px);background-size:5mm 5mm;position:relative;overflow:hidden}}
header{{display:flex;align-items:center;justify-content:space-between;margin-bottom:1.6mm}}
h1{{font-family:Jua;font-size:19pt;margin:0;color:#3b3355;letter-spacing:.5px}}
h1 small{{font-size:10.5pt;color:#8a7f9e;margin-left:6px}}
.legend{{font-size:7.6pt;background:#fff;border:1.5px dashed #e0b84a;border-radius:10px;padding:1.6mm 3mm;line-height:1.45}}
.legend .st{{margin:0 1px}}
.cols{{display:flex;gap:3.5mm;align-items:flex-start}}.col{{flex:1;display:flex;flex-direction:column;gap:2mm}}
.era{{border:2px solid;border-radius:14px;padding:1.6mm 2.4mm 1.3mm;box-shadow:2px 2px 0 rgba(0,0,0,.06)}}
.era h2{{font-family:Jua;font-size:11.5pt;margin:0 0 .7mm;display:flex;align-items:center;gap:5px}}
.ic{{font-size:12pt;background:#fff;border-radius:50%;width:6.6mm;height:6.6mm;display:inline-flex;align-items:center;justify-content:center;box-shadow:0 0 0 1.5px currentColor}}
.line{{border-left:2px dotted;margin-left:2.6mm;padding-left:2.4mm}}
.r{{display:flex;align-items:baseline;gap:4px;font-size:7.05pt;line-height:1.24;position:relative;padding:0}}
.dot{{position:absolute;left:-3.55mm;top:1.5mm;width:2mm;height:2mm;border-radius:50%;border:1px solid #fff}}
.y{{font-family:Jua;font-weight:400;min-width:14.5mm;color:#555;font-size:7.1pt}}
.t{{flex:1}}
.hot .t{{background:linear-gradient(transparent 55%,#ffe37a 55%);font-weight:700}}
.st{{font-size:7pt;white-space:nowrap}}.s3{{color:#e0453a}}.s2{{color:#f08a24}}.s1{{color:#c9a227}}
.tip{{margin-top:1.6mm;padding-top:1mm!important;padding-bottom:1mm!important;display:grid;grid-template-columns:1fr 1fr;column-gap:4mm;background:#fff;border-color:#b9a7e0;border-style:dashed}}.pr{{display:flex;align-items:center;gap:4px;font-size:7pt;margin:.45mm 0}}.pr .a{{flex:1;background:#f6f2ff;border-radius:8px;padding:.6mm 1.6mm}}.pr .vs{{font-family:Jua;color:#d0506e;font-size:8pt}}
footer{{position:absolute;bottom:3.5mm;left:7mm;right:7mm;font-size:7pt;color:#998;display:flex;justify-content:space-between}}
</style><body><div class="page"><header><h1>한국사1 1회고사 한눈에 연대표<small>선사 ~ 갑신정변</small></h1>
<div class="legend"><b>빈출 표시</b> (학교 기출 13개교 분석)<br><span class="st s3">★★★</span> 8개교 이상 · <span class="st s2">★★</span> 4~7개교 · <span class="st s1">★</span> 1~3개교<br><span style="background:linear-gradient(transparent 55%,#ffe37a 55%)">형광펜</span> = 꼭 외우기</div></header>
<div class="cols"><div class="col">{"".join(L)}</div><div class="col">{"".join(R)}</div></div>{TIP}
<footer><span>암기쌤 amgissam.com</span><span>1회고사 범위: 01~09단원 (학교마다 범위 확인!)</span></footer></div></body></html>'''
open('/tmp/tl/t1.html','w').write(html)
