// Optional offline UI check. A standalone graph has no Playwright dependency.
const { chromium }=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const {pathToFileURL}=require('node:url');
const {resolve}=require('node:path');
const fs=require('node:fs');
const assert=require('node:assert/strict');
const folder=process.argv[2]||process.cwd();
const checks=fs.mkdtempSync(require('node:path').join(require('node:os').tmpdir(),'grade-check-'));
const file=(s)=>pathToFileURL(resolve(folder,s)).href
;(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH,args:['--disable-gpu','--disable-extensions','--disable-background-networking']})
 const errs=[];
 try{
 const p=await browser.newPage({offline:true});p.setDefaultTimeout(18000);
 p.on('pageerror',e=>{errs.push(e.message);console.log(e.message)});
 p.on('request',r=>{if(!r.url().startsWith('file:'))errs.push(r.url())});
 const base=p.locator('#ra-network-18'),sel=p.locator('#rn-origin'),back=p.locator('#rn-back');
 const count=()=>p.locator('#rn-plot .rn-node').count();
 const ready=()=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
 const snap=async k=>{await ready();await base.screenshot({path:checks+'/'+k+'.png'})};
 const stat=async key=>{
  await ready();
  const metrics=await base.evaluate(el=>{
    const svg=el.querySelector('#rn-plot svg'),bl=svg.getBoundingClientRect();
    const labels=[...svg.querySelectorAll('text')].map(t=>[t.textContent,t.getBoundingClientRect()]);
    const overlaps=[],outside=[];
    for(const [i,[name,b]] of labels.entries()){
     if(b.right>bl.right+1||b.left<bl.left-1||b.top<bl.top-1||b.bottom>bl.bottom+1)outside.push(name);
     for(const [n2,c] of labels.slice(i+1)){
      if(Math.min(c.right,b.right)>Math.max(c.left,b.left)+1&&Math.min(c.bottom,b.bottom)>Math.max(c.top,b.top)+1)overlaps.push([name,n2]);
     }
    }
    return {w:bl.width,labels:labels.length,overlap:overlaps,out:outside,overflow:document.documentElement.scrollWidth-innerWidth,graphOverflow:el.scrollWidth-el.clientWidth}
   });
   if(metrics.out.length||metrics.overlap.length||metrics.graphOverflow>1||metrics.overflow>1) {errs.push([key,metrics]);console.log('issue',key,metrics)}
   return metrics;
  };
const loc=id=>p.locator('#rn-'+id);
const tab=mode=>p.locator('#rn-tabs button[data-view="'+mode+'"]');
const readData=id=>loc(id).evaluate(el=>JSON.parse(el.textContent));
async function checkHistoryFilters(reviews,data){
 for(const [key,include] of [['reassessed',()=>true],['rerated',e=>e.before!==e.after],['shortlist-review',e=>e.triggers.some(t=>t.id==='@shortlist')]]){
  const expected=data.flatMap((item,i)=>reviews[item.id]?.history?.some(include)?[i]:[]);
  const option=loc('scope').locator('option[value="'+key+'"]');
  assert.equal(await option.count(),Number(expected.length>0),key);
  if(!expected.length)continue;
  await loc('scope').selectOption(key);await ready();
  const shown=await loc('plot').locator('.rn-node').evaluateAll(nn=>nn.map(n=>Number(n.dataset.n)));
  assert.deepEqual(shown.sort((a,b)=>a-b),expected,key);
 }
}
async function checkHistory(fileName,zh){
 // Keep the release files intact. Only the temporary browser fixture contains synthetic judgments.
 const doc=fs.readFileSync(resolve(folder,fileName),'utf8');
 const json=doc.match(/id="rn-reviews">([\s\S]*?)<\/script>/)[1];
 const reviews=JSON.parse(json);
 const significance=zh?'率先提出 <对照>。':'Introduced the <control>.';
 const reason=zh?'独立对照复现了该结果。':'An independent comparison confirmed the result.';
 const monthly=zh?'月度校准':'Monthly calibration';
 const source='https://example.org/paper#fig2';
 const history=[
  {date:'2026-12-21',snapshot:'2026-12-20',before:'S',after:'A',reason:'<em>Literal</em>',triggers:[{id:'@monthly',name:monthly}],source:'javascript:alert(1)',locator:'§1'},
  {date:'2026-12-22',snapshot:'2026-12-22',before:'A',after:'A',reason:'LongReference'.repeat(8),triggers:[{id:'outside',name:'<External>'}],source,locator:'§2'},
  {date:'2026-12-23',snapshot:'2026-12-23',before:'A',after:'S',reason,triggers:[{id:'2608.30760',name:'PRACTICE'},{id:'outside',name:'External control'}],source,locator:'Fig. 2'}
 ];
 Object.assign(reviews['2612.17172'],{significance,history});
 Object.assign(reviews['2608.30760'],{significance,history:[]});
 // Future batches may contain only revisions. Exercise both formats across a year boundary.
 const datasetJson=doc.match(/id="rn-dataset">([\s\S]*?)<\/script>/)[1];
 const dataset=JSON.parse(datasetJson);
 dataset[0][0].sets.push('2099-01-02','rev-2099-01-02');
 dataset[0][1].sets.push('2098-12-31','new-2098-12-31','earlier-2098-12-31');
 const analysisJson=doc.match(/id="rn-analysis">([\s\S]*?)<\/script>/)[1];
 const analysis=JSON.parse(analysisJson);
 analysis.nodes[0].time='2099.01';
 const encode=x=>JSON.stringify(x).replaceAll('<','\\u003c');
 const fixture=resolve(checks,fileName);
 fs.writeFileSync(fixture,doc.replace(json,()=>encode(reviews)).replace(datasetJson,()=>encode(dataset)).replace(analysisJson,()=>encode(analysis)));
 await p.goto(pathToFileURL(fixture).href+'?node=2612.17172');await ready();
 const card=loc('info').locator('.rn-grade-card'),panel=card.locator('.rn-history');
 assert.ok((await card.innerText()).includes(significance));
 assert.ok((await card.innerText()).includes(zh?'历史贡献':'Historical contribution'));
 assert.match(await panel.locator('summary').innerText(),zh?/复评记录.*3.*A → S/:/Reassessments.*3.*A → S/);
 await panel.locator('summary').click();
 const text=await panel.innerText();
 for(const value of [reason,monthly,'2026-12-23','2026-12-22','2026-12-21','2026-12-20',
                    'S → A',zh?'维持 A':'Kept at A','<em>Literal</em>','<External>','External control','§1']){
  assert.ok(text.includes(value),value);
 }
 assert.ok(text.indexOf('2026-12-23')<text.indexOf('2026-12-22'));
 assert.ok(text.indexOf('2026-12-22')<text.indexOf('2026-12-21'));
 assert.equal(await panel.locator('a').count(),2);
 const evidence=panel.locator('a').filter({hasText:'Fig. 2'});
 assert.equal(await evidence.getAttribute('href'),source);
 assert.equal(await evidence.getAttribute('rel'),'noopener noreferrer');
 assert.equal(await panel.locator('button').count(),1);
 for(const width of [1360,390,320]){
  await p.setViewportSize({width,height:844});await ready();
  assert.ok(await card.evaluate(el=>el.scrollWidth<=el.clientWidth+1&&el.getBoundingClientRect().right<=innerWidth+1),fileName+' history at '+width);
 }
 await card.screenshot({path:resolve(checks,'history-'+(zh?'zh':'en')+'.png')});
 await panel.locator('button').click();await ready();
 assert.match(await loc('info').locator('.rn-title').innerText(),/PRACTICE/);
 assert.ok((await card.innerText()).includes(significance));
 assert.equal(await panel.count(),0);
 await back.click();await ready();
 assert.equal(await panel.count(),1);
 await checkHistoryFilters(reviews,dataset[0]);
 await loc('delta').click();await ready();
 assert.equal(await loc('scope').inputValue(),'2099-01-02');
 assert.equal(await count(),1);
 assert.equal(await loc('scope').locator('option[value="new-2099-01-02"]').count(),0);
 await tab('date').click();
 assert.equal(await loc('legend').locator('button').filter({hasText:'2099'}).locator('small').textContent(),'1');
 for(const [key,id] of [['rev-2099-01-02','0'],['2098-12-31','1'],['new-2098-12-31','1'],['earlier-2098-12-31','1']]){
  await loc('scope').selectOption(key);
  assert.equal(await loc('plot').locator('.rn-node').getAttribute('data-n'),id);
 }
 await stat('dated-filters-'+fileName);
 console.log(fileName,'review history, links and narrow screens checked');
}
async function checkReports(fileName,zh){
 await p.setViewportSize({width:390,height:844});
 await p.goto(file(fileName)+'?node=2612.12589');await ready();
 assert.match(await p.title(),/^Robot Agent Atlas/);
 assert.equal(await p.locator('html').getAttribute('lang'),zh?'zh-CN':'en');
 const [data]=await readData('dataset'),reports=await readData('reports');
 const report=loc('info').locator('.rn-report');
 assert.match(await report.innerText(),/RoboRAS/);
 await loc('lang').click();await p.waitForLoadState('load');await ready();
 assert.equal(new URL(p.url()).searchParams.get('node'),'2612.12589');
 assert.equal(await p.locator('html').getAttribute('lang'),zh?'en':'zh-CN');
 assert.match(await report.innerText(),/RoboRAS/);
 await p.goto(file(fileName)+'?rn-priority=all');await ready();
 const attached=data.filter(item=>item.report);
 assert.ok(Object.keys(reports).length>=3);
 for(const item of attached){
  await sel.selectOption(String(data.indexOf(item)));await ready();
  const note=reports[item.report];
  assert.equal(await report.locator('summary').innerText(),note.title);
  await report.locator('summary').click();
  assert.equal(await report.locator('p').innerText(),note.summary);
  assert.equal(/\p{Script=Han}/u.test(note.summary),zh);
  assert.match(note.url,/^https:\/\//);
  assert.equal(await report.locator('a').getAttribute('href'),note.url);
  assert.equal(await report.locator('a').getAttribute('rel'),'noopener noreferrer');
  assert.ok(await report.evaluate(el=>el.scrollWidth<=el.clientWidth+1),item.id);
  if(item.id==='2612.12589')await report.screenshot({path:resolve(checks,'note-'+(zh?'zh':'en')+'.png')});
 }
 console.log(fileName,attached.length,'research note previews and node links checked');
}
for(const fileName of ['research-graph.html','research-graph-zh.html']){
 const zh=fileName.includes('-zh'),lang=zh?'zh':'en';
 await checkHistory(fileName,zh);
 await checkReports(fileName,zh);
 await p.setViewportSize({width:1360,height:960});
 await p.goto(file(fileName));await ready();
 const [data]=await readData('dataset'),reviews=await readData('reviews'),analysis=await readData('analysis');
 const papers=data.filter(item=>item.type==='paper'),total=papers.length;
 assert.equal(Object.keys(reviews).length,total);
 assert.equal(analysis.nodes.length,data.length);
 const inScope=key=>data.filter(item=>item.sets.includes(key));
 const keys=[...new Set(data.flatMap(item=>item.sets))];
 const latest=keys.filter(k=>/^\d{4}-\d\d-\d\d$/.test(k)).sort().at(-1)
   ||keys.filter(k=>/^dec\d\d$/.test(k)).sort().at(-1);
 const update=inScope(latest);
 const withdrawal=reviews['2612.32182'].history.find(event=>event.date==='2026-12-31');
 assert.ok(withdrawal);
 assert.deepEqual([withdrawal.before,withdrawal.after],['A','C']);
 assert.ok(inScope('2026-12-31').some(item=>item.id==='sparta-magenta'));

 const byGrade=key=>key==='all'?data.length:papers.filter(item=>key.includes(reviews[item.id].priority)).length;
 const index=id=>String(data.findIndex(item=>item.id===id));
 assert.equal(await count(),byGrade('SA'));
 if(!zh){
  await p.mouse.move(0,0);await ready();
  await base.locator('.rn-panel').screenshot({path:resolve(checks,'atlas.png')});
 }
 const b=k=>p.locator('button[data-priority="'+k+'"]');
 const set=async k=>{await b(k).click();await ready();};
 const panel=loc('reading');
 await panel.locator('summary').click();await ready();
 assert.equal(await panel.locator('article').count(),byGrade('SA'));
 await panel.locator('summary').click();await ready();
 await snap(zh?'selected':'selected-en');
 for(const gr of ['S','A','B','C','SA','all']){
   await set(gr);
   assert.equal(await count(),byGrade(gr),gr);
   assert.equal(await b(gr).getAttribute('aria-pressed'),'true');
   const marks=await p.locator('#rn-plot .rn-node').evaluateAll(nn=>nn.map(n=>n.dataset.priority));
   if(gr!=='all')assert.ok(marks.every(t=>gr.includes(t)));
   if(gr==='all')assert.equal(marks.filter(Boolean).length,total);
   await stat(lang+gr)
 }
 for(const level of new Set(Object.values(reviews).map(r=>r.depth))){
  await loc('depth').selectOption(level);
  assert.equal(await count(),papers.filter(item=>reviews[item.id].depth===level).length,level);
 }
 await set('SA');
 // Use a resource ID for the empty-result test. A project name can also match a graded study.
 await loc('query').fill('phail-ops');assert.equal(await count(),0);
 await loc('broaden').click();assert.equal(await count(),1);
 await set('all');
 for(const filter of ['expansion','verification','callable','policy-repair','sandbox-feedback','agent-for-simulation','visual-pretraining','capture-to-sim']){
  const matches=inScope(filter);
  if(!matches.length)continue;
  await loc('scope').selectOption(filter);await ready();
  assert.equal(await count(),matches.length);
  assert.ok(matches.some(item=>item.type==='paper'&&reviews[item.id]));
  assert.ok(matches.some(item=>item.type!=='paper'));
  if(filter==='capture-to-sim'){
   assert.ok(matches.some(item=>item.id==='2612.48047'),'ActMirror in the capture collection');

   for(const id of ['crobotia-has','has-viewer','2611.41005','2609.21751','forcetwin-assets']){
    assert.ok(matches.some(item=>item.id===id),id);
   }
   const has=matches.find(item=>item.id==='crobotia-has');
   assert.ok(has.urls.includes('https://x.com/crobotia_ai/status/2138276205103358017'));
   assert.ok(reviews['2612.26114'].history.some(change=>
    change.date==='2026-12-30'&&change.before==='A'&&change.after==='B'));
  }
  if(filter==='agent-for-simulation'){
   const series=matches.find(item=>item.id==='pantheon-simulation-demos');
   assert.ok(series);
   assert.equal(series.urls.filter(url=>url.startsWith('https://x.com/ericli_/status/')).length,4);
   assert.equal(matches.filter(item=>item.name.startsWith('SimFoundry')).length,2);
  }
  if(filter==='visual-pretraining'){
   // Later reassessments can change the current priority.
   for(const [id,before,after] of [['2612.23888','B','A'],['2612.40013','A','B']]){
    const change=reviews[id].history.find(event=>event.date==='2026-12-30');
    assert.ok(change,id);
    assert.deepEqual([change.before,change.after],[before,after],id);
   }
   assert.ok(matches.some(item=>item.id==='manyworlds-81k'&&item.type==='data'));
  }
  if(filter==='sandbox-feedback'){
   const shortcuts=await loc('picks').locator('button').allTextContents();
   assert.deepEqual(shortcuts.slice(0,2),['Toccata','Simify']);
   for(const id of ['deploybench','2612.36361','raiden-multitask-eval-rollouts']){
    assert.ok(matches.some(item=>item.id===id),id);
   }
  }
  if(filter==='policy-repair'){
   const shortcuts=await loc('picks').locator('button').allTextContents();
   assert.deepEqual(shortcuts.slice(0,2),['ManiCycle','WeightSmith']);
   assert.ok(matches.some(item=>item.id==='manicycle-reference'&&item.type==='code'));
  }
  if(filter==='callable'){
   const shortcuts=await loc('picks').locator('button').allTextContents();
   assert.deepEqual(shortcuts.slice(0,2),['Versal','VersalScope']);
  }
  await loc('scope').selectOption('all');await ready();
 }
 const independent=inScope('independent');
 if(independent.length){
  await loc('scope').selectOption('independent');await ready();
  assert.equal(await count(),independent.length);
  assert.ok(independent.every(item=>item.type==='paper'&&reviews[item.id]));
  await loc('scope').selectOption('all');await ready();
 }
 for(const q of ['DIME','Mimir']){
  await loc('query').fill(q);assert.ok(await p.locator('#rn-origin option').filter({hasText:'DIME'}).count()>0)
 }
 await set('all');
 const inspected=await p.evaluate(zh=>{
   const elt=id=>document.getElementById('rn-'+id);
   const data=JSON.parse(elt('dataset').textContent)[0];
   const reviews=JSON.parse(elt('reviews').textContent);
   const menu=elt('origin'),ids=new Map(data.map((item,i)=>[item.id,i]));
   const originalOptions=[...menu.options];
   let count=0,reassessments=0;
   for(const [idx,item] of data.entries()){
    if(item.type!=='paper'){if(reviews[item.id])throw Error('graded source');continue}
    menu.value=String(idx);menu.dispatchEvent(new Event('change'));
    const card=elt('info').querySelector('.rn-grade-card');
    const r=reviews[item.id];
    if(!card||!card.innerText.includes(r.priority)||!card.textContent.includes(r.finding)||!card.textContent.includes(r.limit)||!card.textContent.includes(r.delta)||card.querySelector('a').getAttribute('href')!==r.source)throw Error(item.name+' grade card');
    if(!card.querySelector(':scope > .rn-card-links button')||!reviews[r.peer])throw Error('comparison missing '+idx);
    const comparison=card.querySelector('.rn-competition');
    if(r.competition){
     const {peer,reason,question}=r.competition;
     if(!comparison||comparison.querySelector('strong').textContent!==question||
        comparison.querySelector('p').textContent!==reason||
        !comparison.querySelector('button').textContent.includes(data[ids.get(peer)].name))throw Error('shortlist comparison '+item.id);
    }else if(comparison)throw Error('unexpected shortlist comparison '+item.id);
    const history=r.history||[],rows=card.querySelectorAll('.rn-reassessment');
    if(rows.length!==history.length)throw Error('history mismatch '+idx);
    if(history.length&&history.at(-1).after!==r.priority)throw Error('stale grade '+item.id);
    for(const [n,row] of rows.entries()){
     const event=history[history.length-1-n];
     const change=event.before===event.after?(zh?'维持 ':'Kept at ')+event.after:event.before+' → '+event.after;
     if(row.querySelector('time').textContent!==event.date||row.querySelector('strong').textContent!==change||
        row.querySelector('p').textContent!==event.reason||row.querySelector('a')?.getAttribute('href')!==event.source||
        !row.querySelector('a').textContent.includes(event.locator))throw Error('incorrect reassessment '+item.id);
     const links=[...row.querySelectorAll('button')];
     const targets=event.triggers.filter(t=>ids.has(t.id)&&t.id!==item.id);
     if(links.length!==targets.length||event.triggers.some(t=>!row.textContent.includes(t.name)))throw Error('incorrect triggers '+item.id);
     for(const [j,link] of links.entries()){
      link.click();
      if(menu.value!==String(ids.get(targets[j].id)))throw Error('wrong trigger target '+item.id);
      elt('back').click();
      if(menu.value!==String(idx))throw Error('wrong return from trigger '+item.id);
     }
     reassessments++;
    }
    if(!!card.querySelector('.rn-significance')!==!!r.significance)throw Error('contribution mismatch '+idx);
    if(card.innerText.includes('undefined'))throw Error('missing value '+idx);
    count++;
   }
   menu.value='-1';menu.dispatchEvent(new Event('change'));
   if(menu.options.length!==originalOptions.length||originalOptions.some((o,i)=>o!==menu.options[i]))
    throw Error('Node navigation replaced the filtered options');
   return {count,reassessments};
 },zh);
 console.log(lang,inspected,'review cards checked');
 assert.equal(inspected.count,total);
 assert.equal(inspected.reassessments,Object.values(reviews).reduce((n,r)=>n+(r.history?.length||0),0));
 const runtime=data.flatMap((item,i)=>item.sets.includes('realtime')?[i]:[]);
 if(runtime.length){
  await set('SA');
  await loc('scope').selectOption('realtime');await ready();
  const shown=await loc('plot').locator('.rn-node').evaluateAll(nn=>nn.map(n=>Number(n.dataset.n)));
  assert.deepEqual(shown.sort((a,b)=>a-b),runtime);
  assert.ok(shown.some(i=>data[i].id==='flashcua'));
  assert.equal(new URL(await loc('lang').getAttribute('href'),p.url()).searchParams.get('rn-scope'),'realtime');
  assert.match(await loc('picks').innerText(),/FlashCUA/);
 }
 await checkHistoryFilters(reviews,data);
 await set('SA');
 const sample=papers.find(item=>['S','A'].includes(reviews[item.id].priority));
 await loc('query').fill(sample.id);
 await loc('query').press('Enter');await ready();
 await stat(lang+'-card');
 assert.equal(await sel.inputValue(),index(sample.id));
 if(zh)await snap('card');
 const values=()=>sel.evaluate(el=>[...el.options].map(o=>o.value));
 const filtered=await values(),peer=index(reviews[sample.id].peer);
 await loc('info').locator('.rn-grade-card > .rn-card-links button').click();
 assert.equal(await sel.inputValue(),peer);
 assert.deepEqual(await values(),filtered.includes(peer)?filtered:['-1',peer,...filtered.slice(1)]);
 await back.click();assert.equal(await sel.inputValue(),index(sample.id));
 assert.deepEqual(await values(),filtered);
 await set('SA');
 await p.setViewportSize({width:390,height:844});await ready();await stat(lang+'-phoneSA');
 if(zh)await snap('phoneSA');
 await set('all');assert.equal(await count(),data.length);await set('S');assert.equal(await count(),byGrade('S'));
 await loc('lang').click();await p.waitForLoadState('load');await ready();
 assert.equal(await count(),byGrade('S'));
 await p.setViewportSize({width:1360,height:960});
 await p.goto(file(fileName));await ready();assert.equal(await count(),byGrade('SA'));

 const metrics=await loc('metrics').innerText();
 const citations=data.reduce((n,item)=>n+item.o.length,0).toLocaleString('en-US');
 assert.ok(metrics.includes(citations+(zh?' 条库内引用':' citations')));
 assert.ok((await loc('breakdown').innerText()).includes(String(total)));
 assert.equal(await loc('table').locator('button').count(),analysis.names.length);
 const grouped=await loc('table').locator('tbody tr').evaluateAll(rows=>rows.map(r=>Number(r.cells[1].textContent)));
 assert.deepEqual(grouped,analysis.names.map((_,i)=>analysis.nodes.filter(n=>n.group===i).length));
 await stat(lang);if(zh)await snap('full');
 await loc('delta').click();await ready();
 assert.equal(await loc('scope').inputValue(),latest);
 assert.equal(await loc('view').inputValue(),'sim');
 assert.equal(await count(),update.length);
 await stat(lang+'-update');if(zh)await snap('delta');
 await loc('delta').click();
 assert.equal(await count(),data.length);
 for(const key of keys.filter(k=>/^(?:(?:dec|new|rev|earlier)\d\d|(?:(?:new|rev|earlier)-)?\d{4}-\d\d-\d\d)$/.test(k))){
  await loc('scope').selectOption(key);assert.equal(await count(),inScope(key).length,key);
 }
 await loc('scope').selectOption(latest);
 for(const mode of ['cluster','evolution','role','date','sim','source']){
  await tab(mode).click();await ready();assert.equal(await count(),update.length);await stat(lang+'-'+mode)
 }
 await loc('type').selectOption('paper');assert.equal(await count(),update.filter(item=>item.type==='paper').length);
 await loc('type').selectOption('');
 // The origin menu only contains the current scope. Include the historical citation examples.
 await loc('scope').selectOption('all');
 const checked=await p.evaluate(latest=>{
  const data=JSON.parse(document.querySelector('#rn-dataset').textContent)[0];
  const menu=document.querySelector('#rn-origin'),results=[];
  for(const [idx,item] of data.entries()){
   if(!item.sets.includes('dec20')&&!item.sets.includes(latest))continue;
   menu.value=String(idx);menu.dispatchEvent(new Event('change'));
   const info=document.querySelector('#rn-info');
   if(info.querySelector('.rn-title')?.textContent!==item.t||info.querySelectorAll('.rn-note b').length!==(item.sets.includes('dec20')||item.parts?.length===3?3:0)||!info.querySelector('.rn-links a'))throw Error('Missing notes '+item.id);
   if(item.id==='supersonic-2026' && !document.querySelector('#rn-line a[href*="SuperSONIC_v0.pdf#page="]'))throw Error('No citation PDF');
   if(item.id==='2611.18359' && document.querySelectorAll('#rn-line a[href*="#bib."]').length<56)throw Error('Missing Grid anchors');
   results.push(item.id);
  }
  menu.value='-1';menu.dispatchEvent(new Event('change'));
  return results.length
 },latest);
 assert.equal(checked,data.filter(item=>item.sets.includes('dec20')||item.sets.includes(latest)).length);
 await loc('type').selectOption('paper');assert.equal(await count(),total);
 await loc('query').fill('no-such-robotics-graph-node');assert.equal(await count(),0);
 await loc('type').selectOption('');
 for(const q of ['DexTutor','Real2Prim2Real','2612.16207','2612.28589','RoboLumine','supersonic-2026']){
  await loc('query').fill(q);assert.ok(await count()>=1,q)
 }
 await loc('query').fill('');await tab('cluster').click();
 await p.setViewportSize({width:390,height:825});await ready();await stat(lang+'-mobile');
 await loc('delta').click();await ready();await stat(lang+'-mobile-delta');
 assert.equal(await loc('scope').inputValue(),latest);
 if(zh)await snap('phone');
 const selected=update.find(item=>item.type==='paper')||update[0];
 await sel.selectOption(index(selected.id));await ready();
 assert.equal(await loc('info').locator('.rn-title').textContent(),selected.t);
 await stat(lang+'-mobile-latest');
 await loc('lang').click();await p.waitForLoadState('load');await ready();
 assert.equal(await loc('scope').inputValue(),latest);
 assert.equal(await sel.inputValue(),index(selected.id));
 await p.goto(file(fileName)+'?rn-scope=dec20&rn-view=sim');await ready();
 await loc('query').fill('2612.28589');await loc('query').press('Enter');await ready();
 await stat(lang+'-mobile-node');
 await loc('lang').click();await p.waitForLoadState('load');await ready();
 assert.equal(await loc('scope').inputValue(),'dec20');
 assert.match(await loc('info').innerText(),/ReSoccer/);
 await p.goto(file(fileName)+'?rn-scope=dec20&rn-view=sim');await ready();assert.equal(await count(),inScope('dec20').length);
 await loc('table').locator('button').first().click();await ready();
 assert.equal(await loc('spot').inputValue(),'cluster-0');assert.equal(await count(),total);
 console.log(lang,metrics.replaceAll('\n',' '),checked,'records, desktop and mobile');
}
assert.deepEqual(errs,[]);
console.log('Offline checks passed. Screenshots in',checks);
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
