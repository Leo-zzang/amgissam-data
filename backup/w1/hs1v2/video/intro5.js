// 시작 화면: 과목 + 제목만 크게 (유튜브 썸네일 글씨). C.intro5={style:1|2|3, subj:'고1 한국사1'}
(function(){
const C=window.CFG;if(C.intro5===0||C.intro3||C.intro4)return;
// 기본값(2026-12-22 형님 확정): 1번 양식, 과목 = kicker의 '·' 앞부분, 첫 가사 직전까지(최소 2.5초, 최대 4초)
// 2026-12-23 형님 확정 '앞으로 2번째(6-나)': style 4 = 과목·제목 모두 East Sea Dokdo, 과목 금빛 입체 + 빨간 붓칠, 제목 진한 검정 입체 + 흰 빛, 글자만 기울임꼴, 숫자 살짝 띄움
const I=C.intro5||{style:4,subj:(C.kicker||'').split('·')[0].trim()};
const fl=(C.lines&&C.lines.length)?C.lines[0].t0:3.8;const E=C.intro5&&C.intro5.end?C.intro5.end:Math.min(4,Math.max(2.5,fl-0.1));
const oi=document.getElementById('intro');if(oi)oi.style.display='none';
const st=document.createElement('style');st.textContent=`
@font-face{font-family:BHS;src:url(fonts/BlackHanSans.ttf)}@font-face{font-family:DH;src:url(fonts/DoHyeon.ttf)}@font-face{font-family:GA;src:url(fonts/GothicA1Black.ttf)}
#i5{position:absolute;inset:0;z-index:4;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
#i5 .dim{position:absolute;inset:0}
#i5 .s,#i5 .t{position:relative;z-index:2}
#i5.v1 .dim{background:rgba(0,0,0,.45)}
#i5.v1 .s{font-family:BHS;font-size:116px;color:#fff;background:#E0201B;padding:4px 54px 14px;border-radius:24px;margin-bottom:30px;box-shadow:0 8px 0 #7a0c09}
#i5.v1 .t{font-family:BHS;font-size:190px;line-height:1.08;color:#fff;-webkit-text-stroke:16px #000;paint-order:stroke fill;text-shadow:0 12px 0 #000}
#i5.v1 .t span:last-child{color:#FFE14D}
#i5.v2 .dim{background:linear-gradient(rgba(0,0,0,.25),rgba(0,0,0,.6))}
#i5.v2 .s{font-family:DH;font-size:92px;color:#fff;-webkit-text-stroke:10px #000;paint-order:stroke fill;margin-bottom:8px;letter-spacing:4px}
#i5.v2 .t{font-family:DH;font-size:210px;line-height:1.0;color:#FFD400;-webkit-text-stroke:14px #000;paint-order:stroke fill;text-shadow:10px 12px 0 #000,0 0 40px rgba(0,0,0,.6)}
#i5.v3 .dim{background:rgba(0,0,0,.25)}
#i5.v3 .s{font-family:GA;font-size:70px;color:#fff;background:#111;padding:8px 36px 12px;margin-bottom:22px;transform:rotate(-2deg)}
#i5.v3 .t{font-family:GA;font-size:150px;line-height:1.12}
#i5.v3 .t span{display:inline-block;background:#FFE600;color:#111;padding:4px 34px 14px;margin:8px 0;transform:rotate(-2deg);box-shadow:12px 12px 0 rgba(0,0,0,.55)}
#i5.v3 .t span:last-child{background:#fff}
#i5.ba .t{-webkit-text-stroke:0!important;text-shadow:0 6px 16px rgba(0,0,0,.95),0 0 46px rgba(0,0,0,.85),0 0 90px rgba(0,0,0,.6)!important}
#i5.bb .t{-webkit-text-stroke:6px #111!important;text-shadow:0 5px 0 rgba(0,0,0,.55),0 10px 24px rgba(0,0,0,.5)!important}
#i5.bc .t{-webkit-text-stroke:0!important;text-shadow:0 4px 10px rgba(0,0,0,.6)!important;background:rgba(0,0,0,.62);padding:18px 0 28px;width:100%;box-shadow:0 0 0 0 transparent}
#i5.bc .dim{background:rgba(0,0,0,.25)!important}
#i5.b1 .s,#i5.b2 .s,#i5.b3 .s{background:none!important;box-shadow:none!important;padding:0!important;-webkit-text-stroke:0!important;text-shadow:0 5px 14px rgba(0,0,0,.95),0 0 40px rgba(0,0,0,.8)!important;margin-bottom:6px!important}
#i5.b1 .t,#i5.b2 .t,#i5.b3 .t{-webkit-text-stroke:0!important;text-shadow:0 6px 16px rgba(0,0,0,.95),0 0 46px rgba(0,0,0,.85),0 0 90px rgba(0,0,0,.6)!important}
#i5.b1 .s{color:#FFE14D!important;font-size:130px!important}#i5.b1 .t span{color:#fff!important}
#i5.b2 .s{color:#fff!important;font-size:130px!important}#i5.b2 .t span{color:#FFE14D!important}
#i5.b3 .s{color:#fff!important;font-size:150px!important;opacity:.92}#i5.b3 .t{font-size:150px!important}#i5.b3 .t span{color:#fff!important}
#i5 .t span{display:block}#i5.v3 .t span{display:inline-block}

@font-face{font-family:VS;src:url(fonts/vs.woff2)}
#i5.v4 .t em{font-style:normal;font-family:VS;font-size:.74em;color:#C4141A;-webkit-text-stroke:.016em #C4141A;margin:0 -.04em 0 .02em;text-shadow:1px 1px 0 #7d0610,3px 3px 0 #6a040d,4px 5px 4px rgba(0,0,0,.45),0 0 10px #fff,0 0 18px #fff,0 0 30px #fff,0 0 50px #fff,0 0 80px rgba(255,255,255,.9)}/* 제목 속 VS는 빨간 붓글씨(12-30 형님) */
@font-face{font-family:ESD;src:url(fonts/esd.woff)}
#i5.v4 .dim{background:none}
#i5.v4 .s{display:inline-block;padding:62px 230px 74px 110px;background:url(fonts/brush.png) center/100% 100% no-repeat;margin-bottom:10px}
#i5.v4 .s i{display:inline-block;font-style:normal;font-family:ESD;font-size:150px;line-height:.95;transform:skewX(-12deg);background:linear-gradient(180deg,#FFF6DC 0%,#F3D9A0 55%,#D9AE62 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(1px 1px 0 #6b3a12) drop-shadow(2px 2px 0 #5a300e) drop-shadow(3px 3px 0 #4a270b) drop-shadow(4px 5px 4px rgba(0,0,0,.7))}
#i5.v4 .t{margin-top:-10px}
#i5.sub .s{padding:34px 150px 42px 80px;margin-bottom:0}#i5.sub .s i{font-size:112px}#i5.sub .s2{margin-top:-4px}#i5.sub .t{margin-top:0}/* 과목 아래 '노래로 외우는'(12-29 형님) */
#i5.side{align-items:flex-start;padding-left:56px;box-sizing:border-box}#i5.side .t{text-align:left;padding-left:30px}#i5.side .t span{font-size:270px}/* 말·인물을 안 가리게 왼쪽에(12-27 형님) */
#i5.low{justify-content:flex-start;padding-top:16px}#i5.low .t{position:absolute;left:0;right:0;bottom:22px;padding:0;text-align:center}#i5.low .t span{display:table;margin:0 auto}/* 얼굴을 가리면 제목을 아래 가운데로 */
#i5.v4 .t span{font-family:ESD;font-size:300px;line-height:1.0;color:#000;white-space:nowrap;transform:skewX(-12deg);text-shadow:2px 2px 0 #3a3a3a,4px 4px 0 #2e2e2e,6px 6px 0 #222,8px 9px 6px rgba(0,0,0,.6),0 0 14px #fff,0 0 28px #fff,0 0 50px rgba(255,255,255,.95),0 0 80px rgba(255,255,255,.75)}
`;document.head.appendChild(st);
const R=document.createElement('div');R.id='i5';R.className='v'+I.style+(I.border?' b'+I.border:'')+(I.side?' side':'')+(I.sub?' sub':'')+(I.low?' low':'');if(I.up)R.style.transform='translate(0,-'+I.up+'px) scale(.94)',R.style.transformOrigin='0 0';
R.innerHTML=`<div class="dim"></div><div class="s">${I.style==4?'<i>'+I.subj.replace(/(\D)(\d+)$/,'$1<span style="margin-left:.14em">$2</span>')+'</i>':I.subj}</div>${I.sub?`<div class="s s2"><i>${I.sub}</i></div>`:''}<div class="t">${(I.title||C.title).split('<br>').map(x=>`<span>${x.replace('VS','<em>VS</em>')}</span>`).join(I.style==3?'<br>':'')}</div>`;
document.body.appendChild(R);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));const back=x=>{const c1=1.70158*1.5,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const s=R.querySelector('.s'),s2=R.querySelector('.s2'),t=R.querySelector('.t');
window.intro5=function(x){if(I.style==4)t.querySelectorAll('span').forEach(sp=>{const w=sp.scrollWidth;if(w>1780)sp.style.fontSize=(parseFloat(getComputedStyle(sp).fontSize)*1780/w)+'px'});R.style.display=x<E+0.3?'flex':'none';if(x>=E+0.3)return;R.style.opacity=x<E?1:1-(x-E)/0.3;
 const q=cl((x-0.05)/0.35);t.style.transform=`scale(${1.5-0.5*back(q)})`;t.style.opacity=cl(q*3);
 const k=cl((x-0.35)/0.3);s.style.opacity=cl(k*3);s.style.transform=`translateY(${-60*(1-back(k))}px)`+(I.style==3?' rotate(-2deg)':'');if(s2){s2.style.opacity=s.style.opacity;s2.style.transform=s.style.transform}
 const p=x>0.6?1+0.015*Math.sin((x-0.6)*5):1;if(q>=1)t.style.transform=`scale(${p})`;};
})();
