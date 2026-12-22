"""고1 통합사회2 보강 → 루트 데이터(tqd_o1.js, tqd_o2.js, sdx_so2.js)와 적용 스크립트(tskin/apply_so2.js)
사용: python3 mk_skin.py data / python3 mk_skin.py skin 커밋해시"""
import sys, os, json, subprocess
E = os.path.dirname(os.path.abspath(__file__)) + '/'; TS = E + '../tskin/'
if sys.argv[1] == 'data': subprocess.run([sys.executable, E + 'mk_so2.py'], check=True); sys.exit()
H = sys.argv[2]
# o2 요점 제목에 '고1 한국사'·'o09'로 잘못 나오던 이름표도 여기서 바로잡는다.
# 요점은 스킨이 SDX.o를 o1(앞 8단원)·o2(뒤 8단원)로 나눠 쓴다. 그림 모양(css)·글자 키우기는 HS2 블록이 이미 모든 과목에 적용한다.
FIG = r"""function addFig(){try{if(typeof cur==='undefined'||!/^o[12]$/.test(cur)||!window.SDX||!SDX.o||!window.EFIG)return;var p=document.getElementById('pnote');if(!p)return;var N=cur==='o1'?SDX.o.notes.slice(0,8):SDX.o.notes.slice(8);p.querySelectorAll('details.nt').forEach(function(d,i){if(d.dataset.efig||!N[i])return;d.dataset.efig=1;var ep=typeof C!=='undefined'&&C[cur]&&(C[cur].eps||[]).filter(function(e){return e.n===N[i][0]})[0];d.querySelectorAll('summary span,summary em').forEach(function(z){if(z.textContent==='고1 한국사')z.textContent=ep&&/^[ⅠⅡⅢⅣⅤⅥⅦⅧ]/.test(ep.u||'')?ep.u:'통합사회2';else if(z.className==='nn'&&/^o\d\d$/.test(z.textContent))z.textContent=z.textContent.slice(1)});var lis=[].slice.call(d.querySelectorAll('.nb li'));(EFIG[N[i][0]]||[]).forEach(function(f){var key=String(f[0]).replace(/^▶\s*/,'').trim();var at=lis.filter(function(li){return li.textContent.replace(/^▶\s*/,'').trim().indexOf(key)===0})[0];var x=document.createElement('li');x.className='efig';x.innerHTML=f[1]+'<div class="cap">'+(f[2]||'')+'</div>';if(at){var nx=at.nextElementSibling;while(nx&&!/^▶/.test(nx.textContent.trim())&&nx.className!=='efig')nx=nx.nextElementSibling;at.parentNode.insertBefore(x,nx||null)}else if(lis[0])lis[0].parentNode.appendChild(x)})})}catch(e){console.log('amgi so2 fig',e)}}var po=document.getElementById('pnote');if(po&&window.MutationObserver)new MutationObserver(function(){addFig()}).observe(po,{childList:true});"""
block = "/*AMGI-SO2*/(function(){try{" + FIG + "}catch(e){console.log('amgi SO2',e)}})();\n"
apply = r"""(()=>{const H='%s',EB=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakSO2=v;const c={};
c.sdx=0;if(v.indexOf('/sdx_so2.js')<0){v=v.replace(/<script[^>]*amgissam-data@[0-9a-f]{40}\/sdx8\.js[^>]*><\/script>/,t=>{c.sdx=1;return t+'\n'+t.replace(/@[0-9a-f]{40}\/sdx8\.js(\?[^"']*)?/,'@'+H+'/sdx_so2.js')})}else v=v.replace(/@[0-9a-f]{40}\/sdx_so2\.js/,()=>{c.sdx=2;return '@'+H+'/sdx_so2.js'});
c.tq=[];for(const k of ['o1','o2'])v=v.replace(new RegExp('amgissam-data@[0-9a-f]{7,40}(/tqd_'+k+'\\.js)','g'),(t,a)=>{c.tq.push(k);return 'amgissam-data@'+H+a});
c.blk=0;if(v.indexOf('/*AMGI-SO2*/')>=0)v=v.replace(/\/\*AMGI-SO2\*\/.*\n/,()=>{c.blk=2;return EB});else v=v.replace('/*AMGI-HOOK*/',()=>{c.blk=1;return EB+'/*AMGI-HOOK*/'});
window.__ok=v;return JSON.stringify({c,len:v.length});})()
""" % (H, json.dumps(block, ensure_ascii=True))
open(TS + 'apply_so2.js', 'w').write(apply); print(len(block), len(apply))
