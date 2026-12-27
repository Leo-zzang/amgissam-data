// node thumb_long.js 그림 "고1 한국사1" "제목1|제목2" 출력.jpg [flip|side=800]
const {chromium}=require('playwright');const [,,img,s,t,out,flip]=process.argv;(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+__dirname+'/thumb_long.html?'+new URLSearchParams({img,s,t,...(flip?(flip.includes('=')?Object.fromEntries(new URLSearchParams(flip)):{flip:1}):{})}));await p.waitForFunction(()=>document.title==='ok');await p.waitForTimeout(300);await p.screenshot({path:out,type:'jpeg',quality:93});await b.close()})();
