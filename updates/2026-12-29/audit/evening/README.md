# What did the simulator buy?

The second search on 29 December 2026 covers 10:56–23:15 UTC+8. It adds **25 studies** and updates evidence for **17 existing ones**. The [study table](review.tsv) records the primary source, digest, locator, comparison, experimental limits and next test. [Earlier evidence](../README.md) remains available as originally collected. The [daily graph](../../mapping.tsv) merges both passes.

The most useful distinction in this batch is between robot time, training time and the number of comparable trials. A system can save one without saving the others.

## Three readings

1. [RUA-RSI, Appendix G](https://arxiv.org/html/2612.43061v1#A7.T6) and the [paired comparison with ORA](../../rehearsal.md) · [中文](../../rehearsal-zh.md). Rehearsal gained 63 layouts and lost 27, with 84 shared successes. Both agents had 40 live minutes. Only RUA-RSI had up to 60 extra minutes to rehearse. The 2.1-minute saving applies to the live stage. The next experiment would match total time and measure robot occupancy separately.
2. [RUA-R1 v2](https://arxiv.org/html/2612.41437v2#S5.T4). With 65 updates for one, two and five simulators, PRO success across three shared suites was 85.1%, 86.6% and 84.9% over 590 trials. [Table 13](https://arxiv.org/html/2612.41437v2#A7.T13) covers all four suites and gives 74.4%, 75.8% and 73.2% over 780. Both panels peak at two. The earlier breakdown used different values. Five simulators at 130 steps reached 78.8% on the full panel. Filtering, task mix and training duration all matter.
3. [TwinTrial v2](https://arxiv.org/html/2612.26425v2#S4.T3). Recounting five sets of 419 verdicts gives 47.5–52.3% agreement with the 30-second hardware labels. The best agreement came from Ego-100k, which rejected 175 of 247 hardware successes and accepted 25 failures. Switching to success at any time would change the reference count from 247 to 278. A simulator used to select repairs needs separate counts of false rejections and false acceptances.

## What changed elsewhere

| Question | Comparison and limit |
| --- | --- |
| Do more training runs help? | [GoodRUA](https://arxiv.org/html/2612.44628v1#S4.T3) took 6.28 hours versus 31.36 to reach 92%. At 200 steps the ratio is 2.41×. Layout queues, augmentation and teaching changed together. |
| Does the advantage hold on new starts? | [MidRobo](https://arxiv.org/html/2612.43021v1#S5.T9) gained 318 successes on 2,000 starts at the printed rates. Eleven of these net gains were outside the RL range. A separate test of unseen perturbations gained 14.09 points. |
| Can a smaller agent handle a familiar task? | [PocketRUA](https://huggingface.co/datasets/Derekshiii/pocketrua-2b-libero-eval-results/blob/cbdc2dcfadeccc6988f8c77131742e6372b87397/results.jsonl) at 2B gained 53 and lost 44 against 0.8B on the 400 starts excluded from RL. The recipes also differ. Matching IDs cannot isolate model size. |
| What does the cost of a solver include? | [LitchiCore v2](https://arxiv.org/pdf/2612.40699v2#page=10) reports 23.1% savings through acceptance across 18 pairs on six tasks. Excluding straw insertion gives 14.0% from rounded task means. The prior seven-task experiment used different acceptance conditions. |
| Does a simulation ranking predict hardware? | [ABot-Sim 0](https://arxiv.org/html/2612.45318v1#S5.T12) improved agreement from four to six of six policy pairs by using hulls. The pairs reuse four policies on a single task. |
| Did the policy help the planner? | [Versal](https://arxiv.org/html/2612.44211v1#S3.SS4.SSS0.Px2.p1.1) now reports 55/126 successes with the policy versus 45/126 without. The [original report](https://latentversetech.com/assets/docs/versal_technical_report.pdf#page=13) recorded 51/126 with the policy. No matched explanation for the change was located. |
| Can advice arrive in time? | [S²Ctrl](https://arxiv.org/html/2612.45130v1#A2.T2) now separates precomputed anchors from live inference. Over 240 matched starts a live 27B model solved 120 and live 9B solved 127. Releasing 27B anchors at step 15 solved 133. Timing and model choice interact. |

## Coverage and priority

The [source log](coverage.md) covers five arXiv searches, ten identifier batches, 22 GitHub searches, 20 Hub searches and two X queries. The [screening notes](leads.tsv) record selected leads. Searches were bounded and some listings exceeded page limits. Public social posts led to source checks and were not scored as experiments.

The 25 additions comprise 20 arXiv papers and five project or evaluation reports. Four additions carry the current date. The other 21 have earlier publication dates, including work newly visible in the feeds. Of [15 version changes](versions.tsv), eight warranted a revised card. Seven separately published papers map to existing project IDs. The other two changes concern DRUA and the renamed RunUp-4B. Three nodes already reviewed this morning have an additional source in the [decision history](../../../../data/decisions.tsv). Their morning evidence remains in the audit. The [233 newly recorded citations](citations.tsv) are separate from editorial comparisons.

[Review of 109 affected studies](peers.tsv) retained the grades of 13 S, 26 A, 68 B and two C studies. This overlaps the morning review for 29 studies, giving [136 distinct reassessments today](../../reassessments.tsv). [Five direct priority comparisons](../../competition.tsv) kept RUA-RSI, TwinTrial and Litchi at S, and RUA-R1 and S²Ctrl at A. TwinTrial moves from L2 to L3 for checking individual trial verdicts. All 25 first admissions are B, including seven at L3. No priority places changed hands or exceeded the limit. Totals are **19 S, 61 A, 670 B, 162 C**.

Three close alternatives explain the decision. [ORA](https://arxiv.org/html/2612.45193v1#S6.SS2.p1.1) reverses a comparison when the step allowance changes, but [RUIBench](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1) isolates interface changes over more controlled missions. [SimFoundry](https://arxiv.org/html/2612.44077v1#S4.T2) measures feedback within a generation budget while [RoboCodeVerse](https://arxiv.org/html/2612.10470v3#S4.T1) also tests injected faults and downstream learning. [E5prit](https://arxiv.org/html/2612.43366v1#S4.T3) exposes deployment savings and lost tasks but [X-Harness](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1) separates model and decision frequency over more settings.

## Check the arithmetic

Use Python 3 with the public inputs named below. Download the files separately and verify the digests before running. Only the development script includes its small table of numerical observations. No third-party model, training job or hardware trial was run for this review.

| Evidence | Inputs | Script | Results |
| --- | --- | --- | --- |
| PocketRUA paired IDs and published arithmetic | [File manifest](scheduled-inputs.tsv) | [scheduled.py](scheduled.py) with input directory | [Output](scheduled.txt) |
| ActBridge, Instant-RUA, RoboDive v4 | [File manifest](runtime-inputs.tsv) | [runtime.py](runtime.py) with input directory | [Output](runtime.txt) |
| Development and reuse | [Numeric cells](development-inputs.tsv) from the sources in the [review table](review.tsv) | [development.py](development.py) with the cells in this folder | [Output](development.txt) |
| TwinTrial, synthetic demonstrations, LitchiCore and ABot-Sim 0 | [File manifest](simulation-inputs.tsv) | [simulation.py](simulation.py) with input directory | [Output](simulation.txt) |

The [community analysis](../../../../scripts/clustering/README.md) selected eight groups at the highest modularity. Nineteen of 32 runs produced nine, so the distinction is sensitive to the input collection and seed. Review grades are independent of the layout.
