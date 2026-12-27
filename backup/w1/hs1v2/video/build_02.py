# 02곡 영상 설정. build_01.py와 같은 방식(장면·카드는 02/build_picker.py에서 가져옴). 노래 전에는 한 줄 4.8초, 노래가 나오면 al_02.json.
import json,os,sys,re,importlib.util
os.chdir(os.path.dirname(os.path.abspath(__file__)));V=os.getcwd()
sp=importlib.util.spec_from_file_location('bp','../02/build_picker.py');bp=importlib.util.module_from_spec(sp);sp.loader.exec_module(bp);os.chdir(V)
from PIL import Image,ImageEnhance,ImageOps
from card import lower
A='../02/';S=dict(bp.S);MJ=bp.M;STEP=4.8
# 형님이 고른 그림(12-26). 없으면 후보 첫째(다시 그린 장면은 build_picker.py의 후보 첫째를 바꾼다)
PICK={'19':'19r_3','06b':'06_2','09b':'09x_2'}
S['06b']=S['06'];S['09b']=S['09']
L=[('철기 시대, 새 나라가 쑥쑥! 부여에서 가야까지!','01'),('만주 쑹화강 넓은 들에 부여','01'),('마가 우가 저가 구가, 가축 이름 관직','02',1),('제가들이 따로 다스린 사출도','02',2),('십이월 제천 행사는 영고','03'),
('왕이 죽으면 사람도 묻는 순장','04'),('훔치면 열두 배, 일책십이법','05'),('흉년이 들면 왕에게 책임 물어','06'),('왕을 바꾸기도 했지','06b'),
('부여는 사출도, 고구려 제가 회의','08'),('옥저 동예 읍군 삼로','12',0),('삼한은 천군과 소도','17'),('변한의 철은 가야로','19'),
('부여에서 내려온 주몽','07'),('졸본에 세운 나라 고구려','07'),('다섯 부가 뭉친 오부 연맹','08'),('나라 큰일은 제가 회의','08'),('신랑이 처갓집에 사는 서옥제','09'),('시월 제천 행사는 동맹','10'),('산이 많아 이웃 땅을 정복해','11'),('창고 부경에 곡식을 채워','11'),
('왕이 없는 옥저와 동예','12',0),('읍군 삼로가 부족을 다스려','12',0),('옥저는 민며느리제, 가족 공동 무덤','13'),('소금과 해산물은 고구려에 바쳐','12',1),('동예는 남의 땅 넘으면 책화','14'),('소와 말로 물어내야 해','14'),('같은 씨족 결혼 안 해 족외혼','14'),('단궁 과하마 반어피, 시월엔 무천','15'),
('부여는 사출도, 고구려 제가 회의','08'),('옥저 동예 읍군 삼로','12',0),('삼한은 천군과 소도','17'),('변한의 철은 가야로','19'),
('마한 진한 변한 합쳐서 삼한, 마한 목지국이 가장 셌네','16'),('정치는 신지와 읍차, 제사는 천군, 제정 분리','16'),('소도에 숨으면 군장도 못 잡아, 벼농사 짓고 오월 시월 계절제','17'),('변한은 덩이쇠를 만들어 낙랑과 왜에 수출했지','19'),
('변한 땅에서 자라난 가야 연맹','20'),('김수로가 세운 김해 금관가야','20'),('광개토 대왕 군대에 흔들리고','21'),('고령 대가야가 뒤를 이어','22'),
('힘을 하나로 못 모은 연맹 왕국','22'),('법흥왕이 금관가야를','23',0),('진흥왕이 대가야를 병합했네','23',1),('가야금 우륵, 장군 김유신, 신라에서 빛났지','24'),
('부여는 사출도, 고구려 제가 회의','08'),('옥저 동예 읍군 삼로','12',0),('삼한은 천군과 소도','17'),('변한의 철은 가야로','19'),
('작은 나라도 저마다 빛났듯이','01'),('오늘 외운 한 줄이 너를 빛나게 해','24')]
# 줄 안에서 장면이 바뀌는 곳: {줄 번호:(비율, 장면)}
MID={35:(.55,'18'),17:(.5,'09b')}
MID.update({i:(.0,'02') for i in ()})
# 한 줄 자막: 긴 가사는 둘로 나눈다(뒤 시각은 노래가 나오면 split 시각으로 바꿈)
CUT={33:'합쳐서 삼한,',34:'읍차,',35:'못 잡아,',36:'만들어',44:'김유신,',0:'쑥쑥!',2:'구가,',23:'민며느리제,',28:'반어피,'}
INTRO=3.0
T=json.load(open('al_02.json')) if os.path.exists('al_02.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_02l.json')) if os.path.exists('split_02l.json') else {}
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img02',exist_ok=True)
def img(k):
    o=f'img02/{k}.jpg'
    if not os.path.exists(o) or '--img' in sys.argv:
        d=S[k];im=Image.open(MJ+PICK.get(k,d[2][0])+'.png').convert('RGB')
        if d[3].get('flip'): im=ImageOps.mirror(im)
        im=ImageOps.fit(im,(1920,1080),Image.LANCZOS)
        if d[3].get('down'): im=lower(im,d[3]['down'])
        ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.15)).enhance(1.1).save(o,quality=93)
    return o
ev=[]
for i,(t,l) in enumerate(zip(T,L)):
    ev.append((t,l[1],l[2] if len(l)>2 else None))
    if i in MID: f,k=MID[i];e=T[i+1];ev.append((SP.get(str(i),t+(e-t)*f),k,None))
sc=[];prev=None
for t,k,h in ev:
    if k==prev:
        if h is not None: sc[-1]['hl'].append([round(t,2),h])
        continue
    d=S[k][3];x={'t0':0 if not sc else round(t-.3,2),'img':img(k),'yr':'','card':None,'gag':'','hl':[]}
    if 'rel' in d:
        b=os.path.basename(d['rel']);w,hh=Image.open(A+d['rel']).size;z=min(d.get('w',430)/w,d.get('h',400)/hh)
        Image.open(A+d['rel']).convert('RGB').save('rel/02_'+b,quality=93)
        x['relic']={'img':'rel/02_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유물')}
    if 'table' in d:
        a=d['table'];x['table']={'t':a[0],'l':[re.sub(' → ',': ',q) for q in a[1]],'h':h if h is not None else a[2],'src':a[3]}
    sc.append(x);prev=k
at=lambda s:next(round(t-.1,2) for t,l in zip(T,L) if s in l[0])
ln=[]
for i,(t,l) in enumerate(zip(T,L)):
    e=round((T[i+1] if i+1<len(T) else min(END,t+7))-.15,2);c=CUT.get(i)
    if c:
        j=l[0].index(c)+len(c);m=SP.get(str(i)) or round(t+(e-t)*j/len(l[0]),2)
        ln+=[{'t0':round(t,2),'t1':round(m-.05,2),'text':l[0][:j].rstrip(', ')},{'t0':m,'t1':e,'text':l[0][j:].strip()}]
    else: ln.append({'t0':round(t,2),'t1':e,'text':l[0]})
# 움직이는 장면: 주몽 말 달리기(수노 Kling 5초 → 6초 30fps, clip02/07_src.mp4)
for x in sc:
    if x['img'].endswith('/07.jpg'): x['vf']={'dir':os.path.abspath('clip02/07'),'n':180,'fps':30}
C={'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 02','title':'여러 나라의<br>성장과 가야','introEnd':min(4.8,T[0]-.6),'scenes':sc,
 'tlx':[{'t0':at('부여에서 내려온'),'y':'B.C.37','e':'고구려 건국'},{'t0':at('김수로가'),'y':'42','e':'금관가야 건국'},{'t0':at('광개토'),'y':'400','e':'광개토 대왕 원정'},{'t0':at('법흥왕'),'y':'532','e':'금관가야 멸망'},{'t0':at('진흥왕'),'y':'562','e':'대가야 멸망'}],'lines':ln}
json.dump(C,open('cfg_02.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
