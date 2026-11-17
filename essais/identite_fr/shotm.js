const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1280,height:720}});
for(const k of ['1','2','3']){await pg.goto('file://'+process.argv[2]+'?k='+k);await pg.waitForTimeout(300);await pg.screenshot({path:`mini_${k}.png`});}
await b.close();})();
