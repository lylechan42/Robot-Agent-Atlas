"""Recount published GitHub inputs without running any upstream code or robot."""
import argparse
import csv
import io
import json
import re
from collections import Counter
from hashlib import sha256
from pathlib import Path
from statistics import mean
from urllib.request import urlopen


def load(local):
    records = {}
    with Path(__file__).with_name('evening-github-inputs.tsv').open(encoding='utf-8') as stream:
        for item in csv.DictReader(stream, delimiter='\t'):
            name = item['file']
            if local:
                raw = (local / name).read_bytes()
            else:
                with urlopen(item['url'], timeout=40) as response:
                    raw = response.read()
            if sha256(raw).hexdigest() != item['sha256']:
                raise ValueError('Source changed: ' + name)
            records[name] = raw.decode()
    return records


def arena(data):
    study = json.loads(data['rua-arena_results_ablations_table5.json'])
    groups = study['baselines'] | study['ablations']
    tasks = study['tasks']
    assert len(tasks) == 6
    for name, condition in groups.items():
        assert condition['n_eps'] == 42 and set(condition['per_task']) == set(tasks)
        for split in ('dev', 'ood'):
            counts = [t[split] for t in condition['per_task'].values()]
            assert all(0 <= k <= (1 if split == 'dev' else 6) for k in counts)
            assert condition[split + '_pass'] == sum(counts)
    n = sum(r['n_eps'] for r in study['ablations'].values())
    passed = sum(r['dev_pass'] + r['ood_pass'] for r in study['ablations'].values())
    assert n == study['audit_totals']['episodes'] and passed == study['audit_totals']['passes']
    print('Astra, extra ablation tests incl. Dev, excluding reference rows:', n, 'passes:', passed)
    print('Held-out passes out of 36. Single and dual arms each contribute 18.')
    for name in ['zero_shot', 'k0_cold', 'k2_budget', 'k4_budget', 'standard_ee',
                 'k10_budget', 'unfrozen', 'retries_3x', 'rpent_k0', 'standard_rpent']:
        row = groups[name]
        assert len([k for k in tasks if k.startswith('H')]) == 3
        single = sum(row['per_task'][k]['ood'] for k in tasks if k.startswith('H'))
        dual = sum(row['per_task'][k]['ood'] for k in tasks if k.startswith('D'))
        assert single + dual == row['ood_pass']
        print(name, row['ood_pass'], 'single', single, 'dual', dual)
    print('Actual K=10 practice rollouts:', sum(study['audit_totals']['k10_actual_rollouts'].values()))
    main = json.loads(data['rua-arena_results_leaderboard_v593.json'])
    for model in ['astra', 'neon', 'luna']:
        audit = main[model]['fp_audit']
        print(model, 'passes', audit['pass_rows'], 'vetoes', audit['total_overrides'],
              'passes without continuous monitor', audit['no_monitor'])


def priora(data):
    rows = list(csv.DictReader(io.StringIO(data['PRIORA_website_robocoliseum_results.csv'])))
    assert len(set(r['id'] for r in rows)) == len(rows)
    groups = sorted(set(r['group'] for r in rows))
    credits = [mean(float(r['stage']) for r in rows if r['group'] == g) for g in groups]
    print('PRIORA on RoboColiseum II. Latest scored attempts:', len(rows),
          'task and robot pairs:', len(set((r['task'], r['robot']) for r in rows)))
    print('Equal dimension stage score:', round(100 * mean(credits), 2),
          'complete:', sum(int(r['success']) for r in rows), 'replays:', sum(bool(r['replay']) for r in rows))
    failures = [r for r in rows if not int(r['success'])]
    print('Failures with positive stage credit:', sum(float(r['stage']) > 0 for r in failures))
    print('Full stage credit without completion:', [r['id'] for r in failures if float(r['stage']) == 1])


def materials(data):
    clips = json.loads(data['AnyRUA_docs_validation_demos.json'])['demos']
    print('AnyRUA published gallery only:', sorted(Counter(r['benchmark'] for r in clips).items()))
    for prefix in ['previous-', '']:
        page = data[prefix + 'robota-sd_index.html'].replace('<b>', '').replace('</b>', '')
        raw = data[prefix + 'robota-sd_assets_data_curves.js'].split('RSD_DATA.curves = ')[1]
        series = json.loads(raw.strip().rstrip(';'))
        print('Robota-SD training curves in thousands of H100-equivalent hours, teacher, student2 axis, PEAR:',
              [series[k]['x'][-1] for k in ('teacher', 'student2', 'pear')])
        print('Lite teacher plus student and reproduced PEAR totals (thousands):',
              round(series['teacher']['x'][-1] + series['student2']['x'][-1], 4), series['pear']['x'][-1])
        for label in ('PEAR Stage 1, reproduced', 'PEAR Stage 1', 'Stage 2'):
            matches = [line for line in page.splitlines() if '<td>' + label + '</td>' in line]
            assert len(matches) == 1
            vals = re.findall('<td>(.*?)</td>', matches[0])
            avg = round(mean(map(float, vals[3:6])), 2)
            print('Evaluation', label, vals[1], vals[2], 'mean', avg, 'reported', vals[6])
            if not prefix:
                assert avg == float(vals[6])
    old = data['previous-site.html'].splitlines()
    new = data['ultrafast-embodied.github.io_index.html'].splitlines()
    assert len(old) == len(new)
    delta = [n for n, (a, b) in enumerate(zip(old, new), 1) if a != b]
    assert '450 and 453 successes' in new[2593]
    print('Ultrafast 5090 web results unchanged. Different HTML lines:', delta)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', type=Path, help='directory with filenames matching the manifest')
    data = load(parser.parse_args().local)
    arena(data)
    priora(data)
    materials(data)
