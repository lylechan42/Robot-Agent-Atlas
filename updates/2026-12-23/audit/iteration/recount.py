"""Cross-check published results using public aggregate data, without executing submitted code."""
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from statistics import mean
import csv
import gzip
import hashlib
import json
import math
import re
import sys


def rows(path, sep=','):
    with path.open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file, delimiter=sep))


def verify(folder):
    for item in rows(Path(__file__).with_name('sources.tsv'), '\t'):
        raw = (folder / item['file']).read_bytes()
        if item['digest_of'] == 'paths':
            obj = json.loads(raw)
            if not item['url'].endswith('/' + obj['sha']):
                raise ValueError('Unexpected revision for ' + item['file'])
            raw = '\n'.join(sorted(x['rfilename'] for x in obj['siblings'])).encode()
        if hashlib.sha256(raw).hexdigest() != item['sha256']:
            raise ValueError('Check upstream version for ' + item['file'])


def revisions(folder):
    data = defaultdict(dict)
    for row in rows(folder / 'touch.csv'):
        if row['Study'] == 'Skill evolution' and row['Task or group'] == '120 held-out test scenarios':
            data[row['Method or variant']][row['Metric']] = float(row['Value'])
    baseline = int(data['Update 0']['successes'])
    print('TouchICL vs original, passes / recovered / lost / one-sided tail')
    for i in range(5):
        d = data[f'Update {i}']
        passes, wins, losses = (int(d[k]) for k in
                                ('successes', 'fail_to_success vs initial', 'success_to_fail vs initial'))
        if d['episodes'] != 120 or passes != baseline + wins - losses:
            raise ValueError('Inconsistent paired counts')
        n = wins + losses
        tail = sum(math.comb(n, k) for k in range(wins, n + 1)) / 2**n
        print(i, passes, wins, losses, round(tail, 6))

    text = (folder / 'switch.js').read_text(encoding='utf-8')
    block = text.split("id: 'lgs'", 1)[1].split("id: 'aud'", 1)[0]
    groups = re.findall(r"\['([^']+)', ([\d.]+), ([\d.]+), (\d+),", block)
    counts = []
    for category, base, shine, size in groups:
        n = int(size)
        pair = [round(float(p) * n / 100) for p in (base, shine)]
        if any(abs(100 * k / n - float(p)) > 0.0051 for k, p in zip(pair, (base, shine))):
            raise ValueError(category)
        counts.append((*pair, n))
    if len(counts) != 6:
        raise ValueError('Expected six switch types')
    print('Goal-Switch direct / SHINE / episodes', *map(sum, zip(*counts)))
    print('SHINE equal category weights %', round(mean(100 * y / n for _, y, n in counts), 2))


class Tables(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.cells, self.key = defaultdict(str), None
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        # R2S Table II is a paragraph containing styled spans.
        ident = dict(attrs).get('id')
        if tag == 'tr' or ident == 'S4.T2.2.1':
            self.key = ident

    def handle_data(self, text):
        if self.key:
            self.cells[self.key] += ' ' + text

    def handle_endtag(self, tag):
        if tag == 'tr' or (tag == 'p' and self.key == 'S4.T2.2.1'):
            self.key = None


def tables(folder):
    t = Tables(folder / '2611.39251v2.html').cells
    by_task = []
    for i in range(2, 12):
        line = t[f'S4.T3.7.1.{i}']
        nums = re.findall(r'\b\d+(?:\.\d+)?\b', line)
        by_task.append([int(x) // 5 for x in nums[-5:-1]])
    print('STRING hardware, GPT / Opus / Fable / STRING, each of 200', *map(sum, zip(*by_task)))
    t = Tables(folder / '2609.03276v1.html').cells
    cells = t['S4.T2.2.1'].split('Total')[0]
    pairs = re.findall(r'(\d+\.\d+)\s*/\s*(\d+\.\d+)', cells)
    if len(pairs) != 42:
        raise ValueError(f'Check R2S Table II, found {len(pairs)} cells')
    print('R2S mean absolute gap (points)', round(mean(abs(float(x) - float(y)) for x, y in pairs), 4))
    scores = [float(t[f'S4.T4.2.{i}'].split()[-1]) for i in range(2, 10)]
    print('Table IV human agreement, eight-row mean / printed', mean(scores), t['S4.T4.2.10'].split()[-1])


def inventories(folder):
    def load(name):
        return json.loads((folder / name).read_bytes())

    items = rows(folder / 'manifest.csv')
    for column in ('object_id', 'path', 'physx_sha256'):
        if len(set(r[column] for r in items)) != 10000:
            raise ValueError(column)
    cats = Counter(r['category_id'] for r in items)
    paths = {r['rfilename'] for r in load('nvhf')['siblings']}
    for item in items:
        for file in ('physx/model.usdc', 'meta.json', 'com.nvidia.simready.packaging.json'):
            if item['path'] + '/' + file not in paths:
                raise ValueError(item['path'])
    print('Daily-10K unique objects / categories / counts per category / families / rigid only',
          len(items), len(cats), sorted(set(cats.values())), len({i['family'] for i in items}),
          sum(r['mechanisms'] == 'RIGID' for r in items))

    for name in ('cli', 'ora', 'recovery'):
        info = load(name + 'val.json')
        print('RUA-Scope', name, 'episodes / decisions / supervised / warnings',
              *(info['stats'][k] for k in ('episodes', 'assistant_turns', 'supervised_turns')),
              info['warning_count'])
    loop = load('loopval.json')
    c = loop['counts']
    if sum(c[k] for k in ['success', 'task_failure', 'infrastructure']) != c['completed_jobs']:
        raise ValueError('Loop-RUA partial counts disagree')
    print('Loop-RUA complete / completed jobs / valid episodes / valid samples',
          loop['complete'], c['completed_jobs'], c['valid_episodes'], c['valid_samples'])
    with gzip.open(folder / 'oarfast.gz', 'rt') as data:
        records = [json.loads(line) for line in data]
    print('OAR fastrua unique IDs / labels', len({r['episode_id'] for r in records}),
          sorted(Counter(x['outcome'] for x in records).items()))
    names = [x['rfilename'] for x in load('omni-meta')['siblings']]
    print('OmniAct shard files', sorted(Counter(f.split('-')[0] for f in names
                                                if re.fullmatch(r'.+-\d+\.tar', f)).items()))


if __name__ == '__main__':
    root = Path(sys.argv[1])
    verify(root)
    revisions(root)
    tables(root)
    inventories(root)
