# 끝 화면: '○○는 어떤 직업일까요?' 먼저 → 2초 뒤 그림 → 5초 뒤 정답 (12-14 형님)
import sys,subprocess,urllib.parse,os
k,job,ans,img=sys.argv[1:5]
W='/home/user/amgissam-data/backup/w1'
js=f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1920,height:1080}}}});
for(const s of [0,1,2]){{await p.goto('file://{W}/hs1/quiz.html?st='+s+'&job={urllib.parse.quote(job)}&ans={urllib.parse.quote(ans)}&img={urllib.parse.quote(img)}');await p.waitForTimeout(700);await p.screenshot({{path:'/tmp/qz'+s+'.png'}})}}await b.close()}})()"""
subprocess.run(['node','-e',js],check=True,cwd=W+'/hs1')
z="scale=3840:2160,zoompan=z='1+0.03*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=30"
R=lambda *a:subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
R('-loop','1','-t','2.4','-i','/tmp/qz0.png','-loop','1','-t','3.4','-i','/tmp/qz1.png','-loop','1','-t','4.6','-i','/tmp/qz2.png',
  '-filter_complex','[0][1]xfade=transition=fade:duration=0.6:offset=1.8[x];[x][2]xfade=transition=fade:duration=0.5:offset=4.6,fade=t=in:st=0:d=0.5,format=yuv420p[v]',
  '-map','[v]','-r','30','-c:v','libx264','-pix_fmt','yuv420p',f'{W}/seg/cred_hs1_{k}_L.mp4')
print('ok')
