import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for f,out in [('block6_before_bright.html','bd0.png'),('block6.html','bd1.png')]:
            b=open(f).read()
            open('t/cmp.html','w').write('<!doctype html><html><head><meta charset="utf-8"></head><body id="tt-body-index">'+b+'</body></html>')
            pg=await br.new_page(viewport={'width':1440,'height':810})
            await pg.goto('file:///home/claude/w1/tskin/t/cmp.html');await pg.wait_for_timeout(2500)
            await pg.screenshot(path=out)
        await br.close()
asyncio.run(main())
