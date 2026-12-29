# 09곡 영상 설정. 장면·카드는 09/build_picker.py, 형님이 고른 그림(여러 장)은 09/picks_09.json. 한 장면에 여러 장이면 그 장면 시간 동안 차례로 넘어간다(scene.more). 노래가 나오면 al_09.json.
import json,os,sys,re,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)));V=os.getcwd()
sp=importlib.util.spec_from_file_location('bp','../09/build_picker.py');bp=importlib.util.module_from_spec(sp);sp.loader.exec_module(bp);os.chdir(V)
from PIL import Image,ImageEnhance,ImageOps
from card import lower
A='../09/';S=dict(bp.S);MJ=bp.M;STEP=4.8
PK=json.load(open(A+'picks_09.json')) if os.path.exists(A+'picks_09.json') else {k:v[2][:2] for k,v in S.items()}
g=lambda *q:[PK[k][i%len(PK[k])] for k,i in q]
NO={};BP=bp;T2=BP.T2;G=BP.G
S['10']=(*S['10'][:3],dict(table=('최씨 정권의 기구',['최충헌: 교정도감 (1209)']+T2[1:],0,G)))
S['24']=(*S['24'][:3],dict(table=('몽골에 맞선 고려',BP.T4,0,G)))
S['28']=(*S['28'][:3],S['28'][3]);PK['22x']=g(('22',0));S['22x']=(*S['22'][:3],dict(table=('몽골에 맞선 고려',BP.T4,1,G)))
S['14x']=(*S['14'][:3],dict(table=('최씨 정권의 기구',T2,1,G)));PK['14x']=g(('14',0))   # 최우는 정방과 삼별초
S['15x']=(*S['15'][:3],dict(table=('무신 정권 때의 봉기',BP.T3,0,G)));PK['15x']=g(('15',0))
# 다시 나오는 줄: (장면 이름, 바탕 장면, 카드, 그림들)
for k,o,c,p in (('d1','10',NO,g(('10',1),('11',0))),('d2','15',NO,g(('15',1),('18',1))),('d3','22',NO,g(('23',1),('22',0))),('d4','24',NO,g(('25',1),('24',0))),
 ('k1','18',NO,g(('16',1))),
 ('e1','10',NO,g(('09',1),('12',1))),('e2','15',NO,g(('17',1),('15',0))),('e3','22',NO,g(('30',0),('31',1))),('e4','24',NO,g(('26',1),('24',0))),
 ('o1','38',NO,g(('04',1)))): S[k]=(*S[o][:3],c);PK[k]=p
C1,C2,C3,C4='최충헌은 교정도감, 최우는 정방과 삼별초','망이 망소이, 만적도 일어섰다','강화도로 도읍 옮겨 끝까지 버티고','처인성에서 이긴 스님 김윤후'
L=[('문신은 높은 자리, 무신은 뒷자리','01'),('수염까지 태우며 무신을 놀려 댔네','02'),('보현원 가던 길에 참던 화가 터졌다','03'),('정중부와 이의방의 무신 정변','04'),('이의방, 정중부, 경대승, 이의민','05',0),('마지막 최충헌, 순서대로 외워 봐','06'),('높은 무신 모여서 중방에서 회의하고','07'),('김보당은 왕을 돌려놓자 일어섰네','08'),
(C1,'10'),(C2,'15x'),(C3,'22x'),(C4,'24'),
('최충헌은 나라 고칠 봉사 십 조 올리고','09'),('교정도감 세워서 모든 힘을 쥐었네','10'),('아들 최우는 자기 집에 정방 두고','11'),('관리를 마음대로 뽑고 앉혔지','11',1),('도둑 잡던 야별초가 좌별초, 우별초','12'),('탈출해 온 신의군 합쳐서 삼별초','13'),
('공주 명학소의 망이와 망소이','15'),('소라고 세금 더 내라니 못 참아','16'),('운문의 김사미, 초전의 효심','17'),('경상도 농민들이 손을 잡았네','17',1),('개경의 노비 만적이 외친다','18'),('왕후장상의 씨가 따로 있으랴','18',2),('천한 사람 없는 세상 만들어 보자','19'),('꿈은 못 이뤘지만 이름은 남았네','20'),
(C1,'d1'),(C2,'d2'),(C3,'d3'),(C4,'d4'),
('사신이 죽자 그걸 핑계로 몽골이 왔다','21'),('최우는 물 건너 강화로 도읍을 옮겨','22'),('처인성의 김윤후, 살리타를 쓰러뜨려','25'),('충주성에선 노비 문서 태우고 함께 싸웠네','26'),('황룡사 구층 목탑은 불에 타고','27'),('부처님 힘 빌려 팔만대장경 새겼네','28'),('개경으로 돌아가자, 삼별초는 안 된다','30'),('진도에서 제주도로 끝까지 싸웠네','31'),
('지눌은 수선사에서 결사 운동','33'),('깨닫고도 계속 닦자, 돈오점수','34'),('혜심은 유교와 불교가 하나라 하고','35'),('요세는 백련사에서 백련 결사','36'),('이규보의 동명왕편, 고구려 세운 영웅 노래','37'),
(C1,'e1'),(C2,'e2'),(C3,'e3'),(C4,'e4'),
('무시한 마음은 언젠가 돌아오고','o1'),('존중한 마음은 사람을 모은다','38')]
CUT={}
MID={8:'최우는',35:'팔만대장경',37:'제주도로'}
NEXT={8:('14x',None),35:('29',None),37:('32',None)} # 한 줄 안에서 장면이 바뀌는 곳
INTRO=3.0
T=json.load(open('al_09.json')) if os.path.exists('al_09.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_09l.json')) if os.path.exists('split_09l.json') else {}
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img09',exist_ok=True)
def img(k,n):
    o=f'img09/{n}.jpg'
    if not os.path.exists(o) or '--img' in sys.argv:
        im=Image.open(MJ+n+'.png').convert('RGB')
        if S[k][3].get('flip') and n==S[k][2][0]: im=ImageOps.mirror(im)
        im=ImageOps.fit(im,(1920,1080),Image.LANCZOS)
        ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.15)).enhance(1.1).save(o,quality=93)
    return o
ev=[(t,l[1],l[2] if len(l)>2 else None) for t,l in zip(T,L)]
for i,(k,h) in NEXT.items():
    if str(i) in SP: ev.append((SP[str(i)]+0,k,h))  # 삼국유사 장면이 너무 짧지 않게
ev.sort(key=lambda q:q[0])
sc=[];prev=None
for t,k,h in ev:
    if k==prev:
        if h is not None: sc[-1]['hl'].append([round(t,2),h])
        continue
    d=S[k][3];x={'t0':0 if not sc else round(t-.3,2),'k':k,'yr':'','card':None,'gag':'','hl':[]}
    if 'rel' in d:
        b=os.path.basename(d['rel']);w,hh=Image.open(A+d['rel']).size;z=min(d.get('w',430)/w,d.get('h',400)/hh)
        Image.open(A+d['rel']).convert('RGB').save('rel/09_'+b,quality=93)
        x['relic']={'img':'rel/09_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유물')}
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
# 제목 그림: 얼굴이 제목 오른쪽에 오게 잘라 쓴다.
# 12-29: 형님이 보내 주신 물감 장수 그림(썸네일과 같음)을 img09/title.jpg로 넣어 둠
if not os.path.exists('img09/title.jpg'):
    im=Image.open(MJ+'04_0.png').convert('RGB');w,h=im.size;im=im.crop((0,0,int(w*.8),int(h*.8))).resize((1920,1080),Image.LANCZOS)
    ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.15)).enhance(1.1).save('img09/title.jpg',quality=93)
# 전주 15.8초: 제목 → 본 그림 네 장
B={'yr':'','card':None,'gag':'','hl':[]};sc[0]['t0']=round(T[0]-.3,2);d=(sc[0]['t0']-4.3)/4
sc[0:0]=[{'t0':0,'k':'00','img':'img09/title.jpg','more':[],'zin':['54% 0%',.06],**B}]+[{'t0':round(4.3+d*j,2),'k':f'0{c}','img':img(q[:2],q),'more':[],**B} for j,(c,q) in enumerate(zip('abcd',('14s_0','23_1','32_0','21_3')))]
# 움직이는 장면: 황룡사 목탑(clip09/27)
for x in sc:
    if x['k']=='27': x['vf']=1;x['more']=[]
for x in sc:
    if x.get('vf')==1: x['vf']={'dir':os.path.abspath('clip09/27'),'n':len(os.listdir('clip09/27')),'fps':24} if os.path.isdir('clip09/27') else None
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
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':4,'sub':'노래로 외우는'},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 09','title':'무신 정권과<br>대몽 항쟁','introEnd':0,'scenes':sc,
 'tlx':[{'t0':at(q),'y':y,'e':e} for q,y,e in (('정중부와','1170','무신 정변'),('공주 명학소','1176','망이·망소이'),('개경의 노비','1198','만적'),('사신이 죽자','1231','몽골 침입'),('최우는 물','1232','강화 천도·처인성'),('부처님','1236','팔만대장경'),('개경으로','1270','삼별초의 항쟁'))],'lines':ln}
json.dump(C,open('cfg_09.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
