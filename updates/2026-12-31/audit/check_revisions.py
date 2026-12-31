"""Check COHERE task totals and the SCTC macro means from versioned arXiv HTML."""
from pathlib import Path
import re
from statistics import mean
import sys
from lxml import html

root = Path(sys.argv[1])


def rows(version, anchor):
    doc = html.parse(str(root / (version + ".html")))
    for tr in doc.xpath('//*[@id=$x]//tr', x=anchor):
        yield ' '.join(tr.text_content().split())


scores = {}
for line in rows("2612.27471v3", "S4.T1"):
    if re.match(r"^\([a-j]\)", line):
        scores[line[1]] = [int(n) for n in re.findall(r"(\d)/5\b", line)]
        assert len(scores[line[1]]) == 4
assert len(scores) == 10
print("COHERE Table I. ASPIRE, no library, no planner, full")
for group in ["abcdefghij", "abc", "defg", "hij", "ghi"]:
    print(group, len(group) * 5, [sum(scores[k][i] for k in group) for i in range(4)])

families = {}
for line in rows("2612.40577v2", "A3.T10"):
    counts = re.findall(r"(\d+)/300\b", line)
    if len(counts) == 3:
        families.setdefault(line.split()[0], []).append([int(n) for n in counts])
assert sorted(map(len, families.values())) == [1, 1, 3, 3, 3]
print("SCTC Table 10. Frozen, encoder only, unrestricted")
for i in range(3):
    print(round(mean(mean(row[i] for row in group) for group in families.values()) / 3, 2))
