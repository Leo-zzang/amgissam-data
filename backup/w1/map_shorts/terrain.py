import numpy as np,math,sys
from PIL import Image
def tx(lon,z):return (lon+180)/360*2**z
def ty(lat,z):r=np.radians(lat);return (1-np.log(np.tan(r)+1/np.cos(r))/np.pi)/2*2**z
def build(z,l0,l1,a0,a1,ppd,out,pal):
    COS=math.cos(math.radians(37.5))
    W=int((l1-l0)*ppd*COS);H=int((a1-a0)*ppd)
    lon=np.linspace(l0,l1,W);lat=np.linspace(a1,a0,H)
    X=tx(lon,z)*256;Y=ty(lat,z)*256
    x0=int(X.min()//256);x1=int(X.max()//256);y0=int(Y.min()//256);y1=int(Y.max()//256)
    M=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256),np.float32)
    for x in range(x0,x1+1):
        for y in range(y0,y1+1):
            try:a=np.asarray(Image.open(f'/home/user/dem/{z}/{x}_{y}.png').convert('RGB'),np.float32)
            except:continue
            M[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
    xi=np.clip((X-x0*256).astype(int),0,M.shape[1]-1);yi=np.clip((Y-y0*256).astype(int),0,M.shape[0]-1)
    E=M[yi][:,xi]
    # hillshade
    mpp=111320/ppd
    gy,gx=np.gradient(E,mpp)
    ex=2.2 if ppd<1000 else 1.6
    slope=np.arctan(ex*np.hypot(gx,gy));asp=np.arctan2(-gx,gy)
    az,alt=math.radians(315),math.radians(40)
    hs=np.sin(alt)*np.cos(slope)+np.cos(alt)*np.sin(slope)*np.cos(az-asp)
    hs=np.clip(hs,0,1)
    land=E>0.5
    def ramp(v,stops):
        v=np.asarray(v);out=np.zeros(v.shape+(3,),np.float32)
        xs=[s[0] for s in stops]
        for c in range(3):out[...,c]=np.interp(v,xs,[s[1][c] for s in stops])
        return out
    if pal=='modern':
        lc=ramp(E,[(0,(118,146,96)),(150,(140,160,104)),(500,(176,170,122)),(1000,(160,138,104)),(1600,(150,135,125)),(2500,(235,235,235))])
        sc=ramp(-E,[(0,(92,150,178)),(50,(52,110,150)),(200,(30,74,118)),(1500,(16,40,78)),(3500,(8,22,50))])
    else:
        lc=ramp(E,[(0,(214,196,150)),(300,(205,182,132)),(900,(176,150,108)),(1800,(150,128,98)),(2600,(210,200,180))])
        sc=ramp(-E,[(0,(150,182,170)),(60,(120,160,152)),(300,(96,136,132)),(2000,(70,108,110))])
    shade=(hs*1.25+0.05)[...,None]
    L=np.clip(lc*(0.35+0.85*shade),0,255)
    shs=np.clip(np.sin(alt)*np.cos(np.arctan(0.4*np.hypot(gx,gy)))+0.0,0,1)[...,None]
    S=sc*(0.9+0.1*shs)
    img=np.where(land[...,None],L,S)
    if pal!='modern':
        n=np.random.default_rng(0).normal(0,6,img.shape[:2])[...,None];img=np.clip(img+n,0,255)
    Image.fromarray(img.astype(np.uint8)).save(out,quality=90)
    print(out,W,H)
pal=sys.argv[1]
build(9,118.5,133.5,31.5,45.0,330,f'/home/user/sh/base_{pal}.jpg',pal)
build(11,125.8,129.4,34.1,35.5,1300,f'/home/user/sh/coast_{pal}.jpg',pal)
