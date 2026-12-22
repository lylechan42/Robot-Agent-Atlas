"""Read the authors' public summary tables. No robot, policy or simulation is run."""
from collections import Counter
import csv
import hashlib
import io
from pathlib import Path
from urllib.request import urlopen
import itertools
import statistics
import sys

revision = '71d0f77bb8d87a3032620d667f01a0d6b3d358cf'
base = 'https://huggingface.co/datasets/YuhengSSS/robodojo-22x50-sys2-sys1-eval/resolve/' + revision + '/'
digests = {
    "results/s2_worldscape_A.csv": "d40f2336caf0b27af384a7afc1488627fdb6d6221984653652e2807492611ab1",
    "results/s2_gigabrain_A.csv": "8a390dd3fe8aa9f9ab1c2a66dcdc6bf9009d85e830b3203d3c0060abf42c6a79",
    "results/s2_worldscape_B.csv": "2d78bdcd3730cdb4ed8f770ba5cd36b2b7dfdd5181dfd0ebd3eb69d554ed5397",
    "results/s2_era0_B.csv": "8e3bfbc4b818998de31efd8269d7d7753dc3e1143603fc7b3d8173703fadcc67",
    "results/s2_gigabrain_B.csv": "a76d9a51b3418870d08a844873870607c2cd4b607be9a6b0f759c82f83002e20",
    "results/s2_era0_A.csv": "b1969be16587579d232b44534991ea43ceefc407bdc3aa182ed924ca5a5ca755",
    "results/s2_only.csv": "5adc2e797061af7678df9e5aba86d351e3f17ae7edd458c432e32e9361f57a42",
    "results/s2_walloss_fixed.csv": "35fe01731811c5f952eaa4a70c400f0d1d69520f4cc7ccf1953e74e449dd1bb7",
    "cases/cases_22x50.txt": "05e0f4514f63d4359b47091429891677ccc8f16bb4cb3f44521b278bc5f8c79a"
}

def load(name):
    if len(sys.argv)==2:
        buf = (Path(sys.argv[1]) / name).read_bytes()
    else:
        with urlopen(base + name,timeout=45) as response:
            buf = response.read()
    if hashlib.sha256(buf).hexdigest() != digests[name]:
        raise ValueError('Unexpected contents of '+name)
    return buf.decode('utf-8-sig')

arms=['only','walloss_fixed','era0','gigabrain','worldscape']
case_list=load('cases/cases_22x50.txt').splitlines()
cases=set(case_list)
if len(cases)!=1100 or len(case_list)!=1100:
    raise ValueError('Case panel changed')
scores={}
for arm in arms:
    suffixes=[''] if arm in arms[:2] else ['_A','_B']
    s={}
    for suffix in suffixes:
        for row in csv.DictReader(io.StringIO(load('results/s2_'+arm+suffix+'.csv'))):
            cid=row['case_id']
            val=float(row['normalized_score']) if row['normalized_score'] else None
            if cid in s or int(row['success'])!=int(val==1.0):
                raise ValueError('Ambiguous case '+cid)
            s[cid]=val
    if set(s)!=cases:
        raise ValueError(arm+' incomplete')
    scores[arm]=s

def wins(arm,sample):
    return sum(scores[arm][c]==1 for c in sample)

def fold(cid):
    return int(cid.split('__')[-1][1:]) % 5

common={c for c in cases if all(scores[a][c] is not None for a in arms)}
for a in arms:
    print(a,'N', len(cases),'unscored', sum(v is None for v in scores[a].values()),
          'success',wins(a,cases),'common',wins(a,common),'/',len(common))

def count_selector(sample):
    priorities=list(itertools.permutations(arms))
    totals=Counter()
    tasks={c.split('__')[0] for c in cases}
    for t in sorted(tasks):
        panel={c for c in cases if c.split('__')[0]==t}
        for f in range(5):
            holdout={c for c in panel if fold(c)==f}
            if len(panel)!=50 or len(holdout)!=10:
                raise ValueError('Unexpected split '+t)
            train={a:wins(a,panel-holdout) for a in arms}
            test={a:wins(a,holdout & sample) for a in arms}
            for order in priorities:
                totals[order]+=test[max(order,key=train.get)]
    print('N',len(sample),'task selector',totals[tuple(arms)],'tie range',min(totals.values()),max(totals.values()),
          'median',statistics.median(totals.values()))

count_selector(cases)
count_selector(common)
