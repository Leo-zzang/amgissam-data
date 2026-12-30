# 형님이 고르신 번호(12-31) → picks_17.json. 1번=candidates[0], 2번=candidates[1]
import json
C=json.load(open('candidates.json'))
one='01 06 10 11 14 15 17 19 33 35 37 38 39 40 41 42 45 46'.split();two='34 43 44'.split()
P={k:([c[0]] if k in one else [c[1]] if k in two else list(c)) for k,c in C.items()}
P['02']=['02_n']  # 다시 만든 그림
json.dump(P,open('picks_17.json','w'),indent=0);print(sum(map(len,P.values())))
