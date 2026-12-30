"""Recount published aggregate tables from seven versioned arXiv HTML inputs."""

import argparse
import re
from math import comb
from pathlib import Path

from lxml import html


def table(page, anchor):
    section, = page.xpath('//*[@id=$anchor]', anchor=anchor)
    return [
        [" ".join(cell.text_content().split()) for cell in row.xpath("./th|./td")]
        for row in section.xpath(".//tr")
    ]


def check(ok, where):
    if not ok:
        raise ValueError(f"Unexpected table content: {where}")


def count(cell, denominator):
    match = re.fullmatch(r"(\d+)/(\d+)(?: \(\d+%\))?", cell)
    check(match and int(match[2]) == denominator and int(match[1]) <= denominator, cell)
    return int(match[1])


def rate_count(value, n):
    k = round(float(value) * n)
    check(0 <= k <= n and abs(k / n - float(value)) < 1e-8, value)
    return k


def columns(rows, denominator):
    for col in (1, 2):
        values = [count(row[col], denominator) for row in rows[1:-1]]
        check(sum(values) == count(rows[-1][col], denominator * len(values)), rows[0][col])
        yield values


def confusion(real, sim, agreement):
    # For binary verdicts, real + sim counts joint successes twice and disagreements once.
    twice = real + sim - (10 - agreement)
    check(twice % 2 == 0, "verdict parity")
    both = twice // 2
    cells = (both, real - both, sim - both, agreement - both)
    check(min(cells) >= 0 and sum(cells) == 10, "verdict counts")
    return cells


def scene_rig(page):
    print("SceneRig | Tables 5, 6, 9, 10 and 11")
    full, sf = columns(table(page, "S5.T5"), 5)
    edit, repeat = columns(table(page, r"A3.SS5\par.tab1"), 5)
    check(full == repeat and len(full) == 5, "shared replay counts")
    print("25 successful physical demonstrations, identical commands replayed in simulation")
    print(f"SimFoundry {sum(sf)}/25, edits only {sum(edit)}/25, full {sum(full)}/25")
    print("Tasks with more successes than edits only:", sum(a > b for a, b in zip(full, edit)))
    methods = ("SimFoundry", "SceneRig")
    pooled = dict.fromkeys(methods, 0)
    wins = []
    stats = table(page, r"A3.SS4\par.tab2")
    for i, (name, anchor) in enumerate([("pi0.5", "S5.T6"), ("LingBot-VLA 2", r"A3.SS4\par.tab1")]):
        rows = table(page, anchor)
        check([r[0] for r in rows[1::2]] == ["Real-world", "", ""], anchor)
        counts = [[count(x, 10) for x in r[2:7]] for r in rows[1:]]
        for r, c in zip(rows[1:], counts, strict=True):
            check(sum(c) == count(r[7], 50), anchor)
        real = counts[0]
        for j, method in enumerate(methods):
            check(rows[2 + 2*j][:2] == [method, "success"], method)
            sim, match = counts[1+2*j:3+2*j]
            cells = [confusion(*trial) for trial in zip(real, sim, match, strict=True)]
            totals = [sum(col) for col in zip(*cells)]
            check(stats[2*i+j+1][2 - j].startswith(f"{2*sum(match)}%"), "agreement")
            pooled[method] += sum(match)
            print(f"{name} / {method}: real {sum(real)}/50, sim {sum(sim)}/50, agree {sum(match)}/50")
            print("  Both succeeded, real only, sim only, both failed:", *totals)
        pair = stats[1 + 2*i][-1].split(",")[0]
        plus, minus = map(int, pair.split(" vs. "))
        check(plus - minus == sum(counts[4]) - sum(counts[2]), name)
        wins.append((plus, minus))
    gains, losses = map(sum, zip(*wins))
    check(stats[5][-1].startswith(f"{gains} vs. {losses},"), "pooled discordance")
    n = gains + losses
    p = 2 * sum(comb(n, j) for j in range(min(gains, losses)+1)) / 2**n
    print(f"Correct episode verdicts out of 100: {pooled}. Gained {gains}, lost {losses}.")
    print(f"Exact two-sided McNemar p = {p:.5f} (episode pairs, no clustering adjustment)")


def real_to_gym(page):
    rows = table(page, "S4.T3")
    print("\nReal2Gym | Table 3, 10 trials per task per method")
    print("Task order:", " / ".join(rows[0][1:]+rows[5][1:]))
    for row, other in zip(rows[2:5], rows[7:10], strict=True):
        check(row[0] == other[0], row[0])
        successes = [rate_count(block[i], 10) for block in (row, other) for i in (1, 5)]
        print(row[0], successes, f"{sum(successes)}/40")
    print("Aggregate rates do not identify individual gains or losses.")


def embodied_gen(generator, downstream):
    print("\nEmbodiedGen V2 | Table 4, sequential world generation")
    q = {r[1]: r[2] for r in table(generator, "S3.T4")[1:]}
    n = int(q["Generated task-conditioned worlds"].split()[0])
    objects = int(q["Object asset instances generated"].split()[0])
    check(round(objects/n, 2) == float(q["Avg. interactive asset instances per world"].split()[0]), "objects")
    pct = float(q["Final environment acceptance rate"].removesuffix("%"))
    accepted, = (k for k in range(n+1) if round(100*k/n, 1) == pct)
    print(f"{objects} objects across {n} worlds. Manual acceptance {pct}% implies {accepted}/{n} at 0.1-point rounding.")
    print("Choi et al. | Tables 1 and 2, separate downstream study cited by EmbodiedGen V2 Table 5")
    rows = table(downstream, "S4.T1")
    for r in rows[4:9]:
        id_rate, ood_rate = [float(r[j].split("±")[0]) for j in (1, 4)]
        gap = round(id_rate - ood_rate, 1)
        check(gap == float(r[6]), r[0])
        print(f"{r[0]}: ID {id_rate:.1f}%, OOD {ood_rate:.1f}%, gap {gap:.1f} points")
    trials = table(downstream, "S4.T2")
    check([r[0] for r in trials[15:27]] == list(map(str, range(12))), "hardware scenes")
    for j, name in [(2, "Imitation"), (7, "RL on 100 scenes")]:
        check(trials[14][j-1].startswith("SR "), "success column")
        total = sum(rate_count(r[j], 10) for r in trials[15:27])
        check(round(total / 120, 3) == float(trials[27][j]), name)
        print(f"Real pick and place, {name}: {total}/120 ({100*total/120:.1f}%)")


def other_controls(smith, foundry, agent):
    print("\nSceneSmith | Table 12, four tasks and 25 simulated scenes each")
    good, degraded = columns(table(smith, "A12.T12"), 25)
    print(f"Standard {sum(good)}/100, degraded {sum(degraded)}/100, "
          f"tasks improved {sum(a > b for a, b in zip(good, degraded))}/4")
    print("NVIDIA SimFoundry | Table 2, real success percentages")
    r = table(foundry, "S5.T2")
    check(r[0][1:] == ["π0.5-DROID", "π0.5-FT", "π0.5-DROID-FT"], "policy identifiers")
    for label, *vals in r[3:]:
        print(label, f"before and after DROID fine-tuning {vals[0]}% -> {vals[2]}%, base fine-tuned {vals[1]}%")
    print("SceneAgent | Table 2, simulated demonstration count sweep")
    rows = table(agent, "S4.SS4.fig1.1")
    paired = {}
    for label, sim, sim_rate, real, real_rate in rows[2:]:
        if real == "/":
            continue
        check(100 * count(sim, 200)/200 == float(sim_rate[:-1]), label)
        check(100 * count(real, 50)/50 == float(real_rate[:-1]), label)
        paired[label] = (count(sim, 200), count(real, 50))
        print(f"{label} demonstrations: sim {sim}, real {real}")
    check(len(paired) == 7, "reported hardware configurations")
    print("Best in simulation and on hardware among those tested in both:",
          *[max(paired, key=lambda k: paired[k][i]) for i in (0, 1)])
    baseline = table(agent, "S4.T3")[1]
    check(paired["2k"] == (count(baseline[1], 200), count(baseline[3], 50)), "Table 3 baseline")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    directory = parser.parse_args().input

    def read(version):
        page = html.fromstring((directory / (version + ".html")).read_text(encoding="utf-8"))
        for node in page.xpath("//annotation"):
            node.drop_tree()
        return page

    scene_rig(read("2610.28585v1"))
    real_to_gym(read("2609.37089v2"))
    embodied_gen(read("2607.07459v3"), read("2603.18532v4"))
    other_controls(read("2602.09153v2"), read("2606.28276v4"), read("2610.34745v1"))


if __name__ == "__main__":
    main()
