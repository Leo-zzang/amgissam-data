# 14곡 임진왜란 영상 설정(이야기+노래). 그림은 구글 Flow(14/scenes_14.py 번호) 또는 MJ. clip14/번호 가 있으면 구글 동영상 장면으로 쓴다.
import json,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image,ImageOps
A='../14/';SRC=os.environ.get('SRC14','/tmp/w/fl14/')
# (자막, 장면 번호). 같은 번호가 이어지면 한 장면
L=[('이백 년 동안 큰 전쟁이 없던 나라, 조선','01'),('세 항구의 일본인들이 삼포왜란을 일으키자','02'),('급한 일을 의논하려고 비변사를 만들었지','03'),('그런데 일본을 통일한 도요토미 히데요시가','04'),('바다 건너 조선을 노리고 있었다','05'),('천오백구십이 년 사월, 임진왜란이 시작된다!','05'),
('부산진에서 정발이','06'),('동래성에서 송상현이','07'),('끝까지 싸웠으나 성은 무너지고','07'),('신립은 탄금대에서 강을 등지고 싸우다','08'),('크게 졌다','09'),('선조는 궁궐을 떠나 의주로 피란하고','10'),('스무 날 만에 한양을 빼앗겼구나','11'),
('바로 그때, 남쪽 바다에서','12'),('북소리가 울린다','12'),('둥, 둥, 둥!','15b'),
('옥포에서 첫 승리','14'),('사천에는 거북선','15'),('한산도 앞바다','13'),('학의 날개 펼쳐라','16'),('바닷길 막아 내고','17'),('전라도를 지켰네','18'),
('한산도는 학익진, 명량은 열세 척','16b'),('바다를 지켜 낸 이순신 장군','19t'),('훈련도감 새로 세워 나라를 지키고','20'),('일본엔 에도 막부, 만주엔 후금','21'),
('땅에서는 백성이 스스로 일어났으니','23'),('그 이름 의병이라!','23'),('의령에 곽재우','24'),('나주에 김천일, 옥천에 조헌','25'),('서산 대사, 사명 대사','26'),('김시민은 진주성을 끝까지 지켰네','27'),
('명나라 군대가 오자 조명 연합군이','28'),('평양성을 되찾고','28'),('권율은 행주산성에서 크게 이겼다','29'),('싸움을 멈추고 협상하는 동안','31'),('조선은 훈련도감을 만들어','20b'),('포수, 사수, 살수를 길렀지','20b'),
('그러나 협상은 깨지고','33'),('일본군이 다시 쳐들어오니 정유재란이라','33'),('원균이 칠천량에서 우리 배를 거의 다 잃었다','34'),('다시 돌아온 이순신','35'),('남은 배는 단 열세 척!','36'),
('울어라 명량 바다, 거센 물살 타고서','37'),('열세 척이 막아 낸 백서른 척 넘는 배','38'),('마지막 노량 바다','40'),('장군은 눈을 감고','41'),('칠 년의 긴 전쟁이 마침내 끝났네','42'),
('한산도는 학익진, 명량은 열세 척','39'),('바다를 지켜 낸 이순신 장군','19u'),('훈련도감 새로 세워 나라를 지키고','30'),('일본엔 에도 막부, 만주엔 후금','22'),
('사람은 줄고 논밭은 버려져','43'),('나라는 이름 칸을 비운 벼슬 종이','44'),('공명첩을 팔았다','44'),('일본에서는 도쿠가와 이에야스가','21b'),('에도 막부를 열고','21b'),('끌려간 도공들이 도자기를','46'),('이황의 책이 성리학을 꽃피웠지','47'),('명나라가 약해진 사이','22b'),('만주에서는 누르하치가 후금을 세웠다','22b'),('회답 겸 쇄환사는 포로를 데려오고','49'),('통신사는 우리 문화를 전했구나','50'),
('한산도, 진주, 평양, 행주','16c'),('정유재란, 명량, 노량, 이 순서로 외워라','38b'),('준비 없는 평화는 오래갈 수 없고','52'),('모두 힘을 모으면 나라를 지킨다','51')]
CUT={}
MID={}
# 실제 자료: 장면 → (파일, 이름, 출처, 너비)
R={'07':('dongnae','동래부 순절도','육군 박물관 소장 · 위키미디어'),'06':('busanjin','부산진 순절도','육군 박물관 소장 · 위키미디어'),'15':('kbs1795','1795년 책에 실린 거북선','이충무공전서 · PHGCOM CC BY-SA 3.0'),'05':('atake2','일본의 큰 싸움배 모형','Alex K · CC BY-SA 2.5'),'17':('panok','판옥선 그림','위키미디어 · 퍼블릭 도메인'),'28':('pyeong','평양성 전투도','위키미디어 · 퍼블릭 도메인'),'35':('nanjung','난중일기','위키미디어 · 퍼블릭 도메인'),'50':('tongsin','통신사 행렬 (1748년)','위키미디어 · 퍼블릭 도메인'),'29':('bigyeok','비격진천뢰','전쟁기념사업회 · 공공누리 1유형'),'43':('jingbi','징비록','Xanms08 · CC BY-SA 4.0')}
T=json.load(open('al_14.json')) if os.path.exists('al_14.json') else [2+i*4.3 for i in range(len(L))]
END=float(os.environ.get('DUR',296.4))
os.makedirs('img14',exist_ok=True)
base=lambda k:k.rstrip('bc') if k not in('16b','16c','13b','15b') else k
FILE={'13':'isunsin','15':'geobukseon','15b':'geobukseon','16':'hakikjin_b','16b':'hakikjin_a','16c':'hakikjin_b','13b':'isunsin'}
miss=[]
def img(k):
    o=f'img14/{k}.jpg'
    if not os.path.exists(o) or '--img' in sys.argv:
        f=next((p for p in ([A+'first/'+FILE[k]+'.jpg'] if k in FILE else [SRC+base(k)+e for e in('.webp','.png','.jpg')]) if os.path.exists(p)),None)
        if not f: miss.append(k);Image.new('RGB',(1920,1080),(40,50,70)).save(o+'.tmp','JPEG');return o+'.tmp'
        im=Image.open(f).convert('RGB');w,h=im.size;im=im.crop((0,0,int(w*.985),int(h*.985)))
        ImageOps.fit(im,(1920,1080),Image.LANCZOS).save(o,quality=93)
    return o
sc=[];prev=None
for t,l in zip(T,L):
    k=l[1]
    if k==prev: continue
    x={'t0':0 if not sc else round(t-.35,2),'k':k,'yr':'','card':None,'gag':'','hl':[],'img':img(k),'more':[]}
    c=f'clip14/{k}'
    if os.path.isdir(c): x['vf']={'dir':os.path.abspath(c),'n':len(os.listdir(c)),'fps':24,'off':{'15':4,'37':1.4,'28':6.4}.get(k,0),'sp':{'23':.8,'27':.95,'07':.76,'28':.62}.get(k,1)}
    if k in R:
        f,n,s=R[k];p=next(A+'relics/'+q for q in sorted(os.listdir(A+'relics')) if os.path.splitext(q)[0]==f);w,h=Image.open(p).size;z=min(430/w,400/h)
        Image.open(p).convert('RGB').save(f'rel/14_{f}.jpg',quality=93)
        x['relic']={'img':f'rel/14_{f}.jpg','w':round(w*z),'cap':n,'src':s,'kind':'실제 자료'}
    sc.append(x);prev=k
# 시작 화면 6초(12-30 형님: 제목 더 오래)는 썸네일 그림(img14/19s.jpg, 고르시면 바꾸기)
sc[0]['t0']=6.0;V=os.path.abspath('clip14/19s');sc.insert(0,{'t0':0,'k':'19s','vf':{'dir':V,'n':len(os.listdir(V)),'fps':24},'yr':'','card':None,'gag':'','hl':[],'img':img('19s'),'more':[]})
at=lambda s:next(round(t-.1,2) for t,l in zip(T,L) if s in l[0])
ln=[{'t0':round(t,2),'t1':round((T[i+1] if i+1<len(T) else min(END,t+9))-.12,2),'text':l[0]} for i,(t,l) in enumerate(zip(T,L))]
TL=[('세 항구','1510','삼포왜란'),('천오백','1592','임진왜란'),('학의 날개','1592','한산도 대첩'),('김시민','1592','진주 대첩'),('명나라 군대가','1593','평양성 탈환'),('권율은','1593','행주 대첩'),('조선은 훈련','1593','훈련도감'),('일본군이 다시','1597','정유재란'),('울어라','1597','명량 대첩'),('마지막 노량','1598','노량 해전'),('에도 막부를 열고','1603','에도 막부'),('만주에서는','1616','후금 건국')]
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':5.85,'up':46,'sub':'노래로 외우는'},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · 14','title':'임진왜란','introEnd':3.6,'scenes':sc,
 'tlx':[{'t0':at(q),'y':y,'e':e} for q,y,e in TL],'lines':ln}
json.dump(C,open('cfg_14.json','w'),ensure_ascii=False,indent=1)
D=[(x['k'],round((sc[i+1]['t0'] if i+1<len(sc) else END)-x['t0'],1)) for i,x in enumerate(sc)]
print(len(L),'줄',len(sc),'장면',max(len(l[0]) for l in L),'자. 없는 그림',miss);print('길이',D)
