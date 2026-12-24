"""Recount the five coverage columns of the authors' pinned Table 3."""
import argparse
import hashlib
import re
from pathlib import Path
from urllib.request import urlopen

REVISION = "2c7da233c823c838f24340b8ebd651eabe9789f4"
URL = f"https://raw.githubusercontent.com/xiarunyang/awesome-Rua-Harness/{REVISION}/evaluation.md"
DIGEST = "2c0fb97def228f879f3084f02b75ef33371973a253ad3abeea34287b918a7e6a"
COLUMNS = ("TC", "ER", "EU", "EE", "SC")


def summarize(data):
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("Expected the pinned evaluation.md")
    rows = {}
    for line in data.decode("utf-8").splitlines():
        if not line.startswith("|"):
            continue
        name, *marks = (cell.strip() for cell in line.strip("|").split("|"))
        if len(marks) != len(COLUMNS) or not set(marks) <= {"●", "◐", "–"}:
            continue
        name = re.fullmatch(r"\[([^]]+)\]\(.+\)", name).group(1)
        if name in rows:
            raise ValueError(f"Repeated entry {name}")
        rows[name] = dict(zip(COLUMNS, marks))
    if len(rows) != 26:
        raise ValueError(f"Expected 26 distinct rows, found {len(rows)}")
    print("Dimension  Direct  Partial  Absent")
    direct = {}
    for col in COLUMNS:
        marks = [row[col] for row in rows.values()]
        print(f"{col:9} {marks.count('●'):7} {marks.count('◐'):8} {marks.count('–'):7}")
        direct[col] = {name for name, row in rows.items() if row[col] == "●"}
    print("\nDirect ER entries")
    print(", ".join(sorted(direct["ER"])))
    print("\nAtlas intersections of direct coverage")
    for a, b in [("ER", "EU"), ("ER", "EE"), ("EU", "SC")]:
        common = direct[a] & direct[b]
        print(f"{a} + {b}  {len(common)}", *sorted(common))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Optional local copy of evaluation.md")
    args = parser.parse_args()
    if args.file:
        summarize(args.file.read_bytes())
    else:
        with urlopen(URL, timeout=30) as response:
            summarize(response.read())
