(()=>{const m=monaco.editor.getModels()[0];let v=m.getValue();const c={};
const R=(name,re,f)=>{c[name]=0;v=v.replace(re,(...a)=>{c[name]++;return f(...a)})};
R('al',/DATA\[(['"])고2\1\]\[(['"])(1-[12])\2\]\[(['"])수학\4\]/g,(x,q1,q2,e,q4)=>`DATA[${q1}고2${q1}][${q2}${e}${q2}][${q4}대수학${q4}]`);
R('k1',/DATA\[(['"])고1\1\]\[(['"])(1-[12])\2\]\[(['"])수학\4\]/g,(x,q1,q2,e,q4)=>`DATA[${q1}고1${q1}][${q2}${e}${q2}][${q4}공통수학1${q4}]`);
R('k2',/DATA\[(['"])고1\1\]\[(['"])(2-[12])\2\]\[(['"])수학\4\]/g,(x,q1,q2,e,q4)=>`DATA[${q1}고1${q1}][${q2}${e}${q2}][${q4}공통수학2${q4}]`);
R('sAL',/(C\.AL[12]\s*=\s*\{g:\s*["']고2["'],\s*name:\s*["']수학["'],\s*short:\s*["'])고2 · 수학/g,(x,a)=>a+'고2 · 대수학');
R('s1',/(C\.(?:Q1|Q2|CM1|CM2)\s*=\s*\{g:\s*["']고1["'],\s*name:\s*["']수학["'],\s*short:\s*["'])고1 · 수학/g,(x,a)=>a+'고1 · 공통수학1');
R('s2',/(C\.(?:Q3|Q4|CN1|CN2)\s*=\s*\{g:\s*["']고1["'],\s*name:\s*["']수학["'],\s*short:\s*["'])고1 · 수학/g,(x,a)=>a+'고1 · 공통수학2');
window.__ok=v;return JSON.stringify({c,d:v.length-m.getValue().length})})()
