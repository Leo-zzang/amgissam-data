import json,sys
sys.path.insert(0,'/home/claude/w1');import scn01
C=json.load(open('cfg01.json'));L=C['lines']
def even(i0,i1,a,b):
    n=i1-i0+1;st=(b-a)/n
    for j in range(n): L[i0+j]['t0']=round(a+st*j,2);L[i0+j]['t1']=round(a+st*(j+1)-0.05,2)
L[0]['t0'],L[0]['t1']=0.6,3.4
even(1,6,3.5,25.0)
L[7]['t0']=25.0
even(11,14,46.5,58.8)
for n,(li,im,*_) in enumerate(scn01.SC):
    if n: C['scenes'][n]['t0']=round(max(0,L[li]['t0']-0.3),2)
for n in range(1,len(C['scenes'])):
    if C['scenes'][n]['t0']<C['scenes'][n-1]['t0']+3.5: C['scenes'][n]['t0']=round(C['scenes'][n-1]['t0']+3.5,2)
C['introEnd']=3.0
json.dump(C,open('cfg01.json','w'),ensure_ascii=False,indent=1)
print([ (round(s['t0'],1),s['card']['t']) for s in C['scenes']])
