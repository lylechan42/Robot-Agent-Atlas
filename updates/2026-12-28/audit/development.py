"""Recount the public tables without running the simulators. Pass the input folder."""
import csv
import json
from pathlib import Path
from statistics import mean
import sys

folder = Path(sys.argv[1])
with (folder / "telos-seeds.csv").open(newline="") as stream:
    rows = list(csv.DictReader(stream))
assert sorted(int(r["seed"]) for r in rows) == list(range(100, 146))
assert all(int(r[c + "_steps"]) == 10800 for c in ("lifelong", "primitive") for r in rows)
print("Telos. Training pairs", len(rows))
for c in ("lifelong", "masked", "primitive"):
    goals = sum(round(10 * float(r[c + "_success"])) for r in rows)
    print(c, goals, "of", len(rows) * 10)
for c in ("primitive", "masked"):
    deltas = [round(10 * (float(r["lifelong_success"]) - float(r[c + "_success"]))) for r in rows]
    print("discovery vs", c, "pp", round(10 * mean(deltas), 1), "pairs ahead/tied/behind",
          sum(x > 0 for x in deltas), deltas.count(0), sum(x < 0 for x in deltas))
print("learners calling options", sum(float(r["lifelong_option_calls"]) > 0 for r in rows))
for c in ("lifelong", "primitive"):
    print(c, "mean updates", round(mean(int(r[c + "_updates"]) for r in rows), 1))


def read(name):
    return json.loads((folder / name).read_text(encoding="utf-8"))


archive = read("robocoder-dev.json")
print("robocoder. Public development archive", len(archive), "rows across",
      len({(r["agent"], r["task"]) for r in archive}), "agent/task pairs")
print("Current index entries", len(read("robocoder-current.json")))
print("Verification flag", read("robocoder-gate.json")["verify_ok"])

print("Chamber. Blender builds")
builds = [r for r in read("chamber-live.json")["trials"] if r["step"] == "D"]
for r in builds:
    subs = {k: v for k, v in r["rewards"].items() if k != "success"}
    failed = [k for k, v in subs.items() if v < 0.9999]
    assert subs and bool(r["success"]) == (not failed)
    print(r["task"], r["model"], "checks", len(subs), "below threshold", failed)
runs = read("chamber-matched.json")["runs"]
a, b = runs["harbor_k8_n4"], runs["chamber_k8_w4"]
assert a["episodes"] == b["episodes"] == 8
print("Same concurrency. Harness wall seconds", a["wall_sec"], b["wall_sec"],
      "ratio", round(a["wall_sec"] / b["wall_sec"], 2))
