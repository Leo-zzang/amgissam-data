import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        errs=[];pg=await br.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2)
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/w1/tskin/t/index.html');await pg.wait_for_timeout(1200)
        await pg.screenshot(path='a1.png')
        await pg.click('[data-hg="중2"]');await pg.wait_for_timeout(1500)
        await pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))")
        await pg.screenshot(path='a2.png')
        info=await pg.evaluate("({t:document.getElementById('nowt').innerText,eps:document.querySelectorAll('#eps .ep').length,tabs:document.getElementById('tabs').innerText})")
        pass
        info["first_h"]=None
        await pg.click('#exams [data-e="1-1"]');await pg.wait_for_timeout(400)
        await pg.screenshot(path='a3.png')
        await pg.evaluate("window.scrollTo(0,0)");await pg.click('[data-hg="고1"]');await pg.wait_for_timeout(1500)
        info['h']=await pg.evaluate("({first:document.querySelector('#eps .ep h3').innerText,t:document.getElementById('nowt').innerText,eps:document.querySelectorAll('#eps .ep').length,subs:document.getElementById('subs').innerText})")
        await pg.screenshot(path='a4.png')
        print(info,errs);await br.close()
asyncio.run(main())
