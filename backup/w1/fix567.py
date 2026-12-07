import json,re,sys,build567,scenes567
def apply(k,ov,intro=None):
    C,_=build567.build(k)
    L=C['lines']
    for i,v in ov.items(): L[int(i)]['t0']=v
    for i in range(1,len(L)):
        if L[i]['t0']<L[i-1]['t0']+1.0: L[i]['t0']=round(L[i-1]['t0']+1.0,2)
    for i in range(len(L)-1): L[i]['t1']=round(min(L[i+1]['t0']-0.05,L[i]['t0']+9),2)
    L[-1]['t1']=round(min(C['dur']-0.5,L[-1]['t0']+8),2)
    S=getattr(scenes567,'S'+k)
    for n,(li,*_) in enumerate(S):
        if n: C['scenes'][n]['t0']=round(max(0,L[li]['t0']-0.3),2)
    for n in range(1,len(S)):
        if C['scenes'][n]['t0']<C['scenes'][n-1]['t0']+3: C['scenes'][n]['t0']=round(C['scenes'][n-1]['t0']+3,2)
    C['introEnd']=min(5.0,max(2.5,L[0]['t0']-0.3))
    json.dump(C,open(f'cfg{k}.json','w'),ensure_ascii=False,indent=1)
    return C
if __name__=='__main__':
    k=sys.argv[1];ov=json.load(open(f'ov{k}.json'))
    C=apply(k,ov);print([round(l['t0'],1) for l in C['lines']])
