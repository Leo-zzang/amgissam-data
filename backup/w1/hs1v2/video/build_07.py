# 07곡 영상 설정. 장면·카드는 07/build_picker.py, 형님이 고른 그림(여러 장)은 07/picks_07.json. 한 장면에 여러 장이면 그 장면 시간 동안 차례로 넘어간다(scene.more). 노래가 나오면 al_07.json.
import json,os,sys,re,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)));V=os.getcwd()
sp=importlib.util.spec_from_file_location('bp','../07/build_picker.py');bp=importlib.util.module_from_spec(sp);sp.loader.exec_module(bp);os.chdir(V)
from PIL import Image,ImageEnhance,ImageOps
from card import lower
A='../07/';S=dict(bp.S);MJ=bp.M;STEP=4.8
PK=json.load(open(A+'picks_07.json'))
# 다시 그린 그림(12-27 형님 결과)과 후렴 덧장면
PK.update({'28':['28_0','28_1'],'12':['12_1','13r_2'],'01':['01r_0','01r_2'],'02':['02r_0','02r_1'],'03':['03r_0','04r_0'],'08':['08_0','06_2'],'09':['09_2','09_1'],'13':['13r_0','13r_1'],'17':['17r_2','17r_0'],'18':['18r_1','18r_3'],'25':['25r_0','25r_1'],'30':['30r_1','30r_2'],'33':['33r_0','33r_3'],'07':['07_3','07_2']})
T5=S['05'][3];T13=S['13'][3];NO={}
S['20']=(*S['20'][:3],S['19'][3]);S['21']=(*S['21'][:3],S['19'][3]);S['23']=(*S['23'][:3],S['22'][3]);S['25']=(*S['25'][:3],S['26'][3]);S['27']=(*S['27'][:3],S['26'][3])
for k,o,c,p in (('c1','05',T5,['05r_3','07_3','09_2']),('c2','13',T13,['11_1','13r_3']),('c3','16',NO,['16_0','17r_2']),('c4','06',NO,['06_2','06_3']),
 ('d1','05',NO,['01r_1','07_2','09_2']),('d2','11',NO,['11_2','13r_0']),('d3','16',NO,['16_2','17r_0']),('d4','08',NO,['08_3','06_0']),
 ('e1','05',NO,['01r_3','05r_3','09_1']),('e2','10',NO,['10_2','12_2']),('e3','16',NO,['16_0','17r_3']),('e4','04',NO,['04r_3','06_3']),('o2','02',NO,['02r_1'])): S[k]=(*S[o][:3],c);PK[k]=p
L=[('흩어진 호족을 어떻게 묶을까?','01'),('태조는 세금부터 십분의 일로 줄이고','02'),('공신에겐 역분전, 발해 유민도 품었네','03'),('호족은 그 고장의 사심관으로','05',0),('아들은 개경에 머물게, 기인 제도','07'),('북쪽으로 나아가자, 서경을 소중히','08'),('후손들아 잊지 마라, 훈요 십조','09'),
('태조는 사심관, 기인, 훈요 십조','c1',0),('광종은 노비안검법, 과거제','c2',0),('성종은 시무 이십팔 조, 십이목','c3'),('고려의 기틀이 단단해졌네','c4'),
('힘센 호족 앞에 광종이 나섰다','10'),('억울한 노비를 양인으로, 노비안검법','11'),('쌍기의 말을 듣고 과거제를 시작해','12'),('관리들 옷 색깔도 정했네, 공복','14'),('광덕, 준풍, 우리만의 연호','15'),('성종은 최승로의 시무 이십팔 조를 받아','16'),('십이목에 처음으로 지방관을 보내고','17'),('유학을 가르치는 국자감을 세웠지','18'),
('태조는 사심관, 기인, 훈요 십조','d1'),('광종은 노비안검법, 과거제','d2'),('성종은 시무 이십팔 조, 십이목','d3'),('고려의 기틀이 단단해졌네','d4'),
('나랏일 총괄은 중서문하성','19',0),('정책을 실행하는 상서성 육부','19',1),('왕의 명령과 군사 기밀은 중추원','20',2),('돈과 곡식 계산은 삼사','21',3),('재신과 추밀이 한자리에 모여','22',2),('나라 지키는 회의는 도병마사','22',0),('법과 제도 정하는 식목도감','23',1),('어사대와 낭사를 합쳐서 대간','24',0),('왕의 잘못을 따지는 간쟁','24',1),('틀린 명령은 돌려보내는 봉박','24',2),
('일반 행정 오도엔 안찰사','26',0),('국경 지대 양계엔 병마사','25',1),('지방관이 있으면 주현, 없으면 속현','27',2),('향, 부곡, 소 사람들은 세금이 더 무겁고','28'),('마음대로 이사도 못 갔지','28'),
('본관을 정해 주고, 향나무 묻던 향도','29'),('고려의 백정은 일반 농민','30'),('향리도 과거 보면 관리가 되고','31'),('중앙군은 이군 육위','32'),('높은 집 자손은 시험 없이 음서','33'),('과거는 제술과, 명경과, 잡과','34'),
('태조는 사심관, 기인, 훈요 십조','e1'),('광종은 노비안검법, 과거제','e2'),('성종은 시무 이십팔 조, 십이목','e3'),('고려의 기틀이 단단해졌네','e4'),
('따끔한 말에 귀를 열면','35'),('어제보다 나은 내일이 온다','o2')]
CUT={}
MID={}
INTRO=3.0
T=json.load(open('al_07.json')) if os.path.exists('al_07.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_07l.json')) if os.path.exists('split_07l.json') else {}
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img07',exist_ok=True)
def img(k,n):
    o=f'img07/{n}.jpg'
    if n=='X': n='11_3';o='img07/25c.jpg'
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
        Image.open(A+d['rel']).convert('RGB').save('rel/07_'+b,quality=93)
        x['relic']={'img':'rel/07_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유물')}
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
    # 전주: 제목(양계 병마사 장군, 썸네일 그림) → 북으로 가는 행렬(수노 Kling 5초, clip07/08)
    B={'yr':'','card':None,'gag':'','hl':[]};d1=4.2;sc[0]['t0']=round(T[0]-.4,2)
    sc[0:0]=[{'t0':0,'k':'00','img':'img07/25r_0t.jpg','more':[],**B},{'t0':d1,'k':'0v','img':img('08','08_0'),'more':[],'vf':1,**B}]
for x in sc:
    if x.get('vf')==1: x['vf']={'dir':os.path.abspath('clip07/08'),'n':len(os.listdir('clip07/08')),'fps':24} if os.path.isdir('clip07/08') else None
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
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':4},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 07','title':'고려의 왕과<br>통치 제도','introEnd':min(4.8,T[0]-.6),'scenes':sc,
 'tlx':[{'t0':at(q) if isinstance(q,str) else q,'y':y,'e':e} for q,y,e in (('공신에겐','940','역분전'),('후손들아','943','훈요 십조'),('억울한','956','노비안검법'),('쌍기의','958','과거제 시행'),('관리들','960','공복 제정'),('성종은 최승로','982','시무 28조'),('십이목에','983','12목 설치'),('유학을','992','국자감'))],'lines':ln}
json.dump(C,open('cfg_07.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
