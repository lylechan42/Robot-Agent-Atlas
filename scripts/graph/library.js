function makeLibrary(api) {
  const {root, $, tr, zh, create, ext, rated, entry, papers, ids, groupOf, shortNames,
    byTitle, date, normalize, corpus, connections, reviewHistory, priorityComparison, open, sync, notes} = api;
  const panel = $('library'), pageSize = 8;
  const query = $('lib-query'), content = $('paper');
  const lead = ['2612.12589','deploybench','rua-arena','2611.39431','2612.29497','2612.35259',
    '2612.33436','2612.33800'].map(id=>ids.get(id)).filter(i=>i!=null && entry(i));
  const order = [...new Set([...lead,...rated.slice().sort((a,b)=>date(b).localeCompare(date(a))||byTitle(a,b))])];
  const priorities = ['SA','all','S','A','B','C'];
  const views = ['overview','evidence','related'];
  let selected = order[0], grade = 'all', tab = 'overview', page = 0;
  const noteFor = i=>notes.find(n=>n.node===papers[i].id);
  const community = i=>shortNames[groupOf(i)] || tr('其他资料','Other sources');
  const selectPaper = i=>open(entry(i)?'library':'map',papers[i].id);
  function matches() {
    const q=normalize(query.value);
    const results=order.filter(i=>api.inBand(i,grade) && (!q || corpus[i].includes(q)));
    if(q) {
      const rank=i=>normalize(papers[i].id)===q || normalize(papers[i].name)===q ? 0 :
        normalize(papers[i].name).startsWith(q) ? 1 : 2;
      results.sort((a,b)=>rank(a)-rank(b));
    }
    return results;
  }
  function select(i) {
    if (!entry(i)) return;
    if (!matches().includes(i)) {query.value=''; grade='all'}
    selected=i;
    page=Math.floor(matches().indexOf(i)/pageSize);
    tab='overview';
    panel.classList.remove('browsing');
  }
  function restore(p) {
    grade=priorities.includes(p.get('lib-grade')) ? p.get('lib-grade') : 'all';
    query.value=p.get('lib-q')||'';
    const found=matches(), target=ids.get(p.get('paper'));
    selected=found.includes(target)?target:found[0];
    const last=Math.max(0, Math.ceil(found.length/pageSize)-1);
    page=Math.max(0,Math.min(last,Number.parseInt(p.get('lib-page'),10)||0));
    tab=views.includes(p.get('read'))?p.get('read'):'overview';
    panel.classList.toggle('browsing',p.get('index')==='1'||selected==null);
  }
  function store(p) {
    if (selected!=null && (root.dataset.section==='library'||selected!==order[0])) p.set('paper',papers[selected].id);
    if (grade!=='all') p.set('lib-grade',grade);
    if (query.value) p.set('lib-q',query.value);
    if (page) p.set('lib-page',page);
    if (tab!=='overview') p.set('read',tab);
    if (panel.classList.contains('browsing')) p.set('index','1');
  }
  function filter() {
    page=0;
    selected=matches()[0];
    tab='overview';
    panel.classList.toggle('browsing',selected==null||matchMedia('(max-width: 790px)').matches);
    render();
    sync();
  }
  for (const keys of [priorities.slice(0,2),priorities.slice(2)]) {
    const set=create('div','rn-tier-set');
    for(const key of keys) {
      const label=key==='all'?tr('全部','All papers'):key==='SA'?'S + A':key;
      const b=button(label,()=>{grade=key;filter()});
      b.dataset.grade=key;
      b.append(create('small','',order.filter(i=>api.inBand(i,key)).length));
      set.append(b);
    }
    $('lib-grade').append(set);
  }
  query.addEventListener('input', filter);
  query.addEventListener('keydown',e=>{
    if (e.key==='Enter' && !e.isComposing && matches().length) selectPaper(matches()[0]);
  });
  function focus() {
    panel.classList.toggle('browsing',matchMedia('(max-width: 790px)').matches);
    query.focus();
    sync();
  }
  function index() {
    const found=matches(), start=page*pageSize;
    $('lib-count').textContent=found.length;
    $('lib-grade').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.grade===grade));
    const list=$('lib-list');
    list.replaceChildren();
    if (!found.length) list.append(create('div','empty',tr('没有匹配论文','No matching papers')));
    for (const i of found.slice(start,start+pageSize)) {
      const x=entry(i), row=button('',()=>selectPaper(i),'side-row');
      row.dataset.id=papers[i].id;
      row.setAttribute('aria-pressed',i===selected);
      row.title=papers[i].t;
      const desc=create('span','ra-rowname');
      desc.append(create('b','',papers[i].name),create('small','',community(i)+' · '+x.depth));
      row.append(create('span','ra-badge',x.priority),desc);
      if(i===selected) row.append(icon('next',15));
      list.append(row);
    }
    const pager=$('lib-pager');
    pager.replaceChildren(create('span','',found.length? (start+1)+'–'+Math.min(found.length,start+pageSize)+' / '+found.length:''));
    for (const step of [-1,1]) {
      const b=button('',()=>{
        page+=step;
        index();
        sync();
      },'',step<0?'prev':'next');
      b.setAttribute('aria-label',step<0?tr('上一页','Previous page'):tr('下一页','Next page'));
      b.disabled=step<0?page===0:start+pageSize>=found.length;
      pager.append(b);
    }
  }
  function chart(data) {
    const fig=create('figure','ra-summaryplot');
    const label=create('figcaption','',data.title);
    label.append(create('span','',data.caption));
    fig.append(label);
    const best=data.lowerIsBetter?Math.min(...data.values):Math.max(...data.values);
    data.values.forEach((v,i)=>{
      const bar=create('i'), fill=create('i'), row=create('div','ra-measure');
      const val=data.unit==='mm'?v+' mm':data.unit==='percent'?v+'%':v+'/'+data.scale;
      fill.style.width=(100*v/data.scale)+'%';
      bar.append(fill);
      if(v===best) row.classList.add('best');
      row.append(create('span','',data.labels[i]),bar,create('b','',val));
      fig.append(row);
    });
    return fig;
  }
  function relations(i) {
    const peer=ids.get(entry(i).peer), buckets=connections(i);
    const labels=tr(['对照论文','引用文献','引用它的论文','共同参考文献','相似研究','项目和资料'],
      ['Read alongside','References','Cited by','Shared references','Similar papers','Projects and resources']);
    const list=new Map();
    for(const k of [0,1,2,5,4,3]) {
      for (const n of (k===0?[peer]:buckets[k-1])) {
        if(n!=null && n!==i && !list.has(n))list.set(n,labels[k]);
      }
    }
    return list;
  }
  function showConnections(list, body) {
    let count=0, parent=body;
    for(const [i,relation] of list){
      if(count++===6){
        parent=create('details');
        parent.append(create('summary','',tr('更多关联','More connections')+' · '+(list.size-6)));
        body.append(parent);
      }
      const b=button('',()=>selectPaper(i),'ra-rel'), x=entry(i), label=create('span');
      label.append(papers[i].name,create('small','',relation+' · '+community(i)));
      b.append(create('span','ra-tag',x?x.priority+' · '+x.depth:api.types[papers[i].type]),label,icon('next',15));
      parent.append(b);
    }
  }
  function read() {
    const i=selected;
    content.replaceChildren();
    if(i==null){
      content.append(create('div','empty',tr('修改关键词或阅读等级，重新查找论文。','Try a different search or reading priority.')));
      return;
    }
    const x=entry(i), p=papers[i], note=noteFor(i), related=relations(i);
    const back=button(tr('论文列表','All papers'),focus,'ra-showlist');
    back.prepend(icon('back',16));
    const header=create('header');
    const tag=create('span','ra-tag',x.priority+' · '+x.depth);
    tag.title=api.gradeNames[x.priority]+' · '+api.depths[x.depth];
    header.append(tag,create('span','',community(i)),create('time','',atlasDate(date(i),zh)));
    const nav=create('div','ra-tabbar');
    nav.setAttribute('role','group');
    nav.setAttribute('aria-label',tr('论文内容','Paper sections'));
    const labels=tr(['概览','证据','关联'],['Overview','Evidence','Related']);
    views.forEach((mode,k)=>{
      const b=button(labels[k]+(k===2?' · '+related.size:''),()=>{
        tab=mode;read();sync();
        content.querySelector('[data-tab="'+tab+'"]').focus({preventScroll:true});
      });
      b.dataset.tab=mode;
      b.setAttribute('aria-pressed',mode===tab);
      nav.append(b);
    });
    const body=create('div','ra-prose');
    const fact=(label,text)=>body.append(create('h3','',label),create('p','',text));
    if(tab==='overview'){
      const data=note?.comparison;
      body.append(create('p','', data?.lead||x.delta));
      if(data)body.append(chart(data));
      else fact(tr('主要结果','Key finding'),x.finding);
      if(note)body.append(button(tr('阅读专题','Read the field note'),()=>open('journal',note.key),'text-link','arrow'));
      if(x.competition)body.append(priorityComparison(x,selectPaper));
      if(x.history?.length) body.append(reviewHistory(x.history,i,selectPaper));
    }else if(tab==='evidence'){
      fact(tr('阅读理由','Why read'),x.delta);
      fact(tr('原文证据','Evidence'),x.finding);
      fact(tr('适用边界','Limits'),x.limit);
      if(x.significance)fact(tr('历史贡献','Historical contribution'),x.significance);
      fact(tr('下一步核实','What to check next'),x.next);
      const ref=ext(x.source,x.locator+' ↗');
      ref.className='ra-ref';
      body.append(ref);
      if(x.codeUrl)body.append(ext(x.codeUrl,tr('相关实现 ↗','Implementation ↗')));
      if(x.history?.length)body.append(reviewHistory(x.history,i,selectPaper));
    }else showConnections(related,body);
    const footer=create('footer');
    const onMap=button(tr('在图谱中查看','Show on map'),()=>open('map',p.id),'text-link');
    onMap.prepend(icon('map',16));
    footer.append(onMap,ext(x.source,tr('阅读原文 ↗','Read original ↗')));
    content.append(back,header,create('h2','',p.t),nav,body,footer);
  }
  function render() {index();read()}
  return {select, restore, store, render, focus};
}
