import json,re,glob,collections,sys
def load(fn):
    s=open(fn,encoding='utf-8').read()
    s=re.sub(r'\{units:','{"units":',s); s=s.replace(',D:[',',"D":[')
    out={}
    for m in re.finditer(r'TQD\["([^"]+)"\]\s*=\s*',s):
        obj,_=json.JSONDecoder().raw_decode(s,m.end()); out[m.group(1)]=obj
    return out
for fn in sys.argv[1:]:
  for k,o in load(fn).items():
    c=collections.Counter()
    for d in o['D']:
        b=(d.get('box') or '')
        sig=re.findall(r"<(svg|table|div|span|img)[^>]{0,40}",b[:200])
        c[(b[:60].replace('\n',' ') if not sig else sig[0])[:40]]+=1
    print(k,c.most_common(8))
