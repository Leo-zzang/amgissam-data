# 16곡 추천 화면(자료+자막) 49장 + 고르기 후보 webp + picker/index.html. 카드·틀은 01과 같다. 그림: /tmp/w/fl16/NN_0·1.webp
import json,os,sys
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'../01')
from card import make
M='/tmp/w/fl16/';P='picker/img/';os.makedirs(P,exist_ok=True);R='relics/'
H='출처: 한국민족문화대백과'
PD='퍼블릭 도메인'
TT={
'Y':('예송 (상복 다툼)',['1차 1659: 서인 1년, 남인 3년','2차 1674: 서인 9개월, 남인 1년']),
'W':('누가 이겼나',['1차 예송: 서인 승','2차 예송: 남인 승']),
'P':('두 붕당의 생각',['서인: 신하의 힘 (신권)','남인: 임금의 힘 (왕권)']),
'H':('세 번의 환국 (숙종)',['경신환국 1680: 서인','기사환국 1689: 남인','갑술환국 1694: 서인']),
'N':('서인이 갈라짐',['노론: 송시열, 세게 벌하자','소론: 윤증, 살살 하자']),
'E':('영조의 탕평',['탕평비를 세움','서원 정리','이조 전랑의 힘 줄이기']),
'G':('영조가 한 일',['균역법: 군포 2필을 1필로','속대전, 동국문헌비고','모진 형벌 없애기, 신문고']),
'J':('정조가 한 일',['규장각, 초계문신제','장용영','수원 화성','대전통편']),
'K':('금난전권 폐지 (1791)',['육의전만 빼고 특권 없앰','작은 상인도 마음껏 장사']),
'S':('규장각 검서관 (서얼 출신)',['이덕무','박제가','유득공']),
}
T=lambda k,n:dict(table=(TT[k][0],TT[k][1],n,H))
X=lambda f,name,cap,**k:dict(rel=R+f+'.jpg',name=name,cap=cap,**({'w':400}|k))
heo=X('heomok','허목 초상 (남인)',PD,w=300,h=390)
song=X('song','송시열 초상 (노론)',PD,w=280,h=410)
yun=X('yunj','윤증 초상 (소론)','장경주 · '+PD,w=290,h=400)
mn=X('mn77','명릉 (숙종과 인현 왕후)','Republic of Korea · CC BY-SA 2.0',kind='실제 유적')
tang=X('tang','탕평비가 있는 비각','사진 Motoko C. K. · CC0',kind='실제 유적')
yj=X('yeongjo','영조 어진','채용신, 조석진 · '+PD,w=250,h=430)
kyu=X('kyu','규장각도','김홍도 · '+PD,w=320,h=400)
juh=X('juham','창덕궁 주합루 (규장각)','사진 Bernard Gagnon · CC0',kind='실제 유적')
geo=X('geo','거중기','사진 잉여빵 · CC BY-SA 3.0')
geo2=X('geo2','거중기 그림',PD,w=270,h=400)
pjg=X('pjg','박제가 초상','나빙 · '+PD,w=250,h=420)
haeng=X('haeng','화성능행도병','김득신 · '+PD,w=200,h=440)
jyy=X('jyy','장용영 본영도형','공공누리 1유형',w=310,h=390)
pal=X('paldal','수원 화성 팔달문','사진 Jpbarrass · '+PD,kind='실제 유적')
jan=X('jangan','수원 화성 장안문','사진 Jpbarrass · '+PD,kind='실제 유적')
ug=X('ug9','화성성역의궤','국립중앙박물관 · 공공누리 1유형')
sado=X('sado','사도 세자의 편지',PD)
L=[l.strip() for l in open('lyrics_16.txt') if l.strip() and l[0]!='[']
# 번호, 제목, 가사 줄 앞부분, 첫째 추천, 카드
D=[
('01','효종의 장례','효종이',0,{}),('02','자의 대비의 상복','자의 대비',1,T('Y',-1)),('03','서인 송시열','서인은 일 년',1,T('P',0)),('04','남인 허목','남인은 삼 년',0,heo),
('05','예송 논쟁','상복 두고',0,T('Y',-1)),('06','상복 줄다리기','예송은 상복',1,T('Y',-1)),('07','이긴 당과 진 당','첫 번째는',1,T('W',-1)),
('08','숙종의 결단','숙종은',1,mn),('09','환국','정권이 휙',1,T('H',-1)),('10','비 오는 날의 잔치','경신환국',1,T('H',0)),('11','쫓겨나는 남인','경신환국',1,T('H',0)),
('12','장희빈과 아들','기사환국',0,T('H',1)),('13','반대하는 송시열','기사환국',1,T('H',1)),('14','왕비가 된 장희빈','기사환국',0,T('H',1)),
('15','쫓겨난 인현 왕후','기사환국',0,{}),('16','돌아온 인현 왕후','갑술환국',0,T('H',2)),('17','장희빈의 눈물','갑술환국',1,T('H',2)),('18','서인 남인 서인','경신, 기사',0,T('H',-1)),
('19','노론과 소론','남인을 어떻게',0,T('N',-1)),('20','노론 송시열','송시열은',1,song),('21','소론 윤증','송시열은',1,yun),('22','한 당이 다 차지','이긴 당이',1,{}),('23','흔들리는 나라','일당 전제화로',1,{}),
('24','영조의 탕평','영조는 치우치지',0,yj),('25','탕평비','성균관 앞에다',1,tang),('26','탕평채','탕평파를',0,T('E',-1)),('27','서원 정리','탕평파를',1,T('E',1)),('28','이조 전랑','이조 전랑 힘',0,T('E',2)),
('29','균역법','군포 두 필',1,T('G',0)),('30','백성을 만난 영조','억울한',0,yj),('31','속대전','속대전',0,T('G',1)),('32','모진 형벌 없애기','모진 형벌',1,T('G',2)),('33','신문고','모진 형벌',0,T('G',2)),
('34','정조 즉위','사도 세자',1,sado),('35','규장각','정조는 규장각',1,kyu),('36','규장각의 밤','규장각에 인재',1,juh),('37','초계문신제','초계문신제라네',1,T('J',0)),
('38','장용영','임금을 지키는',1,jyy),('39','거중기','거중기로',0,geo2),('40','수원 화성','수원에 화성',0,pal),('41','서얼도 뽑다','서얼도',0,T('S',-1)),('42','규장각 검서관','이덕무',0,pjg),
('43','시장','작은 가게',1,T('K',1)),('44','금난전권 폐지','육의전만',1,T('K',0)),('45','대전통편','법을 모아',0,T('J',3)),('46','떠난 정조','하지만 정조가',0,{}),('47','세도 정치','몇몇 집안',1,{}),
('48','한 팀','다투던',1,{}),('49','정조와 화성 (썸네일 후보)','영조 정조',1,haeng),
]
S={k:(t,next(l for l in L if l.startswith(p)),[f'{k}_{f}',f'{k}_{1-f}'],c) for k,t,p,f,c in D}
if __name__=='__main__':
    O='/mnt/project-files/hanguksa1/songs_v2/16/화면/';os.makedirs(O,exist_ok=True);only=sys.argv[1:];SC=[]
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
    t=t.replace('picks/s01new','picks/s16new').replace("'01-'+n","'16-'+n").replace('한국사1 01곡 선사 시대와 고조선','한국사1 16곡 예송·환국과 탕평').replace('01곡 선사 시대와 고조선','16곡 예송·환국과 탕평').replace('한국사1 01곡','한국사1 16곡').replace('장면 20개','장면 49개')
    open('picker/index.html','w').write(t)
    # 한 파일로 묶기(그림을 페이지 안에 넣음): picker/one.html
    import base64,glob
    D={os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(P+'*.webp'))}
    t=t.replace("'img/'+n+'_r.webp'","IMG[n+'_r']").replace("'img/'+n+'_'+i+'.webp'","IMG[n+'_'+i]").replace('const SC=','const IMG='+json.dumps(D)+';\nconst SC=',1)
    open('picker/one.html','w').write(t)
