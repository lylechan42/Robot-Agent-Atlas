"""Verify the public OraSim starting lists and published rounded per-task rates."""
from pathlib import Path
import json
import sys
from statistics import mean

root = Path(sys.argv[1])
full = json.loads((root / "ora_seeds_100.json").read_text())
prefix = json.loads((root / "ora_seeds_official.json").read_text())
rows = {}
for line in (root / "OraSim_benchmarks_robotwin_README.md").read_text().splitlines():
    v = [s.strip() for s in line.strip("|").split("|")]
    if len(v) == 6 and v[1].replace(".", "").isdigit():
        for k in (0, 3):
            assert v[k] not in rows
            rows[v[k]] = float(v[k+1]), float(v[k+2])
assert len(rows) == 50 and set(full) == set(prefix) == {"demo_clean", "demo_randomized"}
for i, cfg in enumerate(("demo_clean", "demo_randomized")):
    assert full[cfg].keys() == prefix[cfg].keys() == rows.keys()
    same = 0
    for t, records in full[cfg].items():
        seeds = [r[0] for r in records]
        assert len(seeds) == len(set(seeds)) == 100
        assert len(prefix[cfg][t]) == 20
        same += records[:20] == prefix[cfg][t]
    print(cfg, "100 distinct seeds per task, matching 20-entry prefixes", same, "of",len(rows))
    print("Mean of rounded task rates (%)", round(mean(v[i] for v in rows.values()), 3))
print("Rounded-task grand mean (%)",round(mean(mean(v) for v in rows.values()),3))
print("Randomized higher/equal/lower task counts",
      sum(b>a for a,b in rows.values()),sum(b==a for a,b in rows.values()),sum(b<a for a,b in rows.values()))

# Enumerate integer trial counts compatible with the printed one-decimal task rates.
# Include both rounding directions for exact ties.
for col, lo, hi, total, headline in [(0, 18, 21, 1034, 54.8), (1, 31, 48, 2256, 54.4)]:
    feasible = {(0, 0)}
    for pair in rows.values():
        tenths = round(pair[col] * 10)
        options = [(n, k) for n in range(lo, hi+1) for k in range(n+1)
                   if abs(1000*k - n*tenths) * 2 <= n]
        feasible = {(a+n, b+k) for a,b in feasible for n,k in options if a+n <= total}
    counts = sorted(b for a,b in feasible if a==total)
    print(total, "possible pooled success count range", min(counts), max(counts),
          "compatible with printed headline if pooled",
          [k for k in counts if round(100*k/total, 1)==headline])
