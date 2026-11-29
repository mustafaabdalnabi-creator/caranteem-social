// usage: node shot_carousel.js <page.html> <count> <outprefix>  -> 1080x1350 jpgs
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [,,page,cnt,pre]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.resolve(page));await p.waitForTimeout(900);for(let n=1;n<=+cnt;n++){await p.evaluate(n=>slide(n),n);await p.waitForTimeout(150);await p.screenshot({path:`${pre}_${n}.jpg`,type:'jpeg',quality:92});}await b.close();})();
