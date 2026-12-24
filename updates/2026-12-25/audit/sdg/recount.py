"""Recalculate published summaries from five local arXiv HTML tables, using Python 3.10+."""
import argparse
import csv
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import re
from statistics import mean


class Table(HTMLParser):
    """Keep the named table's cells in source order, reading each equation once."""

    def __init__(self, anchor):
        super().__init__()
        self.prefix = anchor + "."
        self.rows = []
        self.row = self.cell = None
        self.in_math = False

    def handle_starttag(self, tag, attrs):
        if tag == "tr" and dict(attrs).get("id", "").startswith(self.prefix):
            self.row = []
        elif self.row is not None and tag in ("td", "th"):
            self.cell = []
        elif self.cell is not None and tag == "math":
            self.cell.append(dict(attrs)["alttext"])
            self.in_math = True

    def handle_data(self, data):
        if self.cell is not None and not self.in_math:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag == "math":
            self.in_math = False
        elif self.cell is not None and tag in ("td", "th"):
            self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif self.row is not None and tag == "tr":
            self.rows.append(self.row)
            self.row = None


def number(cell):
    """Extract the displayed point estimate, excluding deviations and intervals."""
    return float(re.search(r"\d+(?:\.\d+)?", cell).group())


def counts(label, cells, trials):
    """Find the only integer count consistent with each one-decimal percentage."""
    totals = []
    for cell in cells:
        value = number(cell)
        matches = [n for n in range(trials + 1) if round(100 * n / trials, 1) == value]
        if len(matches) != 1:
            raise ValueError(f"Ambiguous or impossible percentage {cell} for n={trials}")
        totals.append(matches[0])
    n = trials * len(cells)
    rate = sum(totals) / n * 100
    print(f"{label:20} {str(totals):26} {sum(totals):3}/{n}  {rate:6.2f}%")
    return rate


def cast(rows):
    print("CAST   Table IV   Physical transfer, 30 trials per task")
    print("Task order   " + " / ".join(rows[1][-4:]))
    for row in rows[2:]:
        if len(row) == 9:  # Four simulation columns followed by four physical columns.
            counts(row[0], row[-4:], 30)


def mmpf(rows):
    print("MMPF   Table VII   Table dataset, 20 trials per primitive")
    print("Primitive order   " + " / ".join(rows[1][2:]))
    for block in ("filter", "relabel"):
        for method, pooled, *values in rows[2:5]:
            rate = counts(f"{block} {method}", values, 20)
            if round(rate, 1) != number(pooled):
                raise ValueError(f"Pooled rate mismatch for {method}")
        rows = rows[5:]
    print("The unfiltered reference repeats. These are primitive-level totals. Whole episodes were not counted.")


def datamil(rows):
    print("DataMIL   Appendix C.7, Table 1   LIBERO only")
    tasks = rows[2:12]
    means = [[number(v) for v in row[1:]] for row in tasks]
    print("Method             Ten-task mean   Printed mean")
    for label, col, shown in zip(rows[0][1:], zip(*means), rows[12][1:], strict=True):
        print(f"{label:18} {mean(col):13.2f} {number(shown):14.2f}")
    wins = [row[0] for row, values in zip(tasks, means) if values[-1] > max(values[:-1])]
    print(f"DataMIL strictly highest on {len(wins)}/10 tasks   " + ", ".join(wins))
    print("The AR mean differs by 0.01 point. Unrounded values are unavailable here.")


def rank_test(rows):
    print("What Demonstration Curation Metrics Do to Your Policy   Table II")
    # Rank the seven methods only. The oracle and contaminated reference lack AUROC.
    methods = [row for row in rows[1:] if re.search(r"\d", row[1])]
    x, y = ([number(row[column]) for row in methods] for column in (1, 2))
    n = len(methods)
    if n != 7 or len(set(x)) != n or len(set(y)) != n:
        raise ValueError("Expected seven methods and distinct ranks in each column")
    print("Method                 AUROC    Success (%)    Rank difference")
    squared = 0
    for row, a, b in zip(methods, x, y):
        difference = sorted(x).index(a) - sorted(y).index(b)
        squared += difference**2
        print(f"{row[0]:21} {a:7.3f} {b:14.1f} {difference:+18}")
    rho = 1 - 6 * squared / (n * (n * n - 1))
    print(f"Squared rank differences sum to {squared}. Spearman rho = {rho:+.5f}.")
    print("Section V-B reports -0.14. Both estimates are near zero but the signs differ.")


def ttr(rows):
    print("TTR   Table 3   Real robot, 27 trials per task")
    print("Task order   " + " / ".join(row[0] for row in rows[1:]))
    for method, *rates in list(zip(*rows, strict=True))[1:]:
        counts(method, rates, 27)


def main(folder):
    with Path(__file__).with_name("sources.tsv").open(encoding="utf-8") as stream:
        digests = {r["file"]: r["sha256"] for r in csv.DictReader(stream, delimiter="\t")}
    print("Integer counts are inferred from rounded task rates and the reported budgets.")
    print("No trial logs or policies were used.")
    for version, anchor, report in [
        ("2612.01738v1", "S5.T4", cast),
        ("2608.07895v1", "S4.T7", mmpf),
        ("2505.09603v2", "A3.T1", datamil),
        ("2606.10229v1", "S5.T2", rank_test),
        ("2612.32777v1", "Sx4.T3", ttr),
    ]:
        path = folder / (version + ".html")
        data = path.read_bytes()
        if sha256(data).hexdigest() != digests[path.name]:
            raise ValueError(f"{path.name} differs from the reviewed file")
        table = Table(anchor)
        table.feed(data.decode("utf-8"))
        table.close()
        print()
        report(table.rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Folder containing the files in sources.tsv")
    main(parser.parse_args().folder)
