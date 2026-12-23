"""Recount selected public exhibits with Python 3. Supply a cache or pass --fetch."""
import argparse
import ast
import collections
import csv
import hashlib
import json
from pathlib import Path
import re
import statistics
import urllib.parse
import urllib.request


def read_sources(cache, fetch):
    manifest = Path(__file__).with_name("sources.tsv")
    with manifest.open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            path = cache / row["file"]
            if fetch and not path.exists():
                with urllib.request.urlopen(row["url"], timeout=60) as response:
                    data = response.read()
            else:
                data = path.read_bytes()
            if hashlib.sha256(data).hexdigest() != row["sha256"]:
                raise ValueError(f"Different source revision for {path.name}")
            if not path.exists():
                path.write_bytes(data)
            yield path.name, row["url"]


def shape(path):
    # Read the metadata of these v1.0 numeric arrays without loading objects.
    with path.open("rb") as f:
        if f.read(8) != b"\x93NUMPY\x01\x00":
            raise ValueError(f"Unexpected NumPy format in {path.name}")
        meta = ast.literal_eval(f.read(int.from_bytes(f.read(2), "little")).decode("ascii"))
        rows, cols = meta["shape"]
        if meta["descr"] != "<f8" or path.stat().st_size != f.tell() + rows * cols * 8:
            raise ValueError(f"Unexpected payload for {path.name}")
        return rows, cols


def recount(cache, urls):
    def load(name):
        return json.loads((cache / name).read_text(encoding="utf-8"))

    zipper = load("console.json")["cases"]
    attempts = load("data.json")["attempts"]
    tissue = load("tissue-demo.json")["tasks"][0]["chapters"]
    for name, groups, statuses, field in [
        ("Zipper", [zipper[a["key"]]["history_rows"] for a in attempts],
         [a["status"] for a in attempts], "kind"),
        ("Tissue", [a["events"] for a in tissue], [a["status"]["en"] for a in tissue], "role"),
    ]:
        lengths = list(map(len, groups))
        edits = sum(event[field] == "edit" for group in groups for event in group)
        print(name, lengths, sum(lengths), "entries,", edits, "edit labels,", statuses)
    print("Physical clips", {k: len(v) for k, v in load("real-tests-data.json").items()})
    gallery = load("environment-scale.json")
    print("Gallery manifest only", gallery["sceneCount"], "scenes,", gallery["rolloutCount"], "rollouts")
    sizes = []
    rates = collections.Counter()
    for name in ("t-shirt", "bottles", "pens", "minute-level", "approved-20261125"):
        filename = name + ".json"
        items = [a["trajectory"] for c in load(filename)["cases"] for a in c["actions"]]
        for i, item in enumerate(items):
            sample = f"{name}-{i}.npy"
            if urllib.parse.urljoin(urls[filename], item["sample"]) != urls[sample]:
                raise ValueError(f"Sample link changed in {filename}")
            sizes.append(shape(cache / sample))
            rates[item["sampleRate"]] += 1
        print(name, len(items), "trajectories")
    print("Display arrays", len(sizes), "columns", sorted({s[1] for s in sizes}),
          "rows", sum(s[0] for s in sizes), "sampleRate counts", dict(rates))

    page = (cache / "tensoraxiom").read_text(encoding="utf-8")
    rows = json.loads(re.search(r'<script[^>]*id="benchmarks"[^>]*>(.*?)</script>', page, re.S)[1])
    errors = [row["errors"] for row in rows]
    print(len(rows), "tasks,", len({row["domain"] for row in rows}), "domains,",
          sum(c < min(a, b) for a, b, c in errors), "strict minima for TensorAxiom")
    print("Median relative L2", [round(statistics.median(x), 6) for x in zip(*errors)])
    print("Median task reduction vs scratch (%)",
          round(statistics.median(100 * (1 - c / a) for a, _, c in errors), 4))
    for row in rows:
        if row["domain"] == "Robotics":
            print(row["task"], row["metric"], row["errors"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--fetch", action="store_true", help="Fetch missing public sources")
    args = parser.parse_args()
    if args.fetch:
        args.cache.mkdir(parents=True, exist_ok=True)
    recount(args.cache, dict(read_sources(args.cache, args.fetch)))
