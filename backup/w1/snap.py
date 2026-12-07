import asyncio,json,sys
from playwright.async_api import async_playwright
async def m():
    C=json.load(open('cfg01.json'))
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for html,W,H,t,out in [('render_w1.html',1920,1080,8.8,'snapL.jpg'),('render_w1v.html',1080,1920,8.8,'snapV.jpg')]:
            pg=await b.new_page(viewport={'width':W,'height':H})
            await pg.add_init_script('window.CFG='+json.dumps(C,ensure_ascii=False))
            await pg.goto('file:///home/claude/w1/'+html);await pg.wait_for_timeout(1500)
            await pg.evaluate(f'render({t})');await pg.screenshot(path=out,type='jpeg',quality=80)
        await b.close()
asyncio.run(m())
