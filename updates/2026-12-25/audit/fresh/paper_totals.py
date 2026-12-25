"""Aggregate published table cells. No simulator, model or website code runs.

Save the four files in paper-inputs.tsv together under a directory, then
pass the directory to this script. The project page repeats Figure 5.
"""
from pathlib import Path
import csv
import hashlib
import json
import re
import sys


def files(root):
    found = {}
    with Path(__file__).with_name("paper-inputs.tsv").open() as stream:
        for entry in csv.DictReader(stream, delimiter="\t"):
            name = entry["name"]
            raw = (root / name).read_bytes()
            if hashlib.sha256(raw).hexdigest() != entry["sha256"]:
                raise ValueError(name)
            found[name] = raw.decode()
    return found


def row(html, anchor):
    return html.split(f'<tr id="{anchor}"', 1)[1].split('</tr>', 1)[0]


def counts(label, rates, trials):
    totals = [value * trials / 100 for value in rates]
    assert all(value.is_integer() for value in totals)
    print(label, [int(v) for v in totals], int(sum(totals)), "of", len(totals) * trials)


def budgetmix(html, site):
    for suffix, method in [('4', 'Equal count'), ('8', 'BudgetMix')]:
        fields = re.findall(r'alttext="([^"]+)"', row(html, 'S4.T2.6.1.' + suffix))
        values = [int(re.search(r'\d+', cell)[0]) for cell in fields[:2]]
        print(method, 'mean peg demonstrations at 25% and 50%', values)
    outcomes = json.loads(re.search(r'const counts=(\[.*?\]);', site)[1])
    for label, group in zip(('BudgetMix', 'Equal count'), outcomes):
        banana, tube = group[-1]
        print(label, 'G1 successes at 50 demonstrations', banana, 'of 6 and', tube, 'of 9',
              'worst gap in percentage points', round(100 * (.9 - min(banana / 6, tube / 9)), 1))


def virtual_hand(html):
    def rates(anchor):
        return [float(v) for v in re.findall(r'>([0-9.]+)%', row(html, anchor))]
    for suffix, setting in enumerate(('camera', 'nominal', 'estimated', 'virtual'), 2):
        counts('Nominal FR3 handoff ' + setting, rates('S4.T2.2.' + str(suffix)), 20)
    counts('Perturbed FR3 handoff virtual', rates('S4.T3.2.3')[-2:], 40)
    table = [rates('S4.T4.2.' + str(i)) for i in range(2, 6)]
    assert all(len(cells) == 3 for cells in table)
    for label, column in zip(('nominal part', 'true part', 'redrawn arm'), zip(*table)):
        counts('Simulation 5 to 20 degrees ' + label, column, 100)


def parts_to_sim(project):
    alt = re.search(r'figures/policy.webp[^>]*alt="([^"]+)"', project)[1]
    rates = list(map(float, re.findall(r'(\d+)%', alt)))
    assert len(rates) == 6
    counts('Held-out simulated assets', rates[::2], 20)
    counts('Physical objects', rates[1::2], 20)


if __name__ == "__main__":
    sources = files(Path(sys.argv[1]))
    budgetmix(sources["2612.39999v1.html"], sources["budget-site.js"])
    virtual_hand(sources["2612.40013v1.html"])
    parts_to_sim(sources["parts-index.html"])
