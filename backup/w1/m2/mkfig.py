import sys;sys.path.insert(0,'.')
import importlib,specs,m2_q,m2_hard,json
importlib.reload(specs)
def match(text,D):
    ks=[k for k in D if k in text]
    return ks
QF={};HF={};miss=[]
for k in specs.Q:
    hits=[x for x in m2_q.Q if k in x[1]]
    if len(hits)!=1: miss.append(('Q',k,len(hits)))
    else: QF[hits[0][1]]=(specs.Q[k](False),specs.Q[k](True))
for k in specs.H:
    hits=[h for h in m2_hard.H if k in h['q']]
    if len(hits)!=1: miss.append(('H',k,len(hits)))
    else: HF[hits[0]['q']]=(specs.H[k](False),specs.H[k](True))
print('Q figs',len(QF),'H figs',len(HF),'miss',miss)
json.dump({'Q':QF,'H':HF},open('figs.json','w'),ensure_ascii=False)
h=['<html><head><meta charset=utf-8><style>body{font-family:serif;width:1500px}.r{display:flex;gap:10px;border-bottom:1px solid #ccc;padding:6px}.r>div{width:420px}.t{width:600px;font-size:13px}</style></head><body>']
for q,(a,b) in list(QF.items())+list(HF.items()):
    h.append(f'<div class=r><div class=t>{q}</div><div>{a}</div><div>{b}</div></div>')
open('prev.html','w').write(''.join(h))
