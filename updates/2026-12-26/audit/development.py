"""Recompute three published table comparisons from versioned arXiv HTML files."""
from html.parser import HTMLParser
from pathlib import Path
from statistics import mean
import re
import sys


class Rows(HTMLParser):
    def __init__(self, paper):
        super().__init__()
        self.rows = {}
        self.key = None
        self.feed((Path(sys.argv[1]) / f"2612.{paper}v1.html").read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.key = dict(attrs).get("id")
            self.rows[self.key] = []

    def handle_endtag(self, tag):
        if tag == "tr":
            self.key = None

    def handle_data(self, text):
        if self.key:
            self.rows[self.key].append(text)

    def counts(self, key):
        return [tuple(map(int, m)) for m in re.findall(r"(\d+)/(\d+)", " ".join(self.rows[key]))]


stars = Rows(40330)
for n, label in enumerate(["Direct", "Harness", "Online", "STARS*", "Offline+"], 23):
    *parts, total = stars.counts(f"S3.T1.2.{n}")
    assert len(parts) == 5 and tuple(map(sum, zip(*parts))) == total
    print("STARS* Board E approaches", label, *total)

obs = Rows(40783)
totals = [0, 0]
for n in range(4, 9):
    (old, a), (new, b) = obs.counts(f"S4.T1.5.{n}")
    assert a == b == 3
    print("Obs2Act Table 1 task", n - 3, "change in successes", new - old)
    totals[0] += old
    totals[1] += new
assert obs.counts("S4.T1.5.9") == [(t, 15) for t in totals]
print("Obs2Act RoboDojo out of 15", *totals)

sctc = Rows(40577)
# Table 10 includes a dim-light count reconstructed by the paper's authors.
conditions = {i: sctc.counts(f"A3.T10.5.{i}") for i in range(4, 15)}
for counts in conditions.values():
    assert len(counts) == 3 and all(den == 300 for _, den in counts)
for label, families in [
    ("Table 2", [[5, 6], [8, 9], [10], [14]]),
    ("Table 10", [[4, 5, 6], [7, 8, 9], [10, 11, 12], [13], [14]]),
]:
    rates = [mean(mean(conditions[i][method][0] for i in family)
                  for family in families) / 3 for method in range(3)]
    print("SCTC", label, "family means (%) frozen, encoder, unrestricted",
          *(f"{rate:.2f}" for rate in rates))
