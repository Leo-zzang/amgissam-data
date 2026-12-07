# 중2 한문 기존 120문제(hm_data) → TQD["n"] (기본=뜻→한자, 예상기출=나머지), 형님 선택: 기존 문제만 쭉 보기
import json, zlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hm_data import W, build
CIR='①②③④⑤'
U, Q = build(); D=[]; UN=[]
for k,(t,num,ws) in W.items():
    UN.append((k, f'{num} {t}')); c={'b':{i:0 for i in range(1,6)},'e':{i:0 for i in range(1,6)}}
    for i,(_,q,o,a,ex) in enumerate(Q[k]):
        tier='b' if '의 뜻을 가진 단어는' in q else 'e'
        ans=o[a]; rest=[x for j,x in enumerate(o) if j!=a]
        cc=c[tier]; tgt=min(cc,key=lambda p:(cc[p],(zlib.crc32(q.encode())+p)%5)); cc[tgt]+=1
        no=rest[:]; no.insert(tgt-1,ans)
        D.append(dict(t=tier,q=q,o=no,a=tgt,ex=f'[정답 {CIR[tgt-1]}] {ans}\n[풀이]\n1) {ex}',id=f'{k}_{tier}{i}',u=k))
from collections import Counter
print(len(D), Counter((d['u'],d['t']) for d in D))
js='window.TQD=window.TQD||{};TQD["n"]='+json.dumps({'units':UN,'D':D},ensure_ascii=False)+';'
open(sys.argv[1],'w').write(js.replace('</','<\\/'))
