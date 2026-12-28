# 19곡 추천 화면(자료+자막) 50장 + 고르기 후보 webp + picker/index.html. 카드·틀은 01과 같다. 그림: /tmp/w/fl19/NN_0·1.webp
import json,os,sys
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'../01')
from card import make
M='/tmp/w/fl19/';P='picker/img/';os.makedirs(P,exist_ok=True);R='relics/'
H='출처: 한국민족문화대백과'
PD='퍼블릭 도메인'
TT={
'A':('흥선 대원군의 개혁',['세도 가문을 내보냄','비변사를 없앰','의정부, 삼군부 되살림','대전회통을 펴냄']),
'S':('서원 정리',['만동묘 철폐','서원 47곳만 남김','백성 환영, 유생 반발']),
'T':('세금 개혁',['호포제: 양반도 군포','사창제: 마을이 곡식 관리','숨겨 둔 땅 찾아냄']),
'K':('경복궁 중건',['원납전: 억지로 걷은 돈','당백전: 물건값이 오름','백성을 공사에 부름']),
'B':('1866년 (병인년)',['병인박해: 천주교 탄압','제너럴셔먼호: 미국 배','병인양요: 프랑스 침략']),
'F':('병인양요',['한성근: 문수산성','양헌수: 정족산성에서 승리','외규장각 의궤를 빼앗김']),
'O':('오페르트 사건 (1868)',['독일 상인 오페르트','남연군 묘 도굴 실패']),
'M':('신미양요 (1871)',['미국이 강화도 침략','어재연: 광성보','수자기를 빼앗김']),
'C':('척화비 (1871)',['서양과 화친하지 않는다','통상 수교 거부']),
'L':('대원군 개혁의 두 얼굴',['좋은 점: 백성 부담 줄임','한계: 왕권 강화가 목적']),
}
T=lambda k,n:dict(table=(TT[k][0],TT[k][1],n,H))
X=lambda f,name,cap,**k:dict(rel=R+f+'.jpg',name=name,cap=cap,**({'w':400}|k))
KG='한국학중앙연구원 · 공공누리 1유형'
ST='실제 유적'
dwg=X('dwg','흥선 대원군 초상',PD,w=250,h=430)
bib=X('bib','비변사계회도',PD)
hoe=X('hoe','대전회통',KG)
samg=X('samg','삼군부 총무당','사진 오모군 · CC BY 4.0',kind=ST)
seo=X('seowon','도산 서원','사진 Steve46814 · CC BY-SA 3.0',kind=ST,w=520)
gbg=X('gbg','옛 경복궁 (1894)',PD,kind='옛 사진')
dang=X('dang','당백전','국립중앙박물관 · 공공누리 1유형')
pgs=X('pgs','박규수 초상',PD,w=280,h=420)
fr=X('fr','강화도의 프랑스군',PD,kind='옛 그림')
jeong=X('jeong','정족산성','사진 Jjw · CC BY-SA 4.0',kind=ST,w=290,h=430)
oeg=X('oegyu','외규장각 (복원)','사진 Mobius6 · CC BY-SA 4.0',kind=ST)
uig=X('uig','의궤 (진찬의궤)',KG,w=260,h=420)
opp=X('opp','오페르트',PD,w=330,h=370,kind='옛 그림')
colo=X('colo','미국 배 콜로라도호',PD,kind='옛 사진')
gwang=X('gwang','광성보','사진 HyeonChangu · CC BY-SA 4.0',kind=ST)
suja=X('suja','빼앗긴 수자기 (1871)',PD,kind='옛 사진')
chuk=X('chuk','척화비 (경주)','사진 Eggmoon · CC BY-SA 3.0',w=280,h=420)
jeol=X('jeol','절두산 순교 성지','사진 Matthew Smith · CC BY-SA 3.0',kind=ST)
L=[l.strip() for l in open('lyrics_19.txt') if l.strip() and l[0]!='[']
# 번호, 제목, 가사 줄 앞부분, 첫째 추천, 카드
D=[
('01','고종 즉위','열두 살',0,{}),('02','흥선 대원군','아버지 흥선',0,dwg),('03','떠나는 세도 가문','안동 김씨',0,T('A',0)),('04','고른 인재','능력 있는',0,{}),('05','비변사를 닫다','힘세던',0,bib),('06','의정부와 삼군부','의정부와',0,samg),
('07','대전회통','법을 새로',0,hoe),('08','만동묘 철폐','만동묘',0,T('S',0)),('09','서원 철폐','서원은 마흔',0,T('S',1)),('10','유생의 반발','백성은 좋아',0,T('S',2)),('11','서원의 잘못','세금 안 내던',0,{}),('12','남은 서원','서원은 마흔',0,seo),
('13','양반도 군포','호포제로',0,T('T',0)),('14','호포제','호포제로',0,T('T',0)),('15','사창제','환곡 대신',0,T('T',1)),('16','숨겨 둔 땅','숨겨 둔',0,T('T',2)),
('17','불탄 경복궁 터','임진왜란 때',0,{}),('18','경복궁 중건','경복궁 다시',0,T('K',-1)),('19','공사를 이끌다','왕실 위엄',0,{}),('20','돌 나르기','왕실 위엄',0,{}),('21','원납전','스스로',0,T('K',0)),('22','당백전 만들기','한 닢에',0,dang),('23','백 닢 값','한 닢에',0,T('K',1)),('24','오르는 물건값','물건값이',0,T('K',1)),('25','불려 가는 백성','물건값이',0,T('K',2)),('26','묘지 나무','양반 묘지',0,{}),('27','완성된 경복궁','경복궁 다시',0,gbg),
('28','숨은 신자','프랑스 신부',0,T('B',0)),('29','절두산','천팔백육십육년',0,jeol),('30','숨은 신자','프랑스 신부',0,T('B',0)),('31','제너럴셔먼호','평양에 온',0,T('B',1)),('32','박규수','박규수와',0,pgs),('33','프랑스 함대','프랑스가',0,fr),('34','강화도의 프랑스군 (옛 그림)','이게 바로',0,{}),
('35','문수산성 한성근','문수산성',0,T('F',0)),('36','밤에 건너는 양헌수','정족산성',0,T('F',1)),('37','정족산성 승리','정족산성',0,jeong),('38','빼앗긴 의궤','물러가며',0,oeg),('39','의궤','물러가며',0,uig),
('40','오페르트 (옛 그림)','천팔백육십팔년',0,T('O',0)),('41','도망가는 오페르트','남연군 묘',0,T('O',1)),('42','화난 대원군','대원군의 화',0,{}),
('43','미국 함대','천팔백칠십일년',0,colo),('44','어재연','광성보의',0,gwang),('45','수자기','장군의 깃발',0,suja),
('46','척화비','종로와',0,chuk),('47','바닷가 척화비','싸우지 않으면',0,T('C',0)),('48','닫힌 나라 문','나라 문을',0,T('C',1)),('49','배우는 내일','지킬 것은',0,{}),('50','대원군 (썸네일 후보)','왕의 힘을',0,T('L',1)),
]
G=json.load(open('good.json')) if os.path.exists('good.json') else {} # 미드저니 4장 중 보여 드릴 순서
S={k:(t,next(l for l in L if l.startswith(p)),[f'{k}_{i}' for i in (G.get(k) or ([f,1-f] if False else [0,1,2,3]))],c) for k,t,p,f,c in D}
if __name__=='__main__':
    O='/mnt/project-files/hanguksa1/songs_v2/19/화면/';os.makedirs(O,exist_ok=True);only=sys.argv[1:];SC=[]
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
    t=t.replace('picks/s01new','picks/s19new').replace("'01-'+n","'19-'+n").replace('한국사1 01곡 선사 시대와 고조선','한국사1 19곡 흥선 대원군').replace('01곡 선사 시대와 고조선','19곡 흥선 대원군').replace('한국사1 01곡','한국사1 19곡').replace('장면 20개','장면 '+str(len(SC))+'개')
    open('picker/index.html','w').write(t)
    # 한 파일로 묶기(그림을 페이지 안에 넣음): picker/one.html
    import base64,glob
    D={os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(P+'*.webp'))}
    t=t.replace("'img/'+n+'_r.webp'","IMG[n+'_r']").replace("'img/'+n+'_'+i+'.webp'","IMG[n+'_'+i]").replace('const SC=','const IMG='+json.dumps(D)+';\nconst SC=',1)
    open('picker/one.html','w').write(t)
