'use strict';

function icon(name, size = 17) {
  const paths = {
    map: 'M8 6a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0ZM22 9a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0ZM13 19a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0ZM8 6l9 3M6 8l4 9m2 0 6-6',
    library: 'M4 4v16M8 4v16M12 5v15m3-15 5 15',
    journal: 'M3 5q5-2 9 1 4-3 9-1v14q-5-2-9 1-4-3-9-1ZM12 6v14',
    search: 'M20 20l-5.4-5.4M16.5 10a6.5 6.5 0 1 1-13 0 6.5 6.5 0 1 1 13 0Z',
    globe: 'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M3 12h18M12 3C6.5 8 6.5 16 12 21 17.5 16 17.5 8 12 3Z',
    prev: 'm15 5-7 7 7 7', next: 'm9 5 7 7-7 7', back: 'M20 12H4m7-7-7 7 7 7',
    arrow: 'M4 12h16m-7-7 7 7-7 7', up: 'M6 18 18 6m-11 0h11v11', down: 'M12 4v16m-6-6 6 6 6-6',
    plus: 'M4 12h16M12 4v16', minus: 'M4 12h16', close: 'M6 6l12 12M18 6 6 18',
    filter: 'M3 6h4m4 0h10M3 18h10m4 0h4M9 4a2 2 0 1 1 0 4 2 2 0 0 1 0-4ZM15 16a2 2 0 1 1 0 4 2 2 0 0 1 0-4Z',
    layout: 'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
  };
  const svg = document.createElementNS('http://www.w3.org/2000/svg','svg');
  for (const [key, value] of Object.entries({width:size, height:size, viewBox:'0 0 24 24',
      fill:'none', stroke:'currentColor', 'aria-hidden':'true', 'stroke-width':1.75,
      'stroke-linecap':'round', 'stroke-linejoin':'round'})) svg.setAttribute(key, value);
  const path = document.createElementNS(svg.namespaceURI,'path');
  path.setAttribute('d', paths[name]);
  svg.append(path);
  return svg;
}

function button(text, action, cls = '', symbol = '') {
  const el = document.createElement('button');
  el.type = 'button';
  el.className = cls;
  el.textContent = text;
  if (symbol) el.append(icon(symbol, 16));
  el.addEventListener('click', action);
  return el;
}

function atlasDate(value, zh) {
  const iso = value.replaceAll('.', '-');
  if (!/^\d{4}-\d\d-\d\d$/.test(iso)) return value;
  return new Date(iso + 'T00:00:00').toLocaleDateString(zh ? 'zh-CN' : 'en-GB',
    {year:'numeric', month:'short', day:'numeric'});
}

// The three views share the same graph and reviews. Only navigation state goes in a URL.
function startAtlas(api) {
  const {root, $, tr, papers, ids, entry, mapState, readMap, current, choose} = api;
  const sections = ['map','library','journal'];
  const other = $('lang'), languagePage = other.getAttribute('href');
  const notes = JSON.parse($('journal-data').textContent);
  root.querySelectorAll('[data-icon]').forEach(el=>el.append(icon(el.dataset.icon)));
  let section = 'map', timer;
  const book = makeLibrary({...api, open, sync, notes});
  const journal = makeJournal({...api, open, notes});

  function params() {
    const url = new URL(location.href);
    if (url.hash.startsWith('#?')) return new URLSearchParams(url.hash.slice(2));
    const p = url.searchParams;
    const [to, ...path] = url.hash.slice(1).split('/');
    if (sections.includes(to)) p.set('section',to);
    if (to==='journal' && path.length) p.set('note',path.join('/'));
    return p;
  }

  function address(page, to = section) {
    const url = new URL(page, location.href);
    const p = mapState();
    if (to!=='map') p.set('section', to);
    book.store(p);
    journal.store(p);
    url.hash = '';
    url.search = p.toString();
    return url;
  }

  function languageLinks() {
    const href = address(languagePage).href;
    other.href = href;
    $('article').querySelectorAll('[data-switch-language]').forEach(a=>a.href=href);
  }

  function remember(method) {
    const url = address(location.href);
    if (url.href === location.href) return;
    try {
      history[method](null, '', url.href);
    } catch (err) {
      // Some file URL implementations permit fragment changes only.
      if (err.name !== 'SecurityError') throw err;
      history[method](null,'','#'+url.search);
    }
  }
  function sync() {
    languageLinks();
    clearTimeout(timer);
    timer = setTimeout(()=>remember('replaceState'), 180);
  }
  function show(to) {
    section = to;
    root.dataset.section = to;
    for (const key of sections) $(key).hidden = key!==to;
    root.querySelectorAll('.atlas-tabs a').forEach(a=>{
      if (a.dataset.go === to) a.setAttribute('aria-current','page');
      else a.removeAttribute('aria-current');
    });
    root.querySelectorAll('[data-search]').forEach(el=>el.hidden=el.dataset.search!==to);
    $('note-results').hidden = true;
    $('matches').hidden = true;
    api.filters(false);
    if (to==='map') api.paint();
    if (to==='library') book.render();
    if (to==='journal') journal.render();
    languageLinks();
  }
  function open(to, key) {
    if (!sections.includes(to)) return;
    clearTimeout(timer);
    remember('replaceState');
    if (to === 'map' && ids.has(key)) choose(ids.get(key));
    if (to === 'library') {
      const n = current();
      if (key && ids.has(key)) book.select(ids.get(key));
      else if (section==='map' && n>=0 && entry(n)) book.select(n);
    }
    if (to === 'journal') journal.select(key);
    show(to);
    remember('pushState');
    window.scrollTo(0,0);
  }
  function restore() {
    clearTimeout(timer);
    const p = params();
    readMap(p);
    book.restore(p);
    journal.select(p.get('note'));
    const to=p.get('section');
    show(sections.includes(to) ? to : 'map');
  }
  root.addEventListener('click', e=>{
    const a=e.target.closest('a[data-go],a[data-note]');
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    if (a.hasAttribute('data-note')) open('journal',a.dataset.note);
    else open(a.dataset.go);
  });
  other.addEventListener('click',languageLinks);
  window.addEventListener('popstate',restore);
  document.addEventListener('keydown',e=>{
    if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey || e.isComposing) return;
    if (e.key==='/' && !e.target.matches('input,textarea,select')) {
      e.preventDefault();
      if (section==='map') $('query').focus();
      else if(section==='journal') $('note-query').focus();
      else book.focus();
    }
    if (e.key==='Escape') {
      $('matches').hidden=true;
      $('note-results').hidden=true;
      api.filters(false);
    }
  });
  restore();
  return {open, sync};
}
