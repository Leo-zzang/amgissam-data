# 숏츠 끝 화면(세로): '○○는 어떤 직업일까요?' → 1.8초 뒤 그림 → 4.6초 뒤 정답, 9.2초
import sys,subprocess,urllib.parse
k,job,ans,img=sys.argv[1:5]
W='/home/user/amgissam-data/backup/w1'
js=f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
for(const s of [0,1,2]){{await p.goto('file://{W}/hs1/quizV.html?st='+s+'&k={k}&job={urllib.parse.quote(job)}&ans={urllib.parse.quote(ans)}&img={urllib.parse.quote(img)}');await p.waitForTimeout(700);await p.screenshot({{path:'/tmp/qv'+s+'.png'}})}}await b.close()}})()"""
subprocess.run(['node','-e',js],check=True,cwd=W+'/hs1')
R=lambda *a:subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
R('-loop','1','-t','2.4','-i','/tmp/qv0.png','-loop','1','-t','3.4','-i','/tmp/qv1.png','-loop','1','-t','4.6','-i','/tmp/qv2.png',
  '-filter_complex','[0][1]xfade=transition=fade:duration=0.6:offset=1.8[x];[x][2]xfade=transition=fade:duration=0.5:offset=4.6,fade=t=in:st=0:d=0.5,format=yuv420p[v]',
  '-map','[v]','-r','30','-c:v','libx264','-pix_fmt','yuv420p',f'{W}/seg/credV_hs1_{k}.mp4')
print('ok')
