"""Recompute counts from Table II and the released task configuration."""
import json
from pathlib import Path
import sys
from lxml import html

table = html.parse(sys.argv[1])
config = json.loads(Path(sys.argv[2]).read_text())
sizes = {t["id"]: t["test_starts"] for t in config["tasks"]}
assert len(sizes) == 17 and sum(sizes.values()) == 372


def cells(i):
    tr, = table.xpath('//*[@id=$i]', i='S3.T2.2.'+str(i))
    return [" ".join(el.text_content().split()) for el in tr.xpath("./td|./th")]


assert cells(2)[1:-1] == list(sizes)
totals = {}
for i, key in enumerate(["R1", "Rand", "R2", "R3"], start=9):
    values = cells(i)
    rates = [float(x) for x in values[1:-1]]
    counts = {k: round(n*p/100) for (k, n), p in zip(sizes.items(), rates, strict=True)}
    assert all(abs(100*counts[k]/sizes[k]-p) <= 0.0051 for k, p in zip(sizes, rates))
    totals[key] = counts
    measured = sum(counts.values())/sum(sizes.values())*100
    assert round(measured, 2) == float(values[-1])
    print(key, sum(counts.values()), "/", sum(sizes.values()), f"{measured:.2f}%")
print("task starts R1 Rand R2 R3")
for t, n in sizes.items():
    print(t, n, *(c[t] for c in totals.values()))
for a, b in [("R1", "R2"), ("R2", "R3"), ("Rand", "R3")]:
    net = {k: totals[b][k]-totals[a][k] for k in sizes}
    print(a, "to", b, "increased/equal/decreased tasks", sum(d > 0 for d in net.values()),
          sum(d == 0 for d in net.values()), sum(d < 0 for d in net.values()),
          "net successes", sum(net.values()))
# Section IV-C provides the discordant counts. Marginal rates alone do not identify them.
para, = table.xpath('//*[@id="S4.SS3.SSS0.Px3.p1.1"]')
import re
xp = re.search(r"(\d+) R2 failures become successes and (three|\d+) R2 successes", " ".join(para.text_content().split()))
assert xp
gain = int(xp[1])
lost = 3 if xp[2] == "three" else int(xp[2])
both = sum(totals["R2"].values()) - lost
assert both + gain == sum(totals["R3"].values())
print("R2 and R3 both solved, gained, lost, neither", both, gain, lost, 372-both-gain-lost)
