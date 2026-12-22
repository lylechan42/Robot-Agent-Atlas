# Reproduce the industrial order checks

[DeployBench research note](../brief.md) · [Chinese edition](../brief-zh.md) · 23 December 2026, 00:38:42 UTC+8. Run the commands from the repository root. The inputs are the authors’ published final counts and tables. This folder excludes sessions, models, full papers, videos and demonstration trajectories.

## DeployBench

The [source manifest](deploybench-sources.tsv) pins the digests of two project pages and a code revision. The core count check uses the Python 3.11+ standard library. The separate monitor check uses NumPy and loads the upstream scoring module after verifying its file digest. Run it in an isolated environment.

```sh
a=updates/2026-12-23/audit
w=$(mktemp -d)
python3 "$a/deploybench-orders.py" | diff -u "$a/deploybench-results.txt" -
curl -fsSL https://robotdeploybench.org/index.html -o "$w/index.html"
python3 "$a/deploybench-orders.py" --page "$w/index.html" | diff -u "$a/deploybench-results.txt" -
curl -fsSL https://raw.githubusercontent.com/robotdeploybench/deploybench/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/evaluation/protocol.py -o "$w/protocol.py"
python3 -IB "$a/deploybench-monitor.py" "$w/protocol.py" | diff -u "$a/deploybench-monitor.txt" -
```

The [55 system and task pairs](deploybench-cells.tsv) each record the final part count, elapsed control steps at 20 Hz and termination reason for seeds 0, 1 and 3, in order. They come from Meza and Perez's [YAM-5 results](https://robotdeploybench.org/#replay). The page check compares the embedded trials table independently of page layout. Combine `--page` with `--write-cells` and an unused path to export the compact table.

- In the [results](deploybench-results.txt), CR measures completion. The NT proxy uses offline expert steps from the deadline calculation in place of the batch's official expert reference. Agreement at the displayed precision leaves the identity of the two references unresolved.
- The [monitor test](deploybench-monitor.py) uses synthetic packing events to check lost and recovered progress, inactivity, machine waiting, order success and timing. It also checks 165 published final results without reconstructing actions. Zero stands in for unknown waiting time only when calling a throughput formula independent of that time.

## Expert Dataset v1

The [72 pinned inputs](expert-inputs.tsv) cover six configurations. There are [four additional comparison files](expert-scope.tsv). Both scripts can fetch selected files or use `--local` with a cache organized by the manifest's `file` column. The recorded environment used Python 3.10, PyArrow 24, NumPy and PyAV 15. The full video collection is unnecessary.

```sh
python3 "$a/expert-audit.py" | diff -u "$a/expert-results.txt" -
python3 "$a/expert-packing.py" | diff -u "$a/expert-packing.txt" -
```

The [main check](expert-results.txt) covers metadata for every episode, action and state for three episodes per configuration, and three camera streams for each configuration's first episode. The [packing sample](expert-packing.txt) counts gripper command transitions only. Frame counts, timestamps and quaternions cannot establish task success or physical causality between each frame and action.

## Three comparisons

RoboBuilder requires lxml. The RoboDeploy-0 and RoboBuilder scripts accept local HTML as their first argument. See the [evidence manifest](../evidence.tsv) for versions. The Novares check uses counts from the public report.

```sh
python3 "$a/robodeploy-audit.py" | diff -u "$a/robodeploy-results.txt" -
python3 "$a/novares-check.py" | diff -u "$a/novares-results.txt" -
python3 "$a/robobuilder-table.py" | diff -u "$a/robobuilder-table.txt" -
```

The [rank analysis](robodeploy-results.txt) retains ties and checks sensitivity to removing the two all-zero rows. The [interval estimates](novares-results.txt) assume independent trials with a constant yield within each round. The [tolerance audit](robobuilder-table.txt) sums 15 rows and compares the totals with the authors’ aggregate row. The [G1 Factory metadata](g1-collection.tsv) distinguishes single-task demonstrations from continuous production evaluation.
