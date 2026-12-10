/*AMGI-PRFIX*/(function(){try{
var mob=/Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent)||(navigator.maxTouchPoints>1&&/Mac/.test(navigator.platform));
var inapp=/KAKAOTALK|NAVER|Instagram|FBAN|FBAV|Line\/|DaumApps|everytime|SamsungBrowser\/[0-6]\./i.test(navigator.userAgent);
document.addEventListener('click',function(ev){var b=ev.target.closest&&ev.target.closest('button.pr');if(!b||!mob||b.dataset.prgo)return;
 ev.preventDefault();ev.stopImmediatePropagation();
 if(inapp){alert('이 앱 안의 브라우저에서는 인쇄가 안 돼요.\n오른쪽 위 메뉴(⋮ 또는 공유)에서 \'다른 브라우저로 열기\'(크롬·사파리)를 누른 뒤 다시 인쇄 버튼을 눌러 주세요.');return}
 var html='',_o=window.open;
 window.open=function(){return{document:{open:function(){},write:function(s){html+=s},writeln:function(s){html+=s},close:function(){}},focus:function(){},print:function(){},close:function(){},addEventListener:function(){}}};
 try{b.dataset.prgo=1;b.click()}finally{delete b.dataset.prgo;window.open=_o}
 if(!html){return}
 html=html.replace(/(<\x62ody[^>]*>)/i,'$1<style>@media print{.noprint{display:none!important}}<\/style><div class="noprint" style="position:sticky;top:0;z-index:9;background:#2d4a78;color:#fff;padding:10px 12px;font:600 15px sans-serif;text-align:center">아래 [🖨 인쇄 · PDF 저장]을 누르고 프린터 또는 \'PDF로 저장\'을 고르세요<\/div>');
 var u=URL.createObjectURL(new Blob([html],{type:'text/html;charset=utf-8'}));
 var w=_o.call(window,u,'_blank');if(!w){location.href=u}
},true);
}catch(e){console.log('amgi prfix',e)}})();
