"""Read the three public CSVs at the pinned revision in fast-inputs.tsv."""
import csv
from hashlib import sha256
from pathlib import Path
import sys


def read_csv(path, delimiter=","):
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh, delimiter=delimiter))


tables = {}
for item in read_csv(Path(__file__).with_name("fast-inputs.tsv"), "\t"):
    path = Path(sys.argv[1]) / item["file"]
    if sha256(path.read_bytes()).hexdigest() != item["sha256"]:
        raise ValueError(path.name)
    tables[path.stem] = read_csv(path)

practice = {r["task"] for r in tables["rl_rounds_by_task"]}
assert len(practice) == 8
results = {"sft": {}, "rl": {}}
for r in tables["final_exam_episodes"]:
    k = (r["task"], r["init_state"], r["attempt"])
    records = results[r["model"]]
    assert r["success"] in {"0", "1"} and k not in records
    records[k] = int(r["success"])

a, b = results["sft"], results["rl"]
assert len(a) == 192 and a.keys() == b.keys()
for practiced in (True, False):
    keys = [k for k in a if (k[0] in practice) == practiced]
    gained = sum(b[k] > a[k] for k in keys)
    lost = sum(b[k] < a[k] for k in keys)
    print("RL practice", practiced, "tasks", len({k[0] for k in keys}),
          "unique starts", len({k[:2] for k in keys}), "attempts", len(keys))
    print("SFT", sum(a[k] for k in keys), "RL", sum(b[k] for k in keys),
          "gained", gained, "lost", lost)

again = tables["refind_after_missed_grasp"]
assert {r["task"] for r in again} == practice
for model in ["sft", "sft_rl"]:
    print(model, "next-turn queries and eligible events",
          *(sum(int(r[model + suffix]) for r in again) for suffix in ("_refind", "_missed")))
