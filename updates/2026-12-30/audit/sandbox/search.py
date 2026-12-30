"""Recount published tables from versioned arXiv HTML files. Requires lxml."""
from pathlib import Path
import re
from statistics import mean
import sys

from lxml import html


def table(doc, anchor):
    figure, = doc.xpath('//figure[@id=$anchor]', anchor=anchor)
    caption, = figure.xpath('./figcaption')
    rows = [[" ".join(c.text_content().split()) for c in r.xpath('./th|./td')]
            for r in figure.xpath('.//tr')]
    return " ".join(caption.text_content().split()), rows


def simify(doc):
    _, rows = table(doc, "S5.T1")
    tasks = rows[0][1:-1]
    scores = {}
    print("Simify Table I | normalized simulation scores, not hardware success rates")
    for method, *cells, reported in rows[1:]:
        scores[method] = dict(zip(tasks, map(float, cells), strict=True))
        average = mean(scores[method].values())
        if f"{average:.1f}" != reported:
            raise ValueError(f"{method}: mean {average} disagrees with {reported}")
        print(f"{method}: {average:.1f} (reported {reported})")
    before, after = scores["Simify-NoVal"], scores["Simify (ours)"]
    gains = {t: after[t] - before[t] for t in tasks}
    print(f"Final noisy validation: mean change {mean(gains.values()):+.1f} points")
    for t in tasks:
        print(f"  {t}: {before[t]:.1f} -> {after[t]:.1f} ({gains[t]:+.1f})")


def success_counts(doc, anchor):
    caption, rows = table(doc, anchor)
    n = int(re.search(r"over (\d+) trials", caption)[1])
    counts = {}
    for method, *rates in rows[1:]:
        counts[method] = {}
        for task, rate in zip(rows[0][1:], rates, strict=True):
            hits, remainder = divmod(n * int(rate.removesuffix("%")), 100)
            if remainder or not 0 <= hits <= n:
                raise ValueError(f"{anchor}: {rate} inconsistent with {n} trials")
            counts[method][task] = hits
    return n, counts


def simpact(doc):
    n, counts = success_counts(doc, "S4.T3")
    print("\nSIMPACT Table 3 | hardware counts inferred from percentages")
    full = counts["Ours"]
    for method, row in counts.items():
        total, trials = sum(row.values()), n * len(row)
        print(f"{method}: {total}/{trials} ({100 * total / trials:.1f}%)")
    for method in ("w/o simulation rollout", "w/o VLM optimizer"):
        delta = {t: full[t] - counts[method][t] for t in full}
        flat = ", ".join(t for t in delta if not delta[t]) or "none"
        print(f"Full vs {method}: {sum(delta.values()):+d} successes. Tied tasks: {flat}")

    m, samples = success_counts(doc, "S4.T4")
    print("\nSIMPACT Table 4 | 3, 10 and 20 proposals, hardware successes per task")
    for task in samples["10 samples"]:
        a, b, c = (samples[f"{k} samples"][task] for k in (3, 10, 20))
        if n != m or b != full[task]:
            raise ValueError(f"{task}: default result differs between Tables 3 and 4")
        print(f"{task}: {a}/{m} -> {b}/{m} -> {c}/{m} (10 to 20: {c-b:+d})")
    print("Aggregate differences only. No trial pairing inferred.")


def confusion(cells):
    # Solve for integer counts using the published ratios at their printed precision.
    solved, n = map(int, cells[0].split("/"))
    matches = []
    for tp in range(1, solved + 1):
        for fp in range(n - solved + 1):
            accepted = tp + fp
            metrics = (tp / accepted, tp / solved, 2 * tp / (accepted + solved))
            if [f"{x:.2f}" for x in metrics] == cells[1:]:
                matches.append((tp, fp, n - solved - fp, solved - tp))
    if len(matches) != 1:
        raise ValueError(f"Cannot uniquely reconstruct counts for {cells}")
    return matches[0]


def vptwin(doc):
    _, rows = table(doc, "S4.T2")
    tasks = rows[0][1:]
    if rows[1][1:] != ["Success", "Precision", "Recall", "F1-score"] * len(tasks):
        raise ValueError("Unexpected VPTwin critic columns")
    print("\nVPTwin Table 2 | separate hardware study, rejected plans tested for audit")
    for method in ("SIMPACT", "VPTwin"):
        row, = [r for r in rows[2:] if r[0] == method]
        false_accepts = 0
        for i, task in enumerate(tasks):
            cells = row[1 + 4*i : 5 + 4*i]
            tp, fp, tn, fn = confusion(cells)
            false_accepts += fp
            print(f"{method} | {task}: {cells[0]} solved, {tp+fp} accepted, "
                  f"{tn+fn} rejected. TP={tp} FP={fp} TN={tn} FN={fn}")
        print(f"{method} false accepts: {false_accepts}")


if __name__ == "__main__":
    root = Path(sys.argv[1])
    for version, recount in [("2609.33982v1", simify), ("2512.05955v2", simpact),
                             ("2609.33104v1", vptwin)]:
        recount(html.parse(str(root / f"{version}.html")))
