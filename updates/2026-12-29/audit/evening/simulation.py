"""Recount public, revision-pinned records. Pass the directory with files from simulation-inputs.tsv."""
import itertools
import json
from pathlib import Path
from statistics import mean
import sys
import tarfile

root = Path(sys.argv[1])


def read_jsonl(filename, key):
    records = [json.loads(line) for line in (root / filename).read_text().splitlines()]
    index = {r[key]: r for r in records}
    assert len(index) == len(records) == 419
    return index


def twintrial():
    meta = read_jsonl("metadata.jsonl", "case_id")
    labels = json.loads((root / "results_franka419-closed_cases.json").read_text())
    label = {r["case_id"]: r["label"] for r in labels}
    assert len(label) == 419
    assert label.keys() == meta.keys()
    assert all(label[k] == meta[k]["label_success_30s"] for k in label)
    repeated = {}
    for r in labels:
        if "_L06_" in r["case_id"]:
            repeated.setdefault(r["cell"], []).append(r["label"])
    pairwise = [a == b for v in repeated.values() for a, b in itertools.combinations(v, 2)]
    print("TwinTrial repeated hardware", len(repeated), "cells", sum(map(len, repeated.values())), "trials",
          sum(pairwise), "agreements in", len(pairwise), "within-cell pairs")
    positives = sum(label.values())
    print("TwinTrial human positives, anytime / 30s", sum(r["label_success_anytime"] for r in meta.values()), positives)
    for model in ("ctrl-world", "ego-100k", "ego-20k", "wan-init", "ego-20k-real-rollouts"):
        rows = read_jsonl(f"results_franka419-closed_{model}_verdicts.jsonl", "case_id")
        assert rows.keys() == label.keys()
        assert all(r["label"] == label[k] for k, r in rows.items())
        false_success = sum(not label[k] and r["success"] for k, r in rows.items())
        false_failure = sum(label[k] and not r["success"] for k, r in rows.items())
        matched = len(label) - false_success - false_failure
        print(model, f"agree {matched}/419 ({100 * matched / 419:.1f}%)", "false success", false_success, "false failure", false_failure)


def phase_four():
    scores = {}
    with tarfile.open(root / "synth.tar.gz") as archive:
        for member in archive:
            if "/phase4/runs/" not in member.name or not member.name.endswith(".json"):
                continue
            r = json.load(archive.extractfile(member))
            assert r["done"] and r["test_state_seed"] == 9100 and r["val_state_seed"] == 9000
            key = r["arch"], r["task"], r["arm"], r["controller"], r["seed"]
            assert key not in scores
            best = max(r["val"], key=lambda s: (r["val"][s], -int(s)))
            assert int(best) == r["selected"]["max"]
            scores[key] = []
            for step in ("60000", "200000", best):
                assert len(r["test"][step]) == 100
                scores[key].append(sum(r["test"][step]))
    assert len(scores) == 150
    print("Phase 4 mean paired differences in percentage points at 60k, 200k and validation-selected checkpoints")
    for arch, task in itertools.product(("mlp", "rnn"), ("can", "square")):
        for method, baseline in [("ctrl", "human"), ("noisy", "ctrl")]:
            if arch == "rnn" and method == "noisy":
                continue
            seeds = range(20, 30 if arch == "mlp" and method == "ctrl" else 25)
            def score(arm, seed, i):
                programs = "-" if arm == "human" else "abc"
                return mean(scores[arch, task, arm, p, seed][i] for p in programs)
            diffs = [mean(score(method, seed, i) - score(baseline, seed, i) for seed in seeds) for i in range(3)]
            print(arch, task, method, "minus", baseline, len(seeds), "seeds", *(f"{d:+.1f}" for d in diffs))


def table_sensitivity():
    # LitchiCore v2 Table 3, each pair of means summarizes three development pairs.
    times = [(114.4, 76.6), (36.4, 25.9), (20.8, 16.8), (14.8, 24.4), (30.5, 23.7), (22.1, 16.4)]
    for subset in (times, times[1:]):
        savings = sum(x - y for x, y in subset) / sum(x for x, y in subset)
        print("LitchiCore", len(subset), "tasks, savings from rounded means", f"{savings:.1%}")
    # ABot-Sim 0 Table 12b. Order M1,0 M0,3 M0,5 M1,5.
    hardware = [90, 71.67, 91.67, 93.33]
    for name, rates in [("original", [51.67, 71.67, 88.33, 78.33]), ("hull", [76.67, 73.33, 88.33, 95])]:
        pairs = itertools.combinations(range(4), 2)
        agree = sum((rates[i] - rates[j]) * (hardware[i] - hardware[j]) > 0 for i, j in pairs)
        mae = mean(abs(a - b) for a, b in zip(hardware, rates))
        print("ABot-Sim 0", name, f"ordering {agree}/6, MAE {mae:.2f} points")


if __name__ == "__main__":
    twintrial()
    phase_four()
    table_sensitivity()
