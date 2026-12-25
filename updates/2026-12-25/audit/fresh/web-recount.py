"""Audit published results from a local cache. No simulation or third-party code."""
import base64
import csv
import hashlib
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path
from statistics import mean

root = Path(sys.argv[1])
manifest = Path(__file__).with_name('web-inputs.tsv')
for src in csv.DictReader(manifest.open(), delimiter='\t'):
    name = src['file']
    if hashlib.sha256((root / name).read_bytes()).hexdigest() != src['sha256']:
        if name == 'epoch.html':
            # The review includes the date of access in its citation.
            print('Check the live review for changes, including the access date.', file=sys.stderr)
        else:
            raise ValueError(f'Source changed in {name}')


def read(name):
    return json.loads((root / name).read_text())


print('RUA Leaderboard · LIBERO')
samples = {f"{t['task']}-{n:02d}" for t in csv.DictReader((root / 'lb-tasks.csv').open())
           for n in range(50)}
assert len(samples) == 2000
scores = {}
for agent in read('lb-agents.json'):
    if 'reported' in agent:
        print('Paper only', agent['id'])
        continue
    name = agent['id']
    rows = list(csv.DictReader((root / f'lb-{name}.csv').open()))
    values = {r['sample']: int(r['success']) for r in rows}
    assert values.keys() == samples and len(rows) == len(samples) and set(values.values()) == {0, 1}
    scores[agent['name']] = values
    print(name, sum(values.values()), '/', len(rows))
for i in range(5):
    meta = read(f'run{i}-submission.json')
    name = meta['agent']['name']
    prot = meta['protocol']
    assert prot['max_steps'] == {'spatial': 220, 'object': 280, 'goal': 300, 'long': 520}
    assert prot['trained_on_eval_init_states']
    logs = list(map(json.loads, (root / f'run{i}-results.jsonl').read_text().splitlines()))
    assert len(logs) == len(samples) and {r['sample']: r['success'] for r in logs} == scores[name]
    print('Submission matches', name, sorted(Counter((r['end_reason'], r['success']) for r in logs).items()))
print('Suite, both pass, left only, right only, neither')
for left, right in [('PyRUA-Coder-1.0', 'SmolRUA-VL-2B-SFT'), ('TurboRUA-RL', 'TurboRUA-SFT')]:
    print(left, right)
    for suite in ['', 'spatial', 'object', 'goal', 'long']:
        counts = Counter((scores[left][s], scores[right][s]) for s in samples if s.startswith(suite))
        print(suite or 'all', *(counts[p] for p in [(1,1), (1,0), (0,1), (0,0)]))
print('PyRUA 40–49', sum(v for s, v in scores['PyRUA-Coder-1.0'].items() if int(s[-2:]) >= 40), '/ 400')

print('Epoch AI · RoboDojo-Sim')
doc = (root / 'epoch.html').read_text()
props = re.search(r'props="([^"]*slides[^"]*)"', doc)[1]
slides = json.loads(html.unescape(props))['slides'][1]
print('Scoring examples', len(slides), 'unique tasks', len({r['task'][1] for _, r in slides}),
      sorted(Counter(r['errorType'][1] for _, r in slides).items()))
response = (root / 'response.html').read_text()
raw_csv = base64.b64decode(re.search(r'csv;charset=utf-8;base64,([^"]+)', response)[1])
stops = list(csv.reader(raw_csv.decode().splitlines()))[1:]
print('Original sorting', len(stops), 'give up', sum(r[4] == 'give_up' for r in stops),
      'budget phrases', sum(r[5] == 'Yes' for r in stops))
score_gain = 0
wins_gain = 0
for task in ['press', 'sorting']:
    attempts = []
    for when in ['first', 'rerun']:
        rows = read(f'{task}-{when}.json')['attempts'].values()
        subset = [r for r in rows if r['policy_name'].endswith('@astra')]
        by_id = {r['layout_id']: r for r in subset}
        assert len(subset) == len(by_id) == 50
        attempts.append(by_id)
        print(task, when, 'mean points', mean(100*r['score'] for r in subset),
              'successes', sum(r['success'] for r in subset))
    a, b = attempts
    same = a.keys() & b.keys()
    print('Common layouts', len(same), 'points', *(round(mean(100*d[k]['score'] for k in same), 3) for d in attempts))
    score_gain += 2 * (sum(r['score'] for r in b.values()) - sum(r['score'] for r in a.values()))
    wins_gain += sum(r['success'] for r in b.values()) - sum(r['success'] for r in a.values())
    stem = 'sort' if task == 'sorting' else task
    original = read(f'{stem}-orig.json')
    rerun = read(f'{stem}-run.json')
    assert original['episode']['layout_id'] == rerun['layout_id'] == 0
    assert '100 LLM calls' in original['prompt']['system']
    print('Layout 0', 'original calls', original['episode']['llm_calls'], 'with limit 100',
          'rerun calls', rerun['llm_calls'], 'with limit', rerun['policy_config']['policy_config']['max_llm_calls'],
          'first model observation at step', next(t['observation']['env_step'] for t in rerun['turns'] if t['llm_calls']))
dims = read('efficiency.json')['planners']['astra']['by_dimension']
assert len(dims) == 5 and next(r for r in dims if r['dimension'] == 'Memory')['episodes'] == 300
sr = mean(100 * r['successes'] / r['episodes'] for r in dims)
print('Five-category score using the reported rounded mean', 28.97, 'with original tasks', round(28.97 - score_gain/30, 2))
print('Five-category success (%)', round(sr, 2), 'with original tasks', round(sr - wins_gain/15, 2))

print('LightManip-0 · Figures 11 and 12')
# Read numeric chart data only. The page script is never executed.
charts = (root / 'lightdata.js').read_text()
open8 = re.search(r'name:"LightManip-0",isOurs:!0,avg:28\.5,.*?vals:\[([0-9,]+)\]', charts)
rates = list(map(int, open8[1].split(',')))
assert len(rates) == 8
print('RoboDojo Open-8', mean(rates), 'non-pickup', mean(rates[1:]), 'zero tasks', rates.count(0))
task_labels = charts[charts.index('{key:"stapler"'):charts.index('{id:"short",labelEn:')]
names = re.findall(r'en:"([^"]+)"', task_labels)
trials = {}
for mode in ['short', 'dense']:
    data = re.search(r'id:"' + mode + r'",labelEn:[^}]*?vals:\[([0-9,]+)\]', charts)
    trials[mode] = list(map(int, data[1].split(',')))
    assert len(trials[mode]) == len(names) == 7
    print(mode, sum(trials[mode]), '/ 700')
for name, x, y in zip(names, trials['short'], trials['dense']):
    print(name, x, y, 'change', y-x)
