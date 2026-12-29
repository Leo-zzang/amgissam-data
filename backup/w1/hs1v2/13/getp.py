# 13곡 조선 관복 새 그림(p) 고해상 내려받기: jobs_13.txt의 p작업 → /tmp/w/mj/h13_pNN_i.png
import re,os,subprocess
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
J=[l.split() for l in open('jobs_13.txt') if re.match(r'p\d',l)]
def g(a):
    k,j,i=a;o=f'/tmp/w/mj/h13_{k}_{i}.png'
    if not os.path.exists(o) or os.path.getsize(o)<1e5: subprocess.run(['curl','-sf','--retry','3','-o',o,f'https://cdn.midjourney.com/{j}/0_{i}.png'])
    if not os.path.exists(o): return o
    im=Image.open(o).convert('RGB');g=im.convert('L');dark=lambda y:g.crop((0,y,im.width,y+1)).getextrema()[1]<22  # 위아래 검은 띠 자르고 16:9로
    t,b=0,im.height
    while t<200 and dark(t): t+=1
    while b>im.height-200 and dark(b-1): b-=1
    if t or b<im.height:
        im=im.crop((0,t+2,im.width,b-2));w=round(im.height*16/9);x=(im.width-w)//2;im.crop((x,0,x+w,im.height)).resize((1456,816),Image.LANCZOS).save(o)
if __name__=='__main__':
  with ThreadPoolExecutor(8) as p: print([x for x in p.map(g,[(k,j,i) for k,j in J for i in range(4)]) if x],len(J))
