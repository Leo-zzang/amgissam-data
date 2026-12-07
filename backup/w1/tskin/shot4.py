import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        errs=[];pg=await br.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2)
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/w1/tskin/t/index.html');await pg.wait_for_timeout(1000)
        await pg.click('[data-hg="중2"]');await pg.wait_for_timeout(1500)
        await pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'));document.getElementById('subs').scrollIntoView({block:'start'})");await pg.wait_for_timeout(800)
        await pg.screenshot(path='b1.png')
        info=await pg.evaluate("({eps:document.querySelectorAll('#eps .ep').length,sh:document.querySelectorAll('#eps .shb').length,binge:document.getElementById('binge').innerText,k1:[...document.querySelectorAll('#eps .ep')][4].querySelector('img')?.src})")
        await pg.evaluate("window.scrollTo(0,0)");await pg.click('[data-hg="고1"]');await pg.wait_for_timeout(1200)
        info['h']=await pg.evaluate("({sh:document.querySelectorAll('#eps .shb').length,first:document.querySelector('#eps h3').innerText})")
        print(info,errs);await br.close()
asyncio.run(main())
