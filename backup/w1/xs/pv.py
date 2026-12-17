"""미리보기: XS_SUBJ=bio python3 pv.py LB01 [all] → /tmp/pv/LB01.jpg (새 문항 그림 + 요점 그림)"""
import os, sys, importlib.util, re, subprocess
u = sys.argv[1]; allq = len(sys.argv) > 2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sp = importlib.util.spec_from_file_location(u, f'{os.path.dirname(os.path.abspath(__file__))}/{u}.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv.css')).read() if os.path.exists('pv.css') else ''
h = [f"<html><head><meta charset='utf-8'><style>body{{font-family:'Noto Serif CJK KR',serif;width:420px;margin:6px}} .c{{border:1px solid #ccc;margin:6px 0;padding:6px;font-size:13px}} .bogi{{border:1px solid #999;padding:4px;margin-top:4px}} table{{border-collapse:collapse}} td,th{{border:1px solid #999;padding:2px 4px}} {css}</style></head><body>"]
for x in getattr(m, 'NFIG', []):
    h.append(f"<div class='c'><b>[요점] {x[0]}</b>{x[1]}<i>{x[2] if len(x)>2 else ''}</i></div>")
for i, q in enumerate(m.Q):
    if not allq and not q.get('lv'): continue
    h.append(f"<div class='c'><b>{i}. [{q['t']}/{q.get('lv','')}]</b> {q['q']}{q.get('box') or ''}<div style='color:#555'>{' / '.join(q.get('o', []))}</div></div>")
os.makedirs('/tmp/pv', exist_ok=True)
open(f'/tmp/pv/{u}.html', 'w').write(''.join(h))
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:432,height:800}}}});await p.goto('file:///tmp/pv/{u}.html');await p.screenshot({{path:'/tmp/pv/{u}.jpg',fullPage:true,type:'jpeg',quality:70}});await b.close()}})()"""
open('/tmp/pv/s.js', 'w').write(js); subprocess.run(['node', '/tmp/pv/s.js'], cwd='/tmp')
print('/tmp/pv/' + u + '.jpg')
