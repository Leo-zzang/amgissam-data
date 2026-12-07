/* ---------- study: notes / quiz / print / install ---------- */
const SD=__STUDY__;
const IMGBASE=(()=>{try{const m=getComputedStyle(document.querySelector('#amgi-home .slide')).backgroundImage.match(/url\("?(.*?)"?\)/);return m?m[1].replace(/[^\/]*$/,''):'./images/'}catch(e){return './images/'}})();
const HU={'1':'광복 ~ 대한민국 정부 수립','2':'6·25 전쟁 ~ 4·19 혁명','3':'5·16 군사 정변 ~ 유신 체제','4':'5·18 ~ 민주화 이후의 정부들','5':'경제 성장 · 독도 · 남북 관계'};
const HMAP={'01':'1','02':'1','03':'2','04':'2','05':'3','06':'3','07':'4','08':'4','09':'4','10':'5','11':'5','12':'5','13':'5','14':'5'};
function study(c){if(c==='m')return{notes:SD.m.notes,qs:SD.m.qs.map(q=>({q:q[1],o:q[2],a:q[3],e:q[4],u:q[0]})),units:SD.m.notes.map(n=>[n[0],(n[0][0]==='w'?'세계사 ':'한국사 ')+n[0].slice(1)+' '+n[1]]),unitOf:k=>k};
 if(c==='h')return{notes:SD.h.notes,qs:SD.h.qs.map(q=>({q:q[0],o:q[1],a:q[2],e:q[3],u:String(q[4])})),units:Object.entries(HU).map(([k,v])=>[k,k+'단원 '+v]),unitOf:k=>HMAP[k]||''};
 return null}
let mode=LS.get('amgi-mode','note');
function setMode(m){mode=m;LS.set('amgi-mode',m);['note','quiz','song'].forEach(x=>{$('p'+x).hidden=x!==m});$('modes').querySelectorAll('button').forEach(b=>b.classList.toggle('on',b.dataset.m===m))}
$('modes').querySelectorAll('button').forEach(b=>b.onclick=()=>{setMode(b.dataset.m);const t=$('modes').getBoundingClientRect().top+scrollY-70;if(Math.abs(scrollY-t)>200)scrollTo({top:t,behavior:'smooth'})});
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function epOf(key){const c=C[cur];return c&&c.eps.find(e=>e.n===key)}
function renderNotes(){const S=study(cur),p=$('pnote');if(!S){p.innerHTML='';return}
 p.innerHTML=`<div class="ptop"><div><b>핵심 내용정리</b><span>단원을 눌러 펼쳐 보세요 · 노래 듣기 전에 흐름부터!</span></div><button type="button" class="pr" data-pr="note">🖨 인쇄 · PDF 저장</button></div>`+
 S.notes.map(n=>{const ep=epOf(n[0]);const lab=cur==='m'?(n[0][0]==='w'?'세계사 ':'한국사 ')+n[0].slice(1):n[0];
  return `<details class="nt"><summary><span class="nn">${esc(lab)}</span><span class="nh"><b>${esc(n[1])}</b><small>${esc(n[2])}</small></span></summary>
  <div class="nb"><ul>${n[3].map(x=>`<li>${esc(x)}</li>`).join('')}</ul>
  <div class="tips">${n[4].map(x=>`<span>★ ${esc(x)}</span>`).join('')}</div>
  <div class="nact">${ep?`<button type="button" data-play="${n[0]}">▶ 노래로 외우기</button>`:''}<button type="button" data-qu="${S.unitOf(n[0])}">✏️ 이 단원 문제 풀기</button></div></div></details>`}).join('');
 p.querySelectorAll('[data-play]').forEach(b=>b.onclick=()=>open(epOf(b.dataset.play)));
 p.querySelectorAll('[data-qu]').forEach(b=>b.onclick=()=>{setMode('quiz');startQuiz(b.dataset.qu)});
 p.querySelector('[data-pr]').onclick=()=>printDoc('note')}
/* quiz */
let QZ=null;
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function renderQuizHome(){const S=study(cur),p=$('pquiz');if(!S){p.innerHTML='';return}QZ=null;
 const best=LS.get('amgi-best-'+cur,null);
 p.innerHTML=`<div class="ptop"><div><b>실전 문제풀이</b><span>전체 ${S.qs.length}문제 · 한 번에 10문제씩${best!=null?` · 최고 점수 <em>${best}점</em>`:''}</span></div><button type="button" class="pr" data-pr="quiz">🖨 문제지 인쇄 · PDF</button></div>
 <div class="qstart"><label>범위</label><select id="qunit"><option value="">전체 범위 (랜덤)</option>${S.units.map(u=>`<option value="${u[0]}">${esc(u[1])}</option>`).join('')}</select>
 <button type="button" class="go" id="qgo">10문제 풀기 ▶</button></div>`;
 $('qgo').onclick=()=>startQuiz($('qunit').value);p.querySelector('[data-pr]').onclick=()=>printDoc('quiz',$('qunit').value)}
function startQuiz(u,list){const S=study(cur);let pool=list||S.qs.filter(q=>!u||q.u===u);if(!pool.length)pool=S.qs;
 QZ={u,items:shuffle(pool).slice(0,10).map(q=>{const ord=shuffle(q.o.map((_,i)=>i));return{...q,ord}}),i:0,score:0,wrong:[]};
 if(!list&&u){const t=$('modes').getBoundingClientRect().top+scrollY-70;scrollTo({top:t,behavior:'smooth'})}
 showQ()}
function showQ(){const p=$('pquiz'),it=QZ.items[QZ.i],n=QZ.items.length;
 p.innerHTML=`<div class="qcard"><div class="qhd"><span>문제 ${QZ.i+1} / ${n}</span><span class="qbar"><i style="width:${QZ.i/n*100}%"></i></span><button type="button" class="qx">그만하기</button></div>
 <h3>${esc(it.q)}</h3><div class="qopts">${it.ord.map((oi,k)=>`<button type="button" class="opt" data-oi="${oi}"><span>${'①②③④⑤'[k]}</span>${esc(it.o[oi])}</button>`).join('')}</div>
 <div class="exp" id="qx2"></div><button type="button" class="go nx" id="qnext" hidden>${QZ.i+1<n?'다음 문제 ▶':'결과 보기 ▶'}</button></div>`;
 p.querySelector('.qx').onclick=renderQuizHome;
 p.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{if(p.dataset.lock==='1')return;p.dataset.lock='1';const oi=+b.dataset.oi,ok=oi===it.a;
  p.querySelectorAll('.opt').forEach(x=>{if(+x.dataset.oi===it.a)x.classList.add('ok');else if(x===b)x.classList.add('no')});
  if(ok)QZ.score++;else QZ.wrong.push(it);
  const e=$('qx2');e.style.display='block';e.innerHTML=(ok?'<b>정답!</b> ':'<b>아쉬워요.</b> 정답: '+esc(it.o[it.a])+'. ')+esc(it.e);
  const nx=$('qnext');nx.hidden=false;nx.onclick=()=>{p.dataset.lock='0';QZ.i++;QZ.i<n?showQ():showEnd()};nx.scrollIntoView({block:'nearest',behavior:'smooth'})});
 p.dataset.lock='0'}
function showEnd(){const p=$('pquiz'),n=QZ.items.length,sc=Math.round(QZ.score/n*100);
 const best=LS.get('amgi-best-'+cur,0);if(sc>best)LS.set('amgi-best-'+cur,sc);
 const msg=sc===100?'완벽해요! 시험장에서도 이대로!':sc>=80?'아주 좋아요! 틀린 것만 다시 보면 끝!':sc>=50?'절반 넘었어요. 내용정리 한 번 더 보고 다시 도전!':'괜찮아요. 노래 한 곡 듣고 다시 풀어 봐요!';
 p.innerHTML=`<div class="qcard qend"><div class="lab">RESULT</div><div class="big">${sc}<small>점</small></div><p>${n}문제 중 ${QZ.score}개 정답 · ${msg}</p>
 <div class="nact">${QZ.wrong.length?'<button type="button" id="qw">❌ 틀린 문제 다시 풀기</button>':''}<button type="button" id="qn">🔄 새로 10문제</button><button type="button" id="qp">🖨 문제지 인쇄 · PDF</button></div></div>`;
 if(QZ.wrong.length)$('qw').onclick=()=>startQuiz(QZ.u,QZ.wrong.map(({ord,...q})=>q));
 $('qn').onclick=()=>startQuiz(QZ.u);$('qp').onclick=()=>printDoc('quiz',QZ.u);
 setTimeout(()=>showInstall('quiz'),1200)}
/* print / pdf */
function printDoc(kind,u){const S=study(cur);if(!S)return;const c=C[cur];const title=`${sel.g} ${EXAMS.find(x=>x[0]===sel.e)[1]} ${sel.s}`;
 let body='';
 if(kind==='note'){body=S.notes.map(n=>`<section><h2>${esc(cur==='m'?(n[0][0]==='w'?'세계사 ':'한국사 ')+n[0].slice(1):n[0])} · ${esc(n[1])}</h2><p class="fl">${esc(n[2])}</p><ul>${n[3].map(x=>`<li>${esc(x)}</li>`).join('')}</ul><p class="tp">${n[4].map(x=>'★ '+esc(x)).join('<br>')}</p></section>`).join('')}
 else{const qs=S.qs.filter(q=>!u||q.u===u);
  body='<ol class="qs">'+qs.map(q=>`<li><p>${esc(q.q)}</p><div class="op">${q.o.map((o,k)=>`<span>${'①②③④⑤'[k]} ${esc(o)}</span>`).join('')}</div></li>`).join('')+'</ol>'+
  '<section class="ans"><h2>정답과 해설</h2><ol>'+qs.map(q=>`<li><b>${'①②③④⑤'[q.a]}</b> ${esc(q.e)}</li>`).join('')+'</ol></section>'}
 const w=window.open('','_blank');if(!w){alert('팝업이 막혀 있어요. 팝업 허용 후 다시 눌러 주세요.');return}
 w.document.write(`<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>암기쌤 ${esc(title)} ${kind==='note'?'핵심 내용정리':'실전 문제'}</title>
 <style>body{font-family:'Noto Sans KR','Malgun Gothic',sans-serif;color:#111;margin:0;padding:28px 34px;font-size:13.5px;line-height:1.65}
 header{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px double #b08d3c;padding-bottom:10px;margin-bottom:18px}
 header h1{font-size:22px;margin:0}header small{color:#8a6d2a;font-weight:700;letter-spacing:.1em}header .s{font-size:12px;color:#666;text-align:right}
 section{break-inside:avoid;border:1px solid #ddd;border-radius:10px;padding:12px 16px;margin-bottom:12px}h2{font-size:16px;margin:0 0 4px;color:#5a4519}
 .fl{background:#f7f1e3;border-radius:6px;padding:6px 10px;margin:6px 0;font-weight:500}.tp{color:#a0461f;font-weight:700;margin:6px 0 0}ul{margin:4px 0;padding-left:20px}
 ol.qs{padding-left:22px}ol.qs li{break-inside:avoid;margin-bottom:12px}ol.qs p{margin:0 0 4px;font-weight:600}.op{display:grid;grid-template-columns:1fr 1fr;gap:2px 14px}
 .ans{break-before:page}.ans ol{padding-left:22px}.ans li{margin-bottom:4px}
 .bar{position:sticky;top:0;background:#0b0f1c;color:#f1dca8;margin:-28px -34px 18px;padding:12px 16px;display:flex;gap:10px;align-items:center;justify-content:space-between;font-size:13px}
 .bar button{background:linear-gradient(135deg,#f1dca8,#d6b878);border:0;border-radius:20px;padding:9px 16px;font-weight:700;font-size:14px}
 footer{margin-top:20px;text-align:center;color:#888;font-size:11.5px}@media print{.bar{display:none}body{padding:0}}</style></head><body>
 <div class="bar"><span>PDF로 저장하려면 인쇄 화면에서 'PDF로 저장'을 고르세요</span><button onclick="print()">🖨 인쇄 · PDF 저장</button></div>
 <header><div><small>AMGISSAM · 암기쌤</small><h1>${esc(title)} ${kind==='note'?'핵심 내용정리':'실전 문제'}</h1></div><div class="s">이름: ____________<br>노래로 외우는 역사 · amgissam.com</div></header>
 ${body}<footer>암기쌤 · www.amgissam.com · 암기송은 유튜브 '암기쌤'에서</footer></body></html>`);
 w.document.close();setTimeout(()=>{try{w.focus();w.print()}catch(e){}},700);
 setTimeout(()=>showInstall('print'),1500)}
/* install (add to home screen) */
let deferredPrompt=null;
addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferredPrompt=e});
(function(){try{const o=location.origin,ic=IMGBASE;
 const man={name:'암기쌤 - 노래로 외우는 역사',short_name:'암기쌤',start_url:o+'/',scope:o+'/',display:'standalone',background_color:'#0b0f1c',theme_color:'#0b0f1c',lang:'ko',
  icons:[{src:ic+'amgi-icon-192.png',sizes:'192x192',type:'image/png'},{src:ic+'amgi-icon-512.png',sizes:'512x512',type:'image/png',purpose:'any maskable'}]};
 const add=(rel,href,extra)=>{const l=document.createElement('link');l.rel=rel;l.href=href;if(extra)Object.assign(l,extra);document.head.appendChild(l)};
 add('manifest','data:application/manifest+json,'+encodeURIComponent(JSON.stringify(man)));
 add('apple-touch-icon',ic+'amgi-icon-180.png');add('icon',ic+'amgi-icon-192.png',{sizes:'192x192'});
 [['theme-color','#0b0f1c'],['apple-mobile-web-app-capable','yes'],['mobile-web-app-capable','yes'],['apple-mobile-web-app-title','암기쌤'],['apple-mobile-web-app-status-bar-style','black-translucent']].forEach(([n,c])=>{const m=document.createElement('meta');m.name=n;m.content=c;document.head.appendChild(m)})}catch(e){}})();
const standalone=()=>matchMedia('(display-mode: standalone)').matches||navigator.standalone;
function showInstall(why,force){if(standalone())return;if(!force&&LS.get('amgi-inst-no',0)>Date.now())return;
 const s=$('inst');const ios=/iphone|ipad|ipod/i.test(navigator.userAgent);
 $('insth').innerHTML=why==='quiz'?'수고했어요! 다음엔 <b>아이콘 한 번</b>에 바로 풀어요':why==='print'?'문제지 저장 완료! 암기쌤을 <b>홈 화면에 추가</b>할까요?':'암기쌤을 <b>홈 화면에 추가</b>할까요?';
 $('instb').innerHTML=deferredPrompt?'앱처럼 아이콘이 생겨서 다음부터 한 번에 열려요.':ios?'Safari 아래쪽 <b>공유 버튼 <span class="shr">⬆</span></b> → <b>홈 화면에 추가</b>를 눌러 주세요.':'브라우저 오른쪽 위 <b>메뉴(⋮)</b> → <b>홈 화면에 추가</b>(또는 앱 설치)를 눌러 주세요.';
 $('insty').hidden=!deferredPrompt;s.classList.add('on')}
$('insty').onclick=async()=>{if(!deferredPrompt)return;deferredPrompt.prompt();try{await deferredPrompt.userChoice}catch(e){}deferredPrompt=null;$('inst').classList.remove('on')};
$('instn').onclick=()=>{LS.set('amgi-inst-no',Date.now()+3*864e5);$('inst').classList.remove('on')};
document.querySelectorAll('.js-install').forEach(b=>b.onclick=e=>{e.preventDefault();showInstall('',true)});
