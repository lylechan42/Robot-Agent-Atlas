"""Inspect the public indexes for four December 21 additions.

Run: python3 recheck-hf.py
Offline: python3 recheck-hf.py --local DIR
Keep inputs-hf.tsv alongside this script. No model, robot or media is run.
"""

import argparse
import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path
from urllib.request import urlopen


def read_all(directory):
    tables = {}
    with Path(__file__).with_name("inputs-hf.tsv").open() as stream:
        for item in csv.DictReader(stream, delimiter="\t"):
            name = item["name"]
            if directory:
                data = (directory / name).read_bytes()
            else:
                with urlopen(item["url"], timeout=60) as response:
                    data = response.read()
            if hashlib.sha256(data).hexdigest() != item["sha256"]:
                raise ValueError("Unexpected contents: " + name)
            if name.endswith(".gz"):
                data = gzip.decompress(data)
            if name.endswith(".json"):
                tables[name] = json.loads(data)
            else:
                tables[name] = [json.loads(line) for line in data.splitlines()]
    return tables


def oar(tables):
    ep = tables["ep100_catalog.jsonl.gz"]
    print("EP-100 records, tasks, runs, native IDs, (run, native ID) pairs:", len(ep),
          len({r["task"] for r in ep}), len({r["run"] for r in ep}),
          len({r["native_episode_id"] for r in ep}),
          len({(r["run"], r["native_episode_id"]) for r in ep}))
    prev = tables["robocurve-previous.gz"]
    current = tables["robocurve_catalog.jsonl.gz"]
    old_ids = {r["episode_id"] for r in prev}
    new_ids = {r["episode_id"] for r in current}
    if len(prev) != len(old_ids) or len(current) != len(new_ids) or not old_ids <= new_ids:
        raise ValueError("Ambiguous Robocurve catalog change")
    added = [r for r in current if r["episode_id"] not in old_ids]
    print("Robocurve previous, current, added:", len(prev), len(current), len(added))
    print("New outcomes:", Counter(r["outcome"] for r in added))
    print("New scopes:", Counter(r["recording_scope"] for r in added))


def ruabench(tables):
    total = frames = 0
    for robot in ("single-arm-panda", "dual-arm-arx5", "single-arm-sharpa"):
        rows = tables[robot + "_episode_sources.jsonl"]
        meta = tables[robot + "_info.json"]
        length = sum(r["length"] for r in rows)
        keys = {(r["task_id"], r["scene"], r["seed"], r["episode_name"]) for r in rows}
        if len(rows) != len(keys) or len(rows) != meta["total_episodes"] or length != meta["total_frames"]:
            raise ValueError("Ambiguous RUABench source data: " + robot)
        print(robot, "episodes and frames:", len(rows), length)
        total += len(rows)
        frames += length
    print("Total episodes and frames:", total, frames)


def duplex(tables):
    episodes = tables["duplex-episodes.json"]
    meta = tables["duplex-info.json"]
    if len(episodes) != meta["total_episodes"] or sum(r["frames"] for r in episodes) != meta["total_frames"]:
        raise ValueError("Duplex index and metadata disagree")
    generated = [r for r in episodes if r["source"] != "original"]
    print("Duplex originals, generated, generated case IDs:",
          len(episodes) - len(generated), len(generated), len({r["case_id"] for r in generated}))
    print("Generated event names:", Counter(r["event"] for r in generated))
    counts = Counter()
    for row in generated:
        t = row["event_frame"]
        if t is not None and not 0 <= t < row["frames"]:
            raise ValueError("Invalid event frame: " + row["case_id"])
        counts["null" if t is None else "zero" if t == 0 else "interior"] += 1
    print("Generated event frames:", counts)


def fast(tables):
    rows = tables["fast-pinned.json"]
    print("Fast-RUA records, video entries, null success:",
          len(rows), sum(r["video"] for r in rows), sum(r["success"] is None for r in rows))
    print("Statuses among entries with video:", Counter(r["status"] for r in rows if r["video"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path)
    tables = read_all(parser.parse_args().local)
    oar(tables)
    ruabench(tables)
    duplex(tables)
    fast(tables)
