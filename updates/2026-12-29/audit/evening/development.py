"""Recount the night development review using only numeric extracts from public records."""
import csv
from collections import Counter
from pathlib import Path
from statistics import mean

with Path(__file__).with_name("development-inputs.tsv").open(encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))


def pairs(study, panel=None):
    for row in rows:
        if row["id"] == study and (panel is None or panel == row["panel"]):
            yield float(row["a"]), float(row["b"])


# Table A1, task-level success percentages, online then frozen.
tasks = list(pairs("2612.43366"))
assert len(tasks) == 34
print("E5prit task SR rose, tied, fell", sum(y>x for x,y in tasks),
      sum(y==x for x,y in tasks), sum(y<x for x,y in tasks))
for i in [0, 1]:
    domains = ["Generalization", "Long-horizon", "Precision", "Memory"]
    macro = mean(mean(p[i] for p in pairs("2612.43366", domain)) for domain in domains)
    print("E5prit four-domain mean from rounded SR rows", round(macro, 4))

# Table 6, base then complete harness. Ten trials per task.
hand = list(pairs("2612.42300"))
assert len(hand) == 8
print("DexHarness HandsOn successes per 80", *(int(sum(col)/10) for col in zip(*hand)))

# Report lines 42–55 and selectors.json. Columns give memory length and strict solves.
first, second = [list(pairs("franka-rsi-v12", g)) for g in ["U1", "U2"]]
assert len(first) == len(second) == 5
print("Franka v12 strict successes across five chains", sum(a for _,a in first), sum(b for _,b in second))
print("Additional solves from first promotions", sum(b-a for (n,a),(m,b) in zip(first,second) if n==0 and m>0))
print("Additional solves from second promotions", sum(b-a for (n,a),(m,b) in zip(first,second) if m>n>0))

# DRUA round2. RoboCasa task success rates by version, then RoboDojo scores by generation.
for panel in ("atomic_unseen", "composite_unseen"):
    print("DRUA RoboCasa", panel, "gen 8 vs 9", *map(mean,zip(*pairs("drua",panel))))
for panel in ("practice", "unseen"):
    for g in (1,2):
        scores = [b for a,b in pairs("drua",panel) if a == g]
        print("DRUA RoboDojo", panel, "gen",g,"tasks",len(scores),"zeros",scores.count(0),
              "mean rounded scores", round(mean(scores),2))

# RunUp latency.json. Columns are decision_ms and same_output_ids.
samples = [row for row in rows if row["id"] == "rehearse-4b"]
assert Counter(Counter(r["panel"] for r in samples).values()) == {4:80}
times = sorted(float(r["a"]) for r in samples)
print("RunUp mean and nearest-rank p95 ms", round(mean(times),3), times[303])
print("RunUp differing output tokens in decisions",sum(r["b"]=="0" for r in samples))
