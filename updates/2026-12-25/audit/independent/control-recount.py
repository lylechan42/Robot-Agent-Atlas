"""Recount published control and intervention records from control-inputs.tsv.

Run with the input directory as the only argument. The SE3 metadata requires
PyArrow. No repository code, policies or simulators are loaded.
"""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import re
from statistics import mean, median
import sys
from zipfile import ZipFile


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t' if path.suffix == '.tsv' else ','))


def group(records, key):
    groups = defaultdict(list)
    for r in records:
        groups[r[key]].append(r)
    return groups


def sums(records, *keys):
    return {k: sum(int(r[k]) for r in records) for k in keys}


def fragile(records):
    cells = defaultdict(list)
    for r in records:
        cells[r['task_name'], r['variant'], r['seed']].append(r['condition'])
    assert len(cells) == 6 and all(sorted(v) == ['no_exp', 'with_exp'] for v in cells.values())
    for condition, cases in group(records, 'condition').items():
        print('Cockpit', condition, sums(cases, 'physical_success', 'macro_calls', 'object_crushed',
                                        'api_steps', 'sim_steps'),
              'at or over limit', sum(r['peak_squeeze_n'] >= r['crush_limit_n'] for r in cases))


def robolab(records):
    tasks = group(records, 'env_name')
    assert len(tasks) == 120 and all(sorted(r['episode'] for r in t) == list(range(5))
                                     for t in tasks.values())
    # NVlabs/RoboLab results.py, get_avg_score, gives all successes full credit.
    print('OpenRobotHarness', sum(r['success'] for r in records), 'success counts by task',
          Counter(sum(r['success'] for r in cases) for cases in tasks.values()),
          'raw', round(100 * mean(r['score'] for r in records), 2),
          'native', round(100 * mean(1 if r['success'] else r['score'] for r in records), 2),
          'overridden', sum(r['success'] and r['score'] < 1 for r in records),
          'median sim s', median(r['duration'] for r in records),
          'median wall s', round(median(r['timing']['wall_total_s'] for r in records), 1),
          'median ratio', round(median(r['timing']['wall_total_s'] / r['duration'] for r in records), 2))


def se3(path):
    import pyarrow.parquet as pq
    fields = ['task_family', 'success', 'score', 'end_condition', 'missing_cameras', 'rollout_s',
              'time_limit_s', 'station', 'benchmark_id']
    records = pq.read_table(path, columns=fields).to_pylist()
    assert len({r['benchmark_id'] for r in records}) == len(records) == 100
    assert {r['time_limit_s'] for r in records} == {900}
    print('SE3', mean(r['score'] for r in records), sum(r['success'] for r in records),
          Counter((r['success'], r['end_condition']) for r in records),
          'camera gaps', sum(bool(json.loads(r['missing_cameras'])) for r in records),
          'hours', round(sum(r['rollout_s'] for r in records) / 3600, 2))
    for name, cases in group(records, 'task_family').items():
        print(name, len(cases), mean(r['score'] for r in cases), sum(r['success'] for r in cases))


def airdive(path):
    with ZipFile(path) as archive:
        def read(name):
            return list(csv.DictReader(io.StringIO(archive.read(name).decode('utf-8-sig'))))
        labels = {d['layout']: d['group'] for d in read('replay/layouts.csv')}
        trials = read('replay/trials.csv')
        forced = read('retry/trials.csv')
    for label in ['diff', 'control']:
        arms = group([r for r in trials if labels.get(r['layout']) == label], 'arm')
        won = {}
        for arm in ['original', 'visual', 'proprio', 'sham']:
            cases = arms[arm]
            won[arm] = {r['layout'] for r in cases if int(r['native'])}
            print('AirDive', label, arm, len(cases),
                  sums(cases, 'native', 'retried', 'all_predicates', 'additional_images'))
        assert won['original'] == won['visual'] and won['proprio'] == won['sham']
        print('rescued', len(won['proprio'] - won['original']),
              'lost', len(won['original'] - won['proprio']))
    for policy, runs in group(forced, 'policy').items():
        for cap, cases in group(runs, 'cap').items():
            print('AirDive forced', policy, cap, sums(cases, 'success', 'retry'))


def knowinagent(path):
    rates = defaultdict(list)
    for line in path.read_text(encoding='utf-8').splitlines():
        match = re.match(r'^\| `[A-Za-z_]+` \| ([\w-]+) \| ([\d.]+) \|', line)
        if match:
            rates[match[1]].append(float(match[2]))
    all_rates = [rate for category in rates.values() for rate in category]
    assert len(all_rates) == 34 and all((x / 2).is_integer() for x in all_rates)
    print('KARD-Uni Lite', int(sum(all_rates) / 2), 'out of', 50 * len(all_rates),
          'pooled', round(mean(all_rates), 2), 'macro', round(mean(map(mean, rates.values())), 2))


def roboparty(episodes, timings):
    for mode, cases in group(episodes, 'run').items():
        replies = [r for r in timings if r['run'] == mode]
        applied = [r for r in replies if r['frame_to_execution_ms']]
        assert len(applied) == sum(int(r['actions']) for r in cases)
        print(mode, sums(cases, 'steps', 'hold', 'passed', 'invites', 'decisions', 'actions'),
              'reply ms', median(float(r['decision_ms']) for r in replies),
              'frame to execution ms', round(median(float(r['frame_to_execution_ms']) for r in applied), 3),
              'paired residual ms', round(median(float(r['frame_to_execution_ms']) -
                                                 float(r['decision_ms']) for r in applied), 3))


def redirects(records, movement, other):
    pairs = group(records, 'seed')
    assert all(sorted(r['method'] for r in v) == ['serial', 'stream'] for v in pairs.values())
    traces = movement['samples']
    assert set(traces) == set(pairs) and movement['sample_ms'] == 20
    keys = ['asr_ms', 'first_move_ms', 'control_ms', 'direction_ms']
    for method, cases in group(records, 'method').items():
        # Positive displacement heads toward the revised bin. All traces include onset.
        assert all(len(sample[method]) == 551 for sample in traces.values())
        print('Mosi-AI', method, len(cases), sum(r['task_passed'] == 'True' for r in cases),
              'medians ms', [round(median(float(r[k]) for r in cases), 3) for k in keys],
              'peak old direction mm', median(-min(sample[method]) for sample in traces.values()))
    print('first applied', Counter(min(v, key=lambda r: float(r['control_ms']))['method']
                                   for v in pairs.values()))
    for mode, record in other.items():
        times = [edit['onset'] for pair in record['pairs'] for edit in pair['edits']]
        print(mode, len(times), sum(a > b for a, b in times), [median(q) for q in zip(*times)])


def main(root):
    data = {}
    for item in rows(Path(__file__).with_name('control-inputs.tsv')):
        path = root / item['file']
        if sha256(path.read_bytes()).hexdigest() != item['sha256']:
            raise ValueError(f'Digest mismatch for {path.name}')
        data[path.name] = path

    def read(name):
        return json.loads(data[name].read_text(encoding='utf-8'))

    fragile(read('2.blind_eval_fragile_summary.json')['episodes'])
    robolab([json.loads(line) for line in data['3_1'].read_text(encoding='utf-8').splitlines()])
    for mode in ['full', 'no_skill_reuse']:
        cases = [r for r in rows(data['4.task_experiment_log_' + mode + '.csv'])
                 if r['task_name'].startswith('L4')]
        cold = [r for r in cases if int(r['available_skills']) == 0]
        print('STACK', mode, len(cases), sums(cases, 'task_success', 'manual_reset', 'skill_calls_total'),
              'cold', len(cold), sums(cold, 'task_success'), 'max prompts', max(int(r['prompt_turns']) for r in cases))
    se3(data['5.parquet'])
    airdive(data['8.AirDive-TR-sources.zip'])
    for block, cases in group(rows(data['8.libero90-pairs.csv']), 'initial_block').items():
        print('AirDive library', block, len(cases),
              sums(cases, 'same_commands', 'base_success', 'expanded_success', 'expanded_closed_place'))
    knowinagent(data['10.README'])
    roboparty(rows(data['11_1']), rows(data['11_2']))
    redirects(rows(data['12.timings.csv']), read('12.movement.clean'), read('12.other-pairs.json'))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
