"""Count paired T6 outcomes in published data, without executing policy code."""
from pathlib import Path
import sys
from collections import Counter
import json


def read_cell(swap):
    filename=f'n100_paired_reach_p42_a{swap}.json'
    data=json.loads(Path(sys.argv[1]).joinpath('probe-'+filename).read_text())
    meta=data['meta']
    assert (meta['phase'],meta['primary'],meta['swap'])==('reach',42,swap)
    outcomes={r['ep_seed']:r['success'] for r in data['per_episode']}
    assert set(outcomes)==set(range(10000,10100)) and len(data['per_episode'])==100
    assert all(type(v) is bool for v in outcomes.values())
    assert sum(outcomes.values())==data['success_rate']
    print(filename, sum(outcomes.values()),len(outcomes))
    return outcomes
a,b=read_cell(42),read_cell(2024)
pairs=Counter((a[k],b[k]) for k in a)
for k in sorted(pairs):
    print(k,pairs[k])
