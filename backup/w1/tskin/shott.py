import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        b=open('block6.html').read()
        open('t/cmp.html','w').write('<!doctype html><html><head><meta charset="utf-8"></head><body id="tt-body-index">'+b+'</body></html>')
        for vp,out,m in [((1440,810),'tt_pc.png',False),((390,844),'tt_m.png',True)]:
            pg=await br.new_page(viewport={'width':vp[0],'height':vp[1]},is_mobile=m,device_scale_factor=1 if not m else 2)
            await pg.goto('file:///home/claude/w1/tskin/t/cmp.html');await pg.wait_for_timeout(2500)
            await pg.screenshot(path=out)
        await br.close()
asyncio.run(main())
