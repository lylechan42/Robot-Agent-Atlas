"""Recount submitted outcomes. Pass the directory of files listed in panel-inputs.tsv."""
import csv
from collections import Counter, defaultdict
import gzip
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

root = Path(sys.argv[1])
paths = {}
with Path(__file__).with_name("panel-inputs.tsv").open(encoding="utf-8-sig") as idx:
    for row in csv.DictReader(idx, delimiter="\t"):
        path = root / row["filename"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(row["filename"])
        paths[row["key"]] = path


def table(key):
    with paths[key].open(encoding="utf-8-sig", newline="") as src:
        return list(csv.DictReader(src))


def read(key):
    return json.loads(paths[key].read_bytes())


def unique(rows, field):
    by_id = {r[field]: r for r in rows}
    assert len(by_id) == len(rows)
    return by_id


def paired(a, b):
    ids = sorted(a.keys() & b.keys())
    return (len(ids), sum(a[x] for x in ids), sum(b[x] for x in ids),
            sum(a[x] and not b[x] for x in ids), sum(b[x] and not a[x] for x in ids))


boards = {}
for prefix, size in (("paused", 2100), ("realtime", 250)):
    trials = unique([json.loads(x) for x in paths[prefix].read_text().splitlines()], "sample")
    board = unique(table(prefix + "_csv"), "sample")
    assert len(trials) == size and trials.keys() == board.keys()
    assert all(r["success"] == bool(int(board[k]["success"])) for k, r in trials.items())
    boards[prefix] = {k: r["success"] for k, r in trials.items()}
    print(prefix, "successes, total", sum(boards[prefix].values()), size)
print("Shared IDs, paused, real-time, paused only, real-time only")
a, b = boards["paused"], boards["realtime"]
assert b.keys() <= a.keys()
print("All five tasks", *paired(a, b))
for name in sorted({k.rsplit("-", 1)[0] for k in b}):
    subset = {k: v for k, v in b.items() if k.rsplit("-", 1)[0] == name}
    print(name, *paired(a, subset))

print("Timed only IDs", sorted(k for k in b if b[k] and not a[k]))
for tag in sorted(k[6:] for k in paths if k.startswith("trace_")):
    sample = read("trace_" + tag)
    with np.load(paths["rt_" + tag], allow_pickle=False) as rt, np.load(paths["start_" + tag], allow_pickle=False) as start:
        assert sample["sample"] == tag and float(rt["hz"]) == 25
        assert np.array_equal(rt["bodies"], start["bodies"])
        for field in ["poses", "velocities"]:
            assert np.array_equal(rt[field][0], start[field][0])
        first = sample["turns"][0]["waits"][0]
        steps = first["steps"]
        assert first["at"] == 0 and rt["waiting"][1:steps + 1].all()
        waits = sum(q["steps"] for t in sample["turns"] for q in t["waits"])
        assert waits == int(rt["waiting"].sum())
        assert len(rt["waiting"]) - 1 - waits == trials[tag]["steps"]
        body = [i for i, path in enumerate(rt["bodies"]) if "/rigid/" in str(path)]
        dx = rt["poses"][steps, body, 0] - rt["poses"][0, body, 0]
        if "conveyor" in tag:
            print(tag, "x travel range", round(float(dx.min()), 3), round(float(dx.max()), 3))
            for i in body:
                if "/basket_grasp/" in str(rt["bodies"][i]):
                    print("basket x", *(round(float(rt["poses"][j, i, 0]), 3) for j in [0, steps]))
        print(tag, "first wait seconds and ticks", first["seconds"], steps,
              "rigid bodies with x travel >1 m", int((dx > 1).sum()), "total wait ticks", waits)

images = {}
for version in ["original", "revised"]:
    with gzip.open(paths[version], "rt") as src:
        raw = [json.loads(line) for line in src]
    cells = defaultdict(dict)
    for r in raw:
        key = r["suite"], r["task"], r["seed"]
        assert key not in cells[r["cell"]]
        cells[r["cell"]][key] = r["solved"]
    images[version] = cells
    print("VegaRUA", version, "text vs image", *paired(cells["text"], cells["show"]))
with gzip.open(paths["manifest"], "rt") as src:
    conditions = defaultdict(list)
    for r in map(json.loads, src):
        if r["cell"] in ("text", "show"):
            conditions[r["tag"]].append(r)
assert len(conditions) == 960
assert all(set(group) == set(images["original"]["text"]) and len(group) == 960
           for cells in images.values() for group in cells.values())
for group in conditions.values():
    assert len(group) == 4 and len({(r["version"], r["cell"]) for r in group}) == 4
    assert len({(r["sample_seed"], r["cap"], r["cameras"]) for r in group}) == 1
for cell in ("text", "show"):
    print("VegaRUA", cell, "original vs revised", *paired(*(images[v][cell] for v in images)))

rows = table("goals")
assert len(rows) == 6000
for model in sorted({r["model"] for r in rows}):
    panel = defaultdict(dict)
    for r in rows:
        if r["model"] == model and r["epoch"] == "5":
            key = r["task"], r["layout_id"]
            assert key not in panel[r["experiment"]]
            panel[r["experiment"]][key] = int(r["success"])
    old, new = panel["exp01_r2none"], panel["exp12_r2subtask"]
    print(model, "unpaired counts", sum(old.values()), sum(new.values()), "shared", *paired(old, new))
    for task in sorted({k[0] for k in new}):
        print(task, *[sum(v for k, v in run.items() if k[0] == task) for run in (old, new)])

pilot = table("pilot")
assert len({(r["variant"], r["mode"], r["clock"]) for r in pilot}) == len(pilot) == 36
print("Pilot passes", sum(r["passed"] == "True" for r in pilot))
print("Jam stop actors", sorted(Counter(r["stop_actor"] for r in pilot if r["variant"] == "jam").items()))
print("Misses delivered and passed", sorted(Counter((r["delivered"], r["passed"]) for r in pilot if r["variant"] == "miss").items()))

for k in ("fullbench", "ood"):
    tasks = read(k)["tasks"]
    print(k, len(tasks), "distinct seeds per entry", sorted(Counter(len(set(r["seeds"])) for r in tasks).items()))
for task_set in ("atomic_unseen", "composite_unseen"):
    runs = read("drua")["round2"][0]["gens"]
    for r in runs[-2:]:
        per_task = list(r["sets"][task_set]["tasks"].values())
        print("DRUA", task_set, r["gen"], r["accepted"], len(per_task), sum(per_task) / len(per_task))
for name in ("v1", "v13", "official"):
    line = next(r for r in paths[name].read_text().splitlines() if r.startswith("| ActBridge"))
    cells = [r.strip().split(" ")[0] for r in line.strip("|").split("|")]
    means = [sum(float(cells[j]) for j in range(first, 10, 2))/4 for first in [2,3]]
    assert all(abs(x - float(y)) < 0.011 for x,y in zip(means, cells[-2:]))
    print("ActBridge", name, "success, progress", *cells[-2:])
print("Rehearse training steps", sorted(Counter(r["stage"] for r in table("training")).items()))
print("Recovery", read("recovery")["parts"]["instruction holds"])
