"""Recount five published tables with Python 3.11 and lxml. No new episodes."""
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import sys

from lxml import html


def table(number, anchor):
    path = Path(sys.argv[1]) / f"2612.{number}v1.html"
    doc = html.parse(str(path))
    rows = doc.xpath('//*[@id=$a]//tr', a=anchor)
    assert rows, (number, anchor)
    return [[" ".join(c.text_content().split()) for c in row.xpath("./th|./td")]
            for row in rows]


def count(value, n):
    possibilities = [x for x in range(n + 1)
                     if (Decimal(100 * x) / n).quantize(Decimal(".1"), rounding=ROUND_HALF_UP)
                     == Decimal(value)]
    assert len(possibilities) == 1
    return possibilities[0]


print("ThinkTime-Bench Table 1. Mean 60-second subgoal score, Slow minus Fast Text.")
rows = table(48092, "S5.T1")
fast = next(row for row in rows if row[0].endswith("Text"))
slow = next(row for row in rows if row[0] == "Slow")
for j, name in enumerate(["Qwen3.8", "DeepSeek-V4.1", "Gemma-4 31B"]):
    gaps = [float(slow[i]) - float(fast[i]) for i in range(1 + j * 3, 4 + j * 3)]
    print(name, "paused, k=1, k=4", *(f"{x:+.3f}" for x in gaps))

print("RoboMurphy Table 4. Both pass, normal only, trap only, neither.")
for row in table(47970, "S4.T4")[-5:]:
    n = int(row[1])
    both, normal, trap, neither = [count(row[i], n) for i in (6, 10, 12, 11)]
    assert both + normal + trap + neither == n
    assert both + trap == count(row[3], n) and both + normal == count(row[4], n)
    print(row[0], both, normal, trap, neither)

print("Reflex-RUA Table 3. Full Turbo minus ablation, success percentage points.")
rows = table(47935, "S5.T3")[-4:]
for name, row in zip(["slow", "advisor", "fast judge"], rows[:3], strict=True):
    print(name, round(float(rows[3][5].split("/")[0]) - float(row[5].split("/")[0]), 1))

print("CellRUA Table 1. Verified orders. Parts, calibration requests.")
rows = table(47752, "S4.T1")
for row in [rows[-4], rows[-2], rows[-1]]:
    print(*row[:3], row[-1])

print("Second Nature Table 19. Two stove goals, 20 episodes each over three habit runs.")
rows = table(47702, "A8.T19")
for row in (rows[2], rows[5]):
    print(row[0], [count(v, 120) for v in row[1:4]], "of 120 per habit")
