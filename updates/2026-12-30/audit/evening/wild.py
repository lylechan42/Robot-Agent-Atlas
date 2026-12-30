"""Compare RoboWild records by model and shared task label."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import csv
import sys

path = Path(sys.argv[1])
print(sha256(path.read_bytes()).hexdigest())
with path.open(encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 94
for model in sorted({r['model'] for r in rows}):
    def group(label):
        items = [r for r in rows if r["model"] == model and label in r["group"]]
        subset = {r["task_id"]: r for r in items}
        assert len(items) == len(subset)
        return subset
    a = group("orig-prompt")
    b = group("clean-prompt")
    common = sorted(a.keys() & b.keys())
    print(model, len(common), Counter((a[k]["success"], b[k]["success"]) for k in common))
    for key in ["elapsed_min", "robot_events", "plan_motion_calls", "solve_ik_calls"]:
        print(key, *(round(sum(float(table[k][key]) for k in common),2) for table in (a,b)))
    print("shorter prompt batches", Counter(b[k]["source_batch"] for k in common))
