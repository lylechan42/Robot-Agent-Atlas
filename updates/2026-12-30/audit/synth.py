"""Read published per-task cells in Table III. No episode-level records are available."""
import sys
from pathlib import Path
from lxml import html

table=html.parse(str(Path(sys.argv[1]))).xpath('//*[@id="S4.T3"]')[0]
tasks={}
for row in table.xpath('.//tr'):
    vals=[' '.join(c.text_content().split()) for c in row.xpath('./td|./th')]
    if len(vals) == 1:
        axis=vals[0].split()[0]
        continue
    if vals[0]=='Suite':
        continue
    suite, stage, *scores=vals
    assert len(scores)==10
    for i, score in enumerate(scores):
        if score!='–':
            assert int(score)%2==0
            tasks.setdefault((axis, suite, i), {})[stage]=int(score)//2
for group in ['Position','Task','All']:
    t=[x for (axis,_,_),x in tasks.items() if group in ('All',axis)]
    print(group,len(t))
    for method in ('Ctrl PPO','Ours (SFT)','Ours (+RL)'):
        z=[x[method] for x in t if x['Original']==0]
        p=[x[method] for x in t if x['Original']>0]
        print(method,'rescues',sum(v>0 for v in z),'of',len(z),'losses',p.count(0),'of',len(p),
              'nonzero',sum(x[method]>0 for x in t),'at least five',sum(x[method]>=5 for x in t))
    print('Ctrl PPO losses',[(k, x['Original']) for k,x in tasks.items() if group in ('All',k[0]) and x['Original']>0 and x['Ctrl PPO']==0])
