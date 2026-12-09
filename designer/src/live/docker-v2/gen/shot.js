const {chromium}=require('playwright');
(async()=>{
 const pages=process.argv.slice(2); const b=await chromium.launch();
 const dir='/home/user/ui-designer/designer/src/live/docker-v2/';
 for(const p of pages){
  for(const [tag,w,h,sch] of [['pc-hell',1440,900,'light'],['handy-dunkel',375,812,'dark']]){
   const c=await b.newContext({viewport:{width:w,height:h},colorScheme:sch}); const pg=await c.newPage();
   await pg.goto('http://localhost:8765/'+p+'.html'); await pg.waitForTimeout(400);
   const over=await pg.evaluate((W)=>{const o=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.right>W+1&&!e.closest('.swipe,.tabs-scroll,.table-wrap,.dk-log,.tb-btns,[popover]'))o.push(e.tagName+'.'+e.className+' '+Math.round(r.right))});return o.slice(0,6)},w);
   const H=await pg.evaluate(()=>document.documentElement.scrollHeight);await pg.setViewportSize({width:w,height:Math.max(h,H)});await pg.waitForTimeout(150);await pg.screenshot({path:`/tmp/g2/out/${p}-${tag}.png`,fullPage:false});
   if(over.length)console.log(p,tag,'OVER',over);
   await c.close();
  }
 }
 await b.close();
})();
