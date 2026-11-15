const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
for(const k of process.argv.slice(3)){await pg.goto('file://'+process.argv[2]+'?p='+k);await pg.waitForTimeout(300);await pg.screenshot({path:`perso_${k}.png`});}
await b.close();})();
