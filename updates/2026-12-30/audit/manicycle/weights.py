"""Recompute paired RoboLab successes from two public WeightSmith ledgers."""
import csv
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])
with Path(__file__).with_name("weights-inputs.tsv").open() as f:
    for entry in csv.DictReader(f, delimiter="\t"):
        data = (root / entry["file"]).read_bytes()
        assert sha256(data).hexdigest() == entry["sha256"]
        trial = json.loads(data)
        summary = trial["summary"]
        pairs = trial["per_slot"]
        first, last = summary["slots"]
        assert set(map(int, pairs)) == set(range(first, last + 1))
        pairs = Counter(tuple(row) for row in pairs.values())
        fixed, broke = pairs[False, True], pairs[True, False]
        wins = pairs[True, True]
        assert (fixed, broke) == (summary["fixed"], summary["broke"])
        assert (wins + broke, wins + fixed) == (summary["base_success"], summary["cand_success"])
        print(summary["cand"], first, last, "base", wins + broke, "new", wins + fixed,
              "gains", fixed, "losses", broke, "both", wins, "neither", pairs[False, False])
