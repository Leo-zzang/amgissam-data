/*AMGI-ELCARD 원소 영웅 카드: backup/w1/elcard/build.py가 만든 파일*/(function(){try{
if(window.__elcard)return;
const BASE=(document.currentScript&&document.currentScript.src||'').replace(/elcard\.js.*$/,'');
// n 번호, s 기호, k 이름, src 원본 그림, c 색, p 주기, g 족, t 분류, e 전자 배치, f 특징 3개(이름이 드러나지 않게), x 그림 가로 위치(%)
const EL=[
{n:1,s:'H',k:'수소',src:'Q01_3',c:'#7fd4ff',p:1,g:1,t:'비금속',e:'1',x:50,f:['우주에 가장 많은 원소','산소와 만나면 물이 돼요','가장 가벼운 원소']},
{n:2,s:'He',k:'헬륨',src:'Q02_1',c:'#ffb0c8',p:1,g:18,t:'비활성 기체',e:'2',x:62,f:['태양 빛에서 처음 발견됐어요','두 번째로 가벼운 원소','풍선을 하늘로 띄워요']},
{n:3,s:'Li',k:'리튬',src:'Q03_1',c:'#ff7a7a',p:2,g:1,t:'알칼리 금속',e:'2-1',x:42,f:['불꽃색은 빨간색','가장 가벼운 금속','휴대폰·전기차 배터리의 주인공']},
{n:4,s:'Be',k:'베릴륨',src:'Q04_1',c:'#5fe0b0',p:2,g:2,t:'금속',e:'2-2',x:88,f:['가볍고 단단한 금속','우주 망원경의 거울 재료','에메랄드 속에 들어 있어요']},
{n:5,s:'B',k:'붕소',src:'Q05_4',c:'#ffc2d6',p:2,g:13,t:'준금속',e:'2-3',x:4,f:['식물이 자라는 데 조금 필요해요','금속과 비금속의 중간 성질','열에 강한 비커 유리의 재료']},
{n:6,s:'C',k:'탄소',src:'Q06_2',c:'#d5dbe8',p:2,g:14,t:'비금속',e:'2-4',x:37,f:['생명체를 이루는 기본 원소','결합하는 손이 4개','연필심과 다이아몬드가 모두 나!']},
{n:7,s:'N',k:'질소',src:'Q07_1',c:'#6da8ff',p:2,g:15,t:'비금속',e:'2-5',x:14,f:['단백질과 비료의 재료','과자 봉지를 빵빵하게 채워요','공기의 약 78%']},
{n:8,s:'O',k:'산소',src:'Q08_3',c:'#8cc8ff',p:2,g:16,t:'비금속',e:'2-6',x:75,f:['쇠를 녹슬게 해요','물질이 탈 때 꼭 필요해요','숨 쉴 때 쓰는 기체, 공기의 약 21%']},
{n:9,s:'F',k:'플루오린',src:'Q09_3',c:'#d8f27a',p:2,g:17,t:'할로젠',e:'2-7',x:22,f:['전자를 가장 세게 끌어당겨요','코팅 프라이팬에 쓰여요','치약 속에서 충치를 막아요']},
{n:10,s:'Ne',k:'네온',src:'Q10_1',c:'#ff6a5a',p:2,g:18,t:'비활성 기체',e:'2-8',x:48,f:['가장 바깥 전자 8개로 꽉!','다른 원소와 거의 안 붙어요','전기를 흘리면 붉은빛, 밤거리 간판의 주인공']},
{n:11,s:'Na',k:'나트륨',src:'Q11_2',c:'#ffc93c',p:3,g:1,t:'알칼리 금속',e:'2-8-1',x:50,f:['석유 속에 보관하는 무른 금속','불꽃색은 노란색','염소와 만나면 소금이 돼요']},
{n:12,s:'Mg',k:'마그네슘',src:'Q12_2',c:'#f1f4ff',p:3,g:2,t:'알칼리 토금속',e:'2-8-2',x:55,f:['가볍고 튼튼한 금속','엽록소의 한가운데 있어요','탈 때 눈부신 흰빛이 나요']},
{n:13,s:'Al',k:'알루미늄',src:'Q13_1',c:'#c3cfdd',p:3,g:13,t:'금속',e:'2-8-3',x:88,f:['땅속(지각)에 가장 많은 금속','비행기 몸체와 창틀에 쓰여요','음료수 캔과 은박지의 재료']},
{n:14,s:'Si',k:'규소',src:'Q14_3',c:'#7f9bff',p:3,g:14,t:'준금속',e:'2-8-4',x:37,f:['땅속(지각)에 두 번째로 많은 원소','모래와 유리 속에 있어요','반도체 칩의 재료']},
{n:15,s:'P',k:'인',src:'Q15_4',c:'#ff8f7d',p:3,g:15,t:'비금속',e:'2-8-5',x:70,f:['비료가 되어 식물을 키워요','뼈와 DNA 속에 있어요','성냥갑 옆면에 발라져 있어요']},
{n:16,s:'S',k:'황',src:'Q16_2',c:'#ffd83d',p:3,g:16,t:'비금속',e:'2-8-6',x:72,f:['고무를 단단하게 해요','화산 근처의 노란 결정','온천 달걀 냄새의 원인']},
{n:17,s:'Cl',k:'염소',src:'Q17_1',c:'#c4ee7c',p:3,g:17,t:'할로젠',e:'2-8-7',x:40,f:['황록색 독한 기체','나트륨과 만나면 소금이 돼요','수돗물과 수영장을 소독해요']},
{n:18,s:'Ar',k:'아르곤',src:'Q18_2',c:'#cda6ff',p:3,g:18,t:'비활성 기체',e:'2-8-8',x:75,f:['공기의 약 1%','용접할 때 공기를 막아 줘요','전구 속에서 필라멘트를 지켜요']},
{n:19,s:'K',k:'칼륨',src:'Q19_1',c:'#b58bff',p:4,g:1,t:'알칼리 금속',e:'2-8-8-1',x:72,f:['물과 만나면 격렬히 반응','불꽃색은 보라색','바나나에 많이 들어 있어요']},
{n:20,s:'Ca',k:'칼슘',src:'Q20_4',c:'#ffb27a',p:4,g:2,t:'알칼리 토금속',e:'2-8-8-2',x:88,f:['불꽃색은 주황빛 빨강','조개껍데기와 석회암 속에 있어요','우유에 많고 뼈와 이를 만들어요']}];

const CSS=`
*{box-sizing:border-box;min-width:0}
:host{all:initial;position:fixed;inset:0;z-index:2147483000}:host([hidden]){display:none!important}
.root{position:absolute;inset:0;overflow-y:auto;overscroll-behavior:contain;color-scheme:dark;background:#0d1430;color:#fff;font:700 16px/1.5 'Nanum Gothic',sans-serif;overflow-x:clip;word-break:keep-all}
h1,h2,.big{font-family:'Black Han Sans',sans-serif;font-weight:400;line-height:1.05;margin:0}
button{font:inherit;color:inherit;border:0;background:none;cursor:pointer;touch-action:manipulation}
button:focus-visible{outline:3px solid #ffd24a;outline-offset:2px}
main{max-width:1180px;margin:auto;padding:18px 16px 40px}
header{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;justify-content:space-between;margin-bottom:18px}
h1{font-size:34px}
.tabs{display:flex;background:#1b2550;border-radius:14px;padding:4px}
.tabs button{min-height:44px;padding:0 20px;border-radius:11px}
.tabs [aria-pressed=true]{background:#ffd24a;color:#0d1430}
.wrap{display:grid;grid-template-columns:minmax(0,370px) minmax(0,1fr);gap:28px;align-items:start}
.stage{perspective:1400px;width:100%;max-width:370px;margin:auto}
.flip{display:block;position:relative;width:100%;aspect-ratio:370/520;padding:0;transform-style:preserve-3d;transition:transform .5s}
.flip.on{transform:rotateY(180deg)}
.face{position:absolute;inset:0;border-radius:24px;overflow:hidden;border:5px solid var(--k);background:#111a3a;box-shadow:0 0 24px color-mix(in srgb,var(--k) 60%,transparent);backface-visibility:hidden;-webkit-backface-visibility:hidden;text-align:left}
.face img{display:block;width:100%;height:100%;object-fit:cover}
.front img{height:65%}.secret img{height:100%}
.back{transform:rotateY(180deg)}
.back img{height:43%;object-position:50% 25%}
.num{position:absolute;left:16px;top:10px;font-size:38px;text-shadow:0 2px 8px #000}
.sym{position:absolute;left:0;right:0;top:65%;bottom:36px;border-top:4px solid var(--k);display:grid;place-items:center;padding-top:14px;font-size:100px;color:var(--k)}
.tip{position:absolute;left:0;right:0;bottom:0;padding:7px;text-align:center;font-size:14px;background:#0d1430d9}
.info{padding:12px 18px;border-top:4px solid var(--k)}
.info .big{font-size:38px}.info .big small{color:var(--k);font-size:30px;margin-left:8px}
.meta{color:var(--k);font-size:15px;margin:4px 0 8px}
.info p{margin:0 0 6px;padding-left:24px;position:relative;line-height:1.35}
.info p:before,.hint:before{content:'★';color:#ffd24a;position:absolute;left:0}
.nav{display:flex;gap:10px;justify-content:center;margin-top:16px}
.btn{min-height:48px;padding:0 20px;border-radius:14px;background:#24306a}
.btn.go{background:#ffd24a;color:#0d1430}
.pt{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:7px}
.pt button{position:relative;aspect-ratio:3/4;border-radius:10px;overflow:hidden;padding:0;border:2px solid var(--k);background:#111a3a}
.pt img{width:100%;height:100%;object-fit:cover;display:block}
.pt b{position:absolute;left:0;right:0;bottom:0;padding:14px 0 3px;text-align:center;font-size:15px;line-height:1.15;background:linear-gradient(transparent,#0d1430 55%)}
.pt i{position:absolute;left:5px;top:2px;font-style:normal;font-size:14px;text-shadow:0 1px 4px #000,0 0 3px #000}
.pt [aria-current=true]{box-shadow:0 0 0 3px #ffd24a}
.note{color:#c4cdf0;margin:0 0 12px}
.hint{position:relative;padding-left:28px;font-size:20px;line-height:1.4;margin:0 0 10px}
.opts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:18px 0}
.opts button{min-height:64px;border-radius:16px;background:#24306a;font-size:21px;border:3px solid transparent}
.opts .ok{background:#0f7a4a;border-color:#5fe0a0}.opts .no{background:#a51d2d;border-color:#ff7a86}
.msg{min-height:30px;font-size:19px;margin:0 0 12px}
.score{display:flex;justify-content:space-between;gap:12px;color:#c4cdf0;margin-bottom:14px}.score b{color:#ffd24a}
.miss{display:grid;grid-template-columns:repeat(auto-fill,minmax(84px,1fr));gap:10px;margin:16px 0}
[hidden]{display:none!important}
@media(max-width:820px){main{padding-top:12px}h1{font-size:28px}.tabs button{padding:0 14px}.wrap{grid-template-columns:minmax(0,1fr);gap:20px}.stage{max-width:320px}.pt{grid-template-columns:repeat(4,minmax(0,1fr))}.pt button{grid-area:auto!important}
.quiz .stage{max-width:210px}.quiz .flip{aspect-ratio:1/1.05}.quiz .front img{height:100%}.hint{font-size:18px;margin-bottom:6px}.opts{margin:12px 0;gap:10px}.opts button{min-height:56px;font-size:19px}}
@media(prefers-reduced-motion:reduce){.flip{transition:none}}

#x{background:#24306a;margin-left:4px}`;
const HTML=`<main>
<header><h1>원소 영웅 카드</h1><div class="tabs"><button id="tL" aria-pressed="true">외우기</button><button id="tQ" aria-pressed="false">맞히기</button><button id="x">닫기</button></div></header>
<div class="wrap" id="wrap"><div><div class="stage"><button class="flip" id="card"></button></div>
<div class="nav" id="nav"><button class="btn" id="prev">이전</button><button class="btn go" id="turn">뒤집기</button><button class="btn" id="next">다음</button></div></div>
<section id="side" aria-live="polite"></section></div></main>`;
let host=null,R=null,old='';
function close(){host.hidden=true;document.documentElement.style.overflow=old}
function open(){
 if(host){host.hidden=false}else{
 if(!document.getElementById('elcardFont')){const l=document.createElement('link');l.id='elcardFont';l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Nanum+Gothic:wght@700;800&display=swap';document.head.appendChild(l)}
 host=document.createElement('div');host.id='elcard';R=host.attachShadow({mode:'open'});
 R.innerHTML='<style>'+CSS+'</style><div class="root">'+HTML+'</div>';
 document.body.appendChild(host);host.style.setProperty('display','block','important');
 run();R.getElementById('x').onclick=close}
 old=document.documentElement.style.overflow;document.documentElement.style.overflow='hidden'}
function run(){
const $=i=>R.getElementById(i),card=$('card'),side=$('side');
let mode='L',cur=0,q=null;
const shuf=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const back=e=>`<img src="${BASE}img/${e.n}.jpg" alt=""><span class="num big">${e.n}</span><div class="info"><div class="big">${e.k}<small>${e.s}</small></div><div class="meta">${e.p}주기 ${e.g}족, ${e.t}<br>전자 배치 ${e.e}</div>${e.f.map(x=>`<p>${x}</p>`).join('')}</div>`;
function draw(e,secret,still){card.style.setProperty('--k',secret?'#8fa0e8':e.c);card.classList.remove('on');
 card.innerHTML=`<div class="face ${secret||still?'secret':'front'}"><img src="${BASE}img/${e.n}.jpg" alt="${secret?'영웅 그림':e.k+' 영웅'}">${still?`<span class="num big">${e.n} ${e.s}</span>`:secret?'':`<span class="num big">${e.n}</span><span class="sym big">${e.s}</span><span class="tip">누르면 뒤집혀요</span>`}</div>${secret||still?'':`<div class="face back">${back(e)}</div>`}`;
 card.disabled=!!(secret||still)}
const flip=()=>card.classList.toggle('on');
const thumb=(e,pos)=>`<button data-i="${e.n-1}" style="--k:${e.c};${pos}" aria-label="${e.n}번 ${e.k}"><img src="${BASE}img/${e.n}.jpg" alt="" loading="lazy"><i>${e.n}</i><b>${e.s}<br>${e.k}</b></button>`;
const col=g=>g<3?g:g-10;
function learn(){mode='L';tabs();side.innerHTML=`<p class="note">카드를 고르고, 이름과 특징을 떠올린 다음 뒤집어 확인하세요.</p><div class="pt">${EL.map(e=>thumb(e,`grid-area:${e.p}/${col(e.g)}`)).join('')}</div>`;show(cur)}
function show(i){cur=(i+20)%20;draw(EL[cur]);side.querySelectorAll('[data-i]').forEach(b=>b.setAttribute('aria-current',+b.dataset.i===cur))}
function tabs(){const Q=mode==='Q';$('tL').setAttribute('aria-pressed',!Q);$('tQ').setAttribute('aria-pressed',Q);$('nav').hidden=Q;$('wrap').classList.toggle('quiz',Q)}
function quiz(){mode='Q';tabs();q={list:shuf(EL.map((_,i)=>i)).slice(0,10),at:0,stars:0,miss:[]};ask()}
function ask(){const i=q.list[q.at];q.hint=1;q.done=false;q.pick=null;q.opts=shuf([i,...shuf(EL.map((_,j)=>j).filter(j=>j!==i)).slice(0,3)]);paint()}
function paint(){const i=q.list[q.at],e=EL[i];draw(e,!q.done,q.done);
 side.innerHTML=`<div class="score"><span>${q.at+1} / ${q.list.length} 문제</span><b>★ ${q.stars}</b></div><h2 style="font-size:28px;margin-bottom:14px">나는 어떤 원소일까요?</h2>
 ${e.f.slice(0,q.done?3:q.hint).map(x=>`<p class="hint">${x}</p>`).join('')}
 ${q.done||q.hint>2?'':`<button class="btn" id="more">힌트 더 보기</button>`}
 <div class="opts">${q.opts.map(j=>`<button data-o="${j}" ${q.done?'disabled':''} class="${q.done?(j===i?'ok':j===q.pick?'no':''):''}">${EL[j].k}</button>`).join('')}</div>
 ${q.done?`<p class="msg">${q.pick===i?`정답! 별 ${4-q.hint}개를 얻었어요.`:`아쉬워요. 정답은 ${e.n}번 ${e.k}(${e.s})예요.`} ${e.p}주기 ${e.g}족, ${e.t}.</p><button class="btn go" id="nx">${q.at+1<q.list.length?'다음 문제':'결과 보기'}</button>`:`<p class="note">힌트를 적게 볼수록 별을 많이 받아요.</p>`}`}
function result(){$('wrap').classList.remove('quiz');const m=q.miss;draw(EL[m[0]??9]);
 side.innerHTML=`<h2 style="font-size:32px">10문제 중 ${10-m.length}개 맞혔어요</h2><p class="big" style="font-size:44px;color:#ffd24a;margin:14px 0">★ ${q.stars} / 30</p>
 ${m.length?`<p class="note">틀린 원소를 눌러 다시 확인하세요.</p><div class="miss pt">${m.map(i=>thumb(EL[i],'')).join('')}</div>`:'<p class="note">모두 맞혔어요. 대단해요!</p>'}<button class="btn go" id="again">다시 도전</button>`}
card.onclick=flip;$('turn').onclick=flip;$('prev').onclick=()=>show(cur-1);$('next').onclick=()=>show(cur+1);$('tL').onclick=learn;$('tQ').onclick=quiz;
side.onclick=ev=>{const b=ev.target.closest('button');if(!b)return;
 if(b.dataset.i){if(mode==='L')show(+b.dataset.i);else draw(EL[+b.dataset.i]);if(innerWidth<821)card.scrollIntoView({block:'center',behavior:'smooth'})}
 else if(b.id==='more'){q.hint++;paint()}
 else if(b.dataset.o){q.pick=+b.dataset.o;q.done=true;if(q.pick===q.list[q.at])q.stars+=4-q.hint;else q.miss.push(q.list[q.at]);paint()}
 else if(b.id==='nx'){q.at++;q.at<q.list.length?ask():result()}
 else if(b.id==='again')quiz()};
window.addEventListener('keydown',e=>{if(host.hidden)return;if(e.key==='Escape')return close();if(mode!=='L')return;if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});
learn();
}
/* 메뉴 버튼줄(#modes) 바로 아래에 버튼 넣기: 고1 통합과학 N1, 중2 과학 SC1·SC2 (어느 메뉴에서나 보임, 문제 푸는 중에는 숨김) */
const KEYS=['N1','SC1','SC2'];
function put(){const p=document.getElementById('modes');if(!p)return;let k=null;try{k=window.__amgi.cur()}catch(e){}
 const b=document.getElementById('elcardBtn'),on=KEYS.indexOf(k)>=0&&p.offsetParent!==null;
 if(!on){if(b)b.remove();return}
 if(b&&b.previousElementSibling===p)return;if(b)b.remove();
 const n=document.createElement('button');n.id='elcardBtn';n.type='button';
 n.style.cssText='display:flex;align-items:center;gap:14px;width:100%;margin:12px 0 16px;padding:10px 14px;border:2px solid #ffd24a;border-radius:16px;background:#111a3a;color:#fff;text-align:left;cursor:pointer;font:inherit;overflow:hidden';
 n.innerHTML=[2,8,10,19].map(i=>'<img alt="" src="'+BASE+'img/'+i+'.jpg" style="width:44px;height:58px;object-fit:cover;border-radius:8px;flex:none;margin:0 -8px 0 0">').join('')+'<span style="padding-left:8px;line-height:1.4"><b style="display:block;font-size:18px;color:#ffd24a">원소 영웅 카드</b><span style="font-size:14px;color:#e4e9ff">원소 1~20번을 카드로 외우고 맞혀 보세요</span></span>';
 n.onclick=open;p.after(n)}
function init(){put();const p=document.getElementById('modes');if(p)new MutationObserver(put).observe(p,{attributes:true,childList:true});
 document.addEventListener('click',()=>{setTimeout(put,60);setTimeout(put,600)},true)}
window.__elcard={open:open,close:close};
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',init):init();
}catch(e){console.log('amgi ELCARD',e)}})();
