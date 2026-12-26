// node thumb_short.js 그림 "학년" "제목1" "제목2" "한마디" 출력.jpg
const {chromium}=require('playwright');const [,,img,g,t1,t2,h,out]=process.argv;(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/thumb_short.html?'+new URLSearchParams({img,g,t1,t2,h}));await p.waitForFunction(()=>document.title==='ok');await p.waitForTimeout(300);await p.screenshot({path:out,type:'jpeg',quality:92});await b.close()})();
