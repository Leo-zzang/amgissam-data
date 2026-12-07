import json,re
h=json.load(open('h1study.json'))
DATE=r'\d{4}(?:\.\d{1,2}){0,2}(?:s|년대)?'
B=lambda t:'{{'+t+'}}'
def rhs(line,sep):
    # blank text right after sep up to delimiter
    return re.sub(re.escape(sep)+r'\s*([^/↔,→=()]+?)(?=\s*(?:/|↔|,|→|=|\(|$))',lambda m:sep+' '+B(m.group(1).strip()),line)
def blank(p,qa=False):
    if qa: return rhs(p,'→')
    mm=re.match(r'^(순서)\s*[:：]\s*(.*)$',p)
    if mm:
        it=mm.group(2).split(' → ');it=[B(x) if i in (1,3) else x for i,x in enumerate(it)];return '순서: '+' → '.join(it)
    LAB=('시련','그늘','극복','후유증','헌법','강압','일본','북한','전쟁 결과')
    mm=re.match(r'^('+'|'.join(LAB)+r')\s*[:：]\s*([^,·(→/]{2,16})(.*)$',p)
    if mm: return mm.group(1)+': '+B(mm.group(2).strip())+mm.group(3)
    o=p
    d=re.search(DATE,o)
    m=re.match(r'^(?:'+DATE+r'\s*)?([^:：]{2,20}?)\s*[:：]\s*([^,·(→/]{2,16})',o)
    if m:
        a=m.group(1).strip();o=o.replace(a,B(a),1)
        if not d:
            b=m.group(2).strip();o=o.replace(b,B(b),1)
    else:
        m=re.match(r'^(?:'+DATE+r')\S*\s+([^,(→]{2,18})',o)
        if m: a=m.group(1).strip();o=o.replace(a,B(a),1)
        else:
            m=re.search(r'→\s*([^,→()/]{2,16})\s*$',o)
            if m: a=m.group(1).strip();o=o[:m.start(1)]+B(a)+o[m.start(1)+len(a):]
    inside=any(d and d.group(0) in x for x in __import__('re').findall(r'\{\{(.*?)\}\}',o))
    if d and not inside and '{{'+d.group(0) not in o:
        o=o[:d.start()]+B(d.group(0))+o[d.end():] if o.find(d.group(0))==d.start() else o.replace(d.group(0),B(d.group(0)),1)
    return o
def tip(t):
    if '=' in t: return rhs(t,'=')
    return blank(t)
R={}
for n in h['notes']:
    qa=n[0]=='15'
    R['h'+n[0]]=['📌 '+n[1]+' · 요점정리']+[blank(p,qa) for p in n[3]]+['💡 '+tip(t) for t in n[4]]
json.dump(R,open('h1_blank.json','w'),ensure_ascii=False)
for k in R: print(k);print('\n'.join(R[k]))
