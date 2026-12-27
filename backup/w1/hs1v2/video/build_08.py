# 08곡 영상 설정. 장면·카드는 08/build_picker.py, 형님이 고른 그림(여러 장)은 08/picks_08.json. 한 장면에 여러 장이면 그 장면 시간 동안 차례로 넘어간다(scene.more). 노래가 나오면 al_08.json.
import json,os,sys,re,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)));V=os.getcwd()
sp=importlib.util.spec_from_file_location('bp','../08/build_picker.py');bp=importlib.util.module_from_spec(sp);sp.loader.exec_module(bp);os.chdir(V)
from PIL import Image,ImageEnhance,ImageOps
from card import lower
A='../08/';S=dict(bp.S);MJ=bp.M;STEP=4.8
PK=json.load(open(A+'picks_08.json')) if os.path.exists(A+'picks_08.json') else {k:v[2][:2] for k,v in S.items()}
g=lambda *q:[PK[k][i%len(PK[k])] for k,i in q]
T5=S['05'][3];T15=S['15'][3];T28=S['28'][3];T23=S['23'][3];NO={}
S['06']=(*S['06'][:3],T5);S['08']=(*S['08'][:3],T5);S['22']=(*S['22'][:3],T23)
PK['06']=PK['06'][:1]+PK['07'][:1];PK['08']=PK['08'][:1]+PK['10'][:1]
for k,o,c,p in (('c1','05',T5,g(('03',0),('09',0),('11',0))),('c2','13',T15,g(('13',0),('18',0))),('c3','21',NO,g(('21',0),('20',0))),('c4','28',NO,g(('28',0),('29',0))),
 ('d1','05',NO,g(('04',0),('10',0),('09',0))),('d2','13',NO,g(('16',0),('13',1))),('d3','21',NO,g(('21',1),('19',1))),('d4','28',NO,g(('28',1),('29',1))),
 ('e1','05',NO,g(('03',1),('05',1),('09',1))),('e2','13',NO,g(('17',0),('18',1))),('e3','21',NO,g(('20',1),('21',0))),('e4','28',NO,g(('29',0),('28',0))),('o2','37',NO,g(('37',1)))): S[k]=(*S[o][:3],c);PK[k]=p
L=[('송나라와 가까이, 거란은 멀리하자','01'),('화가 난 거란이 고려로 내려왔네','02'),('소손녕 앞에 당당히 앉은 서희','03'),('고구려를 이은 나라가 바로 고려다','04'),('말로 얻은 강동 육주, 싸움 없이 이겼네','05',0),('두 번째 거란에 현종은 나주로','06',1),('세 번째 거란엔 강감찬의 귀주 대첩','08',2),('압록강에서 동해까지 천리장성','12'),
('서희는 강동 육주, 강감찬은 귀주 대첩','c1',0),('윤관은 별무반, 동북 구성','c2',0),('금나라의 군신 관계 받아들이고','c3'),('묘청은 서경으로 옮기자 했네','c4'),
('말 잘 타는 여진이 힘을 키우자','14'),('윤관이 만든 부대 별무반','15',0),('신기군은 말 타고, 신보군은 걷고','16',1),('스님들은 항마군, 다 함께 나섰네','17',2),('여진을 몰아내고 동북 구성 쌓았지만','18'),('지키기 어려워 다시 돌려주었지','19'),('여진이 금을 세워 임금으로 섬기라 해','20'),('이자겸이 받아들여 싸움을 피했네','21'),
('서희는 강동 육주, 강감찬은 귀주 대첩','d1'),('윤관은 별무반, 동북 구성','d2'),('금나라의 군신 관계 받아들이고','d3'),('묘청은 서경으로 옮기자 했네','d4'),
('왕실과 결혼하며 힘을 키운 문벌','22',2),('시험 없이 음서, 땅은 물려줘 공음전','23',1),('대표 집안 경원 이씨, 왕의 장인 이자겸','24'),('인종이 막으려 하자 척준경과 난을 일으켜','25'),('궁궐은 불에 타고 왕의 힘은 흔들려','26'),('척준경이 돌아서서 이자겸이 쫓겨났네','27'),('그때 나온 묘청의 서경 천도 운동','28',0),('풍수지리 내세워 서경이 좋은 땅','28',1),('황제라 부르자, 금나라를 정벌하자','29',1),('개경의 김부식이 군대로 진압했네','30',2),
('김부식이 쓴 책은 삼국사기','31'),('지금 남은 책 중에 가장 오래된 역사책','31'),('최충의 학교부터 사학 십이도','32'),('나라 학교 살리자, 관학 진흥책','32'),
('대각 국사 의천이 연 천태종','33'),('교종을 중심으로 선종을 끌어안고','33'),('공부와 수행을 함께, 교관겸수','33'),('불교 책 모아서 교장을 펴냈네','34'),('큰 바위에 새긴 안동 이천동 석불','35'),('벽란도엔 저 멀리 아라비아 상인','36'),
('서희는 강동 육주, 강감찬은 귀주 대첩','e1'),('윤관은 별무반, 동북 구성','e2'),('금나라의 군신 관계 받아들이고','e3'),('묘청은 서경으로 옮기자 했네','e4'),
('힘보다 먼저 말을 건네면','37'),('닫힌 문도 조용히 열린다','o2')]
CUT={}
MID={}
INTRO=3.0
T=json.load(open('al_08.json')) if os.path.exists('al_08.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_08l.json')) if os.path.exists('split_08l.json') else {}
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img08',exist_ok=True)
def img(k,n):
    o=f'img08/{n}.jpg'
    if n=='X': n='11_3';o='img08/25c.jpg'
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
        Image.open(A+d['rel']).convert('RGB').save('rel/08_'+b,quality=93)
        x['relic']={'img':'rel/08_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유물')}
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
    m=max(1,min(m,int(d/1.3)));Q=[P[(o+j)%len(P)] for j in range(m)];use[k]=o+m
    c=cnt.get(k,0);cnt[k]=c+1
    if (k,c) in EX: Q=EX[k,c];m=len(Q)
    if d/m<1.7: fast.append((k,round(d/m,1)))
    x['img']=img(k,Q[0]);x['more']=[{'img':img(k,q),'t0':round(x['t0']+d*(j+1)/m,2)} for j,q in enumerate(Q[1:])]
# 노래 시작 전 반주가 길면(03은 18초) 멋진 그림을 차례로 보여 준다
if T[0]>8:
    # 전주: 제목(양계 병마사 장군, 썸네일 그림) → 북으로 가는 행렬(수노 Kling 5초, clip08/00)
    B={'yr':'','card':None,'gag':'','hl':[]};d1=4.2;sc[0]['t0']=round(T[0]-.4,2)
    sc[0:0]=[{'t0':0,'k':'00','img':'img08/25r_0t.jpg','more':[],**B},{'t0':d1,'k':'0v','img':img('08','08_0'),'more':[],'vf':1,**B}]
for x in sc:
    if x.get('vf')==1: x['vf']={'dir':os.path.abspath('clip08/00'),'n':len(os.listdir('clip08/00')),'fps':24} if os.path.isdir('clip08/00') else None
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
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':4},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 08','title':'거란·여진과<br>문벌','introEnd':min(4.8,T[0]-.6),'scenes':sc,
 'tlx':[{'t0':at(q),'y':y,'e':e} for q,y,e in (('소손녕','993','서희의 담판'),('두 번째','1010','현종 나주 피란'),('세 번째','1019','귀주 대첩'),('여진을 몰아','1107','동북 9성'),('여진이 금','1115','금나라 건국'),('인종이','1126','이자겸의 난'),('그때 나온','1135','묘청의 난'),('김부식이 쓴','1145','삼국사기'))],'lines':ln}
json.dump(C,open('cfg_08.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
