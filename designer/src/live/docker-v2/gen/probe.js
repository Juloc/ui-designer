const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto('http://localhost:8765/stack-edit.html');
console.log(await p.evaluate(()=>{const e=document.elementFromPoint(720,878);return e.tagName+'.'+e.className+' '+e.parentElement.className}));await b.close()})();
