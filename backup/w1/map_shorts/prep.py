import json
d=json.load(open('/home/user/dl/c10.geojson'))
out={}
for f in d['features']:
    a=f['properties']['ADM0_A3']
    if a not in ('KOR','PRK','CHN','JPN','RUS'):continue
    g=f['geometry'];polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    keep=[]
    for p in polys:
        ring=p[0]
        if not any(118<x<134 and 31<y<46 for x,y in ring):continue
        # decimate lightly
        r=[ring[i] for i in range(0,len(ring),1 if a in('KOR','PRK') else 3)]
        if len(r)<4:continue
        keep.append([[round(x,3),round(y,3)] for x,y in r])
    out[a]=keep
    print(a,len(keep),sum(len(k) for k in keep))
json.dump(out,open('map.json','w'))
