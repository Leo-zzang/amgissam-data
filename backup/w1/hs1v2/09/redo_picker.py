# 09곡 다시 그린 13장면 고르기 페이지(결과 picks/s09redo). 형님 첫 고르기 결과는 picks_09.json에 저장.
import json,os,re,glob,base64,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.argv=['x']
import build_picker as bp
from PIL import Image
from card import make
R='''02:1,2 03:1,3 04:1,3 10:1,2 14:2 15:1,4 16:1,3 17:1,3 18:1,2 19:1,2 20:1 21:1,4 22:1 23:3,4 24:1 25:2,3 26:3,4 27:1 31:1,3 32:1,3 33:1 34:1,2 35:3,4 36:1,4 37:1,3'''
PK={a:[bp.S[a][2][int(i)-1] for i in b.split(',')] for a,b in (x.split(':') for x in R.split())}
json.dump(PK,open('picks_09.json','w'),indent=0)
N={'01':[1,3,0,2],'05':[2,0,1,3],'06':[3,1,0,2],'07':[1,2,3,0],'08':[0,1,2,3],'09':[3,1,2,0],'11':[0,3,1,2],'12':[1,0,3],'13':[0,2,1,3],'28':[0,3,2,1],'29':[2,1,0,3],'30':[1,0,2],'38':[0,1,3]}
json.dump({k:[f'{k}n_{i}' for i in v] for k,v in N.items()},open('redo_09.json','w'),indent=0)
P='picker/redo/';os.makedirs(P,exist_ok=True);[os.remove(f) for f in glob.glob(P+'*')]
O='/mnt/project-files/hanguksa1/songs_v2/09/다시그린그림/';os.makedirs(O,exist_ok=True);SC=[]
for k,v in N.items():
    t,l,_,cd=bp.S[k]
    for j,i in enumerate(v):
        im=Image.open(f"/tmp/w/fl09r/{'12b' if k=='12' else k}_{i}.webp").convert('RGB');im.save(f'{bp.M}{k}n_{i}.png');im.save(f'{O}{k}n_{i}.jpg',quality=93)
        im.resize((960,538),Image.LANCZOS).save(f'{P}{k}_{j}.webp',quality=78)
    make(f'{bp.M}{k}n_{v[0]}.png','/tmp/w/r09.jpg',l,bright=1.1,**cd)
    Image.open('/tmp/w/r09.jpg').resize((1280,720),Image.LANCZOS).save(f'{P}{k}_r.webp',quality=80);SC.append([k,t,l,len(v)])
t=open('../01/picker/index.html').read();a=t.index('const SC=');b=t.index('const SHOW=')
t=t[:a]+'const SC='+json.dumps([[k,f'{n} · {l}'] for k,n,l,c in SC],ensure_ascii=False)+';\nconst NN='+json.dumps({k:c for k,n,l,c in SC})+';\n'+t[b:]
t=t.replace('picks/s01new','picks/s09redo').replace("'01-'+n","'09-'+n").replace('한국사1 01곡 선사 시대와 고조선','한국사1 09곡 다시 그린 장면').replace('01곡 선사 시대와 고조선','09곡 다시 그린 장면').replace('한국사1 01곡','한국사1 09곡').replace('장면 20개','다시 그린 장면 13개')
I={os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(P+'*.webp'))}
t=t.replace("'img/'+n+'_r.webp'","IMG[n+'_r']").replace("'img/'+n+'_'+i+'.webp'","IMG[n+'_'+i]").replace('const SC=','const IMG='+json.dumps(I)+';\nconst SC=',1)
open('picker/redo.html','w').write(t);print(len(PK),PK['23'],len(SC))
