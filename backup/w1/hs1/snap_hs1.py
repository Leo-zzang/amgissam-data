import asyncio,json,sys
from playwright.async_api import async_playwright
async def main(cfg,html,ts,W=1920,H=1080):
    C=json.load(open(cfg))
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':W,'height':H})
        await pg.add_init_script('window.CFG='+json.dumps(C,ensure_ascii=False))
        await pg.goto('file:///home/claude/w1/'+html);await pg.wait_for_timeout(1200)
        for t in ts:
            await pg.evaluate(f'render({t})');await pg.screenshot(path=f'/tmp/snap_{t}.jpg',type='jpeg',quality=70)
        await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2],[float(x) for x in sys.argv[3].split(',')]))
