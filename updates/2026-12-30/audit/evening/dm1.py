"""Recount the DM1-Flash RoboLab release. Input is output/episode_results.jsonl."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

data = Path(sys.argv[1]).read_bytes()
assert sha256(data).hexdigest() == "2f30044d86bd570502275b1f951363c25660ea8f87675bbe0aa51a8135744202"
rows = [json.loads(line) for line in data.splitlines()]
assert all(r["policy"] == "dm1-flash" and isinstance(r["success"], bool) for r in rows)
tasks = {r["task_name"] for r in rows}
assert len(tasks) == 120
assert len(rows) == len(set((r["task_name"], r["env_id"]) for r in rows)) == 1200
assert all({r["env_id"] for r in rows if r["task_name"] == t} == set(range(10)) for t in tasks)
for difficulty in [None, "simple", "moderate", "complex"]:
    subset = [r for r in rows if not difficulty or difficulty in r["attributes"]]
    print(difficulty or "all", len(subset), sum(r["success"] for r in subset),
          round(sum(r["score"] for r in subset) / len(subset), 6))
flags = Counter((r["success"], r["score"] == 1) for r in rows)
print("success, full score, count")
for key in sorted(flags):
    print(*key, flags[key])
print("zero score with success", sum(r["success"] and not r["score"] for r in rows))
for status in [False, True]:
    print("mismatches by task, success", status)
    print(sorted(Counter(r["task_name"] for r in rows
                         if r["success"] == status and status != (r["score"] == 1)).items()))
