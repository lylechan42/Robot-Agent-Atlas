"""Recalculate RoboBuilder v2 Table 3 totals. Requires lxml. Optional argument: local HTML."""
import hashlib
from pathlib import Path
import re
import sys
from urllib.request import urlopen

from lxml import html

url = 'https://arxiv.org/html/2611.41336v2'
expected = '25f7f6281d8aeddec71e3183308e7ef13299c47c00a8ceed764b1d69e23e6082'
raw = Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else urlopen(url, timeout=60).read()
assert hashlib.sha256(raw).hexdigest() == expected
doc = html.fromstring(raw, parser=html.HTMLParser(encoding='utf-8'))
table, = doc.xpath('//*[@id="S4.T3.11"]')
values = ' '.join(table.text_content().split())
# Extract joins / required parts, then part counts within 1, 2, 5 and 10 mm.
cells = re.findall(r'(\d+)/(\d+) (\d+) (\d+) (\d+) (\d+) ', values)
rows = [tuple(map(int, c)) for c in cells]
assert len(rows) == 16
reported = rows.pop()
assert all(a <= b <= c <= d <= j <= n for j, n, a, b, c, d in rows)
calculated = tuple(map(sum, zip(*rows)))
print('RoboBuilder-Long assemblies:', len(rows))
print('All joins, all parts within 1, 2, 5, 10 mm:',
      [sum(r[k] == r[1] for r in rows) for k in (0, 2, 3, 4, 5)])
print('Joined, required, parts within 1, 2, 5, 10 mm')
print('Sum of rows:', calculated)
print('Overall row:', reported)
print('10 mm counts:', [r[-1] for r in rows])
