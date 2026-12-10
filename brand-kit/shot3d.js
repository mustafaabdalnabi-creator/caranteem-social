// usage: node shot3d.js <page.html> t1 t2 ... -> f<t>.jpg (WebGL pages)
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [,,page,...ts]=process.argv;const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
await p.goto('file://'+path.resolve(page));await p.waitForFunction(()=>window.isReady&&window.isReady(),null,{timeout:20000});await p.waitForTimeout(500);
for(const t of ts){await p.evaluate(t=>frame(t),+t);await p.screenshot({path:'f'+t+'.jpg',type:'jpeg',quality:80});}await b.close();})();
