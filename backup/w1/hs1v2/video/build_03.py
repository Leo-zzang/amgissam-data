# 03곡 영상 설정. 장면·카드는 03/build_picker.py, 형님이 고른 그림(여러 장)은 03/picks_03.json. 한 장면에 여러 장이면 그 장면 시간 동안 차례로 넘어간다(scene.more). 노래가 나오면 al_03.json.
import json,os,sys,re,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)));V=os.getcwd()
sp=importlib.util.spec_from_file_location('bp','../03/build_picker.py');bp=importlib.util.module_from_spec(sp);sp.loader.exec_module(bp);os.chdir(V)
from PIL import Image,ImageEnhance,ImageOps
from card import lower
A='../03/';S=dict(bp.S);MJ=bp.M;STEP=4.8
PK=json.load(open(A+'picks_03.json'))
# 같은 그림을 쓰는 덧장면(자료 카드만 다름)
R='relics/'
for k,o in (('24b','24'),('25b','25'),('25c','25')): S[k]=(*S[o][:3],{})
S['24b']=(*S['24'][:3],dict(table=('지방 행정',['고구려 → 5부','백제 → 5방','신라 → 5주'],-1,'지방관이 군대도 지휘')))
S['25b']=(*S['25'][:3],dict(rel=R+'25_tile.jpg',name='산수무늬 벽돌',cap='부여 외리 · 사진 Neil Noland · CC BY-SA 2.0',w=430,h=420))
S['25c']=(*S['25'][:3],dict(rel=R+'x_janggun.jpg',name='장군총 (돌무지무덤)',cap='사진 Prcshaw · CC BY-SA 4.0',w=440,h=400))
PK['24b']=PK['24'][1:]+PK['24'][:1];PK['25b']=PK['25'][1:];PK['25c']=['X']
L=[('나라의 힘을 왕에게로! 고구려 백제 출발!','01'),('왕위는 아들에게, 율령을 반포하고','01',0),('관등을 정하고 불교를 받아들여','01',1),('이게 바로 중앙 집권 국가','01',2),
('태조왕은 옥저를 정복하고','02'),('고국천왕 진대법, 봄에 빌려주고 가을에 갚아','03'),('미천왕은 낙랑군을 몰아냈지','04'),('고국원왕은 평양성에서 전사','05'),('소수림왕이 나라를 다시 세워','06'),('불교와 태학, 율령 반포','07'),
('장수왕은 평양 천도, 한성 함락','11'),('무령왕은 이십이 담로','21'),('성왕은 사비 천도, 남부여','22',0),('한강을 잡는 나라가 전성기','12'),
('광개토 대왕 연호는 영락','08'),('신라를 도와 왜를 물리쳤지','09'),('경주에서 나온 호우명 그릇','10'),('그날의 이야기를 전해 주네','10'),('장수왕은 평양으로 도읍 옮겨','11',0),('백제의 수도 한성을 차지하고','12'),('충주 고구려비를 세웠지','13'),
('온조가 한강에 세운 나라 백제','14'),('고이왕은 육좌평, 관등과 공복','15'),('근초고왕은 마한을 정복하고','16',0),('평양성까지 밀고 올라가','16',1),('왜에 보낸 칠지도','17'),('침류왕은 불교를 받아들여','18'),
('장수왕은 평양 천도, 한성 함락','11'),('무령왕은 이십이 담로','21'),('성왕은 사비 천도, 남부여','22',0),('한강을 잡는 나라가 전성기','12'),
('장수왕이 내려오자 나제 동맹, 신라와 백제가 손을 잡았지','19'),('한성을 빼앗기고 웅진 천도, 지금의 공주로 옮겨 갔지','20'),('무령왕은 담로에 왕족을 보내고, 중국 남조와 교류했지','21'),('성왕은 신라에게 한강을 뺏기고, 관산성에서 전사했지','23'),
('나라 큰일은 귀족 회의','24'),('고구려 제가, 백제 정사암, 신라 화백','24',0),('고구려 오부, 백제 오방, 신라 오주','24b'),('지방관이 군대까지 지휘했지','24b'),
('신선이 사는 산, 금동 대향로','25'),('산수무늬 벽돌은 도교의 멋','25b'),('돌무지무덤에서 굴식 돌방무덤','25c'),('삼국 문화 건너가 아스카를 꽃피워','26'),
('장수왕은 평양 천도, 한성 함락','11'),('무령왕은 이십이 담로','21'),('성왕은 사비 천도, 남부여','22',0),('한강을 잡는 나라가 전성기','12'),
('무너져도 다시 일어난 나라처럼','08'),('오늘 틀린 문제가 내일은 내 실력','07')]
CUT={0:'왕에게로!',5:'진대법,',31:'나제 동맹,',32:'웅진 천도,',33:'보내고,',34:'뺏기고,',36:'정사암,'}
MID={}
INTRO=3.0
T=json.load(open('al_03.json')) if os.path.exists('al_03.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_03l.json')) if os.path.exists('split_03l.json') else {}
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img03',exist_ok=True)
def img(k,n):
    o=f'img03/{n}.jpg'
    if n=='X': n='11_3';o='img03/25c.jpg'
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
        Image.open(A+d['rel']).convert('RGB').save('rel/03_'+b,quality=93)
        x['relic']={'img':'rel/03_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유물')}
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
    # 말 그림(제목) → 움직이는 광개토 대왕(수노 Kling 5초, clip03/08_src.mp4) → 그림 3장
    e=round(T[0]-.3,2);d1=3.9;d2=8.7;P=['16_1','09_0','12_0'];d=(e-d2)/len(P);sc[0]['t0']=e;B={'yr':'','card':None,'gag':'','hl':[]}
    sc[0]['more']=[{**m,'t0':round(e+(sc[1]['t0']-e)*(j+1)/(len(sc[0]['more'])+1),2)} for j,m in enumerate(sc[0]['more'])]
    sc[0:0]=[{'t0':0,'k':'00','img':'thumbL/hs1_03.jpg','more':[],**B},{'t0':d1,'k':'0v','img':img('08','08k_2'),'more':[],'vf':1,**B},
     {'t0':d2,'k':'0c','img':img('16',P[0]),'more':[{'img':img(q[:2],q),'t0':round(d2+d*(j+1),2)} for j,q in enumerate(P[1:])],**B}]
for x in sc:
    if x['img'].endswith('08k_2.jpg') and not x['more']: x['vf']={'dir':os.path.abspath('clip03/08'),'n':121,'fps':24}
print('못 넣은 그림',[q for k,P in PK.items() if len(k)==2 for q in P[use.get(k,0):]],'빠른 장면',fast)
at=lambda s:next(round(t-.1,2) for t,l in zip(T,L) if s in l[0])
ln=[]
for i,(t,l) in enumerate(zip(T,L)):
    e=round((T[i+1] if i+1<len(T) else min(END,t+7))-.15,2);c=CUT.get(i)
    if c:
        j=l[0].index(c)+len(c);m=SP.get(str(i)) or round(t+(e-t)*j/len(l[0]),2)
        ln+=[{'t0':round(t,2),'t1':round(m-.05,2),'text':l[0][:j].rstrip(', ')},{'t0':m,'t1':e,'text':l[0][j:].strip()}]
    else: ln.append({'t0':round(t,2),'t1':e,'text':l[0]})
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':4},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 03','title':'고구려와<br>백제','introEnd':min(4.8,T[0]-.6),'scenes':sc,
 'tlx':[{'t0':at(s),'y':y,'e':e} for s,y,e in (('소수림왕이','372','불교 수용'),('광개토','400','신라에 구원군'),('장수왕은 평양으로','427','평양 천도'),('백제의 수도','475','한성 함락'),('성왕은 신라에게','554','관산성 전투'))],'lines':ln}
json.dump(C,open('cfg_03.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
