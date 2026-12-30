"""Run with a directory containing 2612.45610v1.html and 2612.46665v1.html."""
from pathlib import Path
import sys

from lxml import html


def read(name):
    return html.parse(str(Path(sys.argv[1]) / (name + "v1.html")))


def cells(doc, row_id):
    row, = doc.xpath("//*[@id=$name]", name=row_id)
    values = row.xpath("./th|./td")
    return [" ".join("".join(v.xpath(".//text()[not(ancestor::annotation)]")).split()) for v in values]


def implied(denominator, pct):
    candidates = [i for i in range(denominator + 1) if round(100 * i / denominator, 2) == float(pct)]
    if len(candidates) != 1:
        raise ValueError((denominator, pct))
    return candidates[0]


law = read("2612.45610")
baseline = cells(law, "A3.T9.10.4")
shift = cells(law, "A3.T9.10.8")
assert baseline[0] == "Clean baseline" and shift[0].startswith("Agent view")
print("LAW Table 9, +y shift of the agent camera only, 400 trials")
for model, clean_rate, rate, retention in [
    ("ANN", baseline[1], shift[1], shift[3]),
    ("SNN", baseline[3], shift[5], shift[7]),
]:
    clean = implied(400, clean_rate)
    shifted = implied(400, rate)
    kept = implied(clean, retention)
    print(model, "clean", clean, "shifted", shifted, "kept", kept,
          "lost", clean - kept, "gained", shifted - kept)

drive = read("2612.46665")
success, failure = [list(map(int, cells(drive, "A3.T11.6." + n)[-4:])) for n in ("3", "4")]
assert sum(success + failure) == 220
print("DriveSys2 Table 11, 220 routes. Native SimLingo successes", sum(success))
for model, i in [("6.2", 1), ("6.3", 2)]:
    kept = success[0] + success[i]
    added = failure[0] + failure[i]
    print(model, "solved", kept + added, "kept", kept, "lost", sum(success)-kept, "gained", added)
