import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        errs=[]
        pg=await br.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/w1/tskin/t/index.html');await pg.wait_for_timeout(800)
        await pg.click('[data-hg="중2"]');await pg.wait_for_timeout(1500)
        await pg.click('#pnote details:nth-of-type(5) summary');await pg.wait_for_timeout(300)
        y=await pg.evaluate("document.getElementById('pnote').getBoundingClientRect().top+scrollY-140")
        await pg.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})");await pg.wait_for_timeout(600)
        await pg.screenshot(path='d1.png')
        d=await br.new_page(viewport={'width':1440,'height':900});d.on('pageerror',lambda e:errs.append(str(e)))
        await d.goto('file:///home/claude/w1/tskin/t/index.html');await d.wait_for_timeout(800)
        await d.click('[data-hg="고1"]');await d.wait_for_timeout(1500)
        await d.click('#pnote details:nth-of-type(1) summary');await d.wait_for_timeout(300)
        y=await d.evaluate("document.getElementById('now').getBoundingClientRect().top+scrollY-80")
        await d.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})");await d.wait_for_timeout(700)
        await d.screenshot(path='d2.png')
        print(errs);await br.close()
asyncio.run(main())
