# Research Graph update, 29 December 2026

This edition adds 21 studies and two resources. Seven reviews and two existing resources have new evidence. The [32 records](review.tsv) bring the collection to 887 studies, 284 resources and 2,527 citation links.

The search covers the interval after 28 December at 15:45 through 29 December at 10:56, UTC+8. The evening review of MoMaInf was specific to that project. The [search record](coverage.md) lists page limits, deduplication rules, version checks and blind spots. The returned arXiv pages stop on 25 December. No claim of complete coverage extends beyond those pages.

## How the selection changed

Six newly observed results came from timed Native-RUA records, VegaRUA, obstacle feedback for an 8B agent, Tencent Hypa, a leaderboard reanalysis and the Franka v9.1 guard experiment. The other 15 additions are earlier releases. These include twelve papers, ten of them first submitted on 24 or 25 December. We use the public study date, or the date of the comparison when a repository hosts several distinct experiments. The first public committee result dates ActBridge. The new Pi-RUA logging tests supplement the earlier evaluation. [Screening decisions](leads.tsv) distinguish the release of a checkpoint from a new comparison.

All 21 entered B, twelve at L2 and nine at L3. Twelve have arXiv sources and nine have project or evaluation reports. The two new supporting records are the Native-RUA archives and the Rehearse-4B training log. The two updated attachments are the RoboAgentLab worker extension and the corrected smoothness tables. No dataset is scored twice.

The [56 reassessments](peers.tsv) retained 8 S, 16 A, 28 B and 4 C decisions. Totals are **19 S, 61 A, 645 B and 162 C**. The 80 selections are unchanged. No budget exceptions or grade transitions were needed. [Trigger mapping](../impact.tsv) covers both sides of previous comparisons. [Citation locators](citations.tsv) cover 68 new citations. Resource links mark supporting material and editorial comparisons separately.

## Three results to inspect

1. [Native-RUA on RoboDojo](../clock.md) · [中文](../clock-zh.md). The two [submitted](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/results.jsonl) [panels](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-eval-results/blob/816638bb4afd85d5fbbda2127d93aae8a3a9e491/results.jsonl) overlap on all 250 timed IDs. We counted 53 losses and two gains. The conveyor tasks account for 33 losses. Five state pairs agree at initialization. The two services differ in precision, decoding, code and deadline. [RUABench](https://arxiv.org/html/2612.25287v2#S5.T2) stays first for a controlled timing comparison. A useful next experiment is to fix serving and vary only the wait before the first command.
2. [RecoveryLadder](https://github.com/JerryPlain/RecoveryLadder/blob/7e0f39d75549b88b8a761b2e4a605c10f73b6e4f/README.md#L99-L165). Replaying a stopped episode preserves control history. Fast-RUA recovered 40 of 60 position swaps by the original criterion. After opening the hand and lifting it away, only 18 of the 40 still passed. The authors chose which helper to invoke and tuned stopping on validation. [S²Ctrl](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/README.md#L32-L61) remains the stronger first test of benefit and harm across 10,000 starts. Compare automatic handover with a restart on both perturbation families, including a delayed check.
3. [Smoothness audit v2](https://arxiv.org/html/2610.17427v2#S3.T1). The authors withdrew the earlier harm claim. Correcting the rotation wrap changed 713 of the 1,950 selected examples. On the Can mixed pool, corrected TED averaged 36.6% versus 36.0% and 38.0% on random halves. The old 24.0% series is now labelled ted_rotvec. These are means of the best of eight evaluations over ten seeds. [CuraEval](https://arxiv.org/html/2610.38221v1#S4.SS5) retains priority for the broader question of evaluation sensitivity. Repeat on independent tasks with frozen checkpoint and contact definitions.

## What the other comparisons support

- [Hypa](https://hy.tencent.com/research/hypa?langVersion=zh) reports an increase in time from 35.0 to 70.3 minutes while Astra remained above 90% success under two successive interface restrictions. The model team chose the best available harness by benchmark for its headline comparison. [VegaRUA](https://github.com/modaxiansheng/VegaRUA/blob/6ac1bc9b7e1a66933e3af7a180b90b1c3e575fe9/README.md#L7-L23) provides 960 matched layouts per condition, with several simultaneous interface changes. [RUIBench](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1) remains the first read for comparing interfaces across models.
- [URAI v2](https://arxiv.org/html/2609.39018v2#S4.T3) separates planned layouts from surprise displacement. With Opus and Astra on held-out layouts, online execution won 22/50 versus 18/50. The block swap alone contributes eight net gains. On a separate Astra and DeepSeek panel, the unexpected shift yields 23/40 versus 0/40. Only 34 and 30 episodes reached that intervention. [Goal4Manip](https://github.com/yaoxinglin6/Goal4Manip/blob/85a90bd298f50fb0bee66cd4a145e30577b261d1/results/r2_5ep/README.md#L24-L32) separately adds the missing no-goal controls. Both policies lose ground outside block swaps. These are independent studies on different benchmarks.
- [Franka RSI v9.1](https://github.com/rocos-sia/code-policy/blob/d70c640b09974dbfbd29a284cfc8d660168b43e6/docs/RSI_V9_1_REPORT.md#L155-L180) gained 44 and lost 11 trials over the same five controllers with the guard switched on. The 100 trials share 20 physical configurations in simulation. [DRUA](https://github.com/SMU-DIGA/drua/blob/5c19895e9921db994a44846b9105d615a395ee7e/data.json) accepted another generation despite declines on both transfer panels. [Uni-MemRSI](https://arxiv.org/html/2612.41662v1#S4.T2) gained 13 wins on 50 matched runs. Two tasks supplied 12. None estimates variation across enough independent development runs to displace the wider comparisons.
- [HINT v5](https://arxiv.org/html/2609.02653v5#S4.T8) keeps 14 table bodies unchanged and clarifies first-failure counts. [OpenETA-RL](https://github.com/OpenMOSS/OpenETA-RL/blob/7d96f70e14e59f7b34f420428b0a0ff8d8c0147c/assets/ETA0-RL.pdf#page=7) overlaps task clarification with checker content. [RUA-FactoryBench](https://github.com/terrense/aubo-rua-mujoco-bench/blob/bf92ee495e1fc8ef8c648b1c599b1abe1a0e1c67/docs/pilot.md#L7-L40) changes control permissions and feedback together. Each update changes which explanation the evidence can support.

The [community calculation](../../../scripts/clustering/README.md) selected nine groups. Twenty studies on leaderboard audits and runtime records form the smallest. Eight groups were more common across seeds. The names summarize membership in the selected run. Grades play no part in that calculation.

## Reproduce the counts

The [intake ledger](intake.tsv) records the primary source digest and locator. The Hypa digest covers the rendered Chinese article from the date line to reference 4. For code and data we used release-specific file URLs where available. Read the [study reviews](review.tsv) for the distinction between author results, recounts and untested hypotheses. We did not rerun models, training or hardware.

Fetch the public files listed in [panel inputs](panel-inputs.tsv) and [other inputs](count-inputs.tsv), keep their listed filenames in a separate input directory and verify the SHA-256 values. Use each script from this folder with that directory as its only argument. The scripts read files without importing project code. They require Python 3.11 or later. The panel script uses NumPy and the table script for calls uses pdftotext.

| Check | Script | Checked output |
| --- | --- | --- |
| Matched Native-RUA results, five trace pairs, VegaRUA, policy goals, pilot, prompts, generation scores, ActBridge, Rehearse and recovery | [panels.py](panels.py) | [Counts](panels.txt) |
| Recovery after release and uncertainty across tasks | [ladder.py](ladder.py) | [Counts](ladder.txt) |
| HINT table changes, deadlines and task breakdowns | [calls.py](calls.py) | [Counts](calls.txt) |
| Memory, behavior trees, URAI and five controller chains | [development.py](development.py) | [Counts](development.txt) |
| Smoothness selection, seed tables and JoyBench weights | [simulation.py](simulation.py) | [Counts](simulation.txt) |

The outputs contain aggregate results and public case identifiers. Raw interaction histories, checkpoints and external source files remain with their publishers.
