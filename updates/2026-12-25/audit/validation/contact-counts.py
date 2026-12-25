import csv
from collections import Counter
from math import sqrt
def rows(f):
    with open(f, encoding="utf-8-sig") as inp:
        return list(csv.DictReader(inp))
tasks=set(rows('five_models_per_task.csv')[0])-{'model','engine','total'}
for cond in ('body@1.0','broad@1.0'):
 for kind in ('flagged','control'):
    events=[r for r in rows('narrow_episodes.csv') if r['condition']==cond and r['set']==kind and r['task'] in tasks]
    outcome=Counter((r['recorded'],r['replayed']) for r in events)
    assert len(events)==len({r['episode_id'] for r in events}) and all(r['status']=='ok' for r in events)
    print(cond,kind,len(events),outcome)
    if kind=='flagged':
        full=next(r for r in rows('narrow.csv') if r['scope']=='five_tasks' and r['set']==kind and r['condition']+'@'+r['cap_mps']==cond)
        print('scored',full['S'], '->',int(full['S'])+outcome['F','S']-outcome['S','F'],'/',full['N'])
paired=rows('five_models_vs_real_robot.csv')
for r in rows('five_models_per_task.csv'):
    total=sum(int(r[t]) for t in tasks)
    key='repaired_success' if r['engine']=='repaired' else 'robotwin_success'
    assert total==int(r['total'])==int(next(k[key] for k in paired if k['model']==r['model']))
def rank(col):
    xs=[int(r[col]) for r in paired]
    return [sum((v>x)-(v<x) for x in xs)/2 for v in xs]
for x in ('robotwin_success','repaired_success'):
    a,b=rank(x),rank('real_success')
    print(x, sum(i*j for i,j in zip(a,b))/sqrt(sum(i*i for i in a)*sum(j*j for j in b)))
