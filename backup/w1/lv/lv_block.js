/*AMGI-LV*/(function(){try{
// 문제 단계: b=자나기(자주 나오는 기출) e=만틀기(많이 틀리는 기출) h=고기(고난도 기출)
// q.lv('j'|'m'|'g')가 있으면 그대로, 없으면 빈출 별·함정 유형·원래 단계로 분류. 원래 단계는 q.t0에 보관.
const NEG=/않은|아닌 것|틀린|거리가 먼|옳지|없는 것|적절하지/;
const tx=s=>String(s||'').replace(/<[^>]+>/g,'');
function traps(q){const t=tx(q.q),o=(q.o||[]).join(' '),f=[];
 if(NEG.test(t))f.push('neg');
 if(/〈보기〉|<보기>|보기〉에서/.test(t)||/^ㄱ, ?ㄴ/.test(o.trim()))f.push('bogi');
 if(/㉠.*㉡/.test(o)||/\(가\).*\(나\)/.test(o))f.push('match');
 if(o.indexOf('→')>=0||/순서|먼저 일어난|시기 순/.test(t))f.push('order');
 if(/갑, ?을|갑과 을|\(가\), ?\(나\)|A, ?B|비교/.test(t))f.push('cmp');
 if(/헷갈|혼동|착각|자주 틀|오답률/.test(q.ex||''))f.push('ex');
 return f}
function stars(q){const m=tx(q.q).match(/^\s*(★*)/);return m?m[1].length:0}
function hard(q){const t=tx(q.q);return !q.o||/서술|순서도|갑~병|갑, 을, 병|\(가\)~\(다\)|ㄹ/.test(t+(q.o||[]).join(' '))||t.length>70||!!q.box&&/svg|<img/.test(q.box)&&traps(q).length>=1}
function lv(q,hs){if(q.lv)return q.lv;const t=q.t0||q.t,f=traps(q),s=stars(q);
 if(t==='h')return hard(q)?'g':'m';
 if(f.length>=2||(f.length>=1&&t==='e'))return 'm';
 if(!hs||s>=2)return 'j';
 return 'x'}
const XM='hide';// 세 단계에 안 맞는 문제: 'tail'=자나기 맨 아래 따로, 'hide'=숨김(오답노트·오늘의 10문제에서도 뺌)
const LX=new Set();
const MAP={j:'b',m:'e',g:'h',x:XM==='tail'?'b':'x'};
function conv(T,key){if(!T||!T.D||T.__lv)return T;T.__lv=1;const MX=/^M/.test(key||'')||T.math;const hs=T.D.some(q=>/^\s*★/.test(tx(q.q)));T.D.forEach(q=>{if(!q.t0)q.t0=q.t;if(!MX&&lv(q,hs)==='x'){q.lx=1;LX.add(q.id)}q.t=MX&&!q.lv?(q.t0==='h'?'h':q.t0==='e'||traps(q).length?'e':'b'):(MAP[lv(q,hs)]||'b')});const R={b:0,e:1,h:2,x:3};T.D=T.D.map((q,i)=>[q,i]).sort((a,b)=>(R[a[0].t]-R[b[0].t])||((a[0].lx||0)-(b[0].lx||0))||(stars(b[0])-stars(a[0]))||(a[1]-b[1])).map(x=>x[0]);return T}
window.AMGI_LV={conv,lv,traps,stars};
const WS=document.createElement('style');WS.id='amlvw';WS.textContent=`
html body #amgi-home .wrap:has(#ptq:not([hidden])){max-width:none!important;width:auto!important;margin-left:0!important;margin-right:0!important;padding-left:6px!important;padding-right:6px!important}
html body #amgi-home #ptq#ptq:not([hidden]){padding-left:8px!important;padding-right:8px!important;margin-left:0!important;margin-right:0!important;max-width:none!important;width:auto!important}
@media(max-width:700px){html body #amgi-home .wrap:has(#ptq:not([hidden])){padding-left:0!important;padding-right:0!important}html body #amgi-home #ptq#ptq:not([hidden]){padding-left:4px!important;padding-right:4px!important;border-left:0!important;border-right:0!important;border-radius:0!important}html body #amgi-home #ptq .qc{padding-left:6px!important;padding-right:6px!important}}
`;document.head.appendChild(WS);

const src=window.TQD||{};for(const k in src)conv(src[k],k);
window.TQD=new Proxy(src,{set(o,k,v){o[k]=conv(v,k);return true}});
const BG=s=>'<span class="lvb">'+s+'</span>';
const DS={'자나기':[BG('자')+'주 '+BG('나')+'오는 '+BG('기')+'출문제','시험에 자주 나오는 개념·유형만 모았어요'],'만틀기':[BG('많')+'이 '+BG('틀')+'리는 '+BG('기')+'출문제','함정·헷갈리는 선지·자료 비교처럼 오답이 많은 유형'],'고기':[BG('고')+'난도 '+BG('기')+'출문제','1등급을 가르는 킬러 문항']};
const LS2=document.createElement('style');LS2.textContent='#ptq .t3h b.lvt{font-size:15px!important;font-weight:800;letter-spacing:-.02em}#ptq .t3h b.lvt .lvb{font-size:28px;font-weight:900;color:#b8860b!important;margin-right:1px}';document.head.appendChild(LS2);
function desc(){const P=document.getElementById('ptq');if(!P)return;if(!P.querySelector('.lvx')){const f=[...P.querySelectorAll('.qc')].find(c=>LX.has(c.id.slice(3)));if(f){const d=document.createElement('div');d.className='lvx';d.style.cssText='grid-column:1/-1;width:100%;margin:18px 0 6px;padding:8px 12px;border-top:2px dashed #c9a227;font-weight:800;color:#8a6d00;font-size:14px';d.textContent='📎 덜 나오지만 알아 둘 문제 (기출 빈도는 낮지만 요점정리 핵심어를 확인해요)';f.before(d)}}const h=P.querySelector('.t3h');if(!h||h.querySelector('.lvd'))return;const b=h.querySelector('b');const n=b&&b.textContent.trim();if(!DS[n])return;b.classList.add('lvt');b.innerHTML=DS[n][0];const d=document.createElement('div');d.className='lvd';d.style.cssText='flex-basis:100%;font-size:13px;color:#8a6d00;font-weight:700;margin-top:2px';d.textContent=DS[n][1];h.appendChild(d)}

new MutationObserver(desc).observe(document.documentElement,{childList:true,subtree:true});
}catch(e){console.log('amgi lv',e)}})();
