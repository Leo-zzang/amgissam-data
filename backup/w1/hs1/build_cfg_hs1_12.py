# 고1 한국사1 12곡 롱폼 cfg (Suno aligned_lyrics, 스튜디오 내보내기 99657b1f-7edf-4c54-a6c8-f0dfe9bc9aa8 + 교훈 연장 52035548→내보내기 62d29f80 = aud/shs1_12.mp3)
# 그림 picks_s12v4.txt(형님 12-22, 08 톤 v4 + 01·18·19 v3), 맨 위 연대표 (yr/ev + tlx)
import json
AL=json.load(open('al_hs1_12.json'))['99657b1f'][3]
END=195.7  # '시험 전에'(195.78~) 앞 = 교훈 연장 시작점(continue_at 195.8)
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
S=[(0,'12-01_3','',''),(11.5,'12-15_1','',''),(22.8,'12-02_0','',''),(29.4,'12-03_3','',''),(36.2,'12-04_3','',''),(43.3,'12-05_3','',''),
 (49.6,'12-06_2','1865','경복궁 중건'),(54.1,'12-07_3','',''),(58.6,'12-08_2','1866','병인양요'),(63.3,'12-09_1','1871','신미양요'),(67.9,'12-10_0','',''),
 (74.0,'12-11_1','',''),(79.8,'12-12_3','',''),(84.3,'12-13_1','',''),(88.8,'12-14_0','1875','운요호 사건'),(97.0,'12-15_1','',''),
 (102.3,'12-08_2','',''),(106.8,'12-09_1','',''),(111.3,'12-10_0','',''),(115.9,'12-16_0','',''),(130.4,'12-17_1','',''),
 (141.9,'12-18_1','',''),(146.5,'12-19_3','',''),(151.1,'12-18_1','',''),(158.2,'12-20_1','1884','갑신정변'),
 (164.0,'12-02_0','',''),(170.9,'12-10_0','',''),(175.4,'12-15_1','',''),(180.0,'12-01_3','','')]
TLX=[{'t0':91.7,'y':'1876','e':'강화도 조약'},{'t0':119.4,'y':'1882','e':'조미 수호 통상 조약'}]
# 같은 그림 연속이면 합치기
S2=[]
for s in S:
    if S2 and S2[-1][1]==s[1] and not s[2]: continue
    S2.append(s)
scenes=[]
for t0,k,yr,ev in S2:
    s={'t0':t0,'img':f'img/hs1_12v4/{k}.jpg','yr':yr,'card':None,'gag':''}
    if ev: s['ev']=ev
    scenes.append(s)
C={'dur':END+0.6,'endst':END+0.6,'tag':'www.amgissam.com 암기쌤<br>고1 한국사1 12','kicker':'고1 한국사1 · 12','title':'흥선 대원군과<br>개항','introEnd':1.25,'scenes':scenes,'tlx':TLX,'lines':lines}
json.dump(C,open('../cfghs1_12.json','w'),ensure_ascii=False,indent=1)
d=[round(scenes[i+1]['t0']-scenes[i]['t0'],1) for i in range(len(scenes)-1)]
print(len(scenes),'scenes',len(lines),'lines','min dur',min(d),d)
import lesson_end; print(lesson_end.fix('../cfghs1_12.json',END,[(0.05,'세상은 계속 변하니까'),(3.55,'새로운 것도 겁내지 마')],13.5))
