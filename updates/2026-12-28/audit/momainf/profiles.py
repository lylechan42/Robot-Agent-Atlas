"""Read the arXiv v1 PDF with Poppler and audit Kitchen10 rubric aggregates."""
import hashlib
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


def rows(page, pattern):
    return [m.groups() for line in page.splitlines() if (m := re.fullmatch(pattern, line.strip()))]


def means(scores, dimensions, drop=None):
    return [sum(scores[t] for t in tasks if t != drop) / (len(tasks) - (drop in tasks))
            for tasks in dimensions]


def unique_minimum(values):
    low = min(values)
    return values.index(low) if values.count(low) == 1 else None


def main(path):
    expected = '7d89dca3e93f8326e5aac4aafa7a7e5cfe57758250b34dda513aa28ff477bc3c'
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError("Use the archived arXiv 2612.35350v1 PDF identified in README.md")
    text = subprocess.check_output(['pdftotext', '-layout', '-f', '39', '-l', '42', str(path), '-'])
    d4, _, d2, d3 = text.decode().strip().split('\f')
    tasks = rows(d4, r'(.+?)\s+(\d+(?:\s+\d+){10})')
    tags = rows(d2, r'(.+?)\s+(\d\d(?:,\s+\d\d)+)\s+.+')
    totals = rows(d3, r'(.+?)\s+(\d+\.\d+(?:\s+\d+\.\d+){5})')
    if (len(tasks), len(tags), len(totals)) != (10, 5, 11):
        raise ValueError('Check the extraction of Figure D4 and Tables D2 and D3')
    sets = [{int(k) for k in row.split(',')} for _, row in tags]
    print('Tasks per dimension', [len(s) for s in sets], 'assignments', sum(map(len, sets)))
    print('Active perception only relative to whole-body coordination', sorted(sets[1] - sets[0]))
    print('Whole-body only relative to active perception', sorted(sets[0] - sets[1]))
    if not sets[0] < sets[1] or sets[1] - sets[0] != {7}:
        raise ValueError('Unexpected task mapping')
    tested = 0
    changed = 0
    for column, (name, printed) in enumerate(totals):
        scores = {i: Fraction(row.split()[column]) for i, (_, row) in enumerate(tasks, 1)}
        full = means(scores, sets)
        for x, value in zip(full + [sum(scores.values()) / 10], printed.split(), strict=True):
            if abs(x - Fraction(value)) > Fraction(1, 20):
                raise ValueError(f'Check {name} against D3. Calculated {x} and read {value}')
            tested += 1
        if means(scores, sets, 7)[0] != means(scores, sets, 7)[1]:
            raise ValueError('Shared tasks did not yield equal means')
        # An editorial sensitivity check. The authors do not implement a lowest-score rule.
        initial = unique_minimum(full)
        if initial is None:
            raise ValueError('An original score has a tied minimum')
        switches = [k for k in scores if unique_minimum(means(scores, sets, k)) not in (initial, None)]
        changed += bool(switches)
        print(name, 'strict changes of lowest dimension when omitting one task', switches)
    print('Aggregate checks within 0.05 percentage points', tested)
    print('Policies with at least one strict switch', changed, 'of', len(totals))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
