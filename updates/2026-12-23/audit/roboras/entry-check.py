"""Inspect the frozen source tree and test Bash argument semantics without invoking the collection pipeline."""
from hashlib import sha256
import csv
from pathlib import Path
import subprocess
import sys

root = Path(sys.argv[1])
with Path(__file__).with_name('code-inputs.tsv').open(encoding='utf-8') as f:
    pins = list(csv.DictReader(f, delimiter='\t'))
for r in pins:
    p = root / r['path']
    if sha256(p.read_bytes()).hexdigest() != r['sha256']:
        raise ValueError('Unexpected version of ' + r['path'])
print('Pinned public files checked:', len(pins))
dr = root / 'dr_collect'
case = (dr / 'c2_dr.py').read_text()
assert 'dr_main5.json' in case
print('Standalone c2_dr.py reads sibling dr_main5.json. Present:', (dr / 'dr_main5.json').exists())
print('Bundled config in package:', (dr / 'packages/rp121-calib1204/fast/package/config/dr_main5_config.json').is_file())
wrapper = (dr / 'run_collect.sh').read_text()
assert 'GROUPS="G5"' in wrapper and 'read -r -a GRP_ARR <<< "$GROUPS"' in wrapper
assert '--groups "${GRP_ARR[@]}"' in wrapper
# Only literal test statements below execute. Do not print account or group IDs.
probe = r'''
set -euo pipefail
GROUPS="G5"
read -r -a GRP_ARR <<< "$GROUPS"
if [[ "${GRP_ARR[*]}" == G5 ]]; then echo yes; else echo no; fi
DR_GROUPS="G5"
read -r -a GRP_ARR <<< "$DR_GROUPS"
[[ "${GRP_ARR[*]}" == G5 ]]
'''
cmd = ['bash','--noprofile','--norc','-c',probe]
result = subprocess.run(cmd, text=True, capture_output=True, check=True, env={'PATH':'/usr/bin:/bin'})
print('Isolated Bash test: original variable passes G5:', result.stdout.strip())
print('Ordinary variable control passes G5: yes')
print('This is a local shell check, not an attempted end-to-end data collection run.')
