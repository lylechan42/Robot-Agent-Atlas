"""Recount two Moonlake reports from public HTML. Python 3.10+, lxml."""
import argparse
from collections import Counter
from pathlib import Path
import re
from statistics import correlation, mean

from lxml import html


def check(condition, description):
    if not condition:
        raise ValueError(description)


def assets(doc):
    methods = ("Moonlake", "Astra", "Lightwheel", "Palatial")
    heading, = doc.xpath('//*[@id="quantitative-benchmarks"]')
    summary, *details = heading.xpath('following::table')
    points, wins = Counter(), Counter()
    complete = 0
    omitted = []
    for table in details:
        header, *rows = [
            [" ".join(c.text_content().split()) for c in row.xpath("./th|./td")]
            for row in table.xpath(".//tr")
        ]
        for row in rows:
            if not row[0].endswith(("↑", "↓")):
                continue
            cells = [row[header.index(m)] for m in methods]
            if "—" in cells:
                omitted.append(row[0])
                continue
            complete += 1
            sign = 1 if row[0].endswith("↑") else -1
            values = [sign * float(v.replace(",", "").rstrip("%")) for v in cells]
            for m, x in zip(methods, values):
                # Three points for beating all peers. Split a tie evenly.
                points[m] += sum(x > y for y in values) + (values.count(x) - 1) / 2
                wins[m] += x == max(values)
    check(complete == 22 and len(omitted) == 1 and "(SDF)" in omitted[0],
          "Unexpected set of ranked asset metrics")
    header, scores, firsts = [
        [c.text_content().strip() for c in row.xpath("./th|./td")]
        for row in summary.xpath(".//tr")
    ]
    check([m.rstrip("*") for m in header[1:]] == list(methods), "Summary order changed")
    print("August | rank points over 22 metrics, normalized score and first places including ties")
    for m, total, won in zip(methods, scores[1:], firsts[1:], strict=True):
        normalized = 100 * points[m] / (3 * complete)
        check(f"{normalized:.1f}" == total and f"{wins[m]} / {complete}" == won, m)
        print(f"  {m}: {points[m]:g}/{3*complete}, {normalized:.1f}, {wins[m]}/{complete}")
    print("  Excluded the SDF triangle row without four published values.")
    print("  Palatial covers five of ten assets. These ranks are not functional pass rates.")


def chart(doc, prefix):
    value, = doc.xpath('//svg[starts-with(@aria-label, $p)]/@aria-label', p=prefix)
    return value


def policies(doc):
    text = chart(doc, "Sim-real correlation of the 15 policies")
    records = re.findall(
        r"([a-z-]+), (?:\d+ episodes|RL epoch \d+) (e?\d+): real ([\d.]+)%, simulation ([\d.]+)%",
        text,
    )
    rows = {(task, k): (float(x), float(y)) for task, k, x, y in records}
    check(len(records) == len(rows) == 15, "Expected 15 policy checkpoints")
    x, y = zip(*rows.values())
    r = correlation(x, y)
    gaps = []
    for a, b in rows.values():
        inversions = [abs(a - c) for c, d in rows.values() if (a - c) * (b - d) < 0]
        gaps.append(max(inversions, default=0))
    mmrv = mean(gaps) / 100
    check(f"Pearson {r:.2f}, mean maximum rank violation {mmrv:.3f}" in text,
          "Pooled statistics disagree with the chart")
    print(f"October | {len(rows)} rounded points, r={r:.5f}, MMRV={mmrv:.5f}")
    matched = 0
    for task, n in [("bottles-in-the-bin", 4), ("sort-from-tote", 7), ("mug-flipping", 4)]:
        subset = {k: v for (name, k), v in rows.items() if name == task}
        check(len(subset) == n, task)
        by_real, by_sim = [max(subset, key=lambda k: subset[k][i]) for i in (0, 1)]
        matched += by_sim == by_real
        best, actual = subset[by_real][0], subset[by_sim][0]
        print(f"  {task} n={n}: sim picks {by_sim} ({actual:.1f}% real), "
              f"real picks {by_real} ({best:.1f}% real), gap {best-actual:.1f} pp")
    print(f"  Same top checkpoint on {matched}/3 tasks by displayed progress. No uncertainty test.")
    print("  Numeric labels are demonstration counts. An e prefix denotes a sorting RL epoch.")
    tiers = chart(doc, "Sort-from-tote progress by tier")
    overall = re.search(
        r"Overall: Teleop 50 ([\d.]+)%, RL epoch 24 ([\d.]+)%, RL epoch 56 ([\d.]+)%", tiers
    )
    real = [rows["sort-from-tote", k][0] for k in ("50", "e24", "e56")]
    check(overall and list(map(float, overall.groups())) == real, "Physical totals disagree")
    with_rft, without_rft = chart(doc, "The same RL recipe").split("without rejection fine-tuning:")
    with_rft = dict(re.findall(r" (\d+) ([\d.]+)%", with_rft))
    without_rft = dict(re.findall(r" (\d+) ([\d.]+)%", without_rft))
    shared = sorted(set(with_rft) & set(without_rft), key=int)
    check(shared == ["4", "8", "12", "16"], "Paired epoch range changed")
    ep = shared[-1]
    print(f"  Sorting on hardware, 50 demos to RL epoch 56: {real[0]}% to {real[2]}%, "
          f"change {real[2]-real[0]:.1f} pp across the whole update.")
    print(f"  Last shared simulation epoch {ep}: {with_rft[ep]}% with rejection fine-tuning, "
          f"{without_rft[ep]}% without. The former includes 10k additional training steps.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("inputs", type=Path)
    root = cli.parse_args().inputs
    for slug, run in [("evaluating-3d-agent", assets), ("simulation-enabled-scaling-paradigm", policies)]:
        run(html.parse(str(root / (slug + ".html")), html.HTMLParser(encoding="UTF-8")))
