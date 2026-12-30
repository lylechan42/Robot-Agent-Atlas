"""Recount published replay rates and compare closing-time errors. No rollout is run."""
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from statistics import mean
import sys

from lxml import html


def table(name, anchor):
    doc = html.parse(str(Path(sys.argv[1]) / (name + ".html")))
    for row in doc.xpath('//*[@id=$a]//tr', a=anchor)[2:]:
        yield [" ".join(el.text_content().split()) for el in row.xpath("./td|./th")]


def recover(text, n):
    """Find the unique integer count compatible with a two-decimal percentage."""
    percentage = Decimal(text.rstrip("%"))
    matches = [x for x in range(n + 1)
               if (Decimal(100 * x) / n).quantize(Decimal(".01"), rounding=ROUND_HALF_UP)
               == percentage]
    if len(matches) != 1:
        raise ValueError((text, n, matches))
    return matches[0]


print("TwinScaler Table 4. Counts inferred from displayed rates and equal cell sizes.")
for name, rate, mask, position, policy in table("2611.41005v1", "S4.T4"):
    print(name, "replay", recover(rate, 16 * 10), "/ 160",
          "policy", recover(policy, 8 * 4 * 10), "/ 320", "position", position)
print("Separate frozen replay in section 4.4", recover("93.75", 16 * 5), "/ 80")
print("ForceTwin Table III. Errors from rounded closing times (%).")
rows = list(table("2609.21751v1", "S4.T3.fig2"))
for label, col in [("prior", 5), ("fitted", 3)]:
    errors = []
    for row in rows[:-1]:
        real = float(row[2])
        err = abs(float(row[col]) / real - 1) * 100
        assert abs(err - float(row[col + 1])) <= .051
        errors.append(err)
    assert abs(mean(errors) - float(rows[-1][col + 1])) <= .051
    print(label, [round(x, 2) for x in errors], "mean", round(mean(errors), 2))
