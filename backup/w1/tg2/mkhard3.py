import json,sys
sys.path.insert(0,'.')
import importlib;H=importlib.import_module(sys.argv[1]).H
sys.path.insert(0,'/home/claude/w1');from shuf import shuffle;H=shuffle(H)
data=json.dumps(H,ensure_ascii=False).replace('</','<\\/')
html=r'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>통합과학2 Ⅰ 심화문제</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>
/* VOICE: 차분한 시험지, 해설은 선생님 첨삭처럼
   IDEA: 남색 표지의 모의고사 시험지 + 금색 첨삭 해설
   PICTURE: 문제 자체(시험지 지면)가 그림, 위에 진행 막대
   COLOUR/TYPE: 남색 #1d4a3a, 금색 #c9a227, 종이 흰색 / Gowun Batang 제목 + Noto Sans KR 본문
   LAYOUT: 한 열 시험지, 소단원 탭, 문제 카드 아래 펼치는 해설 */
:root{color-scheme:light dark;--bg:light-dark(#f4f1ea,#0f1626);--paper:light-dark(#ffffff,#18223a);--ink:light-dark(#1b2233,#e8ecf4);--sub:light-dark(#5b6478,#a7b0c4);--navy:light-dark(#1d4a3a,#9fb6e8);--gold:light-dark(#a8841a,#e0bd52);--line:light-dark(#e2ddd0,#2a3655);--ok:light-dark(#1f7a4d,#5fd39a);--no:light-dark(#b3352b,#ff8a7d)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 "Noto Sans KR",system-ui,sans-serif;overflow-x:clip}
header{background:#1d4a3a;color:#fff;padding:clamp(24px,4vw,48px) max(5vw,16px) 20px}
header h1{font:700 clamp(28px,4.5vw,44px)/1.1 "Gowun Batang",serif;margin:0 0 8px;text-wrap:balance}
header p{margin:0;color:#cfd8ec;max-width:60ch}
.bar{height:6px;background:rgba(255,255,255,.15);border-radius:3px;margin-top:18px;overflow:hidden}.bar i{display:block;height:100%;background:#e0bd52;width:0;transition:width .4s}
.score{margin-top:8px;font-size:14px;color:#e0bd52}
nav{position:sticky;top:0;z-index:2;background:var(--bg);border-bottom:1px solid var(--line);display:flex;gap:8px;padding:10px max(5vw,16px);overflow-x:auto}
nav button{flex:none;font:500 15px "Noto Sans KR";padding:10px 16px;border-radius:22px;border:1px solid var(--line);background:var(--paper);color:var(--ink);cursor:pointer;min-height:44px}
nav button[aria-pressed=true]{background:var(--navy);color:var(--bg);border-color:var(--navy)}
main{max-width:860px;margin:0 auto;padding:20px 16px 60px}
.q{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:clamp(18px,3vw,28px);margin:0 0 22px}
.tag{display:inline-block;font-size:13px;color:var(--gold);border:1px solid var(--gold);border-radius:4px;padding:1px 8px;margin-right:6px}
.q h3{font:700 18px/1.5 "Gowun Batang",serif;margin:10px 0 12px}
.box{white-space:pre-line;border:1px solid var(--line);background:light-dark(#faf8f3,#121b30);padding:12px 14px;border-radius:6px;margin-bottom:14px;font-size:15px}
.opts{display:grid;gap:8px}
.opts button{text-align:left;font:15px/1.5 "Noto Sans KR";padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:transparent;color:var(--ink);cursor:pointer;min-height:44px;display:flex;gap:10px}
.opts button b{flex:none;color:var(--navy)}
.opts button:hover:not(:disabled){border-color:var(--navy)}
.opts button.right{border-color:var(--ok);background:light-dark(#e9f6ee,#123326)}
.opts button.bad{border-color:var(--no);background:light-dark(#fbecea,#3a1a18)}
.opts button:disabled{cursor:default}
.ex{display:none;margin-top:16px;border-left:3px solid var(--gold);padding:4px 0 4px 16px}
.ex.on{display:block}
.ex h4{margin:12px 0 4px;font-size:15px;color:var(--gold)}
.ex p,.ex li{margin:0 0 6px;font-size:15px}
.ex ul{margin:0;padding-left:0;list-style:none}
.verdict{font-weight:700}.verdict.ok{color:var(--ok)}.verdict.no{color:var(--no)}
table{border-collapse:collapse;width:100%;font-size:14px;margin:4px 0}
th,td{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
th{background:light-dark(#eef1f8,#1f2b48)}
.one{background:light-dark(#fff7dd,#2e2710);border-radius:6px;padding:8px 12px;font-weight:500}
.reveal{margin-top:12px;font:14px "Noto Sans KR";background:none;border:0;color:var(--sub);text-decoration:underline;cursor:pointer;min-height:44px}
footer{text-align:center;color:var(--sub);font-size:13px;padding-bottom:40px}
:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
@media(prefers-reduced-motion:reduce){.bar i{transition:none}}
@media(max-width:600px){table{font-size:13px}}
</style></head><body>
<header><h1>통합과학2 Ⅰ 변화와 다양성 (1회고사) · 심화문제 26</h1>
<p>소단원마다 자료 해석·실험 탐구·계산 그래프·보기 고르기·통합형. 보기를 누르면 정답과 자세한 해설이 나와요.</p>
<div class="bar"><i id="pb"></i></div><div class="score" id="sc">0 / 26 풀었어요</div></header>
<nav id="tabs"></nav>
<main id="list"></main>
<footer>암기쌤 · amgissam.com · 2022 개정 통합과학2 Ⅰ 변화와 다양성(1회고사) 기준 초안</footer>
<script>
{
const H=__DATA__;
const N='①②③④⑤';
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const units=[['all','전체'],['01','01 지질 시대'],['02','02 진화·다양성'],['03','03 산화·환원'],['04','04 중화 반응'],['05','05 에너지 출입']];
let cur='all';const done={};
function tbl(c){return '<table><tr>'+c[0].map(h=>'<th>'+esc(h)+'</th>').join('')+'</tr>'+c.slice(1).map(r=>'<tr>'+r.map(d=>'<td>'+esc(d)+'</td>').join('')+'</tr>').join('')+'</table>'}
function card(q,i){
 return `<article class="q" id="q${i}"><span class="tag">${esc(q.u)}</span><span class="tag">${esc(q.t)}</span>
 <h3>${i+1}. ${esc(q.q)}</h3>${q.box?`<div class="box">${esc(q.box)}</div>`:''}
 <div class="opts">${q.o.map((o,j)=>`<button data-q="${i}" data-o="${j+1}"><b>${N[j]}</b><span>${esc(o)}</span></button>`).join('')}</div>
 <button class="reveal" data-r="${i}">정답과 해설 바로 보기</button>
 <div class="ex" id="ex${i}"><p class="verdict" id="v${i}"></p>
 <h4>정답 ${N[q.a-1]} — 근거</h4><p>${esc(q.why)}</p>
 <h4>오답 보기는 왜 틀렸을까</h4><ul>${Object.entries(q.wrong).map(([k,v])=>`<li><b>${N[k-1]}</b> ${esc(v)}</li>`).join('')}</ul>
 <h4>헷갈리는 개념 비교</h4>${tbl(q.cmp)}
 <h4>핵심 한 줄</h4><p class="one">${esc(q.one)}</p></div></article>`}
function render(){
 document.getElementById('tabs').innerHTML=units.map(([k,l])=>`<button aria-pressed="${k===cur}" data-u="${k}">${l}</button>`).join('');
 document.getElementById('list').innerHTML=H.map((q,i)=>(cur==='all'||q.u===cur)?card(q,i):'').join('');
 for(const i in done)mark(+i,done[i]);
}
function mark(i,pick){
 const q=H[i];const box=document.getElementById('q'+i);if(!box)return;
 box.querySelectorAll('.opts button').forEach(b=>{const o=+b.dataset.o;b.disabled=true;if(o===q.a)b.classList.add('right');else if(o===pick)b.classList.add('bad')});
 const v=document.getElementById('v'+i);
 if(pick){v.textContent=pick===q.a?'정답이에요!':'아쉬워요. 해설을 천천히 읽어 보세요.';v.className='verdict '+(pick===q.a?'ok':'no')}
 document.getElementById('ex'+i).classList.add('on');
}
function score(){const n=Object.keys(done).length,ok=Object.entries(done).filter(([i,p])=>p===H[i].a).length;
 document.getElementById('pb').style.width=(n/H.length*100)+'%';document.getElementById('sc').textContent=`${n} / ${H.length} 풀었어요 · 맞힌 문제 ${ok}개`}
document.addEventListener('click',e=>{
 const t=e.target.closest('button');if(!t)return;
 if(t.dataset.u){cur=t.dataset.u;render();return}
 if(t.dataset.o&&!t.disabled){const i=+t.dataset.q;done[i]=+t.dataset.o;mark(i,done[i]);score();return}
 if(t.dataset.r){const i=+t.dataset.r;if(!(i in done))done[i]=0;mark(i,0);score()}
});
render();score();
}
</script></body></html>'''
open(sys.argv[2],'w').write(html.replace('__DATA__',data))
print(len(html))
