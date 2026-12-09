const {chromium}=require('/opt/node22/lib/node_modules/playwright');
const fs=require('fs');
function cr(p0,p1,p2,p3,t){const t2=t*t,t3=t2*t;return p0.map((_,i)=>0.5*((2*p1[i])+(-p0[i]+p2[i])*t+(2*p0[i]-5*p1[i]+4*p2[i]-p3[i])*t2+(-p0[i]+3*p1[i]-3*p2[i]+p3[i])*t3));}
const K=[
 {t:0,  pos:[690,25,155], look:[640,600,150]},
 {t:3.5,pos:[690,250,152],look:[560,720,150]},
 {t:7,  pos:[830,420,150],look:[600,800,120]},
 {t:10, pos:[930,500,150],look:[640,850,110]},
 {t:12.5,pos:[900,560,148],look:[630,850,105]},
];
const FPS=24,DUR=K[K.length-1].t,N=Math.round(FPS*DUR);
function camAt(f){let t=Math.min(f/FPS,DUR);let i=0;while(i<K.length-2&&t>K[i+1].t)i++;
 let u=(t-K[i].t)/(K[i+1].t-K[i].t);u=u*u*(3-2*u)*0.5+u*0.5;
 const g=(a)=>K[Math.max(0,Math.min(K.length-1,a))];
 const pos=cr(g(i-1).pos,g(i).pos,g(i+1).pos,g(i+2).pos,u),look=cr(g(i-1).look,g(i).look,g(i+1).look,g(i+2).look,u);
 return {fov:64,pos,look};}
(async()=>{
 const [a,b,w,h]=process.argv.slice(2).map(Number); const out=process.argv[6]||'frames';
 if(process.argv[2]==='count'){console.log(N);return;}
 const cfg={w,h,cut:null,ao:true,bloom:0.12,sunDir:[1,0.42,0.22],sunI:3.0,fill:0.0,hemi:0.3,env:0.25};
 const br=await chromium.launch({args:['--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await br.newPage({viewport:{width:w,height:h}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('http://localhost:8765/render.html');await p.waitForFunction('window.ready0');
 await p.evaluate(c=>window.init(c),cfg);
 for(let f=a;f<Math.min(b,N);f++){await p.evaluate(c=>window.shot(c),camAt(f));const d=await p.evaluate(()=>window.grab());fs.writeFileSync(`${out}/f${String(f).padStart(4,'0')}.png`,Buffer.from(d.split(',')[1],'base64'));}
 await br.close();
})();
