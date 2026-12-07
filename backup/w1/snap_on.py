import numpy as np
from scipy.ndimage import uniform_filter1d
def onsets(k):
    em,es=np.load(f'tim/e{k}.npy')
    v=em/(em.mean()+1e-9)
    s=uniform_filter1d(v,3)
    d=np.diff(s,prepend=s[0])
    # onset = local max of d above threshold
    th=np.percentile(d,90)
    on=[i*0.05 for i in range(1,len(d)-1) if d[i]>th and d[i]>=d[i-1] and d[i]>=d[i+1]]
    return on
def refine(k,tim,conf_th=0.35):
    on=onsets(k)
    st=[t[0]+0.35 for t in tim]  # align gives t0=st-0.35
    known=[i for i,t in enumerate(tim) if t[2]>=conf_th]
    from tim567 import lines
    sung,_=lines(k)
    n=len(st);import re
    w=[max(4,len(re.findall('[가-힣A-Za-z0-9]',l))) for l in sung]
    new=list(st)
    i=0
    while i<n:
        if i in known: i+=1;continue
        j=i
        while j<n and j not in known: j+=1
        a=i-1;b=j
        t_a=st[a] if a>=0 else None
        t_b=st[b] if b<n else None
        if t_a is None: t_a=t_b-sum(w[i:j])*0.3-1
        span_end=t_b if t_b is not None else t_a+sum(w[max(a,0):j])*0.3
        tot=sum(w[max(a,0):j]) if a>=0 else sum(w[i:j])
        acc=t_a;cum=0
        for q in range(i,j):
            cum+= w[q-1] if q-1>=max(a,0) else 0
            est=t_a+(span_end-t_a)*cum/tot if a>=0 else t_a+(span_end-t_a)*(cum)/tot
            c=[o for o in on if abs(o-est)<1.2]
            new[q]=min(c,key=lambda o:abs(o-est)) if c else est
        i=j
    for q in range(1,n):
        if new[q]<new[q-1]+1.0: new[q]=new[q-1]+1.0
    return new
