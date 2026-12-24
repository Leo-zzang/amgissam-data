/* 옛한글(ㆍ·ㅿ·ㅸ 등 첫가끝 자모)이 든 글자만 옛한글 글꼴을 앞에 붙인다 */
if(!document.getElementById('amgiOldF')){var os=document.createElement('style');os.id='amgiOldF';os.textContent="@font-face{font-family:'AmgiOld';src:url('OLDURL') format('woff2');font-display:swap;unicode-range:U+1100-11FF,U+A960-A97F,U+D7B0-D7FF}";document.head.appendChild(os)}
var OLDR=/[\u1100-\u11ff\ua960-\ua97f\ud7b0-\ud7ff]/;
window.__amgiOld=function(root){var w=document.createTreeWalker(root,4),n;while(n=w.nextNode()){if(!OLDR.test(n.nodeValue))continue;var p=n.parentElement;if(!p||p.__old||/^(SCRIPT|STYLE)$/.test(p.tagName))continue;p.__old=1;p.style.setProperty('font-family',"'AmgiOld',"+getComputedStyle(p).fontFamily,'important')}};
