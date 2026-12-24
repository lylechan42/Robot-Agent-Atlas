"""Recompute means from the authors' frozen CSV and JSON summaries."""
import argparse
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean


def load_verified(folder, name):
    with Path(__file__).with_name("support.tsv").open(encoding="utf-8-sig") as f:
        record = next(r for r in csv.DictReader(f, delimiter="\t") if r["file"] == name)
    data = (folder / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != record["sha256"]:
        raise ValueError(f"{name} differs from the reviewed file")
    return data.decode("utf-8-sig")


def rank(values):
    order = sorted(values)
    if len(set(order)) != len(order):
        raise ValueError("Expected distinct ranks in the seven published metrics")
    return [order.index(v) for v in values]


def audit_filters(folder):
    data = json.loads(load_verified(folder, "libero_curation_results.json"))
    metrics = data["metrics"]
    print("LIBERO    Three seeds per metric, 30 trials per seed")
    print("Metric                  AUROC   Mean success   Kept clean")
    auc, success = [], []
    for label, values in metrics.items():
        auc.append(values["auroc"])
        success.append(mean(values["seed_rates"]))
        print(f"{label:22} {auc[-1]:6.4f} {100 * success[-1]:12.2f}% {values['n_clean_selected']:11}")
    n = len(metrics)
    squares = sum((a - b) ** 2 for a, b in zip(rank(auc), rank(success), strict=True))
    print(f"Spearman rho from unrounded values = {1 - 6 * squares / (n * (n*n-1)):+.5f}")
    print("Manuscript reports 16 clean examples, code specifies 20, largest selected count is 19.")


def grouped(rows, keys, score):
    values = defaultdict(dict)
    for row in rows:
        label = " / ".join(row[k] for k in keys)
        seed = row["seed"]
        if seed in values[label]:
            raise ValueError(f"Repeated seed {seed} in {label}")
        values[label][seed] = float(row[score])
    for label, seeds in sorted(values.items()):
        print(f"{label:35} {len(seeds):2} seeds   {100 * mean(seeds.values()):6.2f}%")


def main(folder):
    audit_filters(folder)
    print("\nSmoothness    Per-seed best score, nocuration is a second random half")
    records = csv.DictReader(load_verified(folder, "train_results_all.csv").splitlines())
    grouped(records, ("arch", "condition"), "best")
    print("\nPush2D    MLP only, zero-corruption controls counted once")
    raw = csv.DictReader(load_verified(folder, "results.csv").splitlines())
    records = (r for r in raw if r["corruption"] == "clean" or float(r["rho"]) > 0)
    grouped(records, ("corruption", "rho"), "closed_loop_success")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Local folder containing the three public result files")
    main(parser.parse_args().folder)
