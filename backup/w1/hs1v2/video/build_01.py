# 01곡 영상 설정. 노래가 나오기 전에는 한 줄 4.8초(100bpm 두 마디)로 잡고, 노래가 나오면 실제 시각(al_01.json)으로 바꾼다.
import json,os,sys,importlib.util,re
from PIL import Image,ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)));A='../01/'
src=open(A+'build_picker.py').read();src=src[src.index("R='relics/'"):src.index('h=600;')]
g={};exec(src,g);S=g['S']
STEP=4.8;MJ=os.environ.get('MJ','/tmp/w/mj/')
# (가사, 장면, 표에서 강조할 줄)
L=[('뗀석기, 간석기, 청동기! 고조선까지 가 보자!','01'),
('구석기는 돌을 깨뜨린 뗀석기','02'),('주먹도끼 하나면 만능이지','02'),('슴베찌르개는 창끝에 꽂고','03'),('사냥하고 채집하며 떠돌던','04'),('동굴과 막집, 이동 생활','04'),
('신석기는 돌을 갈아 간석기','05'),('갈돌과 갈판으로 곡식 갈고','05'),('빗살무늬 토기에 담아 두고','06'),('농경과 목축을 시작했지','07'),('강가에 움집 짓고 머물러 살며','08'),('가락바퀴 돌려 실을 뽑아','09'),('구석기도 신석기도 평등 사회','09'),
('청동기엔 벼농사, 남는 곡식 내 것','10'),('빈부가 생기고 계급이 생겨','10'),
('고인돌은 지배자의 무덤','11'),('비파형 동검은 고조선','12'),('위만은 철기와 중계 무역','18'),('사회 질서는 8조법','19',-1),
('군장은 청동 검과 청동 거울','12'),('농사는 그대로 돌로 짓지','13'),('반달 돌칼로 벼 이삭 따고','13'),('민무늬 토기에 가득 담아','13'),
('하늘에서 내려온 환웅, 선민사상','14'),('풍백 우사 운사는 농경 사회','14'),('곰은 사람 되고 호랑이는 떠나고','15'),('단군왕검은 제사장이자 왕, 제정일치','16'),
('고인돌은 지배자의 무덤','11'),('비파형 동검은 고조선','12'),('위만은 철기와 중계 무역','18',2),('사회 질서는 8조법','19',-1),
('기원전 이천삼백삼십삼 년','16'),('우리 역사 최초의 나라 고조선','16'),('탁자식 고인돌과 비파형 동검','11'),('나온 곳을 이으면 고조선 문화 범위','01'),('왕 아래에 상, 대부, 장군','17'),('중국 연나라와 맞서던 나라','17'),
('진나라 한나라 바뀔 때 건너온 위만','18',0),('준왕을 몰아내고 왕이 됐네','18',0),('철기 문화 본격 수용, 철제 농기구로 수확이 쑥쑥','18',1),('한나라와 남쪽 진 사이에서 중계 무역으로 이득 쏙쏙','18',2),
('사람을 죽이면 사형','19',0),('다치게 하면 곡식으로 갚고','19',1),('도둑질하면 노비가 되고','19',2),('용서받으려면 오십만 전','19',3),
('한 무제가 쳐들어와 일 년을 버텼지만','20'),('기원전 백팔 년, 왕검성이 무너지고','20'),('그 땅에 한 군현이 들어섰네','20'),
('고인돌은 지배자의 무덤','11'),('비파형 동검은 고조선','12'),('위만은 철기와 중계 무역','18',2),('사회 질서는 8조법','19',-1),
('고인돌은 지배자의 무덤','11'),('비파형 동검은 고조선','12'),('위만은 철기와 중계 무역','18',2),('사회 질서는 8조법','19',-1),
('돌 하나로 시작한 그 끈기로','02'),('마지막 문제까지 해낼 수 있어','01')]
INTRO=3.0
T=[INTRO+i*STEP for i in range(len(L))]
if os.path.exists('al_01.json'): T=json.load(open('al_01.json'))
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)  # DUR = 노래 길이(초)
os.makedirs('img01',exist_ok=True)
def img(k):
    o=f'img01/{k}.jpg'
    if not os.path.exists(o) or '--img' in sys.argv:
        im=Image.open(MJ+S[k][2][0]+'.png').convert('RGB');r=max(1920/im.width,1080/im.height)
        im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
        if k=='18':  # 맨 위 연대표가 위만 얼굴을 가려서, 머리 위 하늘만 늘려 얼굴을 아래로 130px 내림
            a=im.crop((0,0,im.width,46)).resize((im.width,176),Image.LANCZOS);n=Image.new('RGB',im.size);n.paste(im,(0,130));n.paste(a,(0,0));im=n
        ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.15)).enhance(1.1).save(o,quality=93)
    return o
sc=[];prev=None
for t,l in zip(T,L):
    k=l[1];h=l[2] if len(l)>2 else None
    if k==prev and h is None: continue
    if k==prev:
        sc[-1]['hl'].append([round(t,2),h]);continue
    d=S[k][3];x={'t0':0 if not sc else round(t-.3,2),'img':img(k),'yr':'','card':None,'gag':'','hl':[]}
    if 'rel' in d:
        w,hh=Image.open(A+d['rel']).size;z=min(d.get('w',430)/w,d.get('h',400)/hh)
        os.makedirs('rel',exist_ok=True);Image.open(A+d['rel']).convert('RGB').save('rel/'+os.path.basename(d['rel']),quality=93)
        x['relic']={'img':'rel/'+os.path.basename(d['rel']),'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유물')}
    if 'table' in d:
        a=d['table'];x['table']={'t':a[0],'l':[re.sub(' → ',': ',q) for q in a[1]],'h':h if h is not None else a[2],'src':a[3]}
    sc.append(x);prev=k
at=lambda s:next(round(t-.1,2) for t,l in zip(T,L) if s in l[0])
C={'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 01','title':'선사 시대와<br>고조선','introEnd':min(4.8,T[0]-.6),'scenes':sc,
 'tlx':[{'t0':at('기원전 이천'),'y':'B.C.2333','e':'고조선 건국'},{'t0':at('진나라 한나라'),'y':'B.C.194','e':'위만 집권'},{'t0':at('한 무제가'),'y':'B.C.108','e':'고조선 멸망'}],
 'lines':[{'t0':round(t,2),'t1':round((T[i+1] if i+1<len(T) else min(END,t+7))-.15,2),'text':l[0]} for i,(t,l) in enumerate(zip(T,L))]}
# 자막은 항상 한 줄: 긴 가사는 노래에서 쉬는 곳에 맞춰 둘로 나눠 차례로 띄운다 {원래 줄:(앞, 뒤, 뒤가 시작하는 시각)}
SPLIT={'철기 문화 본격 수용, 철제 농기구로 수확이 쑥쑥':('철기 문화 본격 수용','철제 농기구로 수확이 쑥쑥',132.55),
 '한나라와 남쪽 진 사이에서 중계 무역으로 이득 쏙쏙':('한나라와 남쪽 진 사이에서','중계 무역으로 이득 쏙쏙',138.7)}
C['lines']=[y for x in C['lines'] for y in ([dict(x,t1=SPLIT[x['text']][2]-.05,text=SPLIT[x['text']][0]),dict(x,t0=SPLIT[x['text']][2],text=SPLIT[x['text']][1])] if x['text'] in SPLIT else [x])]
json.dump(C,open('cfg_01.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초')
