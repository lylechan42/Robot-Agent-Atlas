"""Audit public Raiden episode metadata. Input is a local dataset root."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path

import pyarrow.parquet as pq


FAMILIES = ("pi05", "vla_foundry", "flexpi", "cosmos3")
ASPIRE = "simbench__aspire_astra62"
COMMON = ["ic_distribution", "ic_id", "run_id", "formal_id", "station",
          "verdict", "success", "progress"]
# The release plan specifies 35 conditions in each of two distributions per task.
PER_CELL = 35
DISTRIBUTIONS = ("ID", "OOD")


def load(root, path, columns):
    data = root / path
    print("SHA256", sha256(data.read_bytes()).hexdigest(), path)
    return pq.ParquetFile(data).read(columns=columns).to_pylist()


def task_names(aspire, lerobot):
    # ASPIRE uses task names. LeRobot uses the full instruction. Learn a label
    # crosswalk from shared IDs only if every instruction maps unambiguously.
    labels = defaultdict(set)
    for r in aspire:
        labels[r["ic_distribution"], r["ic_id"]].add(r["task"])
    matches = defaultdict(set)
    for r in lerobot:
        matches[r["prompt"]].update(labels[r["ic_distribution"], r["ic_id"]])
    if any(len(names) != 1 for names in matches.values()):
        raise ValueError("Missing or ambiguous instruction to task mapping")
    names = {prompt: next(iter(ts)) for prompt, ts in matches.items()}
    if len(names) != 9 or set(names.values()) != {r["task"] for r in aspire}:
        raise ValueError("Expected nine distinct tasks shared by both files")
    return names


def main(root):
    aspire = load(root, "aspire/episodes/index.parquet",
                  COMMON + ["task", "policy", "has_trajectory", "trajectory_match"])
    raw = load(root, "meta/episodes/chunk-000/file-000.parquet",
               ["eval/" + k for k in COMMON + ["prompt", "policy_family"]])
    lerobot = [{k.removeprefix("eval/"): v for k, v in row.items()} for row in raw]
    labels = task_names(aspire, lerobot)
    for r in lerobot:
        r["task"] = labels[r["prompt"]]
        r["policy"] = r["policy_family"]

    policies = (*FAMILIES, ASPIRE)
    keys = {p: set() for p in policies}
    runs = set()
    cells = defaultdict(set)
    same_start = defaultdict(set)
    for r in lerobot + aspire:
        task, d, ic, p = r["task"], r["ic_distribution"], r["ic_id"], r["policy"]
        if not ic or not r["run_id"] or d not in DISTRIBUTIONS:
            raise ValueError("Missing ID or unexpected distribution")
        if r["run_id"] in runs or (task, d, ic) in keys[p]:
            raise ValueError(f"Duplicate run or policy-condition pair in {task} {d}")
        if r["verdict"] not in ("success", "failure") or r["success"] != (r["verdict"] == "success"):
            raise ValueError("Missing or inconsistent human verdict")
        runs.add(r["run_id"])
        keys[p].add((task, d, ic))
        cells[task, d, p].add(ic)
        same_start[task, d, ic].add((r["formal_id"], r["station"]))

    plan = len(labels) * len(DISTRIBUTIONS) * PER_CELL
    print(f"\nPolicy slots: {len(runs)}/{plan * len(policies)}. Missing: {plan * len(policies) - len(runs)}")
    for p in policies:
        print(f"{p}: {len(keys[p])}/{plan}. Missing: {plan - len(keys[p])}")
    for name, rows in [("LeRobot", lerobot), ("ASPIRE", aspire)]:
        mismatch = sum(r["success"] != (r["progress"] == 1) for r in rows)
        print(f"{name} rows: {len(rows)}. Verdict differs from progress == 1: {mismatch}")

    shared4 = set.intersection(*(keys[p] for p in FAMILIES))
    shared5 = shared4 & keys[ASPIRE]
    print("\nTask distribution | pi05 Foundry FlexPi Cosmos3 ASPIRE | shared4 shared5 union")
    for task in sorted(labels.values()):
        for d in DISTRIBUTIONS:
            groups = [cells[task, d, p] for p in policies]
            if max(map(len, groups)) > PER_CELL:
                raise ValueError(f"More than {PER_CELL} starts per policy in {task} {d}")
            print(task, d, "|", *map(len, groups), "|",
                  len(set.intersection(*groups[:-1])), len(set.intersection(*groups)),
                  len(set.union(*groups)))
    print("\nUnique keys across policies:", len(same_start))
    for name, group in [("All four LeRobot policies", shared4), ("All five policies", shared5)]:
        n_id = sum(d == "ID" for _, d, _ in group)
        print(f"{name}: {len(group)} ({n_id} ID, {len(group)-n_id} OOD)")
    print("Four-way keys without ASPIRE:", len(shared4 - keys[ASPIRE]))
    print("ASPIRE keys outside the four-way set:", len(keys[ASPIRE] - shared4))
    print("Five-way keys with different station or formal ID:",
          sum(len(same_start[key]) != 1 for key in shared5))

    in_five = [r for r in aspire if (r["task"], r["ic_distribution"], r["ic_id"]) in shared5]
    for name, rows in [("All ASPIRE", aspire), ("Five-way ASPIRE", in_five)]:
        trace = Counter(r["trajectory_match"] for r in rows)
        marked = sum(r["has_trajectory"] for r in rows)
        print(f"{name}: {marked}/{len(rows)} marked with trajectories,", dict(sorted(trace.items())))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    main(parser.parse_args().root)
