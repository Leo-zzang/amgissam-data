// 새 인트로 3종 (C.intro3 = {type:'A'|'B'|'C', imgs:[...], yrs:[...], q:'질문', a:[img닫힘,img열림]})
(function(){
const C=window.CFG;if(!C.intro3)return;const I=C.intro3;
const st=document.createElement('style');st.textContent=`
@font-face{font-family:BHS;src:url(fonts/BlackHanSans.ttf)}
#i3{position:absolute;inset:0;z-index:4;overflow:hidden;background:#000;font-family:BHS,'Noto Sans CJK KR',sans-serif}
#i3 .L,#i3 .R{position:absolute;top:0;bottom:0;width:50%;background-size:200% 100%;z-index:3;box-shadow:0 0 60px #000}
#i3 .L{left:0;background-position:0 0}#i3 .R{right:0;background-position:100% 0}
#i3 .bg{position:absolute;inset:0;background-size:cover;background-position:center}
#i3 .T{position:absolute;left:0;right:0;top:50%;text-align:center;z-index:6;color:#fff;font-size:170px;line-height:1.08;letter-spacing:4px;
 text-shadow:0 0 30px rgba(0,0,0,.9),0 8px 0 #000;transform-origin:center}
#i3 .T em{font-style:normal;color:#FFD24A}
#i3 .K{position:absolute;left:0;right:0;text-align:center;z-index:6;font-family:'Noto Sans CJK KR';font-weight:900;font-size:58px;letter-spacing:18px;color:#fff;opacity:.9}
#i3 .Y{position:absolute;right:70px;bottom:170px;text-align:right;line-height:1;z-index:6;font-size:230px;color:rgba(255,210,74,.95);text-shadow:0 10px 0 #000,0 0 40px #000}
#i3 .bar{position:absolute;left:0;right:0;height:0;background:#000;z-index:5}
#i3 .fl{position:absolute;inset:0;background:#fff;z-index:9;opacity:0}
#i3 .Q{position:absolute;left:0;right:0;top:42%;text-align:center;z-index:6;color:#fff;font-size:120px;text-shadow:0 0 30px #000,0 6px 0 #000}
#i3 .sp{position:absolute;top:0;bottom:0;width:50%;background-size:cover;background-position:center;z-index:2}
#i3 .lab{position:absolute;bottom:90px;z-index:6;font-size:96px;color:#fff;text-shadow:0 6px 0 #000,0 0 24px #000}
`;document.head.appendChild(st);
const oi=document.getElementById('intro');if(oi)oi.style.display='none';const R=document.createElement('div');R.id='i3';document.body.appendChild(R);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));const back=x=>{const c1=1.70158*1.6,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const ease=x=>1-Math.pow(1-x,3);const E=C.introEnd;
const title=C.title.replace(/<br>/g,'<br>').replace(/^([^<]+)/,'<em>$1</em>');
if(I.type==='A'){R.innerHTML=`<div class="bg" style="background-image:url(${I.imgs[1]})"></div><div class="L" style="background-image:url(${I.imgs[0]})"></div><div class="R" style="background-image:url(${I.imgs[0]})"></div>
<div class="bar" style="top:0"></div><div class="bar" style="bottom:0"></div><div class="K">${C.kicker}</div><div class="T">${title}</div><div class="fl"></div>`}
if(I.type==='B'){R.innerHTML=I.imgs.map((s,k)=>`<div class="bg b${k}" style="background-image:url(${s});opacity:0"></div>`).join('')+`<div class="Y"><span></span><div class="ev" style="font-size:64px;color:#fff;margin-top:6px"></div></div><div class="bar" style="top:0"></div><div class="bar" style="bottom:0"></div><div class="K">${C.kicker}</div><div class="T">${title}</div><div class="fl"></div>`}
if(I.type==='C'){R.innerHTML=`<div class="sp s0" style="left:0;background-image:url(${I.a[0]})"></div><div class="sp s1" style="right:0;background-image:url(${I.a[1]})"></div>
<div class="lab l0" style="left:0;width:50%;text-align:center">${I.lab[0]}</div><div class="lab l1" style="right:0;width:50%;text-align:center">${I.lab[1]}</div>
<div class="Q">${I.q}</div><div class="K">${C.kicker}</div><div class="T">${title}</div><div class="fl"></div>`}
const $=s=>R.querySelector(s);
window.intro3=function(t){
 R.style.display=t<E+0.3?'block':'none';if(t>=E+0.3)return;
 R.style.opacity=t<E?1:1-(t-E)/0.3;
 const T=$('.T'),K=$('.K'),fl=$('.fl');
 if(I.type==='A'){ // 닫힌 문 → 쾅 열리며 빨려 들어감
  const o=ease(cl((t-1.3)/0.9));$('.L').style.transform=`translateX(${-o*102}%) perspective(1200px) rotateY(${o*25}deg)`;$('.R').style.transform=`translateX(${o*102}%) perspective(1200px) rotateY(${-o*25}deg)`;
  const pre=cl(t/1.3);const sh=t>1.2&&t<1.5?Math.sin(t*90)*10:0;$('.L').style.filter=$('.R').style.filter=`brightness(${0.35+0.4*pre})`;
  R.querySelectorAll('.L,.R').forEach(e=>e.style.marginTop=sh+'px');
  const z=1.35-0.35*ease(cl((t-1.3)/2.4));$('.bg').style.transform=`scale(${z})`;
  const bh=140*(1-cl((t-1.4)/0.6));R.querySelectorAll('.bar').forEach(b=>b.style.height=bh+'px');
  const q=cl((t-1.75)/0.45);T.style.opacity=cl(q*3);T.style.transform=`translateY(-50%) scale(${3-2*back(q)})`;T.style.filter=`blur(${(1-q)*12}px)`;
  K.style.top='26%';K.style.opacity=cl((t-2.3)/0.3);K.style.letterSpacing=(40-22*cl((t-2.3)/0.6))+'px';
  fl.style.opacity=t>1.3&&t<1.75?0.8*(1-(t-1.3)/0.45):0;
 }
 if(I.type==='B'){ // 사건이 박자에 맞춰 휙휙 → 제목에서 멈춤
  const cuts=I.cuts;let k=-1;cuts.forEach((c,j)=>{if(t>=c)k=j});
  R.querySelectorAll('.bg').forEach((e,j)=>{e.style.opacity=j===k?1:0;if(j===k){const u=t-cuts[j];e.style.transform=`scale(${1.25-0.12*cl(u/0.45)}) rotate(${j%2?1:-1}deg)`;e.style.filter=j<cuts.length-1?'saturate(1.2) contrast(1.15)':`brightness(${1-0.45*cl((t-cuts[j])/0.4)})`}});
  const y=$('.Y');const yv=k>=0&&k<I.yrs.length?I.yrs[k]:'';y.querySelector('span').textContent=yv;y.querySelector('.ev').textContent=(I.evs&&k>=0&&k<I.evs.length)?I.evs[k]:'';const yu=k>=0?t-cuts[k]:0;y.style.transform=`scale(${1.6-0.6*back(cl(yu/0.25))}) rotate(-6deg)`;y.style.opacity=yv?1:0;
  const last=cuts[cuts.length-1];const q=cl((t-last)/0.4);T.style.opacity=cl(q*3);T.style.transform=`translateY(-50%) scale(${2.2-1.2*back(q)})`;
  K.style.top='25%';K.style.opacity=cl((t-last-0.3)/0.3);
  R.querySelectorAll('.bar').forEach(b=>b.style.height=(t<last?110:110*(1-cl((t-last)/0.5)))+'px');
  fl.style.opacity=cuts.some(c=>t>=c&&t<c+0.12)?0.55*(1-((t-cuts[k])/0.12)):0;
 }
 if(I.type==='C'){ // 질문 → 반으로 나뉜 두 길 → 제목
  const Q=$('.Q');const n=[...I.q].length;const chars=Math.floor(cl(t/0.9)*n);Q.textContent=[...I.q].slice(0,chars).join('');
  Q.style.opacity=t<1.55?1:1-cl((t-1.55)/0.2);Q.style.transform=`scale(${1+0.04*Math.sin(t*8)})`;
  const sp=ease(cl((t-1.5)/0.5));$('.s0').style.transform=`translateX(${-(1-sp)*100}%)`;$('.s1').style.transform=`translateX(${(1-sp)*100}%)`;
  $('.s0').style.filter=`brightness(${0.75})`;
  const l0=cl((t-1.9)/0.25),l1=cl((t-2.25)/0.25);$('.l0').style.opacity=l0;$('.l0').style.transform=`scale(${2-back(l0)})`;$('.l1').style.opacity=l1;$('.l1').style.transform=`scale(${2-back(l1)})`;
  const q=cl((t-2.75)/0.4);T.style.opacity=cl(q*3);T.style.transform=`translateY(-50%) scale(${2.2-1.2*back(q)})`;T.style.textShadow='0 0 40px #000,0 0 80px #000,0 8px 0 #000';
  K.style.top='22%';K.style.opacity=cl((t-3.0)/0.3);
  R.querySelectorAll('.lab').forEach(e=>e.style.filter=q>0?`blur(${q*6}px)`:'none');
  fl.style.opacity=t>2.75&&t<3.0?0.7*(1-(t-2.75)/0.25):0;
 }
};})();
