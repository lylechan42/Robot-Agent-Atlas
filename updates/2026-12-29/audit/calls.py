"""Read public article tables and infer unique integer counts from rounded rates."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import subprocess


class Tables(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.data = {}
        self.table = None
        self.cell = None
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        if tag == "figure" and dict(attrs).get("class") == "ltx_table":
            self.table = self.data[dict(attrs)["id"]] = []
        if self.table is not None:
            if tag == "tr":
                self.table.append([])
            if tag in ("td", "th"):
                self.cell = []

    def handle_data(self, text):
        if self.cell is not None:
            self.cell.append(text)

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.table[-1].append(" ".join("".join(self.cell).split()))
            self.cell = None
        if tag == "figure":
            self.table = None


def infer(rate, n, digits):
    possible = [i for i in range(n + 1) if abs(100 * i / n - float(rate)) < 0.5000001 / 10**digits]
    if len(possible) != 1:
        raise ValueError((rate, n, digits))
    return possible[0]


root = Path(sys.argv[1])
old = Tables(root / "2609.02653v4.html").data
hint = Tables(root / "2609.02653v5.html").data
prefetch = Tables(root / "2612.41960v1.html").data
dex = Tables(root / "2612.41909v1.html").data

assert old == hint
print("HINT v4 and v5 equal table-cell sequences", len(hint), "tables")
for row in hint["S4.T8"][6:8]:
    passed, n = map(int, row[-5].split("/"))
    contact = int(row[-1])
    assert passed + sum(map(int, row[-4:])) == n
    print("HINT in-distribution peg trials, reached contact, failed there, succeeded",
          n, passed + contact, contact, passed)

for row in prefetch["S5.T4"][1:4]:
    print("Prefetch-ReGround inferred successes per 350, local and Thinking", row[0],
          *[infer(a, 350, 1) for a in row[1:]])
for row in dex["S4.T1"][1:3]:
    counts = [infer(a, 150, 2) for a in row[1:-1]]
    print("DexSuite inferred successes over 1200", sum(counts), counts)
for row in dex["S4.T3"][2:4]:
    counts = [infer(row[i], 100, 1) for i in (4, 9)]
    print("DexWAR hardware full assemblies over 200", sum(counts), counts)
pdf = root / "2612.41839v1.pdf"
page = subprocess.check_output(["pdftotext", "-layout", "-f", "11", "-l", "11", str(pdf), "-"]).decode()
part = page.split("TABLE VII", 1)[1].split("TABLE VIII", 1)[0]
for variant in ("TRIAD (Full)", "w/o GL1", "w/o GL3", "w/o EMU"):
    line = next(line for line in part.splitlines() if variant in line)
    rates = re.findall(r"([0-9]+[.][0-9]+)%", line)
    print("TRIAD", variant, "long-task successes over 56", infer(rates[-3], 56, 1), "violations per 100 attempts", rates[-1])
