window.SCRIPT={dur:63,title:'임진왜란 한눈에 지도',
theme:{sea1:'#8fb9b4',sea2:'#6f9e9c',grid:'rgba(90,60,30,0.12)',other:'#d9c79a',otherStroke:'rgba(110,80,40,0.35)',land:'#ecd9a6',coast:'#6b4a2b',noise:30,vignette:'rgba(70,40,10,0.55)'},
legend:[['#d8262f','일본군'],['#2f6fe0','조선·명군'],['#2bb24c','의병']],
places:{부산진:[129.06,35.13],동래:[129.08,35.21],대마도:[129.3,34.45],충주:[127.92,36.97],한양:[126.98,37.57],평양:[125.75,39.02],의주:[124.53,40.2],
 여수:[127.74,34.74],옥포:[128.70,34.89],사천:[128.05,34.95],한산도:[128.48,34.78],진주:[128.08,35.19],행주:[126.82,37.60],의령:[128.26,35.32],금산:[127.49,36.11],
 담양:[126.99,35.32],길주:[129.33,40.96],묘향산:[126.25,40.0],칠천량:[128.55,34.98],명량:[126.31,34.57],노량:[127.87,34.94]},
cam:[{lon:127.8,lat:37.0,s:150},{t:7.0,d:1.2,lon:127.7,lat:36.6,s:165},{t:12.1,d:1.4,lon:126.9,lat:38.7,s:118},{t:16.8,d:1.6,lon:128.15,lat:35.0,s:680},
 {t:25.0,d:1.2,lon:128.47,lat:34.8,s:1700},{t:30.9,d:1.4,lon:127.6,lat:36.4,s:150},{t:35.4,d:1.2,lon:127.5,lat:37.4,s:108},{t:43.4,d:1.2,lon:127.7,lat:35.9,s:175},
 {t:47.2,d:1.3,lon:126.33,lat:34.6,s:1500},{t:52.4,d:1.3,lon:127.9,lat:35.0,s:520}],
lines:[],
arrows:[
 {t:3.0,d:1.4,until:7.4,pts:['대마도',[129.15,34.85],[129.07,35.08]],color:'#d8262f',icon:'⛵'},
 {t:7.3,d:2.4,until:16.6,pts:[[129.06,35.25],[128.75,35.5],[128.6,35.9],[128.16,36.41],[127.92,36.97],[127.4,37.3],[127.02,37.53]],color:'#d8262f',w:13},
 {t:7.6,d:2.4,until:16.6,pts:[[129.12,35.3],[129.22,35.84],[128.7,36.5],[128.3,36.9],[127.7,37.4],[127.06,37.6]],color:'#d8262f',w:13},
 {t:7.9,d:2.4,until:16.6,pts:[[128.88,35.25],[128.28,35.92],[127.99,36.22],[127.49,36.64],[127.1,37.2],[126.97,37.48]],color:'#d8262f',w:13},
 {t:12.4,d:1.8,until:16.6,pts:[[126.95,37.68],[126.55,37.97],[126.0,38.6],[125.8,38.93]],color:'#d8262f'},
 {t:12.7,d:2.2,until:16.6,pts:[[127.1,37.7],[127.44,39.1],[128.4,40.3],[129.33,40.96],[129.7,42.1]],color:'#d8262f'},
 {t:13.4,d:2.2,until:16.6,pts:[[126.9,37.62],[126.5,38.2],[125.9,39.0],[125.1,39.7],[124.62,40.12]],color:'#ffb400',w:12,icon:'👑',isz:56},
 {t:18.2,d:1.4,until:24.9,pts:[[127.8,34.66],[128.2,34.58],[128.55,34.7],[128.66,34.85]],color:'#2f6fe0',w:10,alpha:0.85},
 {t:21.6,d:1.3,until:24.9,pts:[[128.55,34.72],[128.25,34.8],[128.07,34.9]],color:'#2f6fe0',w:10,alpha:0.85},
 {t:40.0,d:1.6,until:43.4,pts:[[124.6,40.1],[125.1,39.7],[125.7,39.1]],color:'#2f6fe0',icon:'⚔️',isz:50},
 {t:43.8,d:1.3,until:47.2,pts:[[129.3,34.3],[129.15,34.8],[129.05,35.08]],color:'#d8262f',icon:'⛵'},
 {t:44.3,d:2.0,until:47.2,pts:[[128.9,35.3],[128.3,35.9],[127.7,36.5],[127.2,36.85]],color:'#d8262f'}],
pins:[
 {t:4.0,until:7.4,at:'부산진',text:'부산진성\n정발',color:'#d8262f',side:'l'},
 {t:4.7,until:7.4,at:'동래',text:'동래성\n송상현',color:'#d8262f',side:'u',dx:-40},
 {t:8.6,until:12.2,at:'충주',text:'탄금대\n신립 패배',color:'#d8262f',side:'l'},
 {t:10.4,until:16.6,at:'한양',text:'한양 함락',color:'#d8262f',side:'l'},
 {t:14.0,until:16.6,at:'평양',text:'평양 함락',color:'#d8262f',side:'l'},
 {t:15.4,until:16.6,at:'의주',text:'선조 피란',color:'#ffb400',side:'r',dy:-60},
 {t:17.2,until:30.6,at:'여수',text:'전라 좌수영\n이순신',color:'#2f6fe0',side:'d',icon:'⚓',isz:50},
 {t:19.4,until:24.9,at:'옥포',text:'① 옥포 해전\n첫 승리',color:'#2f6fe0',side:'u',dx:-60},
 {t:22.8,until:24.9,at:'사천',text:'② 사천 해전\n거북선 첫 출전',color:'#2f6fe0',side:'u',icon:'🐢',isz:70},
 {t:31.2,until:35.3,at:'한산도',text:'한산도 대첩\n이순신',color:'#2f6fe0',side:'r',dy:40},
 {t:31.9,until:35.3,at:'진주',text:'진주 대첩\n김시민',color:'#2f6fe0',side:'l'},
 {t:32.6,until:35.3,at:'행주',text:'행주 대첩\n권율 (1593)',color:'#2f6fe0',side:'l'},
 {t:35.8,until:43.4,at:'의령',text:'곽재우\n홍의장군',color:'#2bb24c',side:'r',sz:36},
 {t:36.4,until:43.4,at:'금산',text:'조헌',color:'#2bb24c',side:'r',sz:36},
 {t:36.9,until:43.4,at:'담양',text:'고경명',color:'#2bb24c',side:'l',sz:36},
 {t:37.4,until:43.4,at:'길주',text:'정문부',color:'#2bb24c',side:'l',sz:36},
 {t:37.9,until:43.4,at:'묘향산',text:'승병\n휴정·유정',color:'#2bb24c',side:'r',sz:36},
 {t:41.4,until:43.4,at:'평양',text:'평양성 탈환',color:'#2f6fe0',side:'r'},
 {t:45.2,until:47.2,at:'칠천량',text:'칠천량 패배\n원균',color:'#d8262f',side:'u'},
 {t:53.4,until:55.9,at:'노량',text:'노량 해전\n이순신 전사',color:'#2f6fe0',side:'u'}],
years:[{t:0,y:'1592'},{t:2.8,y:'1592 (선조)'},{t:31,y:'1592~1593'},{t:43.5,y:'1597'},{t:52.4,y:'1598'}],
caps:[
 {t:2.8,until:7.0,text:'일본군 침략\n[부산진·동래성] 함락',sub:'1592년 4월 · 임진왜란 시작'},
 {t:7.2,until:12.0,text:'[탄금대] 신립 패배\n→ 약 20일 만에 [한양] 함락',sz:70,sub:'일본군 세 갈래로 북상'},
 {t:12.2,until:16.6,text:'선조, [의주]로 피란',sub:'평양까지 함락 → 명에 지원 요청'},
 {t:18.2,until:21.6,text:'[옥포 해전] 첫 승리!',sub:'이순신 · 조선 수군 반격 시작'},
 {t:21.8,until:24.9,text:'[사천 해전]\n거북선 첫 출전!'},
 {t:25.2,until:30.8,text:'[한산도 대첩]\n= [학익진] 전법!',sub:'학 날개 모양으로 감싸서 공격'},
 {t:31.0,until:35.3,text:'3대첩\n[한산도·진주·행주]',sub:'진주: 김시민 · 행주: 권율'},
 {t:35.5,until:39.8,text:'전국에서 [의병] 활약!',sub:'빨간 옷 홍의장군 곽재우 · 조헌 · 고경명 · 정문부'},
 {t:40.0,until:43.4,text:'조·명 연합군\n[평양성 탈환]',sub:'1593년 1월'},
 {t:43.6,until:47.2,text:'1597 [정유재란]',sub:'휴전 협상 실패 → 다시 침략 · 칠천량 패배'},
 {t:47.4,until:52.3,text:'[명량 해전]\n13척으로 승리!',sub:'1597 · 울돌목의 빠른 물살 이용'},
 {t:52.5,until:55.9,text:'[노량 해전] → 전쟁 끝',sub:'1598 · "나의 죽음을 알리지 말라"'}],
says:[{t:0.8,until:2.6,who:'g',text:'지도로 1분 만에 끝!'},{t:13.6,until:16.4,who:'b',text:'임금님 어디 가세요~'},
 {t:22.2,until:24.8,who:'g',text:'등에 쇠못 박은 거북선!'},{t:25.7,until:27.9,who:'b',text:'학 날개처럼 쫙~ 포위!'}],
stamps:[{t:26.2,until:30.2},{t:31.6,until:35.0},{t:48.0,until:51.8}],
booms:[3.0,19.4,22.8,28.6,49.6],
hook:{until:2.6,lines:['[임진왜란]','지도로 1분 컷!']},
quiz:{t:56.0,reveal:4.4,q:'학익진 전법으로 크게 이긴\n해전은?',c:['옥포 해전','사천 해전','한산도 대첩','명량 해전'],ans:2,exp:'정답 ③ [한산도 대첩] (1592)'},
outro:{t:60.8}};
// ---- 학익진 · 명량 장면
SCRIPT.custom=function(t,layer){if(layer!=='over')return;
 const bA=(x,y,p)=>boom(x,y,p,70);
 // 옥포/사천 폭발
 [[19.4,'옥포'],[22.8,'사천']].forEach(([t0,k])=>{const [x,y]=P(...SCRIPT.places[k]);for(let j=0;j<3;j++)bA(x+(j-1)*30,y+10*j,(t-t0-j*0.15)/0.9);});
 if(t>25.5&&t<31.2){const a=fadeA(t,25.5,31.0,0.4);g.save();g.globalAlpha=a;const cx=540,cy=820;
  // 일본 함대
  const jp=clamp((t-25.6)/2.4);
  for(let r=0;r<3;r++)for(let c=0;c<4;c++){const sink=clamp((t-29.0-(r*4+c)*0.08)/1.0);if(sink>=1)continue;
   const x=cx+(c-1.5)*70+(r%2)*20,y=lerp(520,770,eio(jp))+r*62;g.save();g.globalAlpha=a*(1-sink);g.translate(0,sink*20);ship(x,y,0.95,'#d8262f',1,false);g.restore();
   if(t>28.6)boom(x,y-10,(t-28.6-((r*4+c)*0.13)%1.2)/0.7,60);}
  // 조선 함대: 유인 후 학익진
  const n=11,sp=eio(clamp((t-26.8)/1.8));
  for(let i=0;i<n;i++){const th=(20+140*i/(n-1))*Math.PI/180;const ex=cx+Math.cos(th)*330,ey=cy+40+Math.sin(th)*300;
   const sx=cx+(i-5)*44,sy=lerp(1000,1120,clamp((t-25.6)/1.2));const x=lerp(sx,ex,sp),y=lerp(sy,ey,sp);
   ship(x,y,0.95,'#2f6fe0',x<cx?1:-1,i==5||i==3||i==7);
   if(t>28.4&&t<30.4&&((Math.floor(t*6)+i)%3==0)){g.strokeStyle='#ffe08a';g.lineWidth=4;g.beginPath();g.moveTo(x,y-10);g.lineTo(lerp(x,cx,0.55),lerp(y,cy-20,0.55));g.stroke();}}
  if(t>28.0){const q=clamp((t-28.0)/0.6);g.globalAlpha=a*q;g.setLineDash([14,12]);g.strokeStyle='#FFD36B';g.lineWidth=6;g.beginPath();g.arc(cx,cy+40,380,20*Math.PI/180,160*Math.PI/180);g.stroke();g.setLineDash([]);
   otext('학익진 (학 날개 진형)',cx,1290,56,'#FFD36B','#000',10);}
  g.restore();}
 if(t>47.6&&t<52.6){const a=fadeA(t,47.6,52.4,0.4);g.save();g.globalAlpha=a;const [mx,my]=P(...SCRIPT.places['명량']);
  for(let i=0;i<13;i++){const x=mx-150+(i%5)*70+((i/5|0)%2)*30,y=my+170+(i/5|0)*55;ship(x,y,0.8,'#2f6fe0',1,i==6);}
  for(let i=0;i<40;i++){const sink=clamp((t-49.6-i*0.04)/1.0);if(sink>=1)continue;const adv=eio(clamp((t-47.6)/1.8));
   const x=mx-380+(i%10)*84+((i/10|0)%2)*40,y=lerp(330,560,adv)+(i/10|0)*52;g.save();g.globalAlpha=a*(1-sink);ship(x,y,0.7,'#d8262f',-1,false);g.restore();
   if(t>49.6)boom(x,y,(t-49.6-i*0.04)/0.6,45);}
  const q=eob(clamp((t-48.2)/0.5));g.translate(540,1290);g.scale(q,q);rich('[13척] vs 133척',0,0,92,'#fff','#4fa3ff',16);
  g.restore();}
};
