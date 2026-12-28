# 18곡 추천 화면(자료+자막) 50장 + 고르기 후보 webp + picker/index.html. 카드·틀은 01과 같다. 그림: /tmp/w/fl18/NN_0·1.webp
import json,os,sys
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'../01')
from card import make
M='/tmp/w/fl18/';P='picker/img/';os.makedirs(P,exist_ok=True);R='relics/'
H='출처: 한국민족문화대백과'
PD='퍼블릭 도메인'
TT={
'S':('조선의 세금 세 가지',['조세: 땅에 매긴 세금','공납: 고장의 특산물','역: 몸으로 하는 일']),
'B':('방납의 문제',['상인이 특산물을 대신 냄','값을 몇 배로 받아 감']),
'V':('세금 바꾸기',['영정법: 한 결에 쌀 4말','대동법: 쌀, 베, 동전으로','균역법: 군포 2필을 1필로']),
'D':('대동법',['땅 가진 만큼 냄','쌀, 베, 동전으로 냄','광해군 때 경기도에서 시작','숙종 때 전국으로']),
'K':('공인',['나라 물건을 사다 주는 상인','장사와 수공업이 살아남']),
'G':('균역법 (영조)',['군포 2필을 1필로 줄임','결작: 땅 주인이 냄','선무군관포: 부유한 양민']),
'M':('모내기법',['김매기가 쉬워짐','이모작: 벼 베고 보리','광작: 넓은 땅 농사']),
'N':('상품 작물',['인삼, 담배','고추, 목화']),
'C':('조선 후기 상인',['개성 송상: 인삼','의주 만상: 청과 무역','동래 내상: 일본과 무역','한강 경강상인: 배로 장사']),
'O':('도고와 덕대',['도고: 몽땅 사서 비싸게','덕대: 광산 전문 경영']),
'P':('신분제의 변화',['공명첩: 이름 적는 빈 문서','노비종모법: 어머니 따라','순조 때 공노비 해방 (1801)']),
'H':('향전',['구향: 옛 양반','신향: 새 양반']),
'F':('가족의 변화',['큰아들이 제사와 재산','여자의 재혼을 막음']),
'R':('실학',['농업: 유형원, 이익, 정약용','상업: 박지원, 박제가']),
}
T=lambda k,n:dict(table=(TT[k][0],TT[k][1],n,H))
X=lambda f,name,cap,**k:dict(rel=R+f+'.jpg',name=name,cap=cap,**({'w':400}|k))
KH='김홍도 · 퍼블릭 도메인'
J4='사진 Jocelyndurrey · CC BY-SA 4.0'
coin=X('coin','상평통보','국립중앙박물관 · 공공누리 1유형',w=330,h=320)
nong=X('nong','논갈이 (풍속도첩)',KH,w=340);tajak=X('tajak','벼 타작 (풍속도첩)',KH,w=340)
dae=X('dae','대장간 (풍속도첩)',KH,w=340);damb=X('damb','담배 썰기 (풍속도첩)',KH,w=340)
gils=X('gils','길쌈 (풍속도첩)',KH,w=340);juma=X('juma','주막 (풍속도첩)',KH,w=340)
nabae=X('nabae','나룻배 (풍속도첩)',KH,w=340);haeng=X('haeng','행상',KH,w=340)
kimyuk=X('kimyuk','김육 초상',PD,w=270,h=410)
yiik=X('yiik','이익 초상','CC BY 3.0',w=270,h=410)
jyy=X('jyy','정약용 초상',PD,w=250,h=430)
pjw=X('pjw','박지원 초상',PD,w=290,h=410)
pjg=X('pjg','박제가 초상',PD,w=250,h=430)
gmc=X('gmc','공명첩','사진 Piotrus · CC BY-SA 3.0')
jokbo=X('jokbo','족보 (왕실)',J4);nobi=X('nobi','노비 문서',J4)
bangye=X('bangye','반계수록 (유형원)',J4);yeolha=X('yeolha','열하일기 (박지원)',J4)
L=[l.strip() for l in open('lyrics_18.txt') if l.strip() and l[0]!='[']
FL=dict(flip=True) # 카드가 얼굴을 가리면 그림 좌우를 뒤집음
# 번호, 제목, 가사 줄 앞부분, 첫째 추천, 카드
D=[
('01','세 가지 세금','조선의 세금',1,T('S',-1)),('02','땅 세금','조세는',1,tajak|FL),('03','몸으로 하는 일','조세는',0,T('S',2)),('04','없는 특산물','공납은',0,T('S',1)),('05','방납','대신 내',0,T('B',1)|FL),('06','세금 고치기','전쟁 뒤에',0,T('V',-1)),
('07','풍년 흉년 똑같이','영정법은 풍년',1,T('V',0)),('08','쌀 네 말','한 결에',0,T('V',0)),('09','쌀과 베로','대동법은 집집',1,T('D',1)),('10','땅 가진 만큼','가진 땅만큼',1,T('D',0)),('11','광해군','광해군 때',0,T('D',2)),('12','김육','숙종 때는',1,kimyuk),('13','전국으로','숙종 때는',0,T('D',3)),
('14','공인','나라 물건',0,T('K',0)),('15','살아난 장사','공인이 물건 사니',0,dae),('16','영조','영조의',1,T('G',-1)),('17','군포 한 필','균역법은 군포',0,gils|FL),('18','결작','모자란 돈은',1,T('G',1)),('19','선무군관포','부유한 양민',1,T('G',2)),
('20','모내기','모내기를',0,T('M',0)),('21','이모작','벼 베고',1,nong),('22','광작','혼자서',0,T('M',2)|FL),('23','상품 작물','인삼, 담배',1,damb),('24','목화','인삼, 담배',1,T('N',1)),('25','품삯 일꾼','품삯 받는',1,{}),
('26','개성 송상','개성 송상',1,T('C',0)),('27','의주 만상','개성 송상',0,T('C',1)),('28','동래 내상','동래 내상',0,T('C',2)),('29','경강상인','동래 내상',0,nabae),('30','도고','물건 몽땅',0,T('O',0)),('31','수공업자','돈 받고',0,{}),('32','덕대','광산에는',0,T('O',1)),('33','상평통보','동전 상평통보',0,coin),('34','주막','상평통보 짤랑',0,juma),('35','보부상','모내기로 쌀이',0,haeng),
('36','공명첩','돈을 내면',0,gmc),('37','족보 팔기','족보도',0,jokbo),('38','늘어난 양반','족보도',0,{}),('39','노비종모법','어머니가',0,nobi),('40','공노비 해방','순조 때',0,T('P',2)),('41','향전','마을 힘을',0,T('H',-1)),
('42','큰아들 제사','집안에선',0,T('F',0)),('43','홀로 남은 여인','남편 잃은',0,T('F',1)),('44','실학','백성 살릴',0,bangye),('45','정약용','유형원, 이익',0,jyy),('46','박지원','박지원과',0,pjw),('47','수레','청의 좋은',0,yeolha),('48','박제가','청의 좋은',0,pjg),
('49','살기 좋은 내일','모두가',0,{}),('50','상평통보 (썸네일 후보)','상평통보 짤랑',0,{}),
]
G=json.load(open('good.json')) if os.path.exists('good.json') else {} # 27~50: 미드저니 4장 중 보여 드릴 순서
S={k:(t,next(l for l in L if l.startswith(p)),[f'{k}_{i}' for i in (G.get(k) or ([f,1-f] if k<'27' else [0,1,2,3]))],c) for k,t,p,f,c in D}
if __name__=='__main__':
    O='/mnt/project-files/hanguksa1/songs_v2/18/화면/';os.makedirs(O,exist_ok=True);only=sys.argv[1:];SC=[]
    for k,(t,l,c,cd) in S.items():
        if not os.path.exists(M+c[0]+'.webp'): print('없음',c[0]);continue
        SC.append([k,t,l,len(c)])
        if only and k not in only: continue
        make(M+c[0]+'.webp',O+k+'.jpg',l,bright=1.15,**cd)
        Image.open(O+k+'.jpg').resize((1280,720),Image.LANCZOS).save(f'{P}{k}_r.webp',quality=80)
        for i,x in enumerate(c): Image.open(M+x+'.webp').convert('RGB').resize((840,471),Image.LANCZOS).save(f'{P}{k}_{i}.webp',quality=70)
    json.dump({k:v[2] for k,v in S.items()},open('candidates.json','w'),indent=0);json.dump(SC,open('picker/sc.json','w'),ensure_ascii=False)
    t=open('../01/picker/index.html').read()
    a=t.index('const SC=');b=t.index('const SHOW=')
    t=t[:a]+'const SC='+json.dumps([[k,f'{n} · {l}'] for k,n,l,c in SC],ensure_ascii=False)+';\nconst NN='+json.dumps({k:c for k,n,l,c in SC})+';\n'+t[b:]
    t=t.replace('picks/s01new','picks/s18new').replace("'01-'+n","'18-'+n").replace('한국사1 01곡 선사 시대와 고조선','한국사1 18곡 세금과 경제의 변화').replace('01곡 선사 시대와 고조선','18곡 세금과 경제의 변화').replace('한국사1 01곡','한국사1 18곡').replace('장면 20개','장면 50개')
    open('picker/index.html','w').write(t)
    # 한 파일로 묶기(그림을 페이지 안에 넣음): picker/one.html
    import base64,glob
    D={os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(P+'*.webp'))}
    t=t.replace("'img/'+n+'_r.webp'","IMG[n+'_r']").replace("'img/'+n+'_'+i+'.webp'","IMG[n+'_'+i]").replace('const SC=','const IMG='+json.dumps(D)+';\nconst SC=',1)
    open('picker/one.html','w').write(t)
