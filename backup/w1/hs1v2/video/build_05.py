# 05곡 영상 설정. 장면·카드는 05/build_picker.py, 형님이 고른 그림(여러 장)은 04/picks_05.json. 한 장면에 여러 장이면 그 장면 시간 동안 차례로 넘어간다(scene.more). 노래가 나오면 al_05.json.
import json,os,sys,re,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)));V=os.getcwd()
sp=importlib.util.spec_from_file_location('bp','../05/build_picker.py');bp=importlib.util.module_from_spec(sp);sp.loader.exec_module(bp);os.chdir(V)
from PIL import Image,ImageEnhance,ImageOps
from card import lower
A='../05/';S=dict(bp.S);MJ=bp.M;STEP=4.8
PK=json.load(open(A+'picks_05.json'))
# 05 후렴 덧장면(자료 카드만 다름). x는 두 번째부터의 후렴
for k,o,c in (('08b','08',{}),('15b','15',{}),('16b','16',{}),('25b','25',{}),('26b','26',S['26'][3]),('26c','26',{})): S[k]=(*S[o][:3],c)
PK['08b']=PK['08'][1:]+PK['08'][:1];PK['15b']=PK['15'][1:]+PK['15'][:1];PK['16b']=PK['16'][1:]+PK['16'][:1];PK['25b']=PK['25'];PK['25']=['25_2','26_2','25_1'];PK['26b']=PK['26'];PK['26c']=PK['26'][1:]+PK['26'][:1]
L=[('동해의 용이 된 왕, 나라를 지킨다!','01'),('무열왕은 진골 출신 첫 임금','02'),('문무왕은 삼국 통일을 이루고','03'),('외사정을 보내 지방관을 살폈지','04'),('동해 바다 대왕암에 잠들었네','05'),
('신문왕은 녹읍 폐지, 관료전 주고','08',1),('국학을 세워 인재를 길러','10'),('전국은 구주 오소경','15',0),('중앙군은 구서당','16',0),
('신문왕은 김흠돌의 난을 누르고','06'),('귀족의 힘이 되던 녹읍을 없애','07'),('학문 깊은 육두품이','11'),('왕의 곁에서 뜻을 보탰지','11'),
('왕의 명령 받드는 집사부','12'),('우두머리 시중은 힘이 세지고','12'),('상대등과 화백 회의는 약해져','13'),('사정부가 관리들을 감찰했지','14'),
('신문왕은 녹읍 폐지, 관료전 주고','09'),('국학을 세워 인재를 길러','10'),('전국은 구주 오소경','15b'),('중앙군은 구서당','16b'),
('수도가 동쪽에 치우쳐 오소경을 두고','15',1),('지방 세력은 수도에 머무는 상수리 제도','17'),('구서당엔 신라인, 백제인, 고구려인, 말갈인까지','16',1),('지방에는 십정을 두었지','18'),
('성덕왕은 백성에게 정전을 주고','19'),('원성왕은 독서삼품과로 인재를 뽑아','20'),('서원경 민정 문서엔','21'),('사람도 소와 말도 나무도 다 적었지','21'),
('원효는 일심, 백성과 함께 나무아미타불','22'),('의상은 화엄 사상, 부석사','23'),('혜초는 인도를 다녀와 왕오천축국전','24'),('불국사 석굴암 다보탑','25'),('석가탑에서 나온 가장 오래된 목판 인쇄물','29'),
('장보고는 완도에 청해진을 세워','27'),('해적을 물리치고 바닷길을 열어','27'),('울산항에는 아라비아 상인까지','28'),
('신문왕은 녹읍 폐지, 관료전 주고','08b'),('국학을 세워 인재를 길러','10'),('전국은 구주 오소경','15b'),('중앙군은 구서당','16b'),
('처음 가는 길도 한 걸음 내디디면','23'),('어느새 나의 길이 된다','26c')]
CUT={}
MID={}
INTRO=3.0
T=json.load(open('al_05.json')) if os.path.exists('al_05.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_05l.json')) if os.path.exists('split_05l.json') else {}
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img05',exist_ok=True)
def img(k,n):
    o=f'img05/{n}.jpg'
    if n=='X': n='11_3';o='img05/25c.jpg'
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
        Image.open(A+d['rel']).convert('RGB').save('rel/05_'+b,quality=93)
        x['relic']={'img':'rel/05_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유적' if any(q in d['name'] for q in ('대왕암','청해진','다보탑')) else '실제 유물')}
    if 'table' in d:
        a=d['table'];x['table']={'t':a[0],'l':[re.sub(' → ',': ',q) for q in a[1]],'h':h if h is not None else a[2],'src':a[3]}
    sc.append(x);prev=k
# 여러 장: 장면 시간을 고르게 나눈다. 다시 나오는 장면(후렴)은 앞에서 안 쓴 그림부터 돌려 쓴다. 한 장은 1.3초 이상.
# 노래가 짧아(2:55) 못 넣은 그림을 다시 나오는 줄에 넣는다: (장면, 몇 번째 나옴)→그림 목록
EX={('09',0):['09r_0','13_1'],('10',2):['10_3','20_3'],('15b',1):['15_0','17_2'],('23',1):['23_0','18_0'],('26c',0):['19_3','25_1','26_1','26_2']};cnt={}
use={};fast=[]
for i,x in enumerate(sc):
    k=x['k'];P=PK[k];e=(sc[i+1]['t0'] if i+1<len(sc) else END);d=e-x['t0'];o=use.get(k,0)
    m=len(P) if k not in use else max(1,min(len(P),int(d/2.2)))
    m=max(1,min(m,int(d/1.3)));Q=[P[(o+j)%len(P)] for j in range(m)];use[k]=o+m
    c=cnt.get(k,0);cnt[k]=c+1
    if (k,c) in EX: Q=EX[k,c];m=len(Q)
    if d/m<1.7: fast.append((k,round(d/m,1)))
    x['img']=img(k,Q[0]);x['more']=[{'img':img(k,q),'t0':round(x['t0']+d*(j+1)/m,2)} for j,q in enumerate(Q[1:])]
# 노래 시작 전 반주가 길면(03은 18초) 멋진 그림을 차례로 보여 준다
if T[0]>8:
    # 전주: 제목(매소성 장군, 썸네일 그림) → 움직이는 매소성 장군(수노 Kling 5초, clip05/05) → 그림
    e=round(T[0]-.3,2);d1=3.9;d2=8.7;sc[0]['t0']=e if e-d2>1.2 else d2;B={'yr':'','card':None,'gag':'','hl':[]}
    sc[0:0]=[{'t0':0,'k':'00','img':'img05/05r_3f.jpg','more':[],**B},{'t0':d1,'k':'0v','img':'img05/05r_3f.jpg','more':[],'vf':1,**B}]+([{'t0':d2,'k':'0c','img':img('27','27_1'),'more':[],**B}] if e-d2>1.2 else [])
for x in sc:
    if x.get('vf')==1: x['vf']={'dir':os.path.abspath('clip05/05'),'n':len(os.listdir('clip05/05')),'fps':24} if os.path.isdir('clip05/05') else None
    if not x.get('vf',1): x.pop('vf')
SEEN={im[6:-4] for x in sc for im in [x['img']]+[y['img'] for y in x['more']]}
print('못 넣은 그림',[q for k,P in PK.items() if len(k)==2 for q in P if q not in SEEN],'빠른 장면',fast)
at=lambda s:next(round(t-.1,2) for t,l in zip(T,L) if s in l[0])
ln=[]
for i,(t,l) in enumerate(zip(T,L)):
    e=round((T[i+1] if i+1<len(T) else min(END,t+7))-.15,2);c=CUT.get(i)
    if c:
        j=l[0].index(c)+len(c);m=SP.get(str(i)) or round(t+(e-t)*j/len(l[0]),2)
        ln+=[{'t0':round(t,2),'t1':round(m-.05,2),'text':l[0][:j].rstrip(', ')},{'t0':m,'t1':e,'text':l[0][j:].strip()}]
    else: ln.append({'t0':round(t,2),'t1':e,'text':l[0]})
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':4,'sub':'노래로 외우는'},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 05','title':'통일 신라','introEnd':min(4.8,T[0]-.6),'scenes':sc,
 'tlx':[{'t0':at(s),'y':y,'e':e} for s,y,e in (('무열왕은','654','무열왕 즉위'),('문무왕은','676','삼국 통일'),('신문왕은 김흠돌','681','김흠돌의 난'),('귀족의 힘','689','녹읍 폐지'),('성덕왕은','722','정전 지급'),('원성왕은','788','독서삼품과'),('장보고는','828','청해진 설치'))],'lines':ln}
json.dump(C,open('cfg_05.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
