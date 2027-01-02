/*AMGI-HEROHIST 첫 화면 한국사1 그림 돌려 보기. 첫 그림과 배치는 스킨의 <style id="amgi-herohist">가 먼저 그린다*/(function(){try{
if(window.__herohist)return;window.__herohist=1;
var B=(document.currentScript&&document.currentScript.src||'').replace(/herohist\.js.*$/,''),F=[1,2,3,5,6,7],N=F.length,GAP=6500;
function init(){var h=document.getElementById('hero');if(!h)return;
 var box=document.createElement('div');box.id='hhBox';
 var dots=document.createElement('div');dots.id='hhDots';
 var st=document.createElement('style');
 st.textContent='#amgi-home #hhBox{position:absolute;inset:0;overflow:hidden}#amgi-home #hhBox i{position:absolute;inset:0;background:center 30%/cover no-repeat;opacity:0;transform:scale(1.07);transition:opacity 1.6s,transform 8s linear}#amgi-home #hhBox i.on{opacity:1;transform:none}#amgi-home #hhDots{position:absolute;z-index:4;right:28px;bottom:26px;display:flex;gap:2px}#amgi-home #hhDots button{all:unset;cursor:pointer;padding:12px 4px}#amgi-home #hhDots button::before{content:"";display:block;width:26px;height:4px;border-radius:4px;background:#ffffff80;box-shadow:0 0 4px #0008}#amgi-home #hhDots button.on::before{background:#ffcf4a}#amgi-home #hhDots button:focus-visible{outline:2px solid #ffcf4a}@media(max-width:600px){#amgi-home #hhDots{right:0;left:0;top:0;bottom:auto;justify-content:center}#amgi-home #hhDots button{padding:9px 3px 12px}#amgi-home #hhDots button::before{width:24px;height:3px}}@media(prefers-reduced-motion:reduce){#amgi-home #hhBox i{transform:none;transition:opacity .3s}}';
 document.head.appendChild(st);
 var s=[],cur=-1,t=0,phone=function(){return innerWidth<=600};
 function load(i){var u='url('+B+(phone()?'m':'p')+F[i]+'.webp)';if(s[i].dataset.u!==u){s[i].dataset.u=u;s[i].style.backgroundImage=u;s[i].style.backgroundPosition=F[i]===2&&!phone()?'center top':''}}
 function go(i){i=(i+N)%N;load(i);if(cur>=0){s[cur].classList.remove('on');dots.children[cur].classList.remove('on')}cur=i;s[i].classList.add('on');dots.children[i].classList.add('on');clearTimeout(t);
  setTimeout(function(){load((i+1)%N)},1800);t=setTimeout(function next(){document.hidden?t=setTimeout(next,1500):go(cur+1)},GAP)}
 for(var i=0;i<N;i++){(function(i){var e=document.createElement('i');box.appendChild(e);s.push(e);var b=document.createElement('button');b.type='button';b.setAttribute('aria-label',(i+1)+'번째 그림');b.onclick=function(){go(i)};dots.appendChild(b)})(i)}
 h.insertBefore(box,h.firstChild);h.appendChild(dots);
 var x0=null;h.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});h.addEventListener('touchend',function(e){if(x0===null)return;var d=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(d)>60)go(cur+(d<0?1:-1))},{passive:true});
 addEventListener('resize',function(){load(cur)});go(0)}
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',init):init();
}catch(e){console.log('amgi HEROHIST',e)}})();
