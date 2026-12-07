const T=await fetch('https://tistory1.daumcdn.net/tistory/9111316/skin/images/sci2data.js?'+Date.now()).then(r=>r.text());const D=JSON.parse(T.replace('/*SCI2*/',''));const P={notes:D.notes,qs:D.qs,ly:D.ly,eps:D.eps.map(e=>({...e,d:'',img:null,url:null}))};
const m=monaco.editor.getModels()[0];let v=m.getValue();try{localStorage.setItem('amgiSkinBackup28',v)}catch(e){};const r={};
const RP=[];const rep=(a,b)=>RP.push([a,b]);
let i=v.indexOf('const SD=')+9,j=v.indexOf(';\n',i);const SD=JSON.parse(v.slice(i,j));SD.s={notes:P.notes,qs:P.qs};v=v.slice(0,i)+JSON.stringify(SD).replace(/<\//g,'<\\/')+v.slice(j);
i=v.indexOf('const LY=')+9;j=v.indexOf(';\nfunction lyKey',i);const LY=JSON.parse(v.slice(i,j));Object.assign(LY,P.ly);v=v.slice(0,i)+JSON.stringify(LY).replace(/<\//g,'<\\/')+v.slice(j);
rep("C.h.eps=[...C.h.eps.filter(","C.s={g:'중2',name:'과학',short:'중2 · 과학',title:'중2 과학 2학기',total:"+P.eps.length+",nosong:1,eps:"+JSON.stringify(P.eps)+"};\nC.h.eps=[...C.h.eps.filter(");
rep("const DATA={'중2':{'2-2':{'역사':['m']}},","const DATA={'중2':{'2-2':{'역사':['m'],'과학':['s']}},");
rep("unitOf:k=>HMAP[k]||''};","unitOf:k=>HMAP[k]||''};\n if(SD[c])return{notes:SD[c].notes,qs:SD[c].qs.map(q=>({q:q[1],o:q[2],a:q[3],e:q[4],u:q[0]})),units:SD[c].notes.map(n=>{const e=(C[c].eps||[]).find(x=>x.n===n[0]);return[n[0],(e?e.u+' ':'')+n[1]]}),unitOf:k=>k};");
rep("function quiz(){const qk=cur==='m'?(day%2?'k':'w'):cur;","function quiz(){const qk=cur==='m'?(day%2?'k':'w'):cur;if(!Q[qk]&&SD[qk])Q[qk]=SD[qk].qs.map(q=>[q[1],q[2].slice(0,4),q[4]]);if(!QIMG[qk])QIMG[qk]=QIMG.w;");
rep("prog();resume();quiz();$('modes').hidden=false;","prog();resume();quiz();$('modes').hidden=false;{const sb=document.querySelector('#modes [data-m=\"song\"]');if(sb)sb.hidden=!!C0.nosong;if(C0.nosong&&mode==='song')mode='note'}");
rep("${sel.s} 암기송`;","${sel.s} ${C0.nosong?'핵심요점정리 · 문제':'암기송'}`;");
rep("function open(e){LS.set(","function open(e){if(!e||!e.url)return;LS.set(");
rep("<p>2학기 2회고사 · 역사</p>","<p>2학기 2회고사 · 역사 · 과학</p>");
const bad=RP.filter(([a])=>v.split(a).length-1!==1).map(x=>x[0].slice(0,25));if(bad.length){'ABORT '+JSON.stringify(bad)}else{RP.forEach(([a,b])=>{v=v.replace(a,()=>b)});
m.pushEditOperations([],[{range:m.getFullModelRange(),text:v}],()=>null);
window.confirm=()=>true;window.alert=()=>{};const bt=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='적용');bt.click();await new Promise(res=>setTimeout(res,3500));r.saved=bt.disabled;r.s=SD.s.qs.length;JSON.stringify(r)}