# 13곡부터 함께 쓰는 뒷부분: 각 build_NN.py가 N·L·PK·S·EX·TL·TITLE·INTRO_CODE를 정한 뒤 exec 한다.
T=json.load(open('al_'+N+'.json')) if os.path.exists('al_'+N+'.json') else [INTRO+i*STEP for i in range(len(L))]
SP=json.load(open('split_'+N+'l.json')) if os.path.exists('split_'+N+'l.json') else ({str(i):T[i]+STEP/2 for i in NEXT} if not os.path.exists('al_'+N+'.json') else {})
END=float(os.environ.get('DUR',0)) or round(T[-1]+STEP+1,2)
os.makedirs('img'+N,exist_ok=True)
def nobar(im):  # 위아래 검은 띠 자르기
    g=im.convert('L');a,b=0,im.height;dark=lambda y:g.crop((0,y,im.width,y+1)).getextrema()[1]<16
    while a<200 and dark(a): a+=1
    while b>im.height-200 and dark(b-1): b-=1
    return im.crop((0,a+(2 if a else 0),im.width,b-(2 if b<im.height else 0)))
def img(k,n):
    o=f'img{N}/{n}.jpg'
    if not os.path.exists(o) or '--img' in sys.argv:
        im=nobar(Image.open(MJ+n+EXT).convert('RGB'))
        if S[k][3].get('flip') and n==S[k][2][0]: im=ImageOps.mirror(im)
        im=ImageOps.fit(im,(1920,1080),Image.LANCZOS)
        ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.15)).enhance(1.1).save(o,quality=93)
    return o
ev=[(t,l[1],l[2] if len(l)>2 else None) for t,l in zip(T,L)]
for i,(k,h) in NEXT.items():
    if str(i) in SP: ev.append((SP[str(i)],k,h))  # 삼국유사 장면이 너무 짧지 않게
ev.sort(key=lambda q:q[0])
sc=[];prev=None
for t,k,h in ev:
    if k==prev:
        if h is not None: sc[-1]['hl'].append([round(t,2),h])
        continue
    d=S[k][3];x={'t0':0 if not sc else round(t-.3,2),'k':k,'yr':'','card':None,'gag':'','hl':[]}
    if 'rel' in d:
        b=os.path.basename(d['rel']);w,hh=Image.open(A+d['rel']).size;z=min(d.get('w',430)/w,d.get('h',400)/hh)
        Image.open(A+d['rel']).convert('RGB').save(f'rel/{N}_'+b,quality=93)
        x['relic']={'img':f'rel/{N}_'+b,'w':round(w*z),'cap':d['name'],'src':d['cap'],'kind':d.get('kind','실제 유물')}
    if 'table' in d:
        a=d['table'];x['table']={'t':a[0],'l':[re.sub(' → ',': ',q) for q in a[1]],'h':h if h is not None else a[2],'src':a[3]}
    sc.append(x);prev=k
# 여러 장: 장면 시간을 고르게 나눈다. 다시 나오는 장면(후렴)은 앞에서 안 쓴 그림부터 돌려 쓴다. 한 장은 1.3초 이상.
# 노래가 짧아(2:55) 못 넣은 그림을 다시 나오는 줄에 넣는다: (장면, 몇 번째 나옴)→그림 목록
cnt={}
use={};fast=[]
for i,x in enumerate(sc):
    k=x['k'];P=PK[k];e=(sc[i+1]['t0'] if i+1<len(sc) else END);d=e-x['t0'];o=use.get(k,0)
    m=len(P) if k not in use else max(1,min(len(P),int(d/2.2)))
    m=max(1,min(m,int(d/1.19)));Q=[P[(o+j)%len(P)] for j in range(m)];use[k]=o+m
    c=cnt.get(k,0);cnt[k]=c+1
    if (k,c) in EX: Q=EX[k,c];m=len(Q)
    if d/m<1.7: fast.append((k,round(d/m,1)))
    x['img']=img(k,Q[0]);x['more']=[{'img':img(k,q),'t0':round(x['t0']+d*(j+1)/m,2)} for j,q in enumerate(Q[1:])]
exec(INTRO_CODE)
if os.path.isdir(f'clip{N}'):
    for x in sc:
        if (x['k'],) and x.get('vf')==1: x['vf']={'dir':os.path.abspath(f"clip{N}/{x['k']}"),'n':len(os.listdir(f"clip{N}/{x['k']}")),'fps':24};x['more']=[]
for x in sc:
    if x.get('vf')==1: x.pop('vf')
SEEN={os.path.basename(im)[:-4] for x in sc for im in [x['img']]+[y['img'] for y in x['more']]}
print('못 넣은 그림',[q for k,P in PK.items() if len(k)==2 for q in P if q not in SEEN],'빠른 장면',fast)
at=lambda s:next(round(t-.1,2) for t,l in zip(T,L) if s in l[0])
ln=[]
for i,(t,l) in enumerate(zip(T,L)):
    e=round((T[i+1] if i+1<len(T) else min(END,t+7))-.15,2);e=min(e,globals().get('LE',{}).get(i,e));c=CUT.get(i)  # LE: 반주 앞 줄의 자막 끝 시각
    if c:
        j=l[0].index(c)+len(c);m=SP.get(str(i)) or round(t+(e-t)*j/len(l[0]),2)
        ln+=[{'t0':round(t,2),'t1':round(m-.05,2),'text':l[0][:j].rstrip(', ')},{'t0':m,'t1':e,'text':l[0][j:].strip()}]
    else: ln.append({'t0':round(t,2),'t1':e,'text':l[0]})
# 제목은 첫 가사가 시작될 때까지 보인다(12-30 형님 '제목이 금방 사라지는것 같아')
C={'intro5':{'style':4,'subj':'고1 한국사1','side':1,'end':round(sc[1]['t0']-.15,2),**({'low':1} if globals().get('LOW5') else {'up':46}),'sub':'노래로 외우는',**({'title':TITLE5} if globals().get('TITLE5') else {})},'tlw':1250,'dur':END,'tag':'www.amgissam.com<br><b>무료기출문제</b>','kicker':'고1 한국사1 · '+N,'title':TITLE,'introEnd':0,'scenes':sc,
 'tlx':[{'t0':at(q),'y':y,'e':e} for q,y,e in TL],'lines':ln}
json.dump(C,open(f'cfg_{N}.json','w'),ensure_ascii=False,indent=1);print(len(L),'줄',len(sc),'장면',END,'초',max(len(x['text']) for x in ln),'자')
