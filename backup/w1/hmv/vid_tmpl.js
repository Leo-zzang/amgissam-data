/*AMGI-VID*/
/* 중등 수학: 핵심요점정리 자리를 '동영상 강의'로 바꿈(형님 2026-12-13 "개념정리 다 없애고 동영상 강의, 화면 최대한 크게").
   VID[과목키][단원번호] = [[영상ID, 제목, 채널], ...]. 과목키가 VID에 있으면 그 과목은 영상만 보임(개념 글·그림 숨김). */
(function(){
  var CH={hun:['수학 훈련소','https://www.youtube.com/@%EC%88%98%ED%95%99%ED%9B%88%EB%A0%A8%EC%86%8C'],
          gar:['보고가람','https://www.youtube.com/@kkaramiii'],
          ebs:['EBS 중학프리미엄','https://www.youtube.com/@ebs6255'],
          ebl:['EBS Learning','https://www.youtube.com/@EBSLearning'],
          ebsi:['EBSi','https://www.youtube.com/@EBS_i'],
          sel:['설레는 수학','https://www.youtube.com/@1200math']};
  /* 문제 없이 영상만 있는 과목(고등 수학 Q1~Q4): 다른 메뉴·'문제 풀기' 숨김 */
  var VONLY=__VONLY__;
  var VID=__VID__;
  window.__amgiVID=VID;
  var css=
'#pnote .amvid{max-width:none;margin:4px 0 14px!important;padding:12px!important;border:1.5px solid #c9a227;border-radius:14px;background:#fffdf6;box-shadow:0 3px 10px rgba(0,0,0,.08)}'+
'#pnote .amvid .vp{position:relative;width:100%;max-width:calc((100vh - 120px)*16/9);margin:0 auto;aspect-ratio:16/9;border-radius:10px;overflow:hidden;background:#000;cursor:pointer}'+
'#pnote .amvid .vp img{width:100%;height:100%;object-fit:cover;display:block;opacity:.92}'+
'#pnote .amvid .vp .pl{position:absolute;left:50%;top:50%;width:76px;height:54px;margin:-27px 0 0 -38px;border-radius:14px;background:#e62117;box-shadow:0 2px 8px rgba(0,0,0,.4)}'+
'#pnote .amvid .vp .pl:after{content:"";position:absolute;left:30px;top:16px;border-style:solid;border-width:11px 0 11px 19px;border-color:transparent transparent transparent #fff}'+
'#pnote .amvid .vp iframe{position:absolute;inset:0;width:100%;height:100%;border:0}'+
'#pnote .amvid .vn{margin:10px 0 0!important;font-size:16px;font-weight:700;color:#222}'+
'#pnote .amvid .vc{margin:3px 0 0!important;font-size:12px;color:#777}#pnote .amvid .vc a{color:#777}'+
'#pnote .amvid .vl{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}'+
'#pnote .amvid .vl button{font:inherit;font-size:13px;padding:7px 12px!important;margin:0!important;border-radius:18px;border:1px solid #c9a227;background:#fff;color:#333;cursor:pointer;text-align:left}'+
'#pnote .amvid .vl button.on{background:#3f5f95;border-color:#3f5f95;color:#fff}'+
'#pnote.amvidm .nb>*:not(.amvid):not(.nact){display:none!important}'+
'#pnote.amvidm [class^=amstar],#pnote.amvidm .amstarMX,#pnote.amvidm .ptop .pr,#pnote.amvidm summary .nh small{display:none!important}'+
'body.amvidb .modes button[data-m=note]{-webkit-text-fill-color:transparent}body.amvidb .modes button[data-m=note] i{-webkit-text-fill-color:currentColor}body.amvidb .modes button[data-m=note]::after{content:"동영상 강의";position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center;-webkit-text-fill-color:currentColor;pointer-events:none}'+
'#amgi-home #pnote.amvidm,#amgi-home #pnote.amvidm *:not(i),#amgi-home #pnote.amvidm .nt summary::after,#pnote.amvidm,#pnote.amvidm *:not(i){font-family:"Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif!important;letter-spacing:-.01em}'+
'#amgi-home #pnote.amvidm summary .nh b{font-size:21px!important;font-weight:700!important;color:#1d2b4a!important;line-height:1.4!important}#amgi-home #pnote.amvidm summary .nn{font-size:15px!important;font-weight:700!important}#amgi-home #pnote.amvidm summary .nh em{font-size:11px!important;font-weight:500!important;font-style:normal!important}#amgi-home #pnote.amvidm .ptop b{font-weight:700!important}'+
'#amgi-home #pnote .amvid .vn{font-size:16px!important;font-weight:700!important;color:#1d2b4a!important}#amgi-home #pnote .amvid .vl button{font-size:13px!important;font-weight:500!important}#amgi-home #pnote.amvidm .nact button{font-size:14px!important;font-weight:700!important}'+
'body.amvido #modes button:not([data-m=note]){display:none!important}body.amvido #pnote .nact button[data-qu]{display:none!important}body.amvido #pnote .nact::after{content:"이 단원 문제는 준비 중이에요";font-size:13px;color:#888}'+
  '@media(max-width:640px){#amgi-home #pnote.amvidm details.nt .nb,#pnote.amvidm details.nt .nb{padding-left:0!important;padding-right:0!important}#pnote .amvid{padding:8px 0 10px!important;border-left:0!important;border-right:0!important;border-radius:0!important;box-shadow:none!important}#pnote .amvid .vp{border-radius:0!important;max-width:none!important}#pnote .amvid .vn,#pnote .amvid .vc,#pnote .amvid .vl{padding:0 10px}}';
  var st=document.getElementById('amvidcss');
  if(!st){st=document.createElement('style');st.id='amvidcss';document.head.appendChild(st);}
  st.textContent=css;
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function show(box,v,play){
    var vp=box.querySelector('.vp'),c=CH[v[2]]||CH.gar;
    vp.innerHTML=play
      ?'<iframe src="https://www.youtube-nocookie.com/embed/'+v[0]+'?autoplay=1&rel=0&playsinline=1" title="'+esc(v[1])+'" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>'
      :'<img loading="lazy" alt="'+esc(v[1])+'" src="https://i.ytimg.com/vi/'+v[0]+'/hqdefault.jpg"><span class="pl"></span>';
    vp.onclick=play?null:function(){show(box,v,true)};
    box.querySelector('.vn').textContent=v[1];
    box.querySelector('.vc').innerHTML='강의: <a href="'+c[1]+'" target="_blank" rel="noopener">'+esc(c[0])+'</a> · 유튜브 퍼가기';
  }
  function build(list){
    var box=document.createElement('div');box.className='amvid';
    box.innerHTML='<div class="vp"></div><div class="vn"></div><div class="vc"></div>'+
      (list.length>1?'<div class="vl">'+list.map(function(v,i){return '<button type="button" data-i="'+i+'"'+(i?'':' class="on"')+'>'+(i+1)+'. '+esc(v[1])+'</button>'}).join('')+'</div>':'');
    show(box,list[0],false);
    box.querySelectorAll('.vl button').forEach(function(b){b.onclick=function(){
      box.querySelectorAll('.vl button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');
      show(box,list[+b.dataset.i],true);
      var vp=box.querySelector('.vp'),r=vp.getBoundingClientRect();
      if(r.top<0||r.top>innerHeight*0.5)window.scrollTo({top:scrollY+r.top-(window.__amgiTop||60),behavior:'smooth'});}});
    return box;
  }
  var lastKey=null;
  function label(on){
    document.body.classList.toggle('amvidb',!!on);
    var p=document.getElementById('pnote'),t=p&&p.querySelector('.ptop b'),s=p&&p.querySelector('.ptop span');
    var T='동영상 강의',U='단원을 눌러 강의를 보세요 · 아래 버튼으로 다음 강의';
    if(t){if(t.textContent!==T)t.dataset.o=t.textContent;if(on&&t.textContent!==T)t.textContent=T;else if(!on&&t.textContent===T&&t.dataset.o)t.textContent=t.dataset.o;}
    if(s){if(s.textContent!==U)s.dataset.o=s.textContent;if(on&&s.textContent!==U)s.textContent=U;else if(!on&&s.textContent===U&&s.dataset.o)s.textContent=s.dataset.o;}
    if(on&&p)p.querySelectorAll('summary .nh b').forEach(function(x){var v=x.textContent;if(/ · 공식·개념 정리$/.test(v))x.textContent=v.replace(/ · 공식·개념 정리$/,'');});
  }
  function run(){
    var p=document.getElementById('pnote');if(!p)return;
    var key=window.__amgi&&__amgi.cur?__amgi.cur():null,m=VID[key];
    p.classList.toggle('amvidm',!!m);label(!!m);
    var vo=VONLY.indexOf(key)>=0;document.body.classList.toggle('amvido',vo);
    if(vo){var md=document.getElementById('modes'),on=md&&md.querySelector('button.on'),nb0=md&&md.querySelector('button[data-m=note]');if(on&&nb0&&on!==nb0)nb0.click();}
    if(!m)return;
    var added=false;
    p.querySelectorAll('details.nt').forEach(function(d){
      var nn=d.querySelector('summary .nn'),nb=d.querySelector('.nb');
      if(!nn||!nb)return;
      var old=nb.querySelector('.amvid');
      if(old&&old.dataset.k===key)return;
      if(old)old.remove();
      var list=m[nn.textContent.trim()];
      if(list&&list.length){var b=build(list);b.dataset.k=key;nb.insertBefore(b,nb.firstChild);added=true;}
    });
    var nw=key!==lastKey;lastKey=key;
    if(nw||added){var d0=p.querySelector('details.nt');if(d0&&!p.querySelector('details.nt[open]'))d0.open=true;}
  }
  var p=document.getElementById('pnote');
  if(p&&window.MutationObserver){new MutationObserver(function(){run()}).observe(p,{childList:true});}
  setInterval(function(){var k=window.__amgi&&__amgi.cur?__amgi.cur():null;if(k!==lastKey)run();else label(!!VID[k]);},500);
  run();
})();
