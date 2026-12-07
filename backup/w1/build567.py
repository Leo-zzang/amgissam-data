import json,re,sys
from tim567 import align,chunks,lines,dur
import scenes567 as SC
TITLE={'05':'제국주의와 세계 분할','06':'서아시아와 인도의 국민 국가 운동','07':'중국의 근대화 운동'}
def build(k,override=None):
    sung,disp=lines(k);D=dur(k)
    disp=[re.sub(r'\((여|남|함께)\)\s*','',d).strip() for d in disp]
    tim=[list(x) for x in align(sung,chunks(k),D)]
    from snap_on import refine
    new=refine(k,tim)
    for i,t in enumerate(tim):
        if t[2]<0.35: t[0]=round(new[i]-0.35,2)
    for i in range(len(tim)-1):
        tim[i][1]=round(tim[i+1][0]-0.05,2) if tim[i][2]<0.35 or tim[i][1]>tim[i+1][0] else tim[i][1]
    if override:
        for i,t in override.items(): tim[i][0]=t
        for i in range(len(tim)-1): tim[i][1]=min(max(tim[i][1],tim[i][0]+1.5),tim[i+1][0]-0.05)
    for i in range(len(tim)-1):
        if tim[i][1]>tim[i+1][0]: tim[i][1]=tim[i+1][0]
    tim[-1][1]=max(tim[-1][1],min(D-0.5,tim[-1][0]+7))
    L=[dict(t0=round(a,2),t1=round(b,2),text=disp[i]) for i,(a,b,c) in enumerate(tim)]
    sc=[]
    for n,(li,im,t,cl) in enumerate(getattr(SC,'S'+k)):
        s=dict(t0=0 if n==0 else round(max(0,L[li]['t0']-0.3),2),img=f'img/w1_{im}.jpg',yr='',card=dict(t=t,l=cl),gag='')
        m=re.match(r'^(\d{4})\s+(.*)$',t)
        if m: s['yr']=m.group(1);s['card']['t']=m.group(2)
        sc.append(s)
    for n in range(1,len(sc)):
        if sc[n]['t0']<sc[n-1]['t0']+3: sc[n]['t0']=round(sc[n-1]['t0']+3,2)
    C=dict(dur=D,tag=f'암기쌤 · 중2 역사① 세계사 2학기 {k}',kicker=f'중2 역사① 세계사 · 2학기 {k}',title=TITLE[k],
           introEnd=min(5.0,max(2.5,L[0]['t0']-0.3)),scenes=sc,lines=L)
    json.dump(C,open(f'cfg{k}.json','w'),ensure_ascii=False,indent=1)
    return C,tim
if __name__=='__main__':
    for k in sys.argv[1:]:
        C,tim=build(k);print(k,len(C['lines']),len(C['scenes']),'low',[i for i,t in enumerate(tim) if t[2]<0.35])
