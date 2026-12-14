# 12-14 형님: 끝 '시험 전에 한 번 더 / 구독하고 같이 외워요' 빼고 다른 문구로. 노래는 그 줄 앞에서 끊고(audEnd), 새 문구를 화면 자막으로 3초.
import json,sys
NEW='외운 만큼 점수 된다! 예상 기출문제로 확인해 봐요'
def fix(path):
    C=json.load(open(path))
    L=C['lines']; i=[j for j,l in enumerate(L) if '시험 전에' in l['text']]
    if not i: return C.get('audEnd')
    i=i[0]; AE=round(L[i]['t0']+0.1,2)
    del L[i:]
    L[-1]['t1']=min(L[-1]['t1'],AE)
    L.append({'t0':round(AE+0.3,2),'t1':round(AE+3.4,2),'text':NEW})
    C['audEnd']=AE; C['endst']=C['dur']=round(AE+3.6,2)
    json.dump(C,open(path,'w'),ensure_ascii=False,indent=1); return AE
if __name__=='__main__':
    for p in sys.argv[1:]: print(p,fix(p))
