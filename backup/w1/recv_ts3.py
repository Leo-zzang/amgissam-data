import asyncio,subprocess,sys,json,os
from playwright.async_api import async_playwright
FPS=30;L=56
async def m(ks):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for k in ks:
            out=f'out/w1_{k}_shorts.mp4'
            if os.path.exists(out+'.ok'): continue
            C=json.load(open(f'cfg{k}.json'));D=C['dur'];st=round(min(max(0,C['lines'][9]['t0']-0.5),D-L-1),1)
            pg=await b.new_page(viewport={'width':1080,'height':1920})
            await pg.add_init_script('window.CFG='+json.dumps(C,ensure_ascii=False))
            await pg.goto('file:///home/claude/w1/render_w1v2.html');await pg.wait_for_timeout(1200)
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-i','-','-ss',str(st),'-t',str(L),'-i',f'aud/s{k}.mp3','-map','0:v','-map','1:a','-af',f'afade=t=in:d=0.5,afade=t=out:st={L-2}:d=2','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest',out],stdin=subprocess.PIPE)
            for f in range(L*FPS):
                await pg.evaluate(f'render({st+f/FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=88))
            ff.stdin.close();ff.wait();await pg.close();open(out+'.ok','w').write(str(st));print('done',k,flush=True)
        await b.close()
asyncio.run(m(sys.argv[1].split(',')))
