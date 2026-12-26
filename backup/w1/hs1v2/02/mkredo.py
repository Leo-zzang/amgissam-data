# 다시 그린 장면만 담은 고르기 페이지: python3 mkredo.py → picker/redo.html (결과는 db picks/s02redo)
import json,re
WHY={'02':'하늘에서 본 네 갈래 길, 말과 소 떼가 도성으로 모여드는 장면','07':'얼굴을 가까이, 말을 타고 강을 건너는 젊은 주몽','09':'신랑이 처갓집 지붕을 이고 있는 장면','10':'얼굴을 가까이, 춤추는 모습','12':'소금과 물고기를 지고 바닷가를 걷는 옥저 사람들','14':'냇물(경계)을 넘은 값으로 소와 말을 끌고 가는 장면','15':'얼굴을 가까이, 작은 말을 타고 단궁을 당기는 모습','16':'물막이 둑에서 농사일을 지휘하는 군장','18':'얼굴을 가까이, 손잡고 뛰며 춤추는 젊은이들','20':'황금 알 여섯 개를 둘러싸고 춤추며 노래하는 장면','23':'금관가야 왕이 보물을 바치며 말 탄 신라 왕을 맞이하는 장면'}
from build_picker import S
t=open('picker/index.html').read()
sc=[[k,f'{S[k][0]} · {S[k][1]} — {w}'] for k,w in WHY.items()]
a=t.index('const SC=');b=t.index('const SHOW=')
t=t[:a]+'const SC='+json.dumps(sc,ensure_ascii=False)+';\nconst NN='+json.dumps({k:len(S[k][2]) for k in WHY})+';\n'+t[b:]
t=t.replace('picks/s02new','picks/s02redo').replace('장면 24개를','다시 그린 장면을').replace('한국사1 02곡 장면 고르기','한국사1 02곡 다시 그린 장면').replace('여러 나라의 성장과 가야 · 장면 고르기',f'다시 그린 장면 {len(sc)}개')
open('picker/redo.html','w').write(t)
