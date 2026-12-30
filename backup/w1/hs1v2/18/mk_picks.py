# 형님이 고르신 번호(12-31 새벽) → picks_18.json. n번 = candidates[n-1]
import json
C=json.load(open('candidates.json'));D={k:[1,2] for k in C}
D.update({'27':[2],'29':[1,4],'32':[1],'33':[2],'34':[1,3],'35':[1,4],'37':[2,3],'39':[1],'40':[1,3],'41':[1],'42':[2],'43':[1],'44':[1],'45':[1,3],'47':[1],'48':[1,4],'49':[1,2,3],'50':[1]})
P={k:[C[k][i-1] for i in v] for k,v in D.items()}
json.dump(P,open('picks_18.json','w'),indent=0);print(sum(map(len,P.values())))
