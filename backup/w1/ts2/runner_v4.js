const Q=[["09-09r", "a photorealistic scene: over the shoulder shot of a government official at a wooden desk signing a fancy paper certificate with a wax seal and handing it to an investor, coins exchanged, cinematic detail, in the lower foreground two cute 3D vinyl chibi figures, a red-haired girl in red armor and a brown-haired boy in green armor, standing on the floor at ground level, clearly visible at a medium size, not on any table or desk, natural scale next to the people, the girl holding up a wax seal stamp, strong chiaroscuro lighting, photorealistic background, no text, no letters, no flags --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 10 --ar 9:16 --v 7"], ["09-11r", "a photorealistic scene: a bright investment office, on the left a young person buying shares alone on a laptop, on the right a fund manager team in suits handling money for a long line of people, cinematic detail, in the lower foreground two cute 3D vinyl chibi figures, a red-haired girl in red armor and a brown-haired boy in green armor, standing on the floor at ground level, clearly visible at a medium size, not on any table or desk, natural scale next to the people, pointing at the laptop and the line, strong chiaroscuro lighting, photorealistic background, no text, no letters, no flags --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 10 --ar 9:16 --v 7"], ["10-08r", "a photorealistic scene: close up shot of a girl at a dessert shop choosing between a cake and an ice cream, the ice cream fading away like a ghost as she picks the cake, cinematic detail, beside her at the counter base two cute 3D vinyl chibi figures, a red-haired girl in red armor and a brown-haired boy in green armor, standing on the floor at ground level, clearly visible at a medium size, not on any table or desk, natural scale next to the people, happily sharing a slice of cake, strong chiaroscuro lighting, photorealistic background, no text, no letters, no flags --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 10 --ar 9:16 --v 7"], ["16-13r", "a photorealistic scene: one single continuous wide vertical view, a glowing blue sky ozone layer high above Montreal, below it a green wetland full of flying birds, and far in the distance a harbor where inspectors check sealed cargo containers, cinematic detail, in the lower foreground two cute 3D vinyl chibi figures, a red-haired girl in red armor and a brown-haired boy in green armor, standing on the floor at ground level, clearly visible at a medium size, not on any table or desk, natural scale next to the people, pointing up at the birds, strong chiaroscuro lighting, photorealistic background, no text, no letters, no flags --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/79291c40-6032-4d6c-9aae-7e671f7bb173/0_2.png --ow 10 --ar 9:16 --v 7"]];


(()=>{const P='amgi_v4_';
if(window.__amgiV4)clearInterval(window.__amgiV4);
if(!localStorage[P+'q']){localStorage[P+'q']=JSON.stringify(Q);localStorage[P+'i']='0';localStorage[P+'log']='[]';}
const L=m=>{const a=JSON.parse(localStorage[P+'log']);a.push(new Date().toTimeString().slice(0,8)+' '+m);localStorage[P+'log']=JSON.stringify(a);};
const uu=()=>[...document.querySelectorAll('img')].map(i=>(i.src.match(/cdn\.midjourney\.com\/([0-9a-f-]{36})\//)||[])[1]).filter(Boolean);
window.__seenV4=window.__seenV4||new Set(uu());
const warn=()=>/banned|금지된|차단|위반|warning|경고|community guidelines|가이드라인|captcha|verify you are human/i.test(document.body.innerText);
const busy=()=>/\b\d{1,3}%|시작 중|대기 중/.test((document.querySelector('main')||document.body).innerText.slice(0,4000));
function submit(p){const t=document.querySelector('#desktop_input_bar');t.focus();
 Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(t,p);
 t.dispatchEvent(new Event('input',{bubbles:true}));
 setTimeout(()=>t.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,bubbles:true})),800);}
window.__amgiV4=setInterval(()=>{
 if(localStorage[P+'stop'])return;
 if(warn()){localStorage[P+'stop']='warn';L('WARN 정지 i='+localStorage[P+'i']);return;}
 const Q2=JSON.parse(localStorage[P+'q']);let i=+localStorage[P+'i'];
 const nu=uu().filter(u=>!window.__seenV4.has(u));
 if(nu.length){nu.forEach(u=>window.__seenV4.add(u));L('NEW '+nu.join(','));}
 const inb=+(localStorage[P+'inb']||0);const last=+(localStorage[P+'last']||0);
 if(inb>0&&inb<3&&i<Q2.length){ if(Date.now()-last<25000)return; }
 else { // batch boundary: wait until all done
   if(Date.now()-last<60000)return; if(busy())return; localStorage[P+'inb']='0';
   if(i>=Q2.length){localStorage[P+'stop']='done';L('DONE');return;}
 }
 submit(Q2[i][1]);localStorage[P+'last']=Date.now();localStorage[P+'inb']=String((+(localStorage[P+'inb']||0))+1);
 localStorage[P+'i']=String(i+1);L('SUB '+Q2[i][0]);
},5000);
return 'runner v4 on';})()