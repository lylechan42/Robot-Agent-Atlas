"""Run with the directory of published inputs from count-inputs.tsv. No robot code is executed."""
from collections import defaultdict
import csv
from html.parser import HTMLParser
import itertools
from pathlib import Path
import re
from statistics import mean
import sys

root = Path(sys.argv[1])


def read(name):
    with (root / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def auc(rows, key, success):
    # RINSE scores in this release are costs. Lower scores favor success.
    wins, negatives = 0, 0
    for _, group in itertools.groupby(sorted(rows, key=lambda x: -float(x[key])), lambda x: float(x[key])):
        labels = [int(float(x[success])) for x in group]
        positive = sum(labels)
        negative = len(labels) - positive
        wins += positive * (negatives + negative / 2)
        negatives += negative
    return wins / (negatives * (len(rows) - negatives))


pool = read("scores_mg.csv")
assert len({r['demo'] for r in pool}) == len(pool) == 3900
assert set(r['T'] for r in pool) == {'150'}
print('Can/mg equal length', len(pool), 'successes', int(sum(float(r['success']) for r in pool)))
selected = []
for key in ('ted_rotvec', 'ted', 'sal', 'jerk'):
    subset = sorted(pool, key=lambda r: float(r[key]))[:1950]
    selected.append(set(r['demo'] for r in subset))
    print(key, 'AUROC', round(auc(pool, key, 'success'), 3),
          'successes in kept half', int(sum(float(r['success']) for r in subset)))
print('TED retained by both formulas', len(selected[0] & selected[1]))
contact = read('ted_sim_contact_can_mg.csv')
assert {r['demo']: float(r['success']) for r in pool} == {r['demo']: float(r['succ']) for r in contact}
for key in ('ted_any', 'ted_both', 'ted_pads'):
    print(key, 'AUROC', round(auc(contact, key, 'succ'), 3))
for row in contact:
    row['minus_fraction'] = -float(row['fr_pads'])
touched = [row for row in contact if float(row['fr_pads']) > 0]
print('Contact fraction alone AUROC', round(auc(contact, 'minus_fraction', 'succ'), 3))
print('Trajectories with two-pad contact', len(touched),
      'TED AUROC in that subset', round(auc(touched, 'ted_pads', 'succ'), 3))
series = defaultdict(list)
for row in read('train_results_all.csv'):
    if row['arch'] == 'GMM-BC':
        series[row['condition']].append(float(row['best']))
for condition in ['ted_rotvec', 'ted', 'random', 'nocuration', 'sal', 'oracle']:
    assert len(series[condition]) == 10
    print('GMM-BC best of eight', condition, round(mean(series[condition]), 3))
print('TED change vs random halves, pp',
      [round(100 * (mean(series['ted']) - mean(series[c])), 2) for c in ('random', 'nocuration')])
v2 = read('train_results_v2.csv')
for cond in ('all', 'sparc', 'random'):
    group = [r for r in v2 if r['task'] == 'mg' and r['condition'] == cond]
    assert all(r['n_evals'] == '8' for r in group)
    print('v2', cond, 'runs', len(group), 'best, mean of eight',
          [round(mean(float(r[k]) for r in group), 3) for k in ('best', 'mean8')])


class Table(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.rows = []

    def handle_starttag(self, tag, attrs):
        if 'ltx_tr' in dict(attrs).get('class', '').split():
            self.rows.append([])

    def handle_data(self, data):
        self.text.append(data)
        if self.rows:
            self.rows[-1].extend(data.split())


page = (root / '2612.41875v1.html').read_text()
table = Table()
table.feed(page.split('id="S6.T5.6.1"', 1)[1].split('</p>', 1)[0])
scores = [[float(v) for v in row[-6:]] for row in table.rows
          if len(row) >= 7 and all(re.fullmatch(r'\d+(?:\.\d+)?', v) for v in row[-6:])]
app = Table()
app.feed(page.split('id="A1"', 1)[1].split('id="A2"', 1)[0])
weights = [int(v) for v in re.findall(r'Weight:\s*(\d+)%', ' '.join(app.text))]
assert len(scores) == 21 and len(weights) == 20 and sum(weights) == 100
print('JoyBench group weights', sum(weights[:10]), sum(weights[10:15]), sum(weights[15:]))
for i, model in enumerate(('pi0.5', 'GR00T-N1.7', 'GPT-6-Astra')):
    s, c = zip(*(r[2*i:2*i+2] for r in scores[:-1]))
    weighted = [round(sum(v*w for v, w in zip(col, weights))/100, 4) for col in (s, c)]
    print(model, 'weighted SR and CR from printed rows', weighted, 'published', scores[-1][2*i:2*i+2])
    print(model, 'equal task SR', mean(s), 'fixed base successes out of 200', round(sum(s[:10])/5),
          'mobile successes out of 200', round(sum(s[10:])/5),
          'simple mean CR within and across rooms', round(mean(c[10:15]), 3), round(mean(c[15:]), 3))
