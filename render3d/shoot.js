const {chromium}=require('/opt/node22/lib/node_modules/playwright');
const fs=require('fs');
(async()=>{
 const cfg=JSON.parse(process.argv[2]); const out=process.argv[3];
 const b=await chromium.launch({args:['--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:cfg.w,height:cfg.h}});
 p.on('console',m=>{const t=m.text(); if(!t.includes('GPU stall')) console.log(t)}); p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('http://localhost:8765/render.html');
 await p.waitForFunction('window.ready0');
 let t0=Date.now();
 await p.evaluate(c=>window.init(c),cfg); console.log('init ms',Date.now()-t0);
 t0=Date.now();
 await p.evaluate(c=>window.shot(c),cfg.cam);
 const d=await p.evaluate(()=>window.grab());fs.writeFileSync(out,Buffer.from(d.split(',')[1],'base64')); console.log('shot ms',Date.now()-t0);
 await b.close();
})();
