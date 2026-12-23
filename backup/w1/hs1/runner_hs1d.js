// 12-10 형님: 3장씩, 3장 완성 확인(API 목록에 결과가 뜸) 후 다음 3장. 경고·캡차 즉시 정지.
(async()=>{const P='amgi_hs1d_';
if(window.__amgiD)clearInterval(window.__amgiD);if(window.__amgiH)clearInterval(window.__amgiH);
if(!localStorage[P+'q']){localStorage[P+'q']=JSON.stringify(window.__Q);localStorage[P+'i']='0';localStorage[P+'log']='[]';localStorage[P+'batch']='[]';localStorage[P+'jobs']='{}';}
const L=m=>{const a=JSON.parse(localStorage[P+'log']);a.push(new Date().toTimeString().slice(0,8)+' '+m);localStorage[P+'log']=JSON.stringify(a);};
const warn=()=>/banned|금지된|차단|위반|community guidelines|가이드라인 위반|captcha|verify you are human|사람인지 확인/i.test(document.body.innerText);
function submit(p){const t=document.querySelector('#desktop_input_bar');t.focus();
 Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(t,p);
 t.dispatchEvent(new Event('input',{bubbles:true}));
 setTimeout(()=>t.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,bubbles:true})),800);}
const key=p=>p.slice(0,40)+'|'+p.split(', wearing ')[1].slice(0,40);
async function done(batch){const r=await fetch('/api/imagine?user_id=b24c1e37-a2e8-40fa-8a2a-7c2cb81d9055&page_size=40',{credentials:'include',headers:{'x-csrf-protection':'1'}}).then(r=>r.json());
 const J=JSON.parse(localStorage[P+'jobs']);let ok=true;
 for(const [n,p] of batch){const k=key(p);const j=r.data.find(x=>x.full_command&&x.full_command.includes(', wearing ')&&key(x.full_command)===k&&!x.parent_id);if(j)J[n]=j.id;else ok=false;}
 localStorage[P+'jobs']=JSON.stringify(J);return ok;}
let lock=false;
window.__amgiD=setInterval(async()=>{
 if(lock||localStorage[P+'stop'])return;lock=true;try{
 if(warn()){localStorage[P+'stop']='warn';L('WARN 정지 i='+localStorage[P+'i']);return;}
 const Q=JSON.parse(localStorage[P+'q']);let i=+localStorage[P+'i'];const B=JSON.parse(localStorage[P+'batch']);const last=+(localStorage[P+'last']||0);
 if(B.length>0&&B.length<3&&i<Q.length&&Q[i]){ if(Date.now()-last<25000)return; }
 else { if(Date.now()-last<40000)return;
   if(B.length){ if(!(await done(B)))return; L('BATCH DONE '+B.map(x=>x[0]).join(','));localStorage[P+'batch']='[]'; }
   if(i>=Q.length){localStorage[P+'stop']='done';L('DONE');return;} }
 submit(Q[i][1]);localStorage[P+'last']=Date.now();const B2=JSON.parse(localStorage[P+'batch']);B2.push(Q[i]);localStorage[P+'batch']=JSON.stringify(B2);localStorage[P+'i']=String(i+1);L('SUB '+Q[i][0]);
 }finally{lock=false}
},5000);
return 'runner hs1d on';})()
