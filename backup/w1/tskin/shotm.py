import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        b=open('block6.html').read()
        open('t/cmp.html','w').write('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body id="tt-body-index">'+b+'</body></html>')
        pg=await br.new_page(viewport={'width':390,'height':690},is_mobile=True,has_touch=True,device_scale_factor=2)
        await pg.goto('file:///home/claude/w1/tskin/t/cmp.html');await pg.wait_for_timeout(1500)
        await pg.evaluate("(()=>{const s=[...document.querySelectorAll('#amgi-home .slide')];const w=document.querySelector('.slide.gp');s.forEach(x=>{x.style.transition='none';x.style.opacity=x===w?'1':'0'})})()")
        await pg.wait_for_timeout(500);await pg.screenshot(path='m_hero.png')
        await br.close()
asyncio.run(main())
