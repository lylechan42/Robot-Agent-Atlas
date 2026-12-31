"""Recount simulation checks in AVeG, WoVR replay and TOWER. Python 3.10+ with lxml."""
from pathlib import Path
from statistics import correlation, mean
import sys

from lxml import html

root = Path(sys.argv[1])


def rows(paper, table, *, parent=False):
    doc = html.parse(str(root / f"2612.{paper}v1.html"))
    figure = doc.xpath('//*[@id=$k]', k=table)[0]
    if parent:
        figure = figure.getparent()
    for row in figure.xpath(".//tr"):
        cells = row.xpath("./td|./th")
        if len(cells) > 1:
            yield [" ".join(c.text_content().split()).replace(",", "") for c in cells]


def pair(value):
    x, y = value.split("/")
    return int(x), int(y)


def totals(values):
    return tuple(map(sum, zip(*values)))


def aveg():
    data = list(rows(48312, "S3.T9"))[1:-1]
    assert len(data) == 9
    for name, col in [("rules and visual", -2), ("all", -1)]:
        print("AVeG detected, located", name, totals(pair(r[col]) for r in data))
    print("AVeG task geometry gain by defect", [pair(r[-1])[0] - pair(r[-2])[0] for r in data])


def replay():
    table = list(rows(47436, "S4.T1", parent=True))[1:4]
    fails, accepted = totals(pair(row[1]) for row in table)
    direct, checks = totals(pair(row[-1]) for row in table)
    assert fails == checks
    print("Replay failures of accepted", fails, accepted, f"{fails / accepted:.2%}")
    print("Fresh policy successes among those failures", direct, checks, f"{direct / checks:.2%}")
    vote = list(rows(47436, "S7.T6", parent=True))[2:]
    base, kept = pair(vote[0][-2])
    for row in vote:
        good, kept_now = pair(row[-2])
        assert good == base - int(row[3])
        assert kept_now - good == kept - base - int(row[2])
        print(row[0], "successes and failures kept", good, kept_now - good)


def tower():
    plans = list(rows(47800, "S3.T2"))[1:]
    cells = []
    for plan, anchor in zip(plans, ["A7.T20", "A7.T21"], strict=True):
        lengths = [sum(pair(cell)) for cell in plan[1:]]
        table = list(rows(47800, anchor))[1:]
        assert len(table) == 20
        for i in range(0, len(table), 5):
            for j, length in enumerate(lengths):
                fields = {}
                for row in table[i:i + 5]:
                    stats = row[j + 2].split()
                    fields[row[1]] = (float(stats[0]), float(stats[2]))
                cells.append((table[i + 2][0], length, fields))
    assert len(cells) == 48
    for normalized in (False, True):
        points = [(x / n, y / n) if normalized else (x, y)
                  for _, n, f in cells for x, y in [f["CC"]]]
        print("TOWER progress", "normalized" if normalized else "raw",
              f"Pearson {correlation(*zip(*points)):.4f}")
    for policy in sorted(set(k for k, _, _ in cells)):
        rows_for_policy = [f for k, _, f in cells if k == policy]
        rates = []
        for side in (0, 1):
            d = sum(f["DD"][side] for f in rows_for_policy)
            den = sum(f["CC"][side] + 1 - f["ss"][side] for f in rows_for_policy)
            rates.append(round(d / den, 3))
        print("TOWER pooled disturbance, SIM and REAL", policy, *rates)


if __name__ == "__main__":
    aveg()
    replay()
    tower()
