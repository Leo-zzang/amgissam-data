import json,re
src=open('kblank.py').read().split('R={}')[0]
exec(src.replace("h=json.load(open('h1study.json'))",""))
P=r'(으로|에게|에서|이|가|은|는|을|를|의|로|와|과)$'
def shorten(t):
    if len(t)<=10: return t
    out=[]
    for w in t.split():
        w2=re.sub(P,'',w) if len(w)>2 else w
        if out and len(' '.join(out+[w2]))>9: break
        out.append(w2)
        if w2!=w: break
    return ' '.join(out) or t[:8]
def fixlong(l):
    return re.sub(r'\{\{(.*?)\}\}',lambda m:'{{'+shorten(m.group(1))+'}}' if len(m.group(1))>10 else m.group(0),l)
# move text cut from blank back out: rebuild by replacing in original
def fixline(orig,l):
    out=orig;pos=0
    for t in re.findall(r'\{\{(.*?)\}\}',l):
        s=shorten(t) if len(t)>10 else t
        k=out.find(s,pos)
        if k<0: continue
        out=out[:k]+'{{'+s+'}}'+out[k+len(s):];pos=k+len(s)+4
    return out
def seggy(orig):
    segs=[x.strip() for x in re.split(r'[,·/()→:=↔+]',orig) if x.strip()]
    good=[s for s in segs if 2<=len(s)<=12 and not re.search(r'(다|함|음|됨|요구|주장|강화|유지)$',s)]
    out=orig;n=0;pos=0
    for s in good[:2 if len(orig)>22 else 1]:
        s=shorten(s);k=out.find(s,pos)
        if k<0: continue
        out=out[:k]+'{{'+s+'}}'+out[k+len(s):];pos=k+len(s)+4;n+=1
    return out
d=json.load(open('m2study.json'))
R={}
for n in d['notes']:
    L=['📌 '+n[1]+' · 핵심요점정리']
    for p in n[3]:
        b=fixline(p,blank(p))
        if '{{' not in b: b=seggy(p)
        L.append(b)
    for t in n[4]:
        b=fixline(t,tip(t))
        if '{{' not in b: b=seggy(t)
        L.append('💡 '+b)
    R[n[0]]=L
json.dump(R,open('m2_blank.json','w'),ensure_ascii=False)
for k in R: print('\n'.join(R[k]))

def clean(t):
    t=re.sub(r'\s*→$','',t).strip()
    if t.count('(')>t.count(')'): t=t[:t.index('(')].strip()
    if t.count("'")%2: t=t.replace("'",'')
    t=re.sub(r'^원래\s+','',t)
    if ' 등 ' in t+' ': t=t.split(' 등')[0]
    w=t.split()
    if w and len(w[-1])>2: w[-1]=re.sub(r'(으로|에게|에서|이|가|은|는|을|를|의|에|로|와|과)$','',w[-1])
    if w and re.search(r'(지|고|며)$',w[-1]) and len(w)>1: w=w[:-1]
    return ' '.join(w)
def post(l):
    def f(m):
        c=clean(m.group(1))
        if len(c)<2: return m.group(1)
        return '{{'+c+'}}'+m.group(1)[m.group(1).find(c)+len(c):] if c in m.group(1) else '{{'+c+'}}'
    return re.sub(r'\{\{(.*?)\}\}',f,l)
MAN={"'대표 없이 과세 없다'":"{{'대표 없이 과세 없다'}}","오언 등 초기 사회주의":"{{오언}} 등 초기 사회주의","나폴레옹 전쟁 → 유럽에":None,"형식에 얽매이지":None}
for k in R:
    R[k]=[R[k][0]]+[post(l) for l in R[k][1:]]
R['w01'][5]="인지세법 등 영국의 과세 → {{'대표 없이 과세 없다'}}"
R['w03'][8]="{{오언}} 등 초기 사회주의, {{마르크스}}의 사회주의"
R['w02'][10]='💡 나폴레옹 전쟁 → 유럽에 {{자유주의}}·{{민족주의}} 확산'
R['k11'][3]='{{사설시조}}: 형식에 얽매이지 않고 {{감정을 솔직하게}} 표현'
json.dump(R,open('m2_blank.json','w'),ensure_ascii=False)
print('=====POST')
for k in R:
    for l in R[k]:
        if re.search(r'\{\{[^}]*[(→\']|\{\{[^}]{11,}\}\}',l): print(k,l)
print(R['w01'][5],R['w03'][8],R['w02'][10],R['k11'][3],sep='\n')
