"""Run python3 calls.py DIRECTORY containing the pinned inputs listed in call-inputs.tsv."""
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

root = Path(sys.argv[1])
for row in csv.DictReader((Path(__file__).with_name('call-inputs.tsv')).open(),delimiter='\t'):
    if hashlib.sha256((root / row['input_name']).read_bytes()).hexdigest() != row['sha256']:
        raise ValueError(row['input_name'])

def rows(name):
    with (root / name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def read(name):
    return json.loads((root / name).read_bytes())

aubo = 'aubo-rua-mujoco-bench-'
cases = rows(aubo+'benchmark_release_stage3_cases.csv')
print('RUA-FactoryBench scripted unique starts, passes',len({(x['code'],x['layout'],x['seed']) for x in cases}),sum(x['passed']=='True' for x in cases))
cells = rows(aubo+'docs_paired-results_recovery-cells.csv')
print('Distinct conditions',len({(x['variant'],x['mode'],x['clock']) for x in cells}))
print('Paired baseline and new',Counter((x['base_passed'],x['new_passed']) for x in cells))
print('Changed cells',Counter(x['variant'] for x in cells if x['base_passed']!=x['new_passed']))
print('Credited jam stop',Counter(x['new_stop_actor'] for x in cells if x['variant']=='jam' and x['new_passed']=='True'))
a = read(aubo+'docs_paired-results_recovery.json')
print('Restart proposed, beneficial, selected action',Counter(('press_start' in x['candidates'],'press_start' in x['positive'],x['selected']) for x in a['interventions']))
print('One-step starts by input',Counter(k for x in a['single_action']['cases'] for k,v in x['actions'].items() if v['started']))
stats=[]
for line in (root/'S2Ctrl-README.md').read_text().splitlines():
    if '| 2,000 |' in line and line.startswith('| **'):
        parts=[s.strip(' *%') for s in line.split('|')]
        stats.append([round(float(parts[j].strip('*%'))*20) for j in (3,4)]+[int(x) for x in parts[7].split('/')])
d,m,r,h = map(sum,zip(*stats))
print('S²Ctrl table only, groups, direct, steered, intervened gains and losses, other net',len(stats),d,m,r,h,m-d-(r-h))
a=read('SGR-WAM-results_guarded.json')
probes={k:v for k,v in a['probes'].items() if not k.endswith('/normal') and all(s['empty'] for s in v.values())}
print('SGR-WAM probe groups, paired',len(a['probes']),len(probes))
for key in ('full','ungated','chunk'):
    print(key,'ever and final',sum(v[key]['picked'] for v in probes.values()),sum(v[key]['final_sustained_lift_m'] >= 0.03 for v in probes.values()))
for held in (False,True):
    trials=[r for name,group in a['native'].items() if (name=='swap_T')==held for r in group]
    print('Held out',held,'success count and trials',sum(x['success'] for x in trials),len(trials))
bench=read('drua-data.json')['benchmarks'][0]
for g in bench['gens']:
    print('DRUA RoboCasa, generation and acceptance',g['gen'],g['accepted'])
    for k,row in g['sets'].items():
        vals=list(row['tasks'].values())
        print(k,len(vals),'nonzero',sum(x>0 for x in vals),'mean',sum(vals)/len(vals))
print('Retest aggregate only',bench['retest'])
