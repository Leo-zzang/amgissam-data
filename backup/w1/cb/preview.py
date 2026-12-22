"""python3 preview.py CB1 cb01 [폴더=/tmp/cbt] → 문제 화면 미리보기 PNG (/tmp/cbp/)"""
import sys, json, os, re, subprocess
E = os.path.dirname(os.path.abspath(__file__)) + '/'
k = sys.argv[1]; uid = sys.argv[2].upper(); D = sys.argv[3] if len(sys.argv) > 3 else '/tmp/cbt'
s = open(f'{D}/tqd_{k}.js').read(); T = json.loads(s[s.index(']=') + 2:-1].replace('<\\/', '</'))
fx = open(E + '../mx/mxfmt.js').read(); css = open(E + 'cb.css').read()
nf = open(f'{D}/efig_{k}.js').read(); nf = json.loads(nf[nf.index('(EFIG,') + 6:-2].replace('<\\/', '</'))
h = ['<!doctype html><meta charset=utf8><style>body{margin:0;font:16px/1.7 "Noto Sans CJK KR","Nanum Gothic",sans-serif;background:#fff}#now{columns:5;column-gap:14px;padding:10px;width:2100px}.c{break-inside:avoid;border:1px solid #ccc;border-radius:8px;padding:8px 10px;margin:0 0 10px;white-space:pre-line}.o{color:#024}.x{font-size:12.5px;color:#444;background:#f6f6f6;padding:4px 6px}' + css + '</style><div id=now>']
for q in T['D']:
    if q['u'] != uid: continue
    ex = q['ex'].split('\n[핵심]')[0] + (('\n<b>해설 그림</b>' + q['ex'].split('[해설 그림]</b>')[1]) if '[해설 그림]' in q['ex'] and len(sys.argv) > 4 else '')
    h.append(f"<div class=c><b>{q['id']}</b> {q['q']}{q.get('extra', '')}<div class=o>" + ' &nbsp; '.join(('<b>%s</b>' if i + 1 == q['a'] else '%s') % ('①②③④⑤'[i] + ' ' + x) for i, x in enumerate(q.get('o') or [])) + f"</div><div class=x>{ex}</div></div>")
for a, b, c in nf[uid]: h.append(f'<div class=c>요점그림 {a}: {c}{b}</div>')
h.append("</div><script>var cur='k',C={k:{name:'수학'}};" + fx + "</script>")
os.makedirs('/tmp/cbp', exist_ok=True); p = f'/tmp/cbp/{uid}'; open(p + '.html', 'w').write('\n'.join(h))
js = "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const g=await b.newPage({viewport:{width:2120,height:1000}});await g.goto('file://%s.html');await g.waitForTimeout(1500);const H=await g.evaluate(()=>document.getElementById('now').scrollHeight+20);const n=Math.ceil(H/1500);for(let i=0;i<n;i++)await g.screenshot({path:'%s_'+i+'.png',fullPage:true,clip:{x:0,y:i*1500,width:2120,height:Math.min(1500,H-i*1500)}});console.log(H,n);await b.close()})()" % (p, p)
open('/tmp/cbp/s.js', 'w').write(js); print(subprocess.run(['node', '/tmp/cbp/s.js'], capture_output=True, text=True))
