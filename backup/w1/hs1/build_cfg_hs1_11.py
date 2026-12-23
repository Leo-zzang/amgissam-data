# 고1 한국사1 11곡 롱폼 cfg (Suno aligned_lyrics, 스튜디오 내보내기 46c3200c-9366-457f-96a9-539f1757ae5a + 교훈 연장 4c4be5be→내보내기 1f720476 = aud/shs1_11.mp3)
# 그림 picks_s11.json(형님 12-15), 맨 위 연대표 (yr/ev + tlx)
import json
AL=json.load(open('al_hs1_09_11.json'))['46c3200c'][1]
END=194.4  # '시험 전에'(194.54~) 앞 = 교훈 연장 시작점(continue_at 194.52)
AL2=[]
for a,b,t in AL:
    t=t.replace('\n',' ').strip()
    if AL2 and AL2[-1][2]==t and a-AL2[-1][1]<1.0: AL2[-1][1]=b; continue
    AL2.append([a,b,t])
AL=[x for x in AL2 if x[0]<END-0.05]
lines=[]
for i,(a,b,t) in enumerate(AL):
    nxt=AL[i+1][0] if i+1<len(AL) else END
    lines.append({'t0':round(max(a-0.15,0.4),2),'t1':round(min(max(b+0.6,a+1.6),nxt-0.2,END),2),'text':t})
# (시작, 그림, 연도, 연대표 설명)
S=[(0,'11-01_3','',''),(8.8,'11-02_0','',''),(15.2,'11-03_3','',''),(19.8,'11-04_1','',''),(28.3,'11-05_3','',''),
 (35.3,'11-06_3','',''),(49.2,'11-07_1','',''),(56.2,'11-08_0','',''),(63.3,'11-09_3','',''),(74.1,'11-10_3','',''),
 (78.6,'11-11_2','',''),(83.3,'11-12_0','',''),(87.8,'11-13_3','',''),(98.1,'11-14_0','1145','삼국사기'),
 (105.0,'11-07_1','',''),(111.9,'11-08_0','',''),(119.7,'11-15_1','1251','팔만대장경'),(124.3,'11-16_3','1377','직지'),
 (128.8,'11-17_1','',''),(133.6,'11-18_2','1443','훈민정음'),(147.4,'11-19_2','',''),(164.4,'11-04_1','',''),
 (175.3,'11-10_3','',''),(184.9,'11-12_0','',''),(189.4,'11-20_0','','')]
TLX=[{'t0':161.3,'y':'1860','e':'동학'}]
# 같은 그림 연속이면 합치기
S2=[]
for s in S:
    if S2 and S2[-1][1]==s[1] and not s[2]: continue
    S2.append(s)
scenes=[]
for t0,k,yr,ev in S2:
    s={'t0':t0,'img':f'img/hs1_11v2/{k}.jpg','yr':yr,'card':None,'gag':''}
    if ev: s['ev']=ev
    scenes.append(s)
C={'dur':END+0.6,'endst':END+0.6,'tag':'www.amgissam.com 암기쌤<br>고1 한국사1 11','kicker':'고1 한국사1 · 11','title':'사상과<br>문화','introEnd':1.25,'scenes':scenes,'tlx':TLX,'lines':lines}
json.dump(C,open('../cfghs1_11.json','w'),ensure_ascii=False,indent=1)
d=[round(scenes[i+1]['t0']-scenes[i]['t0'],1) for i in range(len(scenes)-1)]
print(len(scenes),'scenes',len(lines),'lines','min dur',min(d),d)
import lesson_end; print(lesson_end.fix('../cfghs1_11.json',END,[(0.05,'뿌리가 깊으면 흔들리지 않아'),(2.6,'기본 개념부터 단단하게')],11.5))
