import asyncio,subprocess,sys,json
from playwright.async_api import async_playwright
async def m(V,out,dur=8,snap=None):
    W,H=(1080,1920) if V else (1920,1080)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':W,'height':H})
        await pg.add_init_script('window.CFG='+json.dumps({'V':V,'img':'img/end_beach_'+('V' if V else 'L')+'.jpg'}))
        await pg.goto('file:///home/claude/w1/end2.html');await pg.wait_for_timeout(1000)
        if snap:
            for t in snap:
                await pg.evaluate(f'render({t})');await pg.screenshot(path=f'/tmp/end_{int(V)}_{t}.jpg',type='jpeg',quality=70)
        else:
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
            for f in range(dur*30):
                await pg.evaluate(f'render({f/30})');ff.stdin.write(await pg.screenshot(type='jpeg',quality=88))
            ff.stdin.close();ff.wait()
        await b.close()
V=int(sys.argv[1]);asyncio.run(m(V,sys.argv[2],snap=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None))
