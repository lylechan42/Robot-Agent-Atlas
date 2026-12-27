"""Recount submission outcomes. Point to a directory with the listed inputs."""
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import sys
import numpy as np


def table(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def binary(rows):
    outcomes = {r['sample']: int(r['success']) for r in rows}
    assert len(outcomes) == len(rows) and set(outcomes.values()) <= {0, 1}
    return outcomes


def paired(label, before, after):
    assert before.keys() == after.keys()
    changes = Counter((before[k], after[k]) for k in before)
    print(label, len(after), 'before', sum(before.values()), 'after', sum(after.values()),
          'gains', changes[0, 1], 'losses', changes[1, 0], 'both', changes[1, 1], 'neither', changes[0, 0])


def rehearsal(root):
    def read(name):
        data = table(root / f'Rehearse-4B-Data_outcomes_{name}-2000.csv')
        result = {}
        for row in data:
            suite = row['suite'].removeprefix('libero_').replace('10', 'long')
            key = f"{suite}-{int(row['task_id']):02d}-{int(row['trial_id']):02d}"
            result[key] = int(row['success'])
        assert len(data) == len(result) == 2000
        return result
    before, after = read('direct'), read('rehearse')
    assert after == binary(table(root / 'RUA-Leaderboards_data_libero_results_rehearse-4b.csv'))
    assert after == binary([json.loads(r) for r in (root / 'rehearse-4b-libero-eval-results_results.jsonl').read_text().splitlines()])
    paired('LIBERO', before, after)
    for suite in ['spatial', 'object', 'goal', 'long']:
        paired(suite, *[{k:v for k,v in p.items() if k.startswith(suite)} for p in (before, after)])


def submission(root, suite, count):
    prefix = 'RUA-Leaderboards_data_' + suite
    items = [json.loads(s) for s in (root / (suite + '-results.jsonl')).read_text().splitlines()]
    pyrua = binary(items)
    assert len(items) == count and pyrua == binary(table(root / (prefix + '_results_pyrua-coder-1-0.csv')))
    progress = [r for r in items if not r['success'] and r['score'] == 1]
    print(suite, sum(pyrua.values()), count, 'mean score', round(sum(r['score'] for r in items)/count, 6))
    print('Full score but failed', len(progress), sorted(Counter(r['end_reason'] for r in progress).items()))
    categories = {r['task']: r.get('difficulty', r.get('dimension')) for r in table(root / (prefix + '_tasks.csv'))}
    groups = defaultdict(dict)
    for k, x in pyrua.items():
        groups[categories[k.rsplit('-', 1)[0]]][k] = x
    if suite == 'robodojo':
        spar = binary(table(root / (prefix + '_results_spar-9b-rl-robodojo.csv')))
        common = spar.keys() & pyrua.keys()
        print('SPAR total',sum(spar.values()),len(spar))
        for name,run in [('SPAR',spar),('PyRUA',pyrua)]:
            print(name, 'outside common support',len(run)-len(common),sum(run[k] for k in run.keys()-common),'successes')
        paired('RoboDojo common IDs, SPAR to PyRUA', *[{k:run[k] for k in common} for run in (spar,pyrua)])
        for key, sub in sorted(groups.items()):
            paired(key, *[{k:run[k] for k in common & sub.keys()} for run in (spar,pyrua)])
    else:
        for key, sub in sorted(groups.items()):
            print(key, sum(sub.values()), len(sub))
        per_task = Counter()
        for k, x in pyrua.items():
            per_task[k.rsplit('-', 1)[0]] += x
        print('Successes per task', sorted(Counter(per_task.values()).items()))
        cases = {r['sample']: r for r in items if r['sample'].startswith('PickDrillTask-')}
        assert len(cases) == 10
        for sample,r in sorted(cases.items()):
            with np.load(root / (sample + '.npz'), allow_pickle=False) as state:
                assert str(state['task']) == 'PickDrillTask'
                assert len(state['scores']) == r['steps'] + 1
                assert float(state['scores'][-1]) == r['score'] == 1 and not r['success']
                print(sample, 'steps', r['steps'], 'first full score at sample', int(np.argmax(state['scores'] == 1)), r['end_reason'])


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    submission(folder, 'robolab', 1200)
    submission(folder, 'robodojo', 2100)
    rehearsal(folder)
