// node shotf.js page.html t1,t2,... outprefix
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [,,pg,ts,pre]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const e=[];p.on('pageerror',x=>e.push(x.message));await p.goto('file://'+path.resolve(pg));await p.waitForTimeout(800);
for(const t of ts.split(',')){await p.evaluate(t=>frame(t),+t);await p.screenshot({path:pre+t+'.jpg',type:'jpeg',quality:80});}
console.log(e);await b.close();})();
