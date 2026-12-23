import json,re
H=json.load(open('/home/user/amgissam-data/backup/w1/hist/hot.json'))['kw']; nz=lambda t: re.sub(r'[\s·ㆍ]','',t)
HN={nz(k):v for k,v in H.items()}
def lv(t):
    c=max([v for k,v in HN.items() if k in nz(t)] or [0]); return 5 if c>=9 else 4 if c>=7 else 3 if c>=5 else 2 if c>=3 else 1 if c>=1 else 0
ERA={'p':('선사·고조선','#e08a3c','#fde2c8'),'s':('삼국','#3d7fc4','#d9ecff'),'n':('남북국','#7b56c2','#e6dcf7'),'g':('고려','#3c9a56','#d8f0dc'),
     'j':('조선 전기','#c99a06','#fff3bf'),'h':('조선 후기','#d0506e','#ffe0e6'),'k':('개항','#2a9d8f','#d6f3f1')}
EV=[('p','70만 년 전','🪨','구석기 뗀석기·이동 생활'),('p','BC 8000','🏺','신석기 빗살무늬 토기·농경'),('p','BC 2000','⛰️','청동기 고인돌·계급 등장'),
('p','BC 2333','🐻','고조선 건국 단군왕검(제정일치)'),('p','BC 194','⚔️','위만 집권 철기 문화'),('p','초기 국가','🎎','부여 사출도 · 삼한 천군·소도'),
('s','371','🏹','백제 근초고왕 평양성 공격'),('s','372','🪷','고구려 소수림왕 불교·태학·율령'),('s','400','🐎','광개토 대왕 신라 구원(왜 격퇴)'),
('s','427','🏯','장수왕 평양 천도(남진)'),('s','527','📿','신라 법흥왕 율령·불교 공인'),('s','538','🚣','백제 성왕 사비 천도·남부여'),
('s','553','🗺️','진흥왕 한강 차지·대가야 정복'),('s','612','🌊','살수 대첩(을지문덕)'),('s','676','🏆','매소성·기벌포 → 삼국 통일'),
('n','687','🌾','신문왕 관료전 지급·녹읍 폐지'),('n','698','🐯','대조영 발해 건국'),('n','732','⛵','발해 무왕 장문휴 산둥 공격'),
('n','828','⚓','장보고 청해진 설치'),('n','900·901','👑','후백제(견훤)·후고구려(궁예)'),('n','936','🐲','고려 후삼국 통일'),
('g','956','📜','광종 노비안검법·과거제'),('g','982','📝','성종 시무 28조·12목'),('g','993','🗣️','서희 담판 강동 6주'),
('g','1019','🛡️','강감찬 귀주 대첩'),('g','1107','🐴','윤관 별무반·동북 9성'),('g','1135','🌀','묘청의 서경 천도 운동'),
('g','1170','🗡️','무신 정변 → 최씨 정권'),('g','1232','🏝️','강화 천도·처인성 승리'),('g','1270','🚩','개경 환도·삼별초 항쟁'),
('g','1356','🔓','공민왕 반원 개혁'),('g','1388','🔙','위화도 회군'),('g','1391','🌱','과전법 실시'),
('j','1392','🏰','조선 건국(이성계·정도전)'),('j','1414','🗂️','태종 6조 직계제·호패법'),('j','1443','🔤','세종 훈민정음 창제'),
('j','1485','📘','성종 경국대전 완성'),('j','1519','🍂','기묘사화(조광조)'),('j','1592','🐢','임진왜란 이순신 활약'),
('h','1608','🍚','광해군 대동법(경기도)'),('h','1636','❄️','병자호란 청과 군신 관계'),('h','1680','🔄','숙종 환국'),
('h','1712','🏔️','백두산정계비'),('h','1750','⚖️','영조 탕평책·균역법'),('h','1776','📚','정조 규장각·화성'),
('h','1811','🔥','홍경래의 난'),('h','1860','☯️','최제우 동학 창시'),('h','1862','✊','임술 농민 봉기'),
('k','1863','🏗️','흥선 대원군 경복궁 중건'),('k','1866','⛴️','병인양요(프랑스)'),('k','1871','🪧','신미양요 → 척화비'),
('k','1876','📃','강화도 조약(3개 항구 개항)'),('k','1882','💥','임오군란·조미 조약'),('k','1884','✉️','갑신정변(우정총국)')]
assert len(EV)==54, len(EV)
W,HH=794,1123; TOP=92; RH=114; ROWS=9; PER=6; L=96; R=W-96; step=(R-L)/PER; RY=34  # road y offset in row
def pos(i):
    r,c=divmod(i,PER); 
    if r%2: c=PER-1-c
    return L+(c+.5)*step, TOP+r*RH+RY
# road path
pts=[pos(i) for i in range(54)]
d=f'M{L-30},{pts[0][1]:.0f} '
for r in range(ROWS):
    y=TOP+r*RH+RY
    if r%2==0: d+=f'L{R:.0f},{y} '
    else: d+=f'L{L:.0f},{y} '
    if r<ROWS-1:
        ny=y+RH; rad=RH/2
        d+= (f'A{rad},{rad} 0 0 1 {R:.0f},{ny} ' if r%2==0 else f'A{rad},{rad} 0 0 0 {L:.0f},{ny} ')
d+=f'L{(R+30) if (ROWS-1)%2==0 else L-30},{TOP+(ROWS-1)*RH+RY}'
nodes=[]; prev=None
from scenes import SC
for i,(e,y,ic,t) in enumerate(EV):
    ic=SC[i]
    x,yy=pts[i]; nm,c,bg=ERA[e]; s=lv(t+' '+y)
    st=f'<span class="st s{s}">{"★"*s}</span>' if s else ''
    chip=f'<div class="chip" style="background:{c}">{nm}</div>' if e!=prev else ''
    prev=e
    nodes.append(f'<div class="nd{" hot" if s>=4 else ""}" style="left:{x-step/2:.1f}px;top:{yy:.1f}px;width:{step:.1f}px">{chip}<div class="pic">{ic}</div><div class="yr" style="background:{c}">{y}</div><div class="tx"><span class="hl">{t}</span>{st}</div></div>')
deco=''.join(f'<div class="dc" style="left:{x}px;top:{y}px;font-size:{f}px;opacity:{o}">{e}</div>' for x,y,f,o,e in [(14,120,18,.55,'☁️'),(752,232,16,.5,'✨'),(12,560,16,.5,'🌸'),(756,450,18,.5,'☁️'),(10,880,16,.5,'✨'),(758,760,16,.5,'🌸'),(760,980,18,.5,'☁️')])
html=f'''<!DOCTYPE html><html lang="ko"><meta charset="utf-8"><style>
@font-face{{font-family:Jua;src:url(file:///tmp/font/Jua-Regular.ttf)}}
@font-face{{font-family:Gowun;src:url(file:///tmp/font/GowunDodum-Regular.ttf)}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}
body{{margin:0;font-family:Gowun,sans-serif;color:#333}}
.page{{width:{W}px;height:{HH}px;position:relative;overflow:hidden;background:#fffdf7;background-image:radial-gradient(#f3e9d2 1px,transparent 1px);background-size:18px 18px}}
header{{position:absolute;left:28px;right:28px;top:16px;display:flex;justify-content:space-between;align-items:center}}
h1{{font-family:Jua;font-size:22px;margin:0;color:#3b3355;white-space:nowrap}} h1 small{{font-size:12px;color:#8a7f9e;margin-left:6px}}
.legend{{font-size:9.5px;white-space:nowrap;background:#fff;border:1.5px dashed #e0b84a;border-radius:10px;padding:5px 10px;line-height:1.5}}
svg.road{{position:absolute;left:0;top:0}}
.nd{{position:absolute;height:0}}
.pic{{position:absolute;left:50%;top:-60px;width:54px;height:54px;margin-left:-27px;filter:drop-shadow(1px 2px 0 rgba(0,0,0,.10))}}.pic svg{{width:100%;height:100%;display:block}}
.hot .pic{{filter:drop-shadow(0 0 4px #ffd23f) drop-shadow(1px 2px 0 rgba(0,0,0,.10))}}
.yr{{position:absolute;left:50%;top:-8px;transform:translateX(-50%);font-family:Jua;font-size:10.5px;height:16px;line-height:16px;color:#fff;padding:0 7px;border-radius:8px;white-space:nowrap;box-shadow:0 1px 0 rgba(0,0,0,.18)}}
.tx{{position:absolute;left:0;right:0;top:11px;text-align:center;font-size:9.6px;line-height:1.28;padding:0 3px;word-break:keep-all}}
.hot .tx{{font-weight:700}}.hot .hl{{background:linear-gradient(transparent 58%,#ffe37a 58%);-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.st{{font-size:8.5px;margin-left:2px;white-space:nowrap}}.st{{color:#F5A623;text-shadow:0 1px 0 #b36b00}}
.chip{{position:absolute;top:-70px;left:2px;color:#fff;font-family:Jua;font-size:10px;padding:1px 7px;border-radius:9px;white-space:nowrap;box-shadow:1px 1px 0 rgba(0,0,0,.15)}}
.dc{{position:absolute}}.bb svg{{width:100%;height:100%;display:block}}
.flag{{position:absolute;font-family:Jua;font-size:12px;color:#fff;padding:2px 8px;border-radius:10px}}
footer{{position:absolute;bottom:10px;left:28px;right:28px;font-size:9.5px;color:#998;display:flex;justify-content:space-between}}
</style><body><div class="page">
<header><h1>🐾 한국사1 1회고사 연대표 산책길<small>선사 ~ 갑신정변</small></h1>
<div class="legend"><b>별 = 기출 학교 수</b>(13개교 중) <span class="st">★★★★★</span>9↑ <span class="st">★★★★</span>7~8 <span class="st">★★★</span>5~6 <span class="st">★★</span>3~4 <span class="st">★</span>1~2<br>노란 테두리·형광펜 = 꼭 외우기 · 길 따라 → ← 지그재그!</div></header>
<svg class="road" width="{W}" height="{HH}"><path d="{d}" fill="none" stroke="#e9dcc0" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="7 7" stroke-linecap="round"/></svg>
<div class="flag" style="left:20px;top:{TOP+RY-34}px;background:#e08a3c">출발!</div>
<div class="flag" style="left:{R+6}px;top:{TOP+(ROWS-1)*RH+RY-34}px;background:#2a9d8f">도착! 🎉</div>
{deco}{''.join(nodes)}
<footer><span>암기쌤 amgissam.com</span><span>1회고사 범위: 01~09단원 (학교마다 범위 확인!)</span></footer></div></body></html>'''
open('/tmp/tl/t2.html','w').write(html)
