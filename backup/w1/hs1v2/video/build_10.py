# 10곡 영상 설정. 장면·카드는 08/build_picker.py, 형님이 고른 그림(여러 장)은 08/picks_10.json. 한 장면에 여러 장이면 그 장면 시간 동안 차례로 넘어간다(scene.more). 노래가 나오면 al_10.json.
import json,os,sys,re,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)));V=os.getcwd()
sp=importlib.util.spec_from_file_location('bp','../10/build_picker.py');bp=importlib.util.module_from_spec(sp);sp.loader.exec_module(bp);os.chdir(V)
from PIL import Image,ImageEnhance,ImageOps
from card import lower
A='../10/';S=dict(bp.S);MJ=bp.M;STEP=4.8
PK=json.load(open(A+'picks_10.json')) if os.path.exists(A+'picks_10.json') else {k:v[2][:2] for k,v in S.items()}
g=lambda *q:[PK[k][i%len(PK[k])] for k,i in q]
NO={};T2=S['12'][3]['table'];T4=S['29'][3]
S['08']=(*S['08'][:3],dict(table=(T2[0],T2[1],0,T2[3])))
# 다시 나오는 줄: (장면 이름, 바탕 장면, 카드, 그림들)
for k,o,c,p in (('n1','12',dict(table=(T2[0],T2[1],2,T2[3])),g(('21',0))),
 ('d1','07',T4,g(('29',0),('26',0))),('d2','08',NO,g(('12',1),('11',0))),('d3','09',NO,g(('19',0),('09',1))),('d4','10',NO,g(('10',1),('40',1))),
 ('e1','07',NO,g(('25',0),('29',1))),('e2','08',NO,g(('08',0),('17',0))),('e3','09',NO,g(('18',1),('20',0))),('e4','10',NO,g(('40',0),('10',0))),('o1','43',NO,g(('23',1),('23',2)))): S[k]=(*S[o][:3],c);PK[k]=p
L=[('고려 땅에 들어온 원나라의 간섭','01'),('고려를 끌고 간 두 번의 일본 원정','02'),('태풍에 배 뒤집혀 모두 실패했지만','03'),('정동행성 남아서 나랏일에 간섭했네','04'),('화주에 쌍성총관부, 서경에 동녕부','05',0),('제주엔 탐라총관부, 땅을 빼앗겼네','06',2),
('공민왕은 전민변정도감, 쌍성총관부 되찾고','07'),('폐하는 전하로, 태자는 세자로','08',0),('원나라 편 권문세족 큰 농장을 차지하고','09'),('이성계는 위화도 회군','10'),
('고려 왕은 원나라 공주와 결혼해','11'),('사위 나라 되면서 이름들도 낮아져','08',0),('중서문하성은 합쳐서 첨의부','12',1),('왕의 이름 앞에는 충성 충 자 붙었네','n1',2),('공녀로 끌려간 딸, 응방엔 사냥매','13'),('변발과 족두리는 몽골풍','15'),('고려 옷과 음식은 원으로 건너간 고려양','16'),
('몽골어 통역하던 조인규도 출세해','17'),('권문세족은 도평의사사를 차지했네','18'),('산과 강이 경계인 넓은 농장 만들고','19'),('힘없는 백성을 노비로 삼았지','20'),('충목왕도 바꾸려다 원나라에 막혔네','21'),('일연 스님 삼국유사, 이승휴의 제왕운기','22'),('단군부터 우리 역사 자랑스럽게 적었네','23'),('안향이 들여온 새 학문 성리학','24'),
('공민왕은 전민변정도감, 쌍성총관부 되찾고','d1',2),('폐하는 전하로, 태자는 세자로','d2'),('원나라 편 권문세족 큰 농장을 차지하고','d3'),('이성계는 위화도 회군','d4'),
('공민왕이 변발 풀고 기철을 몰아내','25'),('정동행성 이문소도 문을 닫게 했네','27',0),('정방을 없애고 신돈을 앞세워','28',1),('빼앗긴 땅과 노비를 제자리로 돌렸네','29',2),('성균관을 고쳐서 인재를 길러 내니','30'),('과거로 나온 신진 사대부가 자랐네','31',1),
('홍건적이 내려와 왕은 안동으로','32'),('왜구는 최영과 이성계가 막아 냈네','33'),('최무선의 화포가 진포에서 불을 뿜고','34'),('문익점의 목화씨로 따뜻한 무명옷','35'),('아들딸 고루고루 재산을 나눠 받고','36',0),('재혼도 자유롭던 고려의 여성','37',2),
('명나라가 철령 북쪽 땅을 달라 하니','38'),('최영은 요동 가자, 이성계는 안 된다','39'),('압록강 위화도에서 말 머리를 돌렸네','40',2),('정몽주는 고려를, 정도전은 새 나라를','41'),('과전법으로 땅을 고쳐 새 시대를 열었네','42'),
('공민왕은 전민변정도감, 쌍성총관부 되찾고','e1'),('폐하는 전하로, 태자는 세자로','e2'),('원나라 편 권문세족 큰 농장을 차지하고','e3'),('이성계는 위화도 회군','e4'),
('빼앗겨도 이름을 잊지 않으면','o1'),('언젠가 다시 내 자리로 돌아온다','43')]
CUT={}
MID={14:'응방엔',22:'이승휴의',29:'기철을',4:'서경에'}
NEXT={14:('14',None),22:('23',None),29:('26',0),4:('05',1)} # 한 줄 안에서 장면이 바뀌는 곳: 줄 번호→(장면, 카드 줄)
INTRO=3.0
T=json.load(open('al_10.json')) if os.path.exists('al_10.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_10l.json')) if os.path.exists('split_10l.json') else {}
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img10',exist_ok=True)
def img(k,n):
    o=f'img10/{n}.jpg'
    if not os.path.exists(o) or '--img' in sys.argv:
        im=Image.open(MJ+n+'.png').convert('RGB')
        if S[k][3].get('flip') and n==S[k][2][0]: im=ImageOps.mirror(im)
        im=ImageOps.fit(im,(1920,1080),Image.LANCZOS)
        ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.15)).enhance(1.1).save(o,quality=93)
    return o
ev=[(t,l[1],l[2] if len(l)>2 else None) for t,l in zip(T,L)]
for i,(k,h) in NEXT.items():
    if str(i) in SP: ev.append((SP[str(i)]+(.45 if i==22 else 0),k,h))  # 삼국유사 장면이 너무 짧지 않게
ev.sort(key=lambda q:q[0])
sc=[];prev=None
for t,k,h in ev:
    if k==prev:
        if h is not None: sc[-1]['hl'].append([round(t,2),h])
        continue
    d=S[k][3];x={'t0':0 if not sc else round(t-.3,2),'k':k,'yr':'','card':None,'gag':'','hl':[]}
    if 'rel' in d:
        b=os.path.basename(d['rel']);w,hh=Image.open(A+d['rel']).size;z=min(d.get('w',430)/w,d.get('h',400)/hh)
        Image.open(A+d['rel']).convert('RGB').save('rel/10_'+b,quality=93)
        x['relic']={'img':'rel/10_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유물')}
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
# 노래 시작 전 6초: 제목(공민왕, 썸네일 그림) → 위화도
B={'yr':'','card':None,'gag':'','hl':[]};sc[0]['t0']=round(T[0]-.3,2)
sc[0:0]=[{'t0':0,'k':'00','img':img('07','07n_0'),'more':[],**B},{'t0':4.4,'k':'0v','img':img('40','40_2'),'more':[],**B}]
# 움직이는 장면: 위화도에서 말 머리를 돌리는 줄(clip10/00)
for x in sc:
    if x['k']=='40': x['vf']=1;x['more']=[]
for x in sc:
    if x.get('vf')==1: x['vf']={'dir':os.path.abspath('clip10/00'),'n':len(os.listdir('clip10/00')),'fps':24} if os.path.isdir('clip10/00') else None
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
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':4},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 10','title':'원 간섭기와<br>고려의 멸망','introEnd':min(4.8,T[0]-.6),'scenes':sc,
 'tlx':[{'t0':at(q),'y':y,'e':e} for q,y,e in (('두 번의 일본','1274','첫 일본 원정'),('태풍에','1281','둘째 원정 실패'),('이승휴의','1287','제왕운기'),('공민왕이 변발','1356','공민왕의 개혁'),('정방을','1366','전민변정도감'),('성균관을','1367','성균관을 고침'),('최무선의','1380','진포 대첩'),('압록강','1388','위화도 회군'),('과전법으로','1391','과전법'))],'lines':ln}
json.dump(C,open('cfg_10.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
