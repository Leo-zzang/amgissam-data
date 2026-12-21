"""중등 수학 새 학기(중등수학 1-1~3-2 유형 참고, 2026-12-12) 공통: 문제 추가 함수·빌드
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
NOGEN=False  # True면 오답 보기를 새로 만들지 않음(고2 대수)
NOGEN_MAX=1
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
        if NOGEN:
            if (ns-len(sm))+(nl-len(lg))>NOGEN_MAX: continue
            vs=sorted(set([a]+ds));gaps=[y-x for x,y in zip(vs,vs[1:]) if y-x>0]
            step=min(gaps) if gaps else step
            if dec==0: step=max(1,round(step))
        elif ('π' in unit or '°' in unit) and (len(sm)<ns or len(lg)<nl): continue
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
            vals=[a]+sm+lg; nw=[re.sub(r'^(-?)1(?=[π√a-zA-Z])',r'\1',fmtn(v,dec)+unit) for v in vals]
            keep={x for x in nw}
            wr2={}
            for kk,v in (wr or {}).items():
                old=o[kk-1]
                if old in nw: wr2[nw.index(old)+1]=v
            return nw,wr2
    return o,wr
def steps(l): return '\n'.join(f'{i+1}) {s}' for i,s in enumerate(l))
PASTEL=['#eef3fb','#fdf0dc','#e7f5e9','#f6e8f4','#fffdf3','#fff3d6','#e3ecf8','#fbefe0','#f5e1c8','#efd3b0','#dfe9f7','#cddcf1','#f6d5d5','#9fc5e8','#ddd','#e6e6e6','#fff']
ITAL=re.compile(r"^(?:[A-Z][′']?|[A-Z]\(.*\)|[a-z]|[A-Z]{2}|[a-z][a-z]?\s?[cm]*)$")
def tb(svg):
    """교과서풍 정리: 파스텔 채우기 제거, 색칠 부분은 회색, 굵은 글씨 해제, 점 이름 기울임, 선 굵기·점 크기 줄이기"""
    for c in PASTEL: svg=svg.replace(f'fill="{c}"','fill="#ffffff"')
    svg=svg.replace('fill="#cfe3f7"','fill="#d9d9d9"').replace('fill="#f6b26b"','fill="#bdbdbd"')
    svg=re.sub(r'fill="#1f5fbf" fill-opacity="[0-9.]+"','fill="#9e9e9e" fill-opacity=".28"',svg)
    svg=re.sub(r'fill="#1f5fbf" stroke="none" stroke-width="0" fill-opacity','fill="#9e9e9e" stroke="none" stroke-width="0" fill-opacity',svg)
    svg=svg.replace('stroke="#e2e2e2"','stroke="#eeeeee"').replace('stroke="#e6e6e6"','stroke="#eeeeee"').replace('stroke="#bbb"','stroke="#dddddd"')
    svg=re.sub(r'stroke-width="(2\.[2-9]|3(?:\.\d)?)"','stroke-width="1.8"',svg)
    svg=re.sub(r'stroke-width="1\.[5-9]"','stroke-width="1.4"',svg)
    svg=re.sub(r'(<circle [^>]*r=")(3\.[3-9]|[4-9](?:\.\d)?)(")',lambda m:m.group(1)+'2.8'+m.group(3),svg)
    def tx(m):
        attrs,body=m.group(1),m.group(2)
        attrs=attrs.replace(' font-weight="700"','').replace('fill="#1f5fbf"','fill="#222"')
        if ITAL.match(body) and 'font-style' not in attrs and not re.match(r'^[a-z]{2,}$',body): attrs+=' font-style="italic"'
        return f'<text{attrs}>{body}</text>'
    svg=re.sub(r'<text([^>]*)>([^<]*)</text>',tx,svg)
    return svg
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
                q['extra']=tb(fg(False));sv=tb(fg(True))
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
        NFIG[uk]=[[k,tb(fn()),cap] for k,fn,cap in m.NF];nfig+=len(m.NF)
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

# ---- 수·연산 그림 도구 (중1) ----
def numline(sol,pts=(),rng=(-5,5),step=1,w=340,h=86,every=1,show=True,arcs=(),hl=()):
    """수직선. pts=[(이름,값)] 점 위에 이름, 값은 숨김(show=False)도 가능. arcs=[(a,b,글자)] 위쪽 호. hl=빨강 이름(해설)"""
    a,b=rng;f=F(w,h,sol);x0,x1=22,w-22;y=h-34;k=(x1-x0)/(b-a);m=lambda v:x0+(v-a)*k
    f.L((x0-12,y),(x1+12,y),w=1.5);f.path(f'M{x1+12},{y} l-8,-4 l0,8 z',fill=K,w=0)
    v=a;i=0
    while v<=b+1e-9:
        f.L((m(v),y-5),(m(v),y+5),w=1.1)
        if show and i%every==0: f.T((m(v),y+20),fmtn(v,2) if v!=int(v) else str(int(v)),size=12,c='#444')
        v+=step;i+=1
    for s,e,t in arcs:
        xs,xe=m(s),m(e);mx_=(xs+xe)/2;f.path(f'M{xs:.1f},{y-6} Q{mx_:.1f},{y-40} {xe:.1f},{y-6}',c=B,w=1.3);f.T((mx_,y-28),t,size=12,c=B)
    for n,val in pts:
        c=R if (sol and n in hl) else K;f.dot((m(val),y),c=c,r=3.6);f.T((m(val),y-12),n,size=14,bold=True,c=c,it=len(n)==1 and n.isalpha())
    return f.out()
def ftree(sol,n,hide=None,w=300,h=None):
    """소인수분해 나뭇가지. hide={값:'글자'} 로 가린다"""
    hide=hide or {};rows=[];x=n
    while True:
        p=next(d for d in range(2,x+1) if x%d==0)
        if p==x: break
        rows.append((x,p));x//=p
    h=h or 40+52*len(rows);f=F(w,h,sol);cx=w/2-40;y=24
    def tx(v,pos):
        if sol: return str(v)
        if pos in hide: return hide[pos]
        return hide.get(v,str(v)) if isinstance(hide.get(v,''),str) else str(v)
    f.T((cx,y),tx(n,('q',-1)),size=15,bold=True)
    for i,(x,p) in enumerate(rows):
        q=x//p;f.L((cx-4,y+6),(cx-30,y+34));f.L((cx+4,y+6),(cx+30,y+34))
        f.T((cx-34,y+48),tx(p,('p',i)),size=15,bold=True);cx+=34;y+=52;f.T((cx,y),tx(q,('q',i)),size=15,bold=True)
    return f.out()
def ladder(sol,nums,divs,hide=None,w=260):
    """공약수로 나누기(거꾸로 나눗셈). hide={(행,열):'글자'} 열 0=나눈 수"""
    hide=hide or {};rows=[list(nums)]
    for d in divs: rows.append([x//d if x%d==0 else x for x in rows[-1]])
    h=30+34*len(rows);f=F(w,h,sol);x0=60;cw=54
    def tx(r,c,v): return str(v) if sol or (r,c) not in hide else hide[(r,c)]
    for r,row in enumerate(rows):
        y=26+34*r
        if r<len(divs):
            f.T((x0-22,y+5),tx(r,0,divs[r]),size=15,bold=True);f.L((x0-8,y-12),(x0-8,y+12));f.path(f'M{x0-8},{y+12} Q{x0-8},{y+16} {x0},{y+16} L{x0+cw*len(row)-10},{y+16}',w=1.5)
        for c,v in enumerate(row): f.T((x0+cw*c+cw/2-6,y+5),tx(r,c+1,v),size=15,bold=True)
    return f.out()
def venn(sol,a_only,both,b_only,la='A',lb='B',w=330,h=190,title=None):
    f=F(w,h,sol);f.ell((125,100),88,72,stroke=B,fill=B,op=.08);f.ell((205,100),88,72,stroke=R,fill=R,op=.06)
    f.ell((125,100),88,72,stroke=B);f.ell((205,100),88,72,stroke=R)
    f.T((70,30),la,size=14,bold=True,c=B);f.T((262,30),lb,size=14,bold=True,c=R)
    def put(items,cx):
        for i,t in enumerate(items): f.T((cx,80+i*20-(len(items)-1)*6),str(t),size=13)
    put(a_only,85);put(both,165);put(b_only,245)
    if title: f.T((w/2,h-6),title,size=12,c='#555')
    return f.out()
def table(sol,rows,cw=None,rh=30,w=None,hl=(),bold_first=True):
    """표. rows=[[셀,...],...]. hl=[(r,c)] 빨강(해설)"""
    n=len(rows[0]);cw=cw or [max(46,min(90,14*max(len(str(r[c])) for r in rows)+18)) for c in range(n)]
    W=w or sum(cw)+4;H=rh*len(rows)+4;f=F(W,H,sol);x=2
    xs=[2];[xs.append(xs[-1]+c) for c in cw]
    for r,row in enumerate(rows):
        y=2+rh*r
        if bold_first and r==0: f.poly([(2,y),(xs[-1],y),(xs[-1],y+rh),(2,y+rh)],fill='#eef3fb',stroke=K,w=1)
        for c,t in enumerate(row):
            f.poly([(xs[c],y),(xs[c+1],y),(xs[c+1],y+rh),(xs[c],y+rh)],w=1)
            f.T(((xs[c]+xs[c+1])/2,y+rh/2+5),str(t),size=13,bold=(r==0 and bold_first) or (c==0 and bold_first),c=R if (sol and (r,c) in hl) else K)
    return f.out()
def tiles(sol,W,H,s,w=300,h=200,show_grid=True,lw=None,lh=None):
    """W×H 직사각형을 s×s 정사각형으로 채운 그림"""
    k=min((w-60)/W,(h-50)/H);f=F(w,h,sol);x0=(w-W*k)/2;y0=(h-H*k)/2-4
    if show_grid and s:
        for i in range(1,int(W/s)): f.L((x0+i*s*k,y0),(x0+i*s*k,y0+H*k),c='#9bb3d8',w=1)
        for j in range(1,int(H/s)): f.L((x0,y0+j*s*k),(x0+W*k,y0+j*s*k),c='#9bb3d8',w=1)
    f.poly([(x0,y0),(x0+W*k,y0),(x0+W*k,y0+H*k),(x0,y0+H*k)],w=1.8)
    f.T((x0+W*k/2,y0+H*k+18),lw or f'{W} cm',size=13);f.T((x0-8,y0+H*k/2+4),lh or f'{H} cm',size=13,anchor='end')
    return f.out()
def gears(sol,n1,n2,la='A',lb='B',w=300,h=170):
    f=F(w,h,sol)
    def g(cx,cy,r,n,lab):
        pts=[]
        for i in range(n*2):
            a=math.pi*i/n;rr=r+(6 if i%2==0 else 0)
            pts+= [(cx+rr*math.cos(a),cy+rr*math.sin(a)),(cx+rr*math.cos(a+math.pi/n),cy+rr*math.sin(a+math.pi/n))]
        f.poly(pts,fill='#f4f4f4',w=1.3);f.circ((cx,cy),5)
    r1=min(56,16+n1*1.2);r2=min(56,16+n2*1.2);c1=(28+r1,h/2-12);c2=(28+2*r1+r2+10,h/2-12)
    g(*c1,r1,min(n1,36),la);g(*c2,r2,min(n2,36),lb)
    f.T((c1[0],h-8),f'{la} (톱니 {n1}개)',size=12);f.T((c2[0],h-8),f'{lb} (톱니 {n2}개)',size=12)
    return f.out()
def cards(sol,items,w=None,h=70,hl=()):
    ws=[max(42,11*len(str(t))+14) for t in items];w=w or 24+sum(ws)+10*len(items);f=F(w,h,sol);x=12
    for i,t in enumerate(items):
        b=ws[i];f.poly([(x,12),(x+b,12),(x+b,58),(x,58)],fill='#fffdf3',w=1.5);f.T((x+b/2,41),str(t),size=17 if len(str(t))<5 else 14,bold=True,c=R if (sol and i in hl) else K);x+=b+10
    return f.out()
def thermo(sol,vals,w=320,h=200,lo=-10,hi=20,names=None):
    """온도계 여러 개: vals=[값], names=[이름]"""
    f=F(w,h,sol);n=len(vals);y0,y1=24,h-40;m=lambda v:y1-(v-lo)/(hi-lo)*(y1-y0)
    for i,v in enumerate(vals):
        x=50+i*((w-80)/max(1,n-1) if n>1 else 0)
        f.poly([(x-7,y0-6),(x+7,y0-6),(x+7,y1+4),(x-7,y1+4)],fill='#fff',w=1.3);f.circ((x,y1+14),11,fill='#d33',stroke=K,w=1.3)
        f.poly([(x-3.5,m(v)),(x+3.5,m(v)),(x+3.5,y1+6),(x-3.5,y1+6)],fill='#d33',stroke='none',w=0)
        for t in range(lo,hi+1,5):
            f.L((x+7,m(t)),(x+12,m(t)),w=1);f.T((x+26,m(t)+4),str(t),size=10,c='#555')
        f.T((x,h-4),(names[i] if names else ''),size=12,bold=True)
    return f.out()
def square(sol,lab,w=200,h=170,inner=None):
    f=F(w,h,sol);s=min(w,h)-60;x0=(w-s)/2;y0=16
    f.poly([(x0,y0),(x0+s,y0),(x0+s,y0+s),(x0,y0+s)],fill='#eef3fb',w=1.8);f.T((x0+s/2,y0+s+20),lab,size=14)
    if inner: f.T((x0+s/2,y0+s/2+5),inner,size=14,c=B)
    return f.out()
def cube(sol,lab,w=200,h=180):
    f=F(w,h,sol);s=90;x0,y0=40,60;d=34
    A=[(x0,y0),(x0+s,y0),(x0+s,y0+s),(x0,y0+s)];T=[(x0,y0),(x0+d,y0-d),(x0+s+d,y0-d),(x0+s,y0)];Rr=[(x0+s,y0),(x0+s+d,y0-d),(x0+s+d,y0+s-d),(x0+s,y0+s)]
    f.poly(A,fill='#eef3fb',w=1.6);f.poly(T,fill='#dfe8f6',w=1.6);f.poly(Rr,fill='#cfdcf0',w=1.6);f.T((x0+s/2,y0+s+20),lab,size=14)
    return f.out()
def fold(sol,n,w=320,h=120):
    """종이를 n번 접기 그림"""
    f=F(w,h,sol);x=14
    for i in range(n+1):
        k=2**i;ww=min(56,240/(n+1)-8);hh=70;
        f.poly([(x,20),(x+ww,20),(x+ww,20+hh),(x,20+hh)],fill='#fffdf3',w=1.3)
        for j in range(1,min(k,8)): f.L((x+3,20+hh-j*3),(x+ww-3,20+hh-j*3),c='#ccc',w=.8)
        f.T((x+ww/2,h-10),f'{i}번' if i else '처음',size=12);x+=ww+14
        if i<n: f.T((x-7,58),'→',size=14,c=B)
    return f.out()
def boxes(sol,W,H,D,lab=None,w=240,h=190):
    """직육면체(벽돌) 하나"""
    f=F(w,h,sol);k=min(120/max(W,1),90/max(H,1));s=W*k;t=H*k;d=min(50,D*k*.5);x0,y0=40,h-40-t
    f.poly([(x0,y0),(x0+s,y0),(x0+s,y0+t),(x0,y0+t)],fill='#fbefe0',w=1.5);f.poly([(x0,y0),(x0+d,y0-d),(x0+s+d,y0-d),(x0+s,y0)],fill='#f5e1c8',w=1.5);f.poly([(x0+s,y0),(x0+s+d,y0-d),(x0+s+d,y0+t-d),(x0+s,y0+t)],fill='#efd3b0',w=1.5)
    f.T((x0+s/2,y0+t+18),f'{W} cm',size=12);f.T((x0-6,y0+t/2+4),f'{H} cm',size=12,anchor='end');f.T((x0+s+d/2+12,y0+t-d/2+10),f'{D} cm',size=12,anchor='start')
    if lab: f.T((w/2,14),lab,size=12,c=B)
    return f.out()
def clock_tbl(sol,rows):
    return table(sol,rows)
def nested(sol,levels,w=330,h=200,items=None):
    """수의 분류 포함 관계 상자: levels=[이름,...] 바깥→안"""
    f=F(w,h,sol);n=len(levels)
    for i,t in enumerate(levels):
        x0=8+i*26;y0=8+i*28;f.poly([(x0,y0),(w-8-i*10,y0),(w-8-i*10,h-8-i*34),(x0,h-8-i*34)],fill=['#f7f7f7','#eef3fb','#e3ecf8','#d7e4f5'][i%4],w=1.3)
        f.T((x0+6,y0+18),t,size=12,bold=True,anchor='start',c=B)
    for (x,y,t) in (items or []): f.T((x,y),t,size=13)
    return f.out()
def flow(sol,items,w=None,h=70):
    """계산 흐름도: items=['입력','× (−2)','+ 3','?'] (칸 너비 자동)"""
    n=len(items);bw=[max(62,int(sum(13.5 if ord(ch)>0x3000 else 8.6 for ch in str(t)))+16) for t in items];W=14+sum(bw)+16*(n-1)
    w=max(w or 0,W);f=F(w,h,sol);x=8+(w-W)/2
    for i,t in enumerate(items):
        b=bw[i];rnd=(i==0 or i==n-1)
        f.poly([(x,16),(x+b,16),(x+b,54),(x,54)],fill='#fffdf3' if rnd else '#eef3fb',w=1.4);f.T((x+b/2,40),str(t),size=14,bold=True)
        if i<n-1: f.L((x+b,35),(x+b+14,35),w=1.4);f.path(f'M{x+b+15},35 l-6,-4 l0,8 z',fill=K,w=0)
        x+=b+16
    return f.out()
def jumps(sol,start,moves,rng,w=340,h=110,hide_end=True):
    """수직선 위 이동 화살표: start에서 moves만큼 차례로 이동"""
    a,b=rng;f=F(w,h,sol);x0,x1=22,w-22;y=h-30;k=(x1-x0)/(b-a);m=lambda v:x0+(v-a)*k
    f.L((x0-12,y),(x1+12,y),w=1.5)
    for v in range(a,b+1):
        f.L((m(v),y-5),(m(v),y+5),w=1.1);f.T((m(v),y+20),str(v),size=11,c='#444')
    cur=start;lv=0
    for i,d in enumerate(moves):
        e=cur+d;yy=y-18-14*i;c=[B,R,'#2a8a3a'][i%3]
        f.L((m(cur),yy),(m(e),yy),c=c,w=2);dx=-7 if d>0 else 7;f.path(f'M{m(e):.1f},{yy} l{dx},-4 l0,8 z',fill=c,w=0)
        f.T(((m(cur)+m(e))/2,yy-5),('+' if d>0 else '−')+str(abs(d)),size=12,c=c);cur=e
    f.dot((m(start),y),r=3.5)
    return f.out()
def rectlab(sol,wl,hl,W=5,H=3,inner=None,w=260,h=170,cut=None):
    f=F(w,h,sol);k=min((w-80)/W,(h-50)/H);x0=(w-W*k)/2;y0=(h-H*k)/2-6
    f.poly([(x0,y0),(x0+W*k,y0),(x0+W*k,y0+H*k),(x0,y0+H*k)],fill='#eef3fb',w=1.7)
    if cut: f.poly([(x0+W*k*cut[0],y0),(x0+W*k,y0),(x0+W*k,y0+H*k*cut[1]),(x0+W*k*cut[0],y0+H*k*cut[1])],fill='#fff',w=1.4,dash=True)
    f.T((x0+W*k/2,y0+H*k+18),wl,size=13);f.T((x0-8,y0+H*k/2+4),hl,size=13,anchor='end')
    if inner: f.T((x0+W*k/2,y0+H*k/2+5),inner,size=14,c=B)
    return f.out()
def matches(sol,n,kind='sq',w=None,h=90):
    """성냥개비로 정사각형(sq)/정삼각형(tri) n개 이어 붙이기"""
    s=34;w=w or 30+n*s+20;f=F(w,h,sol);x0=15;y0=20
    def st(a,b):
        f.L(a,b,c='#b5651d',w=3);f.dot(b if False else a,r=0)
    if kind=='sq':
        for i in range(n):
            x=x0+i*s;st((x,y0),(x+s,y0));st((x,y0+s),(x+s,y0+s));st((x,y0),(x,y0+s))
        st((x0+n*s,y0),(x0+n*s,y0+s))
    else:
        hh=s*0.866
        for i in range(n):
            x=x0+(i//2)*s+(0 if i%2==0 else s/2)
            if i%2==0: st((x,y0+hh),(x+s/2,y0));st((x+s/2,y0),(x+s,y0+hh));st((x,y0+hh),(x+s,y0+hh))
            else: st((x,y0),(x+s,y0))
    f.T((w/2,h-6),f'{n}개',size=12,c='#555')
    return f.out()
def matchrow(sol,ns,kind='sq'):
    """여러 단계 나열"""
    parts=[];W=0;f=None
    s=26;tot=sum(30+n*s for n in ns)+20*len(ns);f=F(tot,96,sol);x0=10
    for n in ns:
        y0=22
        for i in range(n):
            x=x0+i*s
            if kind=='sq':
                f.L((x,y0),(x+s,y0),c='#b5651d',w=3);f.L((x,y0+s),(x+s,y0+s),c='#b5651d',w=3);f.L((x,y0),(x,y0+s),c='#b5651d',w=3)
        if kind=='sq': f.L((x0+n*s,y0),(x0+n*s,y0+s),c='#b5651d',w=3)
        f.T((x0+n*s/2,y0+s+26),f'[{ns.index(n)+1}단계]',size=12,c='#555');x0+=n*s+40
    return f.out()
def balance(sol,left,right,w=340,h=170):
    f=F(w,h,sol);cx=w/2
    bw=lambda t:max(30,10*len(t)+8)
    wl=sum(bw(t)+6 for t in left);wr=sum(bw(t)+6 for t in right)
    sl=max(62,wl/2+12);sr=w-max(62,wr/2+12)
    f.poly([(cx-12,h-12),(cx+12,h-12),(cx,h-60)],fill='#ddd',w=1.4);f.L((min(40,sl-30),h-60),(max(w-40,sr+30),h-60),w=3)
    for side,items,ww in ((sl,left,wl),(sr,right,wr)):
        f.L((side,h-60),(side-30,h-95),w=1);f.L((side,h-60),(side+30,h-95),w=1);f.L((side-ww/2-4,h-95),(side+ww/2+4,h-95),w=2.5)
        x=side-ww/2+3
        for t in items:
            b=bw(t);f.poly([(x,h-130),(x+b,h-130),(x+b,h-97),(x,h-97)],fill='#fff3d6' if t[0].isdigit() else '#e3ecf8',w=1.2);f.T((x+b/2,h-108),t,size=13,bold=True);x+=b+6
    return f.out()
def road(sol,pts,segs,w=330,h=100):
    """pts=[(이름,위치0~1)], segs=[(a,b,윗글자,아랫글자)]"""
    f=F(w,h,sol);x0,x1=24,w-24;y=50;m=lambda t:x0+(x1-x0)*t
    f.L((x0,y),(x1,y),w=2)
    for n,t in pts: f.dot((m(t),y),r=4);f.T((m(t),y+22),n,size=13,bold=True)
    for a_,b_,up,dn in segs:
        xa,xb=m(a_),m(b_)
        if up: f.path(f'M{xa:.1f},{y-6} Q{(xa+xb)/2:.1f},{y-34} {xb:.1f},{y-6}',c=B,w=1.3);f.T(((xa+xb)/2,y-24),up,size=12,c=B)
        if dn: f.T(((xa+xb)/2,y+38),dn,size=12,c=R)
    return f.out()
def beakers(sol,items,w=None,h=170):
    """비커: items=[(위 글자, 아래 글자, 채움비율)] 사이에 + = 기호 넣으려면 글자 '+' 사용"""
    n=len(items);w=w or 20+n*80;f=F(w,h,sol);x=14
    for it in items:
        if isinstance(it,str): f.T((x+12,h/2),it,size=20,bold=True);x+=30;continue
        t1,t2,r=it;bw,bh=58,90;y0=30
        f.poly([(x,y0),(x+bw,y0),(x+bw,y0+bh),(x,y0+bh)],fill='#fff',w=1.5)
        f.poly([(x+2,y0+bh*(1-r)),(x+bw-2,y0+bh*(1-r)),(x+bw-2,y0+bh-2),(x+2,y0+bh-2)],fill='#cfe3f7',stroke='none',w=0)
        f.T((x+bw/2,y0+bh+18),t1,size=12,bold=True);f.T((x+bw/2,y0+bh+34),t2,size=12,c=B);x+=bw+20
    return f.out()
def lgraph(sol,pts,xl='x',yl='y',xr=(0,10),yr=(0,10),xs=1,ys=1,w=320,h=230,marks=(),color=B,hl=None,more=()):
    """상황 그래프(꺾은선): pts=[(x,y)...], 축 이름 xl,yl"""
    f=F(w,h,sol);x0,y0=44,h-34;x1,y1=w-18,16
    kx=(x1-x0)/(xr[1]-xr[0]);ky=(y0-y1)/(yr[1]-yr[0]);m=lambda x,y:(x0+(x-xr[0])*kx,y0-(y-yr[0])*ky)
    v=xr[0]
    while v<=xr[1]+1e-9:
        f.L(m(v,yr[0]),m(v,yr[1]),c='#e6e6e6',w=.8);f.T((m(v,0)[0],y0+15),fmtn(v,1) if v!=int(v) else str(int(v)),size=10,c='#555');v+=xs
    v=yr[0]
    while v<=yr[1]+1e-9:
        f.L(m(xr[0],v),m(xr[1],v),c='#e6e6e6',w=.8)
        if v: f.T((x0-6,m(0,v)[1]+4),fmtn(v,1) if v!=int(v) else str(int(v)),size=10,c='#555',anchor='end')
        v+=ys
    f.L((x0,y0),(x1+6,y0),w=1.4);f.L((x0,y0),(x0,y1-6),w=1.4)
    f.T((x1,y0+28),xl,size=11,anchor='end');f.T((x0+4,y1-4),yl,size=11,anchor='start');f.T((x0-8,y0+14),'O',size=11,it=True)
    f.el.append('<polyline points="'+' '.join(f'{m(x,y)[0]:.1f},{m(x,y)[1]:.1f}' for x,y in pts)+f'" fill="none" stroke="{color}" stroke-width="2.4"/>')
    for q in more: f.el.append('<polyline points="'+' '.join(f'{m(x,y)[0]:.1f},{m(x,y)[1]:.1f}' for x,y in q)+f'" fill="none" stroke="{R}" stroke-width="2.4"/>')
    for (x,y,t) in marks: f.dot(m(x,y),r=3.4);f.T((m(x,y)[0]+6,m(x,y)[1]-8),t,size=12,bold=True,anchor='start')
    return f.out()
# ---- 중1 2학기 도형·통계 도구 ----
def pl(sol,th=60,labs=None,w=300,h=190,names=('l','m'),third=None,hl=()):
    """평행선 l // m과 직선(가로지름, 기울기각 th). labs={'a1':..}: a=위 교점, b=아래 교점, 1 오른쪽위 2 왼쪽위 3 왼쪽아래 4 오른쪽아래"""
    f=F(w,h,sol);y1,y2=60,140;cx=w/2;dx=(y2-y1)/math.tan(math.radians(th))
    P1=(cx+dx/2,y1);P2=(cx-dx/2,y2)
    for y,n in ((y1,names[0]),(y2,names[1])):
        f.L((20,y),(w-30,y),w=1.7);f.T((w-18,y+5),n,size=14,it=True)
        f.par((cx-90,y),(cx-60,y))
    ux,uy=math.cos(math.radians(th)),-math.sin(math.radians(th));L=110
    f.L((P1[0]+ux*45,P1[1]+uy*45),(P2[0]-ux*45,P2[1]-uy*45),w=1.7)
    if third: f.L(*third,w=1.4)
    labs=labs or {}
    for key,t in labs.items():
        P=P1 if key[0]=='a' else P2;q=int(key[1])
        d={1:(ux,uy),2:(-1,0),3:(-ux,-uy),4:(1,0)}
        e={1:(1,0),2:(ux,uy),3:(-1,0),4:(-ux,-uy)}
        a_,b_=d[q],e[q];mx_,my_=a_[0]+b_[0],a_[1]+b_[1];n=math.hypot(mx_,my_) or 1
        c=R if (sol and key in hl) else (B if str(t) in ('x','y','∠x','∠y','?') else K)
        f.T((P[0]+mx_/n*24,P[1]+my_/n*24+5),str(t),size=13,c=c,bold=key in hl and sol)
    return f.out()
def sector(sol,deg,rl='r',inner=None,w=230,h=200,arcl=None,shade=True):
    f=F(w,h,sol);r=min(w,h)*0.42;O=(w/2,h*0.62 if deg<=180 else h/2);a0=90-deg/2;a1=90+deg/2
    p=lambda a:(O[0]+r*math.cos(math.radians(a)),O[1]-r*math.sin(math.radians(a)))
    big=1 if deg>180 else 0;A,Bp=p(a0),p(a1)
    f.path(f'M{O[0]:.1f},{O[1]:.1f} L{A[0]:.1f},{A[1]:.1f} A{r:.1f},{r:.1f} 0 {big} 0 {Bp[0]:.1f},{Bp[1]:.1f} Z',fill='#eef3fb' if shade else 'none',w=1.7)
    f.T(((O[0]+A[0])/2+10,(O[1]+A[1])/2+12),rl,size=13);f.T((O[0],O[1]-16),inner or f'{deg}°',size=12,c=B)
    if arcl: f.T(p(90)[0],arcl) if False else f.T((p(90)[0],p(90)[1]-8),arcl,size=12,c=R)
    f.dot(O,r=2.6)
    return f.out()
def regpoly(sol,n,diag=False,w=200,h=200,labels=None,from0=False):
    f=F(w,h,sol);c=(w/2,h/2+4);r=min(w,h)*(0.34 if labels else 0.4);P=[(c[0]+r*math.cos(math.radians(-90+360*i/n)),c[1]+r*math.sin(math.radians(-90+360*i/n))) for i in range(n)]
    f.poly(P,fill='#eef3fb',w=1.7)
    if diag:
        for i in range(n):
            for j in range(i+2,n):
                if i==0 and j==n-1: continue
                if from0 and i!=0: continue
                f.L(P[i],P[j],c=B,w=1,dash=False)
    if labels:
        for i,t in enumerate(labels): f.T((c[0]+(r+14)*math.cos(math.radians(-90+360*i/n)),c[1]+(r+14)*math.sin(math.radians(-90+360*i/n))+5),t,size=13,bold=True)
    return f.out()
def solid(sol,kind,lab=(),w=220,h=200,n=4):
    """입체: prism(n각기둥), pyramid(n각뿔), cyl, cone, sphere, frustum(원뿔대), hemi"""
    f=F(w,h,sol);cx=w/2;top=30;bot=h-40;rx=60;ry=16
    def ell(y,dash_back=True):
        f.path(f'M{cx-rx},{y} A{rx},{ry} 0 0 0 {cx+rx},{y}',w=1.6)
        f.path(f'M{cx-rx},{y} A{rx},{ry} 0 0 1 {cx+rx},{y}',w=1.2,dash=dash_back)
    if kind=='cyl':
        f.ell((cx,top),rx,ry,w=1.6);f.L((cx-rx,top),(cx-rx,bot));f.L((cx+rx,top),(cx+rx,bot));ell(bot)
    elif kind=='cone':
        f.L((cx,top),(cx-rx,bot));f.L((cx,top),(cx+rx,bot));ell(bot);f.L((cx,top),(cx,bot),dash=True,w=1);f.L((cx,bot),(cx+rx,bot),dash=True,w=1)
    elif kind=='frustum':
        r2=28;f.ell((cx,top+10),r2,8,w=1.6);f.L((cx-r2,top+10),(cx-rx,bot));f.L((cx+r2,top+10),(cx+rx,bot));ell(bot)
    elif kind=='sphere':
        r=min(w,h)*0.36;c=(cx,h/2);f.circ(c,r,w=1.7);f.path(f'M{c[0]-r},{c[1]} A{r},{r*0.25} 0 0 0 {c[0]+r},{c[1]}',w=1.2);f.path(f'M{c[0]-r},{c[1]} A{r},{r*0.25} 0 0 1 {c[0]+r},{c[1]}',w=1,dash=True);f.dot(c);f.L(c,(c[0]+r,c[1]),w=1)
    elif kind=='hemi':
        r=min(w,h)*0.38;c=(cx,h*0.42);f.path(f'M{c[0]-r},{c[1]} A{r},{r} 0 0 0 {c[0]+r},{c[1]}',w=1.7);f.ell(c,r,r*0.25,w=1.6);f.dot(c);f.L(c,(c[0]+r,c[1]),w=1)
    elif kind in ('prism','pyramid'):
        P=[(cx+rx*math.cos(math.radians(200+360*i/n)),bot+ry*math.sin(math.radians(200+360*i/n))) for i in range(n)]
        if kind=='prism':
            Q=[(x,y-(bot-top)) for x,y in P]
            for i in range(n):
                back=P[i][1]<bot-2 and P[(i+1)%n][1]<bot-2
                f.L(P[i],P[(i+1)%n],dash=back,w=1.2 if back else 1.6);f.L(Q[i],Q[(i+1)%n],w=1.6)
                f.L(P[i],Q[i],dash=P[i][1]<bot-ry*0.6 and abs(P[i][0]-cx)<rx*0.8,w=1.4)
        else:
            T=(cx,top)
            for i in range(n):
                back=P[i][1]<bot-2 and P[(i+1)%n][1]<bot-2
                f.L(P[i],P[(i+1)%n],dash=back,w=1.2 if back else 1.6);f.L(T,P[i],dash=P[i][1]<bot-ry*0.6 and abs(P[i][0]-cx)<rx*0.8,w=1.5)
    for (x,y,t) in lab: f.T((x,y),t,size=13,c=K)
    return f.out()
def hist(sol,edges,freqs,poly=False,bars=True,xl='',yl='(명)',w=320,h=220,hl=(),hide=()):
    f=F(w,h,sol);x0,y0=40,h-34;x1,y1=w-16,18;n=len(freqs);mx_=max(freqs);top=math.ceil(mx_/2)*2+ (2 if mx_%2==0 else 0)
    kx=(x1-x0)/(n+1);ky=(y0-y1)/top
    for v in range(0,top+1,2 if top>10 else 1):
        f.L((x0,y0-v*ky),(x1,y0-v*ky),c='#e6e6e6',w=.8);f.T((x0-6,y0-v*ky+4),str(v),size=10,anchor='end',c='#555')
    for i,fr in enumerate(freqs):
        X=x0+kx*(i+0.5)
        if bars and i not in hide: f.poly([(X,y0),(X+kx,y0),(X+kx,y0-fr*ky),(X,y0-fr*ky)],fill=R if (sol and i in hl) else '#cfe0f5',w=1.2,op=1 if not (sol and i in hl) else .5)
    for i,e in enumerate(edges): f.T((x0+kx*(i+0.5),y0+15),str(e),size=10,c='#444')
    if poly:
        pts=[(x0,y0)]+[(x0+kx*(i+1),y0-fr*ky) for i,fr in enumerate(freqs)]+[(x0+kx*(n+1),y0)]
        f.el.append('<polyline points="'+' '.join(f'{a:.1f},{b:.1f}' for a,b in pts)+f'" fill="none" stroke="{R}" stroke-width="2"/>');[f.dot(p,c=R,r=2.6) for p in pts]
    f.L((x0,y0),(x1,y0),w=1.4);f.L((x0,y0),(x0,y1-4),w=1.4);f.T((x1,y0+28),xl,size=11,anchor='end');f.T((x0+4,y1-4),yl,size=11,anchor='start')
    return f.out()
def cuboid(sol,names='ABCDEFGH',w=240,h=200,red=(),shade=None,W=120,H=90,D=50):
    """직육면체 ABCD-EFGH (윗면 ABCD 시계, 아랫면 EFGH)"""
    f=F(w,h,sol);x0,y0=40,h-30
    E=(x0,y0);Fp=(x0+W,y0);G=(x0+W+D*.7,y0-D*.55);Hh=(x0+D*.7,y0-D*.55)
    A=(E[0],E[1]-H);Bq=(Fp[0],Fp[1]-H);C=(G[0],G[1]-H);Dd=(Hh[0],Hh[1]-H)
    P=dict(zip(names,[A,Bq,C,Dd,E,Fp,G,Hh]))
    if shade: f.poly([P[c] for c in shade],fill=B,stroke='none',w=0,op=.18)
    segs=[('A','B'),('B','C'),('C','D'),('D','A'),('E','F'),('F','G'),('A','E'),('B','F'),('C','G')];back=[('G','H'),('H','E'),('D','H')]
    nm=dict(zip('ABCDEFGH',names))
    for a_,b_ in segs: f.L(P[nm[a_]],P[nm[b_]],c=R if (sol and (nm[a_]+nm[b_] in red or nm[b_]+nm[a_] in red)) else K,w=2.4 if (sol and (nm[a_]+nm[b_] in red or nm[b_]+nm[a_] in red)) else 1.6)
    for a_,b_ in back: f.L(P[nm[a_]],P[nm[b_]],dash=True,w=1.2,c=R if (sol and (nm[a_]+nm[b_] in red or nm[b_]+nm[a_] in red)) else K)
    off={'A':(-10,-6),'B':(4,-10),'C':(10,-6),'D':(-4,-10),'E':(-10,12),'F':(8,14),'G':(12,6),'H':(-12,-4)}
    for k,n in zip('ABCDEFGH',names): f.T((P[n][0]+off[k][0],P[n][1]+off[k][1]),n,size=13,it=True)
    return f.out()
def zig(sol,a1,a2,lab1=None,lab2=None,labx='x',w=300,h=200,mid=None):
    """평행선 l // m 사이 꺾인 선: 위 각 a1(l과), 아래 각 a2(m과), 꼭짓점 각 x"""
    f=F(w,h,sol);y1,y2=40,160;
    for y,n in ((y1,'l'),(y2,'m')): f.L((20,y),(w-30,y),w=1.7);f.T((w-18,y+5),n,size=14,it=True);f.par((60,y),(90,y))
    P=(110,(y1+y2)/2) if mid is None else mid
    t1=math.tan(math.radians(a1));t2=math.tan(math.radians(a2))
    A=(P[0]+(P[1]-y1)/t1,y1);Bp=(P[0]+(y2-P[1])/t2,y2)
    f.L(A,P,w=1.7);f.L(P,Bp,w=1.7)
    f.T((A[0]+30,A[1]+16),lab1 or f'{a1}°',size=13);f.T((Bp[0]+30,Bp[1]-6),lab2 or f'{a2}°',size=13);f.T((P[0]+22,P[1]+5),labx,size=13,c=B)
    return f.out()
def arcmark(f,c,r,a0,a1,col=None):
    p=lambda a:(c[0]+r*math.cos(math.radians(a)),c[1]-r*math.sin(math.radians(a)))
    A,Bp=p(a0),p(a1);f.path(f'M{A[0]:.1f},{A[1]:.1f} A{r},{r} 0 0 0 {Bp[0]:.1f},{Bp[1]:.1f}',c=col or '#7a7a7a',w=1.1)
def constr(sol,kind,w=300,h=180):
    """작도 그림: copyseg(선분 옮기기), copyang(각 옮기기), perp(수직이등분선)"""
    f=F(w,h,sol)
    if kind=='copyseg':
        f.L((20,50),(120,50),w=1.7);f.T((20,40),'A',size=13,it=True);f.T((120,40),'B',size=13,it=True)
        f.L((150,120),(290,120),w=1.4);f.dot((160,120));f.T((160,140),'P',size=13,it=True);arcmark(f,(160,120),100,-15,25);f.dot((260,120));f.T((260,140),'Q',size=13,it=True)
        f.T((150,80),'① 컴퍼스로 AB의 길이를 잰다',size=11,anchor='start',c=B);f.T((150,96),'② P를 중심으로 원을 그린다',size=11,anchor='start',c=B)
    elif kind=='copyang':
        O=(40,150);f.L(O,(140,150));f.L(O,(120,70));arcmark(f,O,50,0,45);f.T((30,165),'O',size=13,it=True);f.T((84,132),'X',size=11);f.T((70,110),'Y',size=11)
        P=(180,150);f.L(P,(290,150));f.L(P,(260,70),w=1.2);arcmark(f,P,50,0,45);arcmark(f,(230,150),37,90,140);f.T((172,165),'P',size=13,it=True);f.T((232,140),'A',size=11);f.T((212,110),'B',size=11)
    elif kind=='perp':
        A=(70,100);Bp=(230,100);f.L(A,Bp,w=1.7);f.T((60,105),'A',size=13,it=True,anchor='end');f.T((240,105),'B',size=13,it=True,anchor='start')
        arcmark(f,A,110,30,-30) if False else None
        for c,a0,a1 in ((A,40,70),(A,-70,-40),(Bp,110,140),(Bp,220,250)): arcmark(f,c,110,a0,a1)
        f.L((150,20),(150,175),c=R if sol else K,w=1.6);f.T((160,30),'l',size=13,it=True);f.ra((150,100),(230,100),(150,20));f.T((150,118),'M',size=12,it=True,anchor='start')
    return f.out()
def rotfig(sol,shape,w=230,h=200,lab=()):
    """회전축 l과 평면도형: rect, tri(직각삼각형), trap(사다리꼴), semi(반원), rtri2(축에서 떨어진 직사각형)"""
    f=F(w,h,sol);ax=70;y0,y1=20,h-20;f.L((ax,y0-8),(ax,y1+8),dash=True,w=1.2);f.T((ax-8,y0),'l',size=13,it=True,anchor='end')
    if shape=='rect': f.poly([(ax,40),(ax+80,40),(ax+80,160),(ax,160)],fill='#eef3fb',w=1.6)
    elif shape=='tri': f.poly([(ax,40),(ax,160),(ax+90,160)],fill='#eef3fb',w=1.6);f.ra((ax,160),(ax+90,160),(ax,40))
    elif shape=='trap': f.poly([(ax,50),(ax+50,50),(ax+100,160),(ax,160)],fill='#eef3fb',w=1.6)
    elif shape=='semi': f.path(f'M{ax},30 A70,70 0 0 1 {ax},170 Z',fill='#eef3fb',w=1.6)
    elif shape=='gap': f.poly([(ax+30,50),(ax+100,50),(ax+100,150),(ax+30,150)],fill='#eef3fb',w=1.6)
    for x,y,t in lab: f.T((x,y),t,size=12)
    return f.out()
def cubenet(sol,w=260,h=200,marks=None):
    f=F(w,h,sol);s=46;cells=[(1,0),(0,1),(1,1),(2,1),(3,1),(1,2)];x0,y0=20,15
    for i,(c,r) in enumerate(cells):
        f.poly([(x0+c*s,y0+r*s),(x0+(c+1)*s,y0+r*s),(x0+(c+1)*s,y0+(r+1)*s),(x0+c*s,y0+(r+1)*s)],fill='#eef3fb',w=1.4)
        if marks and i<len(marks): f.T((x0+c*s+s/2,y0+r*s+s/2+5),marks[i],size=14,bold=True)
    return f.out()
def cylnet(sol,r='3 cm',hh='8 cm',w=260,h=230):
    f=F(w,h,sol);f.circ((120,32),24,fill='#eef3fb');f.poly([(40,58),(200,58),(200,168),(40,168)],fill='#eef3fb',w=1.5);f.circ((120,194),24,fill='#eef3fb')
    f.T((150,30),r,size=12,anchor='start');f.T((212,118),hh,size=12,anchor='start');f.T((120,182-120+132),'',size=1)
    return f.out()
def stemleaf(sol,d,hl=()):
    """d={줄기:[잎...]}"""
    rows=[['줄기','잎']]+[[str(k),'  '.join(str(x) for x in v)] for k,v in d.items()]
    return table(sol,rows,cw=[60,200],hl=hl)
def rpoly(sol,edges,series,w=320,h=220,xl='',yl='상대도수'):
    """상대도수 다각형 여러 개: series=[(이름,[값..],색)]"""
    f=F(w,h,sol);x0,y0=44,h-34;x1,y1=w-60,18;n=len(series[0][1]);mx_=max(max(v) for _,v,_ in series);top=math.ceil(mx_*10+0.5)/10
    kx=(x1-x0)/(n+1);ky=(y0-y1)/top
    v=0
    while v<=top+1e-9:
        f.L((x0,y0-v*ky),(x1,y0-v*ky),c='#e6e6e6',w=.8);f.T((x0-6,y0-v*ky+4),f'{v:.1f}',size=10,anchor='end',c='#555');v+=0.1
    for i,e in enumerate(edges): f.T((x0+kx*(i+0.5),y0+15),str(e),size=10,c='#444')
    for name,vals,c in series:
        pts=[(x0,y0)]+[(x0+kx*(i+1),y0-v_*ky) for i,v_ in enumerate(vals)]+[(x0+kx*(n+1),y0)]
        f.el.append('<polyline points="'+' '.join(f'{a:.1f},{b:.1f}' for a,b in pts)+f'" fill="none" stroke="{c}" stroke-width="2"/>');f.T((pts[-2][0]+8,pts[-2][1]-6),name,size=12,c=c,anchor='start')
    f.L((x0,y0),(x1,y0),w=1.4);f.L((x0,y0),(x0,y1-4),w=1.4);f.T((x1+40,y0+28),xl,size=11,anchor='end');f.T((x0+4,y1-4),yl,size=11,anchor='start')
    return f.out()
# ---- 중2 1학기 도구 ----
def ineq(sol,segs,rng=(-3,5),w=320,h=90,labels=True,marks=()):
    """부등식 해 수직선. segs=[(a,'r'|'l'|b, a포함, b포함)] 'r'=오른쪽 끝까지, 'l'=왼쪽 끝까지, 숫자=그 점까지. marks=[(값,글자)] 눈금 대신 글자"""
    a0,b0=rng;f=F(w,h,sol);x0,x1=22,w-22;y=h-32;k=(x1-x0)/(b0-a0);m=lambda v:x0+(v-a0)*k
    f.L((x0-12,y),(x1+12,y),w=1.4)
    mk_={v:t for v,t in marks}
    for v in range(a0,b0+1):
        f.L((m(v),y-4),(m(v),y+4),w=1)
        if labels and not marks: f.T((m(v),y+19),str(v) if v>=0 else '−'+str(-v),size=12,c='#444')
    for v,t in marks: f.L((m(v),y-4),(m(v),y+4),w=1);f.T((m(v),y+19),t,size=13,c='#444',it=t.isalpha())
    for i,(a,b,ia,ib) in enumerate(segs):
        yy=y-16-10*i;c=R if sol else B
        xa=m(a);xb=x1+8 if b=='r' else (x0-8 if b=='l' else m(b))
        f.L((xa,yy),(xa,y),c=c,w=1.6);f.L((xa,yy),(xb,yy),c=c,w=2.6)
        if b in('r','l'):
            d=1 if b=='r' else -1;f.path(f'M{xb+6*d:.1f},{yy} l{-9*d},-5 l0,10 z',fill=c,c=c,w=0)
        else: f.L((xb,yy),(xb,y),c=c,w=1.6)
        for xv,inc in ((xa,ia),(None if b in('r','l') else xb,ib)):
            if xv is None: continue
            f.top.append(f'<circle cx="{xv:.1f}" cy="{yy}" r="4.6" fill="{c if inc else "#fff"}" stroke="{c}" stroke-width="1.8"/>')
    return f.out()
def box3(sol,wl,hl,dl,lab=None,w=250,h=190,W=120,H=80,D=46):
    """직육면체: 가로 wl, 높이 hl, 깊이 dl (글자)"""
    f=F(w,h,sol);s,t,d=W,H,D*.7;x0=(w-s-d)/2;y0=h-34-t
    f.poly([(x0,y0),(x0+s,y0),(x0+s,y0+t),(x0,y0+t)],fill='#eef3fb',w=1.5);f.poly([(x0,y0),(x0+d,y0-d),(x0+s+d,y0-d),(x0+s,y0)],fill='#dfe9f7',w=1.5);f.poly([(x0+s,y0),(x0+s+d,y0-d),(x0+s+d,y0+t-d),(x0+s,y0+t)],fill='#cddcf1',w=1.5)
    f.T((x0+s/2,y0+t+19),wl,size=13);f.T((x0-6,y0+t/2+4),hl,size=13,anchor='end');f.T((x0+s+d/2+8,y0+t-d/2+12),dl,size=13,anchor='start')
    if lab: f.T((w/2,14),lab,size=12,c=B)
    return f.out()
def areamodel(sol,cols,rows,cells=None,w=300,h=190,hl=()):
    """넓이 모형: cols=[(글자,비율)], rows=[(글자,비율)], cells[r][c] 칸 안 글자"""
    f=F(w,h,sol);TW=sum(c[1] for c in cols);TH=sum(r[1] for r in rows);k=min((w-70)/TW,(h-50)/TH);x0=(w-TW*k)/2+14;y0=30
    cols_=['#eef3fb','#fdf0dc','#e7f5e9','#f6e8f4'];yy=y0
    for ri,(rt,rv) in enumerate(rows):
        xx=x0
        for ci,(ct,cv) in enumerate(cols):
            f.poly([(xx,yy),(xx+cv*k,yy),(xx+cv*k,yy+rv*k),(xx,yy+rv*k)],fill=cols_[(ri+ci)%4],w=1.5)
            if cells and cells[ri][ci]: f.T((xx+cv*k/2,yy+rv*k/2+5),cells[ri][ci],size=13,c=R if (sol and (ri,ci) in hl) else K,bold=True)
            if ri==0: f.T((xx+cv*k/2,y0-8),ct,size=13)
            xx+=cv*k
        f.T((x0-7,yy+rv*k/2+5),rt,size=13,anchor='end');yy+=rv*k
    return f.out()
def system_pts(sol,lines,pts=None,rng=(-5,5,-5,5),w=270,h=250,names=None):
    """연립방정식 그래프: lines=[(a,b,c)] → ax + by = c, names=[글자]"""
    L=[];CV=[]
    cols=[B,R,'#2e8b57','#8a2be2']
    for i,(a,b,c) in enumerate(lines):
        if b: L.append((-a/b,c/b,cols[i%4]))
        else: CV.append((c/a,cols[i%4]))
    s=coord(sol,pts or {},lines=L,rng=rng,w=w,h=h)
    if CV or names:
        xa,xb,ya,yb=rng;k=min((w-30)/(xb-xa),(h-30)/(yb-ya));ox=15-xa*k;oy=h-15+ya*k;add=''
        for x,c in CV: add+=f'<line x1="{ox+x*k:.1f}" y1="{oy-ya*k:.1f}" x2="{ox+x*k:.1f}" y2="{oy-yb*k:.1f}" stroke="{c}" stroke-width="2"/>'
        for i,(a,b,c) in enumerate(lines):
            if not names: break
            if b:
                xs_=[x/10 for x in range(xa*10,xb*10+1) if ya<=(c-a*x/10)/b<=yb]
                xe=xs_[int(len(xs_)*(.8 if i%2==0 else .15))];ye=(c-a*xe)/b
                if a==0: xe=xs_[int(len(xs_)*(.7 if i%2==0 else .03))]
            else: xe,ye=c/a,yb-.6
            add+=f'<text x="{ox+xe*k+6:.1f}" y="{oy-ye*k-6:.1f}" font-size="13" font-style="italic" fill="{cols[i%4]}">{names[i]}</text>'
        s=s.replace('</svg>',add+'</svg>',1) if s.count('</svg>') else s
    return s
# ---- 중3 도구 ----
def tiltsq(sol,a,b,n=6,s=26,lab='',shade=True):
    """모눈 위 기울어진 정사각형(변 벡터 (a, b)) → 넓이 a² + b²"""
    W=n*s+20;f=F(W,W,sol);o=10
    for i in range(n+1): f.L((o+i*s,o),(o+i*s,o+n*s),c='#bbb',w=.8);f.L((o,o+i*s),(o+n*s,o+i*s),c='#bbb',w=.8)
    x0,y0=b,0;P_=[(x0,y0),(x0+a,y0+b),(x0+a-b,y0+b+a),(x0-b,y0+a)]
    m=lambda p:(o+p[0]*s,o+(n-p[1])*s)
    f.poly([m(p) for p in P_],fill='#cfe3f7' if shade else 'none',w=1.8)
    if lab: f.T(m(((P_[0][0]+P_[2][0])/2,(P_[0][1]+P_[2][1])/2)),lab,size=13,c=R if sol else K,bold=True)
    return f.out()
def rootline(sol,x0=0,rng=(-2,3),dir=1,name='P',w=320,h=150,sqlab=True):
    """수직선 위 넓이 1 정사각형의 대각선을 반지름으로 원을 그려 √2를 나타냄"""
    a,b=rng;f=F(w,h,sol);X0,X1=22,w-22;y=h-34;k=(X1-X0)/(b-a);m=lambda v:X0+(v-a)*k
    f.L((X0-12,y),(X1+12,y),w=1.5)
    for v in range(a,b+1): f.L((m(v),y-4),(m(v),y+4),w=1);f.T((m(v),y+19),str(v) if v>=0 else '−'+str(-v),size=12,c='#444')
    sx=x0 if dir==1 else x0-1
    f.poly([(m(sx),y),(m(sx+1),y),(m(sx+1),y-k),(m(sx),y-k)],fill='#eef3fb',w=1.4)
    tip=(m(x0+dir),y-k);f.L((m(x0),y),tip,c=B,w=1.6)
    r=k*math.sqrt(2);pt=m(x0)+dir*r
    f.path(f'M{tip[0]:.1f},{tip[1]:.1f} A{r:.1f},{r:.1f} 0 0 {1 if dir==1 else 0} {pt:.1f},{y}',c=R if sol else K,w=1.3,dash=True)
    f.dot((pt,y),r=3.6,c=R if sol else K);f.T((pt,y-10),name,size=14,bold=True)
    if sqlab: f.T((m(sx+.5),y-k/2+5),'1',size=11,c='#666')
    return f.out()
def parab(sol,fs,pts=None,rng=(-4,4,-4,6),w=260,h=270,fill=()):
    """포물선: fs=[(함수,색)]"""
    return coord(sol,pts or {},curves=fs,rng=rng,w=w,h=h,fill=fill)
def _ang(f,V,P1,P2,t,r=18,col=None,sol=False,hlt=False):
    """꼭짓점 V에서 P1, P2 방향 사이 각 표시 + 글자"""
    a1=math.degrees(math.atan2(-(P1[1]-V[1]),P1[0]-V[0]));a2=math.degrees(math.atan2(-(P2[1]-V[1]),P2[0]-V[0]))
    d=(a2-a1)%360
    if d>180: a1,a2=a2,a1;d=360-d
    arcmark(f,V,r,a1,a1+d,col=R if (sol and hlt) else col)
    m=math.radians(a1+d/2);rr=r+12
    if t: f.T((V[0]+rr*math.cos(m),V[1]-rr*math.sin(m)+4),t,size=12,c=R if (sol and hlt) else K)
def rtri(sol,names='ABC',sides=('','',''),ang=None,W=180,H=110,w=270,h=170,hl=()):
    """직각삼각형: ∠C = 90°, B 왼쪽 아래, C 오른쪽 아래, A 오른쪽 위. sides=(BC, CA, AB), ang=(꼭짓점 'A'|'B', 글자)"""
    f=F(w,h,sol);x0=(w-W)/2-6;y0=h-30;Bp=(x0,y0);C=(x0+W,y0);A=(x0+W,y0-H)
    f.poly([A,Bp,C],fill='#eef3fb',w=1.7);f.ra(C,Bp,A)
    f.T((Bp[0]-8,Bp[1]+6),names[1],size=14,bold=True,anchor='end');f.T((C[0]+8,C[1]+6),names[2],size=14,bold=True,anchor='start');f.T((A[0]+8,A[1]+4),names[0],size=14,bold=True,anchor='start')
    a,b,c=sides
    if a: f.T(((Bp[0]+C[0])/2,y0+18),a,size=13,c=R if (sol and 0 in hl) else K)
    if b: f.T((C[0]+8,y0-H/2+4),b,size=13,anchor='start',c=R if (sol and 1 in hl) else K)
    if c: f.T(((Bp[0]+A[0])/2-10,(Bp[1]+A[1])/2-8),c,size=13,anchor='end',c=R if (sol and 2 in hl) else K)
    if ang:
        v,t=ang
        if v=='B': _ang(f,Bp,C,A,t,r=22)
        else: _ang(f,A,Bp,C,t,r=20)
    return f.out()
def circ(sol,pts,segs=(),ext=None,R0=70,w=260,h=210,O=True,angs=(),tang=(),fill=(),lab_out=None,hl=(),Opos=(-2,16)):
    """원: pts={이름: 각도(도)}, ext={이름:(x,y) 반지름 단위, 중심 기준, y 위쪽 +}, segs=[(이름,이름)], angs=[(꼭짓점,점1,점2,글자)], fill=[[이름...]]"""
    f=F(w,h,sol);cx,cy=w/2,h/2;P_={}
    for n,a in pts.items(): P_[n]=(cx+R0*math.cos(math.radians(a)),cy-R0*math.sin(math.radians(a)))
    for n,(x,y) in (ext or {}).items(): P_[n]=(cx+R0*x,cy-R0*y)
    if O: P_['O']=(cx,cy)
    for poly in fill: f.poly([P_[n] for n in poly],fill='#cfe3f7',stroke='none',w=0,op=.8)
    f.circ((cx,cy),R0,w=1.7)
    for s_ in segs:
        a,b=s_[0],s_[1];dash=len(s_)>2 and s_[2]=='d'
        f.L(P_[a],P_[b],w=1.5,dash=dash,c=R if (sol and (a,b) in hl) else K)
    for V,p1,p2,t in angs: _ang(f,P_[V],P_[p1],P_[p2],t,sol=sol,hlt=t in hl)
    for n,p in P_.items():
        if n.startswith('_'): continue
        f.dot(p,r=2.8)
        dx,dy=p[0]-cx,p[1]-cy;L=math.hypot(dx,dy) or 1
        if n=='O': f.T((p[0]+Opos[0],p[1]+Opos[1]),'O',size=13,bold=True,it=True);continue
        f.T((p[0]+dx/L*14,p[1]+dy/L*14+5),n,size=13,bold=True)
    return f.out()
def boxplot(sol,five,rng=(0,100),step=10,w=330,h=110,title='',hl=()):
    """상자그림: five=(최솟값, Q1, Q2, Q3, 최댓값)"""
    a,b=rng;f=F(w,h,sol);x0,x1=24,w-20;y=h-30;k=(x1-x0)/(b-a);m=lambda v:x0+(v-a)*k
    f.L((x0,y),(x1,y),w=1.2);v=a
    while v<=b+1e-9: f.L((m(v),y-4),(m(v),y+4),w=1);f.T((m(v),y+17),fmtn(v,1),size=10,c='#555');v+=step
    mn,q1,q2,q3,mx=five;yc=y-34
    f.L((m(mn),yc),(m(q1),yc),w=1.5);f.L((m(q3),yc),(m(mx),yc),w=1.5)
    f.L((m(mn),yc-8),(m(mn),yc+8),w=1.5);f.L((m(mx),yc-8),(m(mx),yc+8),w=1.5)
    f.poly([(m(q1),yc-14),(m(q3),yc-14),(m(q3),yc+14),(m(q1),yc+14)],fill='#cfe3f7',w=1.5);f.L((m(q2),yc-14),(m(q2),yc+14),w=2,c=R if (sol and 2 in hl) else K)
    if title: f.T((w/2,12),title,size=12,c=B)
    return f.out()
def scatter(sol,pts,xr=(0,10),yr=(0,10),xs=1,ys=1,xl='x',yl='y',w=280,h=240,line=False,hl=()):
    f=F(w,h,sol);x0,y0=40,h-32;x1,y1=w-14,16
    kx=(x1-x0)/(xr[1]-xr[0]);ky=(y0-y1)/(yr[1]-yr[0]);m=lambda x,y:(x0+(x-xr[0])*kx,y0-(y-yr[0])*ky)
    v=xr[0]
    while v<=xr[1]+1e-9: f.L(m(v,yr[0]),m(v,yr[1]),c='#e6e6e6',w=.8);f.T((m(v,yr[0])[0],y0+14),fmtn(v,1),size=10,c='#555');v+=xs
    v=yr[0]
    while v<=yr[1]+1e-9: f.L(m(xr[0],v),m(xr[1],v),c='#e6e6e6',w=.8);f.T((x0-5,m(xr[0],v)[1]+4),fmtn(v,1),size=10,c='#555',anchor='end');v+=ys
    f.L((x0,y0),(x1,y0),w=1.3);f.L((x0,y0),(x0,y1),w=1.3);f.T((x1,y0+26),xl,size=11,anchor='end');f.T((x0+4,y1-4),yl,size=11,anchor='start')
    if line: f.L(m(xr[0],yr[0]),m(xr[1],yr[1]),c='#999',w=1.2,dash=True)
    for i,(x,y) in enumerate(pts): f.dot(m(x,y),r=3.6,c=R if (sol and i in hl) else B)
    return f.out()
angmark=_ang
def gfig(sol,pts,polys=(),segs=(),labs=(),angs=(),ras=(),w=280,h=190,fills=(),texts=(),dash=(),hl=()):
    """일반 도형: pts={이름:(x,y) 픽셀}, polys=[[이름..]], segs=[(a,b)], labs=[(a,b,글자[,off])], angs=[(V,p1,p2,글자)], ras=[(V,p1,p2)]
    이름이 '_'로 시작하면 점 이름을 쓰지 않는다. 글자 위치: 도형 중심의 반대쪽"""
    f=F(w,h,sol);P_=pts;cx=sum(p[0] for p in P_.values())/len(P_);cy=sum(p[1] for p in P_.values())/len(P_)
    for poly in fills: f.poly([P_[n] for n in poly],fill='#cfe3f7',stroke='none',w=0,op=.9)
    for poly in polys: f.poly([P_[n] for n in poly],fill='#eef3fb',w=1.6)
    for a,b in segs: f.L(P_[a],P_[b],w=1.5,c=R if (sol and (a,b) in hl) else K)
    for a,b in dash: f.L(P_[a],P_[b],w=1.2,dash=True)
    for V,p1,p2 in ras: f.ra(P_[V],P_[p1],P_[p2],sz=9)
    for V,p1,p2,t in angs: angmark(f,P_[V],P_[p1],P_[p2],t,sol=sol,hlt=t in hl)
    for item in labs:
        a,b,t=item[:3];off=item[3] if len(item)>3 else 14
        A,Bq=P_[a],P_[b];mx,my=(A[0]+Bq[0])/2,(A[1]+Bq[1])/2;dx,dy=Bq[1]-A[1],-(Bq[0]-A[0]);L=math.hypot(dx,dy) or 1;dx/=L;dy/=L
        if (mx+dx-cx)**2+(my+dy-cy)**2<(mx-cx)**2+(my-cy)**2: dx,dy=-dx,-dy
        f.T((mx+dx*off,my+dy*off+4),t,size=13,c=R if (sol and t in hl) else K)
    for n,p in P_.items():
        if n.startswith('_'): continue
        dx,dy=p[0]-cx,p[1]-cy;L=math.hypot(dx,dy) or 1
        f.T((p[0]+dx/L*13,p[1]+dy/L*13+5),n,size=14,bold=True)
    for p,t in texts: f.T(p,t,size=12)
    return f.out()
def bars(sol,labels,vals,ymax=None,ys=1,xl='',yl='',w=300,h=200,hl=()):
    """막대그래프"""
    f=F(w,h,sol);x0,y0=44,h-34;x1,y1=w-14,18;ymax=ymax or max(vals)+1;ky=(y0-y1)/ymax;n=len(vals);bw=(x1-x0)/n
    v=0
    while v<=ymax+1e-9: f.L((x0,y0-v*ky),(x1,y0-v*ky),c='#e6e6e6',w=.8);f.T((x0-6,y0-v*ky+4),fmtn(v,1),size=10,c='#555',anchor='end');v+=ys
    for i,(l,val) in enumerate(zip(labels,vals)):
        xa=x0+i*bw+bw*.2;f.poly([(xa,y0-val*ky),(xa+bw*.6,y0-val*ky),(xa+bw*.6,y0),(xa,y0)],fill='#f6b26b' if (sol and i in hl) else '#9fc5e8',w=1.2)
        f.T((xa+bw*.3,y0+15),str(l),size=11)
    f.L((x0,y0),(x1,y0),w=1.3);f.L((x0,y0),(x0,y1),w=1.3);f.T((x1,y0+28),xl,size=11,anchor='end');f.T((x0+4,y1-6),yl,size=11,anchor='start')
    return f.out()
