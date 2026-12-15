import sys, importlib, html
sys.path.insert(0, '..'); sys.path.insert(0, '.')
CIR='①②③④⑤'
out=['<html><head><meta charset="utf-8"><style>body{font-family:"Nanum Myeongjo",serif;width:1000px}.q{display:inline-block;vertical-align:top;width:470px;border:1px solid #ccc;margin:4px;padding:6px;font-size:13px}svg.fg{width:100%;max-width:420px;display:block}.bogi,.bx{border:1px solid #333;padding:4px}table.tb{border-collapse:collapse}table.tb td,table.tb th{border:1px solid #444;padding:2px 4px}</style></head><body>']
for k in sys.argv[2:]:
    m=importlib.import_module(k)
    for i,q in enumerate(m.Q):
        out.append(f'<div class="q"><b>{k}-{i+1} [{q["t"]}]</b> {q["q"]}{q.get("box","")}{q.get("extra","")}<ol>'+''.join(f'<li{" style=color:red" if j+1==q["a"] else ""}>{o}</li>' for j,o in enumerate(q["o"]))+'</ol></div>')
open(sys.argv[1],'w').write(''.join(out))
