# FOCUS evidence check

On 25 December 2026, 00:49–00:54 UTC+8, we checked [arXiv v2](https://arxiv.org/html/2612.29411v2#S5.F4) and the [authors’ project plots](https://focus-observability.github.io/#experiments). This was a targeted backfill. The [18 December note](../../2026-12-18/evening/brief-zh.md) discussed v1. The [24 December screen](../../2026-12-24/audit/screen.tsv) had no graded entry. The paper first appeared on 17 December and was revised on 22 December. The data entry uses the date of the checked project revision, 18 December.

The [second review on 25 December](sdg/README.md) extends this snapshot with studies of demonstration quality and learnability. Counts below refer to the initial FOCUS review.

The [full collection review](scope/README.md) then revisited all 705 priorities and checked all 266 supporting resources. The [change log](scope/changes.tsv) supersedes the intake priorities for the affected studies.

The [independent study review](independent/README.md) followed the full collection review and added 34 studies. The initial evidence and priorities below refer to the FOCUS intake.

The [25 December search](fresh/README.md) adds 20 independent studies and four supporting records. It updates two paper versions and rechecks 37 earlier studies.

The subsequent targeted reviews cover [Cardea](cardea/README.md) and [automated simulation checks](validation/README.md), including Nanolize and the separate Nano Code2Video implementation.

The [policy evaluation audit](callable/README.md) covers Versal, VersalScope, 24 related studies and the tests for instruction changes, handoffs and interruptions.

## What changed

The Atlas adds one A/L3 paper and its ungraded table of task scores. [Five prior ratings](https://github.com/lylechan42/Robot-Agent-Atlas/blob/a029ca615976f263c064a923d869576ae1f4f82b/updates/2026-12-25/reassessments.tsv) were unchanged at intake. The 34 S, 152 A and 249 B entries exceed the suggested reading budgets. FOCUS merits a separate A because it measures the effect of selecting demonstrations for a particular student's inputs with an equal-size random control and downstream policy tests. There is no test of autonomous edits to a demonstration generator.

Read [FOCUS](https://arxiv.org/html/2612.29411v2#S4) for selection, [CodeMotion](https://arxiv.org/abs/2612.32134) for making transitions visible during generation, and [Agentic Data Curation](https://arxiv.org/abs/2612.06252) for generator edits driven by student failures. The [impact table](../impact.tsv) also covers physical repair, layout coverage and abrupt commands. These are editorial comparisons. None of the 41 bibliography entries matched a catalogued paper by arXiv ID or normalized title.

## Recalculate the published means

The [pinned page](https://github.com/focus-observability/focus-observability.github.io/blob/0e5d44389553a4fc2d29359bbcfea8f543b0f467/index.html#L1009-L1059) matched the public project page byte for byte. The [intake table](intake.tsv) records separate SHA-256 values for the v2 article and the chart source. The [script](recount.py) reads the values in each bar for all three retention settings. Run these commands from this directory.

```sh
work=$(mktemp -d)
curl -fsSL https://raw.githubusercontent.com/focus-observability/focus-observability.github.io/0e5d44389553a4fc2d29359bbcfea8f543b0f467/index.html -o "$work/project.html"
python3 recount.py "$work/project.html" > "$work/recount.txt"
diff -u results.txt "$work/recount.txt"
```

At 60% retention, all-data success averaged 44.83%. The average of the two FOCUS variants was 65.33%. The resulting 20.5 percentage point gain weights each task equally. The [full output](results.txt) includes the 40% and 80% comparisons. Excluding the cable task, the five scores for each variant separately sum to 357 percentage points, giving 71.4% for both. This last calculation is descriptive.

L3 covers published task-level values. We did not inspect trial logs, rerun training or reproduce the robot experiments. The authors trained one policy per condition. Their three seeds concern offline ranking, which includes demonstrations used in fitting the scorers. Each physical task has 20 test runs per condition and each simulation task has 100. See [Appendix A.1](https://arxiv.org/html/2612.29411v2#A1.SS1). The project page lists the training code as forthcoming.

The next question is whether filtering removes useful coverage of difficult layouts. Compare removal with regeneration on matched layouts using identical student sensors, training budgets and held-out tests. The existing simulator can supply synchronized views. The additional measurement is whether keeping a particular demonstration improves the student's performance under its own observation constraints.
