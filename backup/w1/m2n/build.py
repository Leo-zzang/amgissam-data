"""중2 수학 2학기 2회고사(키 M) — 개념플러스유형 2-2 교사용부록 유형·순서 기준 변형 문제(2026-12-07 재작성)
각 단원 모듈 uXX.py: U=(키, 이름, 팁, 함정), P=[dict(t,q,o|ans,st,fig,wr)]  o는 정답이 첫 번째
출력: tqd_M2.js (TQD["M"])"""
import sys, json, re, zlib, importlib, collections
sys.path.insert(0,'/home/claude/w1/m2'); sys.path.insert(0,'/home/claude/w1/tq'); sys.path.insert(0,'/home/claude/w1/m2n')
CIR='①②③④⑤'
MODS=['u1','u2','u3','u4','u5','u6']
from add_figs import FIG
def steps(l): return '\n'.join(f'{i+1}) {s}' for i,s in enumerate(l))
def solfig(s): return '\n<b>[해설 그림]</b>'+s if s else ''
D=[];UN=[];bad=[]
for mn in MODS:
    m=importlib.import_module(mn); uk,uname,tip,trap=m.U; UN.append((uk,uname)); Q=[]
    for p in m.P:
        t=p['t']; fig=p.get('fig') or next((f for k,f in FIG.items() if p['q'].startswith(k)),None)
        if 'ans' in p:   # 서술형
            st=p['st']; n=len(st); c1=max(1,round(n*.4)); c2=max(c1+1,n-1) if n>2 else n
            rub=[f'1단계 (40%): {"; ".join(st[:c1])}',f'2단계 (40%): {"; ".join(st[c1:c2]) or "식을 세워 계산하기"}',f'3단계 (20%): 답 {p["ans"]} 쓰기']
            q=dict(t=t,q=p['q']+' (풀이 과정을 쓰고 답을 구하시오.) [서술형]',ex='[예시 답안]\n'+steps(st)+f'\n답: {p["ans"]}\n[채점 기준]\n'+'\n'.join(rub)+f'\n[핵심] {tip}')
            if fig: q['extra']=fig(False); q['ex']+=solfig(fig(True))
            Q.append(q); continue
        o=p['o']
        if len(o)!=5 or len(set(o))!=5: bad.append((uk,p['q'][:30],'opts'))
        ex=f'[정답 ①] {o[0]}\n[풀이]\n'+steps(p['st'])
        if p.get('wr'): ex+='\n[오답 바로잡기]\n'+'\n'.join(f'{CIR[k-1]} {o[k-1]} → {v}' for k,v in sorted(p['wr'].items()))
        ex+=f'\n[핵심] {tip}'+(f'\n[함정 주의] {trap}' if t!='b' else '')
        q=dict(t=t,q=p['q'],o=o[:],a=1,ex=ex)
        if fig: q['extra']=fig(False); q['ex']+=solfig(fig(True))
        Q.append(q)
    # 정답 위치 분산 (숫자 보기는 오름차순 유지)
    cnt={i:0 for i in range(1,6)}
    def num(x):
        x=re.sub(r'\s*(cm²|cm³|cm|km|m|가지|개|명|번|배|°|점)$','',x.strip())
        try:
            if '/' in x and re.fullmatch(r'-?\d+/\d+',x): a,b=x.split('/'); return int(a)/int(b)
            return float(x)
        except: return None
    for q in Q:
        if not q.get('o'): continue
        o=q['o']; ans=o[0]
        if True:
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
