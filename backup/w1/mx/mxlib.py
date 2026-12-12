"""중등 수학 새 학기(자이스토리 중등수학 1-1~3-2 유형 참고, 2026-12-12) 공통: 문제 추가 함수·빌드
단원 모듈: U=(uid,'제목'), TIP, TRAP, NOTE=dict(flow,L,kw), NF=[(소제목 앞부분, svg함수, 설명)], P(문제: a()로 추가)
빌드: python3 build.py KEY"""
import sys,math,re,zlib,json,collections
sys.path.insert(0,'/home/claude/w1/m2n');sys.path.insert(0,'/home/claude/w1/m2x');sys.path.insert(0,'/home/claude/w1/m2')
from xq import *        # fig, tri_sss, on, inter, foot, two, grid_xy, pf, tree, F,P,R,B,K
from figlib import lerp, mid
def mk():
    XP=[]
    def a(t,q,o,st,fg=None,wr=None,ans=None,xs=3):
        d=dict(t=t,q=q,st=st,xs=xs)
        if ans is None: d['o']=o
        else: d['ans']=ans
        if fg: d['fig']=fg
        if wr: d['wr']=wr
        XP.append(d)
    return XP,a
def deg(p,q,ang,L):
    """p에서 각 ang(도) 방향으로 L만큼"""
    return (p[0]+L*math.cos(math.radians(ang)),p[1]+L*math.sin(math.radians(ang)))
def coord(sol,pts=None,lines=(),rng=(-5,5,-5,5),w=300,h=280,curves=(),lab=True,shade=None,fill=()):
    """좌표평면: pts {이름:(x,y)}, lines [(기울기,절편,색)], curves [(함수,색)]"""
    xa,xb,ya,yb=rng;k=min((w-30)/(xb-xa),(h-30)/(yb-ya));ox=15-xa*k;oy=h-15+ya*k
    f=F(w,h,sol);m=lambda x,y:(ox+x*k,oy-y*k)
    for x in range(xa,xb+1): f.L(m(x,ya),m(x,yb),c='#e2e2e2',w=.8)
    for y in range(ya,yb+1): f.L(m(xa,y),m(xb,y),c='#e2e2e2',w=.8)
    f.L(m(xa,0),m(xb,0),w=1.3);f.L(m(0,ya),m(0,yb),w=1.3)
    f.T((m(xb,0)[0]-6,m(xb,0)[1]+14),'x',it=True,size=13);f.T((m(0,yb)[0]+10,m(0,yb)[1]+8),'y',it=True,size=13);f.T((m(0,0)[0]-9,m(0,0)[1]+13),'O',it=True,size=12)
    for x in range(xa,xb+1):
        if x and x%max(1,(xb-xa)//10)==0: f.T((m(x,0)[0],m(x,0)[1]+13),str(x),size=10,c='#666')
    for y in range(ya,yb+1):
        if y and y%max(1,(yb-ya)//10)==0: f.T((m(0,y)[0]-9,m(0,y)[1]+4),str(y),size=10,c='#666')
    for poly,c in fill: f.poly([m(*p) for p in poly],fill=c,stroke='none',w=0,op=.25)
    def clipseg(fn,c):
        ps=[];N=200
        for i in range(N+1):
            x=xa+(xb-xa)*i/N;y=fn(x)
            if y is None or y<ya-.01 or y>yb+.01:
                if len(ps)>1: f.el.append('<polyline points="'+' '.join(f'{a:.1f},{b:.1f}' for a,b in ps)+f'" fill="none" stroke="{c}" stroke-width="2"/>')
                ps=[];continue
            ps.append(m(x,y))
        if len(ps)>1: f.el.append('<polyline points="'+' '.join(f'{a:.1f},{b:.1f}' for a,b in ps)+f'" fill="none" stroke="{c}" stroke-width="2"/>')
    for sl,b0,c in lines: clipseg(lambda x:sl*x+b0,c)
    for fn,c in curves: clipseg(fn,c)
    for n,(x,y) in (pts or {}).items():
        f.dot(m(x,y),r=3.2)
        if lab: f.T((m(x,y)[0]+7,m(x,y)[1]-8),n,size=12,anchor='start')
    return f.out()
CIR='①②③④⑤'
import collections as _c
UNIT=r'(\s*(?:cm²|cm³|km²|cm|km|m|가지|개|명|번|배|분|원|°|점|π cm³|π|cm²|권|살|시간|일|g|kg|L|%))?$'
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
def build(KEY,mods,out_dir):
    import importlib
    D=[];UN=[];SD={'notes':[],'qs':[],'lyx':{},'units':[]};NFIG={};bad=[];nfig=0
    cnt={i:0 for i in range(1,6)}
    for mn in mods:
        m=importlib.import_module(mn);uk,uname=m.U;UN.append((uk,uname));SD['units'].append((uk,uname))
        Q=[]
        for p in m.P:
            t=p['t'];fg=p.get('fig')
            if 'ans' in p:
                st=p['st'];n=len(st);c1=max(1,round(n*.4));c2=max(c1+1,n-1) if n>2 else n
                rub=[f'1단계 (40%): {"; ".join(st[:c1])}',f'2단계 (40%): {"; ".join(st[c1:c2]) or "식을 세워 계산하기"}',f'3단계 (20%): 답 {p["ans"]} 쓰기']
                q=dict(t=t,q=p['q']+' (풀이 과정을 쓰고 답을 구하시오.) [서술형]',ex='[예시 답안]\n'+steps(st)+f'\n답: {p["ans"]}\n[채점 기준]\n'+'\n'.join(rub)+f'\n[핵심] {m.TIP}')
            else:
                o,wr0=rebal(p['o'],p.get('wr'),uk+t,zlib.crc32(p['q'].encode()));p=dict(p,wr=wr0)
                if len(o)!=5 or len(set(o))!=5: bad.append((uk,p['q'][:30]))
                ex=f'[정답 ①] {o[0]}\n[풀이]\n'+steps(p['st'])
                if p.get('wr'): ex+='\n[오답 바로잡기]\n'+'\n'.join(f'{CIR[k-1]} {o[k-1]} → {v}' for k,v in sorted(p['wr'].items()))
                ex+=f'\n[핵심] {m.TIP}'+(f'\n[함정 주의] {m.TRAP}' if t!='b' else '')
                q=dict(t=t,q=p['q'],o=o[:],a=1,ex=ex)
            if fg:
                q['extra']=fg(False);sv=fg(True)
                if sv!=q['extra']: q['ex']+='\n<b>[해설 그림]</b>'+sv
            q['_hot']=p.get('xs',3);Q.append(q)
        Q.sort(key=lambda q:('beh'.index(q['t']),-q['_hot']))
        for q in Q: q['q']='★'*q.pop('_hot')+' '+q['q']
        def num(x):
            x=re.sub(r'\s*(cm²|cm³|cm|m²|km|m|가지|개|명|번|배|분|원|°|점|권|살|시간|일|g|kg|L|%)$','',x.strip())
            try:
                if re.fullmatch(r'-?\d+/\d+',x): a_,b_=x.split('/');return int(a_)/int(b_)
                return float(x)
            except: return None
        for q in Q:
            if not q.get('o'): continue
            o=q['o'];ans=o[0]
            if all(num(x) is not None for x in o): new=sorted(o,key=num)
            else:
                tgt=min(cnt,key=lambda k:(cnt[k],(zlib.crc32(q['q'].encode())+k)%5));new=[None]*5;sh=tgt-1
                for i,x in enumerate(o): new[(i+sh)%5]=x
            mp={i:new.index(o[i]) for i in range(5)};q['o']=new;q['a']=new.index(ans)+1;cnt[q['a']]+=1
            L=q['ex'].split('\n');out=[];buf=[]
            for l in L:
                if l.startswith('[정답 ①]'): out.append(f'[정답 {CIR[q["a"]-1]}]'+l[6:]);continue
                if l[:1] in CIR and ' → ' in l: buf.append(CIR[mp[CIR.index(l[0])]]+l[1:]);continue
                if buf: out.extend(sorted(buf,key=lambda s:CIR.index(s[0])));buf=[]
                out.append(l)
            if buf: out.extend(sorted(buf,key=lambda s:CIR.index(s[0])))
            q['ex']='\n'.join(out)
        for i,q in enumerate(Q):
            q['id']=f'{uk}_{q["t"]}{i}';q['u']=uk;D.append(q)
            if q.get('o') and q['t']!='h' and len([x for x in SD['qs'] if x[0]==uk])<20:
                SD['qs'].append([uk,q['q'],q['o'],q['a']-1,q['ex'].split('\n<b>')[0]])
        N=m.NOTE;plain=[re.sub(r'\{\{(.*?)\}\}',r'\1',l) for l in N['L']]
        SD['notes'].append([uk,uname.split(' ',1)[1] if ' ' in uname else uname,N['flow'],plain,[N['kw']]])
        SD['lyx'][uk]=[f'📌 {uname} · 시험 대비 빈칸']+N['L']+['▶ '+N['kw']]
        NFIG[uk]=[[k,fn(),cap] for k,fn,cap in m.NF];nfig+=len(m.NF)
        for k,_,_ in m.NF:
            if not any(re.sub(r'^▶\s*','',l).startswith(k) for l in plain): bad.append((uk,'NF키 없음',k))
    js='window.TQD=window.TQD||{};TQD["%s"]='%KEY+json.dumps({'units':UN,'D':D},ensure_ascii=False)+';'
    open(f'{out_dir}/tqd_{KEY}.js','w').write(js.replace('</','<\\/'))
    json.dump(SD,open(f'{out_dir}/sdx_{KEY}.json','w'),ensure_ascii=False)
    open(f'{out_dir}/efig_{KEY}.js','w').write(('window.EFIG=window.EFIG||{};Object.assign(EFIG,'+json.dumps(NFIG,ensure_ascii=False)+');').replace('</','<\\/'))
    c=collections.Counter((q['u'],q['t']) for q in D);figs=collections.Counter(q['u'] for q in D if q.get('extra'))
    print(KEY,'총',len(D),'오류',bad);print(sorted(c.items()));print('그림문제',dict(figs),'요점그림',nfig)
    print('정답분포',sorted(collections.Counter(q['a'] for q in D if q.get('o')).items()))
def cc(A,B,C):
    ax,ay=A;bx,by=B;cx,cy=C;d=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    ux=((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
    uy=((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d
    return (ux,uy)
def ic(A,B,C):
    a=math.dist(B,C);b=math.dist(A,C);c=math.dist(A,B);s=a+b+c
    return ((a*A[0]+b*B[0]+c*C[0])/s,(a*A[1]+b*B[1]+c*C[1])/s)
def inr(A,B,C):
    a=math.dist(B,C);b=math.dist(A,C);c=math.dist(A,B);s=(a+b+c)/2
    return math.sqrt(s*(s-a)*(s-b)*(s-c))/s
def tri_ang(Bang,Cang,BC=8):
    """∠B, ∠C(도)와 BC로 A,B,C"""
    tb=math.tan(math.radians(Bang));tc=math.tan(math.radians(Cang));x=BC*tc/(tb+tc);return (x,x*tb),(0,0),(BC,0)
def T3(A,B,C,**k): return dict(A=A,B=B,C=C,**k)

def iso(top,base=8,apex=40,s=None):
    """꼭지각 apex인 이등변삼각형 A(위), B, C"""
    h=(base/2)/math.tan(math.radians(apex/2));return {'A':(base/2,h),'B':(0,0),'C':(base,0)}
