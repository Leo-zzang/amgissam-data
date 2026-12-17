// 암기쌤 지도 숏츠 엔진 v2 — 영화식 (지형 지도 + 기울기 + 효과)
const W=1080,H=1920,MW=1500,MH=2400;
const cv=document.getElementById('c');const ctx=cv.getContext('2d');
const MC=document.createElement('canvas');MC.width=MW;MC.height=MH;const mg=MC.getContext('2d');
let g=mg; // current drawing ctx
const COSL=Math.cos(37.5*Math.PI/180);
const S=window.SCRIPT,TH=S.theme,PL=S.places;
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const eout=x=>1-Math.pow(1-x,3);
const eob=x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);};
const lerp=(a,b,p)=>a+(b-a)*p;
const at=a=>typeof a==='string'?PL[a]:a;
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);};
let cam={lon:127.6,lat:37.9,s:166,tilt:0.2};
function P(lon,lat){return [MW/2+(lon-cam.lon)*cam.s*COSL,MH/2-(lat-cam.lat)*cam.s];}

// ---------- images
const IMG={};function loadImg(k,src){const i=new Image();i.src=src;IMG[k]=i;}
loadImg('base',TH.base);if(TH.coast)loadImg('coast',TH.coast);
for(const k in (S.sprites||{}))loadImg('sp_'+k,S.sprites[k]);
const BASE={l0:118.5,l1:133.5,a0:31.5,a1:45.0},COAST={l0:125.8,l1:129.4,a0:34.1,a1:35.5};

// ---------- camera
function camAt(t){let prev={...S.cam[0]};prev.tilt=prev.tilt??0.2;let cur={...prev};
  for(let i=1;i<S.cam.length;i++){const k=S.cam[i];if(t<k.t)break;const p=eio(clamp((t-k.t)/k.d));const kt=k.tilt??prev.tilt;
    cur={lon:lerp(prev.lon,k.lon,p),lat:lerp(prev.lat,k.lat,p),s:Math.exp(lerp(Math.log(prev.s),Math.log(k.s),p)),tilt:lerp(prev.tilt,kt,p)};prev={lon:k.lon,lat:k.lat,s:k.s,tilt:kt};}
  // 느린 드리프트(항상 살짝 움직임)
  cur.s*=1+0.025*Math.sin(t*0.35);cur.lon+=0.02*Math.sin(t*0.23)*166/cur.s;cur.lat+=0.015*Math.cos(t*0.19)*166/cur.s;
  return cur;}

// ---------- tilt projection
let TL=null;
function tiltSetup(T){const N=480,s=[],V=[0];for(let i=0;i<=N;i++)s.push((1-T)+2*T*(i/N));
  for(let i=1;i<=N;i++)V.push(V[i-1]+(H/N)*2/(s[i]+s[i-1]));const c=V[N/2];TL={N,s,V:V.map(v=>MH/2+v-c)};}
function toScreen(mx,my){const {N,s,V}=TL;let lo=0,hi=N;if(my<=V[0])lo=hi=0;else if(my>=V[N])lo=hi=N;else{while(hi-lo>1){const m=(lo+hi)>>1;if(V[m]<my)lo=m;else hi=m;}}
  const q=hi>lo?(my-V[lo])/(V[hi]-V[lo]):0;const u=(lo+q)/N;const sc=lerp(s[lo],s[hi],q);return [W/2+(mx-MW/2)*sc,u*H,sc];}
function geoScreen(ll){const [mx,my]=P(...at(ll));return toScreen(mx,my);}
function composite(sx,sy){const {N,s,V}=TL;const bh=H/N;
  ctx.fillStyle=TH.sky||'#0b1622';ctx.fillRect(0,0,W,H);
  for(let i=0;i<N;i++){const sc=(s[i]+s[i+1])/2,srcW=W/sc;ctx.drawImage(MC,MW/2-srcW/2,V[i],srcW,Math.max(0.5,V[i+1]-V[i]),sx,i*bh+sy,W,bh+0.6);}
  // 원근 안개(위쪽)
  const fg=ctx.createLinearGradient(0,0,0,H*0.45);fg.addColorStop(0,TH.haze||'rgba(150,180,200,0.55)');fg.addColorStop(1,'rgba(150,180,200,0)');ctx.fillStyle=fg;ctx.fillRect(0,0,W,H*0.45);}

// ---------- text
const FB=sz=>`${sz}px BHS`,FK=sz=>`900 ${sz}px KR`,FBR=sz=>`${sz}px BR`;
function otext(c,txt,x,y,font,fill,stroke,sw,align){c.font=font;c.textAlign=align||'center';c.textBaseline='middle';c.lineJoin='round';
  if(sw){c.lineWidth=sw;c.strokeStyle=stroke||'#000';c.strokeText(txt,x,y);}c.fillStyle=fill;c.fillText(txt,x,y);}
function rich(c,line,x,y,font,base,hi,sw){const parts=[];let re=/\[([^\]]+)\]|([^\[]+)/g,m;while(m=re.exec(line))parts.push(m[1]?{t:m[1],h:1}:{t:m[2],h:0});
  c.font=font;const tw=parts.reduce((a,p)=>a+c.measureText(p.t).width,0);let cx=x-tw/2;c.textAlign='left';c.textBaseline='middle';c.lineJoin='round';
  for(const p of parts){c.lineWidth=sw;c.strokeStyle='#000';c.strokeText(p.t,cx,y);c.fillStyle=p.h?hi:base;c.fillText(p.t,cx,y);cx+=c.measureText(p.t).width;}return tw;}
function rrect(c,x,y,w,h,r){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();}

// ---------- map layer (in MC)
function drawImgGeo(img,B,ppdW,ppdH){if(!img.complete||!img.naturalWidth)return;
  const lonL=cam.lon-(MW/2)/(cam.s*COSL),lonR=cam.lon+(MW/2)/(cam.s*COSL),latT=cam.lat+(MH/2)/cam.s,latB=cam.lat-(MH/2)/cam.s;
  const l0=Math.max(lonL,B.l0),l1=Math.min(lonR,B.l1),a1=Math.min(latT,B.a1),a0=Math.max(latB,B.a0);if(l1<=l0||a1<=a0)return;
  const iw=img.naturalWidth,ih=img.naturalHeight;const sx=(l0-B.l0)/(B.l1-B.l0)*iw,sw=(l1-l0)/(B.l1-B.l0)*iw,sy=(B.a1-a1)/(B.a1-B.a0)*ih,sh=(a1-a0)/(B.a1-B.a0)*ih;
  const [dx,dy]=P(l0,a1),[dx2,dy2]=P(l1,a0);mg.drawImage(img,sx,sy,sw,sh,dx,dy,dx2-dx,dy2-dy);}
function polyPath(rings){const p=new Path2D();for(const r of rings){let f=true;for(const [lo,la] of r){const [x,y]=P(lo,la);if(f){p.moveTo(x,y);f=false;}else p.lineTo(x,y);}p.closePath();}return p;}
function drawMap(t){mg.fillStyle=TH.sea||'#1b3a5c';mg.fillRect(0,0,MW,MH);drawImgGeo(IMG.base,BASE);
  if(IMG.coast&&cam.s>420){mg.save();mg.globalAlpha=clamp((cam.s-420)/200);drawImgGeo(IMG.coast,COAST);mg.restore();}
  // 경위선
  mg.strokeStyle=TH.grid||'rgba(255,255,255,0.07)';mg.lineWidth=1.5;for(let lo=118;lo<=134;lo++){const [x]=P(lo,0);mg.beginPath();mg.moveTo(x,0);mg.lineTo(x,MH);mg.stroke();}
  for(let la=30;la<=46;la++){const [,y]=P(0,la);mg.beginPath();mg.moveTo(0,y);mg.lineTo(MW,y);mg.stroke();}}

// fronts
function resample(pts,n){const d=[0];for(let i=1;i<pts.length;i++)d.push(d[i-1]+Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));
  const L=d[d.length-1],o=[];for(let k=0;k<n;k++){const s=L*k/(n-1);let i=1;while(i<d.length-1&&d[i]<s)i++;const p=(s-d[i-1])/(d[i]-d[i-1]||1);o.push([lerp(pts[i-1][0],pts[i][0],p),lerp(pts[i-1][1],pts[i][1],p)]);}return o;}
const FR={};if(S.fronts)for(const k in S.fronts)FR[k]=resample(S.fronts[k],90);
function frontAt(t){if(!S.frontKeys)return null;let prev=FR[S.frontKeys[0].key],cur=prev;
  for(let i=1;i<S.frontKeys.length;i++){const k=S.frontKeys[i];if(t<k.t)break;const p=eio(clamp((t-k.t)/k.d));const nx=FR[k.key];cur=prev.map((q,j)=>[lerp(q[0],nx[j][0],p),lerp(q[1],nx[j][1],p)]);prev=nx;}return cur;}
function drawFront(t){const f=frontAt(t);if(!f)return;const wob=(S.wobble&&t>S.wobble[0]&&t<S.wobble[1]);
  const fp=f.map(([lo,la],j)=>[lo,la+(wob?0.14*Math.sin(t*6+j*0.45)*Math.sin((t-S.wobble[0])*Math.PI/(S.wobble[1]-S.wobble[0])):0)+0.012*Math.sin(j*2.3+t*3)]);
  const kp=polyPath(MAP.KOR.concat(MAP.PRK));mg.save();mg.clip(kp);mg.globalCompositeOperation='multiply';
  mg.fillStyle=TH.southTint;mg.fillRect(0,0,MW,MH);
  const e=fp[fp.length-1],w=fp[0];mg.beginPath();fp.forEach(([lo,la],j)=>{const [x,y]=P(lo,la);j?mg.lineTo(x,y):mg.moveTo(x,y);});
  for(const q of [[133,e[1]],[133,46],[121,46],[121,w[1]]]){const [x,y]=P(...q);mg.lineTo(x,y);}mg.closePath();mg.fillStyle=TH.northTint;mg.fill();
  mg.globalCompositeOperation='source-over';
  mg.beginPath();fp.forEach(([lo,la],j)=>{const [x,y]=P(lo,la);j?mg.lineTo(x,y):mg.moveTo(x,y);});
  mg.shadowColor='#ff3b2f';mg.shadowBlur=26;mg.strokeStyle='rgba(255,70,50,0.95)';mg.lineWidth=9;mg.stroke();mg.shadowBlur=0;
  mg.strokeStyle='#fff3c0';mg.lineWidth=3;mg.setLineDash([22,14]);mg.lineDashOffset=-t*40;mg.stroke();mg.setLineDash([]);mg.restore();}

// splines
function spline(pts,n=16){if(pts.length==2)return Array.from({length:n+1},(_,i)=>[lerp(pts[0][0],pts[1][0],i/n),lerp(pts[0][1],pts[1][1],i/n)]);
  const o=[];for(let i=0;i<pts.length-1;i++){const p0=pts[i-1]||pts[i],p1=pts[i],p2=pts[i+1],p3=pts[i+2]||p2;
  for(let k=0;k<n;k++){const t=k/n,t2=t*t,t3=t2*t;o.push([0,1].map(a=>0.5*((2*p1[a])+(-p0[a]+p2[a])*t+(2*p0[a]-5*p1[a]+4*p2[a]-p3[a])*t2+(-p0[a]+3*p1[a]-3*p2[a]+p3[a])*t3)));}}
  o.push(pts[pts.length-1]);return o;}
function cumlen(sp){const d=[0];for(let i=1;i<sp.length;i++)d.push(d[i-1]+Math.hypot(sp[i][0]-sp[i-1][0],sp[i][1]-sp[i-1][1]));return d;}
function partial(sp,p){const d=cumlen(sp);const L=d[d.length-1]*p;const o=[sp[0]];for(let i=1;i<sp.length;i++){if(d[i]<=L)o.push(sp[i]);else{const q=(L-d[i-1])/(d[i]-d[i-1]||1);o.push([lerp(sp[i-1][0],sp[i][0],q),lerp(sp[i-1][1],sp[i][1],q)]);break;}}return o;}
function pointAt(sp,p){const pp=partial(sp,clamp(p));const a=pp[pp.length-1],b=pp[Math.max(0,pp.length-2)];return [a,Math.atan2(a[1]-b[1],a[0]-b[0])];}
const fadeA=(t,a,b,f=0.35)=>clamp((t-a)/f)*(b==null?1:clamp((b-t)/f));

function drawLines(t){for(const L of S.lines||[]){if(t<L.t||(L.until&&t>L.until+0.4))continue;const a=fadeA(t,L.t,L.until,0.3);
  const sp=(L.smooth?spline(L.pts.map(at)):L.pts.map(at)).map(q=>P(...q));const pp=partial(sp,eio(clamp((t-L.t)/(L.d||1))));
  mg.save();mg.globalAlpha=a;mg.lineJoin='round';mg.lineCap='round';mg.beginPath();pp.forEach(([x,y],i)=>i?mg.lineTo(x,y):mg.moveTo(x,y));
  if(L.glow){mg.shadowColor=L.glow;mg.shadowBlur=30;}mg.strokeStyle='rgba(0,0,0,0.6)';mg.lineWidth=(L.w||8)+8;mg.stroke();mg.shadowBlur=0;
  mg.strokeStyle=L.color;mg.lineWidth=L.w||8;mg.setLineDash(L.dash||[]);mg.stroke();mg.setLineDash([]);mg.restore();}}
function drawArrows(t){for(const A of S.arrows||[]){if(t<A.t||t>(A.until||1e9)+0.5)continue;const a=fadeA(t,A.t,A.until,0.45);
  const sp=spline(A.pts.map(at)).map(q=>P(...q));const p=eout(clamp((t-A.t)/(A.d||1.2)));const pp=partial(sp,p);if(pp.length<2)continue;
  const w=(A.w||40)*Math.sqrt(cam.s/160)*0.9;const n=pp.length;const L=[],R=[];
  for(let i=0;i<n;i++){const a0=pp[Math.max(0,i-1)],a1=pp[Math.min(n-1,i+1)];const ang=Math.atan2(a1[1]-a0[1],a1[0]-a0[0]);const f=i/(n-1);const ww=lerp(w*0.25,w*0.5,f);
    L.push([pp[i][0]+Math.cos(ang+Math.PI/2)*ww,pp[i][1]+Math.sin(ang+Math.PI/2)*ww]);R.push([pp[i][0]-Math.cos(ang+Math.PI/2)*ww,pp[i][1]-Math.sin(ang+Math.PI/2)*ww]);}
  const [ex,ey]=pp[n-1],[bx,by]=pp[Math.max(0,n-3)];const ang=Math.atan2(ey-by,ex-bx);const hl=w*1.25,hw=w*0.95;
  mg.save();mg.globalAlpha=a*(A.alpha||0.92);mg.beginPath();L.forEach(([x,y],i)=>i?mg.lineTo(x,y):mg.moveTo(x,y));
  mg.lineTo(ex+Math.cos(ang+Math.PI/2)*hw,ey+Math.sin(ang+Math.PI/2)*hw);mg.lineTo(ex+Math.cos(ang)*hl,ey+Math.sin(ang)*hl);mg.lineTo(ex-Math.cos(ang+Math.PI/2)*hw,ey-Math.sin(ang+Math.PI/2)*hw);
  for(let i=n-1;i>=0;i--)mg.lineTo(R[i][0],R[i][1]);mg.closePath();
  const gr=mg.createLinearGradient(pp[0][0],pp[0][1],ex,ey);gr.addColorStop(0,A.color+'00');gr.addColorStop(0.35,A.color+'cc');gr.addColorStop(1,A.color);
  mg.shadowColor=A.color;mg.shadowBlur=30;mg.fillStyle=gr;mg.fill();mg.shadowBlur=0;mg.lineWidth=3;mg.strokeStyle='rgba(255,255,255,0.85)';mg.stroke();
  // 흐르는 빛
  mg.clip();const fl=((t*0.8)%1);const [fx,fy]=pointAt(pp,fl)[0];const rg=mg.createRadialGradient(fx,fy,0,fx,fy,w*2);rg.addColorStop(0,'rgba(255,255,255,0.55)');rg.addColorStop(1,'rgba(255,255,255,0)');mg.fillStyle=rg;mg.fillRect(fx-w*2,fy-w*2,w*4,w*4);
  mg.restore();}}
function drawPinGround(t){for(const N of S.pins||[]){if(t<N.t||t>(N.until||1e9)+0.4)continue;const a=fadeA(t,N.t,N.until,0.3);const [x,y]=P(...at(N.at));
  const pr=((t-N.t)%1.2)/1.2;mg.save();mg.globalAlpha=a*(1-pr);mg.beginPath();mg.ellipse(x,y,20+pr*70,(20+pr*70)*0.8,0,0,7);mg.strokeStyle=N.color||'#ffd36b';mg.lineWidth=5;mg.stroke();
  mg.globalAlpha=a;mg.beginPath();mg.arc(x,y,13,0,7);mg.fillStyle=N.color||'#ffd36b';mg.shadowColor=N.color||'#ffd36b';mg.shadowBlur=20;mg.fill();mg.shadowBlur=0;mg.lineWidth=5;mg.strokeStyle='#fff';mg.stroke();mg.restore();}}

// ---------- billboards (screen)
function drawPinLabels(t){for(const N of S.pins||[]){if(t<N.t||t>(N.until||1e9)+0.4||!N.text)continue;const a=fadeA(t,N.t,N.until,0.3);
  const [x,y,sc]=geoScreen(N.at);const p=eob(clamp((t-N.t)/0.4));const lines=N.text.split('\n');const sz=(N.sz||54);
  ctx.save();ctx.globalAlpha=a;ctx.translate(x,y);ctx.scale(p*Math.min(1.1,sc),p*Math.min(1.1,sc));
  ctx.font=FB(sz);const tw=Math.max(...lines.map((l,i)=>{ctx.font=i?FK(sz*0.62):FB(sz);return ctx.measureText(l).width;}));const bh=sz*1.1+(lines.length-1)*sz*0.8+24;
  const side=N.side||'r';let bx=side=='r'?40:side=='l'?-40-tw-40:-tw/2-20,by=side=='u'?-bh-46:side=='d'?46:-bh/2;bx+=N.dx||0;by+=N.dy||0;
  // 연결선
  ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(side=='r'?bx:side=='l'?bx+tw+40:bx+tw/2+20,side=='u'?by+bh:side=='d'?by:by+bh/2);ctx.strokeStyle='rgba(255,255,255,0.8)';ctx.lineWidth=3;ctx.stroke();
  rrect(ctx,bx,by,tw+40,bh,10);ctx.fillStyle='rgba(10,12,18,0.82)';ctx.fill();ctx.fillStyle=N.color||'#ffd36b';ctx.fillRect(bx,by,8,bh);
  lines.forEach((l,i)=>{otext(ctx,l,bx+24+tw/2,by+12+sz*0.55+i*sz*0.85+(i?sz*0.05:0),i?FK(sz*0.62):FB(sz),i?'#d9d9d9':'#fff',null,0);});
  ctx.restore();}}

// sprites (fallback vector)
function tankVec(c,team){const body=team=='r'?['#5d6b3a','#3a4424']:['#6b6f52','#3d4030'];
  c.save();c.shadowColor='rgba(0,0,0,0.6)';c.shadowBlur=14;c.shadowOffsetY=8;
  rrect(c,-62,2,124,30,15);c.fillStyle='#222';c.fill();c.shadowBlur=0;c.shadowOffsetY=0;
  for(let i=0;i<5;i++){c.beginPath();c.arc(-46+i*23,17,10,0,7);c.fillStyle='#555';c.fill();c.strokeStyle='#111';c.lineWidth=2;c.stroke();}
  const gr=c.createLinearGradient(0,-30,0,6);gr.addColorStop(0,body[0]);gr.addColorStop(1,body[1]);
  c.beginPath();c.moveTo(-66,4);c.lineTo(-56,-16);c.lineTo(56,-16);c.lineTo(70,4);c.closePath();c.fillStyle=gr;c.fill();c.strokeStyle='#1d2212';c.lineWidth=2;c.stroke();
  c.beginPath();c.moveTo(-28,-16);c.quadraticCurveTo(-24,-44,6,-44);c.quadraticCurveTo(30,-42,34,-16);c.closePath();c.fillStyle=gr;c.fill();c.stroke();
  c.fillStyle=body[1];c.fillRect(30,-36,64,7);c.fillRect(90,-38,10,11);
  c.fillStyle='rgba(255,255,255,0.25)';c.fillRect(-52,-14,100,3);c.restore();}
function shipVec(c){c.save();c.shadowColor='rgba(0,0,0,0.5)';c.shadowBlur=12;c.shadowOffsetY=6;
  c.beginPath();c.moveTo(-90,0);c.lineTo(95,0);c.lineTo(80,18);c.lineTo(-78,18);c.closePath();const gr=c.createLinearGradient(0,0,0,18);gr.addColorStop(0,'#7d8794');gr.addColorStop(1,'#3e4652');c.fillStyle=gr;c.fill();c.shadowBlur=0;
  c.fillStyle='#8f99a6';c.fillRect(-40,-22,60,22);c.fillRect(-20,-40,26,18);c.fillStyle='#5b636e';c.fillRect(-12,-62,6,22);c.fillRect(30,-14,40,14);c.fillRect(60,-11,34,4);c.fillRect(-75,-12,28,12);c.fillRect(-100,-9,30,4);c.restore();}
function planeVec(c){c.save();c.fillStyle='#b8c0c8';c.strokeStyle='#4a525a';c.lineWidth=2;c.beginPath();c.ellipse(0,0,70,10,0,0,7);c.fill();c.stroke();
  c.beginPath();c.moveTo(-10,0);c.lineTo(-30,-48);c.lineTo(-14,-48);c.lineTo(18,0);c.lineTo(-14,48);c.lineTo(-30,48);c.closePath();c.fill();c.stroke();
  c.beginPath();c.moveTo(-58,0);c.lineTo(-72,-20);c.lineTo(-64,-20);c.lineTo(-50,0);c.lineTo(-64,20);c.lineTo(-72,20);c.closePath();c.fill();c.stroke();c.restore();}
function turtleVec(c){c.save();c.shadowColor='rgba(0,0,0,0.5)';c.shadowBlur=12;c.shadowOffsetY=6;
  c.beginPath();c.moveTo(-80,-4);c.quadraticCurveTo(0,10,84,-8);c.lineTo(70,22);c.lineTo(-66,22);c.closePath();c.fillStyle='#6b4325';c.fill();c.shadowBlur=0;
  for(let i=0;i<8;i++){c.strokeStyle='#3a2414';c.lineWidth=3;c.beginPath();c.moveTo(-60+i*17,18);c.lineTo(-66+i*17,34);c.stroke();}
  c.beginPath();c.moveTo(-74,-4);c.quadraticCurveTo(-60,-46,0,-48);c.quadraticCurveTo(60,-46,74,-6);c.closePath();const gr=c.createLinearGradient(0,-48,0,-4);gr.addColorStop(0,'#5d6a55');gr.addColorStop(1,'#2f3a2c');c.fillStyle=gr;c.fill();c.strokeStyle='#1c2219';c.lineWidth=2;c.stroke();
  c.strokeStyle='#cfc6a0';c.lineWidth=2;for(let k=0;k<4;k++)for(let i=0;i<9;i++){const x=-56+i*14+(k%2)*6,y=-38+k*9+Math.abs(x)*0.08;c.beginPath();c.moveTo(x,y);c.lineTo(x+3,y-6);c.stroke();}
  c.fillStyle='#8a2b1d';c.beginPath();c.moveTo(74,-10);c.quadraticCurveTo(98,-26,108,-14);c.quadraticCurveTo(96,-4,80,-2);c.closePath();c.fill();c.fillStyle='#e8d38a';c.beginPath();c.arc(100,-15,3,0,7);c.fill();
  c.fillStyle='rgba(255,140,40,0.0)';c.restore();}
function panokVec(c){c.save();c.shadowColor='rgba(0,0,0,0.5)';c.shadowBlur=12;c.shadowOffsetY=6;
  c.beginPath();c.moveTo(-82,-6);c.quadraticCurveTo(0,8,86,-10);c.lineTo(72,20);c.lineTo(-68,20);c.closePath();c.fillStyle='#7a4a28';c.fill();c.shadowBlur=0;
  c.fillStyle='#5a3418';c.fillRect(-64,-24,128,18);c.fillStyle='#8c2a1e';c.fillRect(-22,-46,44,22);c.fillStyle='#2b2b2b';c.beginPath();c.moveTo(-30,-46);c.lineTo(0,-58);c.lineTo(30,-46);c.closePath();c.fill();
  c.strokeStyle='#4a2a12';c.lineWidth=3;c.beginPath();c.moveTo(-40,-24);c.lineTo(-40,-90);c.moveTo(36,-24);c.lineTo(36,-80);c.stroke();
  c.fillStyle='rgba(236,226,196,0.92)';c.fillRect(-62,-88,44,40);c.fillRect(16,-78,40,34);c.restore();}
function jshipVec(c){c.save();c.shadowColor='rgba(0,0,0,0.5)';c.shadowBlur=10;c.shadowOffsetY=5;
  c.beginPath();c.moveTo(-70,-4);c.lineTo(78,-10);c.lineTo(62,16);c.lineTo(-58,16);c.closePath();c.fillStyle='#2a2320';c.fill();c.shadowBlur=0;
  c.fillStyle='#3d332d';c.fillRect(-46,-24,76,20);c.strokeStyle='#1a1512';c.lineWidth=3;c.beginPath();c.moveTo(0,-24);c.lineTo(0,-92);c.stroke();
  c.fillStyle='#e9e2d0';c.fillRect(-26,-88,52,54);c.strokeStyle='rgba(0,0,0,0.25)';c.lineWidth=2;for(let i=1;i<4;i++){c.beginPath();c.moveTo(-26+i*13,-88);c.lineTo(-26+i*13,-34);c.stroke();}c.restore();}
const VEC={tank_r:c=>tankVec(c,'r'),tank_b:c=>tankVec(c,'b'),ship:shipVec,plane:planeVec,turtle:turtleVec,panok:panokVec,jship:jshipVec};
function drawSprite(kind,x,y,sc,flip){ctx.save();ctx.translate(x,y);ctx.scale(flip?-sc:sc,sc);const im=IMG['sp_'+kind];
  if(im&&im.complete&&im.naturalWidth){const w=220,h=w*im.naturalHeight/im.naturalWidth;ctx.drawImage(im,-w/2,-h*0.8,w,h);}else VEC[kind](ctx);ctx.restore();}
function drawUnits(t,layer){for(const U of S.units||[]){if((U.layer||'ground')!==layer)continue;if(t<U.t||t>(U.until||1e9)+0.4)continue;const a=fadeA(t,U.t,U.until,0.35);
  const geo=spline(U.pts.map(at));const n=U.count||1;
  for(let k=0;k<n;k++){const p=eio(clamp((t-U.t)/(U.d||2)))-k*(U.gap||0.07);if(p<0)continue;const [pt]=pointAt(geo,p);const [pt2]=pointAt(geo,Math.min(1,p+0.02));
    const off=(rnd(k+U.t)*2-1)*(U.spread||0.0);const [x,y,sc]=geoScreen([pt[0]+off,pt[1]+off*0.5]);const [x2]=geoScreen(pt2);
    const bob=U.layer=='sea'?Math.sin(t*3+k)*3:U.layer=='air'?Math.sin(t*2+k)*6:Math.sin(t*14+k)*1.2;
    ctx.save();ctx.globalAlpha=a;
    if(U.layer!=='air'){ctx.beginPath();ctx.ellipse(x,y+6,110*sc*(U.size||1),22*sc*(U.size||1),0,0,7);ctx.fillStyle=U.team=='b'?'rgba(60,140,255,0.45)':'rgba(255,60,40,0.45)';ctx.fill();}
    if(U.layer=='sea'){ctx.strokeStyle='rgba(255,255,255,0.6)';ctx.lineWidth=3;for(let w=1;w<4;w++){ctx.beginPath();ctx.ellipse(x-(x2>x?1:-1)*w*30*sc,y+8,26*sc*w*0.6,6*sc,0,0,7);ctx.globalAlpha=a*(0.5-w*0.12);ctx.stroke();}ctx.globalAlpha=a;}
    drawSprite(U.kind,x,y+bob,sc*(U.size||1)*1.45,U.flip?x2>x:x2<x);ctx.restore();}}}

// ---------- FX
function boomFX(t){let shake=0,flash=0;for(const B of S.booms||[]){const dt=t-B.t;if(dt<0||dt>3.2)continue;const sz=B.size||1;
  shake=Math.max(shake,sz*28*Math.exp(-dt*5));if(B.flash)flash=Math.max(flash,(1-dt/0.35));
  const pts=B.at?[B.at]:[];const [x,y,sc]=B.at?geoScreen(B.at):[W/2,H/2,1];const R=150*sz*sc;
  // 화염
  if(dt<0.9){const p=dt/0.9;const gr=ctx.createRadialGradient(x,y,0,x,y,R*(0.4+p));gr.addColorStop(0,`rgba(255,250,210,${1-p})`);gr.addColorStop(0.35,`rgba(255,150,40,${0.9*(1-p)})`);gr.addColorStop(1,'rgba(200,40,0,0)');ctx.fillStyle=gr;ctx.beginPath();ctx.arc(x,y,R*(0.4+p),0,7);ctx.fill();}
  // 파편
  for(let i=0;i<18;i++){const an=rnd(i+B.t)*6.283,sp=(0.4+rnd(i*3+B.t))*R*2.2;const p=clamp(dt/1.1);if(p>=1)continue;const px=x+Math.cos(an)*sp*eout(p),py=y+Math.sin(an)*sp*eout(p)*0.6-80*sc*p+160*sc*p*p;
    ctx.fillStyle=`rgba(255,${180-i*5},60,${1-p})`;ctx.beginPath();ctx.arc(px,py,(5+rnd(i)*6)*sc*(1-p),0,7);ctx.fill();}
  // 연기
  for(let i=0;i<9;i++){const p=clamp((dt-0.15-i*0.05)/2.8);if(p<=0||p>=1)continue;const px=x+(rnd(i*7+B.t)-0.5)*R*1.4+p*30,py=y-(p*R*1.6)-rnd(i)*20;const rr=R*(0.35+p*0.9);
    const gr=ctx.createRadialGradient(px,py,0,px,py,rr);const al=0.5*(1-p)*Math.min(1,p*6);gr.addColorStop(0,`rgba(60,55,52,${al})`);gr.addColorStop(1,'rgba(60,55,52,0)');ctx.fillStyle=gr;ctx.beginPath();ctx.arc(px,py,rr,0,7);ctx.fill();}}
  return [shake,flash];}
let clouds=null;function makeClouds(){clouds=document.createElement('canvas');clouds.width=512;clouds.height=512;const c=clouds.getContext('2d');
  for(let i=0;i<60;i++){const x=rnd(i)*512,y=rnd(i+50)*512,r=30+rnd(i+99)*90;const gr=c.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(255,255,255,0.20)');gr.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=gr;c.fillRect(0,0,512,512);}}
function drawClouds(t){if(!clouds)makeClouds();ctx.save();ctx.globalAlpha=TH.cloud??0.55;const ox=(t*25)%1100;
  for(let k=-1;k<2;k++){ctx.drawImage(clouds,-ox+k*1100,-200,1100,1100);ctx.drawImage(clouds,ox*0.6+k*1100-1100,700,1300,1300);}ctx.restore();}
let grain=[];function makeGrain(){for(let k=0;k<4;k++){const c=document.createElement('canvas');c.width=270;c.height=480;const x=c.getContext('2d');const id=x.createImageData(270,480);
  for(let i=0;i<id.data.length;i+=4){const v=rnd(i*0.37+k*999)*255;id.data[i]=id.data[i+1]=id.data[i+2]=v;id.data[i+3]=16;}x.putImageData(id,0,0);grain.push(c);}}
function grade(t,flash){if(!grain.length)makeGrain();ctx.drawImage(grain[Math.floor(t*24)%4],0,0,W,H);
  const vg=ctx.createRadialGradient(W/2,H/2,420,W/2,H/2,1250);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,0.75)');ctx.fillStyle=vg;ctx.fillRect(0,0,W,H);
  if(flash>0){ctx.fillStyle=`rgba(255,245,225,${flash*0.85})`;ctx.fillRect(0,0,W,H);}}

// ---------- UI
function topBar(t){const gr=ctx.createLinearGradient(0,0,0,360);gr.addColorStop(0,'rgba(0,0,0,0.85)');gr.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=gr;ctx.fillRect(0,0,W,360);
  ctx.fillStyle='rgba(255,255,255,0.15)';ctx.fillRect(0,0,W,10);ctx.fillStyle=TH.accent||'#e53935';ctx.fillRect(0,0,W*clamp(t/S.dur),10);
  otext(ctx,S.title,W/2,82,FB(50),'#fff','#000',8);
  let yi=0;for(let i=0;i<S.years.length;i++)if(t>=S.years[i].t)yi=i;const Y=S.years[yi];const p=clamp((t-Y.t)/0.3);const sc=lerp(1.6,1,eout(p));const shk=(1-p)*8*Math.sin(t*90);
  ctx.save();ctx.translate(W/2+shk,190);ctx.scale(sc,sc);ctx.globalAlpha=clamp(p*3);
  ctx.font=FB(120);const tw=ctx.measureText(Y.y).width;ctx.fillStyle=TH.accent||'#c62828';ctx.save();ctx.transform(1,0,-0.18,1,0,0);ctx.fillRect(-tw/2-34,-62,tw+68,124);ctx.restore();
  otext(ctx,Y.y,0,4,FB(120),'#fff','#000',0);ctx.restore();}
function caption(t){for(const C of S.caps){if(t<C.t||t>C.until)continue;const p=clamp((t-C.t)/0.25),q=clamp((C.until-t)/0.18);
  ctx.save();ctx.globalAlpha=q;const lines=C.text.split('\n');const y0=1480-(lines.length-1)*50;
  const gr=ctx.createLinearGradient(0,1300,0,1760);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(0.4,'rgba(0,0,0,0.65)');gr.addColorStop(1,'rgba(0,0,0,0.0)');ctx.fillStyle=gr;ctx.fillRect(0,1300,W,460);
  lines.forEach((l,i)=>{const pi=clamp((t-C.t-i*0.08)/0.25);ctx.save();ctx.globalAlpha=q*pi;ctx.translate(W/2+(1-eout(pi))*-120,y0+i*100);rich(ctx,l,0,0,FB(C.sz||92),'#fff','#FFD36B',16);ctx.restore();});
  if(C.sub){ctx.globalAlpha=q*clamp((t-C.t-0.25)/0.3);otext(ctx,C.sub,W/2,y0+(lines.length-1)*100+92,FK(44),'#e8e8e8','#000',9);}ctx.restore();}}
function slams(t){for(const Sl of S.slams||[]){if(t<Sl.t||t>Sl.until)continue;const p=clamp((t-Sl.t)/0.22),q=clamp((Sl.until-t)/0.2);
  ctx.save();ctx.globalAlpha=q;ctx.translate(W/2,Sl.y||860);ctx.rotate(-0.05);const sc=lerp(2.2,1,eout(p))*(1+0.02*Math.sin(t*8));
  // 붓 획 배경
  ctx.save();ctx.globalAlpha=q*0.92;ctx.scale(sc,sc);ctx.font=FB(Sl.sz||150);const tw=ctx.measureText(Sl.text).width;const bw=tw+120;const rev=clamp((t-Sl.t)/0.3);
  ctx.fillStyle=Sl.bg||'#b71c1c';ctx.beginPath();ctx.moveTo(-bw/2,-80);for(let i=0;i<=20;i++){const x=-bw/2+bw*rev*i/20;ctx.lineTo(x,-80+Math.sin(i*1.7)*8);}for(let i=20;i>=0;i--){const x=-bw/2+bw*rev*i/20;ctx.lineTo(x,86+Math.cos(i*1.3)*8);}ctx.closePath();ctx.fill();ctx.restore();
  for(let k=2;k>=0;k--){ctx.save();ctx.globalAlpha=q*(k?0.18*(1-p):1);ctx.scale(sc*(1+k*0.06*(1-p)),sc*(1+k*0.06*(1-p)));otext(ctx,Sl.text,0,6,FB(Sl.sz||150),'#fff','#000',k?0:14);ctx.restore();}
  if(Sl.sub){ctx.globalAlpha=q*clamp((t-Sl.t-0.25)/0.3);otext(ctx,Sl.sub,0,140,FK(48),'#FFD36B','#000',10);}ctx.restore();}}
function stamp(t){for(const St of S.stamps||[]){if(t<St.t||t>St.until)continue;const p=clamp((t-St.t)/0.18),q=clamp((St.until-t)/0.2);
  ctx.save();ctx.globalAlpha=q*0.95;ctx.translate(St.x||820,St.y||420);ctx.rotate(0.16);const s=lerp(3,1,eio(p));ctx.scale(s,s);
  ctx.strokeStyle='#e53935';ctx.lineWidth=8;rrect(ctx,-150,-58,300,116,14);ctx.stroke();ctx.lineWidth=3;rrect(ctx,-138,-46,276,92,10);ctx.stroke();
  otext(ctx,St.text||'시험 빈출',0,4,FB(66),'#e53935',null,0);ctx.restore();}}
function hook(t){const Hk=S.hook;if(t>Hk.until)return;const q=clamp((Hk.until-t)/0.3);ctx.save();ctx.globalAlpha=q;ctx.fillStyle='#000';ctx.fillRect(0,0,W,H);
  Hk.lines.forEach((l,i)=>{const n=Math.floor(clamp((t-0.15-i*0.7)/0.6)*l.length);otext(ctx,l.slice(0,n),W/2,880+i*130,i?FBR(120):FBR(130),i?'#e8e8e8':'#fff',null,0);});
  if(t>Hk.until-0.6){const p=clamp((t-(Hk.until-0.6))/0.6);otext(ctx,Hk.big,W/2,1180,FB(110*(1.4-0.4*eout(p))),'#e53935','#000',10);}ctx.restore();}
function quiz(t){const Z=S.quiz;if(t<Z.t)return;const p=clamp((t-Z.t)/0.35);ctx.save();ctx.globalAlpha=p;ctx.fillStyle='rgba(5,6,10,0.86)';ctx.fillRect(0,0,W,H);
  ctx.translate(0,(1-eout(p))*120);otext(ctx,'1초 퀴즈',W/2,440,FB(96),'#FFD36B','#000',12);
  Z.q.split('\n').forEach((l,i)=>otext(ctx,l,W/2,580+i*80,FK(60),'#fff','#000',8));const rv=Z.t+Z.reveal;
  Z.c.forEach((c,i)=>{const y=760+i*150;const pi=clamp((t-Z.t-0.3-i*0.1)/0.25);if(pi<=0)return;const good=t>=rv&&i==Z.ans,bad=t>=rv&&i!=Z.ans;
    ctx.save();ctx.globalAlpha=pi*(bad?0.5:1);ctx.translate((1-eout(pi))*300,0);rrect(ctx,130,y+10,820,118,18);ctx.fillStyle='rgba(0,0,0,0.5)';ctx.fill();
    rrect(ctx,130,y,820,118,18);const gr=ctx.createLinearGradient(0,y,0,y+118);if(good){gr.addColorStop(0,'#ffe08a');gr.addColorStop(1,'#d9a21b');}else{gr.addColorStop(0,'#2b2f3a');gr.addColorStop(1,'#171a22');}
    ctx.fillStyle=gr;ctx.fill();ctx.lineWidth=4;ctx.strokeStyle=good?'#fff':'#4a5060';ctx.stroke();otext(ctx,['①','②','③','④'][i]+'  '+c,175,y+62,FB(56),good?'#1a1a1a':'#fff',null,0,'left');
    if(bad){ctx.globalAlpha=pi;ctx.strokeStyle='#e5262f';ctx.lineWidth=9;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(870,y+36);ctx.lineTo(915,y+82);ctx.moveTo(915,y+36);ctx.lineTo(870,y+82);ctx.stroke();}
    if(good){const s=eob(clamp((t-rv)/0.4));ctx.save();ctx.translate(892,y+58);ctx.scale(s,s);ctx.rotate(t*1.2);ctx.beginPath();for(let k=0;k<10;k++){const r=k%2?18:42,a=k*Math.PI/5-Math.PI/2;ctx.lineTo(Math.cos(a)*r,Math.sin(a)*r);}ctx.closePath();ctx.fillStyle='#FFD700';ctx.fill();ctx.strokeStyle='#8a5a00';ctx.lineWidth=3;ctx.stroke();ctx.restore();}
    ctx.restore();});
  if(t<rv){const left=Math.ceil(rv-t),fr=(rv-t)%1;ctx.save();ctx.translate(W/2,1420);ctx.scale(1+fr*0.25,1+fr*0.25);ctx.beginPath();ctx.arc(0,0,74,0,7);ctx.fillStyle='#c62828';ctx.fill();ctx.lineWidth=6;ctx.strokeStyle='#fff';ctx.stroke();otext(ctx,String(Math.min(left,3)),0,6,FB(90),'#fff',null,0);ctx.restore();}
  else{const s=eob(clamp((t-rv)/0.4));ctx.save();ctx.translate(W/2,1420);ctx.scale(s,s);rich(ctx,Z.exp,0,0,FB(60),'#fff','#FFD36B',12);ctx.restore();}ctx.restore();}
function outro(t){const O=S.outro;if(t<O.t)return;const p=clamp((t-O.t)/0.4);ctx.save();ctx.globalAlpha=p;ctx.fillStyle='#07080c';ctx.fillRect(0,0,W,H);
  otext(ctx,'암기쌤',W/2,820,FB(170*(1.2-0.2*eout(p))),'#FFD36B','#000',0);otext(ctx,'시험 때마다 찾아오는 지도 1분 컷',W/2,980,FK(52),'#fff',null,0);
  rrect(ctx,W/2-200,1080,400,100,50);ctx.fillStyle='#e53935';ctx.fill();otext(ctx,'구독',W/2,1132,FB(64),'#fff',null,0);ctx.restore();}

function render(t){cam=camAt(t);tiltSetup(cam.tilt);g=mg;
  drawMap(t);drawFront(t);drawLines(t);drawArrows(t);drawPinGround(t);
  const [shake,flash]=[0,0];let sh=0;for(const B of S.booms||[]){const dt=t-B.t;if(dt>=0&&dt<1.5)sh=Math.max(sh,(B.size||1)*26*Math.exp(-dt*5));}
  const sx=sh*Math.sin(t*97),sy=sh*Math.cos(t*83);composite(sx,sy);
  ctx.save();ctx.translate(sx,sy);if(S.custom)S.custom(t,'pre');drawUnits(t,'sea');drawUnits(t,'ground');const [,fl]=boomFX(t);drawUnits(t,'air');if(S.custom)S.custom(t,'post');drawPinLabels(t);ctx.restore();
  grade(t,fl);topBar(t);caption(t);slams(t);stamp(t);hook(t);quiz(t);outro(t);}
window.sfxList=function(){const L=[];(S.arrows||[]).forEach(a=>L.push([a.t,'whoosh']));(S.pins||[]).forEach(a=>L.push([a.t,'pop']));
  (S.stamps||[]).forEach(a=>L.push([a.t,'thud']));(S.slams||[]).forEach(a=>L.push([a.t,'slam']));(S.caps||[]).forEach(a=>L.push([a.t,'swish']));
  (S.booms||[]).forEach(b=>L.push([b.t,'boom']));(S.units||[]).forEach(u=>L.push([u.t,u.layer=='air'?'jet':u.layer=='sea'?'horn':'tank']));
  const Z=S.quiz;L.push([Z.t,'quiz']);for(let k=3;k>=1;k--)L.push([Z.t+Z.reveal-k,'tick']);L.push([Z.t+Z.reveal,'ding']);
  S.years.forEach(y=>{if(y.t>0.5)L.push([y.t,'hit'])});(S.hook.type||[]).forEach(x=>L.push(x));L.push([S.outro.t,'outro']);return L;};
window.render=render;
