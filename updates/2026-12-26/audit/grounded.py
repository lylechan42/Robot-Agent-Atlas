"""Read the GroundedRUA episode table with PyArrow. Pass episodes.parquet as argument."""
import hashlib
import sys
from collections import Counter
from pathlib import Path

import pyarrow.parquet as pq


def summarize(path):
    # https://huggingface.co/datasets/liyuanshuai/GroundedRUA-BEHAVIOR-300/blob/f8953817e0270f9307c956620be4b43e3a2e2215/data/episodes.parquet
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == "be15d820d88ea74ffc48a9855680f2d06c2b8abd56168c07d93ef934c564733d"
    rows = pq.read_table(path).to_pylist()
    assert len(rows) == 300
    assert {(r["task_id"], r["instance_id"]) for r in rows} == {
        (task, instance) for task in range(100) for instance in (301, 306, 308)
    }
    assert {(r["seed"], r["model"], r["effort"]) for r in rows} == {(0, "gpt-6.2-sol", "max")}
    print("SHA-256", digest)
    for group in (301, 306, 308, None):
        subset = [r for r in rows if group is None or r["instance_id"] == group]
        wins = sum(r["success"] for r in subset)
        mean = sum(r["Q"] for r in subset) / len(subset)
        print(group or "Overall", f"{wins}/{len(subset)}", f"mean progress {mean:.6f}")
    won = [sum(r["success"] for r in rows if r["task_id"] == i) for i in range(100)]
    print("Number of successes per task across three instances", sorted(Counter(won).items()))


if __name__ == "__main__":
    summarize(Path(sys.argv[1]))
