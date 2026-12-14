# 03·04 숏츠 vcfg: 롱폼 cfg 복사 + 세로 그림(골라 둔 번호)으로 교체
import json,shutil,os
W='/home/user/amgissam-data/backup/w1'
PICK={'03':{'03-01_3':('o',1),'03-02_2':('o',0),'03-03_3':('r',1),'03-04_1':('o',2),'03-05_3':('o',1),'03-06_2':('r',1),'03-07_0':('o',3),'03-08_0':('o',0),'03-09_3':('r',0),'03-10_0':('r',1)},
      '04':{'04-01_0':('o',3),'04-02_0':('r',1),'04-03_3':('r',1),'04-04_0':('r',1),'04-05_2':('r',1),'04-06_3':('o',3),'04-08_2':('r',1)}}
for n,pk in PICK.items():
    for k,(src,m) in pk.items():
        f=(f'/tmp/vz{n}/v{k}_{m}.jpg' if src=='o' else f'/tmp/vzr/v{k}_{m}.jpg')
        shutil.copy(f,f'/tmp/vert/v{k}.jpg')
    c=json.load(open(f'{W}/cfghs1_{n}.json'))
    c['title']=c['title'].replace('<br>',' ')
    for s in c['scenes']:
        k=os.path.basename(s['img'])[:-4]
        if k in pk: s['img']=f'/tmp/vert/v{k}.jpg'
        else: s['img']=W+'/'+s['img']
    json.dump(c,open(f'/tmp/rr2/vcfg_{n}.json','w'),ensure_ascii=False)
json.dump(PICK,open(f'{W}/hs1/vert_s0304_picks.json','w'),ensure_ascii=False,indent=1)
print('ok')
