
/*AMGI-HARD*/(function(){const m=$('modes');if(!m)return;const q=m.querySelector('[data-m="quiz"]');const b=document.createElement('button');b.type='button';b.dataset.m='hard';b.innerHTML='<i>★</i>심화문제';b.hidden=true;q.after(b);
b.onclick=function(e){e.stopImmediatePropagation();const f=HARD[cur];if(f){window.open(IMGBASE+f,'_blank')}else{b.innerHTML='<i>★</i>준비 중이에요';setTimeout(()=>{b.innerHTML='<i>★</i>심화문제'},1800)}};
setInterval(()=>{const on=(typeof cur!=='undefined')&&(cur in HARD);if(b.hidden===on){b.hidden=!on;m.classList.toggle('m5',on)}},600);})();
