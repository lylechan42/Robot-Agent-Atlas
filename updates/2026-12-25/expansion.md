# What does a saved robot program buy you?

A developer can save a third of the time and finish with almost the same test score. To see the value of reuse, measure how much work it took to deliver a program and which previously successful cases it lost.

[OCE, Table III](https://arxiv.org/html/2612.40243v1#S4.T3) · [Development costs](https://arxiv.org/html/2612.40243v1#A4.T7) · [Evidence and calculations](audit/fresh/README.md)

## Compare revision with a fresh start

The OCE authors changed a simulated Go2 inspection order twice. First, the robot had to identify a pump by valve tag. Next, a high reading required a second visit. For each change the authors tested three programs per approach on the same 16 cases. The agent could revise a predecessor or start again.

| Approach | Passed | Practice runs | Total development time |
| --- | --- | --- | --- |
| Run the previous program | 24/96 | 0 | No new development |
| Revise it | 96/96 | 28 | 855.3 s |
| Start again | 95/96 | 47 | 1,265.0 s |

The old programs got all 24 passes on orders that still required only one visit. Allowing edits restored coverage. The fresh builds nearly matched it. Starting with code saved 19 practice runs and 409.7 seconds across six builds. The study used one coding model, a shared coordinate frame and a simulator. Six builds tell us little about the chance of adapting to an unfamiliar site.

## Decide which state to save

**An intermediate robot state buys another attempt at a hard step.** [PyRUA-Dex](https://arxiv.org/html/2611.33144v2#S4.T2) let eight coding agents reset up to eight times per training layout. On five Bench2Dex tasks, the resulting programs averaged 54.2% after exploration. Removing resets cut that to 14.4%. Each program faced 200 test episodes per task, but each variant had only one exploration round and no common token or time cap. The [86/110 physical trials](https://arxiv.org/html/2611.33144v2#S5.T6.fig1) used tactile sensing and further refinement. They do not estimate the hardware benefit of resets.

**A stored skill changes which cases fail.** In [RoboRSI](https://arxiv.org/html/2610.12424v1#S4.SS5.SSS3.p2.1), enabling compound skills raised success from 129 to 174 on 600 matched cases. The net gain of 45 combined 86 gains and 41 losses. Its [shared-skill check](https://github.com/nssmd/RoboRSI/blob/90c8569705bf4004a4f79e34e650c87ab7f075d4/roborsi/agents/evolution/episode_gate.py#L164-L181) compares totals by task. Totals alone would hide which starts regressed.

**A stored trace can suggest a fix.** In [LoopRUA](https://github.com/jiaming-ai/looprua/blob/964e871d029ac140871039bace796bcd5accc9e7/looprua.pdf#page=6), new full dressing episodes rejected seven of 15 proposed edits. Replays, pilot tests or earlier logs had favored five of the seven. The team chose the tests with human supervision before submitting a frozen program.

## Give the simulator three separate jobs

- **Development.** Save checkpoints for local retries. Charge the actual time, samples and model calls. Keep a fresh-build comparison.
- **Data collection.** Price the next batch against a declared goal. In [BudgetMix](https://arxiv.org/html/2612.39999v1#S4.T2), bringing three peg regions to 50% at the same development checkpoint took 699 demonstrations on average versus 957 for equal allocation. At 25%, equal allocation won 327 to 399. No method reached 75% everywhere within 1,500.
- **Acceptance.** Freeze the program and judge. Replay the same starts and test unseen layouts from the beginning. Keep the two directions of disagreement. Across 2,000 [LIBERO samples](https://github.com/Littleor/RUA-Leaderboards/blob/57242689c4e368fc5459e94ab8702502eec6e06a/README.md#L40-L77), PyRUA-Coder and SmolRUA-VL differed by five successes, yet disagreed on 353 IDs. Their tools and training exposure also differ.

## Check the scoring protocol

[Epoch AI](https://epoch.ai/benchmarks/robodojo-sim/review) constructed scoring counterexamples on 11 of 42 RoboDojo tasks. This establishes gaps in coverage. It gives no error rate for routine trials. A separate [author response](https://robodojo-benchmark.com/report/epoch-ai-response#reruns) documents changes to two Astra tasks. We checked 50 entries per task and version. Replacing those reruns with the first runs would move the reported five-category score from 28.97 to approximately 24.74, below DM0.5 at 24.90. This sensitivity calculation leaves all other scores untouched. Sorting has only 44 common layouts and several settings changed together.

The [Agentic-Teacher revision](https://arxiv.org/html/2611.17394v3#S4.T1) also changes the comparison. Eight LIBERO scores changed, moving the mean from 87.8% to 89.8%. The base policy reused collection episodes. The cleaner comparison is between equally sized fine-tuning sets, where repairing student failures scored 89.8% against 76.0% for full code demonstrations.

[All 26 records](audit/fresh/review.tsv) · [37 related reviews](audit/fresh/peers.tsv) · [中文](expansion-zh.md)
