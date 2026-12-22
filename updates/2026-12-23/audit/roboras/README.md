# Reproduce the RoboRAS checks

[Research note](../../roboras.md) · [Chinese edition](../../roboras-zh.md) · [Paper v2](https://arxiv.org/html/2612.12589v2) · [Pinned upstream revision](https://github.com/Roboparty/RoboRAS/tree/af4e386d1d536855fa72247562b06811b9031a9d). Consult the upstream [RoboRAS Non-Commercial Research License](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/LICENSE) for that code. This folder contains independent checks, sources and aggregate results.

Run from the repository root in a separate environment. Set `src` to a verified copy of the pinned revision. The reference environment used Python 3.10, NumPy 1.26.4, SciPy 1.15.3, OpenCV 4.11, lxml and Bash. The scripts verify numerical modules by SHA-256 before loading them. The checks cover numerical routines without device access, robot control, GPU simulation or policy training.

```sh
a=updates/2026-12-23/audit/roboras
w=$(mktemp -d)
curl -fsSL https://arxiv.org/html/2612.12589v2 -o "$w/paper.html"
python3 -IB "$a/entry-check.py" "$src" | diff -u "$a/entry-results.txt" -
python3 -IB "$a/covariance-audit.py" "$w/paper.html" "$src/core/manifold_core.py" | diff -u "$a/covariance-results.txt" -
python3 -IB "$a/saep-check.py" "$src" | diff -u "$a/saep-results.txt" -
python3 -IB "$a/dr-peer-tables.py" | diff -u "$a/dr-peer-tables.txt" -
python3 -IB "$a/frankatwin-check.py" | diff -u "$a/frankatwin-check.txt" -
```

- The [manifest](code-inputs.tsv) lists 32 pinned files. The [entry check](entry-check.py) executes fixed Bash variable assignments and reads. The collection launcher stays inactive. Bash environments may differ.
- The [covariance audit](covariance-audit.py) recalculates Tables 2 and 3, then checks correlated within-pose errors and held-out scaling with the upstream numerical core. Coverage counts inferred from rounded percentages are estimates.
- The [projection and sampling check](saep-check.py) starts with an independent weighted least-squares problem. It checks the saved mean shifts and camera covariance, 20,000 G5 samples per arm, runtime writes for five configurations and time rounding under synthetic dynamic covariance. The saved geometry covariance is the reference. Unreleased observations and intermediate values remain unavailable.
- The [related-paper check](dr-peer-tables.py) accepts a folder of pinned arXiv HTML files. The [FrankaTwin check](frankatwin-check.py) accepts the original sysid.md. Both checks examine tables without rerunning policies.
- [New sources](../../evidence.tsv) and [reassessed sources](prior-evidence.tsv) list digests. Investigate changed files before relying on their results. The audit also records the [literature search](dr-peer-scope.tsv), [paper screening](dr-peer-screen.tsv), [project search](ras-project-search.tsv) and [project screening](ras-project-screen.tsv).
