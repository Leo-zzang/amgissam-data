/*AMGI-PLUS*/(function(){try{
const FORM='https://docs.google.com/forms/d/e/1FAIpQLSdnbqsCJgzOiOu0YrAVUYrljN7yRA93_HbTlmkcYvjHV5PZiw/viewform';
const PM={o2:'tqd_o2.js?v=1',c1:'tqd_c1.js?v=1',c2:'tqd_c2.js?v=1',K:'tqd_K2.js?v=1',S:'tqd_S2.js?v=1',M:'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@24bb99057881126355ba5ad978018fcd45c34e49/tqd_M2.js',W:'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@763be592a30fe2bf8de75886aa21514bc476f73f/tqd_W.js',H:'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@763be592a30fe2bf8de75886aa21514bc476f73f/tqd_H.js',T:'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@763be592a30fe2bf8de75886aa21514bc476f73f/tqd_T.js',o1:'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@763be592a30fe2bf8de75886aa21514bc476f73f/tqd_o1.js',j:'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@763be592a30fe2bf8de75886aa21514bc476f73f/tqd_j.js',n:'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@c96e7cb1d63a944918fcd17765c64d77b3995b10/tqd_n.js'};
const L2={get:function(k,d){try{const v=localStorage.getItem(k);return v===null?d:JSON.parse(v)}catch(e){return d}},set:function(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const A=()=>window.__amgi||{};const gc=()=>{try{return A().cur?A().cur():null}catch(e){return null}};const sm=m=>{try{A().setMode(m)}catch(e){}};
const st=document.createElement('style');st.textContent=`
#amfb{display:block!important;position:fixed;left:14px;bottom:16px;z-index:9998;background:#c9a227;color:#10203a;border:none;border-radius:999px;padding:9px 14px;font-weight:800;font-size:13.5px;box-shadow:0 4px 14px rgba(0,0,0,.35);cursor:pointer;text-decoration:none}
#amdd{display:inline-flex;align-items:center;gap:6px;margin-left:10px;vertical-align:middle;font-size:14px;font-weight:800;background:rgba(201,162,39,.18);border:1px solid #c9a227;color:#f3d77a;border-radius:999px;padding:3px 11px;cursor:pointer}
#amdd input{font-size:13px;padding:2px 4px;border-radius:6px;border:1px solid #c9a227}
#amhb{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}
#amhb button{flex:1 1 auto;border:1px solid #c9a227;background:rgba(16,32,58,.55);color:#f6e7b0;border-radius:12px;padding:9px 12px;font-weight:800;font-size:14px;cursor:pointer}
#amhb button.w{border-color:#e07a6f;color:#ffd5cf}
#amd10{position:fixed;inset:0;z-index:9999;background:rgba(0,0,0,.6);display:flex;justify-content:center;align-items:flex-start;overflow-y:auto;padding:24px 10px}
#amd10 .bx0{background:#fff;color:#111;max-width:720px;width:100%;border-radius:12px;padding:16px 14px 24px;font-family:'Nanum Myeongjo','바탕',serif;line-height:1.7;font-size:16px}
#amd10 *{color:#111}
#amd10 .hd{display:flex;justify-content:space-between;align-items:center;border-bottom:3px double #111;padding-bottom:8px;margin-bottom:8px}
#amd10 .hd b{font-size:19px}#amd10 .x{border:1px solid #999;background:#fff;border-radius:999px;padding:3px 12px;cursor:pointer;font-weight:700}
#amd10 .qc{border-top:1px solid #bbb;padding:14px 2px}#amd10 .qt{font-weight:700}
#amd10 .op{display:grid;gap:6px;margin-top:8px}
#amd10 .op button{text-align:left;background:#fff;border:1px solid #bbb;border-radius:8px;padding:8px 10px;font-size:15px;font-weight:700;cursor:pointer;line-height:1.5}
#amd10 .op button.ok{border-color:#1b7a3a;background:#eef8f0}#amd10 .op button.no{border-color:#c0392b;background:#fdeeee}
#amd10 .ex{display:none;margin-top:8px;border-left:4px solid #c9a227;background:#fffbf0;padding:8px 10px;font-size:14.5px;white-space:pre-wrap}#amd10 .ex.show{display:block}
#amd10 .bx,#amd10 .bogi{border:1px solid #333;padding:8px 10px;margin:8px 0;font-size:14.5px}
#amd10 table.tb{border-collapse:collapse;margin:8px 0;font-size:13.5px;width:100%}#amd10 table.tb th,#amd10 table.tb td{border:1px solid #444;padding:4px 5px;text-align:center}
#amd10 svg{max-width:100%;height:auto}
#amd10 .sc{margin-top:12px;padding:10px;border:2px solid #2d4a78;border-radius:10px;text-align:center;font-weight:800}
html body#tt-body-index>#amfb#amfb{display:block!important}html body#tt-body-index>#amd10#amd10{display:flex!important}
@media print{#amfb,#amhb,#amdd{display:none!important}}
`;document.head.appendChild(st);
/* 1. feedback button */
const fb=document.createElement('a');fb.id='amfb';fb.href=FORM;fb.target='_blank';fb.rel='noopener';fb.textContent='💬 의견 보내기';
fb.onclick=function(){try{gtag('event','feedback_open')}catch(e){}};document.body.appendChild(fb);
/* 2. D-day */
function dd(){const h=document.getElementById('nowt');if(!h)return;let c=document.getElementById('amdd');const key='amgi-dday-'+h.textContent.trim();
 if(!c){c=document.createElement('span');c.id='amdd';h.after(c)}
 if(c.dataset.k===key&&c.dataset.ed!=='1')return;c.dataset.k=key;c.dataset.ed='';
 const d=L2.get(key,'');
 if(d){const t=new Date(d+'T00:00:00'),n=new Date();n.setHours(0,0,0,0);const df=Math.round((t-n)/864e5);c.textContent=df>0?'📅 시험 D-'+df:(df===0?'📅 오늘 시험! 화이팅':'📅 시험 끝! 수고했어요');c.title='눌러서 날짜 바꾸기'}
 else c.textContent='📅 내 시험 날짜 입력';
 c.onclick=function(ev){if(ev.target.tagName==='INPUT')return;c.dataset.ed='1';c.innerHTML='';const i=document.createElement('input');i.type='date';i.value=d||'';c.appendChild(i);i.focus();
  i.onchange=function(){L2.set(key,i.value);c.dataset.ed='';c.dataset.k='';dd();try{gtag('event','dday_set')}catch(e){}};
  i.onblur=function(){setTimeout(function(){if(c.dataset.ed==='1'){c.dataset.ed='';c.dataset.k='';dd()}},300)}}}
/* 3. helper bar: review + daily 10 */
function bar(){const md=document.getElementById('modes');if(!md)return;const k=gc();let b=document.getElementById('amhb');
 if(!k){if(b)b.hidden=true;return}
 if(!b){b=document.createElement('div');b.id='amhb';md.before(b)}
 b.hidden=false;const W=PM[k]?L2.get('tq3-w-'+k,{}):{};const n=Object.keys(W).length;const sig=k+'|'+n;if(b.dataset.s===sig)return;b.dataset.s=sig;
 b.innerHTML='<button type="button" data-a="d10">🎯 오늘의 10문제<\/button>'+(n?'<button type="button" class="w" data-a="rv">📕 복습할 문제 '+n+'개 · 다시 풀기<\/button>':'');
 b.querySelector('[data-a="d10"]').onclick=function(){d10(k)};
 const r=b.querySelector('[data-a="rv"]');if(r)r.onclick=function(){sm('tb');let t=0;const iv=setInterval(function(){const w=document.getElementById('t3wv');if(w||++t>20){clearInterval(iv);if(w&&/오답만/.test(w.textContent))w.click();const p=document.getElementById('ptq');if(p)scrollTo({top:p.getBoundingClientRect().top+scrollY-90,behavior:'smooth'})}},250)}}
function loadT(k,cb){if(window.TQD&&TQD[k])return cb();const s=document.createElement('script');let base='';try{base=A().img()}catch(e){}s.src=(/^https?:/.test(PM[k])?'':base)+PM[k];s.onload=cb;s.onerror=function(){cb()};document.head.appendChild(s)}
function seedRand(str){let h=2166136261;for(let i=0;i<str.length;i++){h^=str.charCodeAt(i);h=Math.imul(h,16777619)}return function(){h^=h<<13;h^=h>>>17;h^=h<<5;return((h>>>0)%100000)/100000}}
function today(){const n=new Date();return n.getFullYear()+'-'+(n.getMonth()+1)+'-'+n.getDate()}
function d10(k){const go=function(){let pool=[];let isT=false;
  if(PM[k]&&window.TQD&&TQD[k]){isT=true;pool=TQD[k].D.filter(q=>q.o&&q.o.length).map(q=>({id:q.id,q:q.q,box:(q.box||'')+(q.extra||''),o:q.o,a:q.a,ex:q.ex}))}
  else if(window.SDX&&SDX[k]&&SDX[k].qs){pool=SDX[k].qs.map((x,i)=>({id:'s'+i,q:x[1],box:'',o:x[2],a:x[3]+1,ex:x[4]||''}))}
  if(!pool.length){alertBox('이 과목은 아직 문제가 준비 중이에요.');return}
  const R=seedRand(today()+'|'+k);const a=pool.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(R()*(i+1));const t=a[i];a[i]=a[j];a[j]=t}
  const L=a.slice(0,Math.min(10,a.length));const dk='amgi-d10-'+k+'-'+today();const Dn=L2.get(dk,{});
  const box=document.createElement('div');box.id='amd10';
  let h='<div class="bx0"><div class="hd"><b>🎯 오늘의 10문제<\/b><button class="x" type="button">닫기 ✕<\/button><\/div><div style="font-size:13px;color:#555">매일 바뀌어요. 틀린 문제는 오답노트에 저장돼요.<\/div>';
  h+=L.map((q,i)=>'<div class="qc" data-i="'+i+'"><div><b>'+(i+1)+'.<\/b> <span class="qt">'+q.q+'<\/span><\/div>'+q.box+'<div class="op">'+q.o.map((o,j)=>'<button type="button" data-k="'+(j+1)+'">'+'①②③④⑤'[j]+' '+o+'<\/button>').join('')+'<\/div><div class="ex">'+String(q.ex)+'<\/div><\/div>').join('');
  h+='<div class="sc" id="amd10s"><\/div><\/div>';box.innerHTML=h;document.body.appendChild(box);document.body.style.overflow='hidden';
  const close=function(){box.remove();document.body.style.overflow='';const b=document.getElementById('amhb');if(b)b.dataset.s=''};
  box.querySelector('.x').onclick=close;box.onclick=function(e){if(e.target===box)close()};
  const score=function(){const s=L.filter(q=>Dn[q.id]!==undefined).length,r=L.filter(q=>Dn[q.id]===q.a).length;box.querySelector('#amd10s').textContent=s<L.length?(s+' / '+L.length+' 풀었어요 · 맞힌 문제 '+r):('오늘의 10문제 끝! '+L.length+'문제 중 '+r+'문제 정답 🎉 내일 또 만나요');if(s===L.length&&!Dn._d){Dn._d=1;L2.set(dk,Dn);try{gtag('event','daily10_done',{score:r})}catch(e){}}};
  L.forEach((q,i)=>{const c=box.querySelector('.qc[data-i="'+i+'"]');const show=function(kk){c.querySelector('.ex').classList.add('show');c.querySelectorAll('.op button').forEach(b=>{const n=+b.dataset.k;if(n===q.a)b.classList.add('ok');else if(n===kk)b.classList.add('no')})};
   if(Dn[q.id]!==undefined)show(Dn[q.id]);
   c.querySelectorAll('.op button').forEach(b=>b.onclick=function(){if(Dn[q.id]!==undefined)return;const kk=+b.dataset.k;Dn[q.id]=kk;L2.set(dk,Dn);show(kk);
    if(isT&&kk!==q.a){const W=L2.get('tq3-w-'+k,{});W[q.id]=1;L2.set('tq3-w-'+k,W)}score()})});
  score();try{gtag('event','daily10_open',{course:k})}catch(e){}};
 if(PM[k])loadT(k,go);else go()}
function alertBox(m){const d=document.createElement('div');d.id='amd10';d.innerHTML='<div class="bx0"><div class="hd"><b>알림<\/b><button class="x" type="button">닫기 ✕<\/button><\/div><p>'+m+'<\/p><\/div>';document.body.appendChild(d);d.querySelector('.x').onclick=function(){d.remove()}}
/* 4. QR for print */
(function(){const s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js';s.async=true;s.onload=function(){try{const q=qrcode(0,'M');q.addData('https://www.amgissam.com/?utm_source=print&utm_medium=qr');q.make();window.AMGI_QR=q.createDataURL(4,2)}catch(e){}};document.head.appendChild(s)})();
const _wo=window.open;window.open=function(){const w=_wo.apply(window,arguments);try{if(w&&!arguments[0]&&window.AMGI_QR){const _wr=w.document.write.bind(w.document);w.document.write=function(html){try{html=String(html).replace('<footer>','<footer><img src="'+window.AMGI_QR+'" alt="" style="width:64px;height:64px;vertical-align:middle;margin-right:10px">')}catch(e){}return _wr(html)}}}catch(e){}return w};
function mth(){try{const isM=gc()==='M';document.querySelectorAll('[data-m="note"]').forEach(function(b){const i=b.querySelector('i');const lab=isM?'공식·개념 정리':'핵심요점정리';if(b.textContent.replace(i?i.textContent:'','')!==lab){b.innerHTML=(i?i.outerHTML:'')+lab}});if(isM){const pn=document.getElementById('pnote');if(pn)pn.querySelectorAll('h1,h2,h3,h4,div,b,strong').forEach(function(e){if(e.children.length===0&&e.textContent.trim()==='핵심요점정리')e.textContent='공식·개념 정리'})}if(true){document.querySelectorAll('.qc .op').forEach(function(op){const bs=op.querySelectorAll('button');const W=op.clientWidth;if(!W||!bs.length)return;let mx=0;bs.forEach(function(b){const t=b.textContent.trim();let w=0;for(const ch of t)w+=/[가-힣①-⑳]/.test(ch)?15:(/[ .,]/.test(ch)?5:9);mx=Math.max(mx,w)});let c=Math.floor((W+4)/(mx+24));c=c>=5?5:(c>=3?3:(c>=2?2:1));if(op.dataset.lay===String(c))return;op.dataset.lay=c;if(c>1){op.style.display='grid';op.style.gridTemplateColumns='repeat('+c+',minmax(0,1fr))';op.style.gap='4px';bs.forEach(function(b){b.style.margin='0';b.style.whiteSpace='nowrap';b.style.textAlign='left';b.style.padding=c>=5?'9px 5px':'9px 10px'})}else{op.style.display='';op.style.gridTemplateColumns='';bs.forEach(function(b){b.style.whiteSpace='';b.style.textAlign='';b.style.padding=''})}})}if(isM){if(!document.getElementById('amfrcss')){const st=document.createElement('style');st.id='amfrcss';st.textContent='.amfr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;font-size:.86em;line-height:1.08;margin:0 2px}.amfr>span:first-child{border-bottom:1.3px solid currentColor;padding:0 2px}#ptq .qc svg{width:58%!important;max-width:230px!important;margin:6px auto!important}#amd10 svg{width:58%!important;max-width:230px!important;margin:6px auto!important;display:block}#ptq .qc svg [stroke="#222"]{stroke-width:1.15}';document.head.appendChild(st)}const RX=/(^|[^\/\w])([0-9]+π?|[A-Z]{1,2})\/([0-9]+|[A-Z]{1,2})(?![\/\w])/g;['ptq','pnote','amd10'].forEach(function(id){const root=document.getElementById(id);if(!root)return;const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){if(n.nodeValue.indexOf('/')<0)return 2;let p=n.parentNode;while(p&&p!==root){if(p.namespaceURI==='http://www.w3.org/2000/svg'||p.classList&&p.classList.contains('amfr')||p.tagName==='SCRIPT'||p.tagName==='STYLE')return 2;p=p.parentNode}return 1}});const L=[];while(w.nextNode())L.push(w.currentNode);L.forEach(function(n){RX.lastIndex=0;if(!RX.test(n.nodeValue))return;const h=n.nodeValue.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(RX,function(m,a,b,c){return a+'<span class="amfr"><span>'+b+'</span><span>'+c+'</span></span>'});const sp=document.createElement('span');sp.innerHTML=h;n.parentNode.replaceChild(sp,n)})})}document.querySelectorAll('[data-m="lyric"]').forEach(function(b){b.style.display=isM?'none':''});if(isM){mnf();btx()}}catch(e){}}
function btx(){['ptq','pnote','amd10'].forEach(function(id){const r=document.getElementById(id);if(!r)return;r.querySelectorAll('svg:not([data-bt])').forEach(function(sv){sv.setAttribute('data-bt','1');sv.style.overflow='visible';sv.querySelectorAll('text').forEach(function(t){const s=parseFloat(t.getAttribute('font-size'));const y=parseFloat(t.getAttribute('y'));if(!s||isNaN(y))return;const f=t.getAttribute('data-f');const x=t.textContent.trim();const L=x.length;let k,dy;if(f){k=1.3;dy=f==='n'?-s*.26*(k-1):s*1.04*(k-1)}else{k=/[가-힣]/.test(x)?(L<=1?1.1:1.5):(/^[×=+−→:·]+$/.test(x)?1.2:(L<=2?1.75:(L<=4?1.55:(L<=8?1.35:1.2))));dy=s*.36*(k-1)}t.setAttribute('font-size',(s*k).toFixed(1));t.setAttribute('y',(y+dy).toFixed(1))})})})}
function mnf(){if(!window.MNFIG){if(!window.__mnfL){window.__mnfL=1;const s=document.createElement('script');s.src='https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@7356429930853994172bad1b13450c0a95e95243/mnfig.js';document.head.appendChild(s)}return}if(!document.getElementById('amnfcss')){const st=document.createElement('style');st.id='amnfcss';st.textContent='#pnote li.amnf{list-style:none!important;display:flex;flex-wrap:wrap;justify-content:center;gap:2px 10px;margin:4px 0 8px!important;padding:6px 0!important;background:#fff;border:none!important}#pnote li.amnf:before{display:none!important;content:none!important}#pnote li.amnf .amfg{width:100%;margin:2px 0 6px}#pnote li.amnf svg{width:58%!important;max-width:230px!important;margin:0 auto!important;display:block}#pnote .amcap{font-size:16px;font-weight:800;color:#c0392b;text-align:center;line-height:1.45;margin-top:2px}#pnote li.amnf svg [stroke="#222"]{stroke-width:1.15}@media(min-width:700px){#pnote li.amnf .amfg{width:48%}#pnote li.amnf svg{width:70%!important}}';document.head.appendChild(st)}const pn=document.getElementById('pnote');if(!pn)return;pn.querySelectorAll('details.nt').forEach(function(d){const nn=d.querySelector('.nn');if(!nn)return;const u='M'+nn.textContent.trim().replace(/^M/,'');const L=window.MNFIG[u];if(!L)return;d.querySelectorAll('li.sec').forEach(function(li){if(li.nextElementSibling&&li.nextElementSibling.classList.contains('amnf'))return;const t=li.textContent.replace(/^\s*▶\s*/,'');const f=L.find(function(x){return t.indexOf(x[0])===0});if(!f)return;const n=document.createElement('li');n.className='amnf';n.innerHTML=f[1].join('');li.after(n)})})}
function hmn(){try{const isN=gc()==='n';document.querySelectorAll('[data-m="th"]').forEach(function(b){b.style.display=isN?'none':''});document.querySelectorAll('[data-m="lyric"] i').forEach(function(i){if(isN&&i.textContent!=='4')i.textContent='4'})}catch(e){}}
setInterval(function(){dd();bar();mth();hmn()},800);
}catch(e){console.log('amgi plus',e)}})();
