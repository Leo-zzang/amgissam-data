/*AMGI-SFIG*/(function(){try{
var SRC='https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@4de5e334919ef21ca91fe2a096dac4d683e0c7dd/sfig_S.js',ld=0;
var st=document.createElement('style');st.textContent='#pnote li.nfig{list-style:none;margin:10px 0 12px;padding:8px 8px 6px;border:1px solid #e6dfcc;border-radius:12px;background:#fff;text-align:center}#pnote li.nfig::before{display:none!important;content:none!important}#pnote li.nfig svg{width:100%!important;max-width:460px!important}#pnote li.nfig svg text{font-family:Pretendard,\'Noto Sans KR\',\'Malgun Gothic\',sans-serif!important}#pnote li.nfig .nfc{display:block;font-size:12.5px;color:#6b5a1e;font-weight:700;margin-top:2px}';document.head.appendChild(st);
function put(){var N=document.getElementById('pnote');if(!N||!window.SFIG)return;
 N.querySelectorAll('details.nt').forEach(function(d){var nn=d.querySelector('.nn');if(!nn)return;var k='S'+nn.textContent.trim(),F=SFIG[k];if(!F)return;var ul=d.querySelector('.nb ul');if(!ul||ul.dataset.sf)return;ul.dataset.sf=1;
  F.forEach(function(f){var lis=[].slice.call(ul.children),i=lis.findIndex(function(li){return li.classList.contains('sec')&&li.textContent.trim().indexOf(f[0])===0});if(i<0)return;var j=i+1;while(j<lis.length&&!lis[j].classList.contains('sec'))j++;
   var li=document.createElement('li');li.className='nfig';li.innerHTML=f[1]+'<span class="nfc">▲ '+f[2]+'</span>';ul.insertBefore(li,lis[j]||null)})})}
setInterval(function(){try{var c=window.__amgi&&__amgi.cur?__amgi.cur():null;if(c!=='S')return;if(!window.SFIG){if(!ld){ld=1;var s=document.createElement('script');s.src=SRC;s.onload=put;document.head.appendChild(s)}return}put()}catch(e){}},800);
}catch(e){console.log('amgi SFIG',e)}})();
