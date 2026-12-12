(function(){var st=document.createElement('style');st.textContent='.amfr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;font-size:.88em;line-height:1.12;margin:0 .12em}.amfr>span{display:block;padding:0 .12em;white-space:nowrap}.amfr>.d{border-top:1.2px solid currentColor}.amrd{position:relative;display:inline-block}.amrd::after{content:"";position:absolute;left:50%;top:-.02em;width:.2em;height:.2em;margin-left:-.1em;border-radius:50%;background:currentColor}';document.head.appendChild(st);
var T='(?:\\((?:[^()]|\\([^()]*\\))*\\)[²³]?|[0-9A-Za-zπ√.²³⁰¹⁴⁵⁶⁷⁸⁹′ⁿᵐ]+)';var RF=new RegExp('('+T+')\\/('+T+')','g');var D='̇';
function esc(s){return s.replace(/&/g,'&amp;').replace(/[<]/g,'&lt;').replace(/>/g,'&gt;')}
function strip(t){if(t.charAt(0)=='('&&t.charAt(t.length-1)==')'){var d=0,ok=true;for(var i=0;i<t.length-1;i++){if(t[i]=='(')d++;else if(t[i]==')'){d--;if(d==0){ok=false;break}}}if(ok)return t.slice(1,-1)}return t}
function fmt(s){var h=esc(s).replace(RF,function(m,a,b){if(/^[0-9]{4,}$/.test(a))return m;return '<span class="amfr"><span class="n">'+strip(a)+'<\/span><span class="d">'+strip(b)+'<\/span><\/span>'});return h.replace(/(.)̇/g,'<span class="amrd">$1<\/span>')}
function need(s){return s.indexOf(D)>=0||(s.indexOf('/')>=0&&RF.test(s))}
function isMath(){try{var c0=(typeof cur!=='undefined'&&typeof C!=='undefined')?C[cur]:null;return !!(c0&&c0.name==='수학')}catch(e){return false}}
function run(){if(!isMath())return;var root=document.getElementById('now');if(!root)return;
 var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),L=[],n;while(n=w.nextNode()){var p=n.parentNode;if(!p||p.closest('script,style,textarea,svg,.amfr,.amrd'))continue;RF.lastIndex=0;if(need(n.nodeValue))L.push(n)}
 L.forEach(function(t){RF.lastIndex=0;var sp=document.createElement('span');sp.className='amtx';sp.innerHTML=fmt(t.nodeValue);t.parentNode.replaceChild(sp,t)});
 root.querySelectorAll('svg text').forEach(function(t){var s=t.textContent;RF.lastIndex=0;if(!need(s)||t.querySelector('tspan'))return;var svg=t.ownerSVGElement;if(!svg)return;
  var x=parseFloat(t.getAttribute('x')),y=parseFloat(t.getAttribute('y')),fs=parseFloat(t.getAttribute('font-size'))||14,an=t.getAttribute('text-anchor')||'start',col=t.getAttribute('fill')||'#222',bw=t.getAttribute('font-weight');
  var W=240,H=fs*3,fo=document.createElementNS('http://www.w3.org/2000/svg','foreignObject');var fx=an=='middle'?x-W/2:(an=='end'?x-W:x);
  fo.setAttribute('x',fx);fo.setAttribute('y',y-fs*.35-H/2);fo.setAttribute('width',W);fo.setAttribute('height',H);fo.setAttribute('style','overflow:visible');
  var dv=document.createElement('div');dv.setAttribute('xmlns','http://www.w3.org/1999/xhtml');dv.style.cssText='height:'+H+'px;display:flex;align-items:center;justify-content:'+(an=='middle'?'center':(an=='end'?'flex-end':'flex-start'))+';font-size:'+fs+'px;color:'+col+';font-weight:'+(bw||'normal')+';white-space:nowrap;line-height:1.1;font-family:inherit';
  RF.lastIndex=0;dv.innerHTML=fmt(s);fo.appendChild(dv);t.parentNode.replaceChild(fo,t)})}
var tm=null;new MutationObserver(function(){if(tm)return;tm=setTimeout(function(){tm=null;try{run()}catch(e){console.log('amfmt',e)}},120)}).observe(document.body,{childList:true,subtree:true,characterData:true});setTimeout(run,800);})();
