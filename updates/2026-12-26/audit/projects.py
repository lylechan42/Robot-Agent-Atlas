"""Recount the pinned Fast-RUA supplement and AllenAI reproduction report.
Supply a directory containing closed.json, episodes.json and robodojo.md.
No robot model, third-party code or simulator is executed.
"""
from collections import defaultdict
import json
from pathlib import Path
import re
from statistics import mean
import sys


directory = Path(sys.argv[1])
runs = json.loads((directory / 'closed.json').read_text(encoding='utf-8'))
baseline = [r for r in json.loads((directory / 'episodes.json').read_text(encoding='utf-8'))
            if r['mode'] == 'B0' and r['group'] == 'C']
assert len(runs) == 36 and len(baseline) == 6
arms = defaultdict(list)
for row in runs:
    arms[row['model'], row['mode']].append(row)
assert len(arms) == 6
for key, group in sorted(arms.items()):
    assert len(group) == len(baseline)
    for row, ref in zip(group, baseline):
        assert all(row[k] == ref[k] for k in ('seed', 'step_limit', 'task', 'images', 'instruction'))
        assert row['replay']['success'] == row['success']
        assert len(row['receipts']) == 1
    print(*key, 'successes', sum(r['success'] for r in group),
          'mean steps', round(mean(r['step'] for r in group), 2),
          'episodes with hits', [r['i'] + 1 for r in group if r['memory']['hits']])
print('Historical B0 C', sum(r['success'] for r in baseline),
      'mean steps', round(mean(r['step'] for r in baseline), 2))
print('Total steps', sum(r['step'] for r in runs))
print('Absolute yaw offset above 30 degrees', sum(abs(r['receipts'][0]['dyaw']) > 30 for r in runs))
print('Full images', sum(r['memory']['crop'] == 'full' for r in runs))
for key in ('learned', 'hits', 'auto', 'reads'):
    print(key, sum(r['memory'][key] for r in runs))

report = (directory / 'robodojo.md').read_text(encoding='utf-8')
before, _, _ = report.partition('**Average**')
rows = re.findall(r'^\| [A-Za-z-]+ \| ([\d.]+) / ([\d.]+)% \| ([\d.]+) / ([\d.]+)% \| .*?(\d+) ep', before, re.M)
assert len(rows) == 5
score, success, paper_score, paper_success, episodes = zip(*rows)
print('AllenAI scored episode counts by dimension', *episodes, 'total', sum(map(int, episodes)))
print('Reproduction score, SR, paper score, SR from rounded dimension means',
      *(round(mean(map(float, values)), 2) for values in (score, success, paper_score, paper_success)))
