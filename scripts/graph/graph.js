(()=>{
'use strict';
const root=document.getElementById('ra-network-18');
const $=id=>root.querySelector('#rn-'+id);
let app, originalLayout=false;
const [papers,overview]=JSON.parse($('dataset').textContent);
const anchors=JSON.parse($('citations').textContent);
const zh=root.lang.startsWith('zh');
const tr=(c,e)=>zh?c:e;
const types=tr({paper:'论文',code:'代码',blog:'博客与项目',data:'数据集',benchmark:'基准与榜单',collection:'目录',course:'课程',demo:'演示与帖子'},{paper:'Paper',code:'Code',blog:'Blog or project',data:'Dataset',benchmark:'Benchmark',collection:'Directory',course:'Course',demo:'Demo or post'});
const groups=tr({core:'早期选集',brief:'本轮重点 + ARC',digest:'精读选集',infra:'重点 · Sim Infra',sdg:'重点 · SDG',eval:'重点 · Evaluation','other-paper':'非 arXiv 论文',evening:'晚间调研',screen:'目录差集',checked:'本轮仓库',hf:'数据清单',skydive:'Skydive 增补',commits:'晚间仓库',pinned:'前期代码',social:'前期帖子',base:'首批论文',catalog:'跨来源目录',candidate:'补充线索',all:'全部来源'},
{core:'Early selections',brief:'Latest + ARC',digest:'Close reads',infra:'Picks · Sim Infra',sdg:'Picks · SDG',eval:'Picks · Evaluation','other-paper':'Papers beyond arXiv',evening:'Evening review',screen:'Directory additions',checked:'New repo checks',hf:'Dataset checks',skydive:'Skydive updates',commits:'Evening repos',pinned:'Earlier code',social:'Earlier posts',base:'First paper set',catalog:'Cross-source index',candidate:'Further leads',all:'All collections'});
const reports=JSON.parse($('reports').textContent);
const ids=new Map(papers.map((p,i)=>[p.id,i]));
const arxiv=p=>/^\d{4}\.\d{5}$/.test(p.id);
const date=i=>N[i].time;
const dark=(c,a)=>'color-mix(in srgb,'+c+' '+a+'%,var(--foreground))';
const tint=(c,a)=>'color-mix(in srgb,'+c+' '+a+'%,var(--background))';
const locale=new Intl.Collator(zh?'zh-CN':'en',{numeric:true,sensitivity:'base'});
const byTitle=(a,b)=>locale.compare(papers[a].name,papers[b].name);
const cites=papers.map(()=>[]);let linkCount=0;
papers.forEach((p,n)=>p.o.forEach(j=>{cites[j].push(n);linkCount++}));
function create(tag,cls,txt){const o=document.createElement(tag);if(cls)o.className=cls;if(txt!=null)o.textContent=txt;return o}
function ext(url,t){const a=create('a','',t);a.href=url;a.target='_blank';a.rel='noopener noreferrer';return a}
function el(parent,tag,attr={},txt){const v=document.createElementNS('http://www.w3.org/2000/svg',tag);Object.entries(attr).forEach(([k,val])=>v.setAttribute(k,val));if(txt!=null)v.textContent=txt;parent.append(v);return v}
const F=$('origin'),holder=$('plot'),back=$('back'),scope=$('scope'),kind=$('type'),q=$('query');
const normalize=s=>s.normalize('NFKC').toLowerCase().replace(/[\s._·‐‑–—\-/]/g,'');
const range=papers.map((p,n)=>n);
const {names,nodes:N}=JSON.parse($('analysis').textContent);
const view=$('view'),spot=$('spot'),tabs=$('tabs'),legend=$('legend');
const groupNames=names.map(k=>k[zh?0:1]);
// Short labels for compact navigation. The full names remain in the table and details.
const briefNames=new Map([
 ['Agent harnesses & generalization',tr('智能体框架','Agent frameworks')],
 ['Long-horizon control & task evaluation',tr('长程任务','Long-horizon tasks')],
 ['Skill development & simulation',tr('技能开发','Skill development')],
 ['Skill development & experience reuse',tr('技能与经验复用','Skills & experience')],
 ['RUA orchestration & post-training',tr('任务编排','Orchestration')],
 ['Experience reuse & self-evolution',tr('自演化','Self-evolution')],
 ['World reconstruction & sim-to-real transfer',tr('仿真迁移','Sim-to-real')],
 ['Demonstration quality & learnability',tr('示范与可学习性','Demo quality')],
 ['Navigation & spatial reasoning',tr('导航','Navigation')],
 ['Whole-body control & humanoid manipulation',tr('全身控制','Whole-body control')],
 ['Leaderboard audits & runtime records',tr('榜单与运行记录','Leaderboard audits')],
 ['Inference deployment & execution monitoring',tr('推理与部署','Runtime systems')]
]);
const shortNames=names.map((n,i)=>briefNames.get(n[1])||groupNames[i]);
const unassigned=tr('未标注','Unassigned'),other=tr('其他资料','Other sources');
const swatches=['#3679c8','#008378','#8659bf','#ce4a77','#de7027','#1895ab','#aa841d','#596f96','#923e73'];
const palette=groupNames.map((_,i)=>swatches[i]||'hsl('+Math.round(i*137.508%360)+' 57% 42%)');
const muted='#adb8c0';
const groupOf=i=>N[i].group<0?groupNames.length:N[i].group;
const roleKeys=['RUA','RDA'],simKeys=['Sim Infra','SDG','Evaluation'];
const multi=(tags,keys)=>tags.length?keys.map((t,k)=>tags.includes(t)?k:-1).filter(k=>k>=0):[keys.length];
const years=tr(['2025','2026 上半年','7–9 月','10 月','11 月','12 月','月份未知'],['2025','Jan–Jun 2026','Jul–Sep','Oct','Nov','Dec','Unknown month']);
// Preserve date-0 to date-6 in existing links, including the unknown-month filter.
const laterYears=[...new Set(N.map(n=>n.time.slice(0,4)).filter(y=>/^\d{4}$/.test(y)&&y>'2026'))].sort();
years.push(...laterYears);
function period(s){
 if(!s)return 6;
 if(s<'2025')return 6;
 if(s<'2026')return 0;
 if(!/^\d{4}[.]\d\d/.test(s))return 6;
 if(s.slice(0,4)>'2026')return years.indexOf(s.slice(0,4));
 return s<'2026.07'?1:s<'2026.10'?2:Number(s.slice(5,7))-7;
}
const modes={
 cluster:[tr('自然聚类','Clusters'),[...groupNames,other],[...palette,muted],i=>[groupOf(i)],
 tr('颜色表示论文社区。外圈标记 S 级，右侧是当前范围内的数量。','Colors show communities. Rings mark S papers. Counts reflect the current scope.')],
 role:[tr('Agent 角色','Agent role'),[tr('RUA · 执行','RUA · Execute'),tr('RDA · 开发','RDA · Develop'),unassigned],['#236bc3','#d36a17',muted],i=>multi(N[i].roles,roleKeys),
 tr('RUA 执行当前任务，RDA 开发可复用的技能。双色节点同时涉及两者。','RUA performs a task. RDA develops a reusable skill. Split markers cover both roles.')],
 sim:[tr('仿真价值','Simulation value'),[...simKeys,unassigned],['#1577ba','#018160','#c24a52',muted],i=>multi(N[i].sim,simKeys),
 tr('仿真基础设施、合成数据和评测可同时出现。多色节点计入各自标签。','Infrastructure, synthetic data and evaluation can overlap. Each color counts toward its own total.')],
 evolution:[tr('自演化','Self-evolution'),[tr('跨轮改进','Cross-run improvement'),unassigned],['#813bab',muted],i=>[N[i].e?0:1],
 tr('跨轮保留经验或迭代技能、开发方法。标签描述研究对象，未必取得提升。','The work retains experience or revises skills or development methods across runs. A tag does not imply a measured gain.')],
 date:[tr('发布时间','Publication date'),years,['#585aad','#427dc0','#21969a','#76a138','#d89018','#c94025',muted,...laterYears.map((_,i)=>palette[i%palette.length])],i=>[period(N[i].time.slice(0,7))],
 tr('论文取首发月，其他资料取记录或更新月。7–12 月均指 2026 年。','First release for papers, recorded or updated month for other sources. July–December refers to 2026.')],
 source:[tr('来源类型','Source type'),Object.values(types),['#5a75a1','#ce5512','#8a41ad','#098255','#c73164','#7a6814','#08697a','#0098ba'],i=>[Object.keys(types).indexOf(papers[i].type)],
 tr('圆点是论文，方块是其他资料。选择图例可单独查看一种来源。','Circles are papers. Squares are other materials. Select a legend entry to isolate a source type.')]
};
const colors=i=>modes[view.value][3](i).map(k=>modes[view.value][2][k]);
const ink=i=>colors(i)[0];
function swatch(g,label){
 const span=create('span','rn-category'),dot=create('span','rn-key');dot.style.background=palette[g]||muted;
 span.append(dot,document.createTextNode(label));return span;
}
const tabsByMode={};
for(const [key,[title]] of Object.entries(modes)){
 view.add(new Option(title,key));
 const b=create('button','',title);b.type='button';b.dataset.view=key;
 b.onclick=()=>{view.value=key;view.dispatchEvent(new Event('change'))};tabs.append(b);tabsByMode[key]=b;

}
// Combine one legend entry per view. Other views retain their selections.
function selections(){
 const map=new Map();
 for(const token of spot.value.split(',')){
  const found=/^([a-z]+)-(\d+)$/.exec(token);
  if(!found)continue;
  const [,key,k]=found;
  if(Object.hasOwn(modes,key)&&Number(k)<modes[key][1].length)map.set(key,Number(k));
 }
 return map;
}
function setTag(key,index){
 const current=selections();
 if(current.get(key)===index)current.delete(key);else current.set(key,index);
 spot.value=[...current].map(([k,v])=>k+'-'+v).join(',');
 resetZoom();draw();
}
let activeTags=new Map();
function spotMatch(i,skip){
 for(const [key,k] of activeTags)if(key!==skip&&!modes[key][3](i).includes(k))return false;
 return true;
}
function updateLegend(){
 const key=view.value,[,labels,colors,values,hint]=modes[key];
 $('legend-title').textContent=key==='cluster'?tr('研究社区','Communities'):modes[key][0];
 Object.entries(tabsByMode).forEach(([k,b])=>b.setAttribute('aria-pressed',String(k===key)));
 $('hint').textContent=hint+((scope.value!=='all' && Object.hasOwn(updateGroups,scope.value))&&cur<0?tr(' 短虚线为编者对照，不计入引用。',' Short dashes mark editorial comparisons, excluded from citation counts.'):'');legend.replaceChildren();
 const pool=cur<0?visible:[cur,...new Set(connections(cur).flat())];
 const counts=labels.map(()=>0);
 for(const i of pool)if(cur>=0||spotMatch(i,key))for(const k of values(i))counts[k]++;
 labels.forEach((label,k)=>{
  if(!counts[k]&&key==='cluster'&&k===groupNames.length)return;
  const b=create('button','rn-keybtn'),dot=create('i','rn-key');
  b.type='button';dot.style.background=colors[k];b.disabled=cur>=0||!counts[k];
  b.setAttribute('aria-pressed',String(cur<0&&activeTags.get(key)===k));
  b.title=label;
  b.append(dot,create('span','',key==='cluster'?shortNames[k]||label:label),create('small','',counts[k]));
  b.onclick=()=>setTag(key,k);legend.append(b);
 });
 const chips=$('active');chips.replaceChildren();
 if(cur<0)for(const [k,v] of activeTags){
  const m=modes[k],txt=m[1][v];
  const button=create('button','rn-chip',(txt===unassigned?m[0]+' · ':'')+txt+'  ×');
  button.type='button';button.onclick=()=>setTag(k,v);chips.append(button);
 }
 $('clear').hidden=cur>=0||activeTags.size<2;
 $('caption').textContent=cur<0?(activeTags.size?lookup.length+' / ':'')+visible.length+
  (grade.value==='all'?tr(' 个节点',' entries'):tr(' 篇论文',' papers')):
  tr('关联节点 · ','Connections · ')+(pool.length-1);
}
view.onchange=()=>{updateLegend();paint();app?.sync()};
spot.oninput=()=>draw();
$('clear').onclick=()=>{spot.value='';resetZoom();draw()};
const reviews=JSON.parse($('reviews').textContent);
const entry=i=>reviews[papers[i].id];
const tag=i=>entry(i)?.priority||'';
const rated=range.filter(i=>entry(i));
const gradeNames=tr({S:'改变研究路线',A:'同题代表作',B:'专项参考',C:'归档'},
 {S:'Research direction',A:'Representative study',B:'Reference',C:'Archive'});
const depths=tr({L0:'仅检索',L1:'摘要或项目说明',L2:'原文与实验条件',L3:'实现或数据核查',L4:'独立验证'},
 {L0:'Discovered',L1:'Abstract or overview',L2:'Paper and protocol',L3:'Code or data checked',L4:'Independently tested'});
const seriesLabel=i=>entry(i)?.kind==='Project report'?tr('作者技术长文','Author project report'):types[papers[i].type];
const bands={SA:tr('S + A 精选','S + A'),all:tr('全库','Full library'),S:'S',A:'A',B:'B',C:'C'};
const inBand=(i,key)=>key==='all'||(key==='SA'?['S','A'].includes(tag(i)):tag(i)===key);
const rankOrder=i=>({S:0,A:1,B:2,C:3}[tag(i)]??4);
const bar=create('div','rn-tiers');
root.querySelector('.rn-controls').before(bar);
const grade=create('select');grade.id='rn-priority';grade.hidden=true;
const depth=create('select');depth.id='rn-depth';
depth.setAttribute('aria-label',tr('按核验深度筛选','Filter by review depth'));
depth.add(new Option(tr('核验深度','Depth'),''));
for(const [k,label] of Object.entries(depths)){
 if(rated.some(i=>entry(i).depth===k))depth.add(new Option(k+' · '+label,k));
}
const buttons={};
for(const keys of [['SA','all'],['S','A','B','C']]){
 const group=create('div','rn-tier-set');bar.append(group);
 group.setAttribute('role','group');
 group.setAttribute('aria-label',keys.length===2?tr('阅读范围','Reading scope'):tr('按等级浏览','Browse by grade'));
 for(const k of keys){
  grade.add(new Option(bands[k],k));
  const b=create('button','',bands[k]);
  b.type='button';b.dataset.priority=k;
  b.append(create('small','',range.filter(i=>inBand(i,k)).length));
  b.title=gradeNames[k]||bands[k];
  b.onclick=()=>{grade.value=k;q.value='';scope.value='all';kind.value='';depth.value='';lastFullView='';filter()};
  group.append(b);buttons[k]=b;
 }
}
bar.append(grade);
root.querySelector('.rn-controls').append(depth);
const guide=create('details','rn-review-guide');
guide.append(create('summary','',tr('分级依据','How grading works')));
for(const t of tr([
 'S 可能改变研究路线。A 是同一问题上最值得先读的方法、独立验证或反例。B 是解决具体问题的参考，C 留作背景或同类对照。全库共 '+rated.length+' 篇研究条目，另有 '+(range.length-rated.length)+' 项未评级资料。PhysicalRSI 1.0 是作者技术长文。',
 '阅读优先级随证据变化。每次更新都复评相关工作，详情页保留调级和维持的理由。历史贡献单独记录。',
 'S 和 A 合计最多 80 项。新增时对照已入选工作，复核哪篇优先读。降至 B 的工作仍保留原有证据和历史贡献。外圈标记 S 级，颜色沿用所选视角。',
 'L0 仅检索，L1 核对摘要或项目说明，L2 核对原文的相关方法和实验条件，L3 核查相关实现或数据，L4 独立验证。只针对列出的证据，不代表复现整篇论文。',
 '聚类在全库论文上计算。选中节点时可浏览全库关联，阅读对照不计入引用。切换阅读范围会重置其他筛选。选择资料集或当前范围没有的核验深度时，会转到全库。'
],[
 'S can change the direction of research. A is a first read on a specific question, including independent tests and counterexamples. B offers a useful reference. C preserves related background. The '+rated.length+' research entries include the PhysicalRSI 1.0 author report. The full library includes '+(range.length-rated.length)+' additional ungraded resources.',
 'Each update prompts a review of related work. Paper details record why a grade changed or stayed the same. Historical contributions are recorded separately.',
 'S and A share 80 places. New candidates compete with existing selections. A move to B preserves evidence and historical contributions. A ring marks S papers. Colors follow the selected view.',
 'L0 records discovery, L1 an abstract or project overview, L2 a check of relevant paper sections and conditions, L3 a code or data check and L4 an independent test. Each label applies only to the cited evidence.',
 'Communities use the full paper set. Selecting a node opens its wider neighborhood. Editorial comparisons do not add citations. Choosing a reading scope clears other filters. Collections and otherwise unavailable review levels open in the full library.'
]))guide.append(create('p','',t));
$('metrics').after(guide);
const shortlist=create('details','rn-shortlist'),summary=create('summary'),entries=create('div');
shortlist.id='rn-reading';shortlist.append(summary,entries);
$('breakdown').before(shortlist);
function listReviews(){
 entries.replaceChildren();
 if(shortlist.hidden||!shortlist.open)return;
 const order=lookup.filter(i=>entry(i)).sort((a,b)=>rankOrder(a)-rankOrder(b)||byTitle(a,b));
 for(const i of order){
  const x=entry(i),row=create('article');
  row.append(create('span','rn-review-tag',x.priority+' · '+x.depth),itemButton(i),create('span','',x.delta));
  entries.append(row);
 }
}
shortlist.ontoggle=listReviews;
function priorityComparison(x,onSelect){
 const {peer,question,reason,date}=x.competition;
 const j=ids.get(peer),box=create('section','rn-competition');
 const name=tag(j)+' · '+papers[j].name;
 const jump=onSelect?button(name,()=>onSelect(j)):itemButton(j,name);
 const label=create('div','rn-card-links',tr('对照阅读','Compare')+' · '+date+'　');
 label.append(jump);
 box.append(create('strong','',question),create('p','',reason),label);
 return box;
}
function reviewHistory(history,i,onSelect){
 const panel=create('details','rn-history');
 const change=({before,after})=>before===after?tr('维持 ','Kept at ')+after:before+' → '+after;
 panel.append(create('summary','',tr('复评记录','Reassessments')+' · '+history.length+tr('　最近一次 ','　Latest · ')+change(history[history.length-1])));
 for(const event of history.slice().reverse()){
  const row=create('div','rn-reassessment');
  const heading=create('div','rn-review-date');
  heading.append(create('time','',event.date),create('strong','',change(event)));
  if(event.snapshot!==event.date)heading.append(create('span','',tr('图谱批次 ','Snapshot ')+event.snapshot));
  row.append(heading,create('p','',event.reason));
  const links=create('p','rn-card-links');
  if(event.triggers.length){
   links.append(tr('复评起因　','Prompted by '));
   for(const [k,work] of event.triggers.entries()){
    if(k)links.append(tr('、',', '));
    const j=ids.get(work.id);
    if(j===undefined||j===i)links.append(work.name);
    else links.append(onSelect?button(work.name,()=>onSelect(j)):itemButton(j,work.name));
   }
   links.append('　');
  }
  const label=tr('复评依据 · ','Evidence · ')+event.locator;
  links.append(/^https:\/\//i.test(event.source)?ext(event.source,label+'\u00a0↗'):label);
  row.append(links);panel.append(row);
 }
 return panel;
}
function reviewNote(info,i){
 const x=entry(i);if(!x)return;
 const card=create('div','rn-grade-card');
 card.append(create('strong','',x.priority+' · '+gradeNames[x.priority]+'　'+x.depth+' · '+depths[x.depth]+'　'+x.axis));
 const fact=(label,text)=>{
  const line=create('p');line.append(create('span','rn-fact',label),document.createTextNode(text));return line;
 };
 card.append(fact(tr('阅读理由','Why read'),x.delta),fact(tr('原文证据','Evidence'),x.finding));
 card.append(fact(tr('适用边界','Limit'),x.limit));
 if(x.significance){
  const note=fact(tr('历史贡献','Historical contribution'),x.significance);
  note.className='rn-significance';card.append(note);
 }
 const more=create('details','rn-followup');
 more.append(create('summary','',tr('下一步核实','What to check next')),create('p','',x.next));
 card.append(more);
 const footer=create('p','rn-card-links',tr('对照阅读　','Read alongside '));
 const peer=ids.get(x.peer);
 footer.append(itemButton(peer,tag(peer)+' · '+papers[peer].name),'　',ext(x.source,tr('原文 · ','Source · ')+x.locator+' ↗'));
 if(x.codeUrl)footer.append('　',ext(x.codeUrl,tr('相关实现 ↗','Implementation ↗')));
 card.append(footer);
 if(x.competition)card.append(priorityComparison(x));
 if(x.history?.length)card.append(reviewHistory(x.history,i));
 info.append(card);
}

const corpus=papers.map((p,i)=>normalize([p.name,p.t,p.id,p.k,p.area,...p.alias,...p.urls,entry(i)?.competition?.question,N[i].source,...N[i].roles,...N[i].sim,...(names[N[i].group]||[])].join(' ')));
const scopes={};
let lastFullView='';
// Keep existing decDD / newDD links. Later batches use YYYY-MM-DD / new-YYYY-MM-DD.
const batchDate=key=>key.replace(/^dec/,'2026-12-');
const batches=[...new Set(papers.flatMap(p=>p.sets))]
 .filter(key=>/^(?:dec\d\d|\d{4}-\d\d-\d\d)$/.test(key))
 .sort((a,b)=>batchDate(b).localeCompare(batchDate(a)));
const currentBatch=batches[0];
const scopePicks={
 'policy-repair':['2612.30834','2611.11894','2610.25376','simdagger','2612.16706','2612.07934','2612.32777','2611.30188'],
 'sandbox-feedback':['2612.06199','2609.33982','deploybench','2612.36361','dexretargetbench','2512.05955','2612.14423'],
 'capture-to-sim':['crobotia-has','2611.41005','2609.21751','2610.10801','2611.27282','2612.29875','2610.40539','2610.34452'],
 'agent-for-simulation':['pantheon-simulation-demos','2611.16312','2610.34745','2610.28585','steel','usd-content-agents','2612.38163','2612.00957'],
 'visual-pretraining':['2612.23888','2612.43752','2611.10061','2609.19661','2605.13105','2611.05320','2612.40013'],
 '2026-12-31':['2612.47702','sparta-magenta','2612.47436','2612.27471','2612.48092','2612.47970','2612.48047','contrapt','fast-rua-27b-pairs'],
 '2026-12-30':['crobotia-has','2611.41005','2609.21751','pantheon-simulation-demos','2611.16312','2610.28585','2612.43752','2612.06199','2609.33982','deploybench','2612.36361','2612.30834','human2sim-persim','2612.47170','galbot-rua','actahead','sim-rua','zhu-rua-4b','2611.41502','fast-rua-9b-exam'],
 '2026-12-29':['rua-rsi','2612.45193','2612.41437','2612.26425','native-rua-robodojo-clock','recovery-ladder','2610.17427','hy4-hypa'],
 '2026-12-28':['mini-rua','drua','solvesim2real','dm1-flash'],
 '2026-12-27':['pyrua-robolab-audit','versalscope','rehearse-4b','2612.40615'],
 '2026-12-26':['2612.41437','2612.41181','2612.41331','2612.40608'],
 realtime:['flashcua','2612.08593','2612.08038','asyncrobosim'],
 callable:['versal','versalscope','2610.15425','2603.17300']
};
const updateGroups={all:groups.all,
 'capture-to-sim':tr('实采到仿真与物性辨识','From recordings to simulation'),
 'agent-for-simulation':tr('智能体构建仿真','Agent for Simulation'),
 'visual-pretraining':tr('视觉预训练与数据复用','Visual pretraining and data reuse'),
 'sandbox-feedback':tr('仿真训练、搜索与验收','Simulation training, search and validation'),'policy-repair':tr('ManiCycle 与策略修复','ManiCycle and policy repair'),callable:tr('智能体调用策略评测','Agent-callable policies'),verification:tr('仿真自动验收','Automated simulation checks'),expansion:tr('12 月 25 日 · 检索与复核','25 Dec · Search and source checks'),independent:tr('资料复核 · 独立研究','Studies from the resource review'),realtime:tr('实时运行与评测','Real-time Agent Runtime & Evaluation')};
for(const key of batches){
 const legacy=key.startsWith('dec'),day=key.slice(-2);
 const suffix=legacy?day:'-'+key;
 const label=legacy?tr('12.'+day,'Dec '+day):key;
 updateGroups[key]=tr(legacy?'12 月 '+day+' 日增补':label+' 增补',label+' update');
 updateGroups['new'+suffix]=label+tr(' 新增节点',' · Added');
 updateGroups['rev'+suffix]=label+tr(' 已有节点更新',' · Revised');
 updateGroups['earlier'+suffix]=label+tr(' 早期工作补录',' · Earlier work');
}
for(const [key,title] of Object.entries({...updateGroups,...groups})){
 const subset=range.filter(i=>key==='all'||papers[i].sets.includes(key));
 if(!subset.length)continue;scopes[key]=subset;scope.add(new Option(title+' · '+subset.length,key));
}
for(const [key,title,include] of [
 ['shortlist-review',tr('优先阅读复评','Shortlist review'),r=>r.triggers.some(t=>t.id==='@shortlist')],
 ['rerated',tr('评级有变化','Grade changed'),r=>r.before!==r.after],
 ['reassessed',tr('已复评','Reassessed'),()=>true]
]){
 const subset=rated.filter(i=>entry(i).history?.some(include));
 if(!subset.length)continue;
 scopes[key]=subset;
 scope.add(new Option(title+' · '+subset.length,key),1);
}
kind.add(new Option(tr('全部类型','All types'),''));
for(const [k,v] of Object.entries(types))if(papers.some(z=>z.type===k))kind.add(new Option(v,k));
const totalPapers=papers.filter(p=>p.type==='paper').length;
const statLabels=tr(['全库 '+papers.length+' 个节点','论文库 '+totalPapers+' 项',papers.length-totalPapers+' 项其他资料',linkCount.toLocaleString('en-US')+' 条库内引用'],[papers.length+' total nodes',totalPapers+' research entries',papers.length-totalPapers+' other sources',linkCount.toLocaleString('en-US')+' citations']);
$('metrics').append(...statLabels.map(t=>create('span','',t)));
const covered=papers.filter(p=>p.v).length;
$('coverage').textContent=tr('已核查 '+covered+' 篇论文的部分参考文献。按明确的 arXiv 编号或规范化后的完整标题匹配，结果可能有遗漏。引用只统计图内文献，同一对论文的多个版本只计一次。','Partial reference lists were checked for '+covered+' papers. Citations match an explicit arXiv ID or a normalized full title. Coverage is incomplete. Each pair is counted once across versions.');
const ctx=document.createElement('canvas').getContext('2d');
const family=getComputedStyle(root).fontFamily;
function measure(s,size,w=500){ctx.font=w+' '+size+'px '+family;return ctx.measureText(s).width}
function fit(s,w,size,weight=500){if(measure(s,size,weight)<=w)return s;let r=s;while(r.length>1&&measure(r+'…',size,weight)>w)r=r.slice(0,-1);return r.trim()+'…'}
scope.value='all';
const connections=n=>{
 const rank=(a,b)=>papers[b].d-papers[a].d||a-b;
 return [papers[n].o.slice().sort(rank),cites[n].slice().sort(rank),N[n].shared,N[n].related,papers[n].resources.map(v=>v[0])];
};
const common=(i,j)=>papers[i].o.filter(a=>papers[j].o.includes(a));
function fmt(n,j,t){
 const verb=tr(' 引用 ',' cites ');
 if(t===0)return papers[n].name+verb+papers[j].name;
 if(t===1)return papers[j].name+verb+papers[n].name;
 if(t===2)return tr('共同参考文献','Shared references')+' · '+common(n,j).length;
 if(t===4)return papers[n].resources.find(k=>k[0]===j)[1];
 return tr('文本相似','Similar text');
}
let cur=-1,trail=[],lastWidth=0,visible=[],lookup=[];
function itemButton(i,txt=papers[i].name){
 const b=create('button','btn btn-ghost',txt);b.type='button';b.title=papers[i].t;
 b.addEventListener('click',()=>{choose(i);F.focus({preventScroll:true});if(root.getBoundingClientRect().top<-130)root.scrollIntoView({block:'start'})});
 return b;
}
function rebuildOptions(query){
 for(const [key,b]of Object.entries(buttons))b.setAttribute('aria-pressed',String(grade.value===key));
 const pool=scopes[scope.value].filter(i=>inBand(i,grade.value)&&(!depth.value||entry(i)?.depth===depth.value));
 visible=pool.filter(i=>(!kind.value||papers[i].type===kind.value)&&(!query||corpus[i].includes(query)));
 for(const select of [depth,kind,scope])select.title=select.selectedOptions[0]?.textContent||'';
 const frag=document.createDocumentFragment();
 const rank=i=>normalize(papers[i].name)===query?0:normalize(papers[i].name).startsWith(query)?1:normalize(papers[i].t).startsWith(query)?2:3;
 lookup=visible.filter(i=>spotMatch(i)).sort((a,b)=>(query?rank(a)-rank(b):0)||byTitle(a,b));
 frag.append(new Option((query?tr('匹配结果','Search results'):tr('选择节点','Choose a node'))+' · '+lookup.length,'-1'));
 const listed=lookup.filter(i=>entry(i)).length;
 summary.textContent=tr('阅读清单与分级理由','Reading list and rationale')+' · '+listed;
 function option(i){const p=papers[i];return new Option((entry(i)?tag(i)+' · ':'')+p.name+' · '+(arxiv(p)?p.id:types[p.type]),String(i))}
 if(query)lookup.forEach(i=>frag.append(option(i)));
 else [...groupNames,other].forEach((title,g)=>{
  const arr=lookup.filter(i=>groupOf(i)===g);if(!arr.length)return;
  const group=create('optgroup');group.label=title+' · '+arr.length;
  for(const i of arr)group.append(option(i));frag.append(group);
 });
 F.replaceChildren(frag);
}
function updateMenu(){
 // A comparison link can temporarily select a paper outside the current filters.
 F.querySelector('[data-outside]')?.remove();
 if(cur>=0&&!lookup.includes(cur)){
  const option=new Option(papers[cur].name,String(cur));
  option.dataset.outside='';
  F.firstElementChild.after(option);
 }
 F.value=String(cur);
 shortlist.hidden=cur>=0||!lookup.some(i=>entry(i));
 listReviews();
 const query=normalize(q.value);
 const picks=$('picks');picks.replaceChildren();picks.hidden=cur>=0;
 $('update').replaceChildren();
 $('update').hidden=cur>=0||!!query;
 if(!picks.hidden){
  if(query&&grade.value!=='all'){
   const missing=range.filter(i=>!inBand(i,grade.value)&&corpus[i].includes(query)).length;
   if(missing){
    const b=create('button','',tr('在全库中搜索','Search full library')+' (+'+missing+')');
    b.type='button';b.id='rn-broaden';
    b.onclick=()=>{grade.value='all';kind.value='';depth.value='';scope.value='all';filter()};
    picks.append(b);
   }
  }
  if(!query&&currentBatch){
   const recent=scope.value===currentBatch;
   const b=create('button','rn-delta',recent?tr('← 全部节点','← All entries'):updateGroups[currentBatch]+' · '+scopes[currentBatch].length);
   b.type='button';b.id='rn-delta';b.setAttribute('aria-pressed',String(recent));
   b.onclick=()=>{
    grade.value='all';depth.value='';if(!recent){lastFullView=view.value;if(view.value==='cluster')view.value='sim'}
    else if(lastFullView){view.value=lastFullView;lastFullView=''}
    scope.value=recent?'all':currentBatch;kind.value='';filter();
   };
   const caption=create('span');
   caption.append(create('b','',recent?tr('返回全部节点','All entries'):tr('最新收录','Latest update')),
     create('small','',atlasDate(batchDate(currentBatch),zh)+' · '+scopes[currentBatch].length+tr(' 条',' entries')));
   b.replaceChildren(caption,icon(recent?'back':'arrow'));
   $('update').append(b);
  }
  const favorites=[...(scopePicks[scope.value]??[]),...(scope.value===currentBatch||grade.value!=='all'?['rua-rsi','2612.36361','zenodo-25306657','2612.36946']:[]),...(grade.value==='all'?[]:['2612.29497','2612.30130','rua-arena','2612.29980','2612.17172','2611.41846','2612.13193','2612.25287','2611.08318']),"supersonic-2026","robodojo-22x50","dextutor","real2prim2real","2612.28589","robolumine","2612.16207","simple-rua-onetn","repo-airdive","oar-efe","2610.22496","2612.13193","2612.28817","repo-roboparty-skydive","2611.41846","2612.07934","2612.25287","2612.00957","2612.26114"].map(id=>ids.get(id));
  const options=query?lookup:Array.from(new Set([...favorites,...lookup])).filter(i=>lookup.includes(i));
  if(options.length){
   picks.append(create('span','',query?tr('匹配','Matches'):tr('快速查看','Explore')));
   options.slice(0,4).forEach(i=>picks.append(itemButton(i)));
  }
 }
}
function choose(n){
 $('matches').hidden=true;
 filters(false);
 if(!Number.isInteger(n)||n< -1||n>=papers.length||n===cur)return;
 if(n===-1)trail=[];else trail=[...trail,cur].slice(-35);
 cur=n;drawSelection();
}
function filter(){cur=-1;trail=[];spot.value='';resetZoom();draw()}
function collectionChanged(){
 if(kind.value&&kind.value!=='paper'||scope.value!=='all'){
  grade.value='all';depth.value='';
 }
 filter();
}
scope.addEventListener('change',collectionChanged);kind.addEventListener('change',collectionChanged);
grade.addEventListener('change',filter);
depth.addEventListener('change',()=>{if(depth.value){
  kind.value='paper';
  if(!rated.some(i=>inBand(i,grade.value)&&entry(i).depth===depth.value))grade.value='all';
 }filter()});
q.addEventListener('input',()=>{filter();suggest()});
q.addEventListener('focus',suggest);
q.addEventListener('keydown',ev=>{
 if(ev.key==='Enter'&&!ev.isComposing){
  const first=$('matches').querySelector('button');
  if(!$('matches').hidden&&first){ev.preventDefault();first.click()}
  else if(lookup.length){ev.preventDefault();choose(lookup[0]);F.focus({preventScroll:true})}
 }
 if(ev.key==='Escape'&&q.value){ev.preventDefault();q.value='';$('matches').hidden=true;filter()}
});
back.addEventListener('click',()=>{cur=trail.pop()??-1;drawSelection()});
F.addEventListener('change',()=>choose(Number(F.value)));
function linkLabel(url,p){
 const u=new URL(url),path=decodeURI(u.pathname),host=u.hostname;
 if(host==='arxiv.org'){
  if(!u.hash)return 'arXiv '+path.split('/').pop();
  const suffix=u.hash.slice(1).replace(/^S(\d+)\.SS(\d+)$/,'§$1.$2').replace(/^S\d+\.T(\d+)$/,tr('表 ','Table ')+'$1').replace(/^S\d+\.F(\d+)$/,tr('图 ','Fig. ')+'$1').replace(/^A(\d+)$/,(_,num)=>tr('附录 ','Appendix ')+String.fromCharCode(64+Number(num)));
  return tr('原文','Paper')+' · '+suffix;
 }
 if(host==='dextutor.github.io')return u.hash==='#real'?tr('真机配对','Hardware pairs'):u.hash==='#results'?tr('实验结果','Results'):u.hash==='#method'?tr('方法','Method'):path.endsWith('.json')?tr('RL 曲线数据','RL curve data'):tr('项目主页','Project');
 if(host==='www.appliedintuition.com')return tr('Applied Intuition 原文','Applied Intuition article');
 if(host==='github.com'&&path.endsWith('.pdf'))return tr('技术报告','Report');
 if(host==='github.com'&&path.includes('/tree/'))return 'GitHub · '+path.split('/')[2]+' · '+path.split('/')[4].slice(0,7);
 if(host==='github.com')return path.includes('/commit/')?'GitHub · '+path.split('/').pop().slice(0,7):path.includes('/pull/')?'GitHub · PR '+path.split('/').pop():'GitHub · '+path.replace(/\/$/,'').split('/').pop();
 if(host==='huggingface.co' && path.endsWith('/results'))return tr('逐项结果','Results');
 if(host==='huggingface.co')return 'HF · '+(path.includes('/blob/')&&!path.endsWith('README.md')?path.split('/').pop():path.split('/')[3]);
 if(host==='doi.org')return 'DOI';
 if(host==='zenodo.org')return 'Zenodo · PDF';
 if(path.endsWith('.pdf'))return 'PDF';
 return host.replace(/^www\./,'');
}
function paperInfo(){
 const info=$('info'),line=$('line');info.hidden=cur<0;line.replaceChildren();info.replaceChildren();
 const n=cur,p=papers[n];
 const peek=$('peek');peek.hidden=!p;peek.replaceChildren();
 if(!p){
  line.textContent=tr('可叠加不同视角的筛选条件。放大后拖动图谱，点节点查看原文。','Combine filters across views. Drag to pan when zoomed in. Select a node to read its sources.');return;
 }
 const buckets=connections(n),z=N[n],top=create('div','rn-summary text-small');
 if(z.group>=0)top.append(swatch(z.group,groupNames[z.group]));
 const score=entry(n);
 const desc=create('div','peek-body');
 desc.append(create('h3','',p.name),create('p','',score?.finding||p.note));
 const actions=create('div','peek-actions');
 if(score)actions.append(button(tr('研读论文','Read in library'),()=>app.open('library',p.id),'primary','arrow'));
 actions.append(button(tr('完整信息','Full details'),()=>info.scrollIntoView({block:'start'}),'text-link','down'));
 peek.append(desc,actions);
 if(score)top.append(create('span','rn-review-tag',score.priority+' · '+score.depth));
 const stale=score&&p.parts?.length!==3;
 for(const text of [seriesLabel(n),date(n),...z.roles,...(z.e?[tr('自演化','Self-evolution')]:[]),...z.sim,stale?'':p.status]){
  if(text)top.append(create('span','',text));
 }
 info.append(top,create('div','rn-title',p.t));
 reviewNote(info,n);
 if(p.report){
  const report=reports[p.report],panel=create('details','rn-report');
  panel.append(create('summary','',report.title),create('p','',report.summary),
               ext(report.url,report.label+' ↗'),
               button(tr('阅读完整专题','Read full note'),()=>app.open('journal',p.report.slice(8)),'text-link','arrow'));
  info.append(panel);
 }
 let notes=info;
 if(score && !stale){
  notes=create('details','rn-previous');
  notes.append(create('summary','',tr('前期调研笔记','Previous research notes')));info.append(notes)
 }
 const labels=p.parts?.length===3?tr(['证据','边界','平台启示'],['Evidence','Limits','Implication']):[];
 for(const [i,t] of (stale?[]:p.parts||[p.note]).entries()){
  if(!t)continue;
  const note=create('div','rn-note');
  if(labels[i])note.append(create('b','',labels[i]));
  note.append(document.createTextNode(t));notes.append(note);
 }
 if(p.prior){
  const prior=create('details','rn-note text-small');
  prior.append(create('summary','cursor-interaction',tr('上一版记录','Previous note')));
  for(const t of p.prior)prior.append(create('div','',t));
  info.append(prior);
 }
 const links=create('div','rn-links text-small');
 const labelsSeen=new Map();
 for(const u of p.urls){
  if(arxiv(p)&&u==='https://arxiv.org/abs/'+p.id&&p.urls.some(x=>x.includes('arxiv.org/html/'+p.id)))continue;
  const label=linkLabel(u,p);
  const count=1+(labelsSeen.get(label)||0);labelsSeen.set(label,count);
  links.append(ext(u,label+(count>1?' ('+count+')':'')+' ↗'));
 }
 if(p.directoryCode&&!p.urls.some(u=>u.startsWith(p.directoryCode)))links.append(ext(p.directoryCode,tr('目录所列代码 ↗','Code listed in directory ↗')));
 if(z.source&&!p.urls.includes(z.source))links.append(ext(z.source,tr('聚类文本来源 ↗','Text used in clustering ↗')));
 if(z.group<0)info.append(create('div','rn-note text-small',z.direct?tr('按已记录的项目关系定位，未参与聚类。','Placed using a documented project link. Excluded from clustering.'):tr('仅按文本相似度定位。位置不代表项目合作或引用。','Placed by text similarity only. Proximity does not establish a project link or citation.')));
 if(z.group>=0){
  const agree=Math.round(z.stability*32/100);
  const note=tr('更换随机种子后，32 次中有 '+agree+' 次归入对应社区。','This paper joined the matching community in '+agree+' of 32 runs.');
  const caveat=agree<24?tr('归属变化较多，可结合相邻论文阅读。',' Its assignment varies. Check the neighboring papers too.'):'';
  info.append(create('div','rn-compare text-small',note+caveat));
 }
 info.append(links);
 const relDetails=create('details','rn-section');
 const names=tr(['引用文献','引用它的论文','共同参考文献','文本相似','关联资料'],['References','Cited by','Shared references','Similar text','Project and source links']);
 const short=tr(['引用','被引','共享文献','相近主题','资料关联'],['References','Cited by','Shared sources','Related','Resources']);
 const text=[0,1,4,3,2].filter(t=>buckets[t].length).map(t=>short[t]+' '+buckets[t].length);
 relDetails.append(create('summary','text-small cursor-interaction',tr('查看全部关联','All connections')+' · '+text.join('  /  ')));
 if(['dextutor','real2prim2real'].includes(p.id))relDetails.open=true;
 const list=create('div','rn-rellist text-small');
 for(const t of [4,0,1,3,2]){
  const group=buckets[t];if(!group.length)continue;
  const section=create('details');section.open=group.length<=8;
  section.append(create('summary','cursor-interaction',names[t]+' · '+group.length));
  for(const i of group){
   const row=create('div','rn-relrow'),cell=create('div'),right=create('div','rn-rellabel');
   cell.append(itemButton(i));row.append(cell);
   if(t<2){
    const from=t===0?n:i,to=t===0?i:n,source=anchors[from+'/'+to]||papers[from].v;
    right.append(document.createTextNode(papers[i].t+' · '),ext(source.startsWith('https://')?source:'https://arxiv.org/html/'+source,tr('引用方原文 ↗','Citing source ↗')));
   }else if(t===2){const z=common(n,i);right.textContent=z.length+' · '+z.map(a=>papers[a].name).join(', ')}
   else right.textContent=fmt(n,i,t);
   row.append(right);section.append(row);
  }
  list.append(section);
 }
 relDetails.append(list);line.append(relDetails);
}
function path(parent,A,B,type,color,alpha,width,bend=0,arrow=0){
 let dx=B.x-A.x,dy=B.y-A.y,L=Math.hypot(dx,dy);if(L<A.r+B.r+2)return;
 const ux=dx/L,uy=dy/L,cx=(A.x+B.x)/2-uy*bend,cy=(A.y+B.y)/2+ux*bend;
 const al=Math.hypot(cx-A.x,cy-A.y),bl=Math.hypot(B.x-cx,B.y-cy);
 const ax=(cx-A.x)/al,ay=(cy-A.y)/al,bx=(B.x-cx)/bl,by=(B.y-cy)/bl;
 const sx=A.x+ax*(A.r+.8),sy=A.y+ay*(A.r+.8),ex=B.x-bx*(B.r+1.1),ey=B.y-by*(B.r+1.1);
 const end=type===0?Math.min(arrow,(L-B.r-A.r)/3):0;
 const attrs={d:'M'+sx+','+sy+' Q'+cx+','+cy+' '+(ex-bx*end*.75)+','+(ey-by*end*.75),fill:'none',stroke:color,opacity:alpha,'stroke-width':width,'stroke-linecap':'round'};
 if(type)attrs['stroke-dasharray']=type===1?'5 3.6':type===3?'9 3 2 3':type===4?'2 4':'0.4 4';
 el(parent,'path',attrs);
 if(end>1)el(parent,'path',{d:'M'+ex+','+ey+'L'+(ex-end*bx+end*.49*by)+','+(ey-end*by-end*.49*bx)+'L'+(ex-end*bx-end*.49*by)+','+(ey-end*by+end*.49*bx)+'Z',fill:color,opacity:alpha});
}

function mark(parent,i,x,y,r){
 const fills=colors(i),round=papers[i].type==='paper';
 if(round&&fills.length===1)el(parent,'circle',{cx:x,cy:y,r,fill:fills[0]});
 else if(round){
  const a=Math.PI*2/fills.length;
  const v=t=>[x+r*Math.sin(t),y-r*Math.cos(t)].join(',');
  fills.forEach((fill,k)=>el(parent,'path',{d:'M'+x+','+y+'L'+v(k*a)+' A'+r+','+r+' 0 0 1 '+v((k+1)*a)+'Z',fill}));
 }else{
  const size=2*r/fills.length;
  fills.forEach((fill,k)=>el(parent,'rect',{x:x-r+k*size,y:y-r,width:size,height:2*r,rx:fills.length===1?r*.15:0,fill}));
 }
}
function dot(parent,i,x,y,r,tip,touch){
 const g=el(parent,'g',{'data-n':i,class:'rn-node cursor-interaction','aria-label':tip,role:'button',tabindex:-1});
 el(g,'title',{},tip);el(g,'circle',{cx:x,cy:y,r:Math.max(touch,r),fill:'transparent'});
 if(papers[i].type==='paper')el(g,'circle',{cx:x,cy:y,r:r+1.6,class:'marker-halo'});
 mark(g,i,x,y,r);
 if(entry(i)){
  g.dataset.priority=tag(i);
  if(tag(i)==='S')el(g,'circle',{cx:x,cy:y,r:r+2.35,stroke:ink(i),'stroke-width':1.45,fill:'none'});
 }
 return g;
}
function describe(i){
 const p=papers[i],z=N[i];
 return [tag(i),entry(i)?.depth,p.name,groupNames[z.group],types[p.type],date(i),...z.roles,z.e?tr('自演化','Self-evolution'):'',...z.sim].filter(Boolean).join('  ·  ');
}
function overviewMap(svg,w,h){
 const small=w<555,few=visible.length<24;
 const filtered=grade.value!=='all';
 const active=visible.slice().sort((a,b)=>(filtered?rankOrder(a)-rankOrder(b):0)||(N[b].strength||0)-(N[a].strength||0));
 const points=new Map();
 const fitRange=axis=>{
  const v=active.map(i=>N[i].xy[axis]);
  const lo=Math.min(...v),hi=Math.max(...v);
  return filtered&&v.length>4&&hi-lo>0.12?x=>.028+.944*(x-lo)/(hi-lo):x=>x;
 };
 const xMap=fitRange(0),yMap=fitRange(1);
 // Separate dense communities on screen without changing any saved positions or links.
 const spaced=!originalLayout && active.length>32;
 // Include the separate sources group and let filtered-out communities give up their space.
 const stat=Array.from({length:groupNames.length+1},()=>({count:0,slot:0}));
 if(spaced){
  for(const i of active)stat[groupOf(i)].count++;
  const groups=stat.filter(g=>g.count).sort((a,b)=>b.count-a.count);
  groups.forEach((g,i)=>{
   // Give the largest group the center and spread the others around it.
   const angle=(i-1)*2*Math.PI/Math.max(1,groups.length-1)-Math.PI/2;
   g.center=i===0?[.5,.5]:[.5+.40*Math.cos(angle),.5+.38*Math.sin(angle)];
  });
 }
 const scale=Math.min(1.18,Math.max(.62,w/885)), dense=active.length>240;
 for(const i of active){
  const [x,y]=N[i].xy;
  let px=xMap(x),py=yMap(y);
  if(spaced){
   const g=groupOf(i),group=stat[g],[cx,cy]=group.center,k=group.slot++;
   const angle=2.39996*k+3.73*g;
   const radius=Math.min(.205,.067+.10*Math.sqrt(group.count/(dense?115:25)))*Math.sqrt((k+.4)/group.count);
   const blend=dense?.27:.17;
   px=(1-blend)*(cx+radius*Math.cos(angle))+blend*x;
   py=(1-blend)*(cy+radius*Math.sin(angle))+blend*y;
  }
  const size=filtered&&tag(i)==='S'?7.5:papers[i].type==='paper'?3.5+Math.min(4.5,.66*Math.sqrt(papers[i].d)):['dextutor','real2prim2real'].includes(papers[i].id)?6:3.6;
  const r=few?6.4:spaced?(dense?.74:1)*Math.max(.79,scale)*size:size*scale;
  points.set(i,{x:11+px*(w-22),y:12+py*(h-24),r});
 }
 if(spaced || (filtered && active.length<=95)){
  const start=active.map(i=>({...points.get(i)}));
  const gap=dense?1.5:small?7:Math.min(17,Math.sqrt(w*h/active.length)*.21);
  const items=[...points.values()];
  for(let step=0;step<(dense?6:30);step++){
   for(let j=0;j<items.length;j++){
    const a=items[j];
    a.x+=(start[j].x-a.x)*.025;a.y+=(start[j].y-a.y)*.025;
    for(let k=0;k<j;k++){
     const b=items[k],dx=a.x-b.x,dy=a.y-b.y,margin=a.r+b.r+gap;
     if(Math.abs(dx)>margin||Math.abs(dy)>margin)continue;
     const d=Math.sqrt(dx*dx+dy*dy)||.001;
     if(d>=margin)continue;
     const shift=(margin-d)/d*.44;
     a.x+=dx*shift;a.y+=dy*shift;b.x-=dx*shift;b.y-=dy*shift;
    }
   }
  }
 }
 for(const a of points.values()){
  a.x=w/2+(Math.max(14,Math.min(w-14,a.x))-11-cam.x*(w-22))*cam.scale;
  a.y=h/2+(Math.max(14,Math.min(h-14,a.y))-12-cam.y*(h-24))*cam.scale;
  a.r*=Math.pow(cam.scale,.45);
 }
 const base=el(svg,'g',{class:'rn-under'}),inked=el(svg,'g',{class:'rn-hover'}),dots=el(svg,'g'),texts=el(svg,'g');
 const marks=[],labels=[],taken=[];
 // In dated and topic collections, restore documented links hidden by edge thinning.
 const updatesOnly=(scope.value!=='all' && Object.hasOwn(updateGroups,scope.value));
 const links=overview.filter(([i,j])=>points.has(i)&&points.has(j));
 // Show actual in-scope citations even when the full map suppressed them for legibility.
 if(filtered){
  const pairs=new Set(links.map(([i,j])=>Math.min(i,j)+'/'+Math.max(i,j)));
  for(const i of active)for(const [group,type]of [[papers[i].o,0],[N[i].shared,1],[N[i].related,2]]){
   let added=0;
   for(const j of group){
    const key=Math.min(i,j)+'/'+Math.max(i,j);
    if(!points.has(j)||pairs.has(key)||(type&&papers[j].o.includes(i)))continue;
    links.push([i,j,type]);pairs.add(key);
    if(type&&++added===1)break;
   }
  }
 }
 if(updatesOnly){
  const edgeKey=(i,j)=>Math.min(i,j)+'/'+Math.max(i,j);
  const used=new Set(links.map(([i,j])=>edgeKey(i,j)));
  for(const i of active)for(const [j,label] of papers[i].resources){
   if(!points.has(j)||used.has(edgeKey(i,j)))continue;
   used.add(edgeKey(i,j));
   links.push([i,j,/^(编者对照|Editorial comparison)/.test(label)?4:3]);
  }
 }
 for(const [i,j,t] of links){
  const a=points.get(i),b=points.get(j);if(!a||!b)continue;
  if(!spotMatch(i)||!spotMatch(j))continue;
  const L=Math.hypot(a.x-b.x,a.y-b.y);
  const opacity=updatesOnly?.67:filtered?(t===0?.49:t===1?.30:.26):few?.65:Math.max(.053,.33*(1-L/w*1.95))*(t===2?.92:.8);
  const color=spaced&&groupOf(i)===groupOf(j)?ink(i):'var(--wire)';
  path(base,a,b,t,color,spaced?opacity*(small?.52:.65):opacity,t===2?1.18:.94,Math.min(L*.07,13)*(i%2?1:-1),3.3);
 }
 for(const i of active.slice().reverse()){
  const a=points.get(i),g=dot(dots,i,a.x,a.y,a.r,describe(i),Math.max(a.r,small?4:5.2));
  if(['dextutor','real2prim2real'].includes(papers[i].id)){
   el(g,'rect',{x:a.x-a.r-2,y:a.y-a.r-2,width:2*a.r+4,height:2*a.r+4,rx:2,fill:'none',stroke:'var(--rn-accent)','stroke-width':1.5});
  }
  if(!spotMatch(i)){
   g.classList.add('rn-dim');
   g.setAttribute('aria-hidden','true');
   g.removeAttribute('tabindex');
  }
  marks.push([g,i]);
 }
 const choices=active.filter(i=>{const a=points.get(i);return spotMatch(i)&&a.x>0&&a.x<w&&a.y>0&&a.y<h}),first=new Set();
 for(const i of choices)if(!first.has(groupOf(i)))first.add(groupOf(i));
 const pinned=(scopePicks[scope.value]??(filtered?['rua-rsi','2612.36361','rua-arena','2612.12589','2612.29497','2611.39431','2612.25287','2612.33800','2612.13193','2612.33436']:['dextutor','real2prim2real'])).map(id=>ids.get(id)).filter(i=>choices.includes(i));
 const leaders=[...pinned,...[...first].map(g=>choices.find(i=>groupOf(i)===g))];
 const budget=small?8:choices.length<34?34:filtered?15:14;
 const list=[...new Set([...leaders,...choices])].slice(0,spaced?budget*4:budget);
 for(const [rank,i] of list.entries()){
  if(taken.length>=budget)break;
  const {x,y,r}=points.get(i),size=rank<5?(small?12:14):(small?11:12.5),weight=rank<5?650:500;
  const name=fit(papers[i].name,w*(few?.415:.32)-10,size,weight);
  const tw=Math.ceil(measure(name,size,weight))+8,th=size+7;
  let best=null;
  for(const [rx,ry] of [[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,-1],[-1,1],[1,-1]]){
   const pad=tag(i)==='S'?3.6:1.7;
   const xx=x+rx*(tw/2+r+pad),yy=y+ry*(th/2+r+pad);
   const a=xx-tw/2,b=yy-th/2;
   if(a<.5||a+tw>w-.5||b<.5||b+th>h-.5||taken.some(q=>a<q.x+q.w+3&&a+tw+3>q.x&&b<q.y+q.h+3&&b+th+3>q.y))continue;
   let penalty=rx&&ry?7:ry?1.2:0;
   points.forEach((v,k)=>{
    if(k===i)return;
    const d=Math.hypot(Math.max(0,Math.abs(v.x-xx)-tw/2),Math.max(0,Math.abs(v.y-yy)-th/2));
    const clearance=v.r+(tag(k)==='S'?3.5:1);
    if(d<clearance)penalty+=(clearance-d)*(list.includes(k)?100:1);
   });
   if(!best||best.cost>penalty)best={x:a,y:b,w:tw,h:th,cost:penalty};
  }
  if(!best||(spaced&&!dense?best.cost>7:rank>=6&&best.cost>45))continue;
  taken.push(best);
  const a=el(texts,'g',{'data-n':i,class:'rn-label cursor-interaction','aria-label':papers[i].t});el(a,'title',{},papers[i].t);
  el(a,'rect',{x:best.x,y:best.y,width:tw,height:th,rx:3,fill:'var(--board)',opacity:.96});
  el(a,'text',{x:best.x+tw/2,y:best.y+th/2+size*.35,'text-anchor':'middle','font-size':size,'font-weight':weight},name);
  labels.push([a,i]);
 }
 let hover=-1;
 function light(i){
  if(hover===i)return;hover=i;inked.replaceChildren();
  svg.classList.toggle('rn-focus',i>=0);
  const near=new Set([i]);
  if(i>=0){
   const a=points.get(i);el(inked,'circle',{cx:a.x,cy:a.y,r:a.r+5,fill:tint(ink(i),36)});
   connections(i).forEach((arr,t)=>arr.filter(j=>points.has(j)).slice(0,t<2?110:t===4?12:4).forEach(j=>{
    near.add(j);const b=points.get(j);
    path(inked,t===1?b:a,t===1?a:b,t<2?0:t-1,dark(ink(i),68),.74,1.28,0,5);
   }));
  }
  for(const [g,n] of marks.concat(labels))g.classList.toggle('rn-fade',i>=0&&!near.has(n));
 }
 svg.addEventListener('pointermove',ev=>{
  if(ev.pointerType!=='mouse'||pan)return;
  const g=ev.target.closest('[data-n]');light(g?Number(g.dataset.n):-1);
 });
 svg.addEventListener('pointerleave',()=>light(-1));
}
function focusMap(svg,w,h){
 const n=cur,lists=connections(n),small=w<540,limit=small?8:12;
 const selected=[],seen=new Set([n]);
 function take(t,k){
  for(const i of lists[t]){
   if(!k||selected.length>=limit)return;
   if(seen.has(i))continue;
   selected.push({i,t});seen.add(i);k--;
  }
 }
 for(const [t,k] of [[4,['dextutor','real2prim2real'].includes(papers[n].id)?(small?4:5):2],[0,small?3:4],[1,2],[3,2],[2,2]])take(t,k);
 for(const t of [0,1,4,3,2])take(t,limit);
 const sides=[[],[]],extra=[];
 selected.forEach(a=>{
  if(a.t===0&&sides[0].length<limit/2)sides[0].push(a);
  else if(a.t===1&&sides[1].length<limit/2)sides[1].push(a);
  else extra.push(a);
 });
 for(const a of extra)sides[sides[0].length<=sides[1].length?0:1].push(a);
 const center={x:w/2,y:h/2-9,r:small?11:15};
 const base=el(svg,'g'),content=el(svg,'g');
 const size=small?11.5:13.5,cs=small?12.5:15;
 const main=fit(papers[n].name,w*.32-7,cs,600);
 const tw=measure(main,cs,600)+9;
 for(const [side,cols] of sides.entries()){
  cols.forEach(({i,t},k)=>{
   const y=h*(k+.5)/cols.length,dx=w*(small?.208:.194)+Math.min(15,Math.abs(y-h*.5)*.1);
   const x=w/2+(side?1:-1)*dx,r=small?4.8:6,a={x,y,r};
   const p=papers[i],tip=fmt(n,i,t)+' · '+p.t;
   path(base,t===1?a:center,t===1?center:a,t<2?0:t-1,dark(ink(i),66),.88,1.6,t===1?-3:3,6);
   const eln=dot(content,i,x,y,r,tip,18),pad=small?3:6,tx=x+(side?1:-1)*(r+pad);
   const room=Math.max(24,(side?w-x:x)-2*pad-r-3);
   const text=fit(p.name,room,size,550);
   const editorial=t===4&&/^(编者对照|Editorial comparison)/.test(fmt(n,i,t));
   const detail=fit(editorial?tr('编者对照','Comparison'):(tag(i)?tag(i)+' · '+entry(i).depth:types[p.type])+(small||!date(i)?'':' · '+date(i).substring(0,7)),room,11,400);
   const attr={x:tx,'text-anchor':side?'start':'end'};
   el(eln,'rect',{x:side?tx:tx-room,y:y-20,width:room,height:42,fill:'transparent'});
   el(eln,'text',{...attr,y:y-2,'font-size':size,'font-weight':550},text);
   el(eln,'text',{...attr,y:y+14,'font-size':11,class:'rn-date'},detail);
  });
 }
 el(content,'circle',{cx:center.x,cy:center.y,r:center.r+7,fill:tint(ink(n),18)});
 mark(content,n,center.x,center.y,center.r);
 const top=center.y+center.r+6;
 el(content,'rect',{x:center.x-tw/2,y:top,width:tw,height:cs+7,rx:4,fill:'var(--background)'});
 el(content,'text',{x:center.x,y:top+cs,'font-size':cs,'text-anchor':'middle','font-weight':600},main);
}
const cam={scale:1,x:.5,y:.5};
let pan=null,dragged=false;
function resetZoom(){Object.assign(cam,{scale:1,x:.5,y:.5})}
function confine(){
 const edge=.5/cam.scale;
 for(const a of ['x','y'])cam[a]=Math.min(1-edge,Math.max(edge,cam[a]));
}
function zoom(multiplier){
 if(cam.scale===1&&lookup.length&&lookup.length<visible.length){
  const locations=lookup.map(i=>N[i].xy);
  const center=k=>locations.reduce((sum,xy)=>sum+xy[k],0)/locations.length;
  cam.x=center(0);cam.y=center(1);
 }
 cam.scale=Math.min(5,Math.max(1,cam.scale*multiplier));confine();paint();app?.sync();
}
$('in').onclick=()=>zoom(1.5);
$('out').onclick=()=>zoom(1/1.5);
$('fit').onclick=()=>{resetZoom();paint();app?.sync()};
holder.addEventListener('pointerdown',ev=>{
 dragged=false;
 if(cur>=0||!ev.isPrimary||cam.scale<=1||ev.button!==0)return;
 pan={id:ev.pointerId,x:ev.clientX,y:ev.clientY,cx:cam.x,cy:cam.y};
});
holder.addEventListener('pointermove',ev=>{
 if(!pan||ev.pointerId!==pan.id)return;
 const dx=ev.clientX-pan.x,dy=ev.clientY-pan.y;
 if(!dragged&&Math.hypot(dx,dy)<4)return;
 dragged=true;
 holder.setPointerCapture(pan.id);
 const w=(holder.clientWidth-22)*cam.scale,h=(holder.clientHeight-24)*cam.scale;
 cam.x=pan.cx-dx/w;cam.y=pan.cy-dy/h;confine();
 holder.firstElementChild.style.transform='translate('+(pan.cx-cam.x)*w+'px,'+(pan.cy-cam.y)*h+'px)';
});
function endPan(ev){
 if(!pan||ev.pointerId!==pan.id)return;
 pan=null;if(dragged){paint();app?.sync()}
}
window.addEventListener('pointerup',endPan);
window.addEventListener('pointercancel',endPan);

function paint(){
 const w=Math.floor(holder.getBoundingClientRect().width);if(w<1)return;
 $('layout').hidden=cur>=0||visible.length<=32;
 $('layout').setAttribute('aria-pressed',originalLayout);
 $('layout-text').textContent=originalLayout?tr('社区布局','Group clusters'):tr('原始布局','Original layout');
 $('layout').setAttribute('aria-label',$('layout-text').textContent);
 $('layout').title=$('layout-text').textContent;
 $('zoom').hidden=cur>=0||!visible.length;$('fit').textContent=Math.round(cam.scale*100)+'%';
 $('out').disabled=cam.scale<=1;$('in').disabled=cam.scale>=5;holder.classList.toggle('rn-magnified',cur<0&&cam.scale>1);
 lastWidth=w;
 if(cur<0&&!visible.length){
  holder.replaceChildren(create('div','rn-empty',tr('没有匹配项，请更改检索词或资料范围。','No matches. Try another search or scope.')));
  return;
 }
 const h=holder.clientHeight;
 const stage=document.createElement('div');
 const svg=el(stage,'svg',{width:w,height:h,viewBox:'0 0 '+w+' '+h,role:'group','aria-label':cur<0?modes[view.value][0]:papers[cur].t});
 svg.style.height=h+'px';
 if(cur<0)overviewMap(svg,w,h);else focusMap(svg,w,h);
 // One tab stop for the whole network. Arrow keys move among visible nodes.
 let first;
 for(const g of svg.querySelectorAll('.rn-node[tabindex]')){
  const circle=g.querySelector('circle');
  const x=+circle.getAttribute('cx'),y=+circle.getAttribute('cy');
  if(x<0||y<0||x>w||y>h){g.removeAttribute('tabindex');continue}
  if(!first||tag(+g.dataset.n)==='S')first=g;
 }
 first?.setAttribute('tabindex','0');
 holder.replaceChildren(svg);
}
holder.addEventListener('keydown',ev=>{
 const here=ev.target.closest('.rn-node[tabindex]');
 if(!here)return;
 if(ev.key==='Enter'||ev.key===' '){
  ev.preventDefault();choose(+here.dataset.n);back.focus({preventScroll:true});return;
 }
 const delta={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowDown:[0,1],ArrowUp:[0,-1]}[ev.key];
 if(!Array.isArray(delta))return;
 ev.preventDefault();
 const point=g=>['cx','cy'].map(k=>Number(g.querySelector('circle').getAttribute(k)));
 const [x,y]=point(here);
 let target,cost=Infinity;
 for(const g of holder.querySelectorAll('.rn-node[tabindex]')){
  const [nx,ny]=point(g),dx=nx-x,dy=ny-y;
  const ahead=dx*delta[0]+dy*delta[1],side=Math.abs(dx*delta[1]-dy*delta[0]);
  const distance=ahead+2*side;
  if(ahead>0&&distance<cost){cost=distance;target=g}
 }
 if(target){
  here.setAttribute('tabindex','-1');target.setAttribute('tabindex','0');
  target.focus({preventScroll:true});
 }
});
function draw(){
 activeTags=selections();
 rebuildOptions(normalize(q.value));
 drawSelection();
}
// Following a link or going back keeps the filtered list and its options intact.
function drawSelection(){
 $('map').classList.toggle('has-node',cur>=0);
 updateMenu();updateLegend();
 back.hidden=cur<0;$('size').hidden=cur>=0;
 $('size').textContent=grade.value==='all'?tr('◎ S 级　● 其他论文　■ 资料','◎ S   ● Other papers   ■ Resources'):grade.value==='SA'?tr('◎ S 级　● A 级','◎ S priority   ● A priority'):gradeNames[grade.value];
 paperInfo();paint();app?.sync();
}
holder.addEventListener('click',ev=>{if(dragged)return;const g=ev.target.closest('[data-n]');if(g)choose(Number(g.dataset.n))});
root.addEventListener('show-research',ev=>{
 const id=ev.detail;
 if(ids.has(id))choose(ids.get(id));
 else if(typeof id==='string'&&/^\d+$/.test(id))choose(Number(id));
});
function buildBreakdown(){
 const table=$('table'),header=create('tr');
 const columns=tr(['社区','论文','RUA','RDA','自演化','仿真基础设施','SDG','评测'],
                  ['Community','Papers','RUA','RDA','Self-evolution','Sim Infra','SDG','Evaluation']);
 for(const label of columns)header.append(create('th','',label));
 table.createTHead().append(header);
 const body=table.createTBody();
 groupNames.forEach((label,g)=>{
  const row=body.insertRow(),cell=row.insertCell(),button=create('button','');
  button.type='button';button.append(swatch(g,label));
  button.onclick=()=>{
   q.value='';grade.value='all';depth.value='';scope.value='all';kind.value='paper';cur=-1;trail=[];
   spot.value='cluster-'+g;view.value='sim';resetZoom();draw();$('map').scrollIntoView({block:'start'});
  };
  cell.append(button);
  const group=N.filter(z=>z.group===g),total=group.length;
  row.insertCell().textContent=total;
  const counts=[...roleKeys.map(role=>group.filter(z=>z.roles.includes(role)).length),group.filter(z=>z.e).length,...simKeys.map(tag=>group.filter(z=>z.sim.includes(tag)).length)];
  for(const count of counts){
   const c=row.insertCell();c.textContent=count;
   c.style.backgroundColor=tint('var(--ac)',Math.round(39*count/total));c.title=(100*count/total).toFixed(1)+'%';
  }
 });
}
buildBreakdown();

function filters(show){
 $('map').classList.toggle('filters-open',show);
 $('filters').setAttribute('aria-expanded',show);
 if(show){
  $('matches').hidden=true;
  $('reset').focus({preventScroll:true});
  $('map').scrollIntoView({block:'start'});
 }
}
$('filters').onclick=()=>filters(!$('map').classList.contains('filters-open'));
$('done').onclick=()=>{filters(false);$('filters').focus({preventScroll:true})};
$('reset').onclick=()=>{
 grade.value='SA';scope.value='all';q.value='';depth.value='';kind.value='';view.value='cluster';
 originalLayout=false;lastFullView='';filter();filters(false);
};
$('summary').onclick=()=>{filters(false);$('breakdown').scrollIntoView({block:'start'})};
$('layout').onclick=()=>{originalLayout=!originalLayout;resetZoom();paint();app.sync()};

function suggest(){
 const box=$('matches'),needle=normalize(q.value);
 box.replaceChildren();box.hidden=!needle;
 if(!needle)return;
 const outside=range.filter(i=>!lookup.includes(i)&&corpus[i].includes(needle));
 const rank=i=>normalize(papers[i].id)===needle?0:normalize(papers[i].name)===needle?1:
    normalize(papers[i].name).startsWith(needle)?2:3;
 const all=[...lookup,...outside].sort((a,b)=>rank(a)-rank(b));
 for(const i of all.slice(0,6)){
  const b=button('',()=>{
   if(!lookup.includes(i)){
    grade.value='all';scope.value='all';depth.value='';kind.value='';filter();
   }
   choose(i);F.focus({preventScroll:true});
  });
  b.append(create('span','',papers[i].name),create('small','',entry(i)?tag(i)+' · '+entry(i).depth:types[papers[i].type]));
  b.title=papers[i].t;
  box.append(b);
 }
 if(!all.length)box.append(create('span','empty',tr('没有匹配项','No matching entries')));
}
document.addEventListener('pointerdown',e=>{
 if(!e.target.closest('.map-search'))$('matches').hidden=true;
 if(!e.target.closest('#rn-rail,#rn-filters'))filters(false);
});
root.addEventListener('focusin',e=>{
 if(!e.target.closest('.map-search'))$('matches').hidden=true;
});

function mapState(){
 const p=new URLSearchParams();
 for(const el of [grade,depth,view,scope,kind,spot,q])if(el.value)p.set(el.id,el.value);
 if(cur>=0)p.set('node',papers[cur].id);
 if(originalLayout)p.set('layout','original');
 if(cam.scale>1)p.set('camera',[cam.scale,cam.x,cam.y].map(n=>n.toFixed(5)).join(','));
 if(lastFullView)p.set('prior-view',lastFullView);
 return p;
}
function readMap(params){
 const requested=params.get('node');
 grade.value='SA';depth.value='';view.value='cluster';scope.value='all';kind.value='';spot.value='';q.value='';
 if(!params.has('rn-priority')&&(
  (params.has('rn-scope')&&params.get('rn-scope')!=='all')||
  (params.get('rn-type')&&params.get('rn-type')!=='paper')||
  (ids.has(requested)&&!inBand(ids.get(requested),'SA'))
 ))grade.value='all';
 for(const el of [grade,depth,view,scope,kind,spot,q]){
  const val=params.get(el.id);
  if(val!=null&&(!el.options||[...el.options].some(o=>o.value===val)))el.value=val;
 }
 lastFullView=Object.hasOwn(modes,params.get('prior-view'))?params.get('prior-view'):'';
 originalLayout=params.get('layout')==='original';
 resetZoom();
 const camera=(params.get('camera')||'').split(',').map(Number);
 if(camera.length===3&&camera.every(Number.isFinite)&&camera[0]>=1&&camera[0]<=5){
  [cam.scale,cam.x,cam.y]=camera;confine();
 }
 cur=ids.get(requested)??-1;trail=[];
 draw();
}
app=startAtlas({root,$,papers,ids,entry,groupOf,groupNames,shortNames,rated,types,gradeNames,depths,byTitle,date,
 normalize,corpus,connections,reviewHistory,priorityComparison,inBand,tr,zh,create,ext,paint,readMap,mapState,filters,
 current:()=>cur,choose});
const obs=new ResizeObserver(([record])=>{
 const svg=holder.querySelector('svg');
 if(Math.floor(record.contentRect.width)!==lastWidth||svg&&holder.clientHeight!==Number(svg.getAttribute('height')))paint();
});
obs.observe(holder);
document.fonts?.ready.then(paint);
})();
