import re
S='/mnt/project-files/periodic_song/element_cards/site/'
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
css+="\n#x{background:#24306a;margin-left:4px}"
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
 if(!document.getElementById('elcardFont')){{const l=document.createElement('link');l.id='elcardFont';l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Nanum+Gothic:wght@700;800&display=swap';document.head.appendChild(l)}}
 host=document.createElement('div');host.id='elcard';R=host.attachShadow({{mode:'open'}});
 R.innerHTML='<style>'+CSS+'</style><div class="root">'+HTML+'</div>';
 document.body.appendChild(host);host.style.setProperty('display','block','important');
 run();R.getElementById('x').onclick=close}}
 old=document.documentElement.style.overflow;document.documentElement.style.overflow='hidden'}}
function run(){{{js}}}
/* 메뉴 버튼줄(#modes) 바로 아래에 버튼 넣기: 고1 통합과학 N1, 중2 과학 SC1·SC2 (어느 메뉴에서나 보임, 문제 푸는 중에는 숨김) */
const KEYS=['N1','SC1','SC2'];
function put(){{const p=document.getElementById('modes');if(!p)return;let k=null;try{{k=window.__amgi.cur()}}catch(e){{}}
 const b=document.getElementById('elcardBtn'),on=KEYS.indexOf(k)>=0&&p.offsetParent!==null;
 if(!on){{if(b)b.remove();return}}
 if(b&&b.previousElementSibling===p)return;if(b)b.remove();
 const n=document.createElement('button');n.id='elcardBtn';n.type='button';
 n.style.cssText='display:flex;align-items:center;gap:14px;width:100%;margin:12px 0 16px;padding:10px 14px;border:2px solid #ffd24a;border-radius:16px;background:#111a3a;color:#fff;text-align:left;cursor:pointer;font:inherit;overflow:hidden';
 n.innerHTML=[2,8,10,19].map(i=>'<img alt="" src="'+BASE+'img/'+i+'.jpg" style="width:44px;height:58px;object-fit:cover;border-radius:8px;flex:none;margin:0 -8px 0 0">').join('')+'<span style="padding-left:8px;line-height:1.4"><b style="display:block;font-size:18px;color:#ffd24a">원소 영웅 카드</b><span style="font-size:14px;color:#e4e9ff">원소 1~20번을 카드로 외우고 맞혀 보세요</span></span>';
 n.onclick=open;p.after(n)}}
function init(){{put();const p=document.getElementById('modes');if(p)new MutationObserver(put).observe(p,{{attributes:true,childList:true}});
 document.addEventListener('click',()=>{{setTimeout(put,60);setTimeout(put,600)}},true)}}
window.__elcard={{open:open,close:close}};
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',init):init();
}}catch(e){{console.log('amgi ELCARD',e)}}}})();
'''
open('/home/user/amgissam-data/elcard/elcard.js','w').write(out)
