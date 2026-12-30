// Navigation, responsive layout and offline article tests for both standalone pages.
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {tmpdir} = require('node:os');
const {resolve, join} = require('node:path');
const {pathToFileURL} = require('node:url');
const root = process.argv[2] || '.';
const output = fs.mkdtempSync(join(tmpdir(),'atlas-ui-'));
const file = lang => pathToFileURL(resolve(root,lang==='zh'?'research-graph-zh.html':'research-graph.html')).href;

async function check(browser, lang) {
  const page = await browser.newPage({offline:true, viewport:{width:1360,height:900}, colorScheme:'light'});
  page.setDefaultTimeout(5500);
  const errors=[];
  const shared=new Map();
  page.on('pageerror',e=>{errors.push(e.message);console.error(e.message)});
  page.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
  const other=lang==='zh'?'en':'zh';
  const loc=id=>page.locator('#rn-'+id);
  const area=section=>page.locator('.atlas-tabs [data-go="'+section+'"]');
  const tab=key=>loc('paper').locator('[data-tab="'+key+'"]');
  const ready=()=>page.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done))));
  async function go(key) {
    await area(key).click();
    await loc(key).waitFor({state:'visible'});
    await ready();
    assert.equal(await area(key).getAttribute('aria-current'),'page');
  }
  async function switchLang(expected) {
    await loc('lang').click();
    await page.waitForURL(file(expected)+'*');
    await ready();
    assert.equal(await page.locator('html').getAttribute('lang'),expected==='en'?'en':'zh-CN');
  }
  async function layout(label) {
    await ready();
    const shell=await page.evaluate(()=>{
      const app=document.querySelector('#ra-network-18');
      const pick=selector=>{
        const el=document.querySelector(selector), css=getComputedStyle(el);
        const {x,width,height}=el.getBoundingClientRect();
        return [x,width,height,css.fontFamily,css.fontSize,css.fontWeight,css.color,css.borderRadius,css.backgroundColor];
      };
      const search=document.querySelector('[data-search]:not([hidden]) label');
      return [pick('.wordmark'),pick('.atlas-tabs'),pick('#rn-lang'),pick('[data-search]:not([hidden]) label'),
              getComputedStyle(app).getPropertyValue('--ac'),getComputedStyle(app).backgroundColor,
              search.clientWidth,innerWidth>790?document.querySelector('#rn-'+app.dataset.section+' .side-panel').clientWidth:0];
    });
    const dark=label.endsWith('dark');
    const activeColor=await page.locator('.atlas-tabs a[aria-current="page"]').evaluate(a=>getComputedStyle(a).color);
    assert.equal(activeColor,dark?'rgb(208, 214, 226)':'rgb(48, 55, 68)','Unexpected graphite accent in '+label);
    const key=page.viewportSize().width+'-'+(dark?'dark':'light');
    if(shared.has(key))assert.deepEqual(shell,shared.get(key),'Inconsistent navigation or palette in '+label);
    else shared.set(key,shell);
    const bad=await page.evaluate(()=>{
      const errors=[];
      if(document.documentElement.scrollWidth>innerWidth+1) errors.push('document');
      for(const el of document.querySelectorAll('.mast,.rn-panel,.ra-paper,.ra-index,.ra-feature,.ra-below,.ra-long,.ra-summaryplot,.article-body')){
        if(el.getBoundingClientRect().width && el.scrollWidth>el.clientWidth+2) errors.push(el.className+' +' + (el.scrollWidth-el.clientWidth));
      }
      return errors;
    });
    assert.deepEqual(bad,[],label+' '+page.viewportSize().width+' '+bad.join(', '));
  }
  async function snap(label) {
    await page.mouse.move(0,0);
    await page.evaluate(()=>window.scrollTo(0,0));
    await layout(label);
    await page.screenshot({path:resolve(output,lang+'-'+label+'.png')});
  }
  await page.goto(file(lang));
  await loc('plot').locator('svg').waitFor();
  const communityColors=()=>loc('legend').locator('.rn-key').evaluateAll(dots=>dots.map(d=>getComputedStyle(d).backgroundColor));
  const lightColors=await communityColors();
  const reviews=Object.values(JSON.parse(await loc('reviews').textContent()));
  assert.equal(await loc('plot').locator('.rn-node').count(),reviews.filter(r=>['S','A'].includes(r.priority)).length);
  await snap('map');
  const start=loc('plot').locator('.rn-node[tabindex="0"]');
  await start.focus();
  const firstId=await start.getAttribute('data-n');
  await page.keyboard.press('ArrowRight');
  if(await start.getAttribute('data-n')===firstId)await page.keyboard.press('ArrowLeft');
  assert.notEqual(await start.getAttribute('data-n'),firstId);
  await page.keyboard.press('Enter');
  await loc('peek').waitFor();
  await loc('back').click();
  const mapCoordinates=()=>loc('plot').locator('.rn-node>circle:first-of-type').evaluateAll(nodes=>
    nodes.map(n=>[n.getAttribute('cx'),n.getAttribute('cy')]));
  const grouped=await mapCoordinates();
  assert.ok(grouped.length>32);
  await loc('layout').click();
  const original=await mapCoordinates();
  assert.equal(original.length,grouped.length);
  assert.notDeepEqual(original,grouped);
  assert.equal(await loc('layout').getAttribute('aria-pressed'),'true');
  await loc('in').click();
  assert.equal(await loc('fit').textContent(),'150%');
  await switchLang(other);
  assert.equal(await loc('fit').textContent(),'150%');
  assert.equal(await loc('layout').getAttribute('aria-pressed'),'true');
  await loc('reset').click();
  await switchLang(lang);
  await loc('query').fill('RoboRAS');
  await loc('query').press('Enter');
  await snap('connections');
  await loc('peek').locator('.primary').click();
  await loc('paper').waitFor();
  assert.match(await loc('paper').locator('h2').innerText(),/RoboRAS/);
  assert.equal(await loc('lib-count').textContent(),String(reviews.length));
  assert.deepEqual(await loc('paper').locator('.ra-measure b').allTextContents(),['88%','76%','74%','59%']);
  await tab('evidence').click();
  await switchLang(other);
  assert.equal(await tab('evidence').getAttribute('aria-pressed'),'true');
  assert.match(await loc('paper').innerText(),/RoboRAS/);
  await switchLang(lang);
  await tab('related').click();
  assert.ok(await loc('paper').locator('.ra-rel').count()>0);
  await tab('overview').click();
  await snap('library');
  await loc('paper').locator('.ra-prose>.text-link').click();
  await loc('article').waitFor();
  assert.match(await loc('article').locator('h2').textContent(),/RoboRAS/);
  await switchLang(other);
  assert.match(await loc('article').locator('h2').innerText(),/RoboRAS/);
  await switchLang(lang);
  await loc('article').locator('.article-links button').last().click();
  await loc('map').waitFor();
  assert.equal(await loc('query').inputValue(),'RoboRAS');
  assert.match(await loc('info').innerText(),/RoboRAS/);
  await loc('reset').click();
  await go('journal');
  await snap('journal');
  await page.locator('.ra-cta').click();
  const articleUrl=page.url();
  assert.match(articleUrl,/section=journal/);
  const notes=JSON.parse(await loc('journal-data').textContent());
  assert.equal(new URL(articleUrl).searchParams.get('note'),notes[0].key);
  assert.equal(await loc('article').locator('h2').innerText(),notes[0].title);
  await page.reload();
  await loc('article').waitFor();
  await snap('article');
  await loc('toc').locator('[data-go=journal]').click();
  await loc('note-query').fill('RoboRAS');
  await loc('note-query').press('Enter');
  assert.match(await loc('article').locator('h2').innerText(),/RoboRAS/);
  await loc('toc').locator('[data-go=journal]').click();
  const articles=await loc('cover').locator('[data-article]').count()+1;
  assert.equal(articles,notes.length);
  await page.locator('.ra-cta').click();
  const visited=new Set();
  for(let i=0;i<articles;i++){
    const title=await loc('article').locator('h2').innerText();
    visited.add(title);
    assert.ok((await loc('article').locator('.article-body').innerText()).length>250);
    await loc('article').locator('.article-links').last().waitFor();
    await loc('article').locator('.next-article').click();
  }
  assert.equal(visited.size,articles);
  await go('library');
  await loc('lib-query').fill('rua-arena');
  assert.match(await loc('paper').locator('h2').innerText(),/RUA-Arena/);
  await loc('lib-query').fill('');
  await loc('lib-grade').locator('[data-grade=S]').click();
  assert.equal(await loc('lib-count').innerText(),String(reviews.filter(r=>r.priority==='S').length));
  await loc('lib-pager').locator('button').last().click();
  await loc('lib-list').locator('button').first().click();
  const secondPage=await loc('paper').locator('h2').innerText();
  await loc('lib-list').locator('button').nth(1).click();
  await page.goBack();
  await ready();
  assert.equal(await loc('paper').locator('h2').innerText(),secondPage);
  for (const width of [1440,1024,810,768,590,390,320]) {
    await page.setViewportSize({width,height:844});
    await page.goto(file(lang));
    await layout('map');
    assert.ok((await loc('plot').boundingBox()).y < 330);
    if(width===390) {
      await snap('map-phone');
      await loc('filters').click();
      await loc('done').click();
    }
    await go('library');
    await layout('library');
    if(width===390) {
      await snap('library-phone');
      await page.locator('.ra-showlist').click();
      await loc('lib-query').fill('2612.12589');
      await loc('lib-query').press('Enter');
      await loc('paper').waitFor();
      assert.match(await loc('paper').locator('h2').innerText(),/RoboRAS/);
    }
    await go('journal');
    await layout('journal');
    if(width===390)await snap('journal-phone');
    await page.locator('.ra-cta').click();
    await layout('note');
  }
  await page.setViewportSize({width:1280,height:860});
  await page.emulateMedia({colorScheme:'dark'});
  for(const view of ['map','library','journal']){
    await go(view);
    if(view==='map')assert.deepEqual(await communityColors(),lightColors,'Community colors changed in dark mode');
    await snap(view+'-dark');
  }
  await page.setViewportSize({width:390,height:844});
  for (const [id, best] of [['crobotia-has','3.3 mm'],['2609.21751','16.3%'],['2611.41005','77.19%']]){
    await page.goto(file(lang)+'?section=library&paper='+id);
    const winner=loc('paper').locator('.ra-measure.best b');
    await winner.waitFor();
    assert.equal(await winner.textContent(),best,id);
    assert.ok(await winner.evaluate(el=>el.scrollWidth<=el.clientWidth+1),id);
  }
  assert.deepEqual(errors,[]);
  console.log(lang,'offline views, filters, history, language, charts and',visited.size,'notes OK');
  await page.close();
}

// Render three real phone-sized browsing contexts together for visual comparison.
async function mobileOverview(browser,lang) {
  const page=await browser.newPage({offline:true,viewport:{width:1234,height:884},colorScheme:'light'});
  const fixture=resolve(output,lang+'-mobile-check.html');
  const views=['map','library','journal'];
  const frames=views.map(section=>'<iframe title="'+section+'" width="390" height="844" src="'+
    file(lang)+'?section='+section+'"></iframe>');
  fs.writeFileSync(fixture,'<!doctype html><meta charset="utf-8"><style>body{display:flex;gap:14px;margin:0;padding:20px 18px;background:#eef1f6}iframe{border:0;border-radius:13px}</style>'+frames.join(''));
  try {
    await page.goto(pathToFileURL(fixture).href);
    for(const key of views) {
      const frame=page.frameLocator('iframe[title="'+key+'"]');
      await frame.locator('#rn-'+key).waitFor({state:'visible',timeout:4500});
      if(key==='map')await frame.locator('#rn-plot svg').waitFor({timeout:4500});
    }
    await page.screenshot({path:resolve(output,lang+'-mobile.png')});
  } finally {
    fs.unlinkSync(fixture);
    await page.close();
  }
}

(async()=>{
  console.log('Screenshots in',output);
  const browser=await chromium.launch({headless:true, executablePath:process.env.CHROMIUM_PATH,
    args:['--disable-gpu','--disable-extensions','--disable-background-networking']});
  try {
    for(const lang of ['en','zh']){
      await check(browser, lang);
      await mobileOverview(browser,lang);
    }
  }
  finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
