import json,re,sys,subprocess
from sync2 import sync
from lyr import conv
from scenes_t1719 import TITLE,S,OVR,NUM
def dur(k): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'aud/s{k}.mp3']))
def build(k):
    Lr,T,cf=sync(k);D=dur(k)
    for i,v in OVR.get(k,{}).items(): T[i]=v
    for i in range(len(T)):
        if T[i] is None: T[i]=None
    # fill None by interpolation
    for i in range(len(T)):
        if T[i] is None:
            a=max(j for j in range(i) if T[j] is not None);b=min(j for j in range(i+1,len(T)) if T[j] is not None)
            T[i]=round(T[a]+(T[b]-T[a])*(i-a)/(b-a),2)
    for i in range(1,len(T)):
        if T[i]<T[i-1]+1.0: print('WARN order',k,i,T[i-1],T[i]);T[i]=round(T[i-1]+1.0,2)
    W=json.load(open(f'asr2/w{k}.json'));vend=W[-1][1]
    endst=round(max(vend+0.8,D-8),2)
    disp=[conv(l) for _,l in Lr]
    L=[]
    for i,l in enumerate(disp):
        b=T[i+1]-0.05 if i+1<len(T) else min(endst-0.2,T[i]+7)
        L.append(dict(t0=T[i],t1=round(min(b,T[i]+9),2),text=l))
    sc=[]
    for n,(li,im,ti,cl) in enumerate(S[k]):
        d=dict(t0=0 if n==0 else round(max(0,L[li]['t0']-0.3),2),img=f'img/w1_{k}_{im}.jpg',yr='',card=dict(t=ti,l=cl),gag='')
        m=re.match(r'^(\d{4})\s+(.*)$',ti)
        if m: d['yr']=m.group(1);d['card']['t']=m.group(2)
        sc.append(d)
    C=dict(dur=D,endst=endst,tag=f'암기쌤 · 고1 통합사회2 {NUM[k]}',kicker=f'고1 통합사회2 · {NUM[k]}',title=TITLE[k],introEnd=min(5.0,max(2.5,L[0]['t0']-0.3)),scenes=sc,lines=L)
    json.dump(C,open(f'cfg{k}.json','w'),ensure_ascii=False,indent=1)
    print(k,'D',D,'endst',endst,'lines',len(L),'low conf',[i for i,c in enumerate(cf) if c<0.5])
for k in sys.argv[1:]: build(k)
