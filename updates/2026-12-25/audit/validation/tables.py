"""Check selected published tables from local HTML and JSON. No model execution."""
import json
from html.parser import HTMLParser
from pathlib import Path
import re
from statistics import mean
import sys


class Rows(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.records = {}
        self.row = None
        self.cell = False
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.row = []
            self.cell = False
            self.records[dict(attrs).get("id")] = self.row
        elif tag in {"td", "th"} and self.row is not None:
            self.cell = True
            self.row.append("")

    def handle_endtag(self, tag):
        if tag == "tr":
            self.row = None
        if tag in {"td", "th", "tr"}:
            self.cell = False

    def handle_data(self, data):
        if self.cell:
            self.row[-1] += data


def number(value):
    return float(re.search(r"-?\d+(?:\.\d+)?", value.replace("−", "-"))[0])


def check_card(root):
    rows = Rows(root / "2612.27229v1.html").records
    for i in (8, 9, 10, 11, 12):
        row = rows[f"S4.T2.6.{i}"]
        cells = [number(v) for v in row[-9:]]
        average = mean(cells[:7])
        assert abs(cells[-2] - average) < 0.1
        print("Table 2, row", i, "seven printed means", cells[:7],
              "recalculated", round(average, 3), "published hard/all", cells[-2:])
    for i in (3, 4):
        row = [v for v in rows[f"S5.T6.6.{i}"] if v.strip()]
        scores = [number(v) for v in row[-8:]]
        assert abs(mean(scores[:7]) - scores[7]) < 0.1
        print("Table 6, row", i, "mean from rounded cells", round(mean(scores[:7]), 3))
    for i in (2, 3):
        print("Table 8, row", i, [re.search(r"\d+/\d+", v)[0] for v in rows[f"S5.T8.6.{i}"][-4:]])


def check_validation(root):
    rows = Rows(root / "2612.10354v1.html").records
    full = [rows[f"S3.T1.pic1.1.1.{i}"] for i in range(3, 12)]
    for mode, col in (("Nanolize", 2), ("Goal", 3)):
        checks = [tuple(map(int, row[col+2].strip().split("/"))) for row in full]
        print(mode, "mean token change", round(mean(number(r[col]) for r in full), 2),
              "passed / total", [sum(group) for group in zip(*checks)])
    extra = [r for tag, r in rows.items() if tag and tag.startswith("S3.T2.pic1.1.") and
             any(v.strip() in {"All", "Selected"} for v in r)]
    print("Selected features only", sum("Selected" in r for r in extra), "of", len(extra))
    data = json.loads((root / "leaderboard.json").read_text(encoding="utf-8"))
    record, = [r for r in data["runs"] if r["label"] == "ChatGPT 6.1 Sol · high · Codex"]
    for label in ("formal", "visual", "kinematic"):
        measure = record["scores"][label]
        print("SimReadyBench", label, round(measure["value"], 2),
              measure["measured_attempts"], "measured of", measure["eligible_attempts"])


if __name__ == "__main__":
    check_card(Path(sys.argv[1]))
    check_validation(Path(sys.argv[1]))
