const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
const [scr,out,mode]=process.argv.slice(2);
(async()=>{fs.writeFileSync('/home/user/sh/p_'+scr+'.html',fs.readFileSync('/home/user/sh/page2.html','utf8').replace('SCRIPTFILE',scr));
 const b=await chromium.launch({args:['--allow-file-access-from-files']});const pg=await b.newPage({viewport:{width:1080,height:1920}});
 pg.on('pageerror',e=>console.log('ERR',e.message));
 await pg.goto('file:///home/user/sh/p_'+scr+'.html');await pg.evaluate("Promise.all([document.fonts.load('900 40px KR'),document.fonts.load('40px BHS'),document.fonts.load('40px BR')])");await pg.waitForTimeout(2500);
 const dur=await pg.evaluate("SCRIPT.dur");fs.writeFileSync(out+'.sfx.json',JSON.stringify(await pg.evaluate("sfxList()")));
 const grab=async t=>Buffer.from((await pg.evaluate(`(render(${t}),document.getElementById('c').toDataURL('image/jpeg',0.9))`)).split(',')[1],'base64');
 if(mode!=='video'){for(const t of mode.split(','))fs.writeFileSync(`${out}_${t}.jpg`,await grab(t));}
 else{const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','veryfast',out+'.noaudio.mp4']);
  const n=Math.round(dur*30);for(let i=0;i<n;i++){const buf=await grab(i/30);if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));}
 await b.close();})();
