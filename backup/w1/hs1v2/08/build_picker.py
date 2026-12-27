# 08곡 추천 화면(자료+자막) 37장 + 고르기 후보 webp + picker/index.html. 카드·틀은 01과 같다.
import json,os,sys
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'../01')
from card import make
M='/tmp/w/mj/h08_';P='picker/img/';os.makedirs(P,exist_ok=True);R='relics/'
# 번호: (제목, 가사, 후보들(첫째=추천), 카드)
# 후보 이름은 scenes_08의 번호_그림번호(s는 다시 그린 것)
A4=lambda k,*n:[f'{k}_{i}' for i in (n or (0,1,2,3))]
S={
'01':('송나라와 가까이','송나라와 가까이, 거란은 멀리하자',A4('01s',1,3,0,2),dict(rel=R+'ship.jpg',name='고려 배 무늬 청동 거울',cap='사진 SpeakingArch · CC BY-SA 4.0',w=400)),
'02':('거란이 내려오다','화가 난 거란이 고려로 내려왔네',A4('02'),dict(rel=R+'khitan.jpg',kind='무덤 벽화',name='거란 사람들',cap='사진 BabelStone · CC BY-SA 3.0',w=400)),
'03':('서희의 담판','소손녕 앞에 당당히 앉은 서희',A4('03r'),{}),
'04':('고구려를 이은 나라','고구려를 이은 나라가 바로 고려다',A4('04s',1,0,3,2),{}),
'05':('강동 6주','말로 얻은 강동 육주, 싸움 없이 이겼네',A4('05s',0,2,1,3),dict(table=('거란의 세 번 침입',['1차: 서희, 강동 6주','2차: 현종의 나주 피란','3차: 강감찬, 귀주 대첩'],0,'출처: 고려사'))),
'06':('현종의 피란','두 번째 거란에 현종은 나주로',A4('06'),{}),
'07':('백성을 만난 현종','두 번째 거란에 현종은 나주로',A4('07s',0,2,3,1),{}),
'08':('강감찬의 준비','세 번째 거란엔 강감찬의 귀주 대첩',A4('08',0,1,3),{}),
'09':('귀주 대첩 (썸네일 후보)','강감찬은 귀주 대첩',A4('09',2,0,1,3),{}),
'10':('귀주 벌판','세 번째 거란엔 강감찬의 귀주 대첩',A4('10'),dict(rel=R+'gwiju.jpg',kind='기록화',name='귀주 대첩 기록화',cap='전쟁기념관 · 공공누리 1유형',w=430)),
'11':('돌아온 강감찬','강감찬은 귀주 대첩',A4('11',2,0,1,3),dict(rel=R+'nakseong.jpg',kind='실제 유적',name='낙성대 삼층석탑',cap='사진 Dreamline91 · CC BY-SA 4.0',w=330,h=430)),
'12':('천리장성','압록강에서 동해까지 천리장성',A4('12'),{}),
'13':('윤관 (썸네일 후보)','윤관은 별무반, 동북 구성',A4('13'),{}),
'14':('말 잘 타는 여진','말 잘 타는 여진이 힘을 키우자',A4('14'),{}),
'15':('별무반을 만들다','윤관이 만든 부대 별무반',A4('15'),dict(table=('별무반',['신기군: 말 타는 부대','신보군: 걷는 부대','항마군: 스님 부대'],0,'출처: 고려사'))),
'16':('신기군과 신보군','신기군은 말 타고, 신보군은 걷고',A4('16'),dict(table=('별무반',['신기군: 말 타는 부대','신보군: 걷는 부대','항마군: 스님 부대'],1,'출처: 고려사'))),
'17':('항마군','스님들은 항마군, 다 함께 나섰네',A4('17'),dict(table=('별무반',['신기군: 말 타는 부대','신보군: 걷는 부대','항마군: 스님 부대'],2,'출처: 고려사'))),
'18':('동북 9성을 쌓다','여진을 몰아내고 동북 구성 쌓았지만',A4('18'),dict(rel=R+'cheokgyeong.jpg',kind='옛 그림',name='척경입비도',cap='북관유적도첩 · 퍼블릭 도메인',w=330,h=430)),
'19':('다시 돌려주다','지키기 어려워 다시 돌려주었지',A4('19',2,0,1,3),{}),
'20':('금을 세운 여진','여진이 금을 세워 임금으로 섬기라 해',A4('20',0,3,1,2),{}),
'21':('임금으로 섬기라','금나라의 군신 관계 받아들이고',A4('21',3,0,2,1),{}),
'22':('왕실과 결혼하는 문벌','왕실과 결혼하며 힘을 키운 문벌',A4('22'),{}),
'23':('음서와 공음전','시험 없이 음서, 땅은 물려줘 공음전',A4('23s',3,1,2)+A4('23',2),dict(table=('문벌의 힘',['음서: 시험 없이 관리로','공음전: 물려주는 땅','왕실과 결혼'],1,'출처: 고려사'))),
'24':('이자겸의 권세','대표 집안 경원 이씨, 왕의 장인 이자겸',A4('24',3,1),{}),
'25':('이자겸의 난','인종이 막으려 하자 척준경과 난을 일으켜',A4('25'),{}),
'26':('인종 (썸네일 후보)','궁궐은 불에 타고 왕의 힘은 흔들려',A4('26'),{}),
'27':('척준경이 돌아서다','척준경이 돌아서서 이자겸이 쫓겨났네',A4('27s',1,0,2)+A4('27',1),{}),
'28':('서경은 좋은 땅','풍수지리 내세워 서경이 좋은 땅',A4('28',2,0,1),dict(table=('서경 천도 운동',['묘청·정지상: 서경파','풍수지리, 금나라 정벌','김부식: 개경파, 진압'],0,'출처: 고려사'))),
'29':('황제라 부르자','황제라 부르자, 금나라를 정벌하자',A4('29'),dict(table=('서경 천도 운동',['묘청·정지상: 서경파','풍수지리, 금나라 정벌','김부식: 개경파, 진압'],1,'출처: 고려사'))),
'30':('김부식의 진압','개경의 김부식이 군대로 진압했네',A4('30',1,3,0,2),dict(table=('서경 천도 운동',['묘청·정지상: 서경파','풍수지리, 금나라 정벌','김부식: 개경파, 진압'],2,'출처: 고려사'))),
'31':('삼국사기','김부식이 쓴 책은 삼국사기',A4('31'),dict(rel=R+'samguk.jpg',name='삼국사기 (국보)',cap='국가유산청 · 공공누리 1유형',w=430)),
'32':('사학 12도와 관학','최충의 학교부터 사학 십이도',A4('32',1,3),{}),
'33':('의천의 천태종','대각 국사 의천이 연 천태종',A4('33',2,3,0,1),dict(rel=R+'uicheon.jpg',kind='초상화',name='대각국사 의천 진영',cap='퍼블릭 도메인',w=330,h=430)),
'34':('교장을 펴내다','불교 책 모아서 교장을 펴냈네',A4('34',3,0,1,2),{}),
'35':('안동 이천동 석불','큰 바위에 새긴 안동 이천동 석불',A4('35',1,2,0,3),dict(rel=R+'icheon.jpg',kind='실제 유적',name='안동 이천동 석불',cap='사진 Robert at Picasa · CC BY 3.0',w=330,h=430)),
'36':('벽란도의 아라비아 상인','벽란도엔 저 멀리 아라비아 상인',A4('36',2,0,1),{}),
'37':('말을 건네면 문이 열린다','힘보다 먼저 말을 건네면',A4('37',1,0,3,2),{})
}
if __name__=='__main__':
    O='/mnt/project-files/hanguksa1/songs_v2/08/화면/';os.makedirs(O,exist_ok=True);only=sys.argv[1:];SC=[]
    for k,(t,l,c,cd) in S.items():
        if not os.path.exists(M+c[0]+'.png'): print('없음',c[0]);continue
        SC.append([k,t,l,len(c)])
        if only and k not in only: continue
        make(M+c[0]+'.png',O+k+'.jpg',l,bright=1.15,**cd)
        Image.open(O+k+'.jpg').resize((1280,720),Image.LANCZOS).save(f'{P}{k}_r.webp',quality=80)
        for i,x in enumerate(c): Image.open(M+x+'.png').convert('RGB').resize((960,538),Image.LANCZOS).save(f'{P}{k}_{i}.webp',quality=78)
    json.dump({k:v[2] for k,v in S.items()},open('candidates.json','w'),indent=0);json.dump(SC,open('picker/sc.json','w'),ensure_ascii=False)
    t=open('../01/picker/index.html').read()
    a=t.index('const SC=');b=t.index('const SHOW=')
    t=t[:a]+'const SC='+json.dumps([[k,f'{n} · {l}'] for k,n,l,c in SC],ensure_ascii=False)+';\nconst NN='+json.dumps({k:c for k,n,l,c in SC})+';\n'+t[b:]
    t=t.replace('picks/s01new','picks/s08new').replace("'01-'+n","'08-'+n").replace('한국사1 01곡 선사 시대와 고조선','한국사1 08곡 거란·여진과 문벌').replace('01곡 선사 시대와 고조선','08곡 거란·여진과 문벌').replace('한국사1 01곡','한국사1 08곡').replace('장면 20개','장면 37개')
    open('picker/index.html','w').write(t)
    # 한 파일로 묶기(그림을 페이지 안에 넣음): picker/one.html
    import base64,glob
    D={os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(P+'*.webp'))}
    t=t.replace("'img/'+n+'_r.webp'","IMG[n+'_r']").replace("'img/'+n+'_'+i+'.webp'","IMG[n+'_'+i]").replace('const SC=','const IMG='+json.dumps(D)+';\nconst SC=',1)
    open('picker/one.html','w').write(t)
