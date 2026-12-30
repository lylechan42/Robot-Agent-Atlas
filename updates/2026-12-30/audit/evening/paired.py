"""Recompute paired comparisons using the public files listed in paired-inputs.tsv."""
import csv
from collections import Counter
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean
import sys

from lxml import html

root = Path(sys.argv[1])
with Path(__file__).with_name("paired-inputs.tsv").open(encoding="utf-8-sig") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        if sha256((root / row["file"]).read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(row["file"])


def attempts():
    with (root / "ActAhead_experiments_actahead_formal.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 540
    by_arm = {}
    for r in rows:
        key = tuple(r[k] for k in ("suite", "task", "init", "kind"))
        case = by_arm.setdefault(key, {})
        assert r["arm"] not in case
        case[r["arm"]] = r
    print("ActAhead raw", sorted(Counter((r['kind'], r['arm']) for r in rows).items()))
    for arm in ("C", "D"):
        totals = Counter()
        for kind in ("none", "target", "goal", "switch"):
            counts = Counter()
            times = []
            for key, case in by_arm.items():
                if key[-1] != kind or "A" not in case or arm not in case:
                    continue
                a, b = case["A"], case[arm]
                if kind in ("target", "goal") and any(r["object_moved"] != "1" for r in [a, b]):
                    continue
                pair = (a["success"] == "True", b["success"] == "True")
                counts[pair] += 1
                if all(pair):
                    times.append(math.log(float(b["wall_s"]) / float(a["wall_s"])))
            if not counts:
                continue
            totals.update(counts)
            print(arm, kind, "pairs", sum(counts.values()), "both",
                  len(times), "gain", counts[False, True], "loss", counts[True, False],
                  "relative duration on joint wins (%)", round(100 * math.expm1(mean(times)), 2))
        print(arm, "pooled", sum(totals.values()), "both", totals[True, True],
              "gain", totals[False, True], "loss", totals[True, False])


def e5prit(version):
    doc = html.fromstring((root / ("2612.43366v" + str(version) + ".html")).read_bytes())
    groups, tasks = [], {}
    for row in doc.xpath('//*[@id="A1.T1"]//tr'):
        cells = [" ".join(x.text_content().split()) for x in row.xpath("./td|./th")]
        if len(cells) != 9 or cells[0] in {"Task", "Overall average"}:
            continue
        if cells[0] == "Average":
            groups.append(tuple(map(float, [cells[3], cells[6]])))
        elif cells[3].replace(".", "").isdigit():
            assert cells[0] not in tasks
            tasks[cells[0]] = float(cells[3]), float(cells[6])
    assert len(tasks) == 34 and len(groups) == 4
    print("E5prit", version, "mean of rounded group rates", *map(mean, zip(*groups)),
          "offline better/ties/worse", *(sum((b > a) - (b < a) == i
          for a, b in tasks.values()) for i in [1, 0, -1]))
    return tasks


attempts()
v1, v2 = e5prit(1), e5prit(2)
assert v1.keys() == v2.keys()
for key in v1:
    if v1[key] != v2[key]:
        print(key, "online/offline", v1[key], "to", v2[key])
for item in json.loads((root / "drua_data.json").read_text())["round2"]:
    accepted = [g for g in item["gens"] if g["accepted"]]
    for r in accepted[-2:]:
        print("DRUA", item["id"], r["gen"], r["practised"],
              [(key, len(v["tasks"]), v["mean"]) for key, v in r["sets"].items()])
