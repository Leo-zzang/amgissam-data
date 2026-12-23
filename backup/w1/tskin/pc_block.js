/*AMGI-PC*/(function(){try{
var st=document.createElement('style');st.textContent=`
#amfb{width:38px!important;height:38px!important;min-width:0!important;padding:0!important;border-radius:50%!important;font-size:0!important;overflow:hidden;opacity:.55;left:10px!important;bottom:12px!important;display:flex!important;align-items:center;justify-content:center;transition:opacity .2s}
#amfb::before{content:'💬';font-size:17px}
#amfb:hover{opacity:1}
@media(min-width:1024px){
#pnote.panel:not([hidden]){display:grid!important;grid-template-columns:minmax(0,1fr) 420px;column-gap:22px;align-items:start}
#pnote>*{grid-column:1}
#pnote>.ptop,#pnote>.amstar{grid-column:1/-1}
#pnote>.amtl{grid-column:2;grid-row:3/span 30;position:sticky;top:76px;margin:0!important;max-height:calc(100vh - 90px);overflow:auto}
#pnote>.amtl img{max-width:100%!important}
#ptq.panel:not([hidden]){display:grid!important;grid-template-columns:250px minmax(0,1fr);column-gap:22px;align-items:start}
#ptq>.t3h,#ptq>.amstar{grid-column:1/-1}
#ptq .t3side{grid-column:1;position:sticky;top:76px;max-height:calc(100vh - 90px);overflow:auto;padding-right:4px}
#ptq .t3side .t3u{flex-direction:column;align-items:stretch;gap:7px!important}
#ptq .t3side .t3u button{text-align:left;white-space:normal!important;border-radius:10px!important;padding:7px 10px!important}
#ptq .t3side .t3w{flex-direction:column;align-items:flex-start}
#ptq .t3main{grid-column:2;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;align-items:start}
#ptq .t3main>.bx{grid-column:1/-1}
#ptq .t3main .qc{margin:0!important}
#ptq .t3main .op{grid-template-columns:1fr!important}
#ptq .t3main .qc.wide{grid-column:1/-1}
}`;document.head.appendChild(st);
var wide=function(){return matchMedia('(min-width:1024px)').matches};
function lay(){var P=document.getElementById('ptq');if(!P)return;
 if(!wide()){var s=P.querySelector(':scope>.t3side'),m=P.querySelector(':scope>.t3main');if(s){while(s.firstChild)P.insertBefore(s.firstChild,s);s.remove()}if(m){while(m.firstChild)P.insertBefore(m.firstChild,m);m.remove()}return}
 var kids=[].slice.call(P.children);if(!kids.some(function(c){return c.matches('.t3ut,.t3u,.t3w,.t3st,.qc,.bx')}))return;
 var s=P.querySelector(':scope>.t3side'),m=P.querySelector(':scope>.t3main');
 if(!s){s=document.createElement('div');s.className='t3side'}if(!m){m=document.createElement('div');m.className='t3main'}
 kids.forEach(function(c){if(c.matches('.t3ut,.t3u,.t3w,.t3st'))s.appendChild(c);else if(c.matches('.qc,.bx'))m.appendChild(c)});
 if(!s.parentNode)P.appendChild(s);if(!m.parentNode)P.appendChild(m);
 m.querySelectorAll('.qc').forEach(function(q){if(q.querySelector('svg,table'))q.classList.add('wide')})}
var ob=new MutationObserver(function(){ob.disconnect();try{lay()}finally{go2()}});
function go2(){var P=document.getElementById('ptq');if(P)ob.observe(P,{childList:true})}
(function go(){var P=document.getElementById('ptq');if(P){lay();go2()}else setTimeout(go,500)})();
addEventListener('resize',function(){ob.disconnect();lay();go2()});
}catch(e){console.log('amgi pc',e)}})();
