import json,re,numpy as np
from scipy.ndimage import uniform_filter1d
s=json.load(open('s04_08.json'));x=[e for e in s if e['k']=='08'][0]
L=[l for l in x['sung'].split('\n') if l.strip() and not l.startswith('[')]
A={48:182.9,49:186.8,50:190.7,0:7.5,1:16,8:45,12:60,18:77,24:89,30:118,35:137,40:154,45:170,47:179}
D=209.7
em,es=np.load('tim/e08.npy');v=uniform_filter1d(em/em.mean(),3);d=np.diff(v,prepend=v[0]);th=np.percentile(d,85)
on=[i*0.05 for i in range(1,len(d)-1) if d[i]>th and d[i]>=d[i-1] and d[i]>=d[i+1]]
w=[max(4,len(re.findall('[가-힣A-Za-z0-9]',l))) for l in L]
ks=sorted(A);t=[None]*len(L)
for a,b in zip(ks,ks[1:]+[len(L)]):
    ta=A[a];tb=A[b] if b in A else ta+4
    tot=sum(w[a:b]);acc=0
    for q in range(a,b):
        est=ta+(tb-ta)*acc/tot;acc+=w[q]
        if q in A: t[q]=A[q];continue
        c=[o for o in on if abs(o-est)<0.8]
        t[q]=round(min(c,key=lambda o:abs(o-est)) if c else est,2)
for q in range(1,len(t)):
    if t[q]<t[q-1]+1.2: t[q]=round(t[q-1]+1.2,2)
json.dump({str(i):v for i,v in enumerate(t)},open('ov08.json','w'))
YR={'천팔백오십삼':'1853','천팔백오십사':'1854','천팔백오십팔':'1858','천팔백육십팔':'1868','천팔백팔십구':'1889','천팔백칠십육':'1876','천팔백구십사':'1894','천구백사':'1904','천구백십':'1910','제이 차':'제2차'}
disp=[]
for l in L:
    for k2,v2 in YR.items(): l=l.replace(k2,v2)
    disp.append(l)
x['disp']=disp;json.dump(s,open('s04_08.json','w'),ensure_ascii=False,indent=1)
def ts(sec):h=int(sec//3600);m=int(sec%3600//60);return f"{h}:{m:02d}:{sec%60:05.2f}"
ass=["[Script Info]","PlayResX: 640","PlayResY: 360","","[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BorderStyle, Outline, Shadow, Alignment, MarginV","Style: D,Noto Sans CJK KR,22,&H00FFFFFF,&H00000000,1,2,0,2,40","Style: N,Noto Sans CJK KR,16,&H0000FFFF,&H00000000,1,1,0,8,20","","[Events]","Format: Layer, Start, End, Style, Text"]
for i,(a,l) in enumerate(zip(t,disp)):
    b=t[i+1]-0.05 if i+1<len(t) else D-1
    ass.append(f"Dialogue: 0,{ts(a)},{ts(min(b,a+9))},D,{l}")
    ass.append(f"Dialogue: 0,{ts(a)},{ts(min(b,a+9))},N,#{i}  {a:.1f}s")
open('tim/p08.ass','w').write('\n'.join(ass))
print([round(v,1) for v in t])
