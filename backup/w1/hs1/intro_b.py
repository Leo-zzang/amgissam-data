# 모든 암기송 공통 인트로 B(사건 몰아보기): cfg의 연도 장면에서 고르게 n개 뽑아 박자 간격으로 넘기고 제목에서 멈춘다
import json,sys
def add(cfgp,n=6,step=0.42,start=0.12,end=None,pick=None):
    c=json.load(open(cfgp))
    Y=[s for s in c['scenes'] if s.get('yr')]
    if pick: Y=[Y[i] for i in pick]
    elif len(Y)>n: Y=[Y[round(i*(len(Y)-1)/(n-1))] for i in range(n)]
    if not Y: Y=c['scenes'][1:n+1]
    cuts=[round(start+i*step,2) for i in range(len(Y)+1)]
    c['intro3']={'type':'B','imgs':[s['img'] for s in Y]+[c['scenes'][0]['img']],'yrs':[s.get('yr','') for s in Y],'evs':[s.get('ev','') for s in Y],'cuts':cuts}
    c['introEnd']=end or round(cuts[-1]+1.4,2)
    json.dump(c,open(cfgp,'w'),ensure_ascii=False,indent=1);return c['intro3'],c['introEnd']
if __name__=='__main__': print(add(sys.argv[1],*(int(x) for x in sys.argv[2:3])))
