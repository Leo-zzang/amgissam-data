import sys,importlib,html,asyncio
sys.path.insert(0,'/home/claude/w1/m2n');sys.path.insert(0,'/home/claude/w1/m2x')
mod=sys.argv[1];sel=sys.argv[2] if len(sys.argv)>2 else None
m=importlib.import_module(mod)
from add_figs import FIG
h=['<html><head><meta charset=utf-8><style>body{font-family:sans-serif;width:1400px;margin:0} .c{display:inline-block;width:330px;vertical-align:top;border:1px solid #ccc;margin:3px;font-size:12px;padding:3px}</style></head><body>']
idx=[int(x) for x in sel.split(',')] if sel else None
for i,p in enumerate(m.P):
    if idx and i not in idx: continue
    f=p.get('fig') or next((g for k,g in FIG.items() if p['q'].startswith(k)),None)
    if not f and idx is None: continue
    h.append(f'<div class=c><b>{i} {p["t"]}</b> {html.escape(p["q"][:90])}<br>ans:{html.escape(str(p.get("o",[p.get("ans")])[0]))}'+(f(False)+f(True) if f else '')+'</div>')
open('/tmp/m2x/prev/p.html','w').write(''.join(h)+'</body></html>')
import subprocess;subprocess.run(["node","/home/claude/w1/m2x/shot.js","/tmp/m2x/prev/p.html",f"/tmp/m2x/prev/{mod}.png"],check=True,cwd="/tmp")
print("ok");sys.exit()
with sync_playwright() as pw:
    b=pw.chromium.launch();pg=b.new_page(viewport={'width':1400,'height':900});pg.goto('file:///tmp/m2x/prev/p.html')
    pg.screenshot(path=f'/tmp/m2x/prev/{mod}.png',full_page=True);b.close()
print('ok')
