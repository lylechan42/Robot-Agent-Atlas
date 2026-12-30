"""Check the conditional success patterns in REAL and the gripper trial ledger."""
import csv
from collections import Counter
from pathlib import Path
import sys
from lxml import html

root = Path(sys.argv[1])
doc = html.fromstring((root / "2612.46224v1.html").read_text(encoding="utf-8"))


def cells(table, n):
    for row in doc.xpath('//*[@id=$v]//tr', v=table):
        vals = [c.text_content().strip() for c in row.xpath('./td')][-n:]
        if len(vals) == n and all(x.isnumeric() for x in vals):
            yield tuple(map(int, vals))


pairs = list(cells("S5.T32", 8))
assert len(pairs) == 10
for _, left, _, right, both, l, r, neither in pairs:
    assert both+l+r+neither == 50
    assert 2*(both+l) == left and 2*(both+r) == right
print("Both, left only, right only, neither", *[sum(t) for t in list(zip(*pairs))[4:]])
fails = []
for row in doc.xpath('//*[@id="S5.T33"]//tr'):
    vals = [c.text_content().strip() for c in row.xpath('./td')][-3:-1]
    if len(vals) == 2 and all(x.isnumeric() for x in vals):
        fails.append(tuple(map(int, vals)))
assert len(fails) == 11 and tuple(map(sum, zip(*fails[:-1]))) == fails[-1]
assert sum(t[-2]+t[-1] for t in pairs) == fails[-1][0]
print("Left misses and left misses reaching 0.9", *fails[-1])

with (root / "trials.csv").open(newline="", encoding="utf-8-sig") as f:
    data = list(csv.DictReader(f))
for task, scene in [("stack","purple_demo"),("pour","")]:
    runs = {}
    for model in ["trimmed", "re-exported"]:
        records = [r for r in data if r["task"] == task and r["scene"] == scene
                   and r["model"] == model and r["task_success"] in ("0","1")]
        runs[model] = {r["position"]: r for r in records}
        assert len(records) == len(runs[model])
        print(task, model, "n", len(records), "close, release, success",
              *(sum(int(r[k]) for r in records)
                for k in ("close_ok","release_ok","task_success")))
    a, b = runs.values()
    common = a.keys() & b.keys()
    print(task, "same-position successes", sorted(Counter((a[k]["task_success"], b[k]["task_success"]) for k in common).items()))
