"""Recount public result records. Does not run agents or simulators.

Use Python 3.10+ with pyarrow installed. The default fetches pinned public
metadata. Pass --local DIR to use copies named as in inputs-hf.tsv.
"""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
from statistics import median
from urllib.request import urlopen
import csv
import gzip
import hashlib
import io
import json

import pyarrow.parquet as pq


def inputs(directory):
    results = {}
    with Path(__file__).with_name("inputs-hf.tsv").open(encoding="utf8") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            name = row["name"]
            if directory:
                data = (directory / name).read_bytes()
            else:
                with urlopen(row["url"], timeout=60) as response:
                    data = response.read()
            if hashlib.sha256(data).hexdigest() != row["sha256"]:
                raise ValueError("Source changed: " + name)
            results[name] = data
    return results


def read_csv(blob):
    return list(csv.DictReader(io.StringIO(blob.decode("utf-8-sig"))))


def records(blob):
    return [json.loads(line) for line in blob.splitlines()]


def keyed(rows, keys):
    mapping = {tuple(r[k] for k in keys): r for r in rows}
    if len(mapping) != len(rows):
        raise ValueError("Non-unique identifier: " + str(keys))
    return mapping


def xr1(files):
    # Read the static public results only. No website code is executed.
    results = json.JSONDecoder().raw_decode(files["xr1-raw.html"].decode().split("const D = ", 1)[1])[0]
    episodes = results["episodes"]
    keyed(episodes, ["id"])
    attempts = [a for e in episodes for a in e["attempts"]]
    handovers = [a["takeover"] for a in attempts if a.get("takeover")]
    successful = [h for h in handovers if h["success"]]
    print("XR-1 tasks, episodes, attempts, retries:", len({e["task"] for e in episodes}),
          len(episodes), len(attempts), sum(len(e["attempts"]) > 1 for e in episodes))
    print("Recovered episodes, code-only completions, handovers, XR-1 completions:",
          sum(any(a["recovered"] for a in e["attempts"]) for e in episodes),
          sum(any(a["code"] for a in e["attempts"]) for e in episodes),
          len(handovers), len(successful))
    print("Steps completed after successful handover:", sorted(h["xr1_steps"] for h in successful))


def hexashell(files):
    rows = read_csv(files["hex-selection.csv"])
    keyed(rows, ["cell"])
    replay = [r for r in rows if r["success"]]
    passed = [r for r in replay if r["success"] == "True"]
    motion = [r for r in passed if r["decision"] not in {"position", "orientation", "action_sequence"}]
    print("HexaShell seeds, replayed, success, motion pass, accepted:",
          len(rows), len(replay), len(passed), len(motion), sum(r["decision"] == "accepted" for r in motion))
    print("Replayed candidate outcomes:", dict(sorted(Counter(r["decision"] for r in replay).items())))


def supervision(files):
    rows = pq.read_table(io.BytesIO(files["taichu-index.parquet"]),
                         columns=["trajectory_id", "subset", "num_train_turns", "environment_success", "termination_reason"]).to_pylist()
    keyed(rows, ["trajectory_id"])
    counts = Counter((r["environment_success"], r["termination_reason"]) for r in rows)
    failures = [r for r in rows if not r["environment_success"]]
    turns = sum(r["num_train_turns"] for r in rows)
    failed_turns = sum(r["num_train_turns"] for r in failures)
    print("Taichu subsets, episodes, failures, train turns, from failures, share:",
          len({r["subset"] for r in rows}), len(rows), len(failures), turns, failed_turns, f"{failed_turns/turns:.1%}")
    print("Task outcome and stop reason:", dict(sorted(counts.items())))
    rl = json.loads(files["taichu-rl.json"])
    print("RL starts by split:", {s: sum(r["starts"] for r in rl["groups"] if r["split"] == s) for s in ["train", "validation"]})


def pear(files):
    original = keyed(read_csv(files["oar-pear-index.csv"]), ["native_episode_id"])
    catalogue = keyed(records(gzip.decompress(files["pear-real.jsonl.gz"])), ["native_episode_id"])
    if original.keys() != catalogue.keys():
        raise ValueError("PEAR source and catalog IDs differ")
    for case, r in catalogue.items():
        for col in ["model", "evaluation", "outcome", "termination_reason", "trial", "layout", "object"]:
            if str(r[col]) != original[case][col]:
                raise ValueError(f"PEAR mismatch {case} in {col}")
    rows = catalogue.values()
    print("PEAR matched trials, training eligible:", len(rows), sum(r["training_eligible"] for r in rows))
    print("Outcome and stop reason:", dict(sorted(Counter((r["outcome"], r["termination_reason"]) for r in rows).items())))
    for name in sorted({r["model"] for r in rows}):
        trials = [r for r in rows if r["model"] == name and r["evaluation"] == "pick-up-13-objects"]
        print("Pickup:", name, sum(r["outcome"] == "success" for r in trials), "/", len(trials))


def microcosmos(files):
    rows = records(files["micro.jsonl"])
    keyed(rows, ["task_name", "run"])
    tasks = Counter(r["task_name"] for r in rows)
    scored = [r for r in rows if r.get("score") is not None]
    print("Microcosmos tasks, trials per task, success, scored, duration and wall medians:",
          len(tasks), sorted(set(tasks.values())), sum(r["success"] for r in rows), len(scored),
          median(r["duration"] for r in rows), median(r["timing"]["wall_seconds"] for r in rows))
    print("Full score and success:", dict(sorted(Counter((r["score"] == 1, r["success"]) for r in scored).items())))


def safety(files):
    root = "safe-results-safelibero_long-"
    ids = sorted(filename.removeprefix(root + "aegis-").removesuffix(".json")
                 for filename in files if filename.startswith(root + "aegis-"))
    all_pairs, equal_horizons = [], []
    for model in ids:
        if model == "random":
            continue
        raw = json.loads(files[root + model + ".json"])
        filtered = json.loads(files[root + "aegis-" + model + ".json"])
        a, b = (keyed(r["episodes"], ["task", "level", "trial"]) for r in [raw, filtered])
        if a.keys() != b.keys() or raw["model"] != filtered["model"] or raw["model"] != model:
            raise ValueError("Unmatched AEGIS inputs: " + model)
        pairs = [(a[k], b[k]) for k in a]
        all_pairs.extend(pairs)
        if raw.get("execution_horizon") and raw["execution_horizon"] == filtered.get("execution_horizon"):
            equal_horizons.extend(pairs)

    def safe_success(r):
        return r["success"] and not r["unsafe"]

    print("AEGIS policies excluding random:", len(set(ids) - {"random"}))
    for label, pairs in [("all", all_pairs), ("explicit equal horizon", equal_horizons)]:
        print(label, len(pairs), "pairs. Success, unsafe and safe success by arm:",
              [(sum(r["success"] for r in data), sum(r["unsafe"] for r in data), sum(map(safe_success, data)))
               for data in zip(*pairs)])
        print("Safe success gains, losses:",
              sum(not safe_success(a) and safe_success(b) for a, b in pairs),
              sum(safe_success(a) and not safe_success(b) for a, b in pairs))


def ruabench(files):
    n = frames = 0
    for name, data in files.items():
        if name.endswith("-episode_sources.jsonl"):
            rows = records(data)
            keyed(rows, ["task_id", "scene", "seed", "episode_name"])
            n += len(rows)
            frames += sum(r["length"] for r in rows)
    print("RUABench episodes and total index length:", n, frames)


def robodojo(files):
    only = keyed(read_csv(files["direct.csv"]), ["case_id"])
    atom = keyed(read_csv(files["atom-A.csv"]) + read_csv(files["atom-B.csv"]), ["case_id"])
    if not atom.keys() <= only.keys():
        raise ValueError("New ID missing from the direct control inventory")
    for r in list(only.values()) + list(atom.values()):
        if int(r["success"]) != int(bool(r["normalized_score"]) and float(r["normalized_score"]) == 1):
            raise ValueError("Scoring mismatch: " + r["case_id"])
    print("RoboDojo direct IDs, Atom IDs and non-empty Atom scores:",
          len(only), len(atom), sum(bool(r["normalized_score"]) for r in atom.values()))
    for both in [False, True]:
        pairs = [(int(r["success"]), int(only[k]["success"])) for k, r in atom.items()
                 if not both or (r["normalized_score"] and only[k]["normalized_score"])]
        print("Both scored:", both, "n, Atom full, direct full, gains, losses:",
              len(pairs), sum(a for a, b in pairs), sum(b for a, b in pairs),
              pairs.count((1, 0)), pairs.count((0, 1)))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path)
    data = inputs(parser.parse_args().local)
    for check in [xr1, hexashell, supervision, pear, microcosmos, safety, ruabench, robodojo]:
        check(data)
