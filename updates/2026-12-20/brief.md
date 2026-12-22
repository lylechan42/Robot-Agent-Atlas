# Can a robot pick the right controller before it acts?

20 December 2026 · [Chinese edition](brief-zh.md) · [Evidence](evidence.tsv) · [Baseline ratings](paper-reviews.tsv)

In the RoboDojo comparison, five configurations each faced 22 tasks with 50 layouts per task. Direct control solved 553 of 1,100 cases. Counting a case as solved whenever any configuration succeeded gives 799 successes. That figure assumes the selector already knows every outcome.

## Hold out layouts before choosing

For each task, the [selector check](recheck.py) used 40 layouts to choose the configuration with the most full scores. It then looked up that configuration's recorded performance on the remaining ten. The procedure rotated through five folds with paired standard and randomized layouts kept together.

The selector scored **545/1,100**. It gained 78 cases over direct control and lost 86. Trying all 120 global tie-breaking orders produced 527 to 552 successes. The [fold results](task-selector.tsv), [configuration totals](robodojo-arm.tsv) and [per-task totals](robodojo-task.tsv) show the variation.

Missing scores counted as failures under the release convention. The comparison tests whether task names can guide a choice of configuration before an episode. Switching skills in response to live observations remains a separate question.

[All notes](../README.md)
