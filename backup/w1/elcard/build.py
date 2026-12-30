import re
S='/home/user/amgissam-data/backup/w1/elcard/'
h=open(S+'index.html').read(); d=open(S+'data.js').read().split("if(typeof module")[0]
css=re.search(r'<style>(.*?)</style>',h,re.S).group(1)
body=re.search(r'<main>.*?</main>',h,re.S).group(0)
js=re.search(r'<script>\{(.*)\}</script>',h,re.S).group(1)
def r(a,b):
    global js
    assert js.count(a)>=1,a; js=js.replace(a,b)
r("const $=i=>document.getElementById(i)","const $=i=>R.getElementById(i)")
r('src="img/','src="${BASE}img/')
r("addEventListener('keydown',e=>{if(mode!=='L')return;","window.addEventListener('keydown',e=>{if(host.hidden)return;if(e.key==='Escape')return close();if(mode!=='L')return;")
i=js.index("const start=d=>"); js=js[:i]+"learn();\n"
css=css.replace("body{margin:0;",".root{position:absolute;inset:0;overflow-y:auto;overscroll-behavior:contain;")
body=body.replace('</div></header>','<button id="x">닫기</button></div></header>')
css=css.replace('url(img/','url(${BASE}img/').replace(' center/cover fixed',' center/cover')
css+="\n#x{background:#dff3fb;margin-left:4px}"
css=css.replace(".root{",":host{all:initial;position:fixed;inset:0;z-index:2147483000}:host([hidden]){display:none!important}\n.root{",1)
out=f'''/*AMGI-ELCARD 원소 영웅 카드: backup/w1/elcard/build.py가 만든 파일*/(function(){{try{{
if(window.__elcard)return;
const BASE=(document.currentScript&&document.currentScript.src||'').replace(/elcard\\.js.*$/,'');
{d}
const CSS=`{css}`;
const HTML=`{body}`;
let host=null,R=null,old='';
function close(){{host.hidden=true;document.documentElement.style.overflow=old}}
function open(){{
 if(host){{host.hidden=false}}else{{
 if(!document.getElementById('elcardFont')){{const l=document.createElement('link');l.id='elcardFont';l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Jua&display=swap';document.head.appendChild(l)}}
 host=document.createElement('div');host.id='elcard';R=host.attachShadow({{mode:'open'}});
 R.innerHTML='<style>'+CSS+'</style><div class="root">'+HTML+'</div>';
 document.body.appendChild(host);host.style.setProperty('display','block','important');
 run();R.getElementById('x').onclick=close}}
 old=document.documentElement.style.overflow;document.documentElement.style.overflow='hidden'}}
function run(){{{js}}}
/* 메뉴 버튼줄(#modes) 안에 '영웅카드' 버튼 넣기: 고1 통합과학 N1, 중2 과학 SC1·SC2. 스킨이 button 개수를 세므로 div로 만든다 */
const KEYS=['N1','SC1','SC2'];
function put(){{const p=document.getElementById('modes');if(!p)return;let k=null;try{{k=window.__amgi.cur()}}catch(e){{}}
 let b=document.getElementById('elcardBtn');const cols=v=>{{if(p.style.gridTemplateColumns!==v){{if(v)p.style.setProperty('grid-template-columns',v,'important');else p.style.removeProperty('grid-template-columns')}}}};
 if(KEYS.indexOf(k)<0){{if(b){{b.remove();cols('')}}return}}
 if(!b){{b=document.createElement('div');b.id='elcardBtn';b.tabIndex=0;b.setAttribute('role','button');b.setAttribute('aria-label','원소 영웅 카드 열기');
  b.style.cssText='position:relative;display:flex;align-items:center;justify-content:center;gap:8px;min-width:0;min-height:44px;box-sizing:border-box;padding:4px 6px;border:2px solid #ffd24a;border-radius:14px;background:#1593b5 url('+BASE+'img/water.jpg) center/cover;color:#fff;cursor:pointer;overflow:hidden;white-space:nowrap;line-height:1.1;text-shadow:0 2px 0 #00385f,0 0 6px #00385f,0 0 3px #00385f';
  b.innerHTML='<img alt="" src="'+BASE+'img/10.jpg" style="width:34px;height:34px;object-fit:cover;object-position:50% 20%;border-radius:50%;border:2px solid #fff;flex:none"><span>영웅카드</span>';
  const go=e=>{{e.stopPropagation();e.preventDefault();open()}};b.onclick=go;b.onkeydown=e=>{{if(e.key==='Enter'||e.key===' ')go(e)}}}}
 if(b.parentNode!==p)p.appendChild(b);
 const n=[...p.children].filter(x=>x!==b&&x.offsetParent!==null).length+1,phone=innerWidth<700;if(n<2)return;
 cols(phone?(n>6?'repeat(4, minmax(0px, 1fr))':'repeat(3, minmax(0px, 1fr))'):'repeat('+n+', minmax(0px, 1fr))');
 const sp=phone&&n===7?'span 2':phone&&n===5?'span 2':'auto',fs="400 "+(phone?17:22)+"px Jua, sans-serif";
 if(b.dataset.v!==sp+fs){{b.dataset.v=sp+fs;b.style.gridColumn=sp;b.style.font=fs}}}}
/* 과학 첫 화면(핵심요점정리)에 주기율송·화학결합송 바로 듣기: 고1 통합과학 N1, 중2 1학기 2회 과학 SC2 */
const SONGKEYS=['N1','SC2'],SONGS=[['QXg2m7-oUH4','주기율송','원소 1~20번'],['mz4sp1SqkEc','화학결합송','이온결합·공유결합']];
function songs(){{const p=document.getElementById('modes');if(!p)return;let k=null;try{{k=window.__amgi.cur()}}catch(e){{}}
 let b=document.getElementById('elSongs');const note=document.getElementById('pnote');
 const show=SONGKEYS.indexOf(k)>=0&&p.offsetParent!==null&&note&&note.offsetParent!==null;
 if(!show){{if(b)b.style.setProperty('display','none','important');return}}
 if(!b){{b=document.createElement('div');b.id='elSongs';
  const st=document.createElement('style');st.textContent='#elSongs{{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:0 0 22px!important}}#elSongs a{{display:flex;align-items:center;gap:18px;min-width:0;padding:8px;box-sizing:border-box;border:3px solid #fff;border-radius:18px;background:#1593b5 url('+BASE+'img/water.jpg) center/cover;color:#fff;text-decoration:none;font-family:Jua,sans-serif;font-weight:400;text-shadow:0 2px 0 #00385f,0 0 6px #00385f,0 0 3px #00385f;cursor:pointer}}#elSongs a:hover,#elSongs a:focus-visible{{border-color:#ffd24a}}#elSongs img{{display:block;width:46%;max-width:250px;aspect-ratio:16/9;object-fit:cover;border-radius:11px;flex:none}}#elSongs span{{display:block;min-width:0;line-height:1.2}}#elSongs b{{display:block;font-weight:400;font-size:28px}}#elSongs i{{display:block;font-style:normal;font-size:17px;margin:3px 0 9px}}#elSongs u{{display:inline-block;text-decoration:none;text-shadow:none;background:#ffd24a;color:#0b2a4a;border-radius:999px;padding:7px 15px;font-size:17px}}@media(max-width:699px){{#elSongs{{gap:8px;margin-bottom:16px!important}}#elSongs a{{flex-direction:column;align-items:stretch;gap:7px;padding:5px 5px 9px;border-width:2px;border-radius:14px;text-align:center}}#elSongs img{{width:100%;max-width:none;border-radius:9px}}#elSongs b{{font-size:21px}}#elSongs i{{font-size:14px;margin:1px 0 6px}}#elSongs u{{font-size:15px;padding:6px 13px}}}}';document.head.appendChild(st);
  b.innerHTML=SONGS.map(s=>'<a href="https://www.youtube.com/watch?v='+s[0]+'" target="_blank" rel="noopener" data-v="'+s[0]+'"><img alt="" src="https://i.ytimg.com/vi/'+s[0]+'/mqdefault.jpg"><span><b>'+s[1]+'</b><i>'+s[2]+'</i><u>▶ 바로 듣기</u></span></a>').join('');
  /* 암기송 목록의 '전체 듣기'를 대신 눌러 홈페이지 안에서 재생한다. 목록에 없으면 유튜브로 간다 */
  b.onclick=e=>{{const a=e.target.closest('a');if(!a)return;let x=document.querySelector('#psong img[src*="/'+a.dataset.v+'/"]'),f=null;while(x&&x.id!=='psong'&&!f){{x=x.parentElement;f=x&&x.id!=='psong'&&x.querySelector('button.full')}}if(f){{e.preventDefault();f.click()}}}}}}
 if(p.nextElementSibling!==b)p.after(b);
 if(b.style.display!=='grid')b.style.setProperty('display','grid','important')}}
const tick=()=>{{put();songs()}};
function font(){{if(document.getElementById('elcardFont'))return;const l=document.createElement('link');l.id='elcardFont';l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Jua&display=swap';document.head.appendChild(l)}}
function init(){{font();tick();const p=document.getElementById('modes');if(p)new MutationObserver(tick).observe(p,{{attributes:true,childList:true}});
 document.addEventListener('click',()=>{{setTimeout(tick,60);setTimeout(tick,600)}},true);addEventListener('resize',tick)}}
window.__elcard={{open:open,close:close}};
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',init):init();
}}catch(e){{console.log('amgi ELCARD',e)}}}})();
'''
open('/home/user/amgissam-data/elcard/elcard.js','w').write(out)
