import json,re,glob,collections
exec(open('/tmp/scr/cnt2.py').read().split('for fn in sys.argv')[0])
FIG=re.compile(r"<svg|class=[\"'](?:q?fig|hfig|nfig)")
TQ={}
for fn in glob.glob('/tmp/tq/tqd_*.js'): TQ.update(load(fn))
# EFIG per unit
EF=collections.Counter()
def raw(s,pos):
    return json.JSONDecoder().raw_decode(s,pos)[0]
for fn in glob.glob('/tmp/tq/sdx_*.js'):
    s=open(fn).read()
    for m in re.finditer(r'Object\.assign\(EFIG,',s):
        o=raw(s,m.end())
        for u,v in o.items(): EF[u]+=len(v) if isinstance(v,list) else 1
s8=open('/tmp/tq/sdx8.js').read()
m=re.search(r'MFIG\s*=\s*',s8)
if m:
    o=raw(s8,m.end())
    for u,v in o.items(): EF['M8:'+u]+=len(v) if isinstance(v,list) else 1
res={}
for k,o in TQ.items():
    per=collections.defaultdict(lambda:[0,0,0])
    for d in o['D']:
        p=per[d['u']]; p[0]+=1
        if FIG.search((d.get('box') or '')+d.get('q','')): p[1]+=1
        if '★' in d.get('q',''): p[2]+=1
    units=[u for u,_ in o['units']]
    fig=[per[u][1] for u in units]; n=[per[u][0] for u in units]
    t=collections.Counter(d['t'] for d in o['D'])
    res[k]=dict(units=len(units),total=len(o['D']),b=t['b'],e=t['e'],h=t['h'],fig=sum(fig),figmin=min(fig) if fig else 0,figmax=max(fig) if fig else 0,
      star=round(100*sum(per[u][2] for u in units)/max(1,len(o['D']))),
      ef=[EF.get(u,0) for u in units])
    print(k,res[k])
json.dump(res,open('/tmp/scr/res.json','w'),ensure_ascii=False)
print([k for k in EF if k.startswith('M8')][:30])
