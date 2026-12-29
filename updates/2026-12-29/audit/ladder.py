"""Recount public RecoveryLadder and robot-leaderboard-noise tables with Python 3."""
import csv
import itertools
import json
import math
from pathlib import Path
from statistics import mean, stdev, variance
import sys

root = Path(sys.argv[1])


def csv_rows(name):
    with (root / name).open(encoding="utf8", newline="") as source:
        return list(csv.DictReader(source))


def ladder():
    episodes = {}
    for name in ("askew_val.csv", "swapped_dev.csv"):
        rows = csv_rows(name)
        print(name, "n and successes (policy, correct, ladder)", len(rows),
              *[sum(int(r[k]) for r in rows) for k in ("policy", "correct", "ladder")])
        if name == "askew_val.csv":
            print("rescues and losses", *[sum(r["policy"] == a and r["ladder"] == b for r in rows)
                                          for a, b in (("0", "1"), ("1", "0"))])
            print("corrections without and with stopping",
                  *[sum(int(r[k]) for r in rows) for k in ("correct_corrections", "ladder_corrections")])
        for r in rows:
            assert r["name"] not in episodes
            episodes[r["name"]] = r
    rows = csv_rows("after_the_stop.csv")
    for r in rows:
        before = episodes[r["name"]]
        assert r["stop"] == before["ladder_stopped"] and before["ladder"] == "0"
    for setting in ("askew", "swapped"):
        cohort = [r for r in rows if r["setting"] == setting]
        starts = set(r["name"] for r in cohort)
        for helper in sorted({r["to"] for r in cohort}):
            group = [r for r in cohort if r["to"] == helper]
            assert set(r["name"] for r in group) == starts and len(group) == len(starts)
            wins = [r for r in group if r["success"] == "1"]
            print(setting, helper, len(wins), "of", len(group))
            if helper == "agent":
                print("after release", sum(int(r["holds"]) for r in wins), "of", len(wins))
                print("wins at seeds 0-9, 10-19",
                      *[sum(int(r["name"].split("_s")[1]) // 10 == i for r in wins) for i in range(2)])


def holm_total(p):
    for k, value in enumerate(sorted(p)):
        if value > .05 / (len(p) - k):
            return k
    return len(p)


def t5_pvalue(t):
    # Integrate Student t with 5 df after t = sqrt(5) tan(angle).
    a = math.atan(math.sqrt(5) / t) if t else math.pi / 2
    return (6 * a - 4 * math.sin(2 * a) + .5 * math.sin(4 * a)) / (3 * math.pi)


def noise():
    data = json.loads((root / "robodojo-milestone-mix.json").read_text())["counts"]
    report = json.loads((root / "robot-noise-results.json").read_text())
    cells = {}
    for row in data:
        cells.setdefault((row["config"], row["task"]), []).extend([row["level_score"]] * row["count"])
    assert len(cells) == 90 and all(len(scores) == 20 for scores in cells.values())
    means, sampled, fixed, variances = {}, [], [], []
    for record in report["configs"]:
        c = record["config"]
        by_task = [cells[c, t] for t in report["tasks"]]
        m = [mean(scores) for scores in by_task]
        assert abs(record["score"] - 100 * mean(m)) < .00501
        means[c] = m
        variances.extend(variance(v) for v in by_task)
    for x, y in itertools.combinations(means, 2):
        diff = [a - b for a, b in zip(means[x], means[y])]
        se = math.sqrt(sum(variance(cells[c, t]) for c in (x, y) for t in report["tasks"]) / 20) / 6
        fixed.append(math.erfc(abs(mean(diff)) / (se * math.sqrt(2))))
        sampled.append(t5_pvalue(abs(mean(diff)) * math.sqrt(6) / stdev(diff)))
    # Double-center the grid, then subtract estimated within-cell sampling variance.
    grand = mean(map(mean, means.values()))
    by_task = list(map(mean, zip(*means.values())))
    trial = mean(variances)
    interaction = sum((a - mean(row) - b + grand) ** 2 for row in means.values()
                      for a, b in zip(row, by_task)) / (14 * 5) - trial / 20
    share = interaction / (interaction + trial / 20)
    assert abs(report["all"]["task_share_of_gap_variance"] - share) < 1e-10
    print("scores checked", len(means), "Holm-separated pairs of 105 (fixed vs sampled)", holm_total(fixed), holm_total(sampled))
    print("estimated interaction share", round(share, 6))
    for tasks, repeats in ((6, 20), (6, 200), (20, 6)):
        gap = 196 * math.sqrt(2 * (interaction + trial / repeats) / tasks)
        print(tasks, "tasks x", repeats, "repeats, projected 1.96 SE (points)", round(gap, 2))


if __name__ == "__main__":
    ladder()
    noise()
