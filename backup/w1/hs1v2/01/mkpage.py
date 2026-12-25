import re,json
t=open('/tmp/w/tpl.html').read()
sc=json.load(open('picker/sc.json'))
import sys
REDO=sys.argv[1:]   # 번호를 주면 그 장면만 있는 '다시 그린 장면' 페이지
WHY=json.load(open('redo_why.json')) if REDO else {}
if REDO: sc=[[k,n,l+(' — '+WHY[k]),c] for k,n,l,c in sc if k in REDO]
t=re.sub(r'<title>.*?</title>','<title>한국사1 01곡 장면 고르기</title>\n<meta name="claude:search" content="고1 한국사1 01곡 선사 시대와 고조선 암기송의 장면 20개를 고르는 페이지. 장면마다 자막과 유물 사진이 들어간 추천 화면을 먼저 보고, 후보 그림을 체크하거나 다시 만들기 메모를 남긴다.">',t,flags=re.S)
t=re.sub(r'<h1>.*?</h1>','<h1>한국사1 01곡 선사 시대와 고조선 · 장면 고르기</h1>',t)
t=re.sub(r'<div class="note">.*?</div>','<div class="note">장면마다 맨 위는 제가 추천하는 그림으로 만든 화면이에요(1번 그림). 쓸 그림을 아래에서 체크해 주세요. 체크하지 않은 장면은 추천 그림으로 만들게요. 마음에 안 들면 \'다시 만들기\'에 적어 주세요. 자동으로 저장돼요.</div>',t,count=1)
a=t.index('const SC=');b=t.index('const SHOW=')
t=t[:a]+'const SC='+json.dumps([[k,f'{n} · {l}'] for k,n,l,c in sc],ensure_ascii=False)+';\nconst NN='+json.dumps({k:c for k,n,l,c in sc})+';\n'+t[b:]
t=t.replace("'13-'+n","'01-'+n").replace("'img/13-'+n+'_'+i+'.webp?v=4'","'img/'+n+'_'+i+'.webp'").replace("'img/01-'+n+'_'+i+'.webp?v=4'","'img/'+n+'_'+i+'.webp'").replace("picks/s13v5","picks/s01new")
t=t.replace("const g=document.createElement('div');g.className='grid';","const rv=document.createElement('img');rv.src='img/'+n+'_r.webp';rv.alt='추천 화면';rv.loading='lazy';rv.className='rv';rv.onclick=()=>{$('zi').src=rv.src;$('zoom').classList.add('on')};d.appendChild(rv);\nconst g=document.createElement('div');g.className='grid';")
t=t.replace("' '+(i+1));","' '+(i+1)+(i===0?' 추천':''));")
t=t.replace("</style>",".rv{width:100%;display:block;border-radius:8px;margin-bottom:10px;cursor:zoom-in}.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.pic label{font-size:16px;padding:5px 9px}.pic label{pointer-events:none}.pic input{width:22px;height:22px}\n#list{max-width:1000px}</style>",1)
if REDO:
    t=t.replace('picks/s01new','picks/s01redo').replace('한국사1 01곡 장면 고르기','한국사1 01곡 다시 그린 장면').replace('선사 시대와 고조선 · 장면 고르기','다시 그린 장면 '+str(len(sc))+'개').replace('장면 20개를','다시 그린 장면을')
open('picker/redo.html' if REDO else 'picker/index.html','w').write(t)
