"""Recount DeployBench's public YAM-5 preview, without importing any benchmark code.

Supply index.html to check the original inputs. With no arguments, recompute from the
55 compact cells, with each triple in seed order 0,1,3. The score calculation uses
published timeout constants as a sensitivity check, NOT per-run expert receipts.
"""
import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from html.parser import HTMLParser
from itertools import product
import json
from pathlib import Path
from statistics import mean, median

# design.py L79–94 @ ec655214f8. Reference ticks in this table only set timeouts.
TICKS = {'ArtichokeLoading-v0': (1871, 1959, 1915), 'BoxPacking-v0': (926, 926, 925),
         'ScrewSorting-v0': (1383, 1392, 1102), 'CamshaftTending-v0': (2022, 2022, 2022),
         'BoxFolding-v0': (655, 649, 651)}
TARGETS = dict(zip(TICKS, [10, 12, 9, 10, 1], strict=True))
SEEDS = (0, 1, 3)
CELLS = Path(__file__).with_name('deploybench-cells.tsv')


class Trials(HTMLParser):
    def __init__(self):
        super().__init__()
        self.take = False
        self.parts = []

    def handle_starttag(self, tag, attrs):
        self.take = tag == 'script' and dict(attrs).get('id') == 'trials'

    def handle_data(self, text):
        if self.take:
            self.parts.append(text)

    def handle_endtag(self, tag):
        self.take = False


def parse(page):
    data = Trials()
    data.feed(page.read_text(encoding='utf-8'))
    body = ''.join(data.parts)
    if sha256(body.encode()).hexdigest() != '4b91d185eb4b888dc9f3c23eb95f23809c07afa17b295e8cf70dea28d5009356':
        raise ValueError('The published replay table changed. Check it as a separate revision.')
    rows = {}
    for r in json.loads(body):
        task = r['task']
        key = r['model'], task, r['seed']
        assert key not in rows and r['target'] == TARGETS[task]
        assert r['horizon_s'] == median(TICKS[task]) / 2
        ticks = 20 * r['actual_s']
        assert abs(ticks - round(ticks)) < 1e-7
        rows[key] = (r['useful'], round(ticks), r['stop_reason'])
    return rows


def write_cells(rows, path):
    with path.open('x', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(['system', 'task', 'units_013', 'elapsed_ticks_013', 'stop_013'])
        for model, task in sorted({k[:2] for k in rows}):
            triples = zip(*(rows[model, task, s] for s in SEEDS), strict=True)
            writer.writerow([model, task, *[','.join(map(str, tr)) for tr in triples]])


def read_cells(path):
    rows = {}
    with path.open() as f:
        for r in csv.DictReader(f, delimiter='\t'):
            triples = (r[k].split(',') for k in ('units_013', 'elapsed_ticks_013', 'stop_013'))
            for seed, units, ticks, reason in zip(SEEDS, *triples, strict=True):
                key = r['system'], r['task'], seed
                assert key not in rows
                rows[key] = int(units), int(ticks), reason
    return rows


def analyze(rows):
    systems = sorted({m for m, t, s in rows})
    assert len(systems) == 11 and set(rows) == set(product(systems, TICKS, SEEDS))
    cr, proxy, seconds = defaultdict(list), defaultdict(list), Counter()
    per_seed = defaultdict(list)
    for (m, t, s), (u, ticks, reason) in sorted(rows.items()):
        limit = 10 * median(TICKS[t])
        assert 0 <= u <= TARGETS[t] and 0 < ticks <= limit
        assert reason != 'deadline' or ticks == limit
        assert reason in ('complete', 'deadline', 'irreversible', 'stall', 'no_progress')
        assert reason != 'complete' or u == TARGETS[t]
        seconds[m] += ticks / 20
        cr[m].append(100 * u / TARGETS[t])
        per_seed[m, s].append(100 * u / TARGETS[t])
        charged = ticks if reason == 'complete' else limit
        # Same number of seeds per task, so the mean of these terms equals
        # the mean of five ratios to each task's fixed proxy expert rate.
        proxy[m].append(100 * (u / charged) / mean(TARGETS[t] / v for v in TICKS[t]))
    print('Systems, tasks, seeds, cells:', len(systems), len(TICKS), SEEDS, len(rows))
    print('Positive units in', sum(v[0] > 0 for v in rows.values()), 'episodes')
    print('System | CR % | CR % by seed 0 1 3 | NT proxy % | elapsed sim min')
    for m in sorted(systems, key=lambda m: -mean(cr[m])):
        print(m, f'{mean(cr[m]):.4f}', *(f'{mean(per_seed[m,s]):.3f}' for s in SEEDS),
              f'{mean(proxy[m]):.4f}', f'{seconds[m]/60:.3f}', sep=' | ')
    print('Task | positive episodes | final units | stop counts')
    for task in [*TICKS, 'all']:
        data = [v for (m,t,s), v in rows.items() if task in (t, 'all')]
        print(task, sum(u > 0 for u, _, _ in data), sum(u for u, _, _ in data) if task != 'all' else '-',
              sorted(Counter(v[2] for v in data).items()), sep=' | ')
    print('Scored attempts only. No fixed expert receipts, intermediate credit or API latencies in the replay table.')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--page', type=Path)
    cli.add_argument('--write-cells', type=Path)
    args = cli.parse_args()
    trials = parse(args.page) if args.page else read_cells(CELLS)
    if args.write_cells:
        assert args.page
        write_cells(trials, args.write_cells)
    if args.page and CELLS.exists():
        assert read_cells(CELLS) == trials
    analyze(trials)
