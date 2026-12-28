# 17곡 추천 화면(자료+자막) 46장 + 고르기 후보 webp + picker/index.html. 카드·틀은 01과 같다. 그림: /tmp/w/fl17/NN_0·1.webp
import json,os,sys
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'../01')
from card import make
M='/tmp/w/fl17/';P='picker/img/';os.makedirs(P,exist_ok=True);R='relics/'
H='출처: 한국민족문화대백과'
PD='퍼블릭 도메인'
TT={
'S':('세도 정치',['순조, 헌종, 철종 60여 년','안동 김씨, 풍양 조씨','비변사를 차지']),
'T':('무너진 삼정',['전정: 땅에 매긴 세금','군정: 군대 대신 내는 베','환곡: 빌려준 곡식, 가장 심함']),
'G':('군정의 잘못',['황구첨정: 어린아이에게','백골징포: 죽은 사람에게']),
'H':('홍경래의 난 (1811)',['까닭: 평안도 차별','농민, 광산 일꾼이 함께','청천강 북쪽 차지','정주성에서 끝남']),
'J':('임술 농민 봉기 (1862)',['백낙신의 수탈','진주 유계춘이 앞장','전국으로 퍼짐']),
'A':('나라의 대책',['안핵사 박규수를 보냄','삼정이정청을 세움 (곧 없어짐)']),
'Y':('백성의 희망',['정감록: 새 세상이 온다','미륵 신앙: 미륵이 구한다']),
'D':('동학',['최제우: 시천주','최시형: 동경대전, 용담유사']),
'C':('천주교 (서학)',['모두가 평등하다','조상 제사 거부로 박해']),
}
T=lambda k,n:dict(table=(TT[k][0],TT[k][1],n,H))
X=lambda f,name,cap,**k:dict(rel=R+f+'.jpg',name=name,cap=cap,**({'w':400}|k))
cheol=X('cheol','철종 어진',PD,w=300,h=410)
bib=X('bibg','비변사계회도',PD)
jyy=X('jyy','정약용 초상',PD,w=250,h=430)
mok=X('mok','목민심서 (정약용)','CC BY-SA 3.0')
gmc=X('gmc','공명첩 (이름을 비운 벼슬 문서)','사진 Piotrus · CC BY-SA 3.0')
hong=X('hong','순무영진도 (정주성 싸움)',PD,w=210,h=440)
jin1=X('jin1','진주성','사진 Bernard Gagnon · CC0',kind='실제 유적')
jin2=X('jin2','진주성 공북문','사진 Bernard Gagnon · CC0',kind='실제 유적')
pgs=X('pgs','박규수 초상',PD,w=290,h=440)
mir=X('mir','관촉사 석조 미륵보살 입상','사진 Onlyfortruth · CC BY-SA 4.0',w=250,h=440)
jeu=X('jeu','최제우 초상',PD,w=260,h=440)
sih=X('sih','최시형 사진',PD,w=260,h=440)
dkdj=X('dkdj','동경대전','CC BY 4.0')
L=[l.strip() for l in open('lyrics_17.txt') if l.strip() and l[0]!='[']
# 번호, 제목, 가사 줄 앞부분, 첫째 추천, 카드
D=[
('01','순조 즉위','정조가',1,{}),('02','세 임금의 시대','순조, 헌종',0,cheol),('03','왕비 집안','왕비 집안',0,T('S',1)),('04','권력을 쥔 집안','권력을',1,T('S',-1)),('05','비변사','나랏일 정하는',0,bib),('06','벼슬 팔기','돈 받고',1,gmc),
('07','우는 백성','세도 정치',0,{}),('08','전정','땅에 매긴',1,T('T',0)),('09','군정','군대 대신',0,T('T',1)),('10','환곡','곡식 빌려주는',1,T('T',2)),('11','휘는 등골','가장 심한',0,T('T',2)),('12','고향을 떠나다','고향 떠나',0,{}),('13','산속의 화전','고향 떠나',0,{}),
('14','황구첨정','어린아이 군포',0,T('G',0)),('15','백골징포','백골에게',0,T('G',1)),('16','정약용','정약용이',1,jyy),('17','애절양','애절양',0,mok),
('18','평안도 차별','평안도 사람들은',0,T('H',0)),('19','홍경래','차별에 화가',1,T('H',0)),('20','광산 일꾼','가난한',0,T('H',1)),('21','봉기의 밤','천팔백십일',1,T('H',-1)),('22','청천강 북쪽','청천강 북쪽',1,T('H',2)),
('23','정주성','정주성에',1,hong),('24','무너지는 성벽','다섯 달쯤',1,T('H',3)),('25','남은 꽃','다섯 달쯤',0,{}),
('26','백낙신','경상도 병사',0,T('J',0)),('27','유계춘','유계춘이',1,T('J',1)),('28','진주로','천팔백육십이',1,jin1),('29','장부를 태우다','임술 농민',1,jin2),('30','온 나라로','전국으로',1,T('J',2)),
('31','안핵사 박규수','나라에서',0,pgs),('32','삼정이정청','삼정 바로잡자고',1,T('A',1)),('33','없어진 삼정이정청','얼마 못 가',0,T('A',1)),
('34','정감록','새 세상',0,T('Y',0)),('35','미륵 신앙','미륵님이',1,mir),('36','최제우','경주의',0,jeu),('37','시천주','모두가 한울님',0,T('D',0)),('38','최시형','최시형이',0,sih),('39','퍼지는 동학','사람은 다',1,dkdj),
('40','서학','서양 학문',1,{}),('41','천주교','하느님 앞에서는',1,T('C',0)),('42','제사 거부','조상 제사',0,T('C',1)),('43','신유박해','신유년에',1,T('C',1)),
('44','용기 있는 한마디','잘못된 걸',1,{}),('45','세상을 바꾸는 손','작은 목소리',0,{}),('46','홍경래의 난 (썸네일 후보)','천팔백십일',0,{}),
]
S={k:(t,next(l for l in L if l.startswith(p)),[f'{k}_{f}',f'{k}_{1-f}'],c) for k,t,p,f,c in D}
if __name__=='__main__':
    O='/mnt/project-files/hanguksa1/songs_v2/17/화면/';os.makedirs(O,exist_ok=True);only=sys.argv[1:];SC=[]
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
    t=t.replace('picks/s01new','picks/s17new').replace("'01-'+n","'17-'+n").replace('한국사1 01곡 선사 시대와 고조선','한국사1 17곡 세도 정치와 농민 봉기').replace('01곡 선사 시대와 고조선','17곡 세도 정치와 농민 봉기').replace('한국사1 01곡','한국사1 17곡').replace('장면 20개','장면 46개')
    open('picker/index.html','w').write(t)
    # 한 파일로 묶기(그림을 페이지 안에 넣음): picker/one.html
    import base64,glob
    D={os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(P+'*.webp'))}
    t=t.replace("'img/'+n+'_r.webp'","IMG[n+'_r']").replace("'img/'+n+'_'+i+'.webp'","IMG[n+'_'+i]").replace('const SC=','const IMG='+json.dumps(D)+';\nconst SC=',1)
    open('picker/one.html','w').write(t)
