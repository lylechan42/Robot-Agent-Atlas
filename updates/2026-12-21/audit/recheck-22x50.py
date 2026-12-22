"""Reproduce the paired offline comparisons from public summary tables.

python3 recheck-22x50.py                       # fetch the 13 pinned files
python3 recheck-22x50.py --local /path/to/tree # directory with cases/ and results/
Add --out <directory> to write TSV tables, including all tie-break orders.
Nothing here runs the agent, reconstructs a physical state, or reruns a policy.
"""

import argparse
import csv
import hashlib
import io
import itertools
from collections import Counter
from pathlib import Path
from statistics import median
from urllib.request import urlopen


REVISION = "ee4950e09edbb24f1bf42d3ae5dfdff02028d5d1"
URL = "https://huggingface.co/datasets/YuhengSSS/robodojo-22x50-sys2-sys1-eval/resolve/"
# The first nine files match the 12-20 analysis byte-for-byte. Both 42x5 files
# were already present at 71d0f77bb8d87a3032620d667f01a0d6b3d358cf as well.
SHA256 = {
    "cases/cases_22x50.txt": "05e0f4514f63d4359b47091429891677ccc8f16bb4cb3f44521b278bc5f8c79a",
    "results/s2_only.csv": "5adc2e797061af7678df9e5aba86d351e3f17ae7edd458c432e32e9361f57a42",
    "results/s2_walloss_fixed.csv": "35fe01731811c5f952eaa4a70c400f0d1d69520f4cc7ccf1953e74e449dd1bb7",
    "results/s2_era0_A.csv": "b1969be16587579d232b44534991ea43ceefc407bdc3aa182ed924ca5a5ca755",
    "results/s2_era0_B.csv": "8e3bfbc4b818998de31efd8269d7d7753dc3e1143603fc7b3d8173703fadcc67",
    "results/s2_gigabrain_A.csv": "8a390dd3fe8aa9f9ab1c2a66dcdc6bf9009d85e830b3203d3c0060abf42c6a79",
    "results/s2_gigabrain_B.csv": "a76d9a51b3418870d08a844873870607c2cd4b607be9a6b0f759c82f83002e20",
    "results/s2_worldscape_A.csv": "d40f2336caf0b27af384a7afc1488627fdb6d6221984653652e2807492611ab1",
    "results/s2_worldscape_B.csv": "2d78bdcd3730cdb4ed8f770ba5cd36b2b7dfdd5181dfd0ebd3eb69d554ed5397",
    "results/s2_atom_v5_mc3000_22x45_A.csv": "99bcf96f194d967eb1d0f56d5596cef84ce98ccc3dac7416ebd5a608f0a47e35",
    "results/s2_atom_v5_mc3000_22x45_B.csv": "62d7c5d39a7321d11284f03dbbe63d3ee9f4e4e972bd642a7df4ca42fb13a051",
    "results/s2_atom_v5_mc3000_42x5_A.csv": "5638a47c0b1979469c74b2a53bdb79d405206c4ad3087adc55453bc5423cde15",
    "results/s2_atom_v5_mc3000_42x5_B.csv": "1afe4511460028b275bf8419030504bc36f824e584d7da16c514f06d0f0f4236",
}
ARMS = ("only", "walloss_fixed", "era0", "gigabrain", "worldscape", "atom_v5_mc3000")
FULL, OTHER, MISSING = "full", "other", "missing"


def read(name, directory):
    if directory is not None:
        data = (directory / name).read_bytes()
    else:
        with urlopen(URL + REVISION + "/" + name, timeout=60) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != SHA256[name]:
        raise ValueError("Unexpected SHA-256 for " + name)
    return data.decode("utf-8-sig")


def layout_id(case):
    return int(case.split("__")[-1][1:])


def load_tables(directory):
    case_list = read("cases/cases_22x50.txt", directory).splitlines()
    cases = set(case_list)
    if len(case_list) != 1100 or len(cases) != 1100:
        raise ValueError("Expected 1,100 distinct case IDs")
    scores = {}
    for arm in ARMS:
        values = {}
        for path in SHA256:
            if not path.startswith("results/s2_" + arm):
                continue
            for row in csv.DictReader(io.StringIO(read(path, directory))):
                case = row["case_id"]
                if case in values:
                    raise ValueError(f"Duplicate case in {arm}: {case}")
                raw = row["normalized_score"]
                score = float(raw) if raw else None
                if int(row["success"]) != int(score == 1.0):
                    raise ValueError(f"Success definition mismatch in {arm}: {case}")
                if arm == ARMS[-1]:
                    # The 42x5 panel also includes 20 non-target tasks. Do not
                    # count their 100 rows or substitute other Atom settings.
                    first_five = "__standard__" in case and layout_id(case) < 5
                    if first_five != ("42x5" in path):
                        raise ValueError(f"Unexpected batch for {case}")
                values[case] = MISSING if score is None else FULL if score == 1.0 else OTHER
        expected = 1200 if arm == ARMS[-1] else 1100
        if len(values) != expected or not cases.issubset(values):
            raise ValueError("Unexpected coverage for " + arm)
        scores[arm] = {c: values[c] for c in cases}
    return cases, scores


def paired(left, right, sample):
    counts = Counter((left[c], right[c]) for c in sample)
    return [counts[a, b] for a in (FULL, OTHER, MISSING) for b in (FULL, OTHER, MISSING)]


def pair_summary(left, right, sample):
    both, loss_scored, loss_blank, gain_scored, _, _, gain_blank, _, _ = paired(left, right, sample)
    gain, loss = gain_scored + gain_blank, loss_scored + loss_blank
    return [len(sample), both + loss, both + gain, gain, loss, gain - loss,
            sum(left[c] == MISSING for c in sample), sum(right[c] == MISSING for c in sample)]


def selectors(arms, cases, scores):
    """Choose the arm with most training successes per task, then test on held-out layouts."""
    by_case = {}
    tie_totals = dict.fromkeys(itertools.permutations(arms), 0)
    task_choices = []
    oracle_task = 0
    tasks = sorted({case.split("__")[0] for case in cases})
    for task in tasks:
        pool = {c for c in cases if c.split("__")[0] == task}
        if len(pool) != 50:
            raise ValueError("Unexpected task size " + task)
        oracle_task += max(sum(scores[a][c] == FULL for c in pool) for a in arms)
        for fold in range(5):
            holdout = {c for c in pool if layout_id(c) % 5 == fold}
            if len(holdout) != 10:
                raise ValueError("Unexpected fold size " + task)
            train = {a: sum(scores[a][c] == FULL for c in pool - holdout) for a in arms}
            test = {a: sum(scores[a][c] == FULL for c in holdout) for a in arms}
            # max returns the first arm in a tied order. Each order is fixed
            # globally across all tasks and folds, independent of test scores.
            for order in tie_totals:
                tie_totals[order] += test[max(order, key=train.get)]
            chosen = max(arms, key=train.get)
            task_choices.append([len(arms), task, fold, chosen, train[chosen],
                                 sum(v == train[chosen] for v in train.values()),
                                 test[chosen], test[arms[0]]])
            for case in holdout:
                by_case[case] = scores[chosen][case]
    if set(by_case) != cases or tie_totals[arms] != sum(v == FULL for v in by_case.values()):
        raise ValueError("Incomplete or inconsistent case panel")
    oracle_case = sum(any(scores[a][c] == FULL for a in arms) for c in cases)
    return by_case, task_choices, tie_totals, oracle_task, oracle_case


def write(out, name, header, rows):
    if out:
        with (out / (name + ".tsv")).open("w", newline="", encoding="utf-8") as fp:
            writer = csv.writer(fp, delimiter="\t", lineterminator="\n")
            writer.writerow(header)
            writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    cases, scores = load_tables(args.local)
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
    write(args.out, "inputs-22x50", ["file", "sha256", "url"],
          [[path, digest, URL + REVISION + "/" + path] for path, digest in SHA256.items()])
    direct = scores["only"]
    ref = sum(v == FULL for v in direct.values())
    all_scored = {c for c in cases if all(values[c] != MISSING for values in scores.values())}
    old_cases = {c for c in cases if "__standard__" in c and layout_id(c) < 5}
    if len(old_cases) != 110:
        raise ValueError("Unexpected number of retained 42x5 cases")
    choices, orders, sensitivity = [], [], []
    for arm_list in (ARMS[:-1], ARMS):
        n = len(arm_list)
        result, rows, totals, oracle_task, oracle_case = selectors(arm_list, cases, scores)
        scores[f"selector{n}"] = result
        choices.extend(rows)
        orders.extend([n, ",".join(order), total] for order, total in totals.items())
        v = list(totals.values())
        sensitivity.append([n, totals[arm_list], min(v), median(v), max(v), sum(t < ref for t in v),
                            v.count(ref), sum(t > ref for t in v), oracle_task, oracle_case])
    write(args.out, "choices-22x50", ["arms", "task", "fold", "chosen", "train_full", "tied_arms",
                                     "test_full", "test_direct_full"], choices)
    write(args.out, "orders-22x50", ["arms", "tie_order", "test_full"], orders)
    write(args.out, "sensitivity-22x50",
          ["arms", "default", "min", "median", "max", "below_direct", "equal_direct",
           "above_direct", "oracle_by_task", "oracle_by_case"], sensitivity)
    pair_rows, matrix = [], []
    for name, right in scores.items():
        left = direct
        left_name = "only"
        comparisons = [(left_name, left)]
        if name == "selector6":
            comparisons.append(("selector5", scores["selector5"]))
        for left_name, left in comparisons:
            matrix.append([left_name, name] + paired(left, right, cases))
            subsets = {
                "all": cases,
                "both_scored": {c for c in cases if MISSING not in (left[c], right[c])},
                "six_scored": all_scored,
                "42x5_overlap": old_cases,
                "22x45": cases - old_cases,
            }
            if name.startswith("selector"):
                for fold in range(5):
                    subsets[f"fold{fold}"] = {c for c in cases if layout_id(c) % 5 == fold}
            for sample, ids in subsets.items():
                pair_rows.append([left_name, name, sample] + pair_summary(left, right, ids))
    states = (FULL, OTHER, MISSING)
    write(args.out, "matrix-22x50", ["left", "right"] + [a + "_" + b for a in states for b in states], matrix)
    columns = ["left", "right", "sample", "n", "left_full", "right_full", "gain", "loss", "net",
               "left_missing", "right_missing"]
    write(args.out, "paired-22x50", columns, pair_rows)
    for row in [columns] + pair_rows:
        if row[2] not in ("42x5_overlap", "22x45"):
            print(*row, sep="\t")
    for row in sensitivity:
        print("tie sensitivity and oracles", *row, sep="\t")


if __name__ == "__main__":
    main()
