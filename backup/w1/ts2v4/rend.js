const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
const ST={'09':37.8,'10':29.0,'14':41.2,'15':51.6,'16':43.4};const FPS=30,L=48;
(async()=>{const b=await chromium.launch();
for(const k of process.argv[2].split(',')){const st=ST[k];
 const pg=await b.newPage({viewport:{width:1080,height:1920}});
 await pg.addInitScript('window.CFG='+fs.readFileSync(`/tmp/rr/r/cfg${k}.json`,'utf8'));
 await pg.goto('file:///tmp/rr/r/render_w1v4.html');await pg.waitForTimeout(1500);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','30',`/tmp/rr/a_${k}.mp4`]);
 for(let f=0;f<L*FPS;f++){await pg.evaluate(`render(${st+f/FPS})`);const buf=await pg.screenshot({type:'jpeg',quality:90});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await pg.close();console.log('done',k);}
await b.close()})();
