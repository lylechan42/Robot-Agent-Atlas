"""Recompute PhysReader's synthetic validation rank correlation from published Table 1."""

from itertools import combinations
from pathlib import Path
import sys

from lxml import html


def check(directory):
    doc = html.fromstring((directory / "2611.34894v1.html").read_bytes())
    grid = doc.get_element_by_id("S5.T1").xpath('.//span[contains(@class,"ltx_tabular")]')[0]
    results = {}
    for row in grid.xpath('./span[contains(@class,"ltx_tr")]'):
        name, synthetic, real, *_ = [" ".join(c.text_content().split()) for c in row.xpath("./span")]
        if name.startswith(("RGB", "Student,", "PhysReader")):
            results[name] = (float(synthetic), float(real))
    # The eight RGB models have no ties at the published precision.
    assert len(results) == len({s for s, r in results.values()}) == len({r for s, r in results.values()}) == 8
    orders = [(s1 - s2) * (r1 - r2) for (s1, r1), (s2, r2) in combinations(results.values(), 2)]
    agree = sum(d > 0 for d in orders)
    print("Concordant pairs", agree, "discordant pairs", len(orders) - agree)
    print("Kendall tau", round(2 * agree / len(orders) - 1, 3))
    for i, metric in enumerate(["Synthetic stiffness error", "Real parameter distance"]):
        best = min(results, key=lambda name: results[name][i])
        print(metric, "selects", best, "with real parameter distance", results[best][1])


if __name__ == "__main__":
    check(Path(sys.argv[1]))
