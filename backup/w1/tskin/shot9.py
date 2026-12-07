import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        errs=[];pg=await br.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/w1/tskin/t/index.html');await pg.wait_for_timeout(1500)
        await pg.screenshot(path='g1.png')
        await pg.click('[data-hg="중2"]');await pg.wait_for_timeout(1300)
        await pg.click('#pnote details:nth-of-type(2) summary');await pg.wait_for_timeout(300)
        y=await pg.evaluate("document.querySelector('#pnote details:nth-of-type(1)').getBoundingClientRect().top+scrollY-130");await pg.evaluate(f"scrollTo(0,{y})");await pg.wait_for_timeout(500)
        await pg.screenshot(path='g2.png')
        print(errs);await br.close()
asyncio.run(main())
