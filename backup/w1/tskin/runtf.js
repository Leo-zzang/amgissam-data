
function tf(v,H){
 const i=v.indexOf('const LY=')+9,j=v.indexOf(';\nfunction lyKey',i);
 const LY=JSON.parse(v.slice(i,j));for(const k in H)LY[k]=H[k];
 let s=JSON.stringify(LY).replace(/<\//g,'<\\/');v=v.slice(0,i)+s+v.slice(j);
 v=v.split('핵심 내용정리').join('핵심요점정리').split('내용정리').join('핵심요점정리');
 const a='<b>가사 빈칸 채우기<\\/b><span>노래를 떠올리며 빈칸을 맞혀 보세요.';
 const r={a:v.includes(a)};
 v=v.replace(a,"<b>${cur==='h'?'핵심요점정리 빈칸 채우기':'가사 빈칸 채우기'}<\\/b><span>${cur==='h'?'요점정리를 떠올리며':'노래를 떠올리며'} 빈칸을 맞혀 보세요.");
 const b="function renderLyric(){const c=C[cur],p=$('plyric');";r.b=v.includes(b);
 v=v.replace(b,b+"{const mb=document.querySelector('#modes [data-m=\"lyric\"]');if(mb)mb.innerHTML='<i>3<\\/i>'+(cur==='h'?'📝 요점 빈칸':'🎤 가사 빈칸')}");
 const k='#amgi-home #qnext[hidden]{display:none}';r.c=v.includes(k);v=v.replace(k,k+'\n@media(max-width:700px){#amgi-home .modes button{white-space:nowrap!important;font-size:12.5px!important;padding:13px 2px!important;letter-spacing:-.03em}}');
 return [v,r];
}
const fs=require('fs');const H=JSON.parse(fs.readFileSync('h1_blank.json','utf8'));const [v,r]=tf(fs.readFileSync('block6.html','utf8'),H);fs.writeFileSync('block6.html',v);console.log(JSON.stringify(r),v.length)
