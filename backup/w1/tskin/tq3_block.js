/*AMGI-TQ3*/(function(){try{
const TQ={o2:'tqd_o2.js?v=1',c1:'tqd_c1.js?v=1',c2:'tqd_c2.js?v=1',K:'tqd_K2.js?v=1'};
for(const k in TQ){try{delete HARD[k]}catch(e){}}
const TN={b:'기본문제',e:'예상기출문제',h:'심화문제'};
const st=document.createElement('style');st.textContent=`
#ptq{background:#fff!important;color:#111!important;border:1px solid #222;border-radius:10px;padding:16px 14px 30px!important;font-family:'Nanum Myeongjo','HY신명조','바탕',Batang,serif!important;line-height:1.75;font-size:16px}
#ptq *{color:#111;font-family:inherit;text-shadow:none;box-sizing:border-box}
#ptq .t3h{border-bottom:3px double #111;padding-bottom:8px;margin-bottom:10px;display:flex;justify-content:space-between;align-items:flex-end;gap:8px;flex-wrap:wrap}
#ptq .t3h b{font-size:20px}#ptq .t3h span{font-size:13px;color:#555}
#ptq .t3u{display:flex;flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;gap:6px;margin:8px 0;padding-bottom:4px}#ptq .t3u button{flex:0 0 auto;white-space:nowrap}
#ptq .t3u button{border:1px solid #c9a227;background:#fff;border-radius:999px;padding:5px 11px;font-weight:700;font-size:13.5px;cursor:pointer;color:#111}
#ptq .t3u button.on{background:#2d4a78;border-color:#2d4a78;color:#fff!important}
#ptq .t3w{border:1px solid #c0392b;border-radius:8px;padding:8px 12px;margin:10px 0;display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;background:#fff8f7}
#ptq .t3w b{color:#c0392b!important}
#ptq .t3btn{border:1px solid #c9a227;background:#fff;border-radius:999px;padding:5px 12px;font-weight:700;font-size:13px;cursor:pointer;color:#111}
#ptq .t3st{font-size:13.5px;color:#444;margin:6px 0}
#ptq .qc{border-top:1px solid #bbb;padding:16px 2px}
#ptq .qn{font-weight:800;margin-right:6px}#ptq .qt{font-weight:700}
#ptq .tag{display:inline-block;font-size:11.5px;border:1px solid #999;border-radius:4px;padding:0 5px;margin-right:6px;color:#555}
#ptq .bx,#ptq .bogi{border:1px solid #333;padding:9px 11px;margin:10px 0;font-size:15px}
#ptq table.tb{border-collapse:collapse;margin:10px 0;font-size:13.5px;width:100%}
#ptq table.tb th,#ptq table.tb td{border:1px solid #444;padding:5px 6px;text-align:center}#ptq table.tb th{background:#f3f3f3}
#ptq svg{max-width:100%;height:auto}
#ptq .op{display:grid;gap:6px;margin-top:8px}
#ptq .op button{text-align:left;background:#fff;border:1px solid #bbb;border-radius:8px;padding:9px 10px;font-size:15px;font-weight:700;color:#000;cursor:pointer;line-height:1.5}
#ptq .op button.ok{border-color:#1b7a3a;background:#eef8f0}#ptq .op button.no{border-color:#c0392b;background:#fdeeee}
#ptq .ex{display:none;margin-top:10px;border-left:4px solid #c9a227;background:#fffbf0;padding:10px 12px;font-size:15px;white-space:pre-wrap}
#ptq .ex.show{display:block}#ptq .ex b.r{color:#1b7a3a!important}#ptq .ex b.w{color:#c0392b!important}
#ptq .kn{margin-top:8px}
.modes.m6{grid-template-columns:repeat(6,1fr)!important}.modes.m6 button{font-size:12px!important;letter-spacing:-.06em}
@media(max-width:700px){.modes.m6{grid-template-columns:repeat(3,1fr)!important}.modes.m6 button{padding:10px 2px!important;font-size:12.5px!important}}
`;document.head.appendChild(st);
const md=$('modes');if(!md)return;const qb=md.querySelector('[data-m="quiz"]');
const P=document.createElement('div');P.className='panel';P.id='ptq';P.hidden=true;$('pquiz').after(P);
const BT={};let last=qb;['b','e','h'].forEach((t,i)=>{const b=document.createElement('button');b.type='button';b.dataset.m='t'+t;b.innerHTML='<i>'+(i+2)+'</i>'+TN[t];b.hidden=true;b.onclick=function(){setMode('t'+t)};last.after(b);last=b;BT[t]=b});
const isTQ=()=>typeof cur!=='undefined'&&(cur in TQ);
const fmt=s=>String(s).replace(/\[([^\]]+)\]/g,'<b>[$1]</b>').replace(/ ○/g,' <b class="r">○</b>').replace(/([^\d²]) ×(?! ?[\d(])/g,'$1 <b class="w">×</b>');
function load(k,cb){if(window.TQD&&TQD[k])return cb();P.innerHTML='<div class="t3st">문제를 불러오는 중이에요…</div>';const s=document.createElement('script');s.src=IMGBASE+TQ[k];s.onload=cb;s.onerror=function(){P.innerHTML='<div class="t3st">문제를 불러오지 못했어요. 새로고침해 주세요.</div>'};document.head.appendChild(s)}
let wv=false;
function render(t){const k=cur;load(k,function(){if(cur!==k)return;draw(t)})}
function draw(t){const k=cur,T=TQD[k],U=T.units;
 let u=LS.get('tq3-u-'+k,U[0][0]);if(!U.some(x=>x[0]===u))u=U[0][0];
 const W=LS.get('tq3-w-'+k,{}),Dn=LS.get('tq3-d-'+k,{});
 const wl=T.D.filter(q=>W[q.id]);
 let L=wv?wl:T.D.filter(q=>q.u===u&&q.t===t);
 let h=`<div class="t3h"><b>${wv?'📕 오답노트':TN[t]}</b><span>${wv?'기본·예상기출·심화에서 틀린 문제를 모두 모았어요':'문제를 쭉 내려가며 풀어 보세요. 보기를 누르면 바로 해설이 나와요.'}</span></div>`;
 if(!wv)h+='<div class="t3u">'+U.map(x=>`<button data-u="${x[0]}" class="${x[0]===u?'on':''}">${x[1]}</button>`).join('')+'</div>';
 h+=`<div class="t3w"><span><b>📕 오답노트 ${wl.length}문제</b> <span style="font-size:12.5px;color:#555">(세 단계 모두 함께 저장)</span></span><button class="t3btn" id="t3wv">${wv?'← 문제로 돌아가기':'오답만 다시 풀기'}</button></div>`;
 if(!wv){const sv=L.filter(q=>Dn[q.id]!==undefined).length,rt=L.filter(q=>Dn[q.id]===q.a).length;h+=`<div class="t3st"><span id="t3sc">${sv} / ${L.length} 풀었어요 · 맞힌 문제 ${rt}</span> <button class="t3btn" id="t3rs" style="padding:2px 10px;font-size:12px;margin-left:6px">다시 풀기</button></div>`}
 if(!L.length)h+=`<div class="bx" style="text-align:center">${wv?'틀린 문제가 없어요. 잘하고 있어요!':'준비 중이에요.'}</div>`;
 h+=L.map((q,i)=>{let s=`<div class="qc" id="t3_${q.id}"><div><span class="qn">${i+1}.</span><span class="tag">${TN[q.t]}</span><span class="qt">${q.q}</span></div>`;if(q.box)s+=q.box;if(q.extra)s+=q.extra;
  if(q.o)s+='<div class="op">'+q.o.map((o,j)=>`<button data-k="${j+1}">${'①②③④⑤'[j]} ${o}</button>`).join('')+'</div>';else s+='<button class="t3btn kn" data-show="1">예시 답안과 채점 기준 보기</button>';
  s+=`<div class="ex">${fmt(q.ex)}</div>`;if(wv)s+='<button class="t3btn kn" data-del="1">✓ 이제 알아요 (오답노트에서 빼기)</button>';return s+'</div>'}).join('');
 P.innerHTML=h;
 P.querySelectorAll('.t3u button').forEach(b=>b.onclick=function(){LS.set('tq3-u-'+k,b.dataset.u);draw(t);const a=$('modes');scrollTo({top:Math.max(0,P.getBoundingClientRect().top+scrollY-(a?a.offsetHeight:0)-70),behavior:'smooth'})});
 $('t3wv').onclick=function(){wv=!wv;draw(t)};
 const rs=$('t3rs');if(rs)rs.onclick=function(){L.forEach(q=>delete Dn[q.id]);LS.set('tq3-d-'+k,Dn);draw(t)};
 L.forEach(q=>{const c=document.getElementById('t3_'+q.id);if(!c)return;
  const show=kk=>{c.querySelector('.ex').classList.add('show');c.querySelectorAll('.op button').forEach(b=>{const n=+b.dataset.k;if(n===q.a)b.classList.add('ok');else if(n===kk)b.classList.add('no')})};
  if(!wv&&q.o&&Dn[q.id]!==undefined)show(Dn[q.id]);
  c.querySelectorAll('.op button').forEach(b=>b.onclick=function(){if(c.dataset.lk)return;if(!wv&&Dn[q.id]!==undefined)return;c.dataset.lk=1;const kk=+b.dataset.k;show(kk);
   if(!wv){Dn[q.id]=kk;LS.set('tq3-d-'+k,Dn)}
   if(kk!==q.a){W[q.id]=1;LS.set('tq3-w-'+k,W)}
   const w2=T.D.filter(x=>W[x.id]).length;const wb=P.querySelector('.t3w b');if(wb)wb.textContent='📕 오답노트 '+w2+'문제';const sc=$('t3sc');if(sc)sc.textContent=L.filter(x=>Dn[x.id]!==undefined).length+' / '+L.length+' 풀었어요 · 맞힌 문제 '+L.filter(x=>Dn[x.id]===x.a).length});
  const sb=c.querySelector('[data-show]');if(sb)sb.onclick=function(){c.querySelector('.ex').classList.toggle('show')};
  const db=c.querySelector('[data-del]');if(db)db.onclick=function(){delete W[q.id];LS.set('tq3-w-'+k,W);c.remove();const w2=T.D.filter(x=>W[x.id]).length;const wb=P.querySelector('.t3w b');if(wb)wb.textContent='📕 오답노트 '+w2+'문제'};
 })}
const _sm=setMode;
setMode=function(m){const on=isTQ();if(on&&(m==='quiz'||m==='hard'))m='tb';if(!on&&/^t[beh]$/.test(m))m='note';
 if(/^t[beh]$/.test(m)){mode=m;LS.set('amgi-mode',m);['note','quiz','lyric','song'].forEach(x=>{const e=$('p'+x);if(e)e.hidden=true});P.hidden=false;md.querySelectorAll('button').forEach(b=>b.classList.toggle('on',b.dataset.m===m));wv=false;render(m[1])}
 else{P.hidden=true;_sm(m)}};
setInterval(function(){const on=isTQ();if(qb.hidden!==on)qb.hidden=on;['b','e','h'].forEach(t=>{if(BT[t].hidden===on)BT[t].hidden=!on});
 const n=[...md.children].filter(x=>!x.hidden).length;md.classList.toggle('m6',n===6);if(n===6)md.classList.remove('m5');
 if(typeof mode!=='undefined'){if(on&&(mode==='quiz'))setMode('tb');if(!on&&/^t[beh]$/.test(mode))setMode('note')}},500);
}catch(e){console.log('amgi tq3',e)}})();
