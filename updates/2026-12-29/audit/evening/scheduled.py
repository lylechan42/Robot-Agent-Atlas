"""Recount two LIBERO releases and test the training-split arithmetic in three papers."""
from collections import Counter
from pathlib import Path
import csv
import hashlib
import json
import sys

root = Path(sys.argv[1])
with Path(__file__).with_name("scheduled-inputs.tsv").open(encoding="utf-8-sig") as index:
    for r in csv.DictReader(index, delimiter="\t"):
        if hashlib.sha256((root / r["file"]).read_bytes()).hexdigest() != r["sha256"]:
            raise ValueError(r["file"])


def index_by_sample(rows):
    keys = {r["sample"]: r for r in rows}
    assert len(keys) == len(rows) == 2000
    return keys


def outcomes(group):
    name = "pocketrua-" + group
    prefix = name + "-libero-eval-results_"
    with (root / ("RUA-Leaderboards_data_libero_results_" + name + ".csv")).open() as f:
        board = index_by_sample(list(csv.DictReader(f)))
    raw = index_by_sample([json.loads(x) for x in (root / (prefix + "results.jsonl")).read_text().splitlines()])
    protocol = json.loads((root / (prefix + "submission.json")).read_bytes())["protocol"]
    assert protocol["trained_on_eval_init_states"]
    assert board.keys() == raw.keys()
    assert all(int(r["success"]) == raw[k]["success"] for k, r in board.items())
    print(name, sorted(Counter(r["end_reason"] for r in raw.values()).items()))
    return {k: v["success"] for k, v in raw.items()}, protocol


a, p = outcomes("0-8b")
b, q = outcomes("2b")
for key in ["max_steps", "budget", "extra_models", "sampling"]:
    assert p[key] == q[key], key
assert set(a) == set(b) == {
    f"{suite}-{task:02d}-{idx:02d}" for suite in ("goal", "long", "spatial", "object")
    for task in range(10) for idx in range(50)
}
print("Count, 0.8B, 2B, 0.8B only, 2B only")
for label, ids in [("all", range(50)), ("RL range", range(40)), ("outside RL", range(40, 50))]:
    for suite in ["", "goal", "long", "spatial", "object"]:
        s = [k for k in a if k.startswith(suite) and int(k.split("-")[-1]) in ids]
        print(label, suite or "combined", len(s), sum(a[k] for k in s), sum(b[k] for k in s),
              sum(a[k] and not b[k] for k in s), sum(b[k] and not a[k] for k in s))

# The next four checks use aggregate cells transcribed from the cited papers.
print("GoodRUA Tables 2-3, total hours ratio, time to 92% ratio", round(31.36 / 13, 2), round(31.36 / 6.28, 2))
print("MidRobo Table 9, implied hits in training range and held-out range")
for model, all_rate, held_rate in [("Aligned Qwen", 44.80, 46.25), ("Aligned MidRobo", 60.70, 49.00)]:
    print(model, round(20 * all_rate) - round(4 * held_rate), "of 1600,", round(4 * held_rate), "of 400")
print("RUA-RSI Table A6, common successes, common misses", 111 - 27, 420 - 111 - 63)
assert 111 - 27 == 147 - 63
print("RoboNCAP Table 6, transient goal hits, final completions with a signal", 213 - 196, 196 - 99)
assert 196 - 99 == 12 + 12 + 73
