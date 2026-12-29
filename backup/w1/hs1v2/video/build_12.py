# 12곡 영상 설정. 장면·카드는 12/build_picker.py, 형님이 고른 그림(여러 장)은 11/picks_12v.json. 한 장면에 여러 장이면 그 장면 시간 동안 차례로 넘어간다(scene.more). 노래가 나오면 al_12.json.
import json,os,sys,re,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)));V=os.getcwd()
sp=importlib.util.spec_from_file_location('bp','../12/build_picker.py');bp=importlib.util.module_from_spec(sp);sp.loader.exec_module(bp);os.chdir(V)
from PIL import Image,ImageEnhance,ImageOps
from card import lower
A='../12/';S=dict(bp.S);MJ=bp.M;STEP=4.8
PK=json.load(open(A+'picks_12v.json')) if os.path.exists(A+'picks_12v.json') else {k:v[2][:2] for k,v in S.items()}
g=lambda *q:[PK[k][i%len(PK[k])] for k,i in q]
NO={};BP=bp
T0=['이조: 관리 뽑기','호조: 세금','예조: 외교, 과거','병조: 군사','형조: 벌','공조: 건물, 다리']
# 다시 나오는 줄: (장면 이름, 바탕 장면, 카드, 그림들)
for k,o,c,p in (('six','02',dict(table=('육조 순서대로',T0,-1,BP.H)),g(('03',1),('04',1),('06',1),('08',1))),
 ('d1','10',NO,g(('01',1),('10',1))),('d2','11',NO,g(('11',1),('14',1))),('d2x','12',NO,g(('12',0),('15',0))),('d3','13',NO,g(('13',1),('18',1))),('d4','09',NO,g(('09',1),('17',1))),
 ('b4','40',dict(table=('관리를 뽑는 길',['고려: 음서 중심','조선: 과거 중심'],-1,BP.H)),g(('40',0),('35',1),('36',1))),
 ('e1','10',NO,g(('01',0),('02',0))),('e2','11',NO,g(('14',0),('11',0))),('e2x','12',NO,g(('15',0),('12',0))),('e3','13',NO,g(('48',1),('16',0))),('e4','09',NO,g(('19',1),('09',0))),
 ('o1','50',NO,g(('19',0),('50',1)))): S[k]=(*S[o][:3],c);PK[k]=p
C1,C2,C3,C4='의정부는 의논하고, 육조는 일을 하고','승정원은 왕의 비서, 의금부는 큰 죄인','사헌부, 사간원, 홍문관은 삼사','임금님께 할 말은 꼭 하는 조선'
L=[('의정부 세 정승이 둘러앉아 정하면','01'),('여섯 조가 나누어 나랏일을 했네','02'),('이조는 관리 뽑고, 호조는 세금 걷고','03'),('예조는 외교와 과거, 병조는 나라 지켜','05'),('형조는 벌을 주고, 공조는 집과 다리','07'),('이, 호, 예, 병, 형, 공, 순서대로 외워','six'),
(C1,'10'),(C2,'11'),(C3,'13'),(C4,'09'),
('왕의 말씀 전하는 비서실 승정원','14'),('나라 뒤흔든 큰 죄는 의금부가 잡네','15'),('사헌부는 관리 잘못 눈을 뜨고 살피고','16'),('사간원은 임금께 안 됩니다 말하고','17'),('홍문관은 책을 펴고 임금께 답을 주니','18'),('세 곳 합친 삼사가 권력 독점 막았네','19'),('한성부는 서울 살림, 춘추관은 역사책','20'),('성균관은 으뜸 학교, 고을마다 향교','22'),
('전국을 여덟 도로, 도마다 관찰사','24'),('모든 군현 빠짐없이 수령을 보냈네','25'),('고향에는 못 보내는 상피제를 지키고','26'),('수령은 세금, 재판, 군사까지 맡았네','27'),('향리는 수령 밑에서 대를 이어 일하고','28'),('고려 때 부리던 힘은 이제 사라졌네','29'),('유향소는 시골 양반, 수령 돕고 살피고','30'),('향약은 마을 약속, 서원은 선비 학교','31'),
(C1,'d1'),(C2,'d2'),(C3,'d3'),(C4,'d4'),
('소과에 붙으면 생원과 진사 되고','33'),('성균관에 들어가 대과를 준비했네','34'),('대과는 삼 년마다 서른세 명 뽑고','35'),('무과는 장수를, 잡과는 기술관을','37'),('의원도 통역관도 잡과로 뽑았네','39'),('음서는 줄어들어 높은 벼슬 어렵고','40'),('추천받는 천거로도 벼슬길이 열렸네','41'),('서얼은 문과 시험 볼 수가 없었네','42'),
('산봉우리 봉수는 낮엔 연기, 밤엔 불','43'),('평소에는 한 개, 싸움 나면 다섯 개','44'),('법으로는 양인, 천민 둘로 나눴지만','45'),('실제로는 양반, 중인, 상민, 천민 네 신분','46'),('뒷날에는 맏아들이 제사 재산 이어받네','47'),
('고려 삼사 돈 계산, 조선 삼사 바른말','48'),('고려는 수령 없는 고을이 더 많았고','49',0),('조선은 모든 고을 수령이 다 있네','49',1),('고려는 음서가, 조선은 과거가 중심','b4'),
(C1,'e1'),(C2,'e2'),(C3,'e3'),(C4,'e4'),
('혼자서 다 하려 하지 말고','o1'),('함께 의논하면 길이 보인다','50')]
CUT={}
MID={2:'호조는',3:'병조는',4:'공조는',7:'의금부는',16:'춘추관은',17:'고을마다',25:'서원은',27:'의금부는',32:'서른세',33:'잡과는',48:'의금부는'}
NEXT={2:('04',None),3:('06',None),4:('08',None),7:('12',None),16:('21',None),17:('23',None),25:('32',None),27:('d2x',None),32:('36',None),33:('38',None),48:('e2x',None)} # 한 줄 안에서 장면이 바뀌는 곳
INTRO=3.0
T=json.load(open('al_12.json')) if os.path.exists('al_12.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_12l.json')) if os.path.exists('split_12l.json') else {}
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img12',exist_ok=True)
def nobar(im):  # 위아래 검은 띠 자르기
    g=im.convert('L');a,b=0,im.height;dark=lambda y:g.crop((0,y,im.width,y+1)).getextrema()[1]<16
    while a<200 and dark(a): a+=1
    while b>im.height-200 and dark(b-1): b-=1
    return im.crop((0,a+(2 if a else 0),im.width,b-(2 if b<im.height else 0)))
def img(k,n):
    o=f'img12/{n}.jpg'
    if not os.path.exists(o) or '--img' in sys.argv:
        im=nobar(Image.open(MJ+n+'.png').convert('RGB'))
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
        Image.open(A+d['rel']).convert('RGB').save('rel/12_'+b,quality=93)
        x['relic']={'img':'rel/12_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유물')}
    if 'table' in d:
        a=d['table'];x['table']={'t':a[0],'l':[re.sub(' → ',': ',q) for q in a[1]],'h':h if h is not None else a[2],'src':a[3]}
    sc.append(x);prev=k
# 여러 장: 장면 시간을 고르게 나눈다. 다시 나오는 장면(후렴)은 앞에서 안 쓴 그림부터 돌려 쓴다. 한 장은 1.3초 이상.
# 노래가 짧아(2:55) 못 넣은 그림을 다시 나오는 줄에 넣는다: (장면, 몇 번째 나옴)→그림 목록
EX={('49',0):['49_2','k29_2','25_2','k27_1'],('b4',0):['k40_2','35_1','37n_2','k36_3'],('o1',0):['31_1','k30_0','k19_0']};cnt={}
use={};fast=[]
for i,x in enumerate(sc):
    k=x['k'];P=PK[k];e=(sc[i+1]['t0'] if i+1<len(sc) else END);d=e-x['t0'];o=use.get(k,0)
    m=len(P) if k not in use else max(1,min(len(P),int(d/2.2)))
    m=max(1,min(m,int(d/(1.05 if k=='06' else 1.19))));Q=[P[(o+j)%len(P)] for j in range(m)];use[k]=o+m
    c=cnt.get(k,0);cnt[k]=c+1
    if (k,c) in EX: Q=EX[k,c];m=len(Q)
    if d/m<1.7: fast.append((k,round(d/m,1)))
    x['img']=img(k,Q[0]);x['more']=[{'img':img(k,q),'t0':round(x['t0']+d*(j+1)/m,2)} for j,q in enumerate(Q[1:])]
# 전주 7.6초: 제목(어사화 꽂은 장원 급제, 썸네일과 같은 그림) → 꽃비 움직이는 장면
if not os.path.exists('img12/title.jpg'):
    im=Image.open(MJ+'y1_3.png').convert('RGB');im=ImageOps.fit(im,(1920,1080),Image.LANCZOS)
    ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.12)).enhance(1.12).save('img12/title.jpg',quality=94)
B={'yr':'','card':None,'gag':'','hl':[]};sc[0]['t0']=round(T[0]-.3,2)
for m in sc[0].get('more',[]): m['t0']=round((sc[0]['t0']+sc[1]['t0'])/2,2)
sc[0:0]=[{'t0':0,'k':'00','img':'img12/title.jpg','more':[],**B},{'t0':4.3,'k':'36','img':img('36','y1_1'),'more':[],**B}]
# 움직이는 장면: 장원 급제 꽃비(clip12/36)
for x in sc:
    if x['k']=='36' and x['t0']<9: x['vf']=1
for x in sc:
    if x.get('vf')==1: x['vf']={'dir':os.path.abspath('clip12/36'),'n':len(os.listdir('clip12/36')),'fps':24} if os.path.isdir('clip12/36') else None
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
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':4,'up':46,'sub':'노래로 외우는'},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 12','title':'조선의<br>통치 제도','introEnd':0,'scenes':sc,
 'tlx':[],'lines':ln}
json.dump(C,open('cfg_12.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
