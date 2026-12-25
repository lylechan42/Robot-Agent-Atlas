"""Recount two GitHub experiments without importing either project's code.

Pass the extracted rua-harness repository root and the robodive-v3 root.
Only the first project's results/*icml3*.csv files and the second project's
examples/sample_trajectories/*_win.json files are read.
"""
from collections import defaultdict, Counter
import csv
from decimal import Decimal
import json
from pathlib import Path
import sys


def count_layouts(root):
    runs = defaultdict(dict)
    commits = Counter()
    files = sorted((root / 'results').glob('*icml3*.csv'))
    for path in files:
        with path.open(encoding='utf-8', newline='') as source:
            for row in csv.DictReader(source):
                key = row['suite'], row['task'], int(row['episode'])
                run = runs[row['run_id'].removeprefix('icml3_')]
                assert key not in run and row['seed'] == row['episode']
                assert row['llm_calls'] == '0' and row['fresh_env'] == '1'
                assert row['checkpoint_step'] == '60000' and row['success'] in ('0', '1')
                commits[row['code_commit']] += 1
                run[key] = int(row['success'])
    reference = runs['p3d_s0']
    assert len(runs) == 8 and len(reference) == 2105
    assert all(values.keys() == reference.keys() for values in runs.values())
    print(f'{len(files)} CSVs, {sum(commits.values())} trials, {len(runs)} runs of {len(reference)} cases')
    for commit, count in sorted(commits.items()):
        print(f'{count} rows at evaluator revision {commit}')
    for suffix in ('base', 'swap', 'task'):
        keys = [k for k in reference if (k[0].count('_') == 1 if suffix == 'base' else k[0].endswith('_' + suffix))]
        print(f'{suffix} | {len(keys)} cases | {len({k[1] for k in keys})} tasks')
        for name, run in sorted(runs.items()):
            wins = [k for k in keys if run[k]]
            print(f'  {name} | {len(wins)} wins | {len({k[1] for k in wins})} tasks with a win')
        for left, right in [('p3d_s0', 'r1_k50_s0'), ('sent_s0', 'sent_r1_k50_s0'), ('r1_k50_s0', 'sent_r1_k50_s0')]:
            pairs = Counter((runs[left][k], runs[right][k]) for k in keys)
            print(f'  {left} vs {right} | only left {pairs[1, 0]} | only right {pairs[0, 1]} | both {pairs[1, 1]}')
    for name in ('r1_k50_s0', 'sent_r1_k50_s0'):
        for suite in ('libero_spatial_swap', 'libero_object_swap', 'libero_goal_swap'):
            cases = [win for k, win in runs[name].items() if k[0] == suite]
            print(f'{name} | {suite} | {sum(cases)}/{len(cases)}')


def count_gaps(root):
    for path in sorted((root / 'examples/sample_trajectories').glob('*_win.json')):
        sample = json.loads(path.read_text(encoding='utf-8'), parse_float=Decimal)
        events = sample['timeline_events']
        motions = [e for e in events if e['event'] == 'motion']
        for hit in events:
            if hit['event'] != 'inmotion_pre_s1_hit':
                continue
            turn = hit['turn_seq']
            end = max(e['t_end'] for e in motions if e['turn_seq'] == turn - 1)
            start = min(e['t_start'] for e in motions if e['turn_seq'] == turn)
            gap = (start - end) * 1000
            print(f"{path.stem} turn {turn} | selection wait {hit['post_arrival_wait_ms']} ms | motion gap {gap:.1f} ms")


if __name__ == '__main__':
    count_layouts(Path(sys.argv[1]))
    count_gaps(Path(sys.argv[2]))
