"""Read the authors' three pinned ArmnetBench inputs. Pass their directory as argv[1]."""
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean
import sys
import tarfile

root = Path(sys.argv[1])
labels = {}
for line in (root / "labels.jsonl").read_text().splitlines():
    row = json.loads(line)
    assert row["episode_id"] not in labels
    labels[row["episode_id"]] = row

scores = defaultdict(dict)
with tarfile.open(root / "scores-armnet.tar.xz", "r:xz") as tar:
    for member in tar:
        if member.name.endswith("/scores.jsonl"):
            judge = member.name.split("/")[4]
            for line in tar.extractfile(member):
                row = json.loads(line)
                if row["arm"] != "video":
                    continue
                assert row["view"] == "top"
                eid = row["episode_id"]
                assert eid not in scores[judge]
                scores[judge][eid] = row["score"]

assert len(scores) == 8
scores["shorter"] = {k: -v for k, v in json.loads((root / "durations.json").read_text()).items()}
assert len(labels) == 2518
policies = sorted({v["policy"] for v in labels.values()})
assert len(policies) == 7
groups = {p: [k for k,v in labels.items() if v["policy"] == p] for p in policies}
successes = {p: sum(labels[k]["strict"] for k in ids) for p,ids in groups.items()}
rates = {p: successes[p]/len(ids) for p,ids in groups.items()}
for p in policies:
    print(p, successes[p], "/", len(groups[p]), f'{rates[p]*100:.1f}%')
for judge, values in sorted(scores.items()):
    assert labels.keys() == values.keys()
    valid = {k:v for k,v in values.items() if v is not None}
    means = {p:mean(valid[k] for k in ids if k in valid) for p,ids in groups.items()}
    pick = max(means, key=means.get)
    success = [value for k,value in valid.items() if labels[k]["strict"]]
    failure = [value for k,value in valid.items() if not labels[k]["strict"]]
    auc = sum((v>w)+0.5*(v==w) for v in success for w in failure)/(len(failure)*len(success))
    print(judge, len(valid), pick, 'regret', round(100*(max(rates.values())-rates[pick]),1), 'pp AUROC', round(auc,3))
