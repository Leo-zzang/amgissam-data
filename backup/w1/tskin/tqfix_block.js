/*AMGI-TQFIX*/(function(){try{
const st=document.createElement('style');const CSS=`
#ptq .tag{display:none!important}
#ptq .t3u{flex-wrap:wrap!important;overflow:visible!important}
#ptq .t3u button{box-shadow:0 3px 0 #c9a227,0 4px 8px rgba(0,0,0,.08);transition:transform .08s}
#ptq .t3u button.on{box-shadow:0 3px 0 #1a2f52,0 4px 8px rgba(0,0,0,.15)}
#ptq .t3u button:active{transform:translateY(2px);box-shadow:0 1px 0 #c9a227}
#ptq .t3ut{font-size:13px;font-weight:700;color:#2d4a78!important;margin:10px 0 2px}
#ptq .qc{border-top:none!important;margin:12px 0;padding:14px 14px 16px!important;border-radius:14px;background:linear-gradient(#fff,#fbfaf6);box-shadow:0 2px 0 #e6dfcc,0 6px 16px rgba(0,0,0,.07);border:1px solid #ece6d6}
#ptq .qstar{display:inline-block;font-size:15px;letter-spacing:1px;color:#F5A623!important;margin:0 0 4px;line-height:1.2;text-shadow:0 1px 0 #b36b00,0 2px 3px rgba(0,0,0,.18)}
#ptq .qstar small{font-size:11.5px;letter-spacing:0;margin-left:4px;color:#c47f00!important;font-weight:700;text-shadow:none}
#ptq .op{gap:5px!important;margin-top:8px!important}
#ptq .op button{padding:5px 10px!important;line-height:1.35!important;border:1px solid #cfc8b6!important;background:linear-gradient(#fff,#f4f1e8)!important;box-shadow:0 3px 0 #d6cfbd,0 4px 6px rgba(0,0,0,.06);transition:transform .08s,box-shadow .08s}
#ptq .op button:active{transform:translateY(2px);box-shadow:0 1px 0 #d6cfbd}
#ptq .op button.ok{border:2px solid #1b7a3a!important;background:linear-gradient(#e9fbef,#c9efd6)!important;box-shadow:0 3px 0 #1b7a3a!important;color:#0f5a28!important}
#ptq .op button.ok::after{content:' ✔ 정답';color:#1b7a3a;font-weight:800}
#ptq .op button.no{border:2px solid #d62828!important;background:linear-gradient(#ffe5e5,#ffc2c2)!important;box-shadow:0 3px 0 #a4161a!important;color:#a4161a!important;text-decoration:line-through;animation:tqshake .4s}
#ptq .op button.no::after{content:' ✘';color:#d62828;font-weight:900}
#ptq .qc.wrong{border:2px solid #d62828;background:linear-gradient(#fff5f5,#fff);animation:tqflash .6s}
#ptq .qc.right{border:2px solid #2a9d55}
#ptq .tqres{display:flex;align-items:center;gap:8px;margin-top:8px;padding:8px 12px;border-radius:10px;font-weight:800;font-size:15.5px;animation:tqpop .3s}
#ptq .tqres.no{background:#d62828;color:#fff!important;box-shadow:0 3px 0 #8d0f12}
#ptq .tqres.ok{background:#2a9d55;color:#fff!important;box-shadow:0 3px 0 #17653a}
#ptq .tqres *{color:#fff!important}
#ptq .exbt{display:block;margin:8px 0 0 auto;border:1px solid #c9a227;background:linear-gradient(#fff,#f7f1de);border-radius:999px;padding:4px 14px;font-weight:700;font-size:13px;color:#5a4a10!important;cursor:pointer;box-shadow:0 2px 0 #c9a227}
#ptq .exbt:active{transform:translateY(2px);box-shadow:none}
@keyframes tqshake{0%,100%{transform:translateX(0)}20%{transform:translateX(-6px)}40%{transform:translateX(6px)}60%{transform:translateX(-4px)}80%{transform:translateX(4px)}}
@keyframes tqflash{0%{box-shadow:0 0 0 8px rgba(214,40,40,.45)}100%{box-shadow:0 2px 0 #e6dfcc,0 6px 16px rgba(0,0,0,.07)}}
@keyframes tqpop{0%{transform:scale(.8);opacity:0}100%{transform:scale(1);opacity:1}}
`;st.textContent=CSS+CSS.replace(/#ptq/g,'#amd10');document.head.appendChild(st);
function res(c){const no=c.querySelector('.op button.no'),ok=c.querySelector('.op button.ok');if(!ok&&!no)return;if(c.querySelector('.tqres'))return;
 const d=document.createElement('div');const n=ok?(ok.textContent.trim()[0]):'';
 if(no){c.classList.add('wrong');d.className='tqres no';d.innerHTML='❌ 틀렸어요! 정답은 '+n+' 이에요. 해설을 꼭 읽어 보세요.'}
 else{c.classList.add('right');d.className='tqres ok';d.innerHTML='⭕ 정답이에요! 잘했어요.'}
 const op=c.querySelector('.op');op.after(d);exb(c)}
function exb(c){const ex=c.querySelector('.ex');if(!ex||c.querySelector('.exbt'))return;const b=document.createElement('button');b.type='button';b.className='exbt';const lab=()=>{b.textContent=ex.classList.contains('show')?'▲ 해설 닫기':'▼ 해설 보기'};lab();b.onclick=function(){ex.classList.toggle('show');lab()};ex.after(b)}
function stars(R){R.querySelectorAll('.qt').forEach(q=>{if(q.dataset.sf)return;q.dataset.sf=1;const m=q.textContent.match(/^\s*(★+)\s*/);if(!m)return;
  q.innerHTML=q.innerHTML.replace(/^\s*★+\s*/,'');const s=document.createElement('span');s.className='qstar';s.textContent=m[1];
  q.parentNode.before(s)});R.querySelectorAll('.qc').forEach(res)}
function fix(){const P=document.getElementById('ptq');if(P){
 const u=P.querySelector('.t3u');if(u&&!P.querySelector('.t3ut')){const h=document.createElement('div');h.className='t3ut';h.textContent='📚 공부할 단원을 골라요';u.before(h)}
 stars(P)}
 const M=document.getElementById('amd10');if(M)stars(M)}
let pend=0;const ob=new MutationObserver(()=>{if(pend)return;pend=1;requestAnimationFrame(()=>{pend=0;fix()})});
(function g(){if(!document.body)return setTimeout(g,200);ob.observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['class']});fix()})();
}catch(e){console.log('amgi tqfix',e)}})();
