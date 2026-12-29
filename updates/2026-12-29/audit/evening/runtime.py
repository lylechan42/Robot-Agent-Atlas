"""Recount public project tables and paired records. Pass the directory of pinned inputs."""
import csv
import hashlib
import io
import json
from pathlib import Path
import statistics
import sys

def read(source):
    data = (Path(sys.argv[1]) / source['file']).read_bytes()
    if hashlib.sha256(data).hexdigest() != source['sha256']:
        raise ValueError(f"Unexpected content at {source['url']}")
    return data.decode()

with Path(__file__).with_name('runtime-inputs.tsv').open() as f:
    content = {s['file']: read(s) for s in csv.DictReader(f, delimiter='\t')}

# Only the last table combines the generalization variants.
def actbridge(text):
    rows = text.split('## ')[-1].splitlines()
    result = {}
    for line in rows:
        if line.startswith('| <nobr>'):
            _, task, sr, score, *_ = line.split('|')
            if score.strip():
                result[task.strip().removeprefix('<nobr>').removesuffix('</nobr>')] = float(score)
    return result

a, b = [actbridge(content[k]) for k in ('act10.md', 'act13.md')]
assert len(a) == 34 and a.keys() == b.keys()
d = {k: b[k] - a[k] for k in a}
print('ActBridge seed 0, v1.0 to v1.3, task means, 50 episodes each')
print('tasks',len(d),'lost >9',sum(x < -9 for x in d.values()),'gained >9',sum(x > 9 for x in d.values()),'mean delta',round(statistics.mean(d.values()),2))
print('largest changes',[(k,round(d[k],2)) for k in sorted(d,key=lambda k:abs(d[k]),reverse=True)[:4]])

# Compare with the accelerated Fast-RUA control. Ratios use shared successes or all costs as labeled.
trials=list(csv.DictReader(io.StringIO(content['inststarts.csv'])))
streams = {(int(r['stream']), int(r['visit'])) for r in trials if int(r['visit'])}
assert len(trials) == 512 and len(streams) == 144
print('Instant-RUA, Fast-RUA star to Instant, seconds')
for name, cohort in [('prepared',lambda v:v==0),('online',lambda v:v>0),('first',lambda v:v==1),('returns',lambda v:v>1)]:
    rows=[r for r in trials if cohort(int(r['visit']))]
    paired=[r for r in rows if r['star_ok']==r['ours_ok']=='1']
    solved=[sum(int(r[m+'_ok']) for r in rows) for m in ('star','ours')]
    cost=[sum(float(r[m+'_seconds']) for r in rows)/s for m,s in zip(('star','ours'),solved)]
    avg=[statistics.mean(float(r[m+'_seconds']) for r in paired) for m in ('star','ours')]
    no_query=sum(r['ours_calls']=='0' and r['ours_ok']=='1' for r in rows)
    print(name, len(rows),'successes',solved,'no model calls on',no_query,'Instant successes','shared',len(paired),'shared mean',[round(t,2) for t in avg], 'speed ratio',round(avg[0]/avg[1],2),'seconds per success',[round(t,2) for t in cost], 'cost ratio',round(cost[0]/cost[1],2))

# These summaries expose the keys of all runs, but only aggregate outcomes.
print('RoboDive v4, matched manifests and reported arm totals')
for n, names in [(339,['ctrl','phaseA']), (96,['ctrl','guard_only','phaseA','guard_router'])]:
    keys=[]
    for name in names:
        a=json.loads(content[f'{n}_{name}.json'])
        keys.append({tuple(r) for r in a['episode_keys']})
        assert len(keys[-1]) == len(a['episode_keys']) == a['episodes']
        print(n,name,len(keys[-1]),'successes',a['success_count'],'mean wall',round(a['mean_wall_s'],2),'s')
    print('common keys',len(set.intersection(*keys)), 'union',len(set.union(*keys)))
