/*AMGI-MFIG*/(function(){try{
const st=document.createElement('style');st.textContent='.mfig{margin:4px 0 12px;text-align:center}.mfig svg{max-width:380px!important}.msfig{margin:10px 0 4px;border:1px dashed #d0302f;border-radius:8px;padding:6px;background:#fffafa}.msfig svg{max-width:360px!important}';document.head.appendChild(st);
const key=t=>{const M=window.MFIG;if(!M)return null;t=t.trim();if(t in M)return t;for(const k in M){if(t.endsWith(k))return k}return null};
const run=()=>{const p=document.getElementById('pquiz');if(!p)return;const h=p.querySelector('.qcard h3');if(!h)return;const k=key(h.textContent);if(k===null)return;const f=window.MFIG[k];
 if(f&&!p.querySelector('.mfig')){const d=document.createElement('div');d.className='mfig';d.innerHTML=f[0];h.after(d)}
 const e=document.getElementById('qx2');if(e&&e.style.display==='block'&&e.textContent.trim()&&!e.dataset.mf){e.dataset.mf='1';e.innerHTML=e.innerHTML.replace(/ → /g,'<br>→ ')+(f?'<div class="msfig">'+f[1]+'</div>':'')}};
const go=()=>{const p=document.getElementById('pquiz');if(!p){setTimeout(go,500);return}new MutationObserver(run).observe(p,{childList:true,subtree:true,attributes:true,attributeFilter:['style']});run()};go();
}catch(e){console.log('amgi mfig',e)}})();