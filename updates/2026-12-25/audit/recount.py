"""Recount the per-task success rates published at https://focus-observability.github.io/."""
import argparse
import hashlib
from html.parser import HTMLParser
from pathlib import Path
from statistics import mean

DIGEST = "0993ca3c6f84d8bf7c83c61273ad273ad815ca2875aa83211f238388c03df94c"
RATES = (40, 60, 80)
METHODS = ("All data", "Random", "DemInf", "FOCUS-extra", "FOCUS-history")


class TaskPlots(HTMLParser):
    """Read the bar values for every retention setting, regardless of the visible tab."""

    def __init__(self):
        super().__init__()
        self.tasks = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("class") == "task-plot":
            self.task = attrs["aria-label"]
            if self.task in self.tasks:
                raise ValueError(f"Duplicate task {self.task}")
            self.tasks[self.task] = {}
        method = attrs.get("data-method")
        if method in METHODS:
            row = self.tasks[self.task]
            if method in row:
                raise ValueError(f"Duplicate {method} for {self.task}")
            row[method] = {rate: int(attrs[f"data-v{rate}"]) for rate in RATES}


def read_tasks(data):
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("Project page differs from the reviewed version")
    plots = TaskPlots()
    plots.feed(data.decode("utf-8"))
    plots.close()
    if len(plots.tasks) != 6:
        raise ValueError("Expected six task plots")
    for name, row in plots.tasks.items():
        if row.keys() != set(METHODS) or len(set(row["All data"].values())) != 1:
            raise ValueError(f"Missing comparison or inconsistent baseline for {name}")
    return plots.tasks


def report(tasks):
    print("Closed-loop success (%) at 60% retention")
    print("Gain (pp) = mean of FOCUS-extra and FOCUS-history minus full-data success.")
    print("Each task has equal weight. All calculations precede rounding.\n")
    print(f"{'Task':26}    Full  Random  DemInf   Extra  History    Gain")
    for name, row in tasks.items():
        full, random, deminf, extra, history = (row[m][60] for m in METHODS)
        gain = mean([extra, history]) - full
        print(f"{name:26}{full:8}{random:8}{deminf:8}{extra:8}{history:9}{gain:+8.1f}")

    print("\nSix-task means (%) and gains over full data (pp)")
    print("Retained    Full  Random  DemInf   Extra  History   FOCUS    Gain")
    for rate in RATES:
        full, random, deminf, extra, history = (
            mean(row[m][rate] for row in tasks.values()) for m in METHODS
        )
        focus = mean([extra, history])
        print(f"{rate:7}%{full:8.2f}{random:8.2f}{deminf:8.2f}{extra:8.2f}"
              f"{history:9.2f}{focus:8.2f}{focus - full:+8.1f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path, help="Local copy of the FOCUS project page")
    report(read_tasks(parser.parse_args().html.read_bytes()))
