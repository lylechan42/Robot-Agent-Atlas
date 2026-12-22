"""Recalculate paired outcomes from the projects' published summaries. No controller is executed."""
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
from decimal import Decimal
import csv, json, math, hashlib, sys
import statistics
from collections import defaultdict
from tempfile import TemporaryDirectory
from urllib.request import urlopen
import shutil

def table(prefix):
 return list(csv.DictReader((D/prefix).read_text(encoding='utf-8-sig').splitlines()))
def simrows(z,prefix):
 return list(csv.DictReader(z.read('AirDive-Evidence/report/'+prefix+'.csv').decode().splitlines()))
def getnum(t,field): return sum(int(x[field]) for x in t)
def compare_airdive():
 z=ZipFile(D/'modax_new_AirDive-evidence.zip')
 assert 'AirDive-Evidence/report/replay/trials.csv' not in ZipFile(D/'modax_old_AirDive-evidence.zip').namelist()
 screen=simrows(z,'replay/screen')
 lifts=[t for t in screen if t['lift_q']]
 def alarms(t):
  current=Decimal(t['lift_q'])
  return current>Decimal('0.18'),abs(current-Decimal(t['grasp_q']))>Decimal('0.09')
 print('starts',len(screen),'lifts',len(lifts),'alarms',Counter(map(alarms,lifts)))
 layouts=simrows(z,'replay/layouts')
 diff={t['layout']:t for t in layouts if t['group']=='diff'}
 assert len(diff)==40 and diff.keys()==set(t['layout'] for t in lifts if len(set(alarms(t)))>1)
 runs=simrows(z,'replay/trials')
 selected={(t['layout'],t['arm']):t for t in runs if t['layout'] in diff}
 assert len(selected)==sum(t['layout'] in diff for t in runs)
 columns=['native','all_predicates','last_predicate','additional_images','retried','reclosed']
 print('arm',*columns,'command class matches','gains','losses')
 for arm in ['original','proprio','sham','visual']:
  pairs=[(selected[k,'original'],selected[k,arm]) for k in diff]
  assert all(all(a[f]==b[f] for f in ('state_class','view_class','lift_class')) for a,b in pairs)
  print(arm,*[getnum([b for a,b in pairs],f) for f in columns],sum(a['command_class']==b['command_class'] for a,b in pairs),sum(a['native']<b['native'] for a,b in pairs),sum(a['native']>b['native'] for a,b in pairs))
 print('eligibility and native',Counter((int(t['remaining'])>=120, selected[i,'original']['native']) for i,t in diff.items()))
 print('matched native outcomes', Counter((diff[k]['initial_held'],diff[k]['wrong_initial'],selected[k,'original']['native'],selected[k,'proprio']['native'],selected[k,'visual']['native']) for k in diff))
 print('failures remaining',Counter(int(t['remaining']) for i,t in diff.items() if selected[i,'original']['native']=='0'))
 cam=simrows(z,'heldout/trials')
 print('heldout',Counter((t['mode'],t['condition']) for t in cam))
 for mode in ['A','V460']:
  rows={(t['layout'],t['condition']):t for t in cam if t['mode']==mode}
  assert len(rows)==48
  success=[i for i in range(1,17) if all(int(rows[str(i),k]['success']) for k in ('band','off'))]
  stable=[i for i in range(1,17) if all(int(rows[str(i),k]['stable']) for k in ('band','off'))]
  print('mask pair results',mode,len(success),len(stable),getnum(rows.values(),'views'),success,stable)
def compare_kitty():
 d=[]
 for v in ['old','new']:
  cases=table('Kitty_'+v+'_cases.csv')
  print('Kitty',v,Counter((t['level'],t['safe_success'],t['violation']) for t in cases))
  rows={(t['task'],t['state']):t for t in cases if t['level']=='L2'}
  assert len(rows)==sum(t['level']=='L2' for t in cases)==200
  d.append(rows)
 old,new=d
 assert old.keys()==new.keys()
 s=lambda t:sum(r['safe_success']=='True' for r in t)
 for task in sorted({k[0] for k in old}):
  pairs=[(old[k],new[k]) for k in old if k[0]==task]
  if any(a!=b for a,b in pairs):
   print(task,s(a for a,b in pairs),s(b for a,b in pairs),'gains',[b['state'] for a,b in pairs if a['safe_success']<b['safe_success']],'losses',[b['state'] for a,b in pairs if a['safe_success']>b['safe_success']],'new violations',[b['state'] for a,b in pairs if a['violation']<b['violation']])
 print('L2 transitions',Counter((old[k]['safe_success'],new[k]['safe_success']) for k in old))
def compare_ana():
 m=json.loads((D/'AnAQ_new_quad_calibration_probe.json').read_text())['markers']
 for p,q in [('predicted_pixel_offline','observed_centroid_pixel'),('scorer_only_center_m','base_point_m')]:
  print('Embodive',p,len(m),math.sqrt(sum(math.dist(r[p],r[q])**2 for r in m)/len(m)))

def rows(name):
 return [json.loads(t) for t in (D/('SII-Zhang_new_'+name+'.jsonl')).read_text().splitlines()]
def compare_dojo():
 groups=defaultdict(dict)
 for r in rows('dojo-replays'):
  rec=groups[r['task'],r['episode']]
  k=r['physics'],r['control']
  assert k not in rec
  rec[k]=r
 assert len(groups)==108
 assert all(len(v)==4 and len({(r['command_sha256'],r['frames']) for r in v.values()})==1 for v in groups.values())
 print('RoboDojo paired IDs',len(groups),'frames',sum(r['frames'] for v in groups.values() for r in v.values()))
 for task in sorted({t for t,i in groups}):
  for phys in ('baseline','reference'):
   pairs=[(g[phys,phys],g[phys,'hardware']) for (t,i),g in groups.items() if task==t]
   print(task,phys,'→ H',len(pairs),*[sum(r['success'] for r in k) for k in zip(*pairs)],'wins',sum(b['success']>a['success'] for a,b in pairs),'losses',sum(b['success']<a['success'] for a,b in pairs),'median peak force',*[round(statistics.median(r['peak_normal_N'] for r in k),2) for k in zip(*pairs)])
def compare_libero():
 groups=defaultdict(dict)
 for r in rows('panda'):
  if r['origin']!='recorded_xml':continue
  group=groups[r['suite'],r['task'],r['episode']]
  k='baseline' if not r['hardware'] else 'hardware' if r['finger_target_mm_s']<=50.0001 else 'fast'
  assert k not in group,k
  group[k]=r
 assert len(groups)==130
 assert all(len({(r['action_hash'],r['start_hash'],r['steps']) for r in v.values()})==1 for v in groups.values())
 print('LIBERO',len(groups),'success B/H',*[sum(g[m]['final'] for g in groups.values()) for m in ('baseline','hardware')])
 tri={}
 for r in rows('panda-timing'):
  key=r['suite'],r['task'],r['episode']
  assert key not in tri
  g=groups[key]
  assert all(r['source_action_hash']==s['action_hash'] and r['start_hash']==s['start_hash'] and r['source_steps']==s['steps'] for s in g.values())
  tri[key]=[g['baseline'],g['hardware'],r]
 assert len(tri)==30
 print('LIBERO short B/H/H+wait',len(tri),'final',*[sum(x['final'] for x in g) for g in zip(*tri.values())],'steps',*[sum(x['steps'] for x in g) for g in zip(*tri.values())],'wins',sum(b['final']>a['final'] for _,a,b in tri.values()),'losses',sum(b['final']<a['final'] for _,a,b in tri.values()))
def compare_tron():
 groups=defaultdict(dict)
 with (D/'Tron2_27b_trials.csv').open() as f:
  for r in csv.DictReader(f):
   g=groups[r['round'],r['layout'],r['task']]
   assert r['mode'] not in g
   g[r['mode']]=r
 assert len(groups)==18 and all(len(g)==3 for g in groups.values())
 valid=[g for g in groups.values() if all(r['success']=='1' for r in g.values())]
 assert len(valid)==17 and all((r['included']=='1')==(g in valid) for g in groups.values() for r in g.values())
 print('TRON2 valid triples',len(valid),'| successes | tool | MoveL | motion | policy | reply')
 for mode in ['serial','duplex','full']:
  print(mode,sum(int(g[mode]['success']) for g in groups.values()),*[round(statistics.mean(float(g[mode][f]) for g in valid),4) for f in ('measure_s','first_move_s','first_motion_s','policy_s','reply_s')])

INPUTS = {
  "modax_new_AirDive-evidence.zip": [
    "https://raw.githubusercontent.com/modaxiansheng/AirDive/9d578b06dc71a34140c32081778974a01845eb3c/docs/paper/AirDive-evidence.zip",
    "fa2e96347d9c7230a166cccfc603a7254005feb82273efb9470e9228b7c7eb9b"
  ],
  "modax_old_AirDive-evidence.zip": [
    "https://raw.githubusercontent.com/modaxiansheng/AirDive/171202d10383ad1a0b21bcd45999bbae59728682/docs/paper/AirDive-evidence.zip",
    "9423525583d89254d259cd41fa5b4bfbaafd4e709ce703c8851ab970acf2acff"
  ],
  "Kitty_new_cases.csv": [
    "https://raw.githubusercontent.com/Kitty051201/aspire-rsi/7c6e3678e2f79123e7fb0c4219d4aa02d1944464/results/cases.csv",
    "2788421e648f3d868c8cbf2d584791c6197ec26cff8e9d40a6dfe0cad7f74b8f"
  ],
  "Kitty_old_cases.csv": [
    "https://raw.githubusercontent.com/Kitty051201/aspire-rsi/2727ff79f5d5b7d3959228c9299f6d031fb50a0f/results/cases.csv",
    "7fe84e50310755b6645b29f5e441fdda45e9b02cf985b3c8a64c714bbfa4009b"
  ],
  "AnAQ_new_quad_calibration_probe.json": [
    "https://raw.githubusercontent.com/AnAQwQ/Embodive/25d35b15d09f569854653fb6b7432ac92171c84b/evidence/r32_quad_calibration_v2/quad_calibration_probe.json",
    "54d7eed9677d01b145085e9a641bbfbe38fce0febbee15d03b7c526cf1e94104"
  ],
  "SII-Zhang_new_dojo-replays.jsonl": [
    "https://raw.githubusercontent.com/SII-ZhangYiFei/embodied-bench-mujoco/b4d43ef397face98e6df2a878b9828d5a8d92ec1/docs/physics/calibration/dojo-replays.jsonl",
    "9463c24ab6c46396246bdc18ff7c08a7eaf7a89babce95d7c4fab03279a6de79"
  ],
  "SII-Zhang_new_panda.jsonl": [
    "https://raw.githubusercontent.com/SII-ZhangYiFei/embodied-bench-mujoco/b4d43ef397face98e6df2a878b9828d5a8d92ec1/docs/physics/calibration/panda.jsonl",
    "e2a145e7a24b32226be90fcf9df2ed54743c0a4830094ca3902e018057b03a2f"
  ],
  "SII-Zhang_new_panda-timing.jsonl": [
    "https://raw.githubusercontent.com/SII-ZhangYiFei/embodied-bench-mujoco/b4d43ef397face98e6df2a878b9828d5a8d92ec1/docs/physics/calibration/panda-timing.jsonl",
    "73e13825d17185c5c95fb53928f50d664f557f298ff89c136e9733e998314233"
  ],
  "Tron2_27b_trials.csv": [
    "https://raw.githubusercontent.com/zengxiong111/Fast-RUA-Duplex-TRON2/a567d64e00ec72e64e3ced2e6900d31834d4d634/benchmarks/27b/trials.csv",
    "eb72e0d2df2f9b8cc83f0493e190e839f08bd3b9642ffe9edc7a3ebfe43713d8"
  ]
}

def prepare(directory, fetch):
    for name, (url, digest) in INPUTS.items():
        target = directory / name
        if fetch:
            with urlopen(url, timeout=120) as stream, target.open('xb') as out:
                shutil.copyfileobj(stream, out)
        if hashlib.sha256(target.read_bytes()).hexdigest() != digest:
            raise ValueError(f'File differs from reviewed source: {name}')

if __name__ == '__main__':
    # Default: fetch fixed public inputs in a temporary directory.
    # Optional: the path to an existing folder holding those nine files.
    if len(sys.argv)>2 or not __debug__:
        raise SystemExit('Usage: python3 verify-github.py [input_directory], without -O')
    with TemporaryDirectory() as tmp:
        D = Path(sys.argv[1]) if len(sys.argv)==2 else Path(tmp)
        prepare(D,len(sys.argv)==1)
        compare_airdive()
        compare_kitty()
        compare_ana()
        compare_dojo()
        compare_libero()
        compare_tron()
