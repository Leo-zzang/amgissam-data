# 14번 숏츠 거북선 포격 동영상(가로 1280x720)을 세로 1080x1920으로: 가운데 4:5를 크게 쓰고 위 하늘·아래 바다는 세로 그림(vert14/15b.jpg)과 부드럽게 잇는다.
import os,sys
from PIL import Image,ImageFilter,ImageOps;import numpy as np
S='/tmp/w/s19/';B=np.asarray(ImageOps.fit(Image.open('vert14/15b.jpg').convert('RGB'),(1080,1920))).astype(float)
Y0,H=250,1500
def comp(n,cx):
    im=Image.open(f'{S}{n:04d}.jpg').convert('RGB').crop((0,5,1280,715));h=im.height;w=round(h*1080/H);x=int(min(max(cx*1280-w/2,0),1280-w))
    v=np.asarray(im.crop((x,0,x+w,h)).resize((1080,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2))).astype(float)
    m=np.ones(H);F=260;r=np.linspace(0,1,F);r=r*r*(3-2*r);m[:F]=r;m[-200:]=np.linspace(1,0,200)
    top=v[:40].mean((0,1));o=B.copy()
    o[:Y0+F]*=np.clip(top/ B[:Y0+F].mean((0,1)),.4,1.5)
    # 아래는 영상 맨 아래 바다를 뒤집어 잇는다
    k=1920-(Y0+H);ref=v[::-1][:k+200];o[Y0+H-200:]=ref[:1920-(Y0+H-200)]
    o[Y0:Y0+H]=o[Y0:Y0+H]*(1-m[:,None,None])+v*m[:,None,None]
    return Image.fromarray(np.clip(o,0,255).astype('uint8'))
if __name__=='__main__':
    if sys.argv[1]=='t':
        L=[comp(n,.52).resize((270,480)) for n in (5,25,45,65,85,105,125,145,165)];C=Image.new('RGB',(270*9,480));[C.paste(i,(270*j,0)) for j,i in enumerate(L)];C.save('/tmp/w/sv.jpg')
    else:  # 프레임 만들기 + scfg_14.json에 넣기 (build_short.py 14 77.72 107.9 다음에)
        import json
        R=os.getcwd();c=json.load(open('scfg_14.json'));c['scenes']=[x for x in c['scenes'] if os.path.exists(x['img'])];s={os.path.basename(x['img'])[:-4]:x for x in c['scenes']}
        def seq(k,F):
            d=f'clip14/s{k}';os.makedirs(d,exist_ok=True)
            for i,(n,cx,z) in enumerate(F):
                im=comp(max(1,min(192,n)),cx)
                if z>1: w,h=1080/z,1920/z;im=im.crop((int(540-w/2),int(800-h*.417),int(540+w/2),int(800-h*.417+h))).resize((1080,1920),Image.LANCZOS)
                im.save(f'{d}/{i+1:04d}.jpg',quality=92)
            s[k]['vf']={'dir':f'{R}/{d}','n':len(F),'fps':24}
        # 둥(77.88) 둥(78.8) 둥(79.8): 북소리마다 장면이 바뀌고 세 번째에 크게 터진다
        t0=s['15b']['t0'];F=[]
        for i in range(int((81.29+.9-t0)*24)):
            t=t0+i/24
            if t<78.75: F.append((3+round((t-t0)*24),.52,1+.03*(t-t0)))
            elif t<79.72: F.append((44+round((t-78.75)*24),.50,1.16+.04*(t-78.75)))
            else: F.append((139+round((t-79.72)*22),.52,1.0+.02*(t-79.72)))
        seq('15b',F);t0=s['15']['t0'];seq('15',[(62+round(i*.95),.54,1.0) for i in range(int((85.23+.9-t0)*24))])
        json.dump(c,open('scfg_14.json','w'),ensure_ascii=False,indent=1);print(len(F),[(x['t0'],os.path.basename(x['img']),bool(x.get('vf'))) for x in c['scenes']])
