import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in (360,390):
            pg=await br.new_page(viewport={'width':w,'height':800},is_mobile=True,has_touch=True,device_scale_factor=2)
            await pg.goto('file:///home/claude/w1/tskin/t/index.html');await pg.wait_for_timeout(800)
            await pg.click('[data-hg="중2"]');await pg.wait_for_timeout(1200)
            for m in ['note','quiz','lyric','song']:
                await pg.click(f'#modes [data-m={m}]');await pg.wait_for_timeout(200)
                if m=='note': await pg.evaluate("document.querySelectorAll('#pnote details').forEach(d=>d.open=true)")
                r=await pg.evaluate("""()=>{const W=document.documentElement.clientWidth;const bad=[];document.querySelectorAll('#amgi-home *').forEach(e=>{const b=e.getBoundingClientRect();if(b.width&&(b.right>W+1||b.left<-1)&&getComputedStyle(e).position!=='fixed'){bad.push((e.id||e.className||e.tagName).toString().slice(0,40)+':'+Math.round(b.left)+'-'+Math.round(b.right))}});return {sw:document.documentElement.scrollWidth,W,bad:[...new Set(bad)].slice(0,12)}}""")
                print(w,m,r)
        await br.close()
asyncio.run(main())
