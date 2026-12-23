# 직업탐방 끝 화면 그림 09 쓰레기 수거원 · 10 편의점 야간 알바 · 11 고깃집 불판 갈기 (08 job8 라면처럼 3단계 주인공 둘, oref 84ce905c idx1)
import json,re,sys
sys.path.insert(0,'.')
from build_mj_hs1 import BAN
REF=" --oref https://cdn.midjourney.com/84ce905c-8c1f-4967-8f0a-feed586b65a3/0_1.png --ow 60 --ar 16:9 --v 7"
T=", the two young heroes from the reference image with the same faces and hair, funny proud expressions, cinematic painterly realism, bright natural light, rich detail, no text, no letters"
P=[('09','high angle shot of a clean Seoul alley at early morning, the two heroes in bright orange recycling crew vests and work gloves happily lifting colorful sorted recycling bags into the back of a small green recycling truck, one hero holds up a shiny can like a trophy, tidy stacks of boxes'+T+REF),
   ('10','wide shot inside a bright Korean convenience store late at night, the two heroes in striped store aprons behind the counter, one sleepily scanning a cup of instant noodles while the other neatly stacks triangle rice balls on a glowing shelf, soft fluorescent light, rain outside the glass door'+T+REF),
   ('11','low angle shot in a busy Korean barbecue restaurant, the two heroes in black aprons and headbands proudly swapping a hot grill plate with long tongs at a round table, sizzling pork belly and steam, smiling customers cheering, golden lantern light'+T+REF)]
for n,p in P: assert not re.search(BAN,p.split(' --')[0],re.I),(n,re.search(BAN,p.split(' --')[0],re.I))
json.dump(P,open('mj_hs1_jobs_09_11.json','w'),ensure_ascii=False,indent=1);print('ok',[len(p) for n,p in P])
