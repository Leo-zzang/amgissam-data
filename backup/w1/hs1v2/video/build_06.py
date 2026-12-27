# 06곡 영상 설정. 장면·카드는 06/build_picker.py, 형님이 고른 그림(여러 장)은 06/picks_06.json. 한 장면에 여러 장이면 그 장면 시간 동안 차례로 넘어간다(scene.more). 노래가 나오면 al_06.json.
import json,os,sys,re,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)));V=os.getcwd()
sp=importlib.util.spec_from_file_location('bp','../06/build_picker.py');bp=importlib.util.module_from_spec(sp);sp.loader.exec_module(bp);os.chdir(V)
from PIL import Image,ImageEnhance,ImageOps
from card import lower
A='../06/';S=dict(bp.S);MJ=bp.M;STEP=4.8
PK=json.load(open(A+'picks_06.json'))
# 06 후렴 덧장면(자료 카드만 다름)
for k,o,c in (('09b','09',{}),('10b','10',{}),('13b','13',{}),('20b','20',{}),('20c','20',{}),('08b','08',{}),('15c','15',S['15'][3]),('10c','10',{}),('13c','13',{}),('20d','20',{}),('29b','29',{}),('01b','01',{})): S[k]=(*S[o][:3],c)
PK['02']=PK['02']+PK.pop('03')[:0];PK['04']=['03_0']+PK['04'];S['02']=(*S['02'][:3],{})
PK['09b']=PK['09'];PK['10b']=['11_0','11_1','10r_0'];PK['10']=['10r_0','10_3','11_0'];PK['13b']=PK['13'][1:]+PK['13'][:1];PK['20b']=['20_0','24_3'];PK['20c']=['24_2','20_0'];PK['08b']=PK['08'][1:]+PK['08'][:1];PK['15c']=['11_1','15_1'];PK['10c']=['10_3','11_1'];PK['13c']=['13r_0','13s_1'];PK['20d']=['20_0','27_3'];PK['24']=['24_0','24_3'];PK['28']=['28_0','28_2','29_1'];PK['29b']=['29_2','29_3'];PK['01b']=['01_3','01_0'];PK.pop('11')
L=[('바다 동쪽의 강한 나라, 발해!','01'),('대조영이 동모산에 나라를 세워','02'),('고구려 유민과 말갈이 함께했지','04'),('일본에 보낸 편지엔 고려 국왕','05'),('고구려를 이은 나라라 밝혔지','06'),('유득공은 발해고에 남북국이라 썼네','07'),
('무왕은 인안, 장문휴는 산둥으로','08'),('문왕은 상경 천도, 주자감','10'),('선왕 때는 해동성국','13'),('신라 말은 호족의 시대','20'),
('문왕 연호는 대흥, 당나라와 친하게','12'),('선왕은 넓은 땅을 오경 십오부 육십이주로','14'),('삼성 육부는 발해식으로','15',0),('정당성이 중심, 좌사정과 우사정','15',0),('육부 이름은 충 인 의 지 예 신','15c',1),('거란의 침입에 무너지고 말았네','16'),
('신라는 혜공왕이 피살되고 왕위 다툼','17'),('아버지가 왕이 못 됐다며 김헌창의 난','18'),('무거운 세금에 지친 농민들','19'),('원종과 애노가 일어섰지','19',2),
('무왕은 인안, 장문휴는 산둥으로','09',0),('문왕은 상경 천도, 주자감','10b'),('선왕 때는 해동성국','13b'),('신라 말은 호족의 시대','20b'),
('지방에선 호족이 스스로 성주, 장군이라 하고','20c'),('육두품 최치원의 개혁안은 귀족에게 막혀','21'),('참선으로 깨닫는다, 선종','22'),('땅의 기운을 살핀다, 풍수지리설','23'),
('견훤은 완산주에 후백제를 세워','24'),('경주로 쳐들어가 경애왕을 죽였지','25'),('궁예는 후고구려, 철원으로 옮겨 태봉','26'),('스스로 미륵불이라 하다 쫓겨났네','26'),
('왕건은 구백십팔 년 고려를 세우고','27'),('이듬해 송악에 도읍했지','27'),('공산에서 졌지만 고창에서 이기고','28'),('신라 경순왕은 스스로 나라를 넘겨','30'),('일리천에서 후백제를 이겨','31',3),('구백삼십육 년 후삼국 통일','31',3),
('나라 잃은 발해 유민까지','32'),('따뜻하게 품어 안은 고려','32'),
('무왕은 인안, 장문휴는 산둥으로','08b'),('문왕은 상경 천도, 주자감','10c'),('선왕 때는 해동성국','13c'),('신라 말은 호족의 시대','20d'),
('흩어진 마음을 하나로 모으면','29b'),('새로운 길이 열린다','01b')]
CUT={}
MID={}
INTRO=3.0
T=json.load(open('al_06.json')) if os.path.exists('al_06.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_06l.json')) if os.path.exists('split_06l.json') else {}
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img06',exist_ok=True)
def img(k,n):
    o=f'img06/{n}.jpg'
    if n=='X': n='11_3';o='img06/25c.jpg'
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
        Image.open(A+d['rel']).convert('RGB').save('rel/06_'+b,quality=93)
        x['relic']={'img':'rel/06_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유적' if any(q in d['name'] for q in ('철감선사탑',)) else '실제 유물')}
    if 'table' in d:
        a=d['table'];x['table']={'t':a[0],'l':[re.sub(' → ',': ',q) for q in a[1]],'h':h if h is not None else a[2],'src':a[3]}
    sc.append(x);prev=k
# 여러 장: 장면 시간을 고르게 나눈다. 다시 나오는 장면(후렴)은 앞에서 안 쓴 그림부터 돌려 쓴다. 한 장은 1.3초 이상.
# 노래가 짧아(2:55) 못 넣은 그림을 다시 나오는 줄에 넣는다: (장면, 몇 번째 나옴)→그림 목록
EX={('22',0):['22_0','22_2'],('19',0):['19_1','19_3']};cnt={}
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
    # 전주: 제목(경애왕의 왕비, 썸네일 그림) → 움직이는 대조영(수노 Kling 5초, clip06/02) → 왕건
    e=round(T[0]-.3,2);d1=3.9;d2=8.7;sc[0]['t0']=e if e-d2>1.2 else d2;B={'yr':'','card':None,'gag':'','hl':[]}
    sc[0:0]=[{'t0':0,'k':'00','img':'img06/25_3t.jpg','more':[],**B},{'t0':d1,'k':'0v','img':img('02','02_0'),'more':[],'vf':1,**B}]+([{'t0':d2,'k':'0c','img':img('27','27_2'),'more':[],**B}] if e-d2>1.2 else [])
for x in sc:
    if x.get('vf')==1: x['vf']={'dir':os.path.abspath('clip06/02'),'n':len(os.listdir('clip06/02')),'fps':24} if os.path.isdir('clip06/02') else None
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
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':4},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 06','title':'발해와<br>후삼국 통일','introEnd':min(4.8,T[0]-.6),'scenes':sc,
 'tlx':[{'t0':at(q) if isinstance(q,str) else q,'y':y,'e':e} for q,y,e in (('대조영이','698','발해 건국'),('무왕은','732','장문휴, 산둥 공격'),('신라는 혜공왕','780','혜공왕 피살'),('아버지가','822','김헌창의 난'),('원종과','889','원종·애노의 난'),('견훤은','900','후백제'),('궁예는','901','후고구려'),('왕건은','918','고려 건국'),('공산에서','927','공산 전투'),(round(at('공산에서')+2.6,2),'930','고창 전투'),('신라 경순왕','935','신라 항복'),('일리천','936','후삼국 통일'))],'lines':ln}
json.dump(C,open('cfg_06.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
