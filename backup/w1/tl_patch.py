import sys
CSS='''<style>
#yr{display:none!important}
#tl{position:absolute;top:34px;left:40px;width:62%;height:96px;overflow:hidden;z-index:6;pointer-events:none}
#tl .in{position:absolute;left:0;top:0;height:100%;display:flex;align-items:center;gap:0;white-space:nowrap;transition:none}
#tl .c{display:flex;align-items:center;justify-content:center;height:58px;padding:0 18px;border-radius:12px;background:rgba(8,14,32,.42);border:2px solid rgba(255,216,77,.55);backdrop-filter:blur(3px);color:rgba(255,226,140,.85);font:900 32px 'Noto Sans KR',sans-serif;letter-spacing:1px;text-shadow:0 2px 4px rgba(0,0,0,.6);transform-origin:left center}
#tl .c.now{height:84px;padding:0 26px;font-size:56px;color:#FFD84D;background:rgba(8,14,32,.55);border:3px solid #FFD84D;box-shadow:0 6px 18px rgba(0,0,0,.35)}
#tl .a{width:34px;height:4px;background:rgba(255,216,77,.7);position:relative;flex:none}
#tl .a::after{content:"";position:absolute;right:-2px;top:-6px;border:8px solid transparent;border-left:11px solid rgba(255,216,77,.85);border-right:0}
.V #tl{top:120px;left:30px;width:92%;height:110px}
</style>'''
JS_INIT='''const TLY=[];C.scenes.forEach(s=>{if(s.yr&&(!TLY.length||TLY[TLY.length-1].y!==s.yr))TLY.push({y:s.yr,t0:s.t0})});
(function(){const d=document.createElement('div');d.id='tl';d.innerHTML='<div class="in"></div>';document.body.appendChild(d)})();let lastTL=-2;
function tlRender(t){const tl=document.getElementById('tl'),inn=tl.querySelector('.in');let n=0;TLY.forEach((e,k)=>{if(t>=e.t0)n=k+1});
 if(n!==lastTL){inn.innerHTML=TLY.slice(0,n).map((e,k)=>(k?'<span class="a"></span>':'')+'<span class="c'+(k===n-1?' now':'')+'">'+e.y+'</span>').join('');lastTL=n}
 const W=tl.clientWidth,S=inn.scrollWidth;inn.style.left=(S>W?W-S:0)+'px';
 const now=inn.querySelector('.now');if(now){const q=cl((t-TLY[n-1].t0)/0.6);now.style.transform='scale('+(0.6+0.4*back(q))+')';now.style.opacity=cl(q*2)}
 tl.style.opacity=n?1:0}
'''
for f in sys.argv[1:]:
    s=open(f).read()
    if 'tlRender' in s: print(f,'already');continue
    s=s.replace('</head>',CSS+'</head>',1) if '</head>' in s else CSS+s
    s=s.replace('window.render=function(t){',JS_INIT+'window.render=function(t){',1)
    s=s.replace("document.getElementById('bar').style.width",'tlRender(t);document.getElementById(\'bar\').style.width',1)
    assert s.count('tlRender(t);')==1,f
    open(f,'w').write(s);print(f,'ok')
