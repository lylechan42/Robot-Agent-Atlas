"""Recount terrense/rua-crossbench at 118ff65fa8f239e4bfbd589d5aedea7a358d6988.

Run with a checkout root as argument. No model, simulation or video run.
"""
from collections import Counter, defaultdict
import csv
from itertools import product
import json
from pathlib import Path
import sys

root = Path(sys.argv[1]) / "docs"
batch = root / "ablate32-full"


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


cases = rows(batch / "cases.csv")
policies = ("bare", "rua", "nomem", "nocf")
cases_by_name = {c["name"]: c for c in cases}
paired = defaultdict(dict)
for c in cases:
    paired[c["task"], c["init"], c["condition"]][c["policy"]] = c
assert len(cases) == len(cases_by_name) == 32
assert set(paired) == set(product(["soup", "bowl"], ["10", "31"], ["clean", "miss"]))
for key, arms in paired.items():
    assert set(arms) == set(policies)
    assert len({c["sha256_initial"] for c in arms.values()}) == 1

traces = defaultdict(list)
for r in rows(batch / "replay.csv"):
    traces[r["name"]].append(r)
assert traces.keys() == cases_by_name.keys()
lifts = Counter()
for name, steps in traces.items():
    c = cases_by_name[name]
    assert len(steps) == int(c["decisions"])
    assert sum(int(r["injected_ticks"]) for r in steps) == (13 if c["condition"] == "miss" else 0)
    edits = [int(r["step"]) for r in steps if int(r["injected_ticks"])]
    if edits and any(r["phase"] == "lift" and r["status"] == "reached" and
                     int(r["step"]) > max(edits) for r in steps):
        lifts[c["policy"]] += 1
print("32 trials, Qwen3.5-0.8B. Native passes, calls, post-injection lift receipts, post-injection passes.")
for policy in policies:
    group = [c for c in cases if c["policy"] == policy]
    passes = [c for c in group if int(c["official"])]
    print(policy, [c["name"] for c in passes], sum(int(c["requests"]) for c in group),
          lifts[policy], sum(int(c["injected"]) for c in passes))
    assert all(int(c["injected"]) == (c["condition"] == "miss") for c in group)

queries = [r for r in rows(batch / "evidence.csv")
           if r["episode"].endswith("-rua") and r["query"] == "True"]
failed = rows(batch / "memory_gates.csv")
assert len(queries) == sum(int(g["rua"]["queries"]) for g in paired.values())
print("Full queries, nonempty reads, writes", len(queries),
      sum(int(r["bank_size"]) > 0 for r in queries),
      sum(int(g["rua"]["writes"]) for g in paired.values()))
print("Reported first exclusions", dict(sorted(Counter(r["first_exclusion"] for r in failed).items())))
for arm in ("nomem", "nocf"):
    pairs = [r for r in rows(batch / "paired_ablations.csv") if r["other"].endswith("-" + arm)]
    assert {(row["full"], row["other"]) for row in pairs} == {
        (g["rua"]["name"], g[arm]["name"]) for g in paired.values()}
    print(arm, "reported equal controls", sum(r["all_controls_equal"] == "True" for r in pairs),
          "equal choice sequences", sum(g["rua"]["choices"] == g[arm]["choices"] for g in paired.values()),
          "native outcome flips", sum(g["rua"]["official"] != g[arm]["official"] for g in paired.values()))

print("Separate Qwen3-1.7B Spatial passes. Native pass IDs and off-menu proposals, admitted, dispatched.")
episodes = {r["id"]: r for r in rows(root / "qwen3/episodes.csv")}
for v in (19, 20):
    items = json.loads((root / f"qwen3/spatial{v}-options.json").read_text())["episodes"]
    group = [episodes[r["id"]] for r in items]
    assert len(group) == 10 and {int(r["task"]) for r in group} == set(range(10))
    assert {(r["model"], r["scene_or_suite"], r["seed"], r["trial_or_mode"]) for r in group} == {
        ("Qwen3-1.7B-Q8_0", "libero_spatial", "0", "0")}
    assert len({r["rua"] for r in group}) == 1
    metrics = [sum(d["off_menu_" + field] for ep in items for d in ep["decisions"])
               for field in ("proposals", "accepted", "dispatched")]
    print(group[0]["rua"], [r["task"] for r in group if r["outcome"] == "success"], *metrics)
