const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1440,height:900}});const p=await c.newPage();
await p.goto('http://localhost:8765/'+process.argv[2]+'.html');
const r=await p.evaluate(()=>{const f=document.querySelector('.fold');const s=f.querySelector('svg');const cs=getComputedStyle(s);return [f.getBoundingClientRect().toJSON(),s.getBoundingClientRect().toJSON(),cs.color,cs.stroke,cs.fill,cs.display,getComputedStyle(f).color,f.innerHTML]});console.log(JSON.stringify(r));
await p.screenshot({path:'/tmp/g2/out/zoom.png',clip:{x:176,y:110,width:700,height:150}});await b.close()})();
