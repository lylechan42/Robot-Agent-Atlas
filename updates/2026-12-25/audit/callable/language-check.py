"""Recount published outcomes from two CSVs. These are simulations recorded by the authors."""
from pathlib import Path
import sys
import csv
import collections
for name in ['pi05','gr00t_n17_official']:
 with Path(sys.argv[1]).joinpath(name+'.csv').open() as f:
  cond=collections.defaultdict(dict)
  for r in csv.DictReader(f):
   assert r['g'] not in cond[r['cond']]
   cond[r['cond']][r['g']]=r
  for k,rows in cond.items():
   assert rows.keys()==cond['none/original'].keys() and len(rows)==200
   print(name,k,'n',len(rows),'nonstart',sum(int(r['non_start']) for r in rows.values()),'any',sum(r['outcome']!='none' for r in rows.values()),'designated',sum(r['outcome']==r['task'] for r in rows.values()),'contact',sum(bool(r['first_contact']) for r in rows.values()))
  if 'none/other_task' in cond:
   print('Success on newly requested task under Other-task and Empty respectively',collections.Counter((r['outcome']==r['named_task'],cond['none/empty'][g]['outcome']==r['named_task']) for g,r in cond['none/other_task'].items()))
