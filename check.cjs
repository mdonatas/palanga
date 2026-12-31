const assert=require('node:assert/strict');
const {chromium}=require('playwright');
(async()=>{
const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH});
try{
 const p=await browser.newPage({offline:true,viewport:{width:1280,height:840}});p.setDefaultTimeout(3000);let errs=[];
 p.on('pageerror',e=>{errs.push(e.message);console.log(e.message)});p.on('request',r=>{if(!r.url().startsWith('file:'))errs.push(r.url())});
 await p.goto(require('node:url').pathToFileURL(__dirname+'/docs/index.html').href);
 const wait=()=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r()))));
 const shot=async n=>{await wait();if(process.env.SCREENSHOTS)await p.screenshot({path:process.env.SCREENSHOTS+'/'+n+'.png'})};
 const missing=await p.evaluate(()=>F.flatMap(f=>[f.d,f.h,f.price,f.note]).filter(text=>text&&!locationsLT[text]));
 assert.deepEqual(missing,[],'Missing Lithuanian location translations');
 const switchLanguage=lang=>p.click('[data-lang="'+lang+'"]');
 const mapState=()=>p.evaluate(()=>[cx,cy,s,summer,mode,F.indexOf(selection),anchor]);
 assert.equal(await p.getAttribute('html','lang'),'lt');
 await p.click('#summer');
 assert.match(await p.innerText('#rates'),/2,20\s*€/);
 await p.selectOption('#filter','1');
 await p.fill('#query','Vytauto 87');
 await p.press('#query','Enter');
 assert.match(await p.innerText('#details'),/Darbo dienomis/);
 const before=await mapState();
 await switchLanguage('en');
 assert.deepEqual(await mapState(),before);
 assert.match(await p.innerText('#details'),/Workdays free/);
 assert.match(await p.innerText('#rates'),/€2.20/);
 await p.reload();
 assert.equal(await p.getAttribute('html','lang'),'en');
 await switchLanguage('lt');
 await p.fill('#query','Gintaro muziejus');
 await p.press('#query','Enter');
 assert.match(await p.innerText('#distance'),/Gintaro muziejus/);
 await switchLanguage('en');
 assert.match(await p.innerText('#distance'),/Amber Museum/);
 assert.equal(await p.inputValue('#query'),'Amber Museum');
 await p.fill('#query','Palangos baznycia');
 assert.match(await p.innerText('#results'),/Church of the Assumption/);
 await switchLanguage('lt');
 assert.match(await p.innerText('#results'),/Palangos bažnyčia/);
 await p.click('#fit');
 await p.click('#info');
 assert.match(await p.innerText('#guide'),/Stovėjimas Palangoje/);
 await p.keyboard.press('Escape');
 await p.click('#winter');await shot('finder');await p.click('[data-area="5"]');await shot('vytauto');await p.click('#summer');await shot('northsummer');
 await p.click('#fit');await shot('finsummer');
 await p.click('#winter');
 const bad=await p.evaluate(()=>{
  const failures=[];
  for(const language of ['en','lt']){
   document.querySelector('[data-lang="'+language+'"]').click();
   for(const isSummer of [false,true]){
    season(isSummer);
    for(const feature of F.filter(active)){
     select(feature,true);
     draw();
     const line=screen(geom(feature));
     const marker=marks.find(m=>m.f===feature);
     const [x,y]=marker?[marker.x,marker.y]:along(line,length(line)*.52);
     const details=$('details').innerText;
     if(hit(x,y,true)!==feature || !details.includes(locationText(feature.n)) ||
        /undefined|NaN/.test(details) || !Number.isFinite(s)){
      failures.push({language,isSummer,name:feature.n,x,y});
     }
    }
   }
  }
  return failures;
 });
 assert.deepEqual(bad,[]);
 await p.click('#fit');await p.click('#winter');
 await p.fill('#query','Vytauto 87');await p.press('#query','Enter');assert.match(await p.innerText('#pop'),/Ne sezono metu/);await p.click('#summer');assert.match(await p.innerText('#pop'),/08:00–18:00/);
 await p.click('#fit');await p.click('#winter');
 for(const [width,height] of [[320,568],[390,844],[768,1024],[1440,900]]){
 await p.setViewportSize({width,height});await wait();await p.click('#winter');await p.click('#fit');await wait();
 assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth===innerWidth && document.querySelector('aside').scrollWidth<=document.querySelector('aside').clientWidth));
 for(const lang of ['en','lt']){
  await switchLanguage(lang);
  assert.ok(await p.evaluate(()=>['header','aside','#languages','.tabs','#rates','#key','#list','#areas'].every(sel=>{
   const el=document.querySelector(sel);
   return el.scrollWidth<=el.clientWidth+1;
  })),lang+' layout at '+width);
  if(width===320||width===768)await shot(lang+width);
 }
 if(width===390){await shot('fmobile');await p.click('[data-area="5"]');await shot('vn');await p.fill('#query','Vytauto 112');await p.press('#query','Enter');await shot('nearby');await p.locator('.row').first().click();await shot('mdetail');await p.click('#close');}
 await p.click('#summer');await p.click('#fit');if(width===390)await shot('fsmobile');
 }
 await p.click('#fit'); await p.click('#winter'); await p.click('[data-area="5"]');
 await p.selectOption('#filter','seasonal');assert.equal(await p.locator('.row').count(),await p.evaluate(()=>F.filter(off).length));await p.click('#summer');assert.equal(await p.inputValue('#filter'),'all');
 await p.selectOption('#filter','lot');assert.equal(await p.locator('.row').count(),3);await p.selectOption('#filter','short');assert.equal(await p.locator('.row').count(),7);
 await p.selectOption('#filter','no');assert.equal(await p.evaluate(()=>F.filter(active).some(f=>f.z===5||f.tag==='checkbay')),false);
 await p.click('#fit');await p.click('#winter');await p.click('[data-area="5"]');await p.locator('.row').first().click();assert.match(await p.innerText('#pop'),/08:00/);await p.click('#summer');assert.match(await p.innerText('#pop'),/18:00/);
 assert.deepEqual(errs,[]);console.log('All checks done')
}finally{await browser.close()}})()
