# 12-14 형님: 곡 끝을 교훈 가사 2줄로(Suno Extend). 노래는 끝까지 그대로 쓰고(교훈 뒤 Suno 아웃트로가 퀴즈 화면 밑에 깔림).
# 사용: lesson_end.fix(cfg, AE(연장 시작초), [(start,'줄1'),(start,'줄2')], end)  ※ 시간은 연장 클립 기준(aligned_lyrics)
import json
def fix(path,AE,ls,end):
    C=json.load(open(path)); L=C['lines']
    L[:]=[l for l in L if l['t0']<AE-0.05 and not any(w in l['text'] for w in ('외운 만큼','시험 전에','구독하고'))]
    L[-1]['t1']=min(L[-1]['t1'],AE)
    for i,(s,t) in enumerate(ls):
        e=ls[i+1][0]-0.1 if i+1<len(ls) else end+0.6
        L.append({'t0':round(AE+s,2),'t1':round(AE+e,2),'text':t})
    C.pop('audEnd',None); C['songFull']=1
    C['endst']=C['dur']=round(AE+end+1.8,2)
    json.dump(C,open(path,'w'),ensure_ascii=False,indent=1); return C['endst']
