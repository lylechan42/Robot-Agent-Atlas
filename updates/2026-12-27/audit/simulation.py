"""Recount totals from three arXiv tables and the xembench summary tables."""
from collections import Counter
import csv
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


yubi = Table("2610.17521v2.html", "S5.T2").rows[1:]
assert len(yubi) == 5
for metric, cup, tape, pen, total, _ in yubi:
    count = sum(int(t.split("/")[0]) for t in (cup, tape, pen))
    assert total == f"{count}/45"
    print("YUBI reliability", metric, total)
lab = Table("2611.33705v1.html", "S4.T3").rows[1:]
assert len(lab) == 4
for i in (0, 2):
    print("Lab2Sim scene", i // 2 + 1, "action points without and with feedback",
          lab[i + 1][-3], lab[i][-3])
pokes = Table("2612.25144v1.html", "A4.T4").rows[1:-1]
totals = Counter()
for _, kind, n in pokes:
    totals[kind] += int(n)
assert sum(totals.values()) == 404
print("PokeBot measurements", dict(totals), sum(totals.values()))
rows = [s.strip("|").split("|") for s in (root / "summary.md").read_text().splitlines()
        if s.startswith("| bc")]
assert sum(int(r[6]) for r in rows) == 6550
transfers = [r for r in rows if r[1].strip() != r[2].strip()]
with (root / "transfer_matrix.csv").open(newline="") as file:
    matrix = list(csv.DictReader(file))
assert len(transfers) == len(matrix) == 7
assert all(float(r["sr_transfer"]) == 0 for r in matrix)
for policy in ("bc", "bc_ppo"):
    n = sum(int(r["n_transfer"]) for r in matrix if r["policy_type"] == policy)
    assert n == sum(int(r[6]) for r in transfers if r[0].strip() == policy)
    print("xembench transfer trials", policy, n)
