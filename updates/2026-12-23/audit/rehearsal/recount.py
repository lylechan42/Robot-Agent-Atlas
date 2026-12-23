"""Recount public inputs saved locally using the filenames in sources.tsv.

Run with Python 3.10+ and Poppler's pdftotext. No upstream code is executed.
"""
import csv
import gzip
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path


def load(root, name):
    return json.loads((root / name).read_bytes())


def sets(root):
    def cases(name):
        rows = load(root, f'rsi_libero_{name}.json')
        if name.startswith('max'):
            keys = [r['case_id'] for r in rows]
        else:
            keys = [(r['suite'], r['task'], r['init']) for r in rows]
        if len(set(keys)) != len(keys):
            raise ValueError(f'Duplicate key in {name}')
        return set(keys)

    n1 = n2 = 0
    for dev, first, second in [('max100', ['max100b', 'max100c'], 'max_lite_rest500'),
                               ('pro80', ['pro_test160'], 'pro_test160b'),
                               ('plus112', ['plus_test280'], 'plus_test280b')]:
        a, b, c = cases(dev), set(), cases(second)
        for name in first:
            extra = cases(name)
            if extra & b:
                raise ValueError(f'Duplicate first-round key in {name}')
            b.update(extra)
        n1 += len(b)
        n2 += len(c)
        print(dev, 'development / R1 / R2', len(a), len(b), len(c),
              'overlap dev-R1 / dev-R2 / R1-R2', len(a & b), len(a & c), len(b & c))
    print('RUA-RSI scheduled first / second / both', n1, n2, n1 + n2)


def table(root):
    text = subprocess.check_output(
        ['pdftotext', '-layout', str(root / '2612.35592v1.pdf'), '-'],
        text=True, encoding='utf-8')
    part = text.split('Table 6 Task-level')[-1].split('Average over all 228 tasks')[0]
    values = re.findall(r'((?:[ \t]+(?:0|20|40|60|80|100)){5})[ \t]*$', part, re.M)
    rows = [tuple(map(int, row.split())) for row in values]
    if len(rows) != 228:
        raise ValueError('Check PDF revision and Table 6 layout')
    print('Table 6 SFT / 16 / 64 / 256 / 1024 tasks')
    print('successful trials of 1140', *(sum(col) // 20 for col in zip(*rows)))
    for i, j in [(0, 4), (3, 4)]:
        print(f'columns {i} to {j} higher / equal / lower',
              *(sum((r[j] > r[i]) - (r[j] < r[i]) == k for r in rows) for k in (1, 0, -1)))


def catalogs(root):
    for name in ['pear-libero', 'ora']:
        with gzip.open(root / f'oar_{name}.gz') as handle:
            rows = [json.loads(line) for line in handle]
        print(name, 'records / unique IDs', len(rows), len({r['episode_id'] for r in rows}))
        print('scope and outcome', sorted(Counter((r['recording_scope'], r['outcome']) for r in rows).items()))
        if name == 'pear-libero':
            print('responses / parsed / acted',
                  *(sum(r[key] for r in rows) for key in ('responses', 'parsed_actions', 'executed_actions')))
            print('without any executed step', sum(r['executed_actions'] == 0 for r in rows))


def events(root):
    for tag in ['base', 'none']:
        rows = [r for part in ('gl', 'so')
                for r in load(root, f'ep_20261222T0457Z-gen-plus-{part}_passk.json')
                if r['mode'] == tag]
        print('Duplex C2', tag, 'scenario rows / trials / successes',
              *(sum(r[key] for r in rows) for key in ('scenarios', 'episodes', 'success')))
    rows = load(root, 'c2_20261222T1351Z-dataset_dataset_rda_libero-events_episodes.json')
    for tag in ('original', 'base', 'none'):
        part = [r for r in rows if r['source'] == tag]
        print(tag, 'training episodes / frames', len(part), sum(r['frames'] for r in part))
        if tag == 'none':
            print('event absent / at start / inside',
                  sum(r['event_frame'] is None for r in part),
                  sum(r['event_frame'] == 0 for r in part),
                  sum(0 < (r['event_frame'] or 0) < r['frames'] for r in part))


def case(root):
    # The second line contains an assignment of literal JSON. Never run the script.
    line = (root / 'pd_case.js').read_text(encoding='utf-8').splitlines()[1]
    row = json.loads(line.split(' = ', 1)[1].rstrip(';'))
    print('Robota-PD single example', row['suite'], row['taskId'], row['trial'])
    for model in row['models']:
        tokens = sum(turn['cot'] for turn in model['turns'])
        if tokens != model['cotTotal']:
            raise ValueError('Token sum differs from the recorded total')
        print(model['key'], 'turns / thinking tokens / steps / success',
              len(model['turns']), tokens, model['steps'], model['success'])


def main(root):
    with Path(__file__).with_name('sources.tsv').open(encoding='utf-8') as file:
        for r in csv.DictReader(file, delimiter='\t'):
            if hashlib.sha256((root / r['file']).read_bytes()).hexdigest() != r['sha256']:
                raise ValueError('Unexpected revision of ' + r['file'])
    for check in [sets, table, catalogs, events, case]:
        check(root)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
