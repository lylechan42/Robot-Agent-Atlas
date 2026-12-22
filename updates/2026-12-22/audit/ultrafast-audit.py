"""Re-aggregate pinned public data. No model, website code or simulator runs."""
import argparse
import csv
import hashlib
import io
import json
import re
from pathlib import Path
from statistics import mean
from urllib.request import urlopen


def inputs(cache):
    manifest = Path(__file__).with_name('ultrafast-inputs.tsv')
    result = {}
    with manifest.open(encoding='utf-8') as stream:
        for row in csv.DictReader(stream, delimiter='\t'):
            name = row['file']
            if cache:
                data = (cache / name).read_bytes()
            else:
                with urlopen(row['url'], timeout=50) as response:
                    data = response.read()
            if hashlib.sha256(data).hexdigest() != row['sha256']:
                raise ValueError(f'Unexpected source hash for {name}')
            if name.endswith('.json'):
                result[name] = json.loads(data)
            elif name.endswith('.csv'):
                result[name] = list(csv.DictReader(io.StringIO(data.decode())))
            else:
                result[name] = data.decode()
    return result


def groot(data):
    lengths = data['timing.json']['latency']['per_length_ms']
    assert set(lengths) == {'149', '155'}
    for clock in ['cpu', 'model']:
        old, new = [mean(t[backend][clock] for t in lengths.values())
                    for backend in ('flashrt_nvfp4', '5090_best')]
        print(f'5090 {clock} (mean of two length summaries, ms) {old:.4f} -> {new:.4f}, {old/new:.3f}x')
    checks = data['actions.json']
    valid = [all(frame[k] <= limit for k, limit in prompt['thresholds'].items())
             for prompt in checks['prompts'].values() for frame in prompt['checks']]
    assert sum(valid) == checks['frames_passed'] and all(valid) == checks['passed']
    print(f"5090 action thresholds {sum(valid)}/{len(valid)} pass, overall {all(valid)}")

    def outcomes(run):
        result = {(e['task'], e['episode'], e['seed']): e['success'] for e in run['episodes']}
        assert len(result) == len(run['episodes']) == 500
        return result

    a, b = data['4090.json'], data['5090.json']
    for key in ['libero_revision', 'model_revision', 'seed']:
        assert a[key] == b[key]
    assert a['max_steps_per_episode'] == b['max_steps'] == 520
    assert a['replan_interval_steps'] == b['chunk'] == 8
    x, y = outcomes(a), outcomes(b)
    assert x.keys() == y.keys()
    print(f'4090 -> 5090 archived runs, same logical IDs, different systems: {sum(x.values())} -> {sum(y.values())} / {len(x)}')
    print('fail to pass', sum(not x[i] and y[i] for i in x), 'pass to fail', sum(x[i] and not y[i] for i in x))


def lento(data):
    # The project page embeds summary quantiles. No full set of gap samples is available.
    page = json.loads(re.search(r'mountRuntime\(D,(\{"tasks".*\})\)', data['site.html'])[1])
    # The page defines the visible Planner time as prefill plus decode.
    # Preview precomputes a prefix while the Observer runs.
    stages = json.loads(re.search(r'const meanStages=(\{.*?\})\s*function armMeans', data['site.html'], re.S)[1])
    planner = []
    for index, backend in enumerate(['stock', 'integrated']):
        row = stages[backend]
        assert abs(sum(row.values()) - page['tasks'][0][index][1]) < 1e-6
        planner.append(row['stage_prefill'] + row['stage_decode'])
    print(f'Planner per interval, prefill + decode {planner[0]:.3f} -> {planner[1]:.3f} ms, {planner[0]/planner[1]:.3f}x')
    means, first, elapsed = [], [], []
    for index, backend in enumerate(['vllm', 'rua']):
        rows = {r['task']: r for r in data['totals.csv'] if r['backend'] == backend}
        pooled = rows.pop('all')
        assert set(rows) == set(map(str, range(10)))
        n = sum(int(r['intervals']) for r in rows.values())
        avg = sum(int(r['intervals'])*float(r['mean_ms']) for r in rows.values())/n
        assert n == int(pooled['intervals']) and abs(avg - float(pooled['mean_ms'])) < 1e-6
        public = page['tasks'][0][index]
        assert public[:2] == [n, float(pooled['mean_ms'])]
        print(f'{backend} ten tasks n={n} intervals, weighted mean {avg:.6f} ms, website p90 {public[3]:.3f} ms')
        means.append(avg)
        samples, durations = [], []
        runs = [e for e in data['episodes.json'] if e['backend'] == backend]
        assert sorted(e['run'] for e in runs) == [1, 2, 3]
        for e in runs:
            assert e['task'] == {'suite': 'libero_10', 'task': 0, 'seed': 0}
            assert e['eligible_for_aggregation'] and e['success'] and e['observer']['protocol'] == 'step-v1'
            gaps = [g for g in data['intervals.csv'] if g['backend'] == backend
                    and int(g['run']) == e['run'] and json.loads(g['turns'])]
            ordered = sorted(gaps, key=lambda g: int(g['gap']))[:5]
            assert len(ordered) == 5
            samples.extend(float(g['gap_ms']) for g in ordered)
            durations.append(e['elapsed_s'])
        first.append(mean(samples))
        elapsed.append(mean(durations))
        print(f'{backend} task 0 step-v1 only, 3 x 5 replan mean {first[-1]:.2f} ms, mean episode elapsed {elapsed[-1]:.2f} s')
    for label, (old, new) in zip(['all gaps', 'step-v1 first five', 'step-v1 elapsed'], [means, first, elapsed]):
        print(f'{label} {old/new:.3f}x')


def ruainfer(data):
    episodes = data['caps.json']['per_episode']
    assert len({r['item_id'] for r in episodes}) == len(episodes) == 120
    assert all(e['status'] == 'ok' for e in episodes)
    caps = [600, 1000, 2000]
    print('RPent 120 episodes by step limit', caps,
          [sum(r['success'] and r['control_steps'] <= n for r in episodes) for n in caps])
    for key, row in data['async.json'].items():
        print(key, '40 starts, reported counts', [row[f'overall_success_{n}'] for n in caps])
    trials = data['models.json']['per_seed']
    for name in sorted({r['model'] for r in trials}):
        cohort = [r for r in trials if r['model'] == name]
        assert sorted(r['seed'] for r in cohort) == [0, 1, 2]
        print(name, sum(r['succ'] for r in cohort), '/', sum(r['n'] for r in cohort))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', type=Path, help='directory of source files named as in the manifest')
    payload = inputs(parser.parse_args().local)
    groot(payload)
    lento(payload)
    ruainfer(payload)
