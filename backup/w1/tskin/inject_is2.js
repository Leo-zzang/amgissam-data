const T=await fetch('https://tistory1.daumcdn.net/tistory/9111316/skin/images/is2data.js?'+Date.now()).then(r=>r.text());const D=JSON.parse(T.replace('/*SCI2*/',''));const P={notes:D.notes,qs:D.qs,ly:D.ly,eps:D.eps.map(e=>({...e,d:'',img:null,url:null}))};
const m=monaco.editor.getModels()[0];let v=m.getValue();try{localStorage.setItem('amgiSkinBackup29',v)}catch(e){};const r={};
const RP=[];const rep=(a,b)=>RP.push([a,b]);
let i=v.indexOf('const SD=')+9,j=v.indexOf(';\n',i);const SD=JSON.parse(v.slice(i,j));SD.c={notes:P.notes,qs:P.qs};v=v.slice(0,i)+JSON.stringify(SD).replace(/<\//g,'<\\/')+v.slice(j);
i=v.indexOf('const LY=')+9;j=v.indexOf(';\nfunction lyKey',i);const LY=JSON.parse(v.slice(i,j));Object.assign(LY,P.ly);v=v.slice(0,i)+JSON.stringify(LY).replace(/<\//g,'<\\/')+v.slice(j);
rep("C.h.eps=[...C.h.eps.filter(","C.c={g:'고1',name:'통합과학',short:'고1 · 통합과학',title:'고1 통합과학2 2학기',total:"+P.eps.length+",nosong:1,eps:"+JSON.stringify(P.eps)+"};\nC.h.eps=[...C.h.eps.filter(");
rep("'고1':{'2-2':{'한국사':['h']}}","'고1':{'2-2':{'한국사':['h'],'통합과학':['c']}}");
rep("<p>2학기 2회고사 · 한국사</p>","<p>2학기 2회고사 · 한국사 · 통합과학</p>");
const bad=RP.filter(([a])=>v.split(a).length-1!==1).map(x=>x[0].slice(0,25));if(bad.length){'ABORT '+JSON.stringify(bad)}else{RP.forEach(([a,b])=>{v=v.replace(a,()=>b)});
m.pushEditOperations([],[{range:m.getFullModelRange(),text:v}],()=>null);
window.confirm=()=>true;window.alert=()=>{};const bt=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='적용');bt.click();await new Promise(res=>setTimeout(res,3500));r.saved=bt.disabled;r.c=SD.c.qs.length;JSON.stringify(r)}