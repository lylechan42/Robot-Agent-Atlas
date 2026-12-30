"""Check garment modes and real-robot outcome totals against two versioned HTML tables."""

import statistics
import sys
from pathlib import Path

from lxml import html


def table(directory, version, anchor):
    document = html.fromstring((directory / f"{version}.html").read_bytes())
    for row in document.get_element_by_id(anchor).xpath(".//tr"):
        yield [" ".join(cell.text_content().split()) for cell in row.xpath("./th|./td")]


def check(directory):
    for label, anchor in (("Vertex", "A3.T4"), ("Arm", "A3.T5")):
        grasp = [row for row in table(directory, "2511.06434v2", anchor) if "Grasp" in row]
        assert len(grasp) == 7
        print(label, "mean real-to-sim Chamfer (mm), seven grasps by type")
        for name, index in (("PyBullet", 3), ("Isaac Sim", 4), ("GarmentDynamics", 5)):
            mean = statistics.mean(float(r[r.index("Grasp") + 1 + index]) for r in grasp)
            print(name, f"{mean * 1000:.2f}")
    outcomes = {row[0]: int(row[-1]) for row in table(directory, "2612.29875v1", "S5.T2")
                if row and row[-1].isdigit()}
    assert len(outcomes) == 7
    for name, count in outcomes.items():
        print(name, f"{count}/90")
    for name in ("Memento, policy only", "Memento, offsets not re-taken"):
        print("Memento minus", name, f"{outcomes['Memento'] - outcomes[name]:+d} successful goals")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
