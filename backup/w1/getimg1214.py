import json,subprocess
from PIL import Image
# gaps: reuse neighbor scene
FILL={'13':{9:8,10:8,11:13,12:13,18:17},'14':{3:2,6:5}}
for k in ['12','13','14']:
    J=json.load(open(f'jobs{k}.json'));P=json.load(open(f'picks_{k}.json'))
    for i,m in P.items():
        i=int(i);png=f'img/w1_{k}_s{i+1:02d}.png'
        url=f'https://cdn.midjourney.com/{J[str(i)]}/0_{m-1}.png'
        r=subprocess.run(['curl','-s','-f','-o',png,url]);
        if r.returncode: print('FAIL',k,i,url);continue
        Image.open(png).convert('RGB').resize((1920,1080),Image.LANCZOS).save(png[:-3]+'jpg',quality=92)
    for i,src in FILL.get(k,{}).items():
        import shutil;shutil.copy(f'img/w1_{k}_s{src+1:02d}.jpg',f'img/w1_{k}_s{i+1:02d}.jpg')
    print(k,'ok')
