"""Recount published terminal labels. Supply the directory of the pinned inputs."""
import csv
import hashlib
import json
import sys
from statistics import mean
from collections import Counter, defaultdict
from pathlib import Path

directory = Path(sys.argv[1])
files = {}
with Path(__file__).with_name("libero-inputs.tsv").open(encoding="utf-8-sig") as index:
    for row in csv.DictReader(index, delimiter="\t"):
        data = (directory / row["file"]).read_bytes()
        if hashlib.sha256(data).hexdigest() != row["sha256"]:
            raise ValueError(row["file"])
        files[row["source"]] = data.decode("utf-8-sig").splitlines()

def compare(new, old):
    assert new.keys() == old.keys()
    return (sum(new.values()), sum(old.values()),
            sum(new[k] and not old[k] for k in new),
            sum(old[k] and not new[k] for k in new))

runs = defaultdict(dict)
for r in csv.DictReader(files["mini"]):
    if not r["benchmark"].startswith("LIBERO,"):
        continue
    key = r["subset"], int(r["task"]), int(r["init"])
    run = runs[r["model"], r["benchmark"], r["system"] == "mini-RUA"]
    assert key not in run and float(r["success"]) in (0, 1)
    run[key] = int(float(r["success"]))
print("model, block, mini wins, default wins, mini only, default only")
for model in sorted({k[0] for k in runs}):
    seen = set()
    for block in sorted({k[1] for k in runs}):
        mini = runs[model, block, True]
        assert not seen.intersection(mini)
        seen.update(mini)
        print(model, len(mini), *compare(mini, runs[model, block, False]))
    assert len(seen) == 2000

replies = [json.loads(x) for x in files["rollouts"]]
native = {r["sample"]:r["success"] for r in replies}
assert len(native) == len(replies) == 2000
print("Native-RUA ends", sorted(Counter(r["end_reason"] for r in replies).items()))
def labels(name):
    raw = list(csv.DictReader(files[name]))
    values = {r["sample"]:int(r["success"]) for r in raw}
    assert len(raw) == len(values) == 2000 and set(values.values()) == {0, 1}
    return values
assert labels("native") == native
pyrua = labels("pyrua")
print("native, pyrua, native only, pyrua only", *compare(native, pyrua))
for a, b in [(0,9), (10,45), (46,49), (40,49)]:
    keys = [k for k in native if a <= int(k.split("-")[-1]) <= b]
    assert len(keys) == 40 * (b - a + 1)
    print(a, b, len(keys), *compare(*({k:run[k] for k in keys} for run in (native, pyrua))))

print("Retrospective wall limit. Counts are completed runs and tasks ahead, out of 2000 and 40.")
for limit in (60, 90, 120, float("inf")):
    scores = []
    for model in ("GPT-6.2 Astra", "Opus 5.6"):
        rows = [r for r in csv.DictReader(files["mini"]) if r["model"] == model
                and r["system"] == "mini-RUA" and r["benchmark"].startswith("LIBERO,")]
        assert len(rows) == 2000 and set(Counter((r["subset"], r["task"]) for r in rows).values()) == {50}
        scores.append(Counter((r["subset"], r["task"]) for r in rows
                              if int(float(r["success"])) and float(r["wall"]) <= limit))
    left, right = scores
    print(limit, "Astra", sum(left.values()), len(left-right), "Opus", sum(right.values()), len(right-left))

panel = list(csv.DictReader(files["priora"]))
assert len({r["id"] for r in panel}) == len(panel) == 500
misses = [float(r["stage"]) for r in panel if r["success"] == "0"]
dimensions = defaultdict(list)
for r in panel:
    dimensions[r["group"]].append(float(r["score_100"]))
print("PRIORA successes, failures with credit, failures at full credit",
      len(panel)-len(misses), sum(v > 0 for v in misses), misses.count(1))
print("Episodes vs dimensions", round(mean(float(r["score_100"]) for r in panel), 2),
      round(mean(mean(v) for v in dimensions.values()), 2))
repeated = [r for r in panel if int(r["attempts"]) > 1]
prior = [r for r in repeated if "failure" in r["prior_outcomes"].split("|")]
print("Repeated starts, prior failure, now successful", len(repeated), len(prior), sum(int(r["success"]) for r in prior))
