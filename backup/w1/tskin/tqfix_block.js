/*AMGI-TQFIX*/(function(){try{
const st=document.createElement('style');st.textContent=`
#ptq .tag{display:none!important}
#ptq .t3u{flex-wrap:wrap!important;overflow:visible!important}
#ptq .t3ut{font-size:13px;font-weight:700;color:#2d4a78!important;margin:10px 0 2px}
#ptq .qstar{display:block;font-size:15px;letter-spacing:1px;color:#F5A623!important;margin:0 0 2px;line-height:1.2}
#ptq .qstar small{font-size:11.5px;letter-spacing:0;margin-left:4px;color:#c47f00!important;font-weight:700}
#ptq .op{gap:3px!important;margin-top:6px!important}
#ptq .op button{padding:5px 10px!important;line-height:1.35!important}
`;document.head.appendChild(st);
function fix(){const P=document.getElementById('ptq');if(!P)return;
 const u=P.querySelector('.t3u');if(u&&!P.querySelector('.t3ut')){const h=document.createElement('div');h.className='t3ut';h.textContent='📚 공부할 단원을 골라요';u.before(h)}
 P.querySelectorAll('.qt').forEach(q=>{if(q.dataset.sf)return;q.dataset.sf=1;const m=q.textContent.match(/^\s*(★+)\s*/);if(!m)return;
  q.innerHTML=q.innerHTML.replace(/^\s*★+\s*/,'');const s=document.createElement('span');s.className='qstar';const n=m[1].length;s.innerHTML=m[1]+'<small>'+(n>=3?'자주 나와요':n==2?'잘 나와요':'나와요')+'</small>';
  const row=q.parentNode;row.before(s)})}
const ob=new MutationObserver(fix);const go=()=>{const P=document.getElementById('ptq');if(P){ob.observe(P,{childList:true,subtree:true});fix()}else setTimeout(go,500)};go();
}catch(e){console.log('amgi tqfix',e)}})();
