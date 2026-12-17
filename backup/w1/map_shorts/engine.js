// 암기쌤 지도 숏츠 엔진 (1080x1920, render(t))
const W=1080,H=1920;
const cv=document.getElementById('c');const g=cv.getContext('2d');
const COSL=Math.cos(37.5*Math.PI/180);
let cam={lon:127.6,lat:37.9,s:166};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const eob=x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);};
const lerp=(a,b,p)=>a+(b-a)*p;
function P(lon,lat){return [W/2+(lon-cam.lon)*cam.s*COSL,H/2-(lat-cam.lat)*cam.s];}
const AV={};['g','b'].forEach(k=>{const i=new Image();i.src='av_'+k+'.png';AV[k]=i;});
const S=window.SCRIPT;const TH=S.theme;
const PL=S.places;
const at=a=>typeof a==='string'?PL[a]:a;

// ---------- camera
function camAt(t){let prev={...S.cam[0]};let cur={...prev};
  for(let i=1;i<S.cam.length;i++){const k=S.cam[i];if(t<k.t)break;const p=eio(clamp((t-k.t)/k.d));
    cur={lon:lerp(prev.lon,k.lon,p),lat:lerp(prev.lat,k.lat,p),s:Math.exp(lerp(Math.log(prev.s),Math.log(k.s),p))};prev={lon:k.lon,lat:k.lat,s:k.s};}
  return cur;}

// ---------- text helpers
const F=(sz,w)=>`${w||900} ${sz}px KR`;
function otext(txt,x,y,sz,fill,stroke,sw,align){g.font=F(sz);g.textAlign=align||'center';g.textBaseline='middle';
  g.lineJoin='round';g.lineWidth=sw||sz*0.18;g.strokeStyle=stroke||'#000';g.strokeText(txt,x,y);g.fillStyle=fill||'#fff';g.fillText(txt,x,y);}
// rich: "abc [gold] def"
function rich(line,x,y,sz,base,hi,sw){const parts=[];let re=/\[([^\]]+)\]|([^\[]+)/g,m;
  while(m=re.exec(line))parts.push(m[1]?{t:m[1],h:1}:{t:m[2],h:0});
  g.font=F(sz);let tw=parts.reduce((a,p)=>a+g.measureText(p.t).width,0);let cx=x-tw/2;
  g.textAlign='left';g.textBaseline='middle';g.lineJoin='round';
  for(const p of parts){g.lineWidth=sw||sz*0.2;g.strokeStyle='#000';g.strokeText(p.t,cx,y);g.fillStyle=p.h?hi:base;g.fillText(p.t,cx,y);cx+=g.measureText(p.t).width;}
  return tw;}
function rrect(x,y,w,h,r){g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath();}

// ---------- map
let texture=null;
function makeTexture(){const c=document.createElement('canvas');c.width=256;c.height=256;const x=c.getContext('2d');
  const id=x.createImageData(256,256);for(let i=0;i<id.data.length;i+=4){const v=Math.random()*40;id.data[i]=id.data[i+1]=id.data[i+2]=v;id.data[i+3]=TH.noise||18;}
  x.putImageData(id,0,0);texture=g.createPattern(c,'repeat');}
function polyPath(rings){const p=new Path2D();for(const r of rings){let first=true;for(const [lo,la] of r){const [x,y]=P(lo,la);if(first){p.moveTo(x,y);first=false;}else p.lineTo(x,y);}p.closePath();}return p;}
function drawMap(){
  const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,TH.sea1);gr.addColorStop(1,TH.sea2);g.fillStyle=gr;g.fillRect(0,0,W,H);
  // grid
  g.strokeStyle=TH.grid;g.lineWidth=1.5;g.setLineDash([]);
  for(let lo=118;lo<=134;lo++){const [x]=P(lo,0);g.beginPath();g.moveTo(x,0);g.lineTo(x,H);g.stroke();}
  for(let la=30;la<=46;la++){const [,y]=P(0,la);g.beginPath();g.moveTo(0,y);g.lineTo(W,y);g.stroke();}
  for(const k of ['CHN','RUS','JPN']){const p=polyPath(MAP[k]);g.fillStyle=TH.other;g.fill(p);g.strokeStyle=TH.otherStroke;g.lineWidth=2;g.stroke(p);}
  const kp=polyPath(MAP.KOR.concat(MAP.PRK));window._kp=kp;
  g.save();g.translate(6,10);g.fillStyle='rgba(0,0,0,0.30)';g.fill(kp);g.restore();
  g.strokeStyle=TH.coast;g.lineWidth=6;g.stroke(kp);
  g.fillStyle=TH.land;g.fill(kp);
  if(texture){g.fillStyle=texture;g.fill(kp);}
  if(TH.modernBorder){const pb=polyPath(MAP.PRK);g.strokeStyle='rgba(255,255,255,0.0)';}
}

// ---------- fronts (6·25)
function resample(pts,n){const d=[0];for(let i=1;i<pts.length;i++)d.push(d[i-1]+Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));
  const L=d[d.length-1],o=[];for(let k=0;k<n;k++){const s=L*k/(n-1);let i=1;while(i<d.length-1&&d[i]<s)i++;const p=(s-d[i-1])/(d[i]-d[i-1]||1);
  o.push([lerp(pts[i-1][0],pts[i][0],p),lerp(pts[i-1][1],pts[i][1],p)]);}return o;}
const FR={};if(S.fronts)for(const k in S.fronts)FR[k]=resample(S.fronts[k],80);
function frontAt(t){if(!S.frontKeys)return null;let prev=FR[S.frontKeys[0].key],cur=prev;
  for(let i=1;i<S.frontKeys.length;i++){const k=S.frontKeys[i];if(t<k.t)break;const p=eio(clamp((t-k.t)/k.d));const nx=FR[k.key];
    cur=prev.map((q,j)=>[lerp(q[0],nx[j][0],p),lerp(q[1],nx[j][1],p)]);prev=nx;}
  return cur;}
function drawFront(t){const f=frontAt(t);if(!f)return;
  const wob=(S.wobble&&t>S.wobble[0]&&t<S.wobble[1])?1:0;
  const fp=f.map(([lo,la],j)=>[lo,la+(wob?0.12*Math.sin(t*5+j*0.5)*Math.sin((t-S.wobble[0])*Math.PI/(S.wobble[1]-S.wobble[0])):0)]);
  g.save();g.clip(window._kp);
  g.fillStyle=TH.southFill;g.fillRect(0,0,W,H);
  const e=fp[fp.length-1],w=fp[0];g.beginPath();
  fp.forEach(([lo,la],j)=>{const [x,y]=P(lo,la);j?g.lineTo(x,y):g.moveTo(x,y);});
  for(const q of [[133,e[1]],[133,46],[121,46],[121,w[1]]]){const [x,y]=P(...q);g.lineTo(x,y);}
  g.closePath();g.fillStyle=TH.northFill;g.fill();
  g.beginPath();fp.forEach(([lo,la],j)=>{const [x,y]=P(lo,la);j?g.lineTo(x,y):g.moveTo(x,y);});
  g.strokeStyle='#fff';g.lineWidth=7;g.setLineDash([]);g.stroke();g.strokeStyle='#d4232c';g.lineWidth=4;g.setLineDash([18,10]);g.stroke();g.setLineDash([]);
  g.restore();}

// ---------- splines
function spline(pts,n=14){if(pts.length<3)return pts.length==2?Array.from({length:n+1},(_,i)=>[lerp(pts[0][0],pts[1][0],i/n),lerp(pts[0][1],pts[1][1],i/n)]):pts;
  const o=[];for(let i=0;i<pts.length-1;i++){const p0=pts[i-1]||pts[i],p1=pts[i],p2=pts[i+1],p3=pts[i+2]||p2;
  for(let k=0;k<n;k++){const t=k/n,t2=t*t,t3=t2*t;o.push([0,1].map(a=>0.5*((2*p1[a])+(-p0[a]+p2[a])*t+(2*p0[a]-5*p1[a]+4*p2[a]-p3[a])*t2+(-p0[a]+3*p1[a]-3*p2[a]+p3[a])*t3)));}}
  o.push(pts[pts.length-1]);return o;}
function partial(sp,p){const d=[0];for(let i=1;i<sp.length;i++)d.push(d[i-1]+Math.hypot(sp[i][0]-sp[i-1][0],sp[i][1]-sp[i-1][1]));
  const L=d[d.length-1]*p;const o=[sp[0]];for(let i=1;i<sp.length;i++){if(d[i]<=L)o.push(sp[i]);else{const q=(L-d[i-1])/(d[i]-d[i-1]||1);o.push([lerp(sp[i-1][0],sp[i][0],q),lerp(sp[i-1][1],sp[i][1],q)]);break;}}return o;}
function strokePts(pts){g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));}
function fadeA(t,a,b,f=0.35){return clamp((t-a)/f)*(b==null?1:clamp((b-t)/f));}

function drawLines(t){for(const L of S.lines||[]){if(t<L.t||(L.until&&t>L.until+0.4))continue;const a=fadeA(t,L.t,L.until,0.3);
  const sp=(L.smooth?spline(L.pts.map(at)):L.pts.map(at)).map(q=>P(...q));const p=eio(clamp((t-L.t)/(L.d||1)));const pp=partial(sp,p);
  g.save();g.globalAlpha=a;g.lineJoin='round';g.lineCap='round';
  if(L.glow){g.shadowColor=L.glow;g.shadowBlur=24;}
  strokePts(pp);g.strokeStyle='rgba(0,0,0,0.75)';g.lineWidth=(L.w||8)+8;g.setLineDash([]);g.stroke();g.shadowBlur=0;
  g.strokeStyle=L.color;g.lineWidth=L.w||8;g.setLineDash(L.dash||[]);g.stroke();g.setLineDash([]);
  if(L.label&&p>0.95){const q=sp[Math.floor((L.lpos||0.5)*(sp.length-1))];const lx=q[0]+(L.lx||0),ly=q[1]+(L.ly||-40);
    g.globalAlpha=a*clamp((p-0.95)*20);g.font=F(L.lsz||40);const tw=g.measureText(L.label).width;rrect(lx-tw/2-18,ly-32,tw+36,64,14);g.fillStyle=L.lbg||'rgba(0,0,0,0.72)';g.fill();
    otext(L.label,lx,ly+2,L.lsz||40,L.lcol||L.color,'#000',6);}
  g.restore();}}

function drawArrows(t){for(const A of S.arrows||[]){if(t<A.t||t>(A.until||1e9)+0.4)continue;const a=fadeA(t,A.t,A.until,0.4);
  const sp=spline(A.pts.map(at)).map(q=>P(...q));const p=eio(clamp((t-A.t)/(A.d||1.2)));const pp=partial(sp,p);if(pp.length<2)continue;
  const w=A.w||16;g.save();g.globalAlpha=a*(A.alpha||1);g.lineJoin='round';g.lineCap='round';
  strokePts(pp);g.strokeStyle='#fff';g.lineWidth=w+10;g.stroke();g.strokeStyle=A.color;g.lineWidth=w;g.stroke();
  if(p>=1){g.strokeStyle='rgba(255,255,255,0.55)';g.lineWidth=w*0.35;g.setLineDash([w*0.9,w*1.6]);g.lineDashOffset=-t*90;g.stroke();g.setLineDash([]);}
  const [x2,y2]=pp[pp.length-1],[x1,y1]=pp[Math.max(0,pp.length-3)];const ang=Math.atan2(y2-y1,x2-x1);const hs=w*2.3;
  g.translate(x2,y2);g.rotate(ang);g.beginPath();g.moveTo(hs*0.9,0);g.lineTo(-hs*0.6,hs*0.85);g.lineTo(-hs*0.6,-hs*0.85);g.closePath();
  g.lineWidth=7;g.strokeStyle='#fff';g.stroke();g.fillStyle=A.color;g.fill();
  if(A.icon){g.rotate(-ang);g.font=`${A.isz||60}px "Noto Color Emoji"`;g.textAlign='center';g.textBaseline='middle';g.fillText(A.icon,0,-(A.isz||60)*0.85);}
  g.restore();
  if(A.label&&p>0.3){const q=sp[Math.floor((A.lpos||0.5)*(sp.length-1))];g.save();g.globalAlpha=a*clamp((p-0.3)*4);otext(A.label,q[0]+(A.lx||0),q[1]+(A.ly||0),A.lsz||38,A.lcol||'#fff','#000',8);g.restore();}
}}

function drawPins(t){for(const N of S.pins||[]){if(t<N.t||t>(N.until||1e9)+0.4)continue;const a=fadeA(t,N.t,N.until,0.3);
  const [x,y]=P(...at(N.at));const p=clamp((t-N.t)/0.45);const sc=eob(p);g.save();g.globalAlpha=a;g.translate(x,y);
  // pulse
  const pr=(t-N.t)%1.4/1.4;g.beginPath();g.arc(0,0,14+pr*40,0,7);g.strokeStyle=N.color||'#ffd36b';g.globalAlpha=a*(1-pr)*0.8;g.lineWidth=5;g.stroke();g.globalAlpha=a;
  g.scale(sc,sc);
  if(N.icon){g.font=`${N.isz||58}px "Noto Color Emoji"`;g.textAlign='center';g.textBaseline='middle';g.fillText(N.icon,0,0);}
  else{g.beginPath();g.arc(0,0,15,0,7);g.fillStyle=N.color||'#ffd36b';g.fill();g.lineWidth=6;g.strokeStyle='#fff';g.stroke();}
  if(N.text){const sz=N.sz||40;g.font=F(sz);const lines=N.text.split('\n');const tw=Math.max(...lines.map(l=>g.measureText(l).width));
    const side=N.side||'r';const bh=lines.length*sz*1.15+26;let bx=side=='r'?34:side=='l'?-34-tw-36:-tw/2-18,by=side=='u'?-bh-40:side=='d'?40:-bh/2;
    if(N.dx)bx+=N.dx;if(N.dy)by+=N.dy;
    rrect(bx,by,tw+36,bh,16);g.fillStyle=N.bg||'rgba(255,255,255,0.95)';g.fill();g.lineWidth=5;g.strokeStyle=N.color||'#ffd36b';g.stroke();
    lines.forEach((l,i)=>{g.font=F(i?sz*0.8:sz);g.fillStyle=i?'#555':(N.tcol||'#111');g.textAlign='center';g.textBaseline='middle';g.fillText(l,bx+18+tw/2,by+13+sz*0.6+i*sz*1.15);});}
  g.restore();}}

// ---------- ships
function ship(x,y,sc,col,dir,turtle){g.save();g.translate(x,y);g.scale(sc*(dir||1),sc);
  g.beginPath();g.moveTo(-30,0);g.lineTo(30,0);g.lineTo(22,12);g.lineTo(-24,12);g.closePath();g.fillStyle=col;g.fill();g.lineWidth=3;g.strokeStyle='#111';g.stroke();
  if(turtle){g.scale(dir||1,1);g.font='44px "Noto Color Emoji"';g.textAlign='center';g.textBaseline='middle';g.fillText('🐢',0,-14);}
  else{g.beginPath();g.moveTo(0,-2);g.lineTo(0,-40);g.lineTo(20,-10);g.closePath();g.fillStyle='#f4ecd8';g.fill();g.stroke();}
  g.restore();}
function boom(x,y,p,r){if(p<=0||p>=1)return;g.save();g.globalAlpha=1-p;const rr=r*(0.3+p);
  const gr=g.createRadialGradient(x,y,0,x,y,rr);gr.addColorStop(0,'#fff8c0');gr.addColorStop(0.4,'#ff9a2a');gr.addColorStop(1,'rgba(255,60,0,0)');g.fillStyle=gr;g.beginPath();g.arc(x,y,rr,0,7);g.fill();g.restore();}

// ---------- overlays
function header(t){const gr=g.createLinearGradient(0,0,0,420);gr.addColorStop(0,'rgba(0,0,0,0.82)');gr.addColorStop(0.75,'rgba(0,0,0,0.35)');gr.addColorStop(1,'rgba(0,0,0,0)');
  g.fillStyle=gr;g.fillRect(0,0,W,420);
  g.fillStyle='rgba(255,255,255,0.18)';g.fillRect(0,0,W,12);g.fillStyle='#FFD36B';g.fillRect(0,0,W*clamp(t/S.dur),12);
  // pill
  g.font=F(34);const pill='🎵 암기쌤 · 지도 요점정리';const tw=g.measureText(pill).width;rrect(W/2-tw/2-26,44,tw+52,62,31);g.fillStyle='#FFD36B';g.fill();
  g.fillStyle='#1b1b1b';g.textAlign='center';g.textBaseline='middle';g.fillText(pill,W/2,77);
  otext(S.title,W/2,170,72,'#fff','#000',12);
  // year
  let yi=0;for(let i=0;i<S.years.length;i++)if(t>=S.years[i].t)yi=i;const Y=S.years[yi];const p=clamp((t-Y.t)/0.35);
  g.save();g.beginPath();g.rect(0,215,W,110);g.clip();
  if(yi>0&&p<1){const Yp=S.years[yi-1];otext(Yp.y,W/2,272-p*100,84,'#FFD36B','#000',14);}
  otext(Y.y,W/2,272+(1-eio(p))*100,84,'#FFD36B','#000',14);g.restore();
  // legend
  if(S.legend){let lx=W/2-(S.legend.length*250)/2;g.font=F(30);for(const [c,txt] of S.legend){rrect(lx,342,34,34,8);g.fillStyle=c;g.fill();g.lineWidth=3;g.strokeStyle='#fff';g.stroke();
    g.textAlign='left';otext(txt,lx+46,360,30,'#fff','#000',7,'left');lx+=250+(txt.length>8?40:0);}}
}
function caption(t){for(const C of S.caps){if(t<C.t||t>C.until)continue;const p=clamp((t-C.t)/0.3),q=clamp((C.until-t)/0.2);
  g.save();g.globalAlpha=Math.min(p*3,1)*q;const y=1450+(1-eob(p))*60;
  const gr=g.createLinearGradient(0,1300,0,1700);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(0.35,'rgba(0,0,0,0.55)');gr.addColorStop(1,'rgba(0,0,0,0.0)');g.fillStyle=gr;g.fillRect(0,1300,W,400);
  const lines=C.text.split('\n');lines.forEach((l,i)=>rich(l,W/2,y+i*92-(lines.length-1)*46,C.sz||80,'#fff','#FFD36B',16));
  if(C.sub)otext(C.sub,W/2,y+(lines.length-1)*46+100,46,'#cfe8ff','#000',9);
  g.restore();}}
function say(t){for(const Q of S.says||[]){if(t<Q.t||t>Q.until)continue;const p=clamp((t-Q.t)/0.4),q=clamp((Q.until-t)/0.2);
  g.save();g.globalAlpha=q;const x=150,y=1215+Math.sin(t*4)*5;g.translate(x,y);g.scale(eob(p),eob(p));
  g.beginPath();g.arc(0,0,92,0,7);g.fillStyle=Q.who=='g'?'#ff4fa3':'#2fb36b';g.fill();
  if(AV[Q.who].complete)g.drawImage(AV[Q.who],-84,-84,168,168);g.beginPath();g.arc(0,0,84,0,7);g.lineWidth=6;g.strokeStyle='#fff';g.stroke();
  g.font=F(48);const tw=Math.min(g.measureText(Q.text).width,700);const bx=112,by=-50;rrect(bx,by,tw+50,100,30);g.fillStyle='#fff';g.fill();g.lineWidth=5;g.strokeStyle=Q.who=='g'?'#ff4fa3':'#2fb36b';g.stroke();
  g.beginPath();g.moveTo(bx+4,by+40);g.lineTo(bx-26,by+62);g.lineTo(bx+8,by+70);g.closePath();g.fillStyle='#fff';g.fill();
  g.fillStyle='#1d1d1d';g.textAlign='left';g.textBaseline='middle';g.fillText(Q.text,bx+25,by+52,700);g.restore();}}
function stamp(t){for(const St of S.stamps||[]){if(t<St.t||t>St.until)continue;const p=clamp((t-St.t)/0.25);const q=clamp((St.until-t)/0.2);
  g.save();g.globalAlpha=q;g.translate(St.x||800,St.y||470);g.rotate(-0.17+(p>=1?Math.sin(t*30)*0.02*clamp(1-(t-St.t-0.25)/0.5):0));const s=lerp(2.6,1,eio(p));g.scale(s,s);
  const txt=St.text||'시험에 나온다!';g.font=F(46);const tw=g.measureText(txt).width;rrect(-tw/2-30,-46,tw+60,92,18);g.fillStyle='rgba(220,30,40,0.92)';g.fill();g.lineWidth=7;g.strokeStyle='#fff';g.stroke();
  g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText(txt,0,3);
  g.font='54px "Noto Color Emoji"';g.fillText('⭐',-tw/2-30,-46);g.restore();}}
function hook(t){const Hk=S.hook;if(t>Hk.until)return;const p=clamp(t/0.5),q=clamp((Hk.until-t)/0.35);
  g.save();g.globalAlpha=q;g.fillStyle='rgba(0,0,0,0.35)';g.fillRect(0,0,W,H);g.translate(W/2,840);const s=eob(p)*(1+0.03*Math.sin(t*6));g.scale(s,s);g.rotate(-0.04);
  Hk.lines.forEach((l,i)=>rich(l,0,i*150-75,i?104:132,'#fff','#FFD36B',22));g.restore();}
function quiz(t){const Z=S.quiz;if(t<Z.t)return;const p=clamp((t-Z.t)/0.4);
  g.save();g.globalAlpha=p;g.fillStyle='rgba(8,12,30,0.78)';g.fillRect(0,0,W,H);g.restore();
  g.save();g.translate(0,(1-eob(p))*200);g.globalAlpha=p;
  otext('Q. 1초 퀴즈!',W/2,470,86,'#FFD36B','#000',14);
  Z.q.split('\n').forEach((l,i)=>otext(l,W/2,600+i*80,62,'#fff','#000',10));
  const rv=Z.t+Z.reveal;
  Z.c.forEach((c,i)=>{const y=780+i*150;const pi=clamp((t-Z.t-0.3-i*0.12)/0.3);if(pi<=0)return;
    g.save();g.globalAlpha=pi;const good=t>=rv&&i==Z.ans,bad=t>=rv&&i!=Z.ans;
    rrect(140,y+10,800,118,26);g.fillStyle='rgba(0,0,0,0.45)';g.fill();
    rrect(140,y,800,118,26);const gr=g.createLinearGradient(0,y,0,y+118);
    if(good){gr.addColorStop(0,'#5fe08a');gr.addColorStop(1,'#1f9a4c');}else{gr.addColorStop(0,'#ffffff');gr.addColorStop(1,'#dfe6f2');}
    g.fillStyle=gr;g.fill();g.lineWidth=6;g.strokeStyle=good?'#FFD36B':'#9aa7bd';g.stroke();
    g.globalAlpha=pi*(bad?0.55:1);g.font=F(54);g.fillStyle=good?'#fff':'#1b2440';g.textAlign='left';g.textBaseline='middle';g.fillText(['①','②','③','④'][i]+' '+c,180,y+62);
    if(bad){g.globalAlpha=pi;g.strokeStyle='#e5262f';g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(860,y+34);g.lineTo(910,y+84);g.moveTo(910,y+34);g.lineTo(860,y+84);g.stroke();}
    if(good){const s=eob(clamp((t-rv)/0.4));g.save();g.translate(880,y+58);g.scale(s,s);g.rotate(t*1.5);g.font='84px "Noto Color Emoji"';g.textAlign='center';g.fillText('⭐',0,4);g.restore();}
    g.restore();});
  if(t<rv){const left=Math.ceil(rv-t);const fr=(rv-t)%1;g.save();g.translate(W/2,1440);g.scale(1+fr*0.3,1+fr*0.3);g.beginPath();g.arc(0,0,78,0,7);g.fillStyle='#e5262f';g.fill();g.lineWidth=8;g.strokeStyle='#fff';g.stroke();otext(String(Math.min(left,3)),0,4,86,'#fff','#000',8);g.restore();}
  else{const s=eob(clamp((t-rv)/0.4));g.save();g.translate(W/2,1440);g.scale(s,s);rich(Z.exp,0,0,58,'#fff','#FFD36B',12);g.restore();}
  g.restore();}
function outro(t){const O=S.outro;if(t<O.t)return;const p=clamp((t-O.t)/0.4);g.save();g.globalAlpha=p;g.fillStyle='rgba(10,14,34,0.92)';g.fillRect(0,0,W,H);
  ['g','b'].forEach((k,i)=>{if(AV[k].complete){const x=W/2+(i?150:-150),y=820+Math.sin(t*5+i)*12;g.beginPath();g.arc(x,y,130,0,7);g.fillStyle=k=='g'?'#ff4fa3':'#2fb36b';g.fill();g.drawImage(AV[k],x-120,y-120,240,240);}});
  rich('시험 때마다 찾아오는 [암기쌤]!',W/2,1060,62,'#fff','#FFD36B',12);rich('구독하고 [다음 지도]도 같이 외워요',W/2,1150,52,'#fff','#FFD36B',10);g.restore();}

function render(t){cam=camAt(t);if(!texture&&TH.noise)makeTexture();
  drawMap();drawFront(t);if(S.custom)S.custom(t,'under');drawLines(t);drawArrows(t);drawPins(t);if(S.custom)S.custom(t,'over');
  header(t);say(t);caption(t);stamp(t);hook(t);quiz(t);outro(t);
  if(TH.vignette){const gr=g.createRadialGradient(W/2,H/2,500,W/2,H/2,1200);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,TH.vignette);g.fillStyle=gr;g.fillRect(0,0,W,H);}
}
// sfx timeline
window.sfxList=function(){const L=[];(S.arrows||[]).forEach(a=>L.push([a.t,'whoosh']));(S.pins||[]).forEach(a=>L.push([a.t,'pop']));
  (S.stamps||[]).forEach(a=>L.push([a.t,'thud']));(S.caps||[]).forEach(a=>L.push([a.t,'swish']));(S.says||[]).forEach(a=>L.push([a.t,'blip']));
  (S.booms||[]).forEach(b=>L.push([b,'boom']));const Z=S.quiz;L.push([Z.t,'quiz']);for(let k=3;k>=1;k--)L.push([Z.t+Z.reveal-k,'tick']);L.push([Z.t+Z.reveal,'ding']);L.push([S.hook?0.05:0,'hook']);L.push([S.outro.t,'outro']);return L;};
window.render=render;
