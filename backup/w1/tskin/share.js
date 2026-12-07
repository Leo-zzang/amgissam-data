/* ---------- share (카톡 등) ---------- */
function toast(t){let el=$('amgiToast');if(!el){el=document.createElement('div');el.id='amgiToast';$('amgi-home').appendChild(el)}el.textContent=t;el.classList.add('on');clearTimeout(el._t);el._t=setTimeout(()=>el.classList.remove('on'),2600)}
async function shareSite(extra){const url='https://www.amgissam.com/';
 const text=(extra?extra+'\n\n':'')+'🎵 음악처럼 듣다 보면, 역사가 외워진다!\n중2 역사 · 고1 한국사 암기송 + 내용정리 + 20문제 + 오답노트 (무료)\n👉 '+url;
 if(navigator.share){try{await navigator.share({title:'암기쌤 - 노래로 외우는 역사',text,url});return}catch(e){if(e&&e.name==='AbortError')return}}
 try{await navigator.clipboard.writeText(text);toast('복사했어요! 카톡 대화창에 붙여 넣어 보내 주세요 📋')}catch(e){prompt('아래 내용을 복사해서 카톡에 붙여 넣어 주세요',text)}}
document.querySelectorAll('.js-share').forEach(b=>b.onclick=e=>{e.preventDefault();shareSite()});
