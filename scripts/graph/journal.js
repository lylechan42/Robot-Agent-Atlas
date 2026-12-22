function makeJournal({root, $, tr, zh, create, notes, open, ids, entry, normalize}) {
  const cover=$('cover'), article=$('article'), search=$('note-query'), results=$('note-results');
  const toc=$('toc'), entries=new Map(notes.map(note=>[note.key,note]));
  let active;
  function select(key){
    active=entries.get(key);
    search.value='';
    results.hidden=true;
  }
  function store(params){if(active)params.set('note',active.key)}
  function link(note, cls) {
    const a=create('a',cls);
    a.href='#journal/'+note.key;
    a.dataset.note=note.key;
    return a;
  }
  function meta(note){
    const line=create('div','article-meta');
    const time=create('time','',atlasDate(note.date,zh));
    time.dateTime=note.date;
    line.append(create('span','ra-tag',note.section),time);
    return line;
  }

  function editions(){
    const [first,...rest]=notes;
    $('note-count').textContent=notes.length;
    if(!first){
      cover.replaceChildren(create('p','empty',tr('本批没有专题。','No notes in this edition.')));
      return;
    }
    const home=create('a','side-row');
    home.href='#journal';
    home.dataset.go='journal';
    home.append(icon('journal'),tr('全部专题','All field notes'));
    toc.append(home);
    let date;
    for(const note of notes){
      if(date!==note.date){
        date=note.date;
        toc.append(create('time','note-day',atlasDate(date,zh)));
      }
      const row=link(note,'side-row');
      row.title=note.heading;
      row.append(create('span','',note.section),icon('next',14));
      toc.append(row);
    }
    const story=cover.querySelector('.ra-story');
    const cta=link(first,'ra-cta primary');
    cta.append(tr('阅读专题','Read the note'),icon('arrow'));
    const title=create('h2');
    const pause=zh?first.heading.indexOf('，'):-1;
    if(pause>=0) {
      title.append(create('span','',first.heading.slice(0,pause+1)),create('span','',first.heading.slice(pause+1)));
    } else title.textContent=first.heading;
    story.append(meta(first),title);
    if(first.intro)story.append(create('p','',first.intro));
    story.append(cta);
    rest.forEach((note,i)=>{
      const featured=i<2, a=link(note,featured?'ra-promo':'archive-item');
      const label=create('span');
      label.append(create('small','',note.section),create('b','',note.heading));
      a.dataset.article=note.key;
      if(featured){
        a.append($('stamp-'+i).content.cloneNode(true),label);
        cover.querySelector('.ra-below').append(a);
      }else{
        a.append(create('time','',atlasDate(note.date,zh)),label,icon('arrow',18));
        $('archive').append(a);
      }
    });
    cover.querySelector('.archive').hidden=rest.length<=2;
  }

  function suggest(){
    const needle=normalize(search.value);
    results.hidden=!needle;
    results.replaceChildren();
    if(!needle)return;
    for (const note of notes) {
      const text=[note.section, note.title, note.heading, note.date, note.node, note.intro].join(' ');
      if(!normalize(text).includes(needle))continue;
      const a=link(note,'');
      a.append(create('span','',note.heading),icon('next'));
      results.append(a);
    }
    if(!results.childElementCount)results.append(create('span','empty',tr('请换个标题或项目名试试。','Try a different title or project name.')));
  }
  search.addEventListener('input',suggest);
  search.addEventListener('focus',suggest);
  search.addEventListener('keydown',e=>{
    if (e.key==='Enter'&&!e.isComposing&&!results.hidden)results.querySelector('a')?.click();
  });
  function closeOutside(e){
    if (!e.target.closest('[data-search="journal"]')) results.hidden=true;
  }
  document.addEventListener('pointerdown',closeOutside);
  root.addEventListener('focusin',closeOutside);

  function render(){
    cover.hidden=!!active;
    article.hidden=!active;
    for(const a of toc.querySelectorAll('a')){
      if(a.dataset.note===active?.key)a.setAttribute('aria-current','page');
      else a.removeAttribute('aria-current');
    }
    if(!active)return;
    const note=active, i=ids.get(note.node);
    const back=create('a','ra-back');
    back.href='#journal';
    back.dataset.go='journal';
    back.append(icon('back'),tr('全部研究手记','All field notes'));
    const title=create('h2','',note.title);
    article.replaceChildren(back,meta(note),title);
    if(i!=null){
      const actions=create('div','article-links');
      if(entry(i))actions.append(button(tr('研读论文','Read review'),()=>open('library',note.node),'text-link','library'));
      actions.append(button(tr('在图谱中查看','Show on map'),()=>open('map',note.node),'text-link','map'));
      article.append(actions);
    }
    const body=create('div','article-body');
    body.append(document.getElementById('note-'+note.key).content.cloneNode(true));
    article.append(body);
    const next=notes[(notes.indexOf(note)+1)%notes.length];
    if(next!==note) {
      const a=link(next,'next-article');
      a.append(create('small','',tr('下一篇','Next note')),next.heading,icon('arrow',19));
      article.append(a);
    }
  }
  editions();
  return {select, store, render};
}
