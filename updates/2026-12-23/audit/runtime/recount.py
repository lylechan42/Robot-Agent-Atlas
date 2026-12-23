"""Check published tables and downloadable results. No agent or upstream code runs."""
from collections import defaultdict
from pathlib import Path
from statistics import mean, correlation
import csv
import hashlib
import json
import math
import re
import subprocess
import sys


def rows(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t' if path.suffix == '.tsv' else ','))


def check_inputs(folder):
    for item in rows(Path(__file__).with_name('sources.tsv')):
        raw = (folder / item['file']).read_bytes()
        if hashlib.sha256(raw).hexdigest() != item['sha256']:
            raise ValueError(f"Check publication version for {item['file']}")


def ranks(values):
    positions = defaultdict(list)
    for i, v in enumerate(sorted(values), 1):
        positions[v].append(i)
    return [mean(positions[v]) for v in values]


def rank_checks(folder):
    text = subprocess.check_output(['pdftotext', '-layout', '-f', '15', '-l', '15',
                                    str(folder / 'async.pdf'), '-'], text=True)
    for task, table in zip(('Can', 'Square'), re.split(r'Table [56]:', text)[:2], strict=True):
        # Each measured percentage is followed by its Wilson interval. Skip missing hardware.
        values = []
        for line in table.splitlines():
            numbers = re.findall(r'(?<!\S)(\d+)\s*\[', line)
            if len(numbers) == 3:
                values.append(tuple(map(int, numbers)))
        if len(values) != 9:
            raise ValueError(f'Expected nine measured policies for {task}')
        sync, live, robot = (ranks(col) for col in zip(*values))
        print(task, 'Spearman vs arm, paused / async', len(values),
              *(round(correlation(v, robot), 6) for v in (sync, live)))


def calibration(folder):
    runs = defaultdict(dict)
    for row in rows(folder / 'run_returns.csv'):
        case = runs[row['case_id']]
        if row['run_id'] in case:
            raise ValueError('Duplicate validation run')
        case[row['run_id']] = row
    methods = ['fixed', 'normal', 'iid', 'temporal']
    errors = defaultdict(dict)
    for r in rows(folder / 'case_errors.csv'):
        key, method = r['case_id'], r['method']
        if method in errors[key] or len(runs[key]) != 25:
            raise ValueError(f'Check case or validation split for {key}')
        actual, simulated = (float(r[k + '_mean_pct']) for k in ('real', 'sim'))
        err = abs(actual - simulated)
        # Cross-multiply to cancel the common zero-latency normalization.
        real = mean(float(x['real_return']) for x in runs[key].values())
        replay = mean(float(x[method + '_return']) for x in runs[key].values())
        if not (math.isclose(real * simulated, replay * actual, abs_tol=1e-7)
                and math.isclose(err, float(r['absolute_error_pp']), abs_tol=1e-8)):
            raise ValueError(f'Inconsistent return for {key} / {method}')
        errors[key][method] = err
    if set(runs) != set(errors) or len(runs) != 30:
        raise ValueError('Missing calibration case')
    print('LAGEN paired rows', sum(map(len, runs.values())))
    print('Return error (points)', *methods)
    for task in ('all', 'flappy', 'inverted_pendulum', 'mikasa_intercept_grab_fast'):
        sample = [v for k, v in errors.items() if task == 'all' or k.split('/')[1] == task]
        print(task, len(sample), *(round(mean(t[m] for t in sample), 6) for m in methods))
    delta = [e['temporal'] - e['iid'] for e in errors.values()]
    print('Temporal vs IID, better / tied / worse',
          sum(v < -1e-8 for v in delta), sum(abs(v) <= 1e-8 for v in delta), sum(v > 1e-8 for v in delta))


def worlds(folder):
    chart = (folder / 'lwb-data.js').read_text(encoding='utf-8')
    data, _ = json.JSONDecoder().raw_decode(chart.split('window.LWA = ', 1)[1])
    for who in (False, True, None):
        group = [r for r in data['rows'] if who is None or r['open'] is who]
        print('LiveWorldBench', {False:'closed', True:'open', None:'all'}[who],
              'robot', *map(sum, zip(*(r['dom']['robot'] for r in group))),
              'total', sum(r['k'] for r in group), sum(r['n'] for r in group))
    for k, (hits, n) in data['tempo']['pooled'].items():
        print('Tempo', k, hits, n, round(100 * hits / n, 1))
    for row in data['rows']:
        if row['name'] == 'GPT-6 Astra':
            print(row['name'], row['tier'] or 'standard', row['dom'], row['k'], row['n'])


def desktop(folder):
    text = (folder / 'cua').read_text(encoding='utf-8')
    for mode in ('fastest', 'default'):
        pos = text.index(f'"run_id": "skydive-{mode}"')
        item, _ = json.JSONDecoder().raw_decode(text[text.rindex('{', 0, pos):])
        print('CUA-Speedrun', mode, round(100 * item['performance'], 2), item['time_per_task_sec'])
    print('FlashCUA full pass %', 100 * 37 / 50)
    print('Orin matched reduction %', round(100 * (1 - 313.27 / 333.88), 2))


if __name__ == '__main__':
    root = Path(sys.argv[1])
    check_inputs(root)
    rank_checks(root)
    calibration(root)
    worlds(root)
    desktop(root)
