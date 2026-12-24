// node shot.js in.html outprefix → outprefix_1.png, _2.png … (화면 높이 1800px씩 나눠 찍기)
const { chromium } = require('playwright');
(async () => {
  const [f, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 1800 } });
  await p.goto('file://' + f); await p.waitForTimeout(300);
  const H = await p.evaluate(() => document.body.scrollHeight);
  for (let i = 0, y = 0; y < H; i++, y += 1800) {
    await p.screenshot({ path: `${out}_${i + 1}.png`, clip: { x: 0, y, width: 390, height: Math.min(1800, H - y) }, fullPage: true });
  }
  console.log('pages', Math.ceil(H / 1800)); await b.close();
})();
