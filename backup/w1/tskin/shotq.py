import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        b=open('block6.html').read()
        open('t/cmp.html','w').write('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body id="tt-body-index">'+b+'</body></html>')
        errs=[];pg=await br.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/w1/tskin/t/cmp.html');await pg.wait_for_timeout(1500)
        await pg.click('[data-hg="중2"]');await pg.wait_for_timeout(1300)
        await pg.click('#modes [data-m="quiz"]');await pg.wait_for_timeout(600)
        await pg.click('#qgo');await pg.wait_for_timeout(900)
        await pg.click('.qopts .opt');await pg.wait_for_timeout(900)
        await pg.screenshot(path='q_m.png')
        print(errs);await br.close()
asyncio.run(main())
