import math,os,sys,concurrent.futures as cf,urllib.request
def tx(lon,z):return int((lon+180)/360*2**z)
def ty(lat,z):r=math.radians(lat);return int((1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*2**z)
z=int(sys.argv[1]);l0,l1,a0,a1=map(float,sys.argv[2:6])
jobs=[(z,x,y) for x in range(tx(l0,z),tx(l1,z)+1) for y in range(ty(a1,z),ty(a0,z)+1)]
os.makedirs(f'/home/user/dem/{z}',exist_ok=True)
def get(j):
    z,x,y=j;p=f'/home/user/dem/{z}/{x}_{y}.png'
    if os.path.exists(p):return
    for k in range(3):
        try:urllib.request.urlretrieve(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',p);return
        except Exception as e:err=e
    print('fail',j,err)
with cf.ThreadPoolExecutor(16) as ex:list(ex.map(get,jobs))
print(len(jobs))
