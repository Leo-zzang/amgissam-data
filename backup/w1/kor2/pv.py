"""미리보기: python3 pv.py A01 [A02 …] → /tmp/pv/<모듈>.png (폰 폭 390px, 모든 그림 문제 + 요점 그림)"""
import sys, os, importlib.util, html
B = os.path.dirname(os.path.abspath(__file__)); os.makedirs('/tmp/pv', exist_ok=True)
CSS = """body{font-family:'Nanum Myeongjo',serif;margin:0;padding:4px;width:382px}.q{border:1px solid #ccc;margin:6px 0;padding:6px;font-size:15px}
.fig{margin:4px 0}.bogi{border:1px solid #999;padding:4px;margin:4px 0;font-size:14px}.o{font-size:13px;color:#333}.n{background:#ffe;border:1px solid #cc9}"""
if True:
    for u in sys.argv[1:]:
        sp = importlib.util.spec_from_file_location(u, f'{B}/{u}.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        lv = f'{B}/lv/{u}.py'
        Q = list(m.Q)
        h = f'<style>{CSS}</style>'
        for f in getattr(m, 'NFIG', []):
            h += f'<div class="q n"><b>{html.escape(f[0])}</b>{f[1]}<div>{html.escape(f[2] if len(f) > 2 else "")}</div></div>'
        for i, q in enumerate(Q):
            if not q.get('box'): continue
            h += f'<div class="q"><b>{i}.</b> {q["q"]}{q["box"]}<div class="o">' + ' / '.join(q.get('o', [])) + '</div></div>'
        import re, unicodedata
        h = re.sub('[가-힣](?=[\u11c3-\u11ff])', lambda m: unicodedata.normalize('NFD', m.group()), h)
        h += '<script>' + open(f'{B}/oldfont.js').read().replace('OLDURL', f'file://{os.path.abspath(B + "/../../../fonts/oldhangul.woff2")}') + '__amgiOld(document.body)</script>'
        open(f'/tmp/pv/{u}.html', 'w').write(h)
        os.system(f'node {B}/shot.js /tmp/pv/{u}.html /tmp/pv/{u}')
        print(u, 'fig', sum(1 for q in Q if q.get('box')), 'Q', len(Q))
