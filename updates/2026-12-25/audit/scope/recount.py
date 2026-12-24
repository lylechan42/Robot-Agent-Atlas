"""Recompute OpenSauce v2 task means and pooled counts from a local arXiv HTML file."""
from pathlib import Path
from statistics import mean
import re
import sys

from lxml import html


def text(document, key):
    return ' '.join(document.get_element_by_id(key).text_content().split())


def reference_test(document):
    # Each arm lists time, tokens, cost, rounded percentage, counts and execution time.
    arm = r'([\d.]+) [\d.]+ [\d.]+ [\d.]+ \((\d+)/(\d+)\) [\d.]+'
    matches = re.findall(r'([a-zA-Z]+) ' + arm + ' ' + arm, text(document, 'S4.T7.6.1'))
    if len(matches) != 23 or len({m[0] for m in matches}) != 23:
        raise ValueError('Expected 23 distinct targets in Table 7')
    pairs = []
    for name, t0, a, n, t1, b, m in matches:
        if n != m or int(n) != (30 if name == 'PlaceHangerOnRack' else 45):
            raise ValueError(f'Unexpected target counts for {name}')
        pairs.append((int(a), int(b), int(n), float(t1) < float(t0)))
    for group, rows in [('close', pairs[:10]), ('partial', pairs[10:14]),
                        ('unrelated', pairs[14:]), ('all', pairs)]:
        print('Table 7', group, len(rows))
        for j in (0, 1):
            successes = sum(row[j] for row in rows)
            total = sum(row[2] for row in rows)
            rate = 100 * mean(row[j] / row[2] for row in rows)
            print(f'  equal task weights {rate:.2f}% pooled {successes}/{total}')
    print('Wins, ties, losses', *(sum((b > a) - (b < a) == sign for a, b, _, _ in pairs)
                                  for sign in (1, 0, -1)))
    print('Faster without lower success', sum(fast and b >= a for a, b, _, fast in pairs))


def paired_transfers(document):
    pattern = r'(w/o skill|OpenSauce) [\d.]+ ([\d.]+) [\d.]+ [\d.]+ ([\d.]+) [\d.]+'
    matches = re.findall(pattern, text(document, 'A7.T15.6.1'))
    if [m[0] for m in matches] != ['w/o skill', 'OpenSauce'] * 17:
        raise ValueError('Unexpected pairing in Table 15')
    for j in (0, 1):
        arm = matches[j::2]
        for start, counts, setting in [(0, [5] * 6 + [10] * 3, 'simulation'),
                                       (9, [40, 5, 5, 5], 'sim-to-real'),
                                       (13, [40, 5, 5, 5], 'real-to-real')]:
            rows = arm[start:start + len(counts)]
            rate = mean(float(row[2]) for row in rows)
            elapsed = mean(float(row[1]) for row in rows)
            successes = sum(round(float(row[2]) * n / 100) for row, n in zip(rows, counts))
            print(f'Table 15 {setting} {rows[0][0]} {rate:.3f}% {elapsed:.1f}s {successes}/{sum(counts)}')


if __name__ == '__main__':
    article = html.fromstring(Path(sys.argv[1]).read_text(encoding='utf-8'))
    reference_test(article)
    paired_transfers(article)
