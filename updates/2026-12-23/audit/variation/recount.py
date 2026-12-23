"""Recheck public tables and file indexes without executing third-party code."""
import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path


class Rows(HTMLParser):
    """Read the text of specific LaTeXML table rows by their published IDs."""

    def __init__(self, file):
        super().__init__()
        self.rows = {}
        self.key = None
        self.feed(file.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        if tag == 'tr':
            self.key = dict(attrs).get('id')
            if self.key:
                self.rows[self.key] = ''

    def handle_endtag(self, tag):
        if tag == 'tr':
            self.key = None

    def handle_data(self, data):
        if self.key:
            self.rows[self.key] += ' ' + data


def check_inputs(folder):
    with Path(__file__).with_name('sources.tsv').open(encoding='utf-8') as file:
        for item in csv.DictReader(file, delimiter='\t'):
            src = folder / item['file']
            if item['digest_of'] == 'paths':
                # Metadata such as repo traffic changes even for pinned revisions.
                d = json.loads(src.read_bytes())
                if not item['url'].endswith('/' + d['sha']):
                    raise ValueError(f'Unexpected dataset revision in {src.name}')
                data = '\n'.join(sorted(x['rfilename'] for x in d['siblings'])).encode()
            else:
                data = src.read_bytes()
            if hashlib.sha256(data).hexdigest() != item['sha256']:
                raise ValueError(f'Check input version for {src.name}')


def tables(folder):
    rows = Rows(folder / '2612.23888v1.html').rows
    counts = []
    for i in (2, 3, 4):
        numbers = re.findall(r'\b[\d,]+\b', rows[f'A1.T7.2.1.{i}'])
        counts.append([int(x.replace(',', '')) for x in numbers[-2:]])
    print('INVAR episodes / pairs', *(sum(c) for c in zip(*counts)))
    for name, i in [('INVAR', 2), ('CAIP with DR', 8)]:
        print(name, 'hardware / randomized / nominal',
              *re.findall(r'0\.\d+', rows[f'S4.T1.1.1.{i}']))

    doc = (folder / '2612.31577v1.html').read_text(encoding='utf-8')
    fig = doc.split('<figure id="S4.F6"', 1)[1].split('</figure>', 1)[0]
    # The two inline plots label each pair of bars in the legend order.
    labels = ' '.join(re.sub('<[^>]+>', ' ', fig).split())
    if 'CORES No conditioning' not in labels:
        raise ValueError('Check Figure 6 legend order')
    for task, panel in zip(('Drawer opening', 'Pick-and-place'), labels.split('Embodiments')[1:], strict=True):
        unseen = re.search(r'(\d+) (\d+) (?:Seen )?Unseen', panel)
        if unseen is None:
            raise ValueError(f'Check Figure 6 labels for {task}')
        print(task, 'unseen in simulation, CORES / unconditioned', *unseen.groups())

    rows = Rows(folder / '2604.13645v1.html').rows
    for name, i in [('Co-training', 5), ('With OT', 6)]:
        values = [int(x) for x in re.findall(r'(?<![.\d])(\d+)/30', rows[f'S4.T2.3.{i}'])]
        if len(values) != 9:
            raise ValueError('Expected three task blocks of three ratios')
        print(name, 'successes of 90 at 0.016 / 0.1 / 0.3', *(sum(values[k::3]) for k in range(3)))

    text = subprocess.check_output(['pdftotext', '-layout', '-f', '7', '-l', '7',
                                    str(folder / '2610.09254v1.pdf'), '-'], text=True)
    table = text.split('TABLE III:')[1].split('TABLE IV:')[0]
    for name in ['Sim', 'Sim + DR', 'RoboRender']:
        row = next(line for line in table.splitlines()
                   if re.match(r'\s*' + re.escape(name) + r'\s+\d+%', line))
        rates = [int(x) for x in re.findall(r'(\d+)%', row)]
        if len(rates) != 9 or any(x % 10 for x in rates[:8]):
            raise ValueError('Check Table III, expected eight ten-trial conditions and their mean')
        print('RoboRender Table III', name, 'successes of 80', sum(rates[:8]) // 10)


def inventories(folder):
    def read(name):
        return json.loads((folder / name).read_bytes())

    dist = read('fixed-dist.json')
    print('CORES reference / sampled before validation', dist['n_real'], dist['n_sampled'])
    chart = (folder / 'fixed-site.js').read_text(encoding='utf-8').split('const FACTS = ', 1)[1]
    facts, _ = json.JSONDecoder().raw_decode(chart)
    sweep = facts['scaling']['drawer']
    print('CORES simulated drawer opening, count / unseen percent', list(zip(sweep['x'], sweep['unseen'])))
    for row in facts['real']['platforms']:
        print('Hardware', row['name'], row['task'], 'CORES / RAX', *row['values'][:2])

    tasks = list(read('abc-manifest.json')['tasks'].values())
    print('ABC tasks / train / val / frames', len(tasks),
          sum(t['episodes']['train'] for t in tasks), sum(t['episodes']['val'] for t in tasks),
          sum(t['frames'] for t in tasks))

    files = [f['rfilename'] for f in read('synreach-pinned.json')['siblings']]
    raw = [path.split('/') for path in files if path.endswith('.cpkl')]
    pairs = {(p[1], p[2]) for p in raw}
    print('SynREACH raw shards / object-robot pairs', len(raw), len(pairs))
    print('Objects per robot', sorted(Counter(robot for _, robot in pairs).items()))

    ids = (folder / 'bench-ids.txt').read_text(encoding='utf-8').splitlines()
    prefixes = {s.split('/')[0] for s in ids}
    for group in ('library', 'replay', 'trajectories'):
        archives = {Path(x['rfilename']).stem for x in read('bench-pinned.json')['siblings']
                    if x['rfilename'].startswith(group + '/') and x['rfilename'].endswith('.tar')}
        if archives != prefixes:
            raise ValueError('Shard index differs for ' + group)
    print('OmniAct library rows / distinct paths / shared prefixes', len(ids), len(set(ids)), len(prefixes))


if __name__ == '__main__':
    root = Path(sys.argv[1])
    check_inputs(root)
    tables(root)
    inventories(root)
