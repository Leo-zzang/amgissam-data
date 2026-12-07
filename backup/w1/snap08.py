import asyncio,json
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        C=json.load(open('cfg08.json'));pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.add_init_script('window.CFG='+json.dumps(C,ensure_ascii=False))
        await pg.goto('file:///home/claude/w1/render_w1.html');await pg.wait_for_timeout(1500)
        for t in [3,40,95,150]:
            await pg.evaluate(f'render({t})');await pg.screenshot(path=f'/tmp/s08_{t}.jpg',type='jpeg',quality=70)
        await b.close()
asyncio.run(m())
