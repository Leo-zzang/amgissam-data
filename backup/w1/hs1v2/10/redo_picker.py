# 10곡 다시 그린 장면 고르기 페이지(결과 picks/s10re2): 형님이 다시 만들기로 적으신 25장면만. 고르신 장면은 picks_10.json(17번은 4번도 고르심).
import json,os,glob,base64,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.argv=['x']
import build_picker as bp
from PIL import Image
from card import make
R='02:3,4 03:1 06:1,3 09:2,3 10:1,4 13:3,4 14:1,4 16:1,3 22:1,2 23:1,3,4 24:1,2 29:1,4 30:1,3 31:1,3 32:1 34:2,5 35:1,2 40:1,4'
PK={a:[bp.S[a][2][int(i)-1] for i in b.split(',')] for a,b in (x.split(':') for x in R.split())}
json.dump(PK,open('picks_10.json','w'),indent=0)
N={'01':[1,2,0],'04':[2,1,3,0],'05':[1,2,0,3],'07':[0,3,2,1],'08':[1,3,0,2],'11':[1,2,0,3],'18':[1,3,2,0],'19':[1,0,3,2],'20':[2,3,0,1],'21':[1,2,0,3],'25':[1,0,3,2],'33':[2,3,1,0],'38':[2,1,3,0],'41':[0,1,3,2]}
Q={'12':[1,0,2,3],'15':[1,2,3,0],'17':[3,0,2,1],'26':[2,0,3,1],'27':[2,3,0,1],'28':[0,3,1,2],'36':[1,0,2,3],'37':[2,1,0,3],'39':[3,1,2,0],'42':[3,0,1,2],'43':[0,3,1,2]}
P='picker/redo/';os.makedirs(P,exist_ok=True);[os.remove(f) for f in glob.glob(P+'*')]
O='/mnt/project-files/hanguksa1/songs_v2/10/다시그린그림/';os.makedirs(O,exist_ok=True);SC=[];C={}
for k,(t,l,c,cd) in bp.S.items():
    if k in PK: continue
    if k not in N and k not in Q: print('빠짐',k);continue
    V,x=(Q[k],'q') if k in Q else (N[k],'n')
    for i in V:
        src=x+k if x=='q' else k+'b' if k in('04','05','11') else k
        im=Image.open(f'/tmp/w/fl10r/{src}_{i}.webp').convert('RGB');im.save(f'{bp.M}{k}{x}_{i}.png');im.save(f'{O}{k}{x}_{i}.jpg',quality=93)
    c=[f'{k}{x}_{i}' for i in V]
    C[k]=c
    for j,x in enumerate(c): Image.open(bp.M+x+'.png').convert('RGB').resize((960,538),Image.LANCZOS).save(f'{P}{k}_{j}.webp',quality=78)
    make(bp.M+c[0]+'.png','/tmp/w/r10.jpg',l,bright=1.1,**cd)
    Image.open('/tmp/w/r10.jpg').resize((1280,720),Image.LANCZOS).save(f'{P}{k}_r.webp',quality=80);SC.append([k,t,l,len(c)])
json.dump(C,open('redo_10.json','w'),indent=0)
t=open('../01/picker/index.html').read();a=t.index('const SC=');b=t.index('const SHOW=')
t=t[:a]+'const SC='+json.dumps([[k,f'{n} · {l}'] for k,n,l,c in SC],ensure_ascii=False)+';\nconst NN='+json.dumps({k:c for k,n,l,c in SC})+';\n'+t[b:]
t=t.replace('picks/s01new','picks/s10re2').replace("'01-'+n","'10-'+n").replace('한국사1 01곡 선사 시대와 고조선','한국사1 10곡 다시 그린 장면').replace('01곡 선사 시대와 고조선','10곡 다시 그린 장면').replace('한국사1 01곡','한국사1 10곡').replace('장면 20개',f'다시 그린 장면 {len(SC)}개')
I={os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(P+'*.webp'))}
t=t.replace("'img/'+n+'_r.webp'","IMG[n+'_r']").replace("'img/'+n+'_'+i+'.webp'","IMG[n+'_'+i]").replace('const SC=','const IMG='+json.dumps(I)+';\nconst SC=',1)
open('picker/redo.html','w').write(t);print(len(PK),len(SC),len(t)//2**20,'MB')
