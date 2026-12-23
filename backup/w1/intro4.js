// 새 인트로 D(역사책 팝업북) / E(두루마리 속으로 비행). C.intro4={type:'D'|'E', imgs:[...]} — imgs[0]은 첫 장면(빨려 들어갈 그림)
(function(){
const C=window.CFG;if(!C.intro4)return;const I=C.intro4;const E=C.introEnd;
const oi=document.getElementById('intro');if(oi)oi.style.display='none';
const st=document.createElement('style');st.textContent=`
@font-face{font-family:SM;src:url(fonts/SongMyung.ttf)}@font-face{font-family:NB;src:url(fonts/NanumBrush.ttf)}@font-face{font-family:BHS;src:url(fonts/BlackHanSans.ttf)}
#i4{position:absolute;inset:0;z-index:4;overflow:hidden;background:#120c08}
#i4 .bgb{position:absolute;inset:-40px;background-size:cover;background-position:center;filter:blur(18px) brightness(.35) saturate(.8)}
#i4 .stage{position:absolute;inset:0;perspective:1700px;perspective-origin:50% 30%}
#i4 .book{position:absolute;left:50%;top:52%;width:1440px;height:860px;margin:-430px 0 0 -720px;transform-style:preserve-3d}
#i4 .pg{position:absolute;top:0;width:720px;height:860px;background:linear-gradient(90deg,#e9d8ae,#f6ecd0 18%,#f3e6c4 85%,#d9c391);box-shadow:inset 0 0 60px rgba(120,80,30,.35);transform-style:preserve-3d}
#i4 .pl{left:0;background:linear-gradient(270deg,#cdb684,#f3e6c4 14%,#f6ecd0 80%,#e9d8ae)}
#i4 .pr{left:720px}
#i4 .cover{position:absolute;left:720px;top:-6px;width:730px;height:872px;transform-origin:0 50%;transform-style:preserve-3d}
#i4 .cover .f,#i4 .cover .b{position:absolute;inset:0;backface-visibility:hidden}
#i4 .cover .f{background:radial-gradient(ellipse at 40% 40%,#8a1a1a,#4a0a0a);border:10px solid #3a0606;box-shadow:inset 0 0 0 6px #c9a24a,inset 0 0 0 14px #4a0a0a,inset 0 0 0 18px #c9a24a;display:flex;align-items:center;justify-content:center;flex-direction:column}
#i4 .cover .f div{font-family:SM;color:#e8c660;font-size:84px;text-align:center;line-height:1.25;text-shadow:0 2px 0 #3a0606}
#i4 .cover .b{transform:rotateY(180deg);background:linear-gradient(90deg,#e9d8ae,#f6ecd0)}
#i4 .ttl{position:absolute;left:70px;right:70px;top:150px;text-align:center;font-family:SM;color:#3b2410}
#i4 .ttl .k{font-size:38px;letter-spacing:10px;color:#8a1a1a;margin-bottom:26px}
#i4 .ttl .t{font-size:104px;line-height:1.2}
#i4 .ttl .ln{width:300px;height:4px;background:#8a1a1a;margin:34px auto 0}
#i4 .pop{position:absolute;transform-origin:50% 100%;transform-style:preserve-3d;background-size:cover;background-position:center;border:8px solid #fff8e6;box-shadow:0 20px 40px rgba(0,0,0,.45)}
#i4 .p1{left:30px;top:80px;width:660px;height:470px}
#i4 .p2{left:-40px;top:240px;width:380px;height:260px}
#i4 .p3{left:380px;top:250px;width:380px;height:260px}
#i4 .scroll{position:absolute;left:50%;top:50%;width:1800px;height:700px;margin:-350px 0 0 -900px;transform-origin:50% 50%}
#i4 .silk{position:absolute;inset:0;background:linear-gradient(#5a1d14,#7a2a1a 7%,#e8dcc0 7.5%,#efe4c8 92.5%,#7a2a1a 93%,#5a1d14);box-shadow:0 30px 60px rgba(0,0,0,.6)}
#i4 .strip{position:absolute;left:60px;right:60px;top:70px;bottom:70px;display:flex;gap:0}
#i4 .strip div{flex:1;background-size:cover;background-position:center;filter:sepia(.75) saturate(.55) contrast(1.05) brightness(1.05);-webkit-mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent)}
#i4 .roll{position:absolute;top:-30px;bottom:-30px;width:56px;margin-left:-28px;border-radius:20px;background:linear-gradient(90deg,#2b1408,#7a4a22 35%,#c08a4a 50%,#7a4a22 65%,#2b1408);box-shadow:0 10px 30px rgba(0,0,0,.6)}
#i4 .roll:before,#i4 .roll:after{content:'';position:absolute;left:8px;right:8px;height:40px;border-radius:12px;background:#d4a64a}
#i4 .roll:before{top:-24px}#i4 .roll:after{bottom:-24px}
#i4 .lab{position:absolute;right:120px;top:90px;writing-mode:vertical-rl;font-family:NB;font-size:62px;color:#1a0f08;background:rgba(239,228,200,.85);padding:24px 18px;border:3px solid #7a2a1a;line-height:1.05;z-index:3}
#i4 .seal{position:absolute;right:150px;bottom:110px;width:90px;height:90px;background:#b3201a;color:#f3e6c4;font-family:SM;font-size:30px;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.05;border-radius:6px;z-index:3;transform:rotate(-4deg)}
#i4 .full{position:absolute;inset:0;background-size:cover;background-position:center;opacity:0}
`;document.head.appendChild(st);
const R=document.createElement('div');R.id='i4';document.body.appendChild(R);
const T=C.title.replace(/<br>/g,'<br>');
if(I.type==='D')R.innerHTML=`<div class="bgb" style="background-image:url(${I.imgs[0]})"></div><div class="stage"><div class="book">
<div class="pg pl"></div>
<div class="pg pr"><div class="pop p2" style="background-image:url(${I.imgs[1]})"></div><div class="pop p3" style="background-image:url(${I.imgs[2]})"></div><div class="pop p1" style="background-image:url(${I.imgs[0]})"></div></div>
<div class="cover"><div class="f"><div>${T}</div></div><div class="b"><div class="ttl" style="transform:scaleX(1)"><div class="k">${C.kicker}</div><div class="t">${T}</div><div class="ln"></div></div></div></div></div></div><div class="full" style="background-image:url(${I.imgs[0]})"></div>`;
if(I.type==='E')R.innerHTML=`<div class="bgb" style="background-image:url(${I.imgs[0]});filter:blur(26px) brightness(.25) sepia(.6)"></div><div class="scroll"><div class="silk"></div><div class="strip">${[I.imgs[1],I.imgs[2],I.imgs[0],I.imgs[3]].map(s=>`<div style="background-image:url(${s})"></div>`).join('')}</div>
<div class="lab">${C.title.split("<br>").map(x=>`<span style="display:block;white-space:nowrap">${x}</span>`).join("")}</div><div class="seal">${C.kicker.split('·').pop().trim()}<br>곡</div><div class="roll r0"></div><div class="roll r1"></div></div><div class="full" style="background-image:url(${I.imgs[0]})"></div>`;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));const eo=x=>1-Math.pow(1-x,3);const ei=x=>x*x*x;const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c1=1.70158*1.4,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const $=s=>R.querySelector(s);
window.intro4=function(t){
 R.style.display=t<E+0.3?'block':'none';if(t>=E+0.3)return;R.style.opacity=t<E?1:1-(t-E)/0.3;
 const full=$('.full');
 if(I.type==='D'){
  const o=eio(cl((t-0.15)/0.95));$('.cover').style.transform=`rotateY(${-178*o}deg)`;
  const dive=ei(cl((t-2.2)/1.2));
  const tilt=48-30*eo(cl((t-1.0)/1.2))-18*dive, x=-360*(1-o)+360*dive, y=60*(1-o)-140*dive, z=-260+200*eo(cl(t/1.2))+1500*dive;
  $('.book').style.transform=`translate3d(${x}px,${y}px,${z}px) rotateX(${tilt}deg) rotateZ(${-4*(1-o)}deg)`;
  const pu=k=>back(cl((t-1.05-k*0.18)/0.55));
  $('.p1').style.transform=`rotateX(${-90*pu(1)+ (1-cl((t-1.23)/0.55))*0}deg)`;$('.p2').style.transform=`rotateX(${-90*pu(0)}deg) translateZ(-60px)`;$('.p3').style.transform=`rotateX(${-90*pu(2)}deg) translateZ(-60px)`;
  // 팝업은 페이지 위에 누워 있다가(0deg) 일어선다(-90deg 보정: 책이 기울어 있으므로 -tilt 만큼만)
  ['.p1','.p2','.p3'].forEach((s,k)=>{const q=pu([1,0,2][k]);$(s).style.transform=`rotateX(${-(tilt+4)*q}deg)`+(k?` translateZ(-40px)`:'');$(s).style.opacity=cl(q*4)});
  {const q=eio(cl((t-2.6)/0.9));full.style.opacity=cl(q*1.6);full.style.transform=I.fly?`scale(${0.42+0.88*q-0.1*cl((t-3.3)/0.6)}) translate(${(1-q)*14-2*q}%,${(1-q)*-12+1.5*q}%) rotate(${-2*q}deg)`:`scale(${0.42+0.58*q}) translate(${(1-q)*14}%,${(1-q)*-12}%)`;if(I.fly){full.style.filter=`sepia(${.7*(1-q)}) saturate(${.6+.4*q})`;['.p1','.p2','.p3'].forEach(s=>$(s).style.filter='sepia(.7) saturate(.6)')}full.style.boxShadow='0 0 0 '+(10*(1-q))+'px #fff8e6';$('.stage').style.opacity=1-cl((t-3.2)/0.3)}
 }
 if(I.type==='E'){
  const u=eio(cl((t-0.1)/1.2));const w=1680;const half=w/2*u;
  $('.r0').style.left=(900-half)+'px';$('.r1').style.left=(900+half)+'px';
  $('.strip').style.clipPath=`inset(0 ${(1-u)*50}% 0 ${(1-u)*50}%)`;
  $('.lab').style.opacity=cl((t-1.0)/0.4);$('.lab').style.transform=`translateY(${(1-eo(cl((t-1.0)/0.5)))*-40}px)`;$('.seal').style.opacity=cl((t-1.3)/0.2);$('.seal').style.transform=`rotate(-4deg) scale(${1.8-0.8*back(cl((t-1.3)/0.35))})`;
  const f=ei(cl((t-1.9)/1.5));const sc=0.92+0.08*eo(cl(t/1.5))+7*f;
  // 세 번째 칸(첫 장면) 중심으로 빨려 들어감: 그 칸 중심 x = 60+ (1680/4)*2.5 = 1110 → stage 중심(900)에서 +210
  $('.scroll').style.transformOrigin=`${1110}px 50%`;$('.scroll').style.transform=`scale(${sc}) rotate(${-1.5*f}deg)`;
  R.querySelectorAll('.strip div').forEach((d,k)=>{if(k===2)d.style.filter=`sepia(${.75*(1-f*1.6)}) saturate(${.55+.6*f}) contrast(1.05) brightness(${1.05})`});
  $('.lab').style.filter=$('.seal').style.filter=`blur(${f*10}px)`;
  full.style.opacity=cl((t-3.15)/0.2);full.style.transform=`scale(${1.08-0.08*cl((t-3.0)/0.6)})`;
 }
};})();
