import json, math
import os
GEO='/tmp/geo/ne_10m_land.geojson'
LANDF=os.path.join(os.path.dirname(os.path.abspath(__file__)),'kmap_land.txt')
BBS={'full':(119.0,133.5,33.0,44.6),'pen':(124.0,131.0,33.0,43.1)}
BB=BBS['full']; W=360; K=H=0
def setbb(name):
    global BB,K,H,LANDF
    BB=BBS[name]; K=W/((BB[1]-BB[0])*math.cos(math.radians(38.5))); H=round((BB[3]-BB[2])*K)
    LANDF=os.path.join(os.path.dirname(os.path.abspath(__file__)),'kmap_land_%s.txt'%name)
setbb('full')
def P(lon,lat): return ((lon-BB[0])*K*math.cos(math.radians(38.5)), (BB[3]-lat)*K)
_lands={}
def land():
    if LANDF in _lands: return _lands[LANDF]
    if os.path.exists(LANDF): _lands[LANDF]=open(LANDF).read(); return _lands[LANDF]
    g=json.load(open(GEO)); out=[]
    for f in g['features']:
        gm=f['geometry']; polys=gm['coordinates'] if gm['type']=='MultiPolygon' else [gm['coordinates']]
        for poly in polys:
            ring=poly[0]
            if not any(BB[0]-3<x<BB[1]+3 and BB[2]-3<y<BB[3]+3 for x,y in ring): continue
            pts=[]; last=None
            for x,y in ring:
                x=min(max(x,BB[0]-1),BB[1]+1); y=min(max(y,BB[2]-1),BB[3]+1)
                p=P(x,y)
                if last is None or abs(p[0]-last[0])+abs(p[1]-last[1])>3.2: pts.append(p); last=p
            if len(pts)<4: continue
            xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
            if max(xs)-min(xs)<5 and max(ys)-min(ys)<5: continue
            out.append(rel(pts))
    r=''.join(out); open(LANDF,'w').write(r); _lands[LANDF]=r; return r
ADM='/tmp/geo/adm.geojson'
_kors={}
def kor():
    f=LANDF.replace('kmap_land_','kmap_kor_')
    if f in _kors: return _kors[f]
    if os.path.exists(f): _kors[f]=open(f).read(); return _kors[f]
    g=json.load(open(ADM)); out=[]
    for ft in g['features']:
        if ft['properties']['ADM0_A3'] not in ('KOR','PRK'): continue
        for poly_ in ft['geometry']['coordinates']:
            pts=[];last=None
            for x,y in poly_[0]:
                p=P(x,y)
                if last is None or abs(p[0]-last[0])+abs(p[1]-last[1])>3.0: pts.append(p); last=p
            if len(pts)<4: continue
            xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
            if max(xs)-min(xs)<5 and max(ys)-min(ys)<5: continue
            out.append(rel(pts))
    r=''.join(out); open(f,'w').write(r); _kors[f]=r; return r
def rel(pts):
    pts=[(round(x),round(y)) for x,y in pts]
    o='M%d,%d'%pts[0]; px,py=pts[0]; seq=[]
    for x,y in pts[1:]:
        if (x,y)==(px,py): continue
        seq.append('%d,%d'%(x-px,y-py)); px,py=x,y
    return o+'l'+' '.join(seq).replace(' -','-')+'z'
def poly(pts): return 'M'+' '.join('%.0f,%.0f'%P(*p) for p in pts)+'Z'
COL={'고구려':'#e8b4a0','백제':'#a8c8e8','신라':'#f2d58a','가야':'#b9dcae','발해':'#d4b8e0','고려':'#f2d58a','후백제':'#a8c8e8','후고구려':'#e8b4a0','조선':'#f2d58a'}
def svg(regions=(), marks=(), labels=(), arrows=(), lines=(), title='', bb='full', base=None):
    setbb(bb)
    """regions: (name, [(lon,lat)...], color?) ; marks: (lon,lat,text,style) ; labels: (lon,lat,text,size) ; arrows: ([(lon,lat)...], color, text?)"""
    import zlib; uid=str(zlib.crc32(repr((title,regions,marks,labels)).encode())%10**6)
    s=[f'<svg class="kmap" viewBox="0 0 {W:.0f} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:320px;display:block;margin:6px auto;background:#eef5fb;border:1px solid #9bb;border-radius:6px;font-family:sans-serif">']
    s.append(f'<defs><path id="P{uid}" d="{land()}"/><clipPath id="L{uid}"><use href="#P{uid}"/></clipPath><marker id="A{uid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="#b03030"/></marker></defs>')
    s.append(f'<use href="#P{uid}" fill="#fbf8ef" stroke="#7a8a95" stroke-width="0.7"/>')
    if base:
        s.append(f'<defs><path id="K{uid}" d="{kor()}"/><clipPath id="C{uid}"><use href="#K{uid}"/></clipPath></defs>')
        s.append(f'<use href="#K{uid}" fill="{base}" stroke="none"/>')
    s.append(f'<g clip-path="url(#{"C" if base else "L"}{uid})">')
    for r in regions:
        name,pts=r[0],r[1]; c=r[2] if len(r)>2 else COL.get(name,'#ddd')
        s.append(f'<path d="{poly(pts)}" fill="{c}" fill-opacity="0.85" stroke="#555" stroke-width="0.8" stroke-dasharray="3,2"/>')
    s.append('</g>')
    s.append(f'<use href="#P{uid}" fill="none" stroke="#7a8a95" stroke-width="0.7"/>')
    for pts,c in lines:
        s.append(f'<path d="{poly(pts)[:-1]}" fill="none" stroke="{c}" stroke-width="2.2"/>')
    for a in arrows:
        pts=a[0]; c=a[1] if len(a)>1 else '#b03030'
        d='M'+' '.join('%.0f,%.0f'%P(*p) for p in pts)
        s.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2" marker-end="url(#A{uid})"/>')
    for lon,lat,t,*st in labels:
        x,y=P(lon,lat); sz=st[0] if st else 13
        s.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{sz}" font-weight="700" text-anchor="middle" fill="#333" stroke="#fff" stroke-width="2.5" paint-order="stroke">{t}</text>')
    for lon,lat,t,*st in marks:
        x,y=P(lon,lat); kind=next((v for v in st if isinstance(v,str)),'dot'); dx=next((v for v in st if not isinstance(v,str)),6)
        if kind=='star': s.append(f'<text x="{x:.0f}" y="{y+4:.0f}" font-size="13" text-anchor="middle" fill="#c02020">★</text>')
        elif kind=='box': s.append(f'<rect x="{x-4:.0f}" y="{y-4:.0f}" width="8" height="8" fill="#c02020"/>')
        else: s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.2" fill="#c02020" stroke="#fff" stroke-width="1"/>')
        anc='start' if dx>=0 else 'end'
        s.append(f'<text x="{x+dx:.0f}" y="{y+4:.0f}" font-size="10.5" text-anchor="{anc}" fill="#222" stroke="#fff" stroke-width="2.2" paint-order="stroke">{t}</text>')
    if title: s.append(f'<text x="6" y="14" font-size="11" fill="#345">{title}</text>')
    s.append('</svg>')
    return ''.join(s)
