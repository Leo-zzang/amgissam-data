# v5 숏츠 vcfg: 롱폼 cfg + 세로 그림 + 훅/다음 편
import json,os,sys
W='/home/claude/w1'
n=sys.argv[1];st=float(sys.argv[2]);L=float(sys.argv[3]);hook=sys.argv[4];nxt=sys.argv[5]
c=json.load(open(f'{W}/cfghs1_{n}.json'))
for s in c['scenes']:
    k=os.path.basename(s['img'])[:-4]
    v=f'/tmp/vert{n}/v{k}.jpg'
    s['img']=v if os.path.exists(v) else (s['img'] if s['img'].startswith('/') else W+'/'+s['img'])
for s in c['scenes']:
    r=s.get('relic')
    if r and not r['img'].startswith('/'): r['img']=W+'/'+r['img']
c['st']=st;c['sh_end']=st+L;c['hook']=hook;c['next']=nxt;c['introEnd']=0
json.dump(c,open(f'/tmp/rr2/vcfg_{n}.json','w'),ensure_ascii=False)
print('ok',c['kicker'],c['title'])
