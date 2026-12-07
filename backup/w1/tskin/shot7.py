import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        errs=[];pg=await br.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/w1/tskin/t/index.html');await pg.wait_for_timeout(800)
        await pg.click('[data-hg="중2"]');await pg.wait_for_timeout(1300)
        await pg.click('#modes [data-m=quiz]');await pg.wait_for_timeout(400)
        info={'top':await pg.inner_text('#pquiz .ptop span'),'btn':await pg.inner_text('#qgo')}
        await pg.click('#qgo');await pg.wait_for_timeout(400)
        info['hd']=await pg.inner_text('#pquiz .qhd span');info['opts']=await pg.locator('#pquiz .opt').count()
        y=await pg.evaluate("document.getElementById('pquiz').getBoundingClientRect().top+scrollY-140");await pg.evaluate(f"scrollTo(0,{y})");await pg.wait_for_timeout(500)
        await pg.screenshot(path='e1.png')
        print(info,errs);await br.close()
asyncio.run(main())
