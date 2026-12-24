# Can the student see why the robot moved?

A successful demonstration can teach conflicting corrections when the target is hidden. FOCUS ranks demonstrations by how much the student's own observations explain the action. In six tasks, the choice of extra evidence mattered most when plugging in an Ethernet cable.

25 December 2026 · [FOCUS, Fig. 4](https://arxiv.org/html/2612.29411v2#S5.F4) · [Task scores](https://focus-observability.github.io/#experiments) · [中文](focus-zh.md) · [Recount](audit/README.md)

## What changes when the scorer sees more?

One model predicts actions from the current wrist and exterior views and robot state. A second sees one more image, either a synchronized exterior view or a frame from 40 steps earlier. A large shift in the predicted distribution suggests the student is missing a cue. FOCUS averages the negative KL divergence over valid steps and keeps the highest-scoring demonstrations. The extra image is used only for selection. The deployed π₀.₅ policy gets its usual inputs.

## What the average hides

We [recalculated](audit/results.txt) closed-loop success from the authors’ task plots. Each task has equal weight. The last three columns use 60% of the demonstrations and the same number of training updates as the full set within each task.

| Task | All data | Random | Extra view | Earlier frame |
| --- | --- | --- | --- | --- |
| Pen in cup | 35% | 20% | 85% | 80% |
| Tool in holder | 60% | 50% | 90% | 80% |
| Ethernet cable | 15% | 5% | 15% | 55% |
| Hang cup | 60% | 55% | 65% | 65% |
| Insert fork (sim) | 49% | 62% | 82% | 78% |
| Thread needle (sim) | 50% | 26% | 35% | 54% |
| Mean | 44.83% | 36.33% | 62.00% | 68.67% |

DemInf, which ranks demonstrations by estimated state–action mutual information, averaged 43.33% at the same retention rate. The two FOCUS variants averaged 65.33%, a gain of **20.5 percentage points** over full-data training.

The earlier frame’s entire advantage over the extra view came from the cable task. Excluding it, both variants averaged 71.4%. The authors suggest that a past image helps distinguish an initial approach from a correction. In needle threading, extra-view selection lost 15 points against full-data training.

The [experiment](https://arxiv.org/html/2612.29411v2#S5.SS1) trained one policy per condition. Each physical task had 20 trials per condition and each simulated task had 100. Neither scorer can reliably detect a cue missing from both inputs.

## A test for synthetic demonstrations

[CodeMotion](https://arxiv.org/abs/2612.32134) makes the transition between phases visible during generation. FOCUS can flag existing demonstrations for review. [Agentic Data Curation](https://arxiv.org/abs/2612.06252) uses student failures to revise the generator.

A useful next experiment would compare discarding flagged demonstrations with regenerating them from the same difficult layouts. Hold the student's sensors, layout mix and update budget fixed. Measure success separately on held-out occluded layouts. FOCUS used successful human demonstrations and left this comparison open.
