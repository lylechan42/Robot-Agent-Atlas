"""Count task-level results in itwalks and check Uzumaki's two case manifests."""
from collections import Counter
from pathlib import Path
import json
import re
import sys

root = Path(sys.argv[1])
before = (root / 'old-so101_cases_v1.json').read_bytes()
after = (root / 'so101_cases_v1.json').read_bytes()
assert before == after
cases = json.loads(after)['cases']
assert len(cases) == len({r['case_id'] for r in cases}) == 28
for name, group in [('development', cases[:16]), ('confirmation', cases[16:])]:
    print('Uzumaki expected outcomes', name, dict(Counter(c['expected']['primary'] for c in group)))
rows = re.findall(r'^\| ([^|]+) \| (\d) of 3 \| (\d) of 3 \|$', (root / 'validation.md').read_text(), re.M)
assert len(rows) == 8
print('itwalks requests', len(rows), 'designs per condition', len(rows)*3)
print('Pass totals without and with skill', sum(int(a) for _,a,b in rows), sum(int(b) for _,a,b in rows))
print('Requests with different totals', [name for name,a,b in rows if a!=b])
print('Requests where both conditions pass all designs', sum(a==b=='3' for _,a,b in rows))
