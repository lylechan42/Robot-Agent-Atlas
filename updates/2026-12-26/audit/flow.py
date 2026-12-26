"""Recount the FlowRUA timing and outcome CSVs. Give their containing folder as the argument."""
import csv
import hashlib
import statistics
import sys
from pathlib import Path


def read(folder, name, expected):
    path = folder / name
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected
    with path.open(newline="", encoding="utf-8-sig") as fp:
        rows = list(csv.DictReader(fp))
    indexed = {(r['case'], r['trigger'], int(r['phase_tick']), r['gate']): r for r in rows}
    assert len(indexed) == len(rows) == 135
    return indexed


def audit(folder):
    timing = read(folder, "interruptions.csv", "126ef61ca10c7c4aaa59d8bb275a5c1a3676f2211f745e08aa71722c15d0262f")
    outcomes = read(folder, "outcomes.csv", "6cb5827724b1dabdc7075e01a6cb0c17f1211f7798933bc57fb17b199205c66c")
    assert timing.keys() == outcomes.keys()
    points = sorted({k[:3] for k in timing})
    assert len(points) == 45
    rules = ['onset', 'transcript', 'answer']
    assert all(len({timing[p + (r,)][k] for r in rules}) == 1
               for p in points for k in ('onset_tick', 'to_asr_ms', 'to_answer_ms'))
    print('Matched interruptions', len(points))
    for rule in rules:
        ids = [p + (rule,) for p in points]
        print(rule, 'total', len(ids))
        for field in ('contact_at_answer', 'release_started', 'accepted', 'physical_success'):
            source = timing if field in timing[ids[0]] else outcomes
            print(' ', field, sum(int(source[k][field]) for k in ids))
        for field in ('to_asr_ms', 'to_answer_ms', 'path_mm', 'net_mm'):
            xs = [float(timing[k][field]) for k in ids]
            print(' ', field, 'min / median / max', min(xs), statistics.median(xs), max(xs))


if __name__ == "__main__":
    audit(Path(sys.argv[1]))
