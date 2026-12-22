// Render the repository cover from the current map legend and journal artwork.
const {chromium}=require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const {resolve}=require('node:path');
const {pathToFileURL}=require('node:url');

(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,headless:true});
  try {
    const page=await browser.newPage({offline:true,viewport:{width:1280,height:640},colorScheme:'light'});
    await page.goto(pathToFileURL(resolve('research-graph.html')).href);
    await page.locator('#rn-plot svg').waitFor();
    await page.addStyleTag({content:`
      #poster{position:fixed;inset:0;z-index:100;background:linear-gradient(105deg,#fff 28%,#f2f5fb 93%);padding:68px 76px;overflow:hidden}
      #poster .mesh{position:absolute;inset:0;background:var(--graph-grid);background-size:22px 22px;mask-image:linear-gradient(90deg,transparent 35%,#000 70%)}
      #poster .ra-machine{position:absolute;top:91px;right:18px;width:652px;max-width:none}
      #poster .wordmark svg{width:54px;height:54px}
      #poster .wordmark{display:flex;align-items:center;gap:20px;letter-spacing:2.4px;font:600 17px var(--mono);text-transform:uppercase}
      #poster .wordmark span{color:var(--sub);opacity:.6}
      #poster h1{font-size:94px;letter-spacing:-4.5px;word-spacing:4px;line-height:1;margin:55px 0 29px;font-weight:740}
      #poster p{font-size:31px;line-height:1.3;letter-spacing:-.65px;color:var(--sub)}
      #poster .figures{position:absolute;bottom:68px;display:flex;align-items:center;gap:13px;font-size:21px;letter-spacing:-.3px;color:var(--sub)}
      #poster .figures b{color:var(--fg);font-weight:680}
      #poster .group{display:flex;gap:6px;margin-right:10px}
      #poster i{height:13px;width:13px;border-radius:100%}
    `});
    await page.evaluate(()=>{
      const [items]=JSON.parse(document.querySelector('#rn-dataset').textContent);
      const papers=items.filter(p=>p.type==='paper').length;
      const citations=items.reduce((n,p)=>n+p.o.length,0).toLocaleString('en-US');
      const card=document.createElement('div');
      card.id='poster';
      card.className='ra-journal';
      card.innerHTML=`<div class="mesh"></div>
        <div class="wordmark">Map <span>/</span> Library <span>/</span> Journal</div>
        <h1>Robot Agent<br>Atlas</h1>
        <p>Explore research on robot agents,<br>self-evolution and simulation.</p>
        <div class="figures"><div class="group"></div><div><b>${papers}</b> papers</div>·<div><b>${citations}</b> citations</div></div>`;
      card.querySelector('.wordmark').prepend(document.querySelector('a.wordmark svg').cloneNode(true));
      for(const dot of document.querySelectorAll('#rn-legend .rn-key')) {
        card.querySelector('.group').append(dot.cloneNode(false));
      }
      card.append(document.querySelector('.ra-machine'));
      document.querySelector('#ra-network-18').append(card);
    });
    await page.screenshot({path:resolve('docs/social.png')});
  } finally { await browser.close() }
})().catch(e=>{ console.error(e);process.exitCode=1 });
