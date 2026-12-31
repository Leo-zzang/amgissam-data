// node rend.js cfg_01.json 출력(폴더 또는 .mp4) [fps] [배율] [시각,시각…|-] [시작프레임 끝프레임]  시각을 주면 그 화면만 저장
const{chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
(async()=>{const[,,cfg,out,fps=30,sc=1,times,a0,a1]=process.argv;const C=JSON.parse(fs.readFileSync(cfg));
// 이 구간에 안 나오는 장면의 동영상 프레임은 읽지 않는다(동영상이 많으면 여는 데 30초가 넘어 멈춤)
if(a1&&!(times&&times!='-'))C.scenes.forEach((s,i)=>{const e=C.scenes[i+1]?C.scenes[i+1].t0:C.dur;if(s.vf&&(e<a0/fps-2||s.t0>a1/fps+2))delete s.vf});
const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:+sc});p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(c=>{window.CFG=c},C);await p.goto('file://'+__dirname+'/render.html',{timeout:180000});await p.waitForLoadState('load');await p.evaluate(()=>document.fonts.ready);await p.evaluate(async()=>{for(const k in VF)await Promise.all(VF[k].map(i=>i.decode().catch(()=>0)))});await p.evaluate(()=>{render(1)});await p.waitForTimeout(500);
if(times&&times!='-'){for(const t of times.split(',')){await p.evaluate(t=>render(t),+t);await p.waitForTimeout(80);await p.screenshot({path:out+'/t'+t+'.jpg',type:'jpeg',quality:85})}await b.close();return}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',fps,'-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',out]);ff.stderr.on('data',d=>console.log(''+d));
const n=Math.round(C.dur*fps);for(let i=+(a0||0);i<Math.min(n,+(a1||n));i++){await p.evaluate(t=>render(t),i/fps);const f=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(f))await new Promise(r=>ff.stdin.once('drain',r));if(i%300==0)console.log(i,'/',n)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})()
