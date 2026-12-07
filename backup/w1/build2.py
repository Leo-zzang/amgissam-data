import json,re,sys,subprocess
from sync2 import sync
from lyr import conv
from scenes1214 import TITLE as T1,S as S1
from scenes1517 import TITLE as T2,S as S2
TITLE={**T1,**T2}
OVR={'16':{0:0.6,1:13.34,2:17.38,3:21.62,4:26.34,5:30.4,15:57.75,16:61.85,51:170.95,52:175.3},'13':{0:5.02,51:179.1},'12':{0:6.4,36:143.6,49:186.1,50:190.15,51:194.6},'14':{0:2.7,47:172.75,51:189.15,52:192.95},'17':{1:10.9,4:25.0,31:106.5,33:116.55}}
S={**S1,**S2}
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
    C=dict(dur=D,endst=endst,tag=f'암기쌤 · 중2 역사 2학기 {k}',kicker=f'중2 역사 · 2학기 {k}',title=TITLE[k],introEnd=min(5.0,max(2.5,L[0]['t0']-0.3)),scenes=sc,lines=L)
    json.dump(C,open(f'cfg{k}.json','w'),ensure_ascii=False,indent=1)
    print(k,'D',D,'endst',endst,'lines',len(L),'low conf',[i for i,c in enumerate(cf) if c<0.5])
for k in sys.argv[1:]: build(k)
