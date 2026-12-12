"""중2 수학 2학기 2회고사(키 M) — 개념플러스유형 2-2 교사용부록 유형·순서 기준 변형 문제(2026-12-07 재작성)
각 단원 모듈 uXX.py: U=(키, 이름, 팁, 함정), P=[dict(t,q,o|ans,st,fig,wr)]  o는 정답이 첫 번째
출력: tqd_M2.js (TQD["M"])"""
import sys, json, re, zlib, importlib, collections
sys.path.insert(0,'/home/claude/w1/m2'); sys.path.insert(0,'/home/claude/w1/tq'); sys.path.insert(0,'/home/claude/w1/m2n')
CIR='①②③④⑤'
MODS=['u0','u1','u2','u3','u4','u5','u6']
from add_figs import FIG
sys.path.insert(0,'/home/claude/w1/m2x'); from fig_attach import FIG2; FIG.update(FIG2)
from stars import stars as _stars

UNIT=r'(\s*(?:cm²|cm³|km²|cm|km|m|가지|개|명|번|배|분|원|°|점|π cm³|π))?$'
def split_num(x):
    m=re.fullmatch(r'(-?\d+(?:\.\d+)?)'+UNIT,x.strip())
    return (float(m.group(1)),m.group(2) or '') if m else None
def fmtn(v,dec):
    return str(int(round(v))) if abs(v-round(v))<1e-9 else f'{v:.{dec}f}'.rstrip('0').rstrip('.')
TCNT=collections.defaultdict(lambda:{i:0 for i in range(1,6)})
def rebal(o,wr,key,seed):
    sp=[split_num(x) for x in o]
    if any(z is None for z in sp) or len(set(z[1] for z in sp))!=1: return o,wr
    unit=sp[0][1];a=sp[0][0];dec=max((len(x.split(' ')[0].split('.')[1]) if '.' in x.split(' ')[0] else 0) for x in o)
    ds=[z[0] for z in sp[1:]];cnt=TCNT[key]
    order=sorted(range(1,6),key=lambda k:(cnt[k],(seed+k)%5))
    step=(10**-dec) if dec else max(1,round(abs(a)*.15))
    if dec: step=0.5 if abs(a)<20 else 1
    for tgt in order:
        ns=tgt-1;nl=5-tgt
        sm=sorted([d for d in ds if d<a],reverse=True)[:ns];lg=sorted([d for d in ds if d>a])[:nl]
        k=1;guard=0
        while len(sm)<ns and guard<50:
            c=round((min(sm+[a]))-step*k,dec);k+=1;guard+=1
            if c>0 and c not in sm and c!=a: sm.append(c)
        k=1
        while len(lg)<nl: 
            c=round(max(lg+[a])+step*k,dec);k+=1
            if c not in lg: lg.append(c)
        if len(sm)==ns:
            cnt[tgt]+=1
            vals=[a]+sm+lg; nw=[fmtn(v,dec)+unit for v in vals]
            keep={x for x in nw}
            wr2={}
            for kk,v in (wr or {}).items():
                old=o[kk-1]
                if old in nw: wr2[nw.index(old)+1]=v
            return nw,wr2
    return o,wr
def steps(l): return '\n'.join(f'{i+1}) {s}' for i,s in enumerate(l))
def solfig(s): return '\n<b>[해설 그림]</b>'+s if s else ''
D=[];UN=[];bad=[]
for mn in MODS:
    m=importlib.import_module(mn); uk,uname,tip,trap=m.U; UN.append((uk,uname)); Q=[]
    try: XP=importlib.import_module('x_'+mn).XP   # 자이스토리 중등수학 2-2 유형 참고 그림 문제(2026-12-12)
    except ModuleNotFoundError: XP=[]
    for p in m.P+XP:
        if any((p['q'].startswith(d) if isinstance(d,str) else (p['t']==d[0] and p['q'].startswith(d[1]))) for d in getattr(m,'DROP',[])): continue
        t=p['t']; fig=p.get('fig') or next((f for k,f in FIG.items() if p['q'].startswith(k)),None)
        if 'ans' in p:   # 서술형
            st=p['st']; n=len(st); c1=max(1,round(n*.4)); c2=max(c1+1,n-1) if n>2 else n
            rub=[f'1단계 (40%): {"; ".join(st[:c1])}',f'2단계 (40%): {"; ".join(st[c1:c2]) or "식을 세워 계산하기"}',f'3단계 (20%): 답 {p["ans"]} 쓰기']
            q=dict(t=t,q=p['q']+' (풀이 과정을 쓰고 답을 구하시오.) [서술형]',ex='[예시 답안]\n'+steps(st)+f'\n답: {p["ans"]}\n[채점 기준]\n'+'\n'.join(rub)+f'\n[핵심] {tip}')
            if fig: q['extra']=fig(False); q['ex']+=solfig(fig(True))
            q['_hot']=p.get('xs') or _stars(uk,p['q'],p.get('k')); Q.append(q); continue
        o,wr0=rebal(p['o'],p.get('wr'),uk+t,zlib.crc32(p['q'].encode()))
        p=dict(p,wr=wr0)
        if len(o)!=5 or len(set(o))!=5: bad.append((uk,p['q'][:30],'opts'))
        ex=f'[정답 ①] {o[0]}\n[풀이]\n'+steps(p['st'])
        if p.get('wr'): ex+='\n[오답 바로잡기]\n'+'\n'.join(f'{CIR[k-1]} {o[k-1]} → {v}' for k,v in sorted(p['wr'].items()))
        ex+=f'\n[핵심] {tip}'+(f'\n[함정 주의] {trap}' if t!='b' else '')
        q=dict(t=t,q=p['q'],o=o[:],a=1,ex=ex)
        if fig: q['extra']=fig(False); q['ex']+=solfig(fig(True))
        q['_hot']=p.get('xs') or _stars(uk,p['q'],p.get('k')); Q.append(q)
    # 빈출 별표(★ 1~5) 붙이고 단계 안에서 별 많은 순으로
    Q.sort(key=lambda q:('beh'.index(q['t']),-q['_hot']))
    for q in Q: q['q']='★'*q.pop('_hot')+' '+q['q']
    # 정답 위치 분산 (숫자 보기는 오름차순 유지)
    cnt={i:0 for i in range(1,6)}
    def num(x):
        x=re.sub(r'\s*(cm²|cm³|km²|cm|km|m|가지|개|명|번|배|분|원|°|점)$','',x.strip())
        try:
            if '/' in x and re.fullmatch(r'-?\d+/\d+',x): a,b=x.split('/'); return int(a)/int(b)
            return float(x)
        except: return None
    for q in Q:
        if not q.get('o'): continue
        o=q['o']; ans=o[0]
        if all(num(x) is not None for x in o):
            new=sorted(o,key=num)
        else:
            tgt=min(cnt,key=lambda k:(cnt[k],(zlib.crc32(q['q'].encode())+k)%5)); new=[None]*5; sh=tgt-1
            for i,x in enumerate(o): new[(i+sh)%5]=x
        mp={i:new.index(o[i]) for i in range(5)}
        q['o']=new; q['a']=new.index(ans)+1; cnt[q['a']]+=1
        # 보기 번호 다시 매기기 + 오답 바로잡기 순서 정렬
        L=q['ex'].split('\n'); out=[]; buf=[]
        for l in L:
            if l.startswith('[정답 ①]'): out.append(f'[정답 {CIR[q["a"]-1]}]'+l[6:]); continue
            if l[:1] in CIR and ' → ' in l: buf.append(CIR[mp[CIR.index(l[0])]]+l[1:]); continue
            if buf: out.extend(sorted(buf,key=lambda s:CIR.index(s[0]))); buf=[]
            out.append(l)
        if buf: out.extend(sorted(buf,key=lambda s:CIR.index(s[0])))
        q['ex']='\n'.join(out)
    for i,q in enumerate(Q): q['id']=f'{uk}_{q["t"]}{i}'; q['u']=uk; D.append(q)
c=collections.Counter((q['u'],q['t']) for q in D)
print('총',len(D),'오류',bad); print(sorted(c.items()))
print('정답분포',sorted(collections.Counter((q['t'],q['a']) for q in D if q.get('o')).items()))
js='window.TQD=window.TQD||{};TQD["M"]='+json.dumps({'units':UN,'D':D},ensure_ascii=False)+';'
js=js.replace('</','<\\/'); open('/home/claude/w1/m2n/tqd_M2.js','w').write(js); print('size',len(js.encode()))
