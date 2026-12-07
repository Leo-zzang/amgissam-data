import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        errs=[]
        for name,vp,mob in [('m',{'width':390,'height':844},True),('d',{'width':1440,'height':900},False)]:
            pg=await br.new_page(viewport=vp,is_mobile=mob,has_touch=mob,device_scale_factor=2 if mob else 1)
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file:///home/claude/w1/tskin/t/index.html');await pg.wait_for_timeout(1500)
            await pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))")
            await pg.screenshot(path=f'{name}_hero.png')
            if mob:
                await pg.click('.hgrade [data-c=k]');await pg.wait_for_timeout(1200)
                await pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))")
                await pg.screenshot(path='m_now.png')
                await pg.evaluate("document.getElementById('daily').scrollIntoView()");await pg.wait_for_timeout(500)
                await pg.screenshot(path='m_daily.png')
                await pg.click('#tbar .js-grade');await pg.wait_for_timeout(500)
                await pg.screenshot(path='m_pick.png')
            else:
                await pg.screenshot(path='d_full.png',full_page=True)
        print('errors',errs)
        await br.close()
asyncio.run(main())
