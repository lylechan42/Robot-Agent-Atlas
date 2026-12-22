"""Recount public records downloaded per github-inputs.tsv. No simulator or policy is run."""
import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path
from statistics import median
from urllib.request import urlopen

def load(name):
    path=Path(__file__).with_name("github-inputs.tsv")
    with path.open(encoding="utf-8-sig") as f:
        item=next(i for i in csv.DictReader(f,delimiter="\t") if i["name"]==name)
    data=path.parent/"data"/item["file"]
    if data.exists():
        payload=data.read_bytes()
    else:
        payload=urlopen(item["url"],timeout=60).read()
    if hashlib.sha256(payload).hexdigest()!=item["sha256"]:
        raise ValueError(f"{name} digest mismatch")
    if name.endswith(".gz"):payload=gzip.decompress(payload)
    if name.endswith('.js'):return payload.decode()
    if name.endswith(".csv"):return list(csv.DictReader(payload.decode().splitlines()))
    if name.endswith(".jsonl"):return [json.loads(v) for v in payload.splitlines()]
    return json.loads(payload)

# Keep the same task, instruction, colour cue and initial robot state together.
series=load("pm-main.gz")
by_key={}
for method, rows in series.items():
    keys={(i['layout'],i['pair'],i['init'],i['question'],i['tint'],i['goal']):i for i in rows}
    assert len(keys)==len(rows)==256 and len({k[0] for k in keys})==32
    assert all(not i['ok'] or i['elapsed']<=12000 for i in rows)
    by_key[method]=keys
    print("Qwen4",method,"success, held for 50 checks, wrong object lifted",sum(i['ok'] for i in rows),sum(i['ok'] and i['held']==50 for i in rows),sum(i['wrong_lift'] for i in rows))
a=by_key['locked']
for method in ['old','wait']:
    b=by_key[method]
    assert a.keys()==b.keys()
    matches=Counter((a[k]['ok'],b[k]['ok']) for k in a)
    ratios=[a[k]['elapsed']/b[k]['elapsed'] for k in a if a[k]['ok'] and b[k]['ok']]
    print("Qwen4 locked over",method,"gains, losses, both, median paired time ratio",matches[True,False],matches[False,True],len(ratios),round(median(ratios),3))

rows=load('libero90-pairs.csv')
assert len({r['task_index'] for r in rows})==len(rows)==90 and all(r['same_start']=='1' for r in rows)
for name,cond in [('All',lambda r:True),('First block',lambda r:r['initial_block']=='1'),('No extra reads',lambda r:r['base_reads']==r['expanded_reads']=='0')]:
    sub=[r for r in rows if cond(r)]
    print("AirDive",name,len(sub),"base, expanded, losses, same commands, expanded closed place",sum(int(r['base_success']) for r in sub),sum(int(r['expanded_success']) for r in sub),sum(r['base_success']>r['expanded_success'] for r in sub),sum(int(r['same_commands']) for r in sub),sum(int(r['expanded_closed_place']) for r in sub))

runs=load('gpt-astra-20261220.json')['attempts']
replays=load('astra-replay-20261221.json')
assert len(runs)==len(replays)==12
assert {z['index'] for z in replays}==set(range(12))
assert all(z['results']['point']==z['results']['label'] and z['results']['point']['success']==runs[z['index']]['success'] for z in replays)
turns=[v for r in runs for v in r['turns']]
print('SkydivetoLab Astra',len(runs),'successes, matching clicks, total',sum(i['success'] for i in runs),sum(i['hit']==i['label'] for i in turns),len(turns))

rows=load('blind_eval_fragile_summary.json')['episodes']
keys=lambda cond:{(r['task_name'],r['variant'],r['seed']) for r in rows if r['condition']==cond}
assert len(rows)==12 and len(keys('no_exp'))==6 and keys('no_exp')==keys('with_exp')
for c in ['no_exp','with_exp']:
    part=[r for r in rows if r['condition']==c]
    print('RUA Sim Cockpit',c,'successes, peak force at/above limit, macro calls',sum(r['physical_success'] for r in part),sum(r['peak_squeeze_n']>=r['crush_limit_n'] for r in part),sum(r['macro_calls'] for r in part))

rows=load('reset-v3.jsonl')
rejects={(r['suite'],r['task'],int(i)) for r in rows for i in r['rejected']}
assert len(rows)==len({(r['suite'],r['task']) for r in rows})==610
assert all(r['accepted']+len(r['rejected'])==r['requested']==50 for r in rows)
for prefix in ['pro_','libero_']:
    sub=[r for r in rows if r['suite'].startswith(prefix)]
    print('Embodied Bench',prefix,'requested, accepted, accepted with upstream literal disagreement',sum(r['requested'] for r in sub),sum(r['accepted'] for r in sub),sum(len(set(r['literal_failed_episodes'])-set(map(int,r['rejected']))) for r in sub))
rec=load('recovery.jsonl')
assert {(r['suite'],r['task'],i) for r in rec for i in r['episodes']}==rejects
print('Vertical-only rejection categories',Counter(k for r in rec for k,v in r['verdict'].items() for _ in v))

a=load('audit.json')
for key in ['full','nocontact']:
    events=a[key]['events']
    def intervals(typ):
        return {(finger,t) for finger,items in events.items() for start,end in items[typ] for t in range(start,end+1)}
    truth=intervals('source')
    for typ,field in [('sim','metrics'),('object','object_contact_metrics')]:
        pred=intervals(typ)
        f1=2*len(pred & truth)/(len(pred)+len(truth))
        if key=='nocontact':assert abs(f1-a[key][field]['f1'])<1e-7
        print('C17',key,typ,'inclusive-interval versus summary counts (F1, positives), carried frames',round(f1,4),len(pred),round(a[key][field]['f1'],4),a[key][field]['contact_frames'],[a[key]['metrics'][f'cup{n}_carried'] for n in [1,2]])
trials=load('perturbation.csv')
print('C17 fixed control sweep failures',sum(i['success']=='0' for i in trials),'of',len(trials))

paired=load("evaluation.csv")
labels={}
for method in ['script','center']:
    obs=[r for r in paired if r['source']==method]
    labels[method]={(r['fit'],r['task'],r['seed'],r['ball_x'],r['ball_y'],r['goal_x'],r['goal_y']):r for r in obs}
    assert len(obs)==len(labels[method])==500 and len({r['fit'] for r in obs})==5
    print('Meta-World Basketball v3',method,'any hit, passage, clean passage, final hit',*[sum(int(r[k]) for r in obs) for k in ['success','through','clean','end']])
assert labels['script'].keys()==labels['center'].keys()
both=[(r,labels['center'][k]) for k,r in labels['script'].items() if r['success']==labels['center'][k]['success']=='1']
print('Both credited, higher original 500-step return',len(both),sum(float(a['total'])>float(b['total']) for a,b in both))
records=[r for r in load('results.csv') if r['run']=='main' and r['horizon']=='100']
print("Emulated v2, TD-MPC2 deterministic, N, final step, passages",*[sum(int(r[k]) for r in records) for k in ['episodes','final_step','passages_400hz']])

realtime=load('iccv_realtime_preempt.json')['episodes']
assert len({(r['method'],r['task'],r['seed']) for r in realtime})==len(realtime)==60
for method in sorted({r['method'] for r in realtime}):
    part=[r for r in realtime if r['method']==method]
    assert len(part)==15 and all(not r['robotd_lockstep'] for r in part)
    print('GlideRUA 250Hz',method,'RT1/RT2/RT3, replacements, stops',*[sum(r['official_success'] for r in part if r['task']==task) for task in ['RT-1','RT-2','RT-3']],sum(r['preempt_replaced'] for r in part),sum(r['preempt_stopped'] for r in part))

# Published JS files are data only. Parse JSON literals without running them.
def series_json(name):
    source=load(name)
    prefix='RSD_DATA.'+name.removesuffix('.js')+' = '
    result,stop=json.JSONDecoder().raw_decode(source.split(prefix,1)[1])
    return result
steps=series_json('cot_training.js')['tokens']
assert len(steps)==40
print('Robota-SD Fast, average of the first and last five step means',sum(steps[:5])/5,sum(steps[-5:])/5)
study=series_json('case.js')
for m in study['models']:
    assert sum(t['cot'] for t in m['turns'])==m['cotTotal']
    print('Robota-SD case',study['taskId'],study['trial'],m['key'],'reasoning tokens, control steps, success',m['cotTotal'],m['steps'],m['success'])
curves=series_json('curves.js')
print('Robota-SD Lite, teacher and student end coordinates, sum in H100 GPU hours',curves['teacher']['x'][-1],curves['student2']['x'][-1],round(1000*(curves['teacher']['x'][-1]+curves['student2']['x'][-1]),2))
