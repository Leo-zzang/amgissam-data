import asyncio,json,sys
from playwright.async_api import async_playwright
async def main(k,ts):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.add_init_script('window.CFG='+json.dumps(json.load(open(f'cfg{k}.json')),ensure_ascii=False))
        await pg.goto('file:///home/claude/w1/render_w1.html');await pg.wait_for_timeout(1500)
        for t in ts:
            await pg.evaluate(f'render({t})');await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'tim/snap{k}_{int(t)}.jpg',type='jpeg',quality=70)
        await b.close()
asyncio.run(main(sys.argv[1],[float(x) for x in sys.argv[2:]]))
