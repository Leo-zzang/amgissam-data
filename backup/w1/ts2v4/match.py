import json,glob,subprocess,numpy as np,os
from PIL import Image
W='/tmp/rr/backup/w1';ST={'09':37.8,'10':29.0,'14':41.2,'15':51.6,'16':43.4}
def frame(k,t):
    p=f'/tmp/rr/f_{k}_{t:.1f}.png'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',f'/tmp/rr/old/t{k}_shorts.mp4','-frames:v','1',p],check=True)
    return Image.open(p).convert('L')
def vec(im):
    im=im.resize((1080,1920)).crop((40,620,860,1250)).resize((82,63));a=np.asarray(im,float);return (a-a.mean())/(a.std()+1e-6)
res={}
for k,st in ST.items():
    C=json.load(open(f'{W}/cfgvt{k}.json'));S=C['scenes'];seen={}
    for i,s in enumerate(S):
        t1=S[i+1]['t0'] if i+1<len(S) else C['dur']
        a,b=max(s['t0'],st),min(t1,st+48)
        if b-a<1.5 or s['img'] in seen: continue
        f=vec(frame(k,(a+b)/2-st));sc=s['img'].split('_')[-1][:2]
        best=[]
        for c in glob.glob(f'{W}/ts2/mjvert/{k}-{sc}*.jpg'):
            best.append((float((vec(Image.open(c).convert('L'))*f).mean()),os.path.basename(c)))
        best.sort(reverse=True);seen[s['img']]=best[0][1];print(k,s['img'],best[:2])
    res[k]=seen
json.dump(res,open('/tmp/rr/map.json','w'),indent=1)
