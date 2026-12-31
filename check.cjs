const assert=require('node:assert/strict');
const {chromium}=require('playwright');
(async()=>{
const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH});
try{
 const p=await browser.newPage({offline:true,viewport:{width:1280,height:840}});p.setDefaultTimeout(3000);let errs=[];
 p.on('pageerror',e=>{errs.push(e.message);console.log(e.message)});p.on('request',r=>{if(!r.url().startsWith('file:'))errs.push(r.url())});
 await p.goto(require('node:url').pathToFileURL(__dirname+'/outputs/palanga-parking.html').href);
 const wait=()=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r()))));
 const shot=async n=>{await wait();if(process.env.SCREENSHOTS)await p.screenshot({path:process.env.SCREENSHOTS+'/'+n+'.png'})};
 await p.click('#winter');await shot('finder');await p.click('[data-area="5"]');await shot('vytauto');await p.click('#summer');await shot('northsummer');
 await p.click('#fit');await shot('finsummer');
 await p.click('#winter');
 let bad=await p.evaluate(()=>{let b=[];for(let a of [false,true]){season(a);for(let f of F.filter(active)){select(f,true);draw();let g=screen(geom(f)),m=marks.find(m=>m.f===f),[x,y]=m?[m.x,m.y]:along(g,length(g)*.52);if(hit(x,y,true)!==f||!$('details').innerText.includes(f.n)||!Number.isFinite(s))b.push([a,F.indexOf(f),f.n,x,y]);}}return b});console.log('hit test',bad);
 await p.click('#fit');await p.click('#winter');
 await p.fill('#query','Vytauto 87');await p.press('#query','Enter');assert.match(await p.innerText('#pop'),/No off-season/);await p.click('#summer');assert.match(await p.innerText('#pop'),/08:00–18:00/);
 await p.click('#fit');await p.click('#winter');
 for(const [width,height] of [[320,568],[390,844],[768,1024],[1440,900]]){
 await p.setViewportSize({width,height});await wait();await p.click('#winter');await p.click('#fit');await wait();
 assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth===innerWidth && document.querySelector('aside').scrollWidth<=document.querySelector('aside').clientWidth));
 if(width===390){await shot('fmobile');await p.click('[data-area="5"]');await shot('vn');await p.fill('#query','Vytauto 112');await p.press('#query','Enter');await shot('nearby');await p.locator('.row').first().click();await shot('mdetail');await p.click('#close');}
 await p.click('#summer');await p.click('#fit');if(width===390)await shot('fsmobile');
 }
 await p.click('#fit'); await p.click('#winter'); await p.click('[data-area="5"]');
 await p.selectOption('#filter','seasonal');assert.equal(await p.locator('.row').count(),await p.evaluate(()=>F.filter(off).length));await p.click('#summer');assert.equal(await p.inputValue('#filter'),'all');
 await p.selectOption('#filter','lot');assert.equal(await p.locator('.row').count(),3);await p.selectOption('#filter','short');assert.equal(await p.locator('.row').count(),7);
 await p.selectOption('#filter','no');assert.equal(await p.evaluate(()=>F.filter(active).some(f=>f.z===5||f.tag==='checkbay')),false);
 await p.click('#fit');await p.click('#winter');await p.click('[data-area="5"]');await p.locator('.row').first().click();assert.match(await p.innerText('#pop'),/08:00/);await p.click('#summer');assert.match(await p.innerText('#pop'),/18:00/);assert.deepEqual(bad,[]);
 assert.deepEqual(errs,[]);console.log('All checks done')
}finally{await browser.close()}})()
