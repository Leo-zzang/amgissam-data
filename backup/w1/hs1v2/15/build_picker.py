# 15곡 추천 화면(자료+자막) 45장 + 고르기 후보 webp + picker/index.html. 카드·틀은 01과 같다. 그림: /tmp/w/fl15/NN_0·1.webp
import json,os,sys
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'../01')
from card import make
M='/tmp/w/fl15/';P='picker/img/';os.makedirs(P,exist_ok=True);R='relics/'
H='출처: 한국민족문화대백과'
PD='퍼블릭 도메인'
TT={
'O':('두 갈래 외교',['광해군: 중립 외교','서인: 명과 친하고 후금은 멀리']),
'M':('두 번의 호란',['정묘호란 1627: 형제 관계','병자호란 1636: 임금과 신하']),
'J':('화해냐 싸움이냐',['주화론: 최명길, 화해하자','주전론: 김상헌, 끝까지 싸우자']),
'E':('용감한 의병',['용골산성 정봉수','의주의 이립']),
'B':('청을 보는 두 생각',['북벌론: 청에 원수를 갚자','북학론: 청의 좋은 기술을 배우자']),
'G':('다섯 군영 (오군영)',['훈련도감','어영청','총융청','수어청','금위영']),
'V':('비변사가 커진 까닭',['임진왜란 뒤 모든 나랏일 맡음','의정부와 육조는 이름만 남음']),
'I':('인조반정의 핑계',['영창 대군을 죽임','인목 대비를 가둠']),
}
T=lambda k,n:dict(table=(TT[k][0],TT[k][1],n,H))
X=lambda f,name,cap,**k:dict(rel=R+f+'.jpg',name=name,cap=cap,**({'w':400}|k))
namhan=X('namhan','남한산성','사진 메탈(bae6607) · CC BY-SA 3.0',kind='실제 유적')
sudae=X('sudae','남한산성 수어장대','한국저작권위원회 · CC BY 4.0',kind='실제 유적')
sam=X('samjeondo','서울 삼전도비','사진 Dalgial · CC BY-SA 3.0',kind='실제 유적',w=280,h=420)
hong=X('nurhaci','청 태종 홍타이지',PD,w=250,h=430)
song=X('song','송시열 초상',PD,w=280,h=410)
bib=X('bibyeon','비변사등록',PD)
gwa=X('gwanghae','광해군 묘',PD,kind='실제 유적')
hyo=X('hyojong','효종의 능 (영릉)','경기도 · 공공누리 1유형',kind='실제 유적')
any_=X('anyb','안용복 사당 (부산)','사진 Seudo · CC BY-SA 4.0',kind='실제 유적')
hbg=X('hbg','홍이포','사진 잉여빵 · CC BY-SA 3.0')
gun=X('gun2','조총','국립중앙박물관 · CC BY 4.0')
sar=X('sarhu','사르후 전투의 명군',PD,h=334)
nur=X('nurh','후금과 명의 전투',PD,w=250,h=410)
dok=X('dok2','광여도의 옛 지도',PD,w=300,h=390)
L=[l.strip() for l in open('lyrics_15.txt') if l.strip() and l[0]!='[']
# 번호: (제목, 가사 줄 번호(후렴 뺀 순서는 찾기 글자), 첫째 추천, 카드)
D=[
('01','광해군 즉위','전쟁 끝난',0,gwa),('02','나라 고치기','북인들과',1,{}),('03','명나라의 부탁','명나라가 후금과',0,sar),
('04','비밀 지시','강홍립을',0,{}),('05','강홍립','강홍립을',1,{}),('06','중립 외교','명과 후금 사이',0,T('O',0)),('07','전쟁을 피한 백성','광해군의 중립',1,T('O',0)),
('08','갇힌 인목 대비','영창 대군',0,T('I',1)),('09','서인들의 모임','이를 핑계',0,{}),('10','인조반정','광해군을 몰아낸',0,{}),('11','쫓겨나는 광해군','광해군을 몰아낸',1,gwa),
('12','인조 즉위','광해군은 중립',1,{}),('13','명을 받드는 조정','명나라는 부모',0,{}),('14','친명배금','명과는 친하고',0,T('O',1)),
('15','가도의 모문룡','명나라 장수',1,{}),('16','정묘호란','천육백이십칠',0,T('M',0)),('17','용골산성 정봉수','용골산성',1,T('E',0)),('18','의주의 이립','용골산성',1,T('E',1)),
('19','형제 관계','형제 관계',0,T('M',0)),('20','청나라','힘 커진 후금은',1,hong),('21','청의 요구','임금과 신하',0,T('M',1)),
('22','주화론 최명길','화해하자',1,T('J',0)),('23','주전론 김상헌','끝까지 싸우자',0,T('J',1)),('24','병자호란','천육백삼십육',1,T('M',1)),
('25','남한산성으로','인조는 남한산성',0,namhan),('26','남한산성의 겨울','인조는 남한산성',0,sudae),('27','청나라의 대포','병자호란 남한산성',1,hbg),
('28','삼전도의 항복','삼전도에 내려와',0,sam),('29','우는 신하들','삼전도에 내려와',1,sam),('30','끌려가는 사람들','소현 세자',1,{}),
('31','효종','돌아온 봉림',0,hyo),('32','효종과 송시열','송시열과',1,song),('33','북벌 준비','효종은 북벌',1,T('B',0)),
('34','나선 정벌','청나라의 부탁',1,{}),('35','조총 부대','조총 부대',1,gun),('36','만동묘','조선 중화주의',0,song),
('37','청에 간 연행사','청에 가는',0,{}),('38','북학론','청의 좋은',1,T('B',1)),('39','백두산정계비','숙종 때',0,{}),
('40','독도와 안용복','안용복은',1,dok),('41','일본에 간 안용복','안용복은',1,any_),('42','오군영','훈련도감',0,T('G',-1)),
('43','비변사','전쟁 때 힘이',1,bib),('44','텅 빈 의정부','의정부와',1,T('V',1)),('45','평화로운 아침','세상 흐름',1,{}),
]
S={k:(t,next(l for l in L if l.startswith(p)),[f'{k}_{f}',f'{k}_{1-f}'],c) for k,t,p,f,c in D}
S['40']=S['40'][:2]+(['40_n1','40_n2','40_n0','40_n3'],)+S['40'][3:] # 조선 옷으로 다시 그린 그림
if __name__=='__main__':
    O='/mnt/project-files/hanguksa1/songs_v2/15/화면/';os.makedirs(O,exist_ok=True);only=sys.argv[1:];SC=[]
    for k,(t,l,c,cd) in S.items():
        if not os.path.exists(M+c[0]+'.webp'): print('없음',c[0]);continue
        SC.append([k,t,l,len(c)])
        if only and k not in only: continue
        make(M+c[0]+'.webp',O+k+'.jpg',l,bright=1.15,**cd)
        Image.open(O+k+'.jpg').resize((1280,720),Image.LANCZOS).save(f'{P}{k}_r.webp',quality=80)
        for i,x in enumerate(c): Image.open(M+x+'.webp').convert('RGB').resize((960,538),Image.LANCZOS).save(f'{P}{k}_{i}.webp',quality=78)
    json.dump({k:v[2] for k,v in S.items()},open('candidates.json','w'),indent=0);json.dump(SC,open('picker/sc.json','w'),ensure_ascii=False)
    t=open('../01/picker/index.html').read()
    a=t.index('const SC=');b=t.index('const SHOW=')
    t=t[:a]+'const SC='+json.dumps([[k,f'{n} · {l}'] for k,n,l,c in SC],ensure_ascii=False)+';\nconst NN='+json.dumps({k:c for k,n,l,c in SC})+';\n'+t[b:]
    t=t.replace('picks/s01new','picks/s15new').replace("'01-'+n","'15-'+n").replace('한국사1 01곡 선사 시대와 고조선','한국사1 15곡 광해군과 호란').replace('01곡 선사 시대와 고조선','15곡 광해군과 호란').replace('한국사1 01곡','한국사1 15곡').replace('장면 20개','장면 45개')
    open('picker/index.html','w').write(t)
    # 한 파일로 묶기(그림을 페이지 안에 넣음): picker/one.html
    import base64,glob
    D={os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(P+'*.webp'))}
    t=t.replace("'img/'+n+'_r.webp'","IMG[n+'_r']").replace("'img/'+n+'_'+i+'.webp'","IMG[n+'_'+i]").replace('const SC=','const IMG='+json.dumps(D)+';\nconst SC=',1)
    open('picker/one.html','w').write(t)
