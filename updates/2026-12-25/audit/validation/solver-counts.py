"""Read two public Git tree responses and the PhysCodeBench v2 HTML. No simulations."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from statistics import mean

GYM = "de1c8b75cddff0054f77b6322a979759e7a01f81"
GPU = "c737a063b9b99b6446c6d22f0d972ba46b60f487"


def paths(filename, revision):
    record = json.loads(Path(filename).read_bytes())
    assert record["sha"] == revision and not record["truncated"]
    return {entry["path"] for entry in record["tree"] if entry["type"] == "blob"}


class ConservationTable(HTMLParser):
    def __init__(self):
        super().__init__()
        self.row = ""
        self.items = {}

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.row = dict(attrs).get("id", "")

    def handle_endtag(self, tag):
        if tag == "tr":
            self.row = ""

    def handle_data(self, data):
        if self.row.startswith("Pt0.A2.T10.3.") and data.strip():
            self.items.setdefault(self.row, []).append(data.strip())


def main(gym_path, gpu_path, paper_path):
    gym = paths(gym_path, GYM)
    gpu = paths(gpu_path, GPU)
    def cases(group):
        return {p.split("/")[2] for p in gym
                if p.startswith(f"rubrics/{group}/") and p.endswith("/rubric.json")}
    ordinary = cases("ordinary")
    counterfactual = cases("counterfactual")
    assert counterfactual < ordinary
    print(f"PhysCodeGym counterfactual rubrics {len(counterfactual)}/{len(ordinary)}")
    tasks = {p.split("/")[1] for p in gpu
             if p.startswith("benchmark/") and p.endswith("/prompt.txt")}
    complete = {t for t in tasks if all(f"benchmark/{t}/{kind}_{t}.py" in gpu
                for kind in ("run", "hidden_run", "eval"))}
    print(f"GPUPhysBench public, hidden and evaluation files {len(complete)}/{len(tasks)}")
    parser = ConservationTable()
    parser.feed(Path(paper_path).read_text(encoding="utf-8"))
    rows = [parser.items[f"Pt0.A2.T10.3.{n}"] for n in range(2, 7)]
    checks = [float(row[-3]) for row in rows]
    print(f"PhysCodeBench SMRF Table 10 unweighted mean {mean(checks[:4]):.1f}%")
    assert len(counterfactual) == 43 and len(ordinary) == 156
    assert len(complete) == len(tasks) == 50
    assert round(mean(checks[:4]), 1) == checks[-1] == 81.4


if __name__ == "__main__":
    main(*sys.argv[1:])
