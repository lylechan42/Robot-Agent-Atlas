"""Recount four published tables using versioned HTML and evidence.tsv. Requires lxml."""
import argparse
import csv
import hashlib
import re
from pathlib import Path
from urllib.request import urlopen

from lxml import html


def rows(identifier, sources, local):
    source = sources[identifier]
    if local:
        raw = (local / (identifier + '.html')).read_bytes()
    else:
        with urlopen(source['url'], timeout=45) as response:
            raw = response.read()
    if hashlib.sha256(raw).hexdigest() != source['sha256']:
        raise ValueError(f'HTML differs from the archived digest for {identifier}')
    doc = html.fromstring(raw, parser=html.HTMLParser(encoding='utf-8'))
    for math in doc.xpath('//math[@alttext]'):
        math.text = math.get('alttext')
        for el in list(math):
            math.remove(el)
    return {row.get('id'): [' '.join(c.text_content().split()) for c in row.xpath('./td | ./th')]
            for row in doc.xpath('//tr[@id]')}


def number(cell):
    return int(re.search(r'\d+', cell.replace(',', ''))[0])


def check_nemesis(table):
    # Check both partitions of the same programs. Never add coder and harness counts.
    sums = []
    for group in (range(3, 12), range(14, 17), [12]):
        values = [table[f'S5.T1.8.{i}'] for i in group]
        sums.append([sum(number(r[j]) for r in values) for j in range(1, 6)])
    assert sums[0] == sums[1] == sums[2], sums
    total, perfect, safe_a, safe_b, safe_both = sums[0]
    print('RoboNemesis I, tested', total, 'perfect', perfect, 'no failure found', safe_both)
    print('Programs with a failure found by tester A, B, either:',
          perfect-safe_a, perfect-safe_b, perfect-safe_both, f'({1-safe_both/perfect:.2%} for either)')


def check_solver(table):
    for start, name in [(2, 'DLS drawer'), (4, 'TRF drawer'), (6, 'plugin drawer'), (8, 'cups')]:
        values = [table[f'S4.T2.1.{i}'] for i in [start, start+1]]
        old, new, lost, gained = [sum(number(r[j]) for r in values) for j in range(2, 6)]
        assert old-lost == new-gained
        print('Hidden Solver II', name, 'native, swapped, losses, gains:', old, new, lost, gained)


def check_live(table):
    for event, indices in [('shift', (4, 5, 6)), ('switch', (9, 11, 12))]:
        totals = []
        for i in indices:
            row = table[f'A1.T10.6.{i}']
            live, binary = map(int, re.findall(r'\((\d+)\)', row[2]))
            gains, losses = map(int, re.findall(r'\d+', row[4]))
            assert live-gains == binary-losses
            totals.append((binary, live, gains, losses))
        assert totals[0] == tuple(a+b for a, b in zip(*totals[1:]))
        print('LiveRUA 10', event, 'all/seen/unseen (binary, live, gains, losses):', totals)


def check_async(table):
    for i in [4, 5, 6]:
        benchmark, total, sync, asynchronous, joint, _ = table[f'A4.T6.2.{i}']
        n, a, b, both = map(number, [total, sync, asynchronous, joint])
        neither = n-a-b+both
        assert min(neither, a-both, b-both) >= 0
        print('AsyncRUA 6a', benchmark, 'total, both, sync only, async only, neither:',
              n, both, a-both, b-both, neither)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', type=Path, help='directory containing files named ID.html')
    args = parser.parse_args()
    with (Path(__file__).resolve().parents[1] / 'evidence.tsv').open(encoding='utf-8-sig') as f:
        manifest = {r['node_id']: r for r in csv.DictReader(f, delimiter='\t')}
    for key, check in [('2612.35259', check_nemesis), ('2612.32182', check_solver),
                       ('2612.34811', check_live), ('2612.35234', check_async)]:
        check(rows(key, manifest, args.local))
