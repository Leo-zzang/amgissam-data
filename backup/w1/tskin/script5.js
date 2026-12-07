(function(){if(document.body.id!=="tt-body-index")return;
const LS={get(k,d){try{const v=localStorage.getItem(k);return v==null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const $=id=>document.getElementById(id);
const yt=id=>'https://youtu.be/'+id, ytimg=id=>'https://i.ytimg.com/vi/'+id+'/mqdefault.jpg';

/* ---------- courses ---------- */
const H1=__H1__, M2K=__M2K__;
const SH={w:{'01':'4MpEJreaSSo','02':'3Ta_KVYOwtM','03':'6-k1UQy0V7k','04':'REnxjXSTsnc'},
 k:{'01':'2wYAMoQjhUM','02':'4BFLZ84LDno','03':'Ga9mRp0oqck','04':'BDsvBYGGmV0','05':'oj-CHc7rzWg','06':'9G2O-X9RF5U','07':'okXVTL231sU','08':'9QjWgk69KZE','09':'VL7eZSbCsCE','10':'tn1fksdvpa0','11':'OpvGx-CfHRY','12':'KmKshbG111E','13':'9o8gDxYoUoE','14':'JgnInpMJifM','15':'6C0dqGbYAUM','16':'RcGuDfsQ8J4','17':'UYQiyf4CIsg'},
 h:{'01':'fKbGSvVuy1g','02':'QtWC7NMpy0k','03':'JPZCwf763uU','04':'st9Ho9mwpsA','05':'Hl1T7YAviXs','06':'iK0JnrLa-zY','07':'sUgCSRPbuJU','08':'vOmpn0K9Ta4','09':'CXORVe4F8rE','10':'jMJudfHE5xk','11':'cRo_QZDLKrQ','12':'-SVf5bxyutw','13':'U0PHj3duyXQ','14':'8cKQAPl5IG0','15':'6vbppPhmvSU'}};
const KL={'01':'QOmlXcsUzo8','02':'c1JCbEiojo0','03':'P4Z4ln3rD98','04':'kk9-ypDy9Ss','05':'kN53GDr5Na0','06':'ab9wsgvZ570','07':'6gdehJ4EHjg','08':'GAY-BOjRu-w','09':'vP9vATaydI8','10':'K3k9z5m77LA','11':'KaSGa3Qt8-M','12':'eqgVVBoVV1U','13':'WEbB7B7ypEw','14':'r6dL5nB-YOU','15':'Bdqz0EX7EhU','16':'MCBYjlVwbOM','17':'AfbzYNcuDXA'};
const C={
 w:{g:'중2',name:'역사 ① 세계사',short:'중2 · 세계사',title:'중2 역사 ① 세계사<br>2학기 암기송',total:17,
  eps:[
   {n:'01',u:'Ⅴ-1',t:'영국 혁명과 미국 혁명',d:'권리 장전부터 독립 선언까지',img:'./images/w1_01_05.jpg',url:yt('E7xNVl2VyZo')},
   {n:'02',u:'Ⅴ-1',t:'프랑스 혁명과 나폴레옹',d:'바스티유부터 워털루까지',img:'./images/w1_02_03.jpg',url:yt('Pit-D2CcVu4')},
   {n:'03',u:'Ⅴ-2',t:'산업 혁명과 사회 변화',d:'와트의 증기 기관과 노동 문제',img:'./images/w1_03_08.jpg',url:yt('1Pz5JOGx_6w')},
   {n:'04',u:'Ⅴ-2',t:'국민 국가의 발전',d:'이탈리아·독일 통일, 남북 전쟁',img:'./images/w1_04_05.jpg',url:yt('qHH29FhrRek')}]},
 k:{g:'중2',name:'역사 ② 한국사',short:'중2 · 한국사',title:'중2 역사 ② 한국사<br>2학기 암기송 17곡',total:17,
  eps:M2K.map(e=>({n:e.n,u:e.u,t:e.t,d:e.d,img:ytimg(KL[e.n]),url:yt(KL[e.n])}))},
 h:{g:'고1',name:'한국사',short:'고1 · 한국사',title:'고1 한국사<br>2학기 기말 암기송 15곡',total:15,
  eps:H1.map(e=>({n:e.n,u:'기말 '+e.n,t:e.t,d:'2학기 기말 범위',img:ytimg(e.id),url:yt(e.id)}))}
};
for(const k of ['w','k','h'])C[k].eps.forEach(e=>{const id=SH[k][e.n];if(id)e.sh='https://youtube.com/shorts/'+id,e.shid=id});
C.m={g:'중2',name:'역사',short:'중2 · 역사',total:C.w.eps.length+C.k.eps.length,
 eps:[...C.w.eps.map(e=>({...e,n:'w'+e.n,lab:e.n,u:'세계사 '+e.u})),...C.k.eps.map(e=>({...e,n:'k'+e.n,lab:e.n,u:'한국사 '+e.u}))]};
C.h.eps=[...C.h.eps.filter(e=>e.n==='15').map(e=>({...e,u:'문제풀이',d:'총정리 30문제로 먼저 실력 점검'})),...C.h.eps.filter(e=>e.n!=='15')];
const Q={
 w:[
 ['명예혁명 직후 의회가 제출하고 국왕이 승인한 문서로, 입헌 군주제의 기틀이 된 것은?',['권리 장전','권리 청원','대헌장','인권 선언'],'1689년 권리 장전으로 의회의 동의 없이 법을 만들거나 세금을 거둘 수 없게 되었습니다.'],
 ['1776년 아메리카 13개 식민지 대표들이 발표한 문서는?',['독립 선언','권리 장전','인권 선언','노예 해방 선언'],'토머스 제퍼슨이 초안을 쓴 독립 선언으로, 인간의 자유와 평등, 저항권을 밝혔습니다.'],
 ['1789년 7월 14일, 파리 시민들이 습격하면서 프랑스 혁명이 본격적으로 시작된 곳은?',['바스티유 감옥','베르사유 궁전','테니스 코트','튀일리 궁전'],'바스티유 감옥 습격은 프랑스 혁명의 상징적 사건입니다.'],
 ['나폴레옹이 영국에 타격을 주기 위해 유럽 대륙과 영국의 무역을 막은 정책은?',['대륙 봉쇄령','곡물법','항해법','인클로저 운동'],'대륙 봉쇄령(1806)은 오히려 러시아의 반발을 불러 러시아 원정으로 이어졌습니다.'],
 ['증기 기관을 개량하여 산업 혁명에 큰 동력을 제공한 인물은?',['제임스 와트','스티븐슨','아크라이트','풀턴'],'와트가 개량한 증기 기관은 공장과 교통의 동력원이 되었습니다.'],
 ['산업 혁명기 일자리를 잃은 노동자들이 기계를 부순 운동은?',['러다이트 운동','차티스트 운동','인클로저 운동','계몽 운동'],'러다이트 운동은 기계가 일자리를 빼앗는다고 여긴 노동자들의 기계 파괴 운동입니다.'],
 ['"철혈 정책"을 내세워 독일 통일을 이끈 프로이센의 재상은?',['비스마르크','메테르니히','카보우르','가리발디'],'비스마르크는 군비 확장을 통해 전쟁에서 승리하고 1871년 독일 제국을 세웠습니다.'],
 ['붉은 셔츠단을 이끌고 남부 이탈리아를 점령해 이탈리아 통일에 기여한 인물은?',['가리발디','카보우르','마치니','비스마르크'],'가리발디는 점령한 남부를 사르데냐 왕국에 바쳐 통일에 기여했습니다.'],
 ['미국 남북 전쟁 중 링컨 대통령이 발표한 것은?',['노예 해방 선언','독립 선언','먼로 선언','권리 장전'],'링컨은 1863년 노예 해방 선언을 발표했고, 북부가 승리하며 노예제가 폐지되었습니다.'],
 ['나폴레옹 몰락 후 메테르니히의 주도로 유럽을 혁명 이전으로 되돌리려 한 회의는?',['빈 회의','파리 강화 회의','베를린 회의','국민 공회'],'빈 회의(1814~1815)는 보수적인 빈 체제를 만들었습니다.']],
 k:[
 ['태종이 실시하여 16세 이상 남자에게 신분증을 차고 다니게 한 제도는?',['호패법','대동법','균역법','영정법'],'호패법으로 인구를 파악하고 군역과 요역을 부과했습니다.'],
 ['세종 때 창제되어 1446년에 반포된 우리 고유의 문자는?',['훈민정음','이두','향찰','구결'],'세종은 백성이 쉽게 익혀 쓰도록 훈민정음을 만들었습니다.'],
 ['성종 때 완성·반포된 조선의 기본 법전은?',['경국대전','속대전','대전통편','조선경국전'],'세조 때 편찬을 시작한 경국대전이 성종 때 완성되어 통치 체제가 정비되었습니다.'],
 ['임진왜란 때 이순신이 학익진 전법으로 일본 수군을 크게 무찌른 전투는?',['한산도 대첩','행주 대첩','진주 대첩','명량 해전'],'1592년 한산도 대첩으로 조선 수군이 남해의 제해권을 지켰습니다.'],
 ['광해군 때 경기도에서 처음 실시되어 공납을 쌀 등으로 내게 한 제도는?',['대동법','균역법','영정법','호패법'],'대동법은 토지 결수에 따라 쌀·베·동전으로 공납을 내게 해 농민 부담을 줄였습니다.'],
 ['영조가 군포를 1년에 2필에서 1필로 줄여 농민 부담을 덜어 준 제도는?',['균역법','대동법','영정법','과전법'],'균역법으로 줄어든 재정은 결작, 선무군관포 등으로 보충했습니다.'],
 ['정조가 설치한 왕실 도서관이자 정책 연구 기관은?',['규장각','집현전','홍문관','성균관'],'정조는 규장각에서 서얼 출신 학자도 검서관으로 등용했습니다.'],
 ['『목민심서』를 지어 지방관의 도리를 밝힌 실학자는?',['정약용','박지원','유형원','박제가'],'정약용은 목민심서, 경세유표 등을 남겼고 거중기를 고안했습니다.'],
 ['1876년 일본과 맺은 우리나라 최초의 근대적 조약(불평등 조약)은?',['강화도 조약','조미 수호 통상 조약','을사늑약','한성 조약'],'강화도 조약으로 부산 등 3개 항구를 열고 치외 법권을 인정했습니다.'],
 ['3·1 운동 이후 독립운동을 체계적으로 이끌기 위해 상하이에 세운 정부는?',['대한민국 임시 정부','대한 제국','통감부','조선 총독부'],'1919년 상하이에 수립된 대한민국 임시 정부는 민주 공화제를 채택했습니다.']],
 h:[
 ['1945년 12월 한반도 임시 정부 수립과 신탁 통치 문제를 논의한 회의는?',['모스크바 3국 외상 회의','카이로 회담','얄타 회담','포츠담 회담'],'이 회의 결정이 알려지면서 신탁 통치 반대·찬성 운동이 대립했습니다.'],
 ['5·10 총선거로 구성되어 헌법을 제정한 기관은?',['제헌 국회','국가 재건 최고 회의','통일 주체 국민 회의','반민 특위'],'제헌 국회는 1948년 7월 17일 헌법을 공포하고 이승만을 대통령으로 선출했습니다.'],
 ['1950년 9월 국군과 유엔군이 전세를 뒤집은 작전은?',['인천 상륙 작전','흥남 철수','1·4 후퇴','낙동강 방어'],'인천 상륙 작전 성공으로 서울을 되찾고 북진했습니다.'],
 ['3·15 부정 선거에 항의하여 이승만 정부를 무너뜨린 민주 혁명은?',['4·19 혁명','5·18 민주화 운동','6월 민주 항쟁','부마 민주 항쟁'],'1960년 4·19 혁명으로 이승만이 물러나고 장면 내각이 들어섰습니다.'],
 ['1972년 대통령 간선제와 장기 집권의 길을 연 헌법은?',['유신 헌법','발췌 개헌','사사오입 개헌','3선 개헌'],'유신 헌법으로 통일 주체 국민 회의가 대통령을 뽑고 긴급 조치권이 주어졌습니다.'],
 ['1980년 신군부의 비상계엄 확대에 맞서 광주에서 일어난 민주화 운동은?',['5·18 민주화 운동','4·19 혁명','6월 민주 항쟁','부마 민주 항쟁'],'5·18 민주화 운동 기록물은 유네스코 세계 기록 유산으로 등재되었습니다.'],
 ['1987년 "호헌 철폐, 독재 타도"를 외치며 대통령 직선제 개헌을 이끈 운동은?',['6월 민주 항쟁','4·19 혁명','5·18 민주화 운동','3·1 운동'],'6월 민주 항쟁의 결과 6·29 선언이 나오고 5년 단임 직선제 헌법이 만들어졌습니다.'],
 ['1997년 외환 위기 때 우리 정부가 긴급 자금을 지원받은 국제기구는?',['국제 통화 기금(IMF)','세계 무역 기구(WTO)','국제 연합(UN)','경제 협력 개발 기구(OECD)'],'국민들은 금 모으기 운동으로 위기 극복에 힘을 보탰습니다.'],
 ['1972년 남북이 자주·평화·민족적 대단결의 통일 3원칙에 합의한 성명은?',['7·4 남북 공동 성명','6·15 남북 공동 선언','남북 기본 합의서','판문점 선언'],'7·4 남북 공동 성명은 분단 이후 남북이 처음 합의한 통일 원칙입니다.'],
 ['2000년 첫 남북 정상 회담 뒤 발표된 선언은?',['6·15 남북 공동 선언','10·4 남북 정상 선언','7·4 남북 공동 성명','판문점 선언'],'김대중 정부의 햇볕 정책 속에 6·15 남북 공동 선언이 나왔습니다.']]
};
const QIMG={w:['./images/w1_01_05.jpg','./images/w1_02_03.jpg','./images/w1_03_08.jpg','./images/w1_04_12.jpg','./images/w1_04_05.jpg','./images/w1_04_19.jpg','./images/w1_03_00.jpg'],
 k:['./images/hero1.webp','./images/hero3.webp','./images/hero2.webp'],
 h:H1.map(e=>'https://i.ytimg.com/vi/'+e.id+'/hqdefault.jpg')};

/* ---------- grade / exam / subject ---------- */
const DATA={'중2':{'2-2':{'역사':['m']}},'고1':{'2-2':{'한국사':['h']}}};
const GRADES=['중1','중2','중3','고1'];
const EXAMS=[['1-1','1학기 1회고사'],['1-2','1학기 2회고사'],['2-1','2학기 1회고사'],['2-2','2학기 2회고사']];
function nowExam(){const d=new Date(),m=d.getMonth()+1,dd=d.getDate(),k=m*100+dd;if(k>=301&&k<=430)return '1-1';if(k>=501&&k<=720)return '1-2';if(k>=721&&k<=1015)return '2-1';return '2-2'}
let sel=LS.get('amgi-sel',null);
let cur=LS.get('amgi-course',null);
if(!sel){sel={g:null,e:nowExam(),s:null}}
function subjects(){return Object.keys((DATA[sel.g]||{})[sel.e]||{})}
function courseOf(){const l=((DATA[sel.g]||{})[sel.e]||{})[sel.s];if(!l)return null;return l.includes(cur)?cur:l[0]}
function setGrade(g){sel.g=g;sel.e=nowExam();const ss=subjects();sel.s=ss[0]||null;save();render();toNow()}
function save(){LS.set('amgi-sel',sel);const c=courseOf();if(c){cur=c;LS.set('amgi-course',c)}}
function toNow(){setTimeout(()=>{const s=$('now');if(s)scrollTo({top:s.offsetTop-70,behavior:'smooth'})},60)}
const gs=$('gsel');
function openPicker(){gs.classList.add('on');document.documentElement.classList.add('amgi-lock')}
function closePicker(){gs.classList.remove('on');document.documentElement.classList.remove('amgi-lock')}
gs.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>{if(b.classList.contains('soon')){const m=b.querySelector('.msg');if(m)m.textContent='곧 열려요!';return}closePicker();setGrade(b.dataset.g)});
$('gsskip').onclick=closePicker;
document.querySelectorAll('.js-grade').forEach(b=>b.onclick=e=>{e.preventDefault();openPicker()});
document.querySelectorAll('[data-hg]').forEach(b=>b.onclick=()=>setGrade(b.dataset.hg));

/* ---------- hero slider ---------- */
const sl=[...document.querySelectorAll('#amgi-home .slide')],dots=$('dots'),cap=$('cap');let si=0,tm;
sl.forEach((s,i)=>{const d=document.createElement('i');d.onclick=()=>go(i);dots.appendChild(d)});
function go(i){sl[si].classList.remove('on');dots.children[si].classList.remove('on');si=i;sl[si].classList.add('on');dots.children[si].classList.add('on');cap.querySelector('b').textContent=sl[si].dataset.t;cap.querySelector('span').textContent=sl[si].dataset.s;clearTimeout(tm);tm=setTimeout(()=>go((si+1)%sl.length),6500)}
go(0);
addEventListener('scroll',()=>$('hd').classList.toggle('solid',scrollY>40),{passive:true});

/* ---------- render per course ---------- */
function open(e){LS.set('amgi-last-'+cur,e.n);window.open(e.url,'_blank');resume()}
let done={};
function render(){
 if(!sel.g){sel.g=cur?(C[cur].g):'중2';sel.s=subjects()[0]||null}
 const has=EXAMS.map(([k])=>Object.keys((DATA[sel.g]||{})[k]||{}).length>0);
 $('exams').innerHTML=EXAMS.map(([k,l],i)=>`<button data-e="${k}" class="${sel.e===k?'on':''} ${has[i]?'':'empty'}">${l}${k===nowExam()?'<em>이번 시험</em>':''}</button>`).join('');
 $('exams').querySelectorAll('button').forEach(b=>b.onclick=()=>{sel.e=b.dataset.e;sel.s=subjects()[0]||null;save();render()});
 const ss=subjects();if(!ss.includes(sel.s))sel.s=ss[0]||null;
 $('subs').innerHTML=ss.map(x=>`<button data-s="${x}" class="${sel.s===x?'on':''}">${x}</button>`).join('');
 $('subs').querySelectorAll('button').forEach(b=>b.onclick=()=>{sel.s=b.dataset.s;save();render()});
 const el=EXAMS.find(x=>x[0]===sel.e)[1];
 document.querySelectorAll('[data-hg]').forEach(b=>b.classList.toggle('on',b.dataset.hg===sel.g&&!!LS.get('amgi-sel',null)));
 document.querySelectorAll('#grades .gr[data-g]').forEach(g=>g.classList.toggle('me',g.dataset.g===sel.g));
 const c=courseOf();
 $('empty').hidden=!!c;$('eps').hidden=!c;if(!c)$('binge').hidden=true;$('soon').hidden=!c;$('tabs').hidden=!c;
 if(!c){$('modes').hidden=true;['pnote','pquiz','plyric','psong'].forEach(x=>$(x).hidden=true);$('nowt').innerHTML=`${sel.g} ${el}`;$('empty').innerHTML=`<b>${sel.g} ${el} 암기송은 준비 중이에요</b><span>지금은 <button type="button" id="gonow">${sel.g==='고1'?'고1':'중2'} 2학기 2회고사</button> 노래부터 들어 보세요</span>`;
  $('gonow').onclick=()=>{sel.e='2-2';sel.s=subjects()[0];save();render()};
  document.querySelectorAll('.js-gname').forEach(x=>x.textContent=sel.g);return}
 cur=c;const C0=C[c];
 document.querySelectorAll('.js-gname').forEach(x=>x.textContent=sel.g+' · '+sel.s);
 $('nowt').innerHTML=`${sel.g} ${el}<br>${sel.s} 암기송`;
 const list=DATA[sel.g][sel.e][sel.s];
 $('tabs').innerHTML=list.length>1?list.map(k=>`<button data-c="${k}" class="${cur===k?'on':''}">${C[k].name}</button>`).join(''):'';
 $('tabs').hidden=list.length<2;
 $('tabs').querySelectorAll('button').forEach(b=>b.onclick=()=>{cur=b.dataset.c;LS.set('amgi-course',cur);render()});
 done=LS.get('amgi-done-'+cur,null);if(!done){done={};if(cur==='m'){const a=LS.get('amgi-done-w',LS.get('amgi-done',{})),b=LS.get('amgi-done-k',{});for(const k in a)done['w'+k]=a[k];for(const k in b)done['k'+k]=b[k]}}
 const eps=$('eps');eps.innerHTML='';
 C0.eps.forEach(e=>{const a=document.createElement('div');a.className='ep';
  const im=e.img?`<img src="${e.img}" alt="" loading="lazy">`:`<div class="ni"><b>${e.lab||e.n}</b><span>${e.u.split(" ").pop()}</span></div>`;
  a.innerHTML=`<div class="im"><span class="no">${e.lab||e.n}</span>${im}</div><div class="tx"><div class="u">${e.u} · SONG ${e.lab||e.n}</div><h3>${e.t}</h3><p>${e.d}</p><div class="acts"><button type="button" class="full">▶ 전체 듣기</button>${e.sh?'<button type="button" class="shb">⚡ 1분 쇼츠</button>':''}</div><label class="chk"><input type="checkbox" ${done[e.n]?'checked':''}> 다 외웠어요</label></div>`;
  a.querySelector('.im').onclick=a.querySelector('h3').onclick=a.querySelector('.full').onclick=()=>open(e);if(e.sh)a.querySelector('.shb').onclick=()=>{LS.set('amgi-last-'+cur,e.n);window.open(e.sh,'_blank');resume()};
  a.querySelector('input').onchange=ev=>{done[e.n]=ev.target.checked;LS.set('amgi-done-'+cur,done);prog()};
  eps.appendChild(a)});
 const soon=$('soon');soon.innerHTML='';for(let n=C0.eps.length+1;n<=C0.total;n++){soon.innerHTML+=`<div><span>곧 공개</span><b>${String(n).padStart(2,'0')}</b></div>`}
 $('ptot').textContent='/ '+C0.total+'곡';const ids=C0.eps.map(e=>e.shid).filter(Boolean);const bb=$('binge');bb.hidden=!ids.length;bb.innerHTML=`⚡ 1분 쇼츠 몰아보기 <small>${ids.length}편 · 시험 전날 복습용</small>`;bb.onclick=()=>window.open('https://www.youtube.com/watch_videos?video_ids='+ids.slice(0,50).join(','),'_blank');
 prog();resume();quiz();$('modes').hidden=false;renderNotes();renderQuizHome();lyIdx=0;renderLyric();setMode(mode)}
function prog(){const c=C[cur];const n=Object.values(done).filter(Boolean).length;$('pc').textContent=n;$('pb').style.width=(n/c.total*100)+'%'}
function resume(){const c=C[cur],n=LS.get('amgi-last-'+cur,null),r=$('resume');let e,label;
 if(!n){e=c.eps[0];label='첫 곡부터 시작해 보세요'}else{const i=c.eps.findIndex(x=>x.n===n);e=c.eps[Math.min(i+1,c.eps.length-1)];label=i+1<c.eps.length?'다음 곡으로 이어 가기':'다시 듣기'}
 const th=e.img?`<img src="${e.img}" alt="">`:`<div class="ni sm"><b>${e.lab||e.n}</b></div>`;
 r.innerHTML=`${th}<div><b>${e.lab||e.n} · ${e.t}</b><span class="sub">${label} ▶</span></div>`;r.onclick=()=>open(e)}

/* ---------- d-day ---------- */
function dday(){const d=LS.get('amgi-exam',null),el=$('dd'),sub=$('ddsub');
 if(!d){el.textContent='D-?';sub.innerHTML='우리 학교 시험 날짜를 <button id="setd">설정하기</button>';$('setd').onclick=setD;return}
 const t=new Date(d+'T00:00:00'),n=new Date();n.setHours(0,0,0,0);const k=Math.round((t-n)/864e5);
 el.textContent=k>0?'D-'+k:(k===0?'D-DAY':'D+'+(-k));
 sub.innerHTML=`${d.replace(/-/g,'.')} 시험 · <button id="setd">날짜 바꾸기</button>`;$('setd').onclick=setD}
function setD(){const sub=$('ddsub');sub.innerHTML='<input type="date" id="din"> <button id="dok">저장</button>';
 $('dok').onclick=()=>{const v=$('din').value;if(v)LS.set('amgi-exam',v);dday()}}
dday();

/* ---------- daily question ---------- */
const day=Math.floor((Date.now()+9*3600e3)/864e5);
function quiz(){const qk=cur==='m'?(day%2?'k':'w'):cur;const qs=Q[qk],qi=day%qs.length,q=qs[qi],imgs=QIMG[qk];
 $('qph').style.backgroundImage=`url(${imgs[qi%imgs.length]})`;
 $('qno').textContent='TODAY · '+C[cur].short;
 $('qq').textContent=q[0];
 const ord=[0,1,2,3].sort((a,b)=>((a*7+day)%5)-((b*7+day)%5));
 const qo=$('qo');qo.innerHTML='';delete qo.dataset.done;$('qe').style.display='none';
 const st=LS.get('amgi-q-'+cur,{last:-1,streak:0,ans:null});$('sk').textContent=st.streak;
 ord.forEach((oi,k)=>{const b=document.createElement('button');b.className='opt';b.innerHTML=`<span>${'abcd'[k]}.</span>${q[1][oi]}`;b.dataset.oi=oi;b.onclick=()=>answer(oi);qo.appendChild(b)});
 function answer(oi,silent){if(qo.dataset.done)return;qo.dataset.done=1;
  [...qo.children].forEach(b=>{if(+b.dataset.oi===0)b.classList.add('ok');else if(+b.dataset.oi===oi)b.classList.add('no')});
  const e=$('qe');e.style.display='block';e.innerHTML=(oi===0?'<b>정답입니다!</b> ':'<b>아쉬워요.</b> 정답은 '+q[1][0]+'. ')+q[2];
  if(!silent){st.streak=oi===0?(st.last===day-1?st.streak+1:(st.last===day?st.streak:1)):0;st.last=day;st.ans=oi;LS.set('amgi-q-'+cur,st);$('sk').textContent=st.streak}}
 if(st.last===day&&st.ans!=null)answer(st.ans,true)}

/* grades section */
document.querySelectorAll("#grades .gr[data-g]").forEach(g=>g.onclick=e=>{e.preventDefault();setGrade(g.dataset.g)});

/* ---------- tab bar active ---------- */
const tabs=[...document.querySelectorAll('#tbar a[href^="#"]')];
const secs=['hero','now','daily'].map($);
addEventListener('scroll',()=>{let a=0;secs.forEach((s,i)=>{if(s&&s.getBoundingClientRect().top<innerHeight*.45)a=i});tabs.forEach((t,i)=>t.classList.toggle('on',i===a))},{passive:true});

/* ---------- reveal ---------- */
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.08});
document.querySelectorAll('#amgi-home .rv').forEach(el=>io.observe(el));

/* ---------- study: notes / quiz / print / install ---------- */
const SD=__STUDY__;
const IMGBASE=(()=>{try{const m=getComputedStyle(document.querySelector('#amgi-home .slide')).backgroundImage.match(/url\("?(.*?)"?\)/);return m?m[1].replace(/[^\/]*$/,''):'./images/'}catch(e){return './images/'}})();
const HU={'1':'광복 ~ 대한민국 정부 수립','2':'6·25 전쟁 ~ 4·19 혁명','3':'5·16 군사 정변 ~ 유신 체제','4':'5·18 ~ 민주화 이후의 정부들','5':'경제 성장 · 독도 · 남북 관계'};
const HMAP={'01':'1','02':'1','03':'2','04':'2','05':'3','06':'3','07':'4','08':'4','09':'4','10':'5','11':'5','12':'5','13':'5','14':'5'};
function study(c){if(c==='m')return{notes:SD.m.notes,qs:SD.m.qs.map(q=>({q:q[1],o:q[2],a:q[3],e:q[4],u:q[0]})),units:SD.m.notes.map(n=>[n[0],(n[0][0]==='w'?'세계사 ':'한국사 ')+n[0].slice(1)+' '+n[1]]),unitOf:k=>k};
 if(c==='h')return{notes:SD.h.notes,qs:SD.h.qs.map(q=>({q:q[0],o:q[1],a:q[2],e:q[3],u:String(q[4])})),units:Object.entries(HU).map(([k,v])=>[k,k+'단원 '+v]),unitOf:k=>HMAP[k]||''};
 return null}
let mode=LS.get('amgi-mode','note');
function setMode(m){mode=m;LS.set('amgi-mode',m);['note','quiz','lyric','song'].forEach(x=>{$('p'+x).hidden=x!==m});$('modes').querySelectorAll('button').forEach(b=>b.classList.toggle('on',b.dataset.m===m))}
$('modes').querySelectorAll('button').forEach(b=>b.onclick=()=>{setMode(b.dataset.m);const t=$('modes').getBoundingClientRect().top+scrollY-70;if(Math.abs(scrollY-t)>200)scrollTo({top:t,behavior:'smooth'})});
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function epOf(key){const c=C[cur];return c&&c.eps.find(e=>e.n===key)}
function hl(x){let t=esc(x);const k=t.indexOf(':');if(k>0&&k<26)t='<b>'+t.slice(0,k)+'</b>'+t.slice(k);return t.replace(/(\d{3,4}(?:\.\d{1,2}){0,2})(년)?/g,'<mark>$1$2</mark>')}
function renderNotes(){const S=study(cur),p=$('pnote');if(!S){p.innerHTML='';return}
 p.innerHTML=`<div class="ptop"><div><b>핵심 내용정리</b><span>단원을 눌러 펼쳐 보세요 · 노래 듣기 전에 흐름부터!</span></div><button type="button" class="pr" data-pr="note">🖨 인쇄 · PDF 저장</button></div>`+
 S.notes.map(n=>{const ep=epOf(n[0]);const lab=cur==='m'?n[0].slice(1):n[0];const sub=cur==='m'?(n[0][0]==='w'?'세계사':'한국사'):'고1 한국사';
  return `<details class="nt"><summary><span class="nn">${esc(lab)}</span><span class="nh"><em>${sub}</em><b>${esc(n[1])}</b><small>${esc(n[2])}</small></span></summary>
  <div class="nb"><ul>${n[3].map(x=>`<li>${hl(x)}</li>`).join('')}</ul>
  <div class="tips"><i>★ 시험 포인트</i>${n[4].map(x=>`<span>${esc(x)}</span>`).join('')}</div>
  <div class="nact">${ep?`<button type="button" data-play="${n[0]}">▶ 노래로 외우기</button>`:''}<button type="button" data-qu="${S.unitOf(n[0])}">✏️ 이 단원 문제 풀기</button></div></div></details>`}).join('');
 p.querySelectorAll('[data-play]').forEach(b=>b.onclick=()=>open(epOf(b.dataset.play)));
 p.querySelectorAll('[data-qu]').forEach(b=>b.onclick=()=>{setMode('quiz');startQuiz(b.dataset.qu)});
 p.querySelector('[data-pr]').onclick=()=>printDoc('note')}
/* quiz */
let QZ=null;const QN=()=>20;
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function renderQuizHome(){const S=study(cur),p=$('pquiz');if(!S){p.innerHTML='';return}QZ=null;
 const best=LS.get('amgi-best-'+cur,null);
 p.innerHTML=`<div class="ptop"><div><b>실전 문제풀이</b><span>전체 ${S.qs.length}문제 · 한 번에 ${QN()}문제씩${best!=null?` · 최고 점수 <em>${best}점</em>`:''}</span></div><button type="button" class="pr" data-pr="quiz">🖨 문제지 인쇄 · PDF</button></div>
 <div class="qstart"><label>범위</label><select id="qunit"><option value="">전체 범위 (랜덤)</option>${S.units.map(u=>`<option value="${u[0]}">${esc(u[1])}</option>`).join('')}</select>
 <button type="button" class="go" id="qgo">${QN()}문제 풀기 ▶</button></div><div id="wbox"></div>`;renderWrongBox();
 $('qgo').onclick=()=>startQuiz($('qunit').value);p.querySelector('[data-pr]').onclick=()=>printDoc('quiz',$('qunit').value)}
function startQuiz(u,list){const S=study(cur);let pool=list||S.qs.filter(q=>!u||q.u===u);if(!pool.length)pool=S.qs;
 QZ={u,items:shuffle(pool).slice(0,QN()).map(q=>{const ord=shuffle(q.o.map((_,i)=>i));return{...q,ord}}),i:0,score:0,wrong:[]};
 if(!list&&u){const t=$('modes').getBoundingClientRect().top+scrollY-70;scrollTo({top:t,behavior:'smooth'})}
 showQ()}
function showQ(){const p=$('pquiz'),it=QZ.items[QZ.i],n=QZ.items.length;
 p.innerHTML=`<div class="qcard"><div class="qhd"><span>문제 ${QZ.i+1} / ${n}</span><span class="qbar"><i style="width:${QZ.i/n*100}%"></i></span><button type="button" class="qx">그만하기</button></div>
 <h3>${esc(it.q)}</h3><div class="qopts">${it.ord.map((oi,k)=>`<button type="button" class="opt" data-oi="${oi}"><span>${'①②③④⑤'[k]}</span>${esc(it.o[oi])}</button>`).join('')}</div>
 <div class="exp" id="qx2"></div><button type="button" class="go nx" id="qnext" hidden>${QZ.i+1<n?'다음 문제 ▶':'결과 보기 ▶'}</button></div>`;
 p.querySelector('.qx').onclick=renderQuizHome;
 p.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{if(p.dataset.lock==='1')return;p.dataset.lock='1';const oi=+b.dataset.oi,ok=oi===it.a;
  p.querySelectorAll('.opt').forEach(x=>{if(+x.dataset.oi===it.a)x.classList.add('ok');else if(x===b)x.classList.add('no')});
  if(ok)QZ.score++;else QZ.wrong.push(it);wrongSet(it.q,!ok);
  const e=$('qx2');e.style.display='block';e.innerHTML=(ok?'<b>정답!</b> ':'<b>아쉬워요.</b> 정답: '+esc(it.o[it.a])+'. ')+esc(it.e);
  const nx=$('qnext');nx.hidden=false;nx.onclick=()=>{p.dataset.lock='0';QZ.i++;QZ.i<n?showQ():showEnd()};nx.scrollIntoView({block:'nearest',behavior:'smooth'})});
 p.dataset.lock='0'}
function showEnd(){const p=$('pquiz'),n=QZ.items.length,sc=Math.round(QZ.score/n*100);
 const best=LS.get('amgi-best-'+cur,0);if(sc>best)LS.set('amgi-best-'+cur,sc);
 const msg=sc===100?'완벽해요! 시험장에서도 이대로!':sc>=80?'아주 좋아요! 틀린 것만 다시 보면 끝!':sc>=50?'절반 넘었어요. 내용정리 한 번 더 보고 다시 도전!':'괜찮아요. 노래 한 곡 듣고 다시 풀어 봐요!';
 p.innerHTML=`<div class="qcard qend"><div class="lab">RESULT</div><div class="big">${sc}<small>점</small></div><p>${n}문제 중 ${QZ.score}개 정답 · ${msg}</p>${QZ.wrong.length?'<p class="wnote">📕 틀린 '+QZ.wrong.length+'문제는 오답노트에 저장됐어요</p>':''}
 <div class="nact">${QZ.wrong.length?'<button type="button" id="qw">❌ 틀린 문제 다시 풀기</button>':''}<button type="button" id="qwn">📕 오답노트 보기</button><button type="button" id="qn">🔄 새로 ${QN()}문제</button><button type="button" id="qp">🖨 문제지 인쇄 · PDF</button><button type="button" id="qsh">📤 친구에게 공유하기</button></div></div>`;
 if(QZ.wrong.length)$('qw').onclick=()=>startQuiz(QZ.u,QZ.wrong.map(({ord,...q})=>q));
 $('qn').onclick=()=>startQuiz(QZ.u);$('qsh').onclick=()=>shareSite(`✏️ 암기쌤 ${C[cur].short} 실전 문제 ${sc}점 받았어! 너도 풀어 봐 😎`);$('qwn').onclick=()=>{renderQuizHome();setTimeout(()=>{const b=$('wls');if(b)b.click()},50)};$('qp').onclick=()=>printDoc('quiz',QZ.u);
 setTimeout(()=>showInstall('quiz'),1200)}
/* print / pdf */
function printDoc(kind,u){const S=study(cur);if(!S)return;const c=C[cur];const title=`${sel.g} ${EXAMS.find(x=>x[0]===sel.e)[1]} ${sel.s}`;
 let body='';
 if(kind==='note'){body=S.notes.map(n=>`<section><h2>${esc(cur==='m'?(n[0][0]==='w'?'세계사 ':'한국사 ')+n[0].slice(1):n[0])} · ${esc(n[1])}</h2><p class="fl">${esc(n[2])}</p><ul>${n[3].map(x=>`<li>${esc(x)}</li>`).join('')}</ul><p class="tp">${n[4].map(x=>'★ '+esc(x)).join('<br>')}</p></section>`).join('')}
 else{const qs=S.qs.filter(q=>!u||q.u===u);
  body='<ol class="qs">'+qs.map(q=>`<li><p>${esc(q.q)}</p><div class="op">${q.o.map((o,k)=>`<span>${'①②③④⑤'[k]} ${esc(o)}</span>`).join('')}</div></li>`).join('')+'</ol>'+
  '<section class="ans"><h2>정답과 해설</h2><ol>'+qs.map(q=>`<li><b>${'①②③④⑤'[q.a]}</b> ${esc(q.e)}</li>`).join('')+'</ol></section>'}
 const w=window.open('','_blank');if(!w){alert('팝업이 막혀 있어요. 팝업 허용 후 다시 눌러 주세요.');return}
 w.document.write(`<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>암기쌤 ${esc(title)} ${kind==='note'?'핵심 내용정리':'실전 문제'}</title>
 <style>body{font-family:'Noto Sans KR','Malgun Gothic',sans-serif;color:#111;margin:0;padding:28px 34px;font-size:13.5px;line-height:1.65}
 header{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px double #b08d3c;padding-bottom:10px;margin-bottom:18px}
 header h1{font-size:22px;margin:0}header small{color:#8a6d2a;font-weight:700;letter-spacing:.1em}header .s{font-size:12px;color:#666;text-align:right}
 section{break-inside:avoid;border:1px solid #ddd;border-radius:10px;padding:12px 16px;margin-bottom:12px}h2{font-size:16px;margin:0 0 4px;color:#5a4519}
 .fl{background:#f7f1e3;border-radius:6px;padding:6px 10px;margin:6px 0;font-weight:500}.tp{color:#a0461f;font-weight:700;margin:6px 0 0}ul{margin:4px 0;padding-left:20px}
 ol.qs{padding-left:22px}ol.qs li{break-inside:avoid;margin-bottom:12px}ol.qs p{margin:0 0 4px;font-weight:600}.op{display:grid;grid-template-columns:1fr 1fr;gap:2px 14px}
 .ans{break-before:page}.ans ol{padding-left:22px}.ans li{margin-bottom:4px}
 .bar{position:sticky;top:0;background:#0b0f1c;color:#f1dca8;margin:-28px -34px 18px;padding:12px 16px;display:flex;gap:10px;align-items:center;justify-content:space-between;font-size:13px}
 .bar button{background:linear-gradient(135deg,#f1dca8,#d6b878);border:0;border-radius:20px;padding:9px 16px;font-weight:700;font-size:14px}
 footer{margin-top:20px;text-align:center;color:#888;font-size:11.5px}@media print{.bar{display:none}body{padding:0}}</style></head><body>
 <div class="bar"><span>PDF로 저장하려면 인쇄 화면에서 'PDF로 저장'을 고르세요</span><button onclick="print()">🖨 인쇄 · PDF 저장</button></div>
 <header><div><small>AMGISSAM · 암기쌤</small><h1>${esc(title)} ${kind==='note'?'핵심 내용정리':'실전 문제'}</h1></div><div class="s">이름: ____________<br>노래로 외우는 역사 · amgissam.com</div></header>
 ${body}<footer>암기쌤 · www.amgissam.com · 암기송은 유튜브 '암기쌤'에서</footer></body></html>`);
 w.document.close();setTimeout(()=>{try{w.focus();w.print()}catch(e){}},700);
 setTimeout(()=>showInstall('print'),1500)}
/* install (add to home screen) */
let deferredPrompt=null;
addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferredPrompt=e});
(function(){try{const o=location.origin,ic=IMGBASE;
 const man={name:'암기쌤 - 노래로 외우는 역사',short_name:'암기쌤',start_url:o+'/',scope:o+'/',display:'standalone',background_color:'#0b0f1c',theme_color:'#0b0f1c',lang:'ko',
  icons:[{src:ic+'amgi-icon-192.png',sizes:'192x192',type:'image/png'},{src:ic+'amgi-icon-512.png',sizes:'512x512',type:'image/png',purpose:'any maskable'}]};
 const add=(rel,href,extra)=>{const l=document.createElement('link');l.rel=rel;l.href=href;if(extra)Object.assign(l,extra);document.head.appendChild(l)};
 add('manifest','data:application/manifest+json,'+encodeURIComponent(JSON.stringify(man)));
 add('apple-touch-icon',ic+'amgi-icon-180.png');add('icon',ic+'amgi-icon-192.png',{sizes:'192x192'});
 [['theme-color','#0b0f1c'],['apple-mobile-web-app-capable','yes'],['mobile-web-app-capable','yes'],['apple-mobile-web-app-title','암기쌤'],['apple-mobile-web-app-status-bar-style','black-translucent']].forEach(([n,c])=>{const m=document.createElement('meta');m.name=n;m.content=c;document.head.appendChild(m)})}catch(e){}})();
const standalone=()=>matchMedia('(display-mode: standalone)').matches||navigator.standalone;
function showInstall(why,force){if(standalone())return;if(!force&&LS.get('amgi-inst-no',0)>Date.now())return;
 const s=$('inst');const ios=/iphone|ipad|ipod/i.test(navigator.userAgent);
 $('insth').innerHTML=why==='quiz'?'수고했어요! 다음엔 <b>아이콘 한 번</b>에 바로 풀어요':why==='print'?'문제지 저장 완료! 암기쌤을 <b>홈 화면에 추가</b>할까요?':'암기쌤을 <b>홈 화면에 추가</b>할까요?';
 $('instb').innerHTML=deferredPrompt?'앱처럼 아이콘이 생겨서 다음부터 한 번에 열려요.':ios?'Safari 아래쪽 <b>공유 버튼 <span class="shr">⬆</span></b> → <b>홈 화면에 추가</b>를 눌러 주세요.':'브라우저 오른쪽 위 <b>메뉴(⋮)</b> → <b>홈 화면에 추가</b>(또는 앱 설치)를 눌러 주세요.';
 $('insty').hidden=!deferredPrompt;s.classList.add('on')}
$('insty').onclick=async()=>{if(!deferredPrompt)return;deferredPrompt.prompt();try{await deferredPrompt.userChoice}catch(e){}deferredPrompt=null;$('inst').classList.remove('on')};
$('instn').onclick=()=>{LS.set('amgi-inst-no',Date.now()+3*864e5);$('inst').classList.remove('on')};
document.querySelectorAll('.js-install').forEach(b=>b.onclick=e=>{e.preventDefault();showInstall('',true)});

/* ---------- wrong-answer note ---------- */
const WK=()=>'amgi-wrong-'+cur;
function wrongList(){return LS.get(WK(),[])}
function wrongSet(q,isWrong){let w=wrongList();const has=w.includes(q);if(isWrong&&!has)w.unshift(q);if(!isWrong&&has)w=w.filter(x=>x!==q);LS.set(WK(),w.slice(0,300))}
function wrongQs(){const S=study(cur),w=wrongList();return w.map(t=>S.qs.find(q=>q.q===t)).filter(Boolean)}
function renderWrongBox(){const box=$('wbox');if(!box)return;const ws=wrongQs();
 box.innerHTML=ws.length?`<div class="wb"><div><b>📕 내 오답노트 <em>${ws.length}문제</em></b><span>틀린 문제가 자동으로 모여요. 맞히면 저절로 빠져요.</span></div>
 <div class="wbb"><button type="button" class="go" id="wgo">오답만 풀기 ▶</button><button type="button" id="wls">목록 보기</button></div></div><div id="wlist" hidden></div>`
 :`<div class="wb empty"><div><b>📕 내 오답노트</b><span>아직 틀린 문제가 없어요. 문제를 풀면 틀린 문제가 여기에 모여요.</span></div></div>`;
 if(!ws.length)return;
 $('wgo').onclick=()=>startQuiz('',wrongQs());
 $('wls').onclick=()=>{const l=$('wlist');l.hidden=!l.hidden;$('wls').textContent=l.hidden?'목록 보기':'목록 닫기';if(!l.hidden)drawWrongList()}}
function drawWrongList(){const l=$('wlist'),ws=wrongQs();
 l.innerHTML=ws.map((q,i)=>`<div class="wi"><p><b>${i+1}.</b> ${esc(q.q)}</p><div class="wa">정답: <b>${esc(q.o[q.a])}</b> · ${esc(q.e)}</div><button type="button" data-del="${i}">✓ 이제 알아요 (빼기)</button></div>`).join('');
 l.querySelectorAll('[data-del]').forEach(b=>b.onclick=()=>{wrongSet(ws[+b.dataset.del].q,false);renderWrongBox();const nl=$('wlist');if(nl){nl.hidden=false;$('wls').textContent='목록 닫기';drawWrongList()}})}

/* ---------- lyric blanks ---------- */
const LY=__LYRICS__;
function lyKey(n){return cur==='h'?'h'+n:n}
let lyIdx=0;
function renderLyric(){const c=C[cur],p=$('plyric');if(!c){p.innerHTML='';return}
 const eps=c.eps.filter(e=>LY[lyKey(e.n)]);if(!eps.length){p.innerHTML='<div class="empty"><b>준비 중이에요</b></div>';return}
 const last=LS.get('amgi-ly-'+cur,null);if(last){const i=eps.findIndex(e=>e.n===last);if(i>=0)lyIdx=i}if(lyIdx>=eps.length)lyIdx=0;
 const e=eps[lyIdx],lines=LY[lyKey(e.n)];let k=0;
 const html=lines.map(l=>'<div class="ll">'+esc(l).replace(/\{\{(.*?)\}\}/g,(_,a)=>{k++;return `<button type="button" class="blk" data-a="${a}" style="min-width:${Math.max(2.6,Math.min(a.length,10)*1.05)}em"><span>${a}</span></button>`})+'</div>').join('');
 p.innerHTML=`<div class="ptop"><div><b>가사 빈칸 채우기</b><span>노래를 떠올리며 빈칸을 맞혀 보세요. <em>빈칸을 누르면 정답</em>이 나와요.</span></div></div>
 <div class="lysel"><button type="button" class="nav" id="lyp" ${lyIdx?'':'disabled'}>◀</button><select id="lys">${eps.map((x,i)=>`<option value="${i}" ${i===lyIdx?'selected':''}>${esc((x.u||'').split(' ')[0]==='세계사'||(x.u||'').split(' ')[0]==='한국사'?x.u.split(' ')[0]+' ':'')}${esc(x.lab||x.n)} · ${esc(x.t)}</option>`).join('')}</select><button type="button" class="nav" id="lyn" ${lyIdx<eps.length-1?'':'disabled'}>▶</button></div>
 <div class="lybar"><span id="lycnt">빈칸 ${k}개 · 확인 0개</span><button type="button" id="lyall">정답 모두 보기</button><button type="button" id="lyhide">다시 가리기</button>${e.url?'<button type="button" id="lyplay">▶ 노래 듣기</button>':''}</div>
 <div class="lyr">${html}</div>
 <div class="lyend"><button type="button" class="go" id="lynx">${lyIdx<eps.length-1?'다음 곡 빈칸 채우기 ▶':'처음 곡으로 ↺'}</button></div>`;
 const cnt=()=>{const o=p.querySelectorAll('.blk.open').length;$('lycnt').textContent=`빈칸 ${k}개 · 확인 ${o}개`};
 p.querySelectorAll('.blk').forEach(b=>b.onclick=()=>{b.classList.toggle('open');cnt()});
 $('lyall').onclick=()=>{p.querySelectorAll('.blk').forEach(b=>b.classList.add('open'));cnt()};
 $('lyhide').onclick=()=>{p.querySelectorAll('.blk').forEach(b=>b.classList.remove('open'));cnt()};
 if(e.url)$('lyplay').onclick=()=>open(e);
 const go=i=>{lyIdx=i;LS.set('amgi-ly-'+cur,eps[i].n);renderLyric();const t=$('modes').getBoundingClientRect().top+scrollY-70;scrollTo({top:t,behavior:'smooth'})};
 $('lys').onchange=ev=>go(+ev.target.value);
 $('lyp').onclick=()=>lyIdx&&go(lyIdx-1);$('lyn').onclick=()=>lyIdx<eps.length-1&&go(lyIdx+1);
 $('lynx').onclick=()=>go(lyIdx<eps.length-1?lyIdx+1:0)}

/* ---------- share (카톡 등) ---------- */
function toast(t){let el=$('amgiToast');if(!el){el=document.createElement('div');el.id='amgiToast';$('amgi-home').appendChild(el)}el.textContent=t;el.classList.add('on');clearTimeout(el._t);el._t=setTimeout(()=>el.classList.remove('on'),2600)}
async function shareSite(extra){const url='https://www.amgissam.com/';
 const text=(extra?extra+'\n\n':'')+'🎵 음악처럼 듣다 보면, 역사가 외워진다!\n중2 역사 · 고1 한국사 암기송 + 내용정리 + 20문제 + 오답노트 (무료)\n👉 '+url;
 if(navigator.share){try{await navigator.share({title:'암기쌤 - 노래로 외우는 역사',text,url});return}catch(e){if(e&&e.name==='AbortError')return}}
 try{await navigator.clipboard.writeText(text);toast('복사했어요! 카톡 대화창에 붙여 넣어 보내 주세요 📋')}catch(e){prompt('아래 내용을 복사해서 카톡에 붙여 넣어 주세요',text)}}
document.querySelectorAll('.js-share').forEach(b=>b.onclick=e=>{e.preventDefault();shareSite()});

/* ---------- start ---------- */
if(!cur||!C[cur])cur='w';render();
})();