/* ---------- wrong-answer note ---------- */
const WK=()=>'amgi-wrong-'+cur;
function wrongList(){return LS.get(WK(),[])}
function wrongSet(q,isWrong){let w=wrongList();const has=w.includes(q);if(isWrong&&!has)w.unshift(q);if(!isWrong&&has)w=w.filter(x=>x!==q);LS.set(WK(),w.slice(0,300))}
function wrongQs(){const S=study(cur),w=wrongList();return w.map(t=>S.qs.find(q=>q.q===t)).filter(Boolean)}
function renderWrongBox(){const box=$('wbox');if(!box)return;const ws=wrongQs();
 box.innerHTML=ws.length?`<div class="wb"><div><b>📕 내 오답노트 <em>${ws.length}문제</em></b><span>틀린 문제가 자동으로 모여요. 맞히면 저절로 빠져요.</span></div>
 <div class="wbb"><button type="button" class="go" id="wgo">오답만 풀기 ▶</button><button type="button" id="wls">목록 보기</button></div></div><div id="wlist" hidden></div>`
 :`<div class="wb empty"><div><b>📕 내 오답노트</b><span>아직 틀린 문제가 없어요. 문제를 풀면 틀린 문제가 여기에 모여요.</span></div></div>`;
 if(!ws.length)return;
 $('wgo').onclick=()=>startQuiz('',wrongQs());
 $('wls').onclick=()=>{const l=$('wlist');l.hidden=!l.hidden;$('wls').textContent=l.hidden?'목록 보기':'목록 닫기';if(!l.hidden)drawWrongList()}}
function drawWrongList(){const l=$('wlist'),ws=wrongQs();
 l.innerHTML=ws.map((q,i)=>`<div class="wi"><p><b>${i+1}.</b> ${esc(q.q)}</p><div class="wa">정답: <b>${esc(q.o[q.a])}</b> · ${esc(q.e)}</div><button type="button" data-del="${i}">✓ 이제 알아요 (빼기)</button></div>`).join('');
 l.querySelectorAll('[data-del]').forEach(b=>b.onclick=()=>{wrongSet(ws[+b.dataset.del].q,false);renderWrongBox();const nl=$('wlist');if(nl){nl.hidden=false;$('wls').textContent='목록 닫기';drawWrongList()}})}

/* ---------- lyric blanks ---------- */
const LY=__LYRICS__;
function lyKey(n){return cur==='h'?'h'+n:n}
let lyIdx=0;
function renderLyric(){const c=C[cur],p=$('plyric');if(!c){p.innerHTML='';return}
 const eps=c.eps.filter(e=>LY[lyKey(e.n)]);if(!eps.length){p.innerHTML='<div class="empty"><b>준비 중이에요</b></div>';return}
 const last=LS.get('amgi-ly-'+cur,null);if(last){const i=eps.findIndex(e=>e.n===last);if(i>=0)lyIdx=i}if(lyIdx>=eps.length)lyIdx=0;
 const e=eps[lyIdx],lines=LY[lyKey(e.n)];let k=0;
 const html=lines.map(l=>'<div class="ll">'+esc(l).replace(/\{\{(.*?)\}\}/g,(_,a)=>{k++;return `<button type="button" class="blk" data-a="${a}" style="min-width:${Math.max(2.6,Math.min(a.length,10)*1.05)}em"><span>${a}</span></button>`})+'</div>').join('');
 p.innerHTML=`<div class="ptop"><div><b>가사 빈칸 채우기</b><span>노래를 떠올리며 빈칸을 맞혀 보세요. <em>빈칸을 누르면 정답</em>이 나와요.</span></div></div>
 <div class="lysel"><button type="button" class="nav" id="lyp" ${lyIdx?'':'disabled'}>◀</button><select id="lys">${eps.map((x,i)=>`<option value="${i}" ${i===lyIdx?'selected':''}>${esc((x.u||'').split(' ')[0]==='세계사'||(x.u||'').split(' ')[0]==='한국사'?x.u.split(' ')[0]+' ':'')}${esc(x.lab||x.n)} · ${esc(x.t)}</option>`).join('')}</select><button type="button" class="nav" id="lyn" ${lyIdx<eps.length-1?'':'disabled'}>▶</button></div>
 <div class="lybar"><span id="lycnt">빈칸 ${k}개 · 확인 0개</span><button type="button" id="lyall">정답 모두 보기</button><button type="button" id="lyhide">다시 가리기</button>${e.url?'<button type="button" id="lyplay">▶ 노래 듣기</button>':''}</div>
 <div class="lyr">${html}</div>
 <div class="lyend"><button type="button" class="go" id="lynx">${lyIdx<eps.length-1?'다음 곡 빈칸 채우기 ▶':'처음 곡으로 ↺'}</button></div>`;
 const cnt=()=>{const o=p.querySelectorAll('.blk.open').length;$('lycnt').textContent=`빈칸 ${k}개 · 확인 ${o}개`};
 p.querySelectorAll('.blk').forEach(b=>b.onclick=()=>{b.classList.toggle('open');cnt()});
 $('lyall').onclick=()=>{p.querySelectorAll('.blk').forEach(b=>b.classList.add('open'));cnt()};
 $('lyhide').onclick=()=>{p.querySelectorAll('.blk').forEach(b=>b.classList.remove('open'));cnt()};
 if(e.url)$('lyplay').onclick=()=>open(e);
 const go=i=>{lyIdx=i;LS.set('amgi-ly-'+cur,eps[i].n);renderLyric();const t=$('modes').getBoundingClientRect().top+scrollY-70;scrollTo({top:t,behavior:'smooth'})};
 $('lys').onchange=ev=>go(+ev.target.value);
 $('lyp').onclick=()=>lyIdx&&go(lyIdx-1);$('lyn').onclick=()=>lyIdx<eps.length-1&&go(lyIdx+1);
 $('lynx').onclick=()=>go(lyIdx<eps.length-1?lyIdx+1:0)}
