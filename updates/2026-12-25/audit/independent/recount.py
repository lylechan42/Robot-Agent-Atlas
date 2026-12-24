"""Recount selected studies from local files listed in inputs.tsv. No network or upstream imports."""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean
import sys


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as source:
        return list(csv.DictReader(source, delimiter='\t' if path.suffix == '.tsv' else ','))


def main(root):
    inputs = {}
    for item in rows(Path(__file__).with_name('inputs.tsv')):
        path = root / item['file']
        if sha256(path.read_bytes()).hexdigest() != item['sha256']:
            raise ValueError(f'Digest mismatch for {path.name}')
        inputs[path.name] = path

    def read(name):
        return json.loads(inputs[name].read_text(encoding='utf-8'))

    # Link the development record and target submissions using the published package prefix.
    records = {r['id']: r['body'] for r in read('13plug')['records']}
    target = read('13a3')['d2s_target']['tasks']['plug']['runs']['22']['submissions']
    gate = records['r1239']
    print('Plug run 22, development simulator', gate['counts']['success'], '/', gate['episodes'])
    for item in target:
        if not gate['candidate_sha256'].startswith(item['package']):
            continue
        assert records[item['gate']]['candidate_sha256'] == gate['candidate_sha256']
        assert item['trials_n'] == len(item['trials'])
        count = sum(e['success'] for e in item['trials'])
        assert count == item['successes']
        print('Target simulation', item['sub'], count, '/', item['trials_n'])

    study = read('14a3')
    trials = list(study['per_task'].values())
    for arm in study['arms']:
        base = 'arm0_baseline'
        good = sum(t[arm][0] for t in trials)
        assert good == study['arms'][arm]['succ']
        print('Robodive', arm, good, '/', len(trials),
              'gains', sum(t[arm][0] and not t[base][0] for t in trials),
              'losses', sum(t[base][0] and not t[arm][0] for t in trials),
              'seconds', round(mean(t[arm][1] for t in trials), 2))

    for r in read('15_3'):
        print('UR5e offline reconstruction', r['added_taps'] or 'unchanged',
              round(r['best_short_clearance_mm'], 3), 'mm', r['last']['success'])

    drawer = []
    for t in rows(inputs['16_2']):
        if t['task'] == 'drawer':
            drawer.append(t)
    opened = [r for r in drawer if float(r['fraction']) >= .9]
    print('X5 drawers', len(drawer), 'open', len(opened),
          'passed', sum(int(r['pass']) for r in drawer),
          'open without release', [r['id'] for r in opened if not int(r['released'])])

    programs = defaultdict(list)
    for row in rows(inputs['bi-manifest']):
        programs[row['task'], row['session']].append(row)
    assert len(programs) == 54
    scores = rows(inputs['bi-policies'])
    print('BiGym complete session index', len(scores), 'scored',
          sum(r['status'] == 'scored' for r in scores))
    by_model = Counter()
    for (task, session), outcomes in sorted(programs.items()):
        assert len(outcomes) == 100 and {int(r['seed']) for r in outcomes} == set(range(620000, 620100))
        hits = sum(int(e['success']) for e in outcomes)
        summary, = [r for r in scores if r['task'] == task and r['session'] == session]
        assert hits == float(summary['success_rate'])
        by_model[outcomes[0]['model']] += hits
        if task == 'dishwasher_load_cups':
            print('BiGym load cups', session, hits, '/', len(outcomes))
    print('BiGym scored episodes by model', dict(by_model))

    proxy = read('18a4')['vlm']
    for mode in ['paused', 'realtime']:
        trials = [e for name, v in proxy.items() if name.split('|')[1].replace('_','') == mode
                  for e in v['episodes']]
        assert len(trials) == 10
        print('Moving cursor', mode, sum(t['success'] for t in trials), '/', len(trials))

    savings = []
    for name, t in read('19_4')['tasks'].items():
        # First scheduled evaluation above threshold. Later checkpoints can regress.
        a, b = [next(p[0] for p in t['series'][arm] if p[2] / p[3] >= .90)
                for arm in ('agent', 'teleop')]
        print('DexTutor', name, a, b)
        savings.append(1 - a / b)
    print('Mean task-relative saving', round(mean(savings)*100, 2), '%')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
