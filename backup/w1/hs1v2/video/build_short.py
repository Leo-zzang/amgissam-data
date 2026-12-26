# 숏츠 설정: 롱폼 cfg의 한 구간 + 세로 그림(vert/NN.jpg). python3 build_short.py 번호 시작 끝 "훅" "다음 편"
import json,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));H=os.getcwd()
n,a,b,hook,nxt=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4],sys.argv[5]
c=json.load(open(f'cfg_{n}.json'));S=[];src=c['scenes']
for i,s in enumerate(src):
    e=src[i+1]['t0'] if i+1<len(src) else c['dur']
    if e<=a+.35 or s['t0']>=b-.5: continue
    k=os.path.basename(s['img']);v=f'vert{n}/{k}'
    if not os.path.exists(v): print('세로 그림 없음',v)
    x={'t0':s['t0'],'img':f'{H}/{v}'}
    if k[:2] in os.environ.get('LOW','').split(','): x['low']=1  # 얼굴을 가리는 장면은 카드를 아래로
    if s.get('relic'):
        r=s['relic'];x['relic']={'img':f"{H}/{r['img']}",'cap':r['cap'],'src':r['src'],'kind':r.get('kind')}
    if s.get('table'):
        t=s['table'];x['card']={'t':t['t'],'l':[('!' if j==t['h'] else '')+q for j,q in enumerate(t['l'])]}
    S.append(x)
S[0]['t0']=min(S[0]['t0'],a)
C={'dur':b,'st':a,'sh_end':b,'hook':hook,'next':nxt,'introEnd':0,'tag':'','kicker':c['kicker'],'title':c['title'],'scenes':S,
 'lines':[l for l in c['lines'] if l['t1']>a and l['t0']<b]}
json.dump(C,open(f'scfg_{n}.json','w'),ensure_ascii=False,indent=1);print(len(S),'장면',len(C['lines']),'줄',round(b-a,1),'초')
