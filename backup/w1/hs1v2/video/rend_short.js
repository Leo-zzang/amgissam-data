const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
const st=parseFloat(process.argv[2]),L=parseFloat(process.argv[3]),out=process.argv[4],snap=process.argv[5];const FPS=30;
(async()=>{const b=await chromium.launch();
 const pg=await b.newPage({viewport:{width:1080,height:1920}});
 await pg.addInitScript('window.CFG='+fs.readFileSync(process.env.VCFG,'utf8'));
 await pg.goto('file://'+__dirname+'/render_short.html');await pg.waitForLoadState('load');await pg.waitForTimeout(1500);await pg.evaluate(async()=>{for(const k in VF)await Promise.all(VF[k].map(i=>i.decode().catch(()=>0)))});
 if(snap){for(const t of snap.split(',')){await pg.evaluate(`render(${t})`);await pg.screenshot({path:(process.env.SNAP||"/tmp")+"/s_"+t+".jpg",type:'jpeg',quality:70})}await b.close();return}
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','30',out]);
 for(let f=0;f<L*FPS;f++){await pg.evaluate(`render(${st+f/FPS})`);const buf=await pg.screenshot({type:'jpeg',quality:90});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',out)})();
