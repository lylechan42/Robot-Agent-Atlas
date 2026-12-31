"""Read two public LIBERO submissions, their declared training coverage and SPARTA's cost chart."""
from collections import Counter
import json
from pathlib import Path
import sys

from lxml import html


root = Path(sys.argv[1])
suites = {"libero_spatial": "spatial", "libero_object": "object", "libero_goal": "goal", "libero_10": "long"}


def span(value):
    lo, hi = map(int, value.split("-"))
    return range(lo, hi + 1)


def trials(kind):
    rows = [json.loads(s) for s in (root / f"{kind}-results.jsonl").read_text().splitlines()]
    results = {r["sample"]: r["success"] for r in rows}
    assert len(results) == len(rows) == 2000
    assert all(isinstance(value, bool) for value in results.values())
    setup = json.loads((root / f"{kind}-submission.json").read_text())
    return results, setup


sft, a = trials("sft")
rl, b = trials("rl")
assert a["software"] == b["software"]
for key in ("budget", "sampling", "max_steps", "extra_models"):
    assert a["protocol"][key] == b["protocol"][key]
config = json.loads((root / "libero_all_train.json").read_text())["env"]
pool = {f"{suites[s]}-{i:02d}-{j:02d}" for s in config["suite"]
        for i in span(config["task_id"]) for j in span(config["trial_id"])}
assert set(sft) == set(rl) == pool
print("Configured training pool overlap by ID", len(pool))
print("Suite, SFT, RL, both, RL only, SFT only, neither")
for key in [*suites.values(), "all"]:
    counts = Counter((sft[k], rl[k]) for k in sft if key == "all" or k.startswith(key+"-"))
    lost, won, both = counts[1, 0], counts[0, 1], counts[1, 1]
    print(key, both + lost, both + won, both, won, lost, counts[0, 0])

chart = html.parse(str(root / "sparta.html"))
data = json.loads(chart.xpath('//*[@id="rt-data"]/text()')[0])
points = {p["id"]: p for p in data["points"]}
print("SPARTA chart, score, cost entries, USD per entry")
for key in ("base", "spartaLow", "sparta", "astra"):
    trial = points[key]
    assert abs(trial["total"] / trial["trials"] - trial["usd"]) < .0001
    print(key, trial["score"], trial["trials"], trial["usd"])
print("Cost ratio using the two xhigh/Astra chart points",
      round(points["astra"]["usd"] / points["sparta"]["usd"], 2))
for k, v in data["passK"]["overall"].items():
    print(k, "pass@16", v["passk"][-1], "tasks solved", v["tasksSolved"])
