# 가사 줄 ↔ 받아쓰기(단어 시각) 자모 정렬. python3 align.py 02 /tmp/w/w02.json → al_NN.json, split_NNl.json
import sys,json,re,unicodedata,importlib.util,io,contextlib
n,wf=sys.argv[1:3]
src=open(f'build_{n}.py').read();ns={}
if '\nC1,C2' in src: exec('C1,C2'+src.split('\nC1,C2',1)[1].split('\n',1)[0],ns)
exec('L='+src.split('\nL=',1)[1].split('\n# ',1)[0].split('\nMID',1)[0],ns);L=[l[0] for l in ns['L']]
exec('CUT='+src.split('\nCUT=',1)[1].split('\n',1)[0],ns);CUT=ns['CUT']
MID=eval(src.split('\nMID=',1)[1].split('\n',1)[0])
J=lambda s:[c for c in unicodedata.normalize('NFD',re.sub(r'[^가-힣0-9]','',s))]
NUM={'1811년':'천팔백십일년','1862년':'천팔백육십이년','1861년':'천팔백육십이년','33명':'서른세명','3년':'삼년','8도':'팔도','12':'열두','5월':'오월','10월':'시월'}
W=json.load(open(wf));A=[]
for a,b,w in W:
    for k,v in NUM.items(): w=w.replace(k,v)
    j=J(w)
    for i,c in enumerate(j): A.append((c,a+(b-a)*i/max(1,len(j)),i==0))
B=[];
for i,l in enumerate(L):
    for k,c in enumerate(J(l)): B.append((c,i,k))
import numpy as np
N,M=len(B),len(A);D=np.zeros((N+1,M+1));D[:,0]=-np.arange(N+1)*.6;D[0,:]=-np.arange(M+1)*.6
for i in range(1,N+1):
    for j in range(1,M+1):
        D[i,j]=max(D[i-1,j-1]+(1 if B[i-1][0]==A[j-1][0] else -.7),D[i-1,j]-.6,D[i,j-1]-.6)
i,j=N,M;T={}
while i and j:
    m=B[i-1][0]==A[j-1][0]
    if abs(D[i,j]-(D[i-1,j-1]+(1 if m else -.7)))<1e-9: T[i-1]=(A[j-1][1],m);i-=1;j-=1
    elif abs(D[i,j]-(D[i-1,j]-.6))<1e-9:i-=1
    else:j-=1
def at(p):  # p번째 자모 시각: 가까운 맞은 자모에서
    q=[T[k][0]-(k-p)*.06 for k in range(p,min(N,p+9)) if k in T and T[k][1]]
    return round(q[0],2) if q else None
S0={};
for p,(c,i,k) in enumerate(B): S0.setdefault(i,p)
al=[at(S0[i]) for i in range(len(L))];sp={}
for i,c in {**CUT,**{k:None for k in MID if k not in CUT}}.items():
    if c: sp[str(i)]=at(S0[i]+len(J(L[i][:L[i].index(c)+len(c)])))
for i,c in MID.items():  # 글자면 그 말이 시작하는 시각(장면만 바꿈)
    if isinstance(c,str): sp[str(i)]=at(S0[i]+len(J(L[i][:L[i].index(c)])))
ok=[sum(1 for p,b in enumerate(B) if b[1]==i and T.get(p,(0,0))[1])/max(1,len(J(L[i]))) for i in range(len(L))]
for i,l in enumerate(L): print(i,al[i],f'{ok[i]:.0%}',l,sp.get(str(i),''))
json.dump(al,open(f'al_{n}.json','w'));json.dump(sp,open(f'split_{n}l.json','w'))
