# 고1 한국사1 10곡 롱폼 cfg (Suno aligned_lyrics, 스튜디오 내보내기 4eb76fbb-fa0c-427c-bb2e-5c6a2ebbcf23 + 교훈 연장 22c9525d→내보내기 718c6a48 = aud/shs1_10.mp3)
# 그림 picks_s10v2.txt + s10v3 다시 그림(형님 12-23), 맨 위 연대표 (yr/ev + tlx)
import json
AL=json.load(open('al_hs1_09_11.json'))['4eb76fbb'][1]
END=143.6  # '시험 전에'(143.77~) 앞 = 교훈 연장 시작점(continue_at 143.68)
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
S=[(0,'10-01_0','',''),(11.5,'10-02_1','',''),(16.0,'10-03_3','',''),(20.9,'10-04_0','',''),(26.0,'10-05_3','',''),
 (31.7,'10-06_0','918','고려 건국'),(41.1,'10-07_1','',''),(45.6,'10-08b_1','',''),(51.2,'10-09_3','',''),(55.9,'10-10_1','',''),
 (61.0,'10-11_3','',''),(70.4,'10-12_3','1392','조선 건국'),(79.5,'10-13_0','',''),(84.0,'10-08_2','',''),
 (90.6,'10-14_2','',''),(95.1,'10-15_2','1731','노비종모법'),(99.9,'10-16_0','',''),(104.8,'10-17_1','1801','공노비 해방'),(110.1,'10-18_2','',''),
 (115.0,'10-19_3','',''),(124.8,'10-08b_1','',''),(129.4,'10-02_1','',''),(135.4,'10-17_1','',''),(140.4,'10-20_1','','')]
TLX=[]
# 같은 그림 연속이면 합치기
S2=[]
for s in S:
    if S2 and S2[-1][1]==s[1] and not s[2]: continue
    S2.append(s)
scenes=[]
for t0,k,yr,ev in S2:
    s={'t0':t0,'img':f'img/hs1_10v2/{k}.jpg','yr':yr,'card':None,'gag':''}
    if ev: s['ev']=ev
    scenes.append(s)
C={'dur':END+0.6,'endst':END+0.6,'tag':'www.amgissam.com 암기쌤<br>고1 한국사1 10','kicker':'고1 한국사1 · 10','title':'신분제와<br>사회 구조','introEnd':1.25,'scenes':scenes,'tlx':TLX,'lines':lines}
json.dump(C,open('../cfghs1_10.json','w'),ensure_ascii=False,indent=1)
d=[round(scenes[i+1]['t0']-scenes[i]['t0'],1) for i in range(len(scenes)-1)]
print(len(scenes),'scenes',len(lines),'lines','min dur',min(d),d)
import lesson_end; print(lesson_end.fix('../cfghs1_10.json',END,[(0.05,'출발선은 달라도 괜찮아'),(2.75,'오늘의 노력이 내일을 바꿔')],16.0))
