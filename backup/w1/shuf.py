import random,re
def shuffle(H,seed=7):
    r=random.Random(seed)
    for i,q in enumerate(H):
        o=q['o']
        if q.get('noshuf') or all(re.match(r'^[\d/.]+배$',x) for x in o) or all(re.match(r'^[ㄱㄴㄷㄹ](, [ㄱㄴㄷㄹ])*$',x) for x in o) or all(re.match(r'^\(',x) and '→' in x for x in o) or all(re.match(r'^[\d.]+ ?(%|J|개)',x) for x in o) or all(re.match(r'^\([가-라]\),',x) for x in o):
            continue
        target=r.randint(1,5)
        idx=list(range(5)); r.shuffle(idx)
        # place correct at target
        ci=q['a']-1; idx.remove(ci); idx.insert(target-1,ci)
        newo=[o[j] for j in idx]
        neww={}
        for k,v in q['wrong'].items():
            neww[idx.index(int(k)-1)+1]=v
        # fix references like "①" in texts not used; ok
        q['o']=newo; q['a']=idx.index(ci)+1; q['wrong']=neww
    return H
