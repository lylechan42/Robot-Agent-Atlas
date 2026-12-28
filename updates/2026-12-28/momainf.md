# Can a low score tell a robot what to practise?

MoMaInf connects evaluation to curriculum design. A low score can tell the developer where to investigate. Choosing a new training task takes another experiment.

[Paper and capability profiles](https://arxiv.org/html/2612.35350v1#A4.T2) · [Companion report, pp. 17–19](https://raw.githubusercontent.com/ACondaway/momainf-homepage/6b4c2a09dabbbae8f4f0be332a9ce9d4f9d862b3/technical-report.pdf#page=17) · [Recount and comparisons](audit/momainf/README.md)

## One task can change the diagnosis

The authors evaluated 11 baseline policies on ten Kitchen10 tasks with 100 held-out starts per task. They assigned each task to two to four capabilities before testing. Each capability score averages the success rates of its assigned tasks with equal weight. One successful episode can therefore contribute to several scores.

Whole-body coordination uses tasks 04, 06, 09 and 10. Active perception uses those same four tasks plus 07, putting a bowl in the microwave. Drop task 07 and these two scores become identical for every policy. A low score on both provides little evidence about which skill needs practice.

We recomputed all 55 capability scores and 11 overall scores from [Figure D4](https://arxiv.org/html/2612.35350v1#A4.F4) and [Table D2](https://arxiv.org/html/2612.35350v1#A4.T2). All agree with Table D3 to its printed precision. Then we removed one task at a time and recomputed every mean. **Seven of the 11 policies changed their lowest-scoring capability for at least one omission.** We required a different unique minimum. This is our sensitivity check. The authors do not implement a rule that always picks the lowest score.

For LingBot-VLA2, long-horizon planning scored lowest at 21.3%. Remove just the cabinet task and whole-body coordination becomes lowest at 14.0%, against 15.2% for planning. The policy did not change.

## What the training run establishes

A separate experiment trained Qwen3.8-27B on one task, placing a bowl on a rack. The authors used 256 training starts and eight attempts per group. Before filtering, mean training success rose from 11.8% over updates 1–10 to 20.0% over updates 16–20. [Figure D6](https://arxiv.org/pdf/2612.35350v1#page=40) reports greedy evaluation on the same 16 validation starts throughout.

| GRPO updates | Successful episodes | Mean fraction of stages reached |
| --- | --- | --- |
| 0 | 4/16 | 27.1% |
| 10 | 3/16 | 18.8% |
| 20 | 4/16 | 35.4% |

Stage credit persists after a milestone is reached. Success requires the final state to hold. Progress rose by 8.3 percentage points with no net gain in completed trials. Sixteen starts cannot establish equivalence. We also cannot tell from these totals whether the same four starts succeeded both times.

## What to test next

The [companion report](https://raw.githubusercontent.com/ACondaway/momainf-homepage/6b4c2a09dabbbae8f4f0be332a9ce9d4f9d862b3/technical-report.pdf#page=18) suggests varying a single demand within a task. For active perception, keep the goal and change whether the initial camera view reveals the cue. Trace when the cue reached the camera, whether that frame reached the model and what happened next. If restoring a dropped frame closes the gap, fix frame selection before generating more scenes.

The proposed [outer loop](https://arxiv.org/html/2612.35350v1#S4.SS3) changes the rule for choosing practice. A fair control still picks new tasks each round, using a fixed rule. Start both systems from the same policy, include rule trials in the total budget, and keep final rooms out of diagnosis and selection. Measure transfer and regressions after several independent runs.

**Reading priority stays B.** For evidence that revised scene generation helps on new requests, start with [VibeArena](https://arxiv.org/html/2612.32424v1#S4.T6). Its controller stayed fixed. MoMaInf lays out the next question of whether changing the practice rule improves what a student learns. The reports leave that experiment open.
