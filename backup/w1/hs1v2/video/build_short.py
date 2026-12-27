# 숏츠 설정: 롱폼 cfg의 한 구간 + 세로 그림(vert/NN.jpg). python3 build_short.py 번호 시작 끝 
import json,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));H=os.getcwd()
n,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
c=json.load(open(f'cfg_{n}.json'));S=[];src=c['scenes']
for i,s in enumerate(src):
    e=src[i+1]['t0'] if i+1<len(src) else c['dur']
    if e<=a+.35 or s['t0']>=b-.5: continue
    k=os.path.basename(s['img']);v=f'vert{n}/{k}'
    if not os.path.exists(v): print('세로 그림 없음',v)
    x={'t0':s['t0'],'img':f'{H}/{v}'}
    vd=f'clip{n}/{k[:2]}'
    if os.environ.get('VF') and os.path.isdir(vd): x['vf']={'dir':f'{H}/{vd}','n':len(os.listdir(vd)),'fps':24}  # 움직이는 장면은 VF=1일 때만(숏츠는 그림만, 12-26 형님)
    if k[:2] in os.environ.get('LOW','').split(','): x['low']=1  # 얼굴을 가리는 장면은 카드를 아래로
    if s.get('relic'):
        r=s['relic'];x['relic']={'img':f"{H}/{r['img']}",'cap':r['cap'],'src':r['src'],'kind':r.get('kind')}
    if s.get('table'):
        t=s['table'];x['card']={'t':t['t'],'l':[('!' if j==t['h'] else '')+q for j,q in enumerate(t['l'])]}
    S.append(x)
    for m in s.get('more',[]):  # 같은 장면의 다음 그림도 세로 그림이 있으면 이어서
        q=os.path.basename(m['img'] if isinstance(m,dict) else m)
        if isinstance(m,dict) and m['t0']<b-.5 and os.path.exists(f'vert{n}/{q}'): S.append({**{k2:x[k2] for k2 in ('relic','card','low') if k2 in x},'t0':m['t0'],'img':f'{H}/vert{n}/{q}'})
S[0]['t0']=min(S[0]['t0'],a)
C={'dur':b,'st':a,'introEnd':0,'tag':'','kicker':c['kicker'],'title':c['title'],'scenes':S,
 'lines':[l for l in c['lines'] if l['t1']>a and l['t0']<b]}
# 자막은 한 줄: 세로 화면 폭을 넘는 가사는 노래 박자에 맞춰 둘로 나눈다. split_NN.json = {줄:[앞, 뒤, 뒤 시작 시각]}
if os.path.exists(f'split_{n}.json'):
    P=json.load(open(f'split_{n}.json'));C['lines']=[y for x in C['lines'] for y in ([dict(x,t1=P[x['text']][2]-.05,text=P[x['text']][0]),dict(x,t0=P[x['text']][2],text=P[x['text']][1])] if x['text'] in P else [x])]
if os.environ.get('V7','1')=='1': C['v7']=1  # 자막을 앱 아이디·설명글 위로(12-27)
json.dump(C,open(f'scfg_{n}.json','w'),ensure_ascii=False,indent=1);print(len(S),'장면',len(C['lines']),'줄',round(b-a,1),'초')
