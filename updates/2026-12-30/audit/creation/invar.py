"""Recompute distinct INVAR comparisons from version 1 of the published tables."""
import argparse
import re
from pathlib import Path

from lxml import html


def read(root):
    doc = html.parse(str(root / "2612.23888v1.html"), html.HTMLParser(encoding="utf-8"))
    for math in doc.xpath("//math[@alttext]"):
        tex = math.get("alttext")
        math.clear(keep_tail=True)
        math.text = tex
    return doc


def table(doc, anchor):
    figure, = doc.xpath('//figure[@id=$name]', name=anchor)
    return [[" ".join(c.text_content().split()) for c in r.xpath('./td|./th')]
            for r in figure.xpath(".//tr")]


def normalized(cell):
    return re.sub(r"^\\mathbf\{([\d.]+)\}$", r"\1", cell)


def count(text):
    return int(text.replace(",", ""))


def text_at(doc, anchor):
    element, = doc.xpath('//*[@id=$anchor]', anchor=anchor)
    return ' '.join(element.text_content().split())


def expect(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def corpus(doc):
    heading, *rows, total = table(doc, "A1.T7")
    expect(heading[-2:] == ["episodes", "pairs"] and len(rows) == 3, "Check Table 7 domains")
    n_episodes, n_pairs = map(count, total[-2:])
    expect((sum(count(x[-2]) for x in rows), sum(count(x[-1]) for x in rows))
           == (n_episodes, n_pairs), "Table 7 components differ from the published totals")
    print("Table 7 | episodes and clean/randomized image pairs")
    for domain, source, cameras, episodes, pairs in rows:
        print(f"{domain} | {cameras} | {episodes} | {pairs} ({count(pairs)/n_pairs:.3%})")
    print(f"Total: {n_episodes:,} episodes, {n_pairs:,} pairs and {2*n_pairs:,} image slots")
    print("The three ABC views count separately. Image slots do not identify unique states.")

    config = dict(table(doc, "A1.T8"))
    batch = int(re.search(r"= (\d+) global, domain-homogeneous", config["batch"])[1])
    schedule = int(re.search(r"(\d+)k steps", config["schedule"])[1])
    checkpoints = table(doc, "A2.T11")[2:]
    expect([r[0] for r in checkpoints] == ["20k (selected)", f"{schedule}k (final)"],
           "Check checkpoint selection in Table 11")
    print("Tables 8 and 11 | nominal sample slots if every update fills one global batch")
    for row in checkpoints:
        iterations = int(row[0].split("k")[0]) * 1000
        print(f"{row[0]} | {iterations:,} x {batch} = {iterations*batch:,}")
    print("No per-domain training weights or distinct-state counts inferred.")

    demos = table(doc, "A2.T9")[1:]
    print("\nTable 9 | successful simulation demonstrations for task-specific heads")
    for platform, tasks in (("Dexterous hand", 6), ("Parallel gripper", 2)):
        entries = [r for r in demos if r[0] == platform]
        expect(len(entries) == tasks, platform)
        print(f"{platform}: {tasks} tasks, {sum(count(r[2]) for r in entries):,} training, "
              f"{sum(count(r[3]) for r in entries):,} validation")
    fig = text_at(doc, "S4.F4")
    grasp, each, pour, jaw = map(int, re.search(
        r"(\d+) rollouts for dexterous grasping \((\d+) per object\), (\d+) for pouring, "
        r"and (\d+) per parallel-gripper task", fig).groups())
    expect(grasp == 5 * each, "Figure 4 five objects")
    print(f"Figure 4 | main hardware evaluation per method: {grasp} + {pour} + 2 x {jaw}"
          f" = {grasp+pour+2*jaw} rollouts. Separate ablation budgets.")


def bottle(doc):
    from fractions import Fraction
    heading, *rows = table(doc, "S4.T1")
    n = int(re.search(r"(\d+) real-world rollouts per method", text_at(doc, "S4.T1"))[1])
    expect(heading[1:] == ["Real-world SR", "Sim SR w/ visual DR", "Nominal Sim SR"],
           "The simulation columns in Table 1 changed")
    print("\nTable 1 | bottle in bin | compatible successes from rounded hardware rates"
          " | nominal sim | visual DR sim")
    for method, real, dr, nominal in rows:
        wins, = [k for k in range(n + 1)
                 if abs(Fraction(k, n) - Fraction(real)) < Fraction(1, 200)]
        print(f"{method} | {wins}/{n} | {nominal} | {dr}")
    for suffix, col in (("st1", 1), ("st2", 3), ("st3", 2)):
        tasks = table(doc, "A3.T13." + suffix)
        expect(tasks[2][0] == "put bottle in bin" and
               tasks[2][1:] == [row[col] for row in rows if "dex-only" not in row[0]],
               "Table 1 differs from the corresponding Table 13 bottle row")
    print("All six shared methods agree with Table 13 across the three conditions.")


def ablations(doc):
    appendix = {row[1]: row[2:] for row in table(doc, "A3.T18")[2:]}
    print("\nTable 3 | real dex / gripper, cross-checked against Table 18")
    rows = table(doc, "S4.T3")
    for row, label in zip(rows[2:], ("Invar (ours)", None, "no humanoid",
                                    ("20 objects", "5 tasks"), "50% of pairs", "25% of pairs"),
                          strict=True):
        if label is None:
            expect("+ humanoid" in row[1] and not any(row[2:]), "Expected continuation row")
            continue
        left, right = label if isinstance(label, tuple) else (label, label)
        dex, grip = appendix[left], appendix[right]
        values = list(map(normalized, row[2:]))
        expect(values == dex[::3] + grip[1::3], str(label))
        print(f"{left if left == right else 'one embodiment each'} | {values[0]} / {values[3]}")
    print("Table 4 | real, nominal, randomized. Fixed-budget within-embodiment comparisons.")
    for _, name, *values in table(doc, "S4.T4")[1:]:
        start = 0 if "objects" in name else 1
        expect(list(map(normalized, values)) == appendix[name][start::3], name)
        print(name, *map(normalized, values), sep=" | ")
    print("Table 5 | summary rates, real / nominal / randomized as published")
    names = ["Invar (ours)", "symmetric-DR", "ConvNeXt-T, ours",
             "ConvNeXt stock, unfroz.+DR", "Invar (ours) enc., DR BC data"]
    data = [r for r in table(doc, "S4.T5")[1:] if len(r) > 1]
    for row, name in zip(data, names, strict=True):
        values = list(map(normalized, row[1:]))
        expect(values == appendix[name][2::3], name)
        print(name, *values, sep=" | ")
    print("Table 6 | clean teacher minus independently randomized teacher, percentage points")
    groups, header, clean, random, _ = table(doc, "S4.T6")
    expect(header[1:] == ["Real-world SR", "Nominal Sim SR", "Sim SR w/ visual DR"] * 3,
           "Check the order in Table 6")
    for i, name in enumerate(groups[1:]):
        start = 1 + i*3
        delta = [round((float(a)-float(b))*100)
                 for a, b in zip(clean[start:start+3], random[start:start+3], strict=True)]
        print(f"{name}: {random[start]} -> {clean[start]} real, deltas {delta}")
    a = appendix["Invar (ours)"]
    print("Table 6 two-grasp means vs Table 3 dex full row (printed values):")
    for i, label in enumerate(("real", "nominal", "visual DR")):
        mean = (float(clean[1+i]) + float(clean[4+i])) / 2
        print(f"{label}: {mean:.2f} vs {a[3*i]}")
    print("No episode-level matching assumed across these tables.")
    print("\nTable 17 | patch match / content gap")
    for row in table(doc, "A3.T17")[1:]:
        print(row[0], row[-2].rstrip("†"), row[-1], sep=" | ")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source_dir", type=Path)
    source = read(cli.parse_args().source_dir)
    corpus(source)
    bottle(source)
    ablations(source)
