# 고1 한국사1 09곡 롱폼 cfg (Suno aligned_lyrics, 스튜디오 내보내기 790bb2c9-9131-45cd-b872-90c7b4ebae60 + 교훈 연장 00fdc378→내보내기 59be3c63 = aud/shs1_09.mp3)
# 그림 picks_s09.json(형님 12-15), 맨 위 연대표 (yr/ev + tlx)
import json
AL=json.load(open('al_hs1_09_11.json'))['790bb2c9'][1]
END=209.4  # '시험 전에'(209.47~) 앞 = 교훈 연장 시작점(continue_at 209.52)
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
S=[(0,'09-01_1','',''),(10.9,'09-17_0','',''),(21.4,'09-02_2','',''),(34.5,'09-03_2','',''),
 (49.3,'09-04_1','689','녹읍 폐지'),(56.3,'09-05_3','976','시정 전시과'),(66.3,'09-08_2','',''),
 (83.2,'09-04_1','',''),(89.9,'09-06_1','',''),(94.4,'09-07_3','996','건원중보'),(99.2,'09-08_2','',''),
 (105.0,'09-09_3','',''),(116.3,'09-10_3','',''),(120.8,'09-11_2','',''),
 (132.8,'09-12_2','1750','균역법'),(145.8,'09-13_3','',''),(156.6,'09-14_0','',''),(165.5,'09-15_2','',''),(170.0,'09-16_2','',''),
 (174.5,'09-17_0','1791','신해통공'),(180.5,'09-18_0','',''),(185.0,'09-19_2','',''),(189.5,'09-20_1','',''),(198.0,'09-20_2','','')]
TLX=[{'t0':97.1,'y':'1391','e':'과전법'},{'t0':100.7,'y':'1466','e':'직전법'},{'t0':105.0,'y':'1470','e':'관수 관급제'},{'t0':118.2,'y':'1608','e':'대동법'},{'t0':126.0,'y':'1635','e':'영정법'}]
# 같은 그림 연속이면 합치기
S2=[]
for s in S:
    if S2 and S2[-1][1]==s[1] and not s[2]: continue
    S2.append(s)
scenes=[]
for t0,k,yr,ev in S2:
    s={'t0':t0,'img':f'img/hs1_09/{k}.jpg','yr':yr,'card':None,'gag':''}
    if ev: s['ev']=ev
    scenes.append(s)
C={'dur':END+0.6,'endst':END+0.6,'tag':'www.amgissam.com 암기쌤<br>고1 한국사1 09','kicker':'고1 한국사1 · 09','title':'수취 체제와<br>경제생활','introEnd':1.25,'scenes':scenes,'tlx':TLX,'lines':lines}
json.dump(C,open('../cfghs1_09.json','w'),ensure_ascii=False,indent=1)
d=[round(scenes[i+1]['t0']-scenes[i]['t0'],1) for i in range(len(scenes)-1)]
print(len(scenes),'scenes',len(lines),'lines','min dur',min(d),d)
import lesson_end; print(lesson_end.fix('../cfghs1_09.json',END,[(2.45,'한꺼번에보다 매일 조금씩'),(6.4,'작은 복습이 큰 점수 돼')],20.0))
