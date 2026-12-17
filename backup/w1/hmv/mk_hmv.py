"""고등 수학 동영상 강의 → 스킨 블록 2개 + 적용 스크립트
 - hmv_block.js : /*AMGI-HMV*/ 과목 정의(C.Q1~Q4, SD 단원 목록, DATA 고1 수학). 메인 스크립트의 /*AMGI-HOOK*/ 앞.
 - vid_block.js : /*AMGI-VID*/ 영상 블록(중등 VID + 고등 Q1~Q4). 기존 </body> 앞 <script>/*AMGI-VID*/ 교체.
 - apply_hmv.js : 티스토리 스킨 편집 탭에서 실행 → c 확인 → monaco setValue(window.__ok) → 적용.
사용: python3 mk_hmv.py"""
import json, os
from hmv_data import COURSES, TODAY
E = os.path.dirname(os.path.abspath(__file__)) + '/'
J = lambda x: json.dumps(x, ensure_ascii=False)
# 1) 과목 블록
parts = []
for k, g, ex, title, units in COURSES:
    eps = [{'n': 'Q' + n, 'lab': n, 'u': u, 't': t, 'd': '', 'img': None, 'url': None} for n, u, t, d, v in units]
    notes = [['Q' + n, t, d, [], []] for n, u, t, d, v in units]
    parts.append("C.%s={g:%s,name:'수학',short:%s,title:%s,total:%d,nosong:1,eps:%s};" % (k, J(g), J(g + ' · 수학'), J(title), len(eps), J(eps)))
    parts.append("SD.%s={notes:%s,qs:[]};" % (k, J(notes)))
    parts.append("DATA[%s]=DATA[%s]||{};DATA[%s][%s]=DATA[%s][%s]||{};DATA[%s][%s]['수학']=[%s];" % (J(g), J(g), J(g), J(ex), J(g), J(ex), J(g), J(ex), J(k)))
# 첫 화면 TODAY 한 문제: qs가 비어 있으면 quiz()가 멈추므로 Q 맵에 기본 문제를 넣음
parts.append("try{" + ''.join("Q.%s=%s;" % (k, J([[q, o, e] for q, o, e in v])) for k, v in TODAY.items()) + "}catch(e){}")
hmv = "/*AMGI-HMV*/(function(){try{" + ''.join(parts) + "}catch(e){console.log('amgi HMV',e)}})();\n"
open(E + 'hmv_block.js', 'w').write(hmv)
# 2) 영상 블록
V = json.load(open(E + 'vid_data_mid.json'))
for k, g, ex, title, units in COURSES:
    V[k] = {n: [list(x) for x in v] for n, u, t, d, v in units}
tm = open(E + 'vid_tmpl.js').read()
vb = tm.replace('__VID__', json.dumps(V, ensure_ascii=False, separators=(',', ':'))).replace('__VONLY__', json.dumps([c[0] for c in COURSES]))
open(E + 'vid_block.js', 'w').write(vb)
# 3) 적용 스크립트
apply = """(()=>{const HB=%s;const VB=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakHMV=v;const c={};
const T1="console.log('amgi HMV',e)}})();";
c.hmv=0;if(v.indexOf('/*AMGI-HMV*/')>=0){const i0=v.indexOf('/*AMGI-HMV*/'),i1=v.indexOf(T1,i0);if(i1>i0){let e1=i1+T1.length;if(v[e1]==='\\n')e1++;v=v.slice(0,i0)+HB+v.slice(e1);c.hmv=2}}else{const n=v.split('/*AMGI-HOOK*/').length-1;if(n===1){v=v.replace('/*AMGI-HOOK*/',()=>HB+'/*AMGI-HOOK*/');c.hmv=1}else c.hookN=n}
c.vid=0;{const i0=v.indexOf('/*AMGI-VID*/');if(i0>=0){const i1=v.indexOf('</script>',i0);if(i1>i0){v=v.slice(0,i0)+VB+v.slice(i1);c.vid=1}}}
return JSON.stringify({c,len:v.length,apply:(window.__ok=v,1)});})()
""" % (json.dumps(hmv, ensure_ascii=True), json.dumps(vb, ensure_ascii=True))
open(E + 'apply_hmv.js', 'w').write(apply)
print(len(hmv), len(vb), len(apply), sum(len(x) for x in V.values()))
