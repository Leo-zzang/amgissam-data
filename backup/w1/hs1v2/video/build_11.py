# 11곡 영상 설정. 장면·카드는 11/build_picker.py, 형님이 고른 그림(여러 장)은 11/picks_11.json. 한 장면에 여러 장이면 그 장면 시간 동안 차례로 넘어간다(scene.more). 노래가 나오면 al_11.json.
import json,os,sys,re,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)));V=os.getcwd()
sp=importlib.util.spec_from_file_location('bp','../11/build_picker.py');bp=importlib.util.module_from_spec(sp);sp.loader.exec_module(bp);os.chdir(V)
from PIL import Image,ImageEnhance,ImageOps
from card import lower
A='../11/';S=dict(bp.S);MJ=bp.M;STEP=4.8
PK=json.load(open(A+'picks_11k.json')) if os.path.exists(A+'picks_11k.json') else {k:v[2][:2] for k,v in S.items()}
g=lambda *q:[PK[k][i%len(PK[k])] for k,i in q]
NO={};BP=bp
S['08']=(*S['08'][:3],dict(table=('태종이 한 일',BP.T2,1,BP.H)));S['09']=(*S['09'][:3],dict(table=('세종이 한 일',BP.T3,1,BP.H)))
S['10']=(*S['10'][:3],dict(table=('세조가 한 일',BP.T4,2,BP.H)));S['11']=(*S['11'][:3],dict(table=('성종이 한 일',BP.T5,1,BP.H)))
S['02']=(*S['02'][:3],S['01'][3]);S['01']=(*S['01'][:3],NO)   # 첫 줄은 제목 화면이라 태조 어진은 둘째 줄에
S['38']=(*S['38'][:3],dict(table=('일본과의 교린',['1419 대마도 토벌 (이종무)','1426 세 항구를 엶'],0,BP.H)))
B9=('헷갈리는 두 제도',BP.T9)
# 다시 나오는 줄: (장면 이름, 바탕 장면, 카드, 그림들)
for k,o,c,p in (('d1','08',NO,g(('08',1),('13',1))),('d2','09',NO,g(('09',1),('20',1))),('d3','10',NO,g(('10',1),('28',0))),('d4','11',NO,g(('32',1),('33',1))),
 ('b3','43',dict(table=(*B9,0,BP.H)),g(('19',1),('15',0))),('b4','43',dict(table=(*B9,1,BP.H)),g(('07',1))),
 ('e1','08',NO,g(('16',1),('14',1))),('e2','09',NO,g(('21',0),('20',0))),('e3','10',NO,g(('29',0),('10',0))),('e4','11',NO,g(('11',0),('33',0))),
 ('o1','44',NO,g(('13',0))),('o2','44',NO,g(('08',0))),('o3','44',NO,g(('01',0)))): S[k]=(*S[o][:3],c);PK[k]=p
C1,C2,C3,C4='태종은 육조 직계, 호패 차고 사병 없애','세종은 집현전, 훈민정음 만들고','세조는 직전법, 다시 하는 육조 직계','성종은 홍문관, 경국대전 완성'
L=[('고려를 무너뜨린 이성계가 태조 되어','01'),('새 나라의 이름을 조선이라 지었네','02'),('개경을 떠나와서 한양으로 옮기고','03'),('왼쪽에는 종묘를, 오른쪽엔 사직을','04'),('정도전은 경복궁 이름까지 지으며','06'),('재상이 이끄는 나라를 꿈꾸었네','07'),
(C1,'08'),(C2,'09'),(C3,'10'),(C4,'11'),
('이방원은 왕자의 난 두 번이나 일으켜','12'),('형제를 물리치고 왕의 자리 올랐네','13'),('공신들의 사병을 모두 없애 버리고','14'),('육조가 의정부 없이 왕에게 바로 보고','15'),('열여섯 살 넘은 남자 호패 차고 다니고','16'),('억울하면 북을 쳐라, 대궐 앞의 신문고','17'),('논밭을 다시 재는 양전도 했네','18'),
('세종은 의정부 서사제, 재상과 의논하고','19'),('집현전 학자들과 밤새워 연구했네','20'),('백성을 가르치는 바른 소리 훈민정음','21'),('압록강엔 사군, 두만강엔 육진','22'),('땅의 질로 여섯 등급, 풍년 흉년 아홉 등급','24'),('공법으로 세금을 고르게 매겼네','25'),('우리 땅에 맞춘 농사 농사직설','26'),('그림으로 배우는 효도 삼강행실도','27'),
(C1,'d1'),(C2,'d2'),(C3,'d3'),(C4,'d4'),
('어린 조카 단종을 몰아낸 세조','28'),('말 많은 집현전과 경연을 없앴네','29'),('나눠 줄 땅이 모자라 직전법을 만들어','30'),('지금 일하는 관리만 땅을 받게 했네','31'),('성종은 홍문관 열고 경연도 다시 열어','32'),('세조가 시작한 경국대전 완성했네','33'),('나라가 대신 걷어 관리에게 나눠 주는','34'),('관수 관급제로 횡포를 막았네','35'),
('명나라엔 사신을 보내는 사대 외교','36'),('여진과 일본에는 달래고 혼내는 교린','37'),('이종무가 대마도를 토벌하고 난 뒤에','38'),('부산포, 제포, 염포, 세 항구 열었네','39'),('태종 때 그린 세계 지도, 혼일강리역대국도지도','40'),('왕도 함부로 못 본 조선왕조실록','41'),
('왕의 힘을 키우면 육조 직계제','42'),('신하와 나누면 의정부 서사제','43'),('태종과 세조는 직계, 세종은 서사','b3'),('헷갈리면 이것만 한 번 더 불러','b4'),
(C1,'e1'),(C2,'e2'),(C3,'e3'),(C4,'e4'),
('높은 자리에 설수록','o1'),('낮은 목소리를 먼저 들어라','44'),('높은 자리에 설수록','o2'),('낮은 목소리를 먼저 들어라','o3')]
CUT={}
MID={3:'오른쪽엔',20:'두만강엔'}
NEXT={3:('05',None),20:('23',None)} # 한 줄 안에서 장면이 바뀌는 곳
INTRO=3.0
T=json.load(open('al_11.json')) if os.path.exists('al_11.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_11l.json')) if os.path.exists('split_11l.json') else {}
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img11',exist_ok=True)
def img(k,n):
    o=f'img11/{n}.jpg'
    if not os.path.exists(o) or '--img' in sys.argv:
        im=Image.open(MJ+n+'.png').convert('RGB')
        if S[k][3].get('flip') and n==S[k][2][0]: im=ImageOps.mirror(im)
        im=ImageOps.fit(im,(1920,1080),Image.LANCZOS)
        ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.15)).enhance(1.1).save(o,quality=93)
    return o
ev=[(t,l[1],l[2] if len(l)>2 else None) for t,l in zip(T,L)]
for i,(k,h) in NEXT.items():
    if str(i) in SP: ev.append((SP[str(i)]+(.2 if i==20 else 0),k,h))  # 삼국유사 장면이 너무 짧지 않게
ev.sort(key=lambda q:q[0])
sc=[];prev=None
for t,k,h in ev:
    if k==prev:
        if h is not None: sc[-1]['hl'].append([round(t,2),h])
        continue
    d=S[k][3];x={'t0':0 if not sc else round(t-.3,2),'k':k,'yr':'','card':None,'gag':'','hl':[]}
    if 'rel' in d:
        b=os.path.basename(d['rel']);w,hh=Image.open(A+d['rel']).size;z=min(d.get('w',430)/w,d.get('h',400)/hh)
        Image.open(A+d['rel']).convert('RGB').save('rel/11_'+b,quality=93)
        x['relic']={'img':'rel/11_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유물')}
    if 'table' in d:
        a=d['table'];x['table']={'t':a[0],'l':[re.sub(' → ',': ',q) for q in a[1]],'h':h if h is not None else a[2],'src':a[3]}
    sc.append(x);prev=k
# 여러 장: 장면 시간을 고르게 나눈다. 다시 나오는 장면(후렴)은 앞에서 안 쓴 그림부터 돌려 쓴다. 한 장은 1.3초 이상.
# 노래가 짧아(2:55) 못 넣은 그림을 다시 나오는 줄에 넣는다: (장면, 몇 번째 나옴)→그림 목록
EX={};cnt={}
use={};fast=[]
for i,x in enumerate(sc):
    k=x['k'];P=PK[k];e=(sc[i+1]['t0'] if i+1<len(sc) else END);d=e-x['t0'];o=use.get(k,0)
    m=len(P) if k not in use else max(1,min(len(P),int(d/2.2)))
    m=max(1,min(m,int(d/(1.05 if k=='06' else 1.19))));Q=[P[(o+j)%len(P)] for j in range(m)];use[k]=o+m
    c=cnt.get(k,0);cnt[k]=c+1
    if (k,c) in EX: Q=EX[k,c];m=len(Q)
    if d/m<1.7: fast.append((k,round(d/m,1)))
    x['img']=img(k,Q[0]);x['more']=[{'img':img(k,q),'t0':round(x['t0']+d*(j+1)/m,2)} for j,q in enumerate(Q[1:])]
# 노래가 바로 시작해서 첫 줄(태조) 위에 제목을 얹는다. 얼굴이 제목 오른쪽에 오게 잘라 쓴다.
if not os.path.exists('img11/title.jpg'):
    im=Image.open(MJ+'01_2.png').convert('RGB');w,h=im.size;im=im.crop((0,0,int(w*.76),int(h*.76))).resize((1920,1080),Image.LANCZOS)
    ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.15)).enhance(1.1).save('img11/title.jpg',quality=93)
sc[0]['img']='img11/title.jpg'
# 움직이는 장면: 왕자의 난(clip11/12)
for x in sc:
    if x['k']=='12': x['vf']=1;x['more']=[]
for x in sc:
    if x.get('vf')==1: x['vf']={'dir':os.path.abspath('clip11/12'),'n':len(os.listdir('clip11/12')),'fps':24} if os.path.isdir('clip11/12') else None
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
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':4,'up':46},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 11','title':'조선 건국과<br>왕들의 업적','introEnd':0,'scenes':sc,
 'tlx':[{'t0':at(q),'y':y,'e':e} for q,y,e in (('새 나라의','1392','조선 건국'),('개경을','1394','한양 천도'),('이방원은','1398','왕자의 난'),('열여섯','1413','호패법'),('바른 소리','1443','훈민정음 창제'),('어린 조카','1453','계유정난'),('나눠 줄','1466','직전법'),('세조가 시작한','1485','경국대전'))],'lines':ln}
json.dump(C,open('cfg_11.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
