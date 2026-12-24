# What should a robotics sandbox measure?

Three sources of variation matter when a developer agent builds robot skills. A second development run can produce a different program. An intervention can undo a correct action. A change in the simulator can alter what earns credit. The 44-source review found experiments that isolate each of these effects.

[BiGym 2.0, Table II](https://arxiv.org/html/2610.07594v3#S4.T2) · [All 44 assessments](audit/independent/review.tsv) · [Recalculation files](audit/independent/README.md)

## Repeat development as well as execution

BiGym 2.0 gives a coding agent one demonstration video and 101,000 environment steps. Each reset costs 200 steps. On nine G1 tasks, Opus and Astra each developed three programs per task. The frozen programs ran without model calls. We matched 5,400 outcomes in the [episode manifest](https://huggingface.co/datasets/SWIRL-Lab/bigym2-agent-rollouts/blob/d996b62535e008cf7a5f77d3899082ae652eed02/manifest.csv) to 54 programs.

| Cup loading | First program | Second | Third |
| --- | --- | --- | --- |
| Opus | 83/100 | 1/100 | 1/100 |
| Astra | 18/100 | 16/100 | 30/100 |

Running only the first Opus program would answer how reliably that program works. A team deciding whether to delegate this task also needs to know how often development produces a good program. Report both distributions. The 20-task release includes 1,200 demonstrations. The separate seven-agent session index has 420 records, including ten that failed to produce a scored program.

[DexTutor](https://dextutor.github.io/#results) adds a third test. Of 66 tasks, 58 have a solution but only 27 programs pass at least nine of ten unseen layouts. For training a student, five agent demonstrations per task and five human demonstrations give inconclusive differences across 29 tasks. In a different four-task experiment with 50 demonstrations per source, the agent-data runs reach 90% in 44.44% fewer RL steps on average. We checked the first threshold crossing in each curve. There is one run per curve.

## Keep the branch where the robot does nothing new

[AirDive](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37) follows 40 lifts that produced conflicting grasp alarms. Continuing succeeds 29 times. Immediate retry logic succeeds nine times, losing 20 successes and rescuing none. With three deliberately induced misses, retries help in one case within 220 steps and two within 300. The value of retrying depends on how failures are selected.

[OmniDive](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement) compares action replacement after disturbances. A faster response helps on development tasks, 27/80 to 38/80. The held-out comparison is 23/80 to 22/80. In a separate [Qwen4 replay](https://github.com/siddhartha-yz/RUA-research/blob/e089a95f044e28a613e9a4193092d6667098e3ec/results/qwen4-rolling/tempo/grace.md), holding decisions fixed and changing delivery time raises successful placements from 92 to 118 out of 132 at 12 seconds. By 20 seconds the gap shrinks to 121 versus 122.

## Test what earns credit

[Embodied Bench](https://github.com/SII-ZhangYiFei/embodied-bench-mujoco/blob/41966b6c623aa53077974a3365ea6abdc2757f97/docs/physics/scale/all.md) reports 61,000 attempts per simulation configuration. The revised configuration lowers nominal successes from 28,007 to 27,479. Requiring a success to also stay within 5 mm of overlap and 500 N of pair force changes the comparison to 13,251 versus 24,981. Several settings changed together. The thresholds are simulation diagnostics and need calibration before physical use.

[Robot Success Audit](https://github.com/oniani1/robot-success-audit/blob/8ea4998a70c662ad84290b3831125e6153621c85/basketball/paired-test/learning/README.md) shows how the choice of judge can reverse a policy ranking in basketball. The two policies earn credit at some point in 475 and 476 of 500 trials. Requiring a centered passage without contact gives zero and 344. Scoring only the final step gives 357 and zero. Keep the event sequence so both questions remain answerable.

## Check the delivered system

In [Demo2Sim2Target](https://github.com/Wen-HanHsieh/agentic-real2sim2real-dex/blob/583237a6471b98412c5b2b6efff130737e4e2c70/data/site_data.json), one plug-handling package passes 63/64 trials in its own final simulation check. The same package passes 4/8 and 1/8 in two target submissions. The target is another simulator, with different starts and feedback during development. These results expose a gap without identifying its cause.

[EmbodiInfer](https://github.com/BUAA-CI-LAB/EmbodiInfer/blob/3de90b810a0c1ae1b84ea9e8d3a726f8073c490f/docs/proposals/0008-kernel-tuning.md) applies the same principle to the runtime. Eight agent-produced kernels for six operators imply about 300 ms of savings when added separately. On the full policy path the mean falls from 610.8 to 515.0 ms, saving 95.8 ms. The timing uses replayed observations on Jetson AGX Orin. Closed-loop benefits still need testing.

[Reading priorities and limits](audit/independent/README.md) · [Related studies rechecked](audit/independent/peers.tsv)
