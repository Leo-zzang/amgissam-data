/*AMGI-VID*/
/* 수학 동영상 강의: 핵심요점정리 단원 펼침 안 맨 위에 유튜브 퍼가기 영상.
   VID[과목키][단원번호] = [[영상ID, 제목, 채널, 채널주소, 길이], ...]
   첫 영상이 큰 화면, 나머지는 아래 버튼으로 바꿔 봄. 누르기 전엔 썸네일만(빠른 로딩). */
(function(){
  var CH={hun:['수학 훈련소','https://www.youtube.com/@%EC%88%98%ED%95%99%ED%9B%88%EB%A0%A8%EC%86%8C'],
          gar:['보고가람','https://www.youtube.com/@kkaramiii'],
          ebs:['EBS 중학프리미엄','https://www.youtube.com/@ebs6255']};
  var VID={
    MB1:{'01':[['HGk4rbhoe0o','점, 선, 면','hun','28:57'],
               ['8xne9yOUwbw','각','hun','30:35'],
               ['dDvUgJ1GRzw','기본 도형 한 번에 정리','gar','33:10']]}
    ,MB2:{'07':[['0J9FD8o04yI','다면체','hun',''],
               ['fmQw1y5zXeU','정다면체','hun',''],
               ['VJarRodlH78','다면체와 회전체 한 번에 정리','gar',''],
               ['i_7LavMC664','주사위에 숨겨진 수학 (정다면체, 5분)','ebs',''],
               ['Vx1Pe52-47o','축구공에 숨은 수학 (5분)','ebs','']]}
  };
  window.__amgiVID=VID;
  if(!document.getElementById('amvidcss')){
    var st=document.createElement('style');st.id='amvidcss';
    st.textContent=
'.amvid{max-width:760px;margin:4px 0 16px;padding:14px;border:1.5px solid #c9a227;border-radius:14px;background:#fffdf6;box-shadow:0 3px 10px rgba(0,0,0,.08)}'+
'.amvid .vt{display:flex;align-items:center;gap:6px;font-weight:800;font-size:16px;color:#3f5f95;margin-bottom:10px}'+
'.amvid .vt small{font-weight:400;font-size:12px;color:#888;margin-left:auto}'+
'.amvid .vp{position:relative;width:100%;aspect-ratio:16/9;border-radius:10px;overflow:hidden;background:#000;cursor:pointer}'+
'.amvid .vp img{width:100%;height:100%;object-fit:cover;display:block;opacity:.92}'+
'.amvid .vp .pl{position:absolute;left:50%;top:50%;width:68px;height:48px;margin:-24px 0 0 -34px;border-radius:12px;background:#e62117;box-shadow:0 2px 8px rgba(0,0,0,.4)}'+
'.amvid .vp .pl:after{content:"";position:absolute;left:27px;top:14px;border-style:solid;border-width:10px 0 10px 17px;border-color:transparent transparent transparent #fff}'+
'.amvid .vp iframe{position:absolute;inset:0;width:100%;height:100%;border:0}'+
'.amvid .vn{margin-top:8px;font-size:15px;font-weight:700;color:#222}'+
'.amvid .vc{font-size:12px;color:#777;margin-top:2px}.amvid .vc a{color:#777}'+
'.amvid .vl{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}'+
'.amvid .vl button{font:inherit;font-size:13px;padding:6px 10px;border-radius:18px;border:1px solid #c9a227;background:#fff;color:#333;cursor:pointer}'+
'.amvid .vl button.on{background:#3f5f95;border-color:#3f5f95;color:#fff}'+
'#pnote .amvid{padding:14px 14px 12px!important;margin:6px 0 18px!important}#pnote .amvid .vl button{padding:7px 12px!important;margin:0!important}#pnote .amvid .vn{margin:10px 0 0!important}#pnote .amvid .vc{margin:3px 0 0!important}#pnote .amvid .vt{margin:0 0 10px!important}';
    document.head.appendChild(st);
  }
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function show(box,v,play){
    var vp=box.querySelector('.vp'),c=CH[v[2]];
    vp.innerHTML=play
      ?'<iframe src="https://www.youtube-nocookie.com/embed/'+v[0]+'?autoplay=1&rel=0" title="'+esc(v[1])+'" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>'
      :'<img loading="lazy" alt="'+esc(v[1])+'" src="https://i.ytimg.com/vi/'+v[0]+'/hqdefault.jpg"><span class="pl"></span>';
    vp.onclick=play?null:function(){show(box,v,true)};
    box.querySelector('.vn').textContent=v[1]+(v[3]?' ('+v[3]+')':'');
    box.querySelector('.vc').innerHTML='강의: <a href="'+c[1]+'" target="_blank" rel="noopener">'+esc(c[0])+'</a> · 유튜브 퍼가기';
  }
  function build(list){
    var box=document.createElement('div');box.className='amvid';
    box.innerHTML='<div class="vt">🎬 동영상 강의<small>'+list.length+'편</small></div><div class="vp"></div><div class="vn"></div><div class="vc"></div>'+
      (list.length>1?'<div class="vl">'+list.map(function(v,i){return '<button type="button" data-i="'+i+'"'+(i?'':' class="on"')+'>'+(i+1)+'. '+esc(v[1])+'</button>'}).join('')+'</div>':'');
    show(box,list[0],false);
    box.querySelectorAll('.vl button').forEach(function(b){b.onclick=function(){
      box.querySelectorAll('.vl button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');
      show(box,list[+b.dataset.i],true);}});
    return box;
  }
  function run(){
    var p=document.getElementById('pnote');if(!p)return;
    var key=window.__amgi&&__amgi.cur?__amgi.cur():null,m=VID[key];if(!m)return;
    p.querySelectorAll('details.nt').forEach(function(d){
      var nn=d.querySelector('summary .nn'),nb=d.querySelector('.nb');
      if(!nn||!nb||nb.querySelector('.amvid'))return;
      var list=m[nn.textContent.trim()];if(list&&list.length)nb.insertBefore(build(list),nb.firstChild);
    });
  }
  var p=document.getElementById('pnote');
  if(p&&window.MutationObserver){new MutationObserver(function(){run()}).observe(p,{childList:true,subtree:false});}
  run();
})();
