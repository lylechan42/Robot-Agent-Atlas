"""Recount published WorldComposer task means, LabReplica labels and DROID score statuses."""
from collections import Counter
import json
from html.parser import HTMLParser
from pathlib import Path
import sys

root = Path(sys.argv[1])


class Table(HTMLParser):
    def __init__(self, name, key):
        super().__init__()
        self.enabled = self.cell = False
        self.rows = []
        self.key = key
        self.feed((root / name).read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        if dict(attrs).get("id") == self.key:
            self.enabled = True
        if not self.enabled:
            return
        if tag == "tr":
            self.rows.append([])
        if tag in ("td", "th"):
            self.rows[-1].append("")
            self.cell = True

    def handle_data(self, data):
        if self.cell:
            self.rows[-1][-1] += data.strip()

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self.cell = False
        if tag == "table":
            self.enabled = False


for row in Table("2604.15805v2.html", "S4.T2").rows:
    if len(row) != 9 or not row[1].startswith("0."):
        continue
    values = list(map(float, row[1:7]))
    means = [f"{sum(values[i::2])/3:.2f}" for i in (0, 1)]
    assert means == row[7:]
    print("WorldComposer",row[0], "scene/object", *means)

records = json.loads((root / "LabReplica_catalog.json").read_text())["assets"]
assert len(set(r["asset_id"] for r in records)) == len(records)
for key in ["asset_type", "source_type", "articulated", "isaacsim_verified"]:
    print("LabReplica", key, dict(Counter(r[key] for r in records)))
print("LabReplica DoF", sum(r["dof"] for r in records))
print("Articulated real captures", sum(r["articulated"] and r["source_type"]=="real_capture" for r in records))
rows = json.loads((root / "real2sim-benchmark_results_run_20261228_v1_summary.json").read_text())["droid_iris_v1_scores"]
for r in rows:
    print("Real2Sim Benchmark", r["name"], "photo/geometry/replay/policy",
          *(r.get(k + "_status", "unreported") for k in ("photo", "geom", "replay", "policy")))

for name in ("solver_flips_middle.md", "solver_flips.md"):
    rows = [line.strip("| ").split(" | ") for line in
            (root / name).read_text().splitlines() if line.startswith(("| scene | ", "| respawn | "))]
    pairs = [r for r in rows if r[1].isdigit()]
    flips = [sum(r[2].split()[0] != r[i].split()[0] for r in pairs) for i in (3, 4, 5)]
    print("SolveSim2Real", name, len(pairs), "pairs. Changes for correction and two controls", flips)
replays = [json.loads((root / name).read_text())["results"]
           for name in ("solver_replay_as_is.json", "solver_replay_corrected.json")]
assert [v["demo"] for v in replays[0].values()] == [replays[1][k]["demo"] for k in replays[0]]
print("SolveSim2Real paired command replays", len(replays[0]), "successes",
      [sum(r["success"] for r in runs.values()) for runs in replays])
print("Failed seeds with opening in mm", [(k, r["max_opening_mm"]) for k, r in replays[1].items() if not r["success"]])
for k, v in json.loads((root / "solver_first36.json").read_text()).items():
    print("Seed 14", k, "maximum opening (mm)", v["max_opening_mm"], "mean pull (N)", v["mean_pull_N"])
