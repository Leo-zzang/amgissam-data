import asyncio,subprocess,sys,json,os,time
from playwright.async_api import async_playwright
FPS=30;SEG=20
async def work(jobs,deadline,html,W,H,cfgname):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        cur=None;pg=None
        for k,i in jobs:
            out=f'seg/{cfgname(k)}_{i:03d}.mp4'
            if os.path.exists(out): continue
            if time.time()>deadline: break
            if cur!=k:
                if pg: await pg.close()
                C=json.load(open(cfgname(k)+'.json'))
                pg=await b.new_page(viewport={'width':W,'height':H})
                await pg.add_init_script('window.CFG='+json.dumps(C,ensure_ascii=False))
                await pg.goto('file:///home/claude/w1/'+html);await pg.wait_for_timeout(1200);cur=k
            n=int(C['dur']*FPS);a=i*SEG*FPS;e=min(n,(i+1)*SEG*FPS)
            tmp=out+'.part.mp4'
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
            for f in range(a,e):
                await pg.evaluate(f'render({f/FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=88))
            ff.stdin.close();ff.wait();os.rename(tmp,out);print('seg',out,flush=True)
        await b.close()
mode=sys.argv[1];ks=sys.argv[2].split(',');part=int(sys.argv[3]);nparts=int(sys.argv[4]);budget=float(sys.argv[5])
html,W,H,cfgname=('render_hs1.html',1920,1080,lambda k:f'cfg{k}') if mode=='L' else ('render_v.html',1080,1920,lambda k:f'vcfg{k}')
os.makedirs('seg',exist_ok=True)
jobs=[]
for k in ks:
    C=json.load(open(cfgname(k)+'.json'));n=int(C['dur']*FPS)
    for i in range((n+SEG*FPS-1)//(SEG*FPS)): jobs.append((k,i))
jobs=[j for x,j in enumerate(jobs) if x%nparts==part]
asyncio.run(work(jobs,time.time()+budget,html,W,H,cfgname))
