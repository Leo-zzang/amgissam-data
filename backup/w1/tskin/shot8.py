import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        errs=[];pg=await br.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/w1/tskin/t/index.html');await pg.wait_for_timeout(800)
        await pg.click('[data-hg="중2"]');await pg.wait_for_timeout(1300)
        await pg.click('#modes [data-m=lyric]');await pg.wait_for_timeout(500)
        bl=pg.locator('#plyric .blk');info={'blanks':await bl.count()}
        await bl.nth(0).click();await bl.nth(2).click();await pg.wait_for_timeout(200)
        info['cnt']=await pg.inner_text('#lycnt')
        y=await pg.evaluate("document.getElementById('modes').getBoundingClientRect().top+scrollY-70");await pg.evaluate(f"scrollTo(0,{y})");await pg.wait_for_timeout(500)
        await pg.screenshot(path='f1.png')
        # quiz: answer all wrong-ish
        await pg.click('#modes [data-m=quiz]');await pg.wait_for_timeout(300)
        await pg.click('#qgo');await pg.wait_for_timeout(300)
        for k in range(20):
            opts=pg.locator('#pquiz .opt')
            if await opts.count()==0:break
            await opts.nth(k%5).click();await pg.wait_for_timeout(80)
            await pg.click('#qnext');await pg.wait_for_timeout(80)
        await pg.wait_for_timeout(300)
        info['end']=await pg.inner_text('#pquiz .qend')
        await pg.click('#qwn');await pg.wait_for_timeout(500)
        info['wl']=await pg.locator('#wlist .wi').count()
        await pg.evaluate("document.getElementById('inst').classList.remove('on')")
        y=await pg.evaluate("document.getElementById('wbox').getBoundingClientRect().top+scrollY-200");await pg.evaluate(f"scrollTo(0,{y})");await pg.wait_for_timeout(500)
        await pg.screenshot(path='f2.png')
        await pg.evaluate("scrollTo(0,0)");await pg.click('[data-hg="고1"]');await pg.wait_for_timeout(1200)
        await pg.click('#modes [data-m=lyric]');await pg.wait_for_timeout(300)
        await pg.select_option('#lys','0');await pg.wait_for_timeout(300)
        info['h_first']=await pg.inner_text('#plyric .ll >> nth=2')
        print(info,errs);await br.close()
asyncio.run(main())
