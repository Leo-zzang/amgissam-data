# 19곡 조선 옷 새 그림(q) 내려받기 → /tmp/w/fl19/NN_qI.webp (검은 띠는 자름)
import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'../13')
import getp
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
from getp import g
os.chdir(os.path.dirname(os.path.abspath(__file__)))
J=[l.split() for l in open('jobs_19k.txt') if l.strip()]
def f(a):
    k,j,i=a;g((k,j,i));o=f'/tmp/w/fl19/{k[1:]}_q{i}.webp';s=f'/tmp/w/mj/h13_{k}_{i}.png'
    if not os.path.exists(s): return k,i
    if not os.path.exists(o): Image.open(s).convert('RGB').save(o,quality=92)
with ThreadPoolExecutor(6) as p: print([x for x in p.map(f,[(k,j,i) for k,j in J for i in range(4)]) if x],len(J))
