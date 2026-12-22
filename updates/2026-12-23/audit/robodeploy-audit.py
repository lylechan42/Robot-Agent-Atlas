"""Recompute timing and rank contrasts from RoboDeploy-0. Standard library only.

Run with a local copy of the public report as the first argument, or fetch it by default.
Use table digests to distinguish a changed page shell from a changed experiment table.
Only the published model-by-task rates are available, with ungraded hardware outcomes
counted as zero by the authors. No attempt counts or paired seeds are inferred.
"""
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
from statistics import correlation, mean
import sys
from urllib.request import urlopen


URL = 'https://www.midcentury.xyz/blog/robodeploy-0'
SNAPSHOT = '47c4b30bba9086298462a657f76643b8c9df06bd4923e0735d260970495c594d'


class Tables(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables = {}
        self.cell = None

    def handle_starttag(self, tag, attrs):
        if tag in ('caption', 'td', 'th'):
            self.cell = []
        elif tag == 'tr':
            self.row = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag == 'caption':
            self.table = []
            self.tables[''.join(self.cell).strip()] = self.table
            self.cell = None
        elif tag in ('td', 'th'):
            self.row.append(''.join(self.cell).strip())
            self.cell = None
        elif tag == 'tr':
            self.table.append(self.row)


def rates(matrix, agents):
    """Expand the report's 'No passes' entries, never substitute the family aggregates."""
    cells = {}
    for model, *values in matrix:
        if model not in agents:
            continue
        assert model not in cells
        if values == ['No passes']:
            cells[model] = [0] * 5
        else:
            assert len(values) == 6 and all(v.endswith('%') for v in values)
            overall, *scores = (float(v[:-1]) for v in values)
            assert mean(scores) == overall
            cells[model] = scores
    assert set(cells) == set(agents)
    return cells


def order(x):
    """Average one-based ranks within ties."""
    return [1 + sum(s < v for s in x) + (x.count(v) - 1) / 2 for v in x]


def compare(agents, real, sim):
    x = [mean(real[m]) for m in agents]
    y = [mean(sim[m]) for m in agents]
    true = [v for m in agents for v in real[m]]
    predicted = [v for m in agents for v in sim[m]]
    error = [s - r for s, r in zip(predicted, true)]
    print(f'n={len(agents)} real={mean(x):.2f} sim={mean(y):.2f} signed={mean(error):+.2f}'
          f' cell_MAE={mean(map(abs, error)):.2f} model_rank_rho={correlation(order(x), order(y)):.4f}')
    return error


def audit(raw):
    parser = Tables()
    parser.feed(raw.decode('utf-8'))
    names = ('Real robot', 'Sync simulation', 'Async simulation', 'LLM Agents · sync', 'LLM Agents · async')
    tab = [parser.tables[k] for k in names]
    digest = sha256(json.dumps(tab, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()
    print('SHA256 of the five public tables', digest)
    if sha256(raw).hexdigest() != SNAPSHOT:
        print('Page bytes changed, check the table digest and methodology.', file=sys.stderr)
    assert tab[0][0][1:] == tab[1][0] == tab[2][0]
    tasks = tab[0][0][3:]
    assert tasks == ['Conveyor', 'Bolts', 'Rotating table', 'Ethernet', 'Unpacking']
    agents = [m for group, m, *_ in tab[0][1:] if group == 'LLM Agents' and m != 'All LLM Agents']
    assert len(agents) == 8
    real = rates([row[1:] for row in tab[0][1:]], agents)
    sync, asynchronous = (rates(t[1:], agents) for t in tab[1:3])
    active = [m for m in agents if any(real[m] + sync[m] + asynchronous[m])]
    print('Model selection sensitivity excluding agents with all three tables at zero:', len(active))
    errors = []
    print('Task order', ', '.join(tasks))
    for clock, sim, summary in [('Sync', sync, tab[3]), ('Async', asynchronous, tab[4])]:
        print(clock, 'rates in percent, errors in percentage points')
        errors.append(compare(agents, real, sim))
        compare(active, real, sim)
        assert [r[0] for r in summary[1:-1]] == tasks
        gaps = []
        for i, (_, hardware, simulation, gap) in enumerate(summary[1:-1]):
            r = mean(real[m][i] for m in agents)
            s = mean(sim[m][i] for m in agents)
            assert (r, s, s-r) == (float(hardware[:-1]), float(simulation[:-1]), float(gap))
            gaps.append(s-r)
        print('Task mean gaps', gaps)
    delta = [abs(b) - abs(a) for a, b in zip(*errors)]
    print('Cell absolute error decreased, unchanged, increased:',
          sum(d < 0 for d in delta), delta.count(0), sum(d > 0 for d in delta))
    for model, task in [('Fable 5.2', 'Rotating table'), ('Gemini 4 Hydrogen', 'Bolts')]:
        print(model, task, 'real, sync, async:', [int(t[model][tasks.index(task)]) for t in (real, sync, asynchronous)])


if __name__ == '__main__':
    if len(sys.argv) == 2:
        audit(Path(sys.argv[1]).read_bytes())
    else:
        with urlopen(URL, timeout=60) as response:
            audit(response.read())
