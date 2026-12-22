"""Test upstream tick accounting and outcomes on synthetic post-step states.

Usage: python3 deploybench-monitor.py PATH/TO/deploybench/evaluation/protocol.py
No controller, model, physics or factory judge is involved. The test also passes
the verified public scalar result fields through outcome(), without recreating
any missing receipts, contact states, model traces, or actual expert runs.
"""
import csv
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np

source = Path(sys.argv[1])
if sha256(source.read_bytes()).hexdigest() != '5553fdef790ae7581c0b9ef3706050fce5b92d63eb22a0f7660ebceb64f6841c':
    raise ValueError('Expected protocol.py at ec655214f8')
spec = spec_from_file_location('pinned_protocol', source)
bench = module_from_spec(spec)
spec.loader.exec_module(bench)
settings = dict(stall_s=30, motion_m=0.005, rotation_rad=0.05, no_progress_s=3 * 46.30)


def simulate(label, history, *, moving=True, deadline=463, wait=False):
    monitor = bench.OrderMonitor('BoxPacking-v0', settings, deadline)
    units = 0
    for tick in range(1, round(deadline * 20) + 1):
        units = history.get(tick, units)
        state = SimpleNamespace(units=units, complete=units == 12, irreversible=False, waiting=wait)
        x = 0.006 * (tick % 2) if moving else 0.
        if monitor.advance(state, {'tcp_pos': np.array([[x, 0., 0.]]), 'tcp_quat': np.array([[1., 0., 0., 0.]])}):
            break
    order = monitor.result()
    result = bench.outcome(dict(target=12, seconds=deadline),
                           dict(controller_stats=dict(order=order), steps=tick, sim_s=tick / 20))
    print(label, order['changes'], order['stop'], 'seconds actual/charged',
          result['actual_s'], result['charged_s'], 'units/min', round(result['session_units_per_min'], 5))
    return order['stop'], tick, result['charged_s']


assert simulate('Hold one', {20: 1}) == ('no_progress', 2798, 463)
assert simulate('Lose it', {20: 1, 200: 0}) == ('no_progress', 2798, 463)
assert simulate('Regain one', {20: 1, 200: 0, 400: 1}) == ('no_progress', 2798, 463)
assert simulate('Set new best', {20: 1, 200: 0, 400: 1, 600: 2}) == ('no_progress', 3378, 463)
assert simulate('Idle', {}, moving=False) == ('stall', 600, 463)
assert simulate('Machine wait', {}, moving=False, wait=True) == ('deadline', 9260, 463)
assert simulate('Finish', {20 * i: i for i in range(1, 13)}) == ('complete', 240, 12)
print('Folding diagnostic vs production:', bench.fold_progress(['pickup', 'seat', 'wall/1'], 0), 'vs 0 units')

# Compare the 165 endpoint calculations with our independent arithmetic.
goals = {'ArtichokeLoading-v0': (10, 957.5), 'BoxPacking-v0': (12, 463),
         'ScrewSorting-v0': (9, 691.5), 'CamshaftTending-v0': (10, 1011), 'BoxFolding-v0': (1, 325.5)}
checked = 0
with Path(__file__).with_name('deploybench-cells.tsv').open() as f:
    for row in csv.DictReader(f, delimiter='\t'):
        target, limit = goals[row['task']]
        cols = (row[k].split(',') for k in ('units_013', 'elapsed_ticks_013', 'stop_013'))
        for units, ticks, stop in zip(*cols, strict=True):
            n, s = int(units), int(ticks)
            # wait_s is not published. Zero is an unused placeholder for this scalar calculation only.
            endpoint = dict(units=n, stop=stop, wait_s=0)
            record = bench.outcome(dict(target=target, seconds=limit),
                                   dict(controller_stats=dict(order=endpoint), steps=s, sim_s=s/20))
            assert not record['success'] and record['charged_s'] == limit
            assert record['completion_rate'] == 100 * n / target
            assert record['session_units_per_min'] == 60 * n / limit
            checked += 1
assert checked == 165
print('Matched endpoint calculations:', checked)
