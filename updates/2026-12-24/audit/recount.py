"""Recount public records for the 24 December review using Python 3."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen


def inputs(cache, fetch):
    with Path(__file__).with_name("sources.tsv").open(encoding="utf-8-sig") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            path = cache / row["file"]
            if fetch and not path.exists():
                request = Request(row["url"], headers={"User-Agent": "Robot-Agent-Atlas/1.0"})
                with urlopen(request, timeout=60) as response:
                    body = response.read()
            else:
                body = path.read_bytes()
            if hashlib.sha256(body).hexdigest() != row["sha256"]:
                raise ValueError(f"Different source revision for {path.name}")
            if not path.exists():
                path.write_bytes(body)


def recount(cache):
    def text(name):
        return (cache / name).read_text(encoding="utf-8-sig")

    def table(name):
        return list(csv.DictReader(text(name).splitlines()))

    records = table("cosit-table.csv")
    contexts = list(dict.fromkeys(row["context"] for row in records))
    for name in contexts:
        runs = [r for r in records if r["context"] == name]
        print(name, len(runs), "runs,", sum(r["status"] == "completed" for r in runs),
              "completed,", sum(int(r["segments"]) for r in runs), "segments,",
              round(sum(float(r["active_seconds"]) for r in runs), 1), "reported seconds")
    excluded = {r["task"] for r in records if r["timing_scope"] != "active_execution"}
    times = []
    for name in ("No context", "CoSiT"):
        runs = [r for r in records if r["context"] == name and r["task"] not in excluded]
        times.append(sum(float(r["active_seconds"]) for r in runs))
        print(name, "comparable timers", round(times[-1], 1), sum(int(r["segments"]) for r in runs), "segments")
    print("Reduction (%)", round(100 * (1 - times[1] / times[0]), 1))

    summary = text("_summary.md").splitlines()
    for label, lines, per_seed in [("Layouts", summary[26:50], 25), ("All tasks", summary[57:99], 50)]:
        counts = Counter()
        for row in lines:
            task = re.search(r"<nobr>(.*?)</nobr>", row)[1]
            cells = row.split("|")
            wins = sum(round(float(cells[j]) * per_seed / 100) for j in (2, 4, 6))
            group = "all" if per_seed == 50 else "random" if task.endswith("_random") else "standard"
            counts[group] += wins
            if task.startswith("hang_mugs") and per_seed == 25:
                print(task, wins, "/", 3 * per_seed)
        print(label, dict(counts))
    details = list(json.loads(text("_result.json"))["details"].values())
    print("Hang Mugs standard seed 0", sum(r["success"] for r in details), "/", len(details),
          "mean points", round(100 * sum(r["score"] for r in details) / len(details), 2))

    config = table("hexa.csv")
    ran = [r for r in config if int(r["episodes"])]
    trials = sum(int(r["episodes"]) for r in ran)
    print("HexaShell", len(ran), "of", len(config), "configurations,",
          sum(int(r["successes"]) for r in ran), "/", trials, "successes, score",
          round(sum(float(r["mean_score_100"]) * int(r["episodes"]) for r in ran) / trials, 2))
    files = {r["rfilename"] for r in json.loads(text("arena-version.json"))["siblings"]}
    scenes = [r.split("\t") for r in text("arena-tsv").splitlines()]
    paths = {r[2] for r in scenes}
    print("RUA-Arena paths", len(paths & files), "/", len(paths), dict(Counter(r[0] for r in scenes)))
    episodes = 0
    for name in ("dex-manifest.json", "o6.json", "o30.json"):
        tasks = json.loads(text(name))["tasks"]
        count = sum(t["episodes"] for t in tasks)
        episodes += count
        print("DexGauge", name, len(tasks), "tasks,", count, "episodes")
    print("DexGauge listed episodes", episodes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--fetch", action="store_true", help="Fetch missing public files in the manifest")
    args = parser.parse_args()
    if args.fetch:
        args.cache.mkdir(parents=True, exist_ok=True)
    inputs(args.cache, args.fetch)
    recount(args.cache)
