"""Natural Earth(공공 데이터) 해안선으로 지도 바탕 path 만들기 → maps.json"""
import json, sys
def rings(geo):
    for f in geo['features']:
        g = f['geometry']; cs = g['coordinates']
        polys = [cs] if g['type'] == 'Polygon' else cs
        for p in polys:
            for r in p: yield f, r
def path(geo, lon0, lon1, lat0, lat1, W, H, minpts=3, step=1.0, filt=None):
    out = []
    for f, r in rings(geo):
        if filt and not filt(f): continue
        if not any(lon0 - 5 <= x <= lon1 + 5 and lat0 - 5 <= y <= lat1 + 5 for x, y in r): continue
        pts = []; last = None
        for x, y in r:
            px = (x - lon0) / (lon1 - lon0) * W; py = (lat1 - y) / (lat1 - lat0) * H
            px = min(max(px, -6), W + 6); py = min(max(py, -6), H + 6)
            q = (round(px / step) * step, round(py / step) * step)
            if q != last: pts.append(q); last = q
        if len(pts) < minpts: continue
        out.append('M' + ' '.join(f'{x:g},{y:g}' for x, y in pts) + 'Z')
    return ''.join(out)
land110 = json.load(open(sys.argv[1] + '/ne_110m_land.geojson'))
land50 = json.load(open(sys.argv[1] + '/ne_50m_land.geojson'))
cty = json.load(open(sys.argv[1] + '/ne_50m_admin_0_countries.geojson'))
M = {}
M['world'] = dict(box=[-170, 190, -58, 82], W=360, H=168, d=path(land110, -170, 190, -58, 82, 360, 168, 4, 1))
# 동아시아: 경도 105~150, 위도 15~50
M['ea'] = dict(box=[100, 150, 3, 50], W=320, H=301, d='')
# 국경선(동아시아)
def bfilt(f): return True
bd = []
for f, r in rings(cty):
    pass
M['ea']['d'] = path(cty, 100, 150, 3, 50, 320, 301, 4, 2)
M['world']['d'] = path(land110, -170, 190, -58, 82, 360, 168, 4, 1.5)
json.dump(M, open('maps.json', 'w'))
print({k: len(v['d']) if isinstance(v, dict) else len(v) for k, v in M.items()})
