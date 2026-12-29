# 04곡 영상 설정. 장면·카드는 04/build_picker.py, 형님이 고른 그림(여러 장)은 04/picks_04.json. 한 장면에 여러 장이면 그 장면 시간 동안 차례로 넘어간다(scene.more). 노래가 나오면 al_04.json.
import json,os,sys,re,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)));V=os.getcwd()
sp=importlib.util.spec_from_file_location('bp','../04/build_picker.py');bp=importlib.util.module_from_spec(sp);sp.loader.exec_module(bp);os.chdir(V)
from PIL import Image,ImageEnhance,ImageOps
from card import lower
A='../04/';S=dict(bp.S);MJ=bp.M;STEP=4.8
PK=json.load(open(A+'picks_04.json'))
# 같은 그림을 쓰는 덧장면(자료 카드만 다름)
for k,o,c in (('22b','22',dict(table=('당의 욕심',['백제 땅 → 웅진도독부','신라 땅 → 계림도독부','고구려 땅 → 안동도호부'],-1,'출처: 삼국사기'))),
 ('27b','27',dict(table=('삼국 통일',['의의: 당을 몰아낸 자주적 통일','한계: 외세를 끌어들임','한계: 대동강 남쪽에 그침'],0,'676년'))),
 ('26b','26',{}),('09b','09',{}),
 ('24','24',dict(table=('백제 부흥 운동',['복신·도침 (주류성)','흑치상지 (임존성)','백강 전투 (663)'],0,'출처: 삼국사기'))),
 ('25','25',dict(table=('고구려 부흥 운동',['검모잠 (한성)','안승 → 신라가 보덕국왕','고연무 (오골성)'],0,'출처: 삼국사기'))),
 ('17','17',dict(table=('골품제',['성골·진골: 최고 관등','6두품: 6등급 아찬까지','집·옷·수레까지 제한'],2,'출처: 삼국사기')))): S[k]=(*S[o][:3],c)
PK['22b']=PK['22'][1:]+PK['22'][:1];PK['27b']=PK['27'][1:]+PK['27'][:1];PK['26b']=PK['26'][1:]+PK['26'][:1];PK['09b']=PK['09'][1:]+PK['09'][:1]
# 마지막 후렴에 아직 안 나온 그림을 넣는다
S['06c']=S['06'];S['10c']=S['10'];PK['06c']=['06_1','07_0','08_3'];PK['10c']=['10_2','13_0','14b_2']
L=[('동쪽 끝 작은 나라, 천 년을 꿈꾼다!','01'),('거서간 차차웅 이사금 마립간 그리고 왕','02'),('내물왕은 김씨가 왕위를 이어','03'),('왕의 이름은 마립간','03'),('지증왕은 나라 이름 신라','04'),('이사부가 우산국을 정복했지','05'),
('법흥왕은 율령 반포, 불교 공인','06',0),('진흥왕은 화랑도, 한강 차지','10',0),('을지문덕 살수 대첩','19'),('매소성 기벌포, 삼국 통일','26'),
('법흥왕은 병부를 두고 상대등을 세워','07'),('이차돈의 순교로 불교를 공인해','08'),('진흥왕은 화랑도를 고쳐 인재를 길러','11'),('한강을 차지하고','12'),('대가야를 정복해','13'),('단양 적성비','14'),('네 곳의 순수비','15'),
('임신서기석에 새긴 두 청년의 맹세','16'),('유교 경전 삼 년 안에 다 배우자고','16'),('골품제는 관등부터 집과 수레까지 막아','17'),('설계두는 신라를 떠나갔지','18'),
('법흥왕은 율령 반포, 불교 공인','09'),('진흥왕은 화랑도, 한강 차지','12'),('을지문덕 살수 대첩','19'),('매소성 기벌포, 삼국 통일','27'),
('수나라 백만 대군','19'),('우중문에게 시를 보낸 을지문덕','19'),('살수에서 크게 이겼지','19'),('연개소문이 권력을 잡고','20'),('천리장성을 쌓아 당나라를 막아','20'),('안시성은 끝까지 버텨 냈지','21'),('백제 의자왕, 대야성 함락','22'),('김춘추는 당으로 건너가 나당 동맹','22'),
('황산벌에 선 계백의 오천 결사대','23'),('사비성이 무너지고 백제가 멸망','23'),('복신과 도침이 다시 일어났지만','24',0),('왜의 배와 함께 백강에서 졌지','24',2),('평양성도 무너져 고구려 멸망','25',-1),('검모잠과 안승이 부흥 운동','25',0),
('당은 웅진도독부, 안동도호부','22b'),('한반도를 모두 차지하려 했지','22b'),('신라가 당과 맞서 싸워','26b'),('매소성에서 이기고','26b'),('기벌포에서 이겨','27'),('당을 몰아낸 자주적인 통일','27b',0),('외세를 끌어들이고 대동강 남쪽에 그친 한계','27b',1),
('법흥왕은 율령 반포, 불교 공인','06c',0),('진흥왕은 화랑도, 한강 차지','10c',1),('을지문덕 살수 대첩','19'),('매소성 기벌포, 삼국 통일','26'),
('작은 걸음도 멈추지 않으면','11'),('가장 먼 꿈에 닿을 수 있어','12')]
CUT={45:'끌어들이고'}
MID={}
INTRO=3.0
T=json.load(open('al_04.json')) if os.path.exists('al_04.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_04l.json')) if os.path.exists('split_04l.json') else {}
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img04',exist_ok=True)
def img(k,n):
    o=f'img04/{n}.jpg'
    if n=='X': n='11_3';o='img04/25c.jpg'
    if not os.path.exists(o) or '--img' in sys.argv:
        im=Image.open(MJ+n+'.png').convert('RGB')
        if S[k][3].get('flip') and n==S[k][2][0]: im=ImageOps.mirror(im)
        im=ImageOps.fit(im,(1920,1080),Image.LANCZOS)
        ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.15)).enhance(1.1).save(o,quality=93)
    return o
ev=[(t,l[1],l[2] if len(l)>2 else None) for t,l in zip(T,L)]
sc=[];prev=None
for t,k,h in ev:
    if k==prev:
        if h is not None: sc[-1]['hl'].append([round(t,2),h])
        continue
    d=S[k][3];x={'t0':0 if not sc else round(t-.3,2),'k':k,'yr':'','card':None,'gag':'','hl':[]}
    if 'rel' in d:
        b=os.path.basename(d['rel']);w,hh=Image.open(A+d['rel']).size;z=min(d.get('w',430)/w,d.get('h',400)/hh)
        Image.open(A+d['rel']).convert('RGB').save('rel/04_'+b,quality=93)
        x['relic']={'img':'rel/04_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유물')}
    if 'table' in d:
        a=d['table'];x['table']={'t':a[0],'l':[re.sub(' → ',': ',q) for q in a[1]],'h':h if h is not None else a[2],'src':a[3]}
    sc.append(x);prev=k
# 여러 장: 장면 시간을 고르게 나눈다. 다시 나오는 장면(후렴)은 앞에서 안 쓴 그림부터 돌려 쓴다. 한 장은 1.3초 이상.
use={};fast=[]
for i,x in enumerate(sc):
    k=x['k'];P=PK[k];e=(sc[i+1]['t0'] if i+1<len(sc) else END);d=e-x['t0'];o=use.get(k,0)
    m=len(P) if k not in use else max(1,min(len(P),int(d/2.2)))
    m=max(1,min(m,int(d/1.3)));Q=[P[(o+j)%len(P)] for j in range(m)];use[k]=o+m
    if d/m<1.7: fast.append((k,round(d/m,1)))
    x['img']=img(k,Q[0]);x['more']=[{'img':img(k,q),'t0':round(x['t0']+d*(j+1)/m,2)} for j,q in enumerate(Q[1:])]
# 노래 시작 전 반주가 길면(03은 18초) 멋진 그림을 차례로 보여 준다
if T[0]>8:
    # 전주: 제목(매소성 장군, 썸네일 그림) → 움직이는 매소성 장군(수노 Kling 5초, clip04/26) → 그림
    e=round(T[0]-.3,2);d1=3.9;d2=8.7;sc[0]['t0']=e if e-d2>1.2 else d2;B={'yr':'','card':None,'gag':'','hl':[]}
    sc[0:0]=[{'t0':0,'k':'00','img':'thumbL/hs1_04.jpg','more':[],**B},{'t0':d1,'k':'0v','img':img('26','26_1'),'more':[],'vf':1,**B}]+([{'t0':d2,'k':'0c','img':img('21','21_1'),'more':[],**B}] if e-d2>1.2 else [])
for x in sc:
    if x.get('vf')==1: x['vf']={'dir':os.path.abspath('clip04/26'),'n':len(os.listdir('clip04/26')),'fps':24} if os.path.isdir('clip04/26') else None
    if not x.get('vf',1): x.pop('vf')
print('못 넣은 그림',[q for k,P in PK.items() if len(k)==2 for q in P[use.get(k,0):]],'빠른 장면',fast)
at=lambda s:next(round(t-.1,2) for t,l in zip(T,L) if s in l[0])
ln=[]
for i,(t,l) in enumerate(zip(T,L)):
    e=round((T[i+1] if i+1<len(T) else min(END,t+7))-.15,2);c=CUT.get(i)
    if c:
        j=l[0].index(c)+len(c);m=SP.get(str(i)) or round(t+(e-t)*j/len(l[0]),2)
        ln+=[{'t0':round(t,2),'t1':round(m-.05,2),'text':l[0][:j].rstrip(', ')},{'t0':m,'t1':e,'text':l[0][j:].strip()}]
    else: ln.append({'t0':round(t,2),'t1':e,'text':l[0]})
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':4,'sub':'노래로 외우는'},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 04','title':'신라의 성장과<br>삼국 통일','introEnd':min(4.8,T[0]-.6),'scenes':sc,
 'tlx':[{'t0':at(s),'y':y,'e':e} for s,y,e in (('대가야를','562','대가야 정복'),('수나라 백만','612','살수 대첩'),('안시성은','645','안시성 싸움'),('사비성이','660','백제 멸망'),('평양성도','668','고구려 멸망'),('기벌포에서','676','삼국 통일'))],'lines':ln}
json.dump(C,open('cfg_04.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
