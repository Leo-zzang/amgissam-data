import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await br.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2)
        errs=[];pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/w1/tskin/t/index.html');await pg.wait_for_timeout(1000)
        await pg.click('[data-hg="중2"]');await pg.wait_for_timeout(1300)
        await pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))")
        await pg.evaluate("document.querySelector('#pnote details').open=true;document.getElementById('modes').scrollIntoView({block:'start'});scrollBy(0,-70)");await pg.wait_for_timeout(700)
        await pg.screenshot(path='c1.png')
        await pg.click('#modes [data-m=quiz]');await pg.wait_for_timeout(600)
        await pg.click('#qgo');await pg.wait_for_timeout(600)
        await pg.click('#pquiz .opt >> nth=1');await pg.wait_for_timeout(600)
        await pg.evaluate("document.getElementById('modes').scrollIntoView({block:'start'});scrollBy(0,-70)");await pg.wait_for_timeout(500)
        await pg.screenshot(path='c2.png')
        for k in range(10):
            if await pg.locator('#pquiz .opt').count()==0: break
            await pg.click('#pquiz .opt >> nth=0') if k>0 else None
            await pg.wait_for_timeout(150)
            if await pg.locator('#qnext').count(): await pg.click('#qnext');await pg.wait_for_timeout(200)
        await pg.wait_for_timeout(1600)
        await pg.evaluate("document.getElementById('modes').scrollIntoView({block:'start'});scrollBy(0,-70)");await pg.wait_for_timeout(500)
        await pg.screenshot(path='c3.png')
        await pg.evaluate("window.scrollTo(0,0)");await pg.click('[data-hg="고1"]');await pg.wait_for_timeout(1300)
        info=await pg.evaluate("({notes:document.querySelectorAll('#pnote details').length,mode:document.querySelector('#modes .on').innerText})")
        await pg.click('#modes [data-m=song]');await pg.wait_for_timeout(500)
        info['eps']=await pg.evaluate("document.querySelectorAll('#eps .ep').length")
        async with ctx.expect_page() as np:
            await pg.click('#modes [data-m=note]');await pg.wait_for_timeout(300)
            await pg.click('#pnote .pr')
        w=await np.value;await w.wait_for_load_state();await w.screenshot(path='c4.png',full_page=False)
        info['printTitle']=await w.title()
        print(info,errs);await br.close()
asyncio.run(main())
