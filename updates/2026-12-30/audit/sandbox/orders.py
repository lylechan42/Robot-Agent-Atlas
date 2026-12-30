"""Compare the current public replay fields with the December 23 snapshot."""
from collections import Counter, defaultdict
from csv import DictReader
from hashlib import sha256
from html.parser import HTMLParser
from itertools import product
import json
from pathlib import Path
from statistics import mean
import sys

SEEDS = (0, 1, 3)
# Work order size and ten times the expert median, in simulated seconds.
TASKS = {"BoxFolding-v0": (1, 325.5), "ArtichokeLoading-v0": (10, 957.5),
         "BoxPacking-v0": (12, 463), "ScrewSorting-v0": (9, 691.5),
         "CamshaftTending-v0": (10, 1011)}


class Viewer(HTMLParser):
    def __init__(self):
        super().__init__()
        self.trials = []
        self.capture = False

    def handle_starttag(self, tag, attrs):
        self.capture = tag == "script" and dict(attrs).get("id") == "trials"

    def handle_data(self, text):
        if self.capture:
            self.trials.append(text)

    def handle_endtag(self, tag):
        self.capture = False


def current(page):
    parser = Viewer()
    parser.feed(page.read_text(encoding="utf-8"))
    body = "".join(parser.trials)
    print("Replay table SHA-256", sha256(body.encode()).hexdigest())
    rows = {}
    for item in json.loads(body):
        key = item["model"], item["task"], item["seed"]
        assert key not in rows
        assert (item["target"], item["horizon_s"]) == TASKS[item["task"]]
        ticks = item["actual_s"] * 20
        assert 0 < ticks <= 20 * item["horizon_s"] and abs(round(ticks) - ticks) < 1e-6
        assert 0 <= item["useful"] <= item["target"]
        rows[key] = (item["useful"], round(ticks), item["stop_reason"])
    return rows


def read_cells(file):
    rows = {}
    with file.open(encoding="utf-8-sig") as f:
        for row in DictReader(f, delimiter="\t"):
            fields = (row[k].split(",") for k in ("units_013", "elapsed_ticks_013", "stop_013"))
            for seed, units, ticks, stop in zip(SEEDS, *fields, strict=True):
                key = row["system"], row["task"], seed
                assert key not in rows
                rows[key] = int(units), int(ticks), stop
    return rows


def main():
    here = Path(__file__).parent
    old = read_cells(here.parents[2] / "2026-12-23/audit/deploybench-cells.tsv")
    extra = read_cells(here / "new-cells.tsv")
    assert len(old) == 165 and len(extra) == 15 and not old.keys() & extra.keys()
    rows = old | extra
    if len(sys.argv) == 2:
        live = current(Path(sys.argv[1]))
        assert rows == live
        print("Matched the original 165 and all 15 additional endpoints against the supplied viewer.")
    else:
        print("Offline recount from the two dated sets of compact endpoints.")
    systems = sorted({k[0] for k in rows})
    assert set(product(systems, TASKS, SEEDS)) == set(rows)
    print(len(systems), "systems,", len(rows), "scored trials")
    scores = defaultdict(list)
    for (model, task, seed), (units, ticks, stop) in rows.items():
        scores[model].append(100 * units / TASKS[task][0])
    for m in sorted(systems, key=lambda x: -mean(scores[x])):
        print(m, f"{mean(scores[m]):.4f}%")
    for label, data in [("previous", old), ("additional", extra), ("combined", rows)]:
        print(label, "positive", sum(u > 0 for u, _, _ in data.values()),
              "stops", sorted(Counter(s for _, _, s in data.values()).items()))
    for task in sorted(TASKS):
        outcomes = [u for (_, t, _), (u, _, _) in rows.items() if t == task]
        print(task, "episodes retaining output", sum(u > 0 for u in outcomes), "units", sum(outcomes))
    print("The replay endpoints cannot reconstruct API decisions, restarts or expert timings.")


if __name__ == "__main__":
    main()
