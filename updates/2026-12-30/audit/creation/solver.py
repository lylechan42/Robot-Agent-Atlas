"""Check the published Alloy and CodeHOI tables. Run with a directory of versioned arXiv HTML."""
import argparse
from decimal import Decimal, ROUND_HALF_UP
from math import comb, sqrt
from pathlib import Path
import re

from lxml import html


def table(doc, anchor):
    figure, = doc.xpath('//figure[@id=$name]', name=anchor)
    return [[(" ".join(cell.text_content().split())) for cell in row.xpath('./th|./td')]
            for row in figure.xpath('.//tr')]


def check(ok, label):
    if not ok:
        raise ValueError(f"Unexpected table entry: {label}")


def wilson(k, n):
    z = 1.959963984540054
    mid = (k + z**2 / 2) / (n + z**2)
    delta = z * sqrt(k * (n - k) / n + z**2 / 4) / (n + z**2)
    return tuple(100 * x for x in (mid - delta, mid + delta))


def scientific(cell):
    if cell == "exact":
        return 0.0
    match = re.fullmatch(r"([\d.]+)\\times\s*10\^\{(-?\d+)\}", cell)
    if not match:
        raise ValueError(f"Expected a scientific number, got {cell!r}")
    return float(match[1] + "e" + match[2])


def alloy(doc):
    print("Alloy Table 2 | separate test seeds, one training run per pouring setup")
    rows = table(doc, "S4.T2")
    check(rows[0][-1] == "Held-out success", "Alloy Table 2 heading")
    for key in ("Pouring:", "Cup pouring:"):
        (task, setup, duration, outcome), = [r for r in rows[1:] if r[0].startswith(key)]
        match = re.fullmatch(r"(\d+)/(\d+), ([\d.]+) % \[([\d.]+), ([\d.]+)\]", outcome)
        check(match, outcome)
        wins, n = map(int, match.group(1, 2))
        lo, hi = wilson(wins, n)
        for raw, printed in zip((100 * wins / n, lo, hi), match.group(3, 4, 5)):
            check(abs(raw - float(printed)) <= 0.05 if "." in printed else
                  abs(raw - float(printed)) <= 0.5, task)
        print(f"{task} | {setup}, {duration} | {wins}/{n} = {wins/n:.2%}, "
              f"95% Wilson [{lo:.2f}, {hi:.2f}]%")
    print("Threshold: at least 75% of water in the bowl. No matched comparison.")
    print("\nAlloy Table 4 | development build, CPU, one run per reference")
    rows = table(doc, "S4.T4")
    check(len(rows) == 11 and rows[0][-2:] == ["Error", "Tolerance"], "Alloy Table 4")
    fractions = {}
    for name, _, error, limit in rows[1:]:
        value, tolerance = map(scientific, (error, limit))
        check(0 <= value <= tolerance and tolerance > 0, name)
        fractions[name] = value / tolerance
        if name == "Liquid at rest":
            print(f"Static wall force: reported error {value:g}, tolerance {tolerance:g}")
    check(len(fractions) == 10, "reference count")
    tightest = max(fractions, key=fractions.get)
    print(f"Checks within tolerance: {len(fractions)}/10. Largest error/tolerance: "
          f"{tightest} ({fractions[tightest]:.3f}).")
    print("These are selected analytic checks. They do not measure pouring on hardware.")


def invert(pct, n):
    """Invert a rounded percentage only when one integer count is compatible."""
    k, = [k for k in range(n + 1)
          if (Decimal(100 * k) / n).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
          == Decimal(pct)]
    return k


def codehoi(doc):
    recon = table(doc, "S4.T1")
    check(recon[1][16].startswith("In (") and len(recon) == 6, "CodeHOI Table 1")
    print("\nCodeHOI Table 1 | reconstruction, five clips of flowing matter")
    print("Best reported containment: %.1f%%" % max(float(row[16]) for row in recon[2:]))
    print("\nCodeHOI Tables 2 and 4 | hidden generation score versus internal approval")
    by_material = table(doc, "S4.T2")
    check(by_material[0][1:] == ["Rigid", "Deformable", "Co-dimensional", "Flowing"],
          "CodeHOI Table 2 groups")
    check(all(key.startswith("SR (") for key in by_material[1][1::4]), "Table 2 SR")
    counts = {row[0]: [invert(p, 20) for p in row[1::4]] for row in by_material[2:]}
    approval = table(doc, "A3.T4")
    check(len(counts) == 4 and set(counts) == {r[0] for r in approval[2:]}, "backbones")
    print("Model | solved by material (each /20) | initial -> retained (/80) | "
          "solved/accepted | solved/rejected")
    for row in approval[2:]:
        model = row[0]
        first, final, accepted = (invert(row[i], 80) for i in (1, 2, 5))
        good, missed = invert(row[6], accepted), invert(row[7], 80 - accepted)
        check(good + missed == final == sum(counts[model]), model)
        print(f"{model} | {counts[model]} | {first} -> {final} | "
              f"{good}/{accepted} | {missed}/{80-accepted}")
    print("\nCodeHOI Table 5 | Opus 5.5, only 40 initially rejected and unsolved tasks")
    print("Revisions | feedback/fresh solved | both/feedback only/fresh only/neither | "
          "output tokens (k) per run | two-sided exact paired p")
    table5 = table(doc, "A3.T5")
    check([r[0] for r in table5[2:]] == list("0123"), "revision budgets")
    for row in table5[2:]:
        feedback, fresh = invert(row[1], 40), invert(row[4], 40)
        plus, minus = map(int, row[8].split("/"))
        both = feedback - plus
        neither = 40 - both - plus - minus
        check(both == fresh - minus and min(both, neither) >= 0, row[0])
        discordant = plus + minus
        p = min(1, 2 * sum(comb(discordant, i) for i in range(min(plus, minus) + 1))
                / 2**discordant)
        print(f"{row[0]} | {feedback}/{fresh} | {both}/{plus}/{minus}/{neither} | "
              f"{row[2]}/{row[5]} | {p:.4f}")
    print("Separate budgets reuse tasks. Paired p values are an editorial calculation.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source_dir", type=Path)
    root = cli.parse_args().source_dir
    for paper, review in [("2611.16312v1", alloy), ("2611.31976v1", codehoi)]:
        doc = html.parse(str(root / (paper + ".html")), html.HTMLParser(encoding="utf-8"))
        # Use one copy of each numeric value, omitting duplicate MathML displays.
        for node in doc.xpath("//math[@alttext]"):
            tex = node.get("alttext")
            node.clear(keep_tail=True)
            node.text = tex
        review(doc)
