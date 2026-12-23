// 한 장씩, 이전 그림이 끝나고 마지막 제출 후 150초 지나야 다음 제출. 경고·캡차 문구 보이면 즉시 정지.
(async()=>{const P='amgi_hs1b_';
if(window.__amgiH)clearInterval(window.__amgiH);
const URL_Q=window.__QURL;
if(!localStorage[P+'q']){const Q=await fetch(URL_Q).then(r=>r.json());localStorage[P+'q']=JSON.stringify(Q);localStorage[P+'i']='0';localStorage[P+'log']='[]';}
const L=m=>{const a=JSON.parse(localStorage[P+'log']);a.push(new Date().toTimeString().slice(0,8)+' '+m);localStorage[P+'log']=JSON.stringify(a);};
const warn=()=>/banned|금지된|차단|위반|community guidelines|가이드라인 위반|captcha|verify you are human|사람인지 확인/i.test(document.body.innerText);
const busy=()=>/\b\d{1,3}%|시작 중|대기 중|Starting|Queued/.test((document.querySelector('main')||document.body).innerText.slice(0,4000));
function submit(p){const t=document.querySelector('#desktop_input_bar');t.focus();
 Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(t,p);
 t.dispatchEvent(new Event('input',{bubbles:true}));
 setTimeout(()=>t.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,bubbles:true})),800);}
window.__amgiH=setInterval(()=>{
 if(localStorage[P+'stop'])return;
 if(warn()){localStorage[P+'stop']='warn';L('WARN 정지 i='+localStorage[P+'i']);return;}
 const Q=JSON.parse(localStorage[P+'q']);let i=+localStorage[P+'i'];
 const last=+(localStorage[P+'last']||0);
 if(Date.now()-last<150000)return; if(busy())return;
 if(i>=Q.length){localStorage[P+'stop']='done';L('DONE');return;}
 submit(Q[i][1]);localStorage[P+'last']=Date.now();localStorage[P+'i']=String(i+1);L('SUB '+Q[i][0]);
},5000);
return 'runner hs1 on';})()
