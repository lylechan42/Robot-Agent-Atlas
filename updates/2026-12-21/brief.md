# Where should a robot developer spend its training budget?

21 December 2026 · [Chinese edition](brief-zh.md) · [Evidence](evidence.tsv) · [Review history](rating-history.tsv)

[EdgeRunner](https://arxiv.org/html/2612.29497v1#S4.T2) explores a task from both ends. It looks for states the agent can reach from the start and states from which it can finish. The gap between them determines which skill to train with reinforcement learning. The complete program must then work across the handoff.

## The answer depends on the task

For the same base model, the authors report three seeds, 100 unseen configurations and a 48-hour training limit. Each cell pairs success rate with actual training time.

| Approach | BoxBlock | Obstruction |
| --- | ---: | ---: |
| Agent chooses tools directly | 0% in 48.0 h | 42.3% in 25.2 h |
| Human decomposition | 83.0% in 18.2 h | 80.0% in 15.7 h |
| EdgeRunner | 83.7% in 27.3 h | 98.3% in 15.4 h |

EdgeRunner gained 18.3 percentage points on Obstruction with similar training time. On BoxBlock it spent 9.1 additional hours for a 0.7-point gain. The higher reading priority reflects the method for choosing what to train. Whether it saves compute depends on the task.

This batch reassessed 78 earlier papers. SEEK moved from C to B. The other 77 kept their grades. See the [selection record](impact.tsv) and [bilingual reasons](reassessments.tsv).

[All notes](../README.md)
