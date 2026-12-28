# Project MoMaInf · Reading priority review

**B / L2 retained, 28 December 2026.** The [paper](https://arxiv.org/html/2612.35350v1#S4) and [companion PDF](https://raw.githubusercontent.com/ACondaway/momainf-homepage/6b4c2a09dabbbae8f4f0be332a9ce9d4f9d862b3/technical-report.pdf#page=17) are useful for designing a simulator that can learn which tasks to offer. They show a working single-task policy update and a separate capability assessment. We found no budget-matched test that changing the curriculum rule improves transfer to new rooms. This review changes the main comparison from platform throughput to learning from generated practice.

The [English note](../../momainf.md) and [Chinese note](../../momainf-zh.md) separate the policy experiment, score sensitivity and proposed rule comparison. The first question is which result a reader can act on today.

## Comparisons

| Priority | Study | What the measured result can support |
| --- | --- | --- |
| A | [VibeArena](https://arxiv.org/html/2612.32424v1#S4.T6) | The closest test of changing how worlds are built. After five independent development runs, the fixed controller achieved 53% on a held-out cabinet interaction compared with 40% initially. This evaluates the generated worlds. It does not demonstrate improved student learning. |
| A | [USDCraft v2](https://arxiv.org/html/2612.03411v1#S4.T5) | Action response rose from 64.4% to 76.4% on 60 held-out objects under a common final verifier. Re-evaluating the initial compiler helps separate asset gains from changes to the checker. |
| S | [PRIME](https://arxiv.org/html/2612.33800v1#S4.SS3) | Under fixed update and retained trajectory counts, increasing the number of program environments from 32 to 512 raised zero-shot LIBERO success from 30.7% to 56.5%. Total attempted interactions can differ. |
| S | [Agentic Data Curation](https://arxiv.org/html/2612.06252v2#S4.SS2) | Student failures drove changes to teacher code, data and training. Mean success on 11 single tasks rose from 31.3% to 98.0%. These simultaneous changes leave their individual effects open. |
| B | [RATs](https://arxiv.org/html/2606.19419v1#S4.T4) | With a fixed executor, active, random and absent practice yielded 32.3%, 24.7% and 23.2%. Choosing tasks under a fixed rule is a credible control for testing rule revision. |

The [dated reassessments](../../reassessments.tsv) include the parent and 11 comparisons under the trigger `momainf-preview`. All priorities and evidence levels are unchanged. The new supporting entry attaches the official website and the report in its repository to the original paper. The earlier [shortlist](../../shortlist.md) remains intact. The review used the project and comparator sources, with no additional model training.

## Which evidence belongs to which experiment?

- [Figure D4](https://arxiv.org/html/2612.35350v1#A4.F4), [Table D2](https://arxiv.org/html/2612.35350v1#A4.T2) and [Table D3](https://arxiv.org/html/2612.35350v1#A4.T3) supply the ten task results, the binary assignment of tasks to capabilities and the final means. The comparison of 11 policies used 100 starts per task. Tasks 05, 07 and 10 used Relaxed v1 scoring. Each task counts once in the overall score and once in each applicable capability.
- [Figure D5 and D6](https://arxiv.org/pdf/2612.35350v1#page=40) and the [companion report, Figure C5](https://raw.githubusercontent.com/ACondaway/momainf-homepage/6b4c2a09dabbbae8f4f0be332a9ce9d4f9d862b3/technical-report.pdf#page=36) describe Qwen3.8-27B. The ten-task warm-up under Relaxed v1 gave 9% mean success and 31.2% mean stage completion. Use update zero of the **same 16 starts** as the single-task baseline. Using D5's 40% on the bowl task instead of D6's 25% would change the baseline. C5 and D6 describe the same experiment.
- [Section 4.3](https://arxiv.org/html/2612.35350v1#S4.SS3) proposes rule selection. The separate [repository PDF, sections 4.1–4.4](https://raw.githubusercontent.com/ACondaway/momainf-homepage/6b4c2a09dabbbae8f4f0be332a9ce9d4f9d862b3/technical-report.pdf#page=17) specifies a paired change of one task demand, comparison costs, a fixed rule that can still choose new tasks, and separate rooms for final transfer. Section numbers differ. We have no basis to call one document a later arXiv revision.
- [Section 3.2](https://arxiv.org/html/2612.35350v1#S3.SS2) remains relevant to capacity planning. On one RTX 4090 D, 64 worlds reached 10.16 times single-world throughput at 3.14 times peak memory with fixed responses. That run excludes model inference. The synchronous benchmark pauses each world at decisions.

## Reproduce the sensitivity check

Run `python3 profiles.py paper.pdf` with Python 3.10 or later and Poppler's `pdftotext` available. Supply [arXiv v1](https://arxiv.org/pdf/2612.35350v1) locally. The [script](profiles.py) checks the input digest, extracts PDF pages 39–42 and compares 55 capability means and 11 overall means with Table D3 to within 0.05 percentage points. Some Poppler versions emit PDF syntax warnings while extracting these pages. The script requires all 10 rows, 5 rubrics and 11 policies and checks the printed aggregates. See the [recorded output](profiles.txt).

For each policy, omit one task from every rubric that contains it, recompute means as exact fractions and count a switch only when the minimum is unique before and after and its identity changes. Seven of 11 policies have at least one such omission. This measures sensitivity to the task set. It estimates neither sampling uncertainty nor the result of running the authors' proposed algorithm. It uses published aggregate cells, without episode-level data, so verification stays L2.

## Source and follow-up boundary

At the follow-up cutoff of 21:51 UTC+8 on 28 December, the [preview site](https://acondaway.github.io/momainf-homepage/) was public. We verified the [site source](https://github.com/ACondaway/momainf-homepage/blob/6b4c2a09dabbbae8f4f0be332a9ce9d4f9d862b3/README.md) and the separate PDF from the same commit against the public Git tree. The site's paper link points to arXiv. We also checked the repository PDF because it contains additional design details. We found no runnable platform or new outer-loop evaluation in the public project repositories or matching Hugging Face results at that cutoff. This is a limited availability check. See the [input hashes](sources.tsv).

Reconsider A if independent runs under matched simulation budgets show that revising the practice rule improves transfer over both a fixed adaptive rule and random expansion. Include the trials used to choose rules, disclose regressions outside the target capabilities and reserve final rooms until all decisions are frozen.
