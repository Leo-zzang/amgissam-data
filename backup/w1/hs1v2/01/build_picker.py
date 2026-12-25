# 추천 화면(자료+자막) 20장 + 고르기 후보 webp + picker/index.html
import json,os,subprocess
from PIL import Image
from card import make
M='/tmp/w/mj/';P='picker/img/';os.makedirs(P,exist_ok=True)
D='/tmp/claude-tool-results/5c25a065-d4ab-530d-9c52-3279efbd2e2b/mcp-claude-in-chrome-blob-1798211'
for a,b,box in [('124065-wq73xr-abf266e2','09_spindle',(360,150,1200,610)),('150860-cowa05-22b17bd8','05_quern',(240,170,1330,640))]:
    if os.path.exists(D+a+'.jpg'): Image.open(D+a+'.jpg').crop(box).save('relics/'+b+'.jpg',quality=94)
a=Image.open('relics/12_dagger.jpg');b=Image.open('relics/12_mirror.jpg').convert('RGB')
R='relics/'
# 번호: (제목, 가사, 후보들(첫째=추천), 카드)
S={
'01':('인트로','뗀석기, 간석기, 청동기! 고조선까지 가 보자!',['01_2','01_0','01_1'],{}),
'02':('뗀석기 주먹도끼','구석기는 돌을 깨뜨린 뗀석기',['02c_2','02c_3','02c_0'],dict(rel=R+'02_handaxe.jpg',name='주먹도끼',cap='연천 전곡리 · CC BY-SA 4.0')),
'03':('슴베찌르개','슴베찌르개는 창끝에 꽂고',['03_0','03_2','03_1'],dict(rel=R+'03_tanged.jpg',name='슴베찌르개',cap='국립중앙박물관 · 사진 Ismoon · CC BY-SA 4.0',w=520)),
'04':('동굴과 막집, 이동 생활','동굴과 막집, 먹이 따라 이동 생활',['04_1','04_0','04_3','04_2'],{}),
'05':('갈돌과 갈판','갈돌과 갈판으로 곡식 갈고',['05_3','05_2'],dict(rel=R+'05_quern.jpg',name='갈돌과 갈판',cap='한성백제박물관 · CC0',w=500)),
'06':('빗살무늬 토기','빗살무늬 토기에 담아 두고',['06r_0'],dict(rel=R+'06_comb.jpg',name='빗살무늬 토기',cap='국립중앙박물관 · 공공누리 1유형',w=440)),
'07':('농경과 목축','농경과 목축을 시작했지',['07e_3','07e_1','07e_0'],{}),
'08':('움집, 정착 생활','강가에 움집 짓고 머물러 살며',['08g_3','08g_1','08g_0'],dict(rel=R+'08_amsadong.jpg',name='서울 암사동 움집',cap='복원 · 사진 G41rn8 · CC BY-SA 4.0',kind='실제 유적',w=560)),
'09':('가락바퀴, 평등 사회','구석기도 신석기도 평등 사회',['09e_2','09e_3','09e_1'],dict(rel=R+'09_spindle.jpg',name='가락바퀴',cap='국립중앙박물관 · 공공누리 1유형',w=360,h=150)),
'10':('빈부와 계급','빈부가 생기고 계급이 생겨',['10e_2','10e_0','10e_3'],{}),
'11':('고인돌','고인돌은 지배자의 무덤',['11b_0','11b_1','11b_2'],dict(rel=R+'11_dolmen.jpg',name='탁자식 고인돌',cap='인천 강화 · CC BY-SA 4.0',kind='실제 유적',w=330,h=240)),
'12':('군장, 청동 검과 거울','군장은 청동 검과 청동 거울',['12_3','12_2','12_1'],dict(rel='relics/12_both.jpg',name='비파형 동검 · 청동 거울',cap='국립중앙박물관 · CC BY-SA 4.0',h=420)),
'13':('반달 돌칼, 민무늬 토기','반달 돌칼로 벼 이삭 따고',['13_0','13b_0','13b_1'],dict(rel=R+'13_knife.jpg',name='반달 돌칼',cap='부여 송국리 · 공공누리 1유형',w=420,h=330)),
'14':('환웅과 풍백·우사·운사','풍백 우사 운사는 농경 사회',['14f_1','14f_0','14f_3'],{}),
'15':('곰과 호랑이','곰은 사람 되고 호랑이는 떠나고',['15_2','15_0','15_3'],{}),
'16':('단군왕검, 제정일치','단군왕검은 제사장이자 왕, 제정일치',['16_0','16_3','16_1','16_2'],{}),
'17':('상·대부·장군, 연과 대립','왕 아래에 상, 대부, 장군',['17_1','17_2'],dict(rel=R+'18_mingdao.jpg',name='명도전',cap='중국 연 화폐 · 사진 Davidhartill · CC BY-SA 3.0',w=400,h=230)),
'18':('위만의 철기와 중계 무역','위만은 철기와 중계 무역',['18b_0','18b_3','18b_2','18b_1'],dict(table=('위만의 고조선',['준왕을 몰아내고 왕이 됨','철기 문화 본격 수용','한과 진 사이 중계 무역'],2,'출처: 사기, 위략'))),
'19':('8조법','다치게 하면 곡식으로 갚고',['19_1','19_0','19_2','19_3'],dict(table=('8조법',['사람을 죽이면 → 사형','다치게 하면 → 곡식으로 배상','도둑질하면 → 노비','용서받으려면 → 50만 전'],1,'출처: 한서 지리지'))),
'20':('왕검성 함락','기원전 백팔 년, 왕검성이 무너지고',['20b_2','20b_1','20b_3'],{}),
}
h=600;d2=a.convert('RGB').resize((round(a.width*h/a.height),h));m2=b.resize((round(b.width*360/b.height),360))
B=Image.new('RGB',(d2.width+m2.width+20,h),'#FFFDF5');B.paste(d2,(0,0));B.paste(m2,(d2.width+20,120));B.save('relics/12_both.jpg',quality=93)
O='/mnt/project-files/hanguksa1/songs_v2/01/화면/';os.makedirs(O,exist_ok=True)
import sys
only=sys.argv[1:]
SC=[]
for k,(t,l,c,cd) in S.items():
    if not os.path.exists(M+c[0]+'.png'): print('없음',c[0]);continue
    SC.append([k,t,l,len(c)])
    if only and k not in only: continue
    f=f'{O}{k}.jpg';make(M+c[0]+'.png',f,l,bright=1.15,**cd)
    Image.open(f).resize((1280,720),Image.LANCZOS).save(f'{P}{k}_r.webp',quality=80)
    for i,x in enumerate(c): Image.open(M+x+'.png').convert('RGB').resize((960,538),Image.LANCZOS).save(f'{P}{k}_{i}.webp',quality=78)
json.dump({k:v[2] for k,v in S.items()},open('candidates.json','w'),indent=0)
json.dump(SC,open('picker/sc.json','w'),ensure_ascii=False)
