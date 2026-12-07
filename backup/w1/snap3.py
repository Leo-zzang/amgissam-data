import asyncio,json
from playwright.async_api import async_playwright
async def m():
    C=json.load(open('cfg01.json'))
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for n in ['G_noframe']:
            css=open(f'sty/{n}.css').read()
            pg=await b.new_page(viewport={'width':1920,'height':1080})
            await pg.add_init_script('window.CFG='+json.dumps(C,ensure_ascii=False))
            await pg.goto('file:///home/claude/w1/render_w1.html');await pg.wait_for_timeout(1200)
            await pg.add_style_tag(content=css)
            await pg.evaluate('render(8.8)');await pg.screenshot(path=f'sty/{n}.jpg',type='jpeg',quality=85)
        await b.close()
asyncio.run(m())
