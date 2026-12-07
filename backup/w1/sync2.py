import json,re,difflib,sys
from lyr import load,conv
def norm(s): return re.sub(r'[^가-힣0-9]','',s)
def lines_for(k):
    t=open(f'suno{k}.md').read().split('**Lyrics**:\n')[1]
    secs=re.split(r'\n(?=\[)',t.strip());out=[]
    skip=json.load(open('sync_skip.json')).get(k,[]) if __import__('os').path.exists('sync_skip.json') else []
    for i,s in enumerate(secs):
        if i in skip: continue
        ls=[l.strip() for l in s.split('\n')[1:] if l.strip()]
        out+=[(s.split('\n')[0],l) for l in ls]
    return out
def sync(k):
    L=lines_for(k);W=json.load(open(f'asr2/w{k}.json'))
    ac=[];at=[]
    for a,b,w in W:
        c=norm(w)
        for j,ch in enumerate(c): ac.append(ch);at.append(a+(b-a)*j/max(1,len(c)))
    lc=[];li=[]
    for n,(sec,l) in enumerate(L):
        c=norm(conv(l))
        for ch in c: lc.append(ch);li.append(n)
    sm=difflib.SequenceMatcher(None,lc,ac,autojunk=False)
    m={}
    for a,b,sz in sm.get_matching_blocks():
        for q in range(sz): m[a+q]=b+q
    T=[];conf=[]
    pos=0
    for n in range(len(L)):
        idx=[i for i in range(len(lc)) if li[i]==n]
        hit=[(i-idx[0],at[m[i]]) for i in idx if i in m]
        conf.append(len(hit)/max(1,len(idx)))
        if hit:
            # use earliest few matched chars, back-project at ~0.17s/char
            est=sorted(t-o*0.17 for o,t in hit[:4])
            T.append(round(est[len(est)//2],2))
        else: T.append(None)
    return L,T,conf
if __name__=='__main__':
    k=sys.argv[1];L,T,c=sync(k)
    for n,((s,l),t,cf) in enumerate(zip(L,T,c)): print(n,s,t,round(cf,2),l[:30])
