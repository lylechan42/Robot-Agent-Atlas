"""Recalculate ratios from FrankaTwin's published transfer tables, not raw trajectories.

Python 3.10+. Optional argument: path to the pinned docs/sysid.md.
"""
import hashlib
from pathlib import Path
import sys
from urllib.request import urlopen

URL = 'https://raw.githubusercontent.com/tsrobcvai/frankatwin/acf16009c09c99c9a2bb86050b57eb248982ba9f/docs/sysid.md'
DIGEST = '62a72bd4327deb2c1bdde6a5a8df93ea759de4b378742abb13ed75ab1c1466b9'
content = Path(sys.argv[1]).read_bytes() if len(sys.argv) == 2 else urlopen(URL, timeout=30).read()
if hashlib.sha256(content).hexdigest() != DIGEST:
    raise ValueError('Expected docs/sysid.md at acf16009')
rows = [[cell.strip().replace('**', '') for cell in line.strip().strip('|').split('|')]
        for line in content.decode().splitlines() if line.startswith('|')]


def values(label):
    return [tuple(float(cell.split()[0]) for cell in row[1:]) for row in rows if row[0] == label]


for label, unit in [('EE position RMSE (3-D)', 'mm'), ('joint position RMSE (all joints)', 'mrad')]:
    pairs = values(label)
    for test, (before, after) in zip(('new waveform and gains', 'new gains only'), pairs, strict=True):
        print(f'{test}, {label}: {before:.2f} -> {after:.2f} {unit}, baseline/fitted {before / after:.2f}x')

low, = values('low band only')
both, = values('low + high, equal weights')
print('Low + high vs low-band fitting at the same budget. Negative means error decreased.')
for key, before, after in zip(('high-band joint', 'held-out joint', 'held-out end-effector'), low, both, strict=True):
    print(f'{key} RMSE change {(after / before - 1) * 100:+.1f}%')
