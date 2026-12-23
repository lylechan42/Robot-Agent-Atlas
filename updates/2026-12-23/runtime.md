# When does a faster agent complete more tasks?

Speed matters when it changes what the agent can still do. To test that claim, follow an observation from capture to decision, a command from dispatch to physical effect, and the task to an independent verdict.

23 December 2026 · [FlashCUA](https://cmu-l3.github.io/blog/2026/flashcua/#results-cuaspeedrun) · [LiveWorldBench](https://arxiv.org/html/2612.08593v1#S6.F8) · [中文](runtime-zh.md) · [Audit and calculations](audit/runtime/README.md)

## Does the next frame show the result?

FlashCUA overlaps capture, transmission and inference. It can stream text before a command finishes decoding. With Qwen4 on one B300, the authors report about 100 ms from capture to action on short turns. A browser game that draws the next target after each hit took 219 ms per target across 30 targets. Skydive took 504 ms. Full tasks give a different picture.

| OSWorld-50 | Median time | Mean time | Mean score |
| --- | --- | --- | --- |
| FlashCUA with Qwen4 | 6.36 s | 16.1 s | 75.8% |
| Skydive fastest | 7.98 s | 13.0 s | 88.3% |
| Skydive default | 13.4 s | 20.7 s | 87.6% |

FlashCUA fully passed 37 of 50 tasks. Partial credit lifts the mean score above 74%. The Skydive figures come from a [separate leaderboard](https://cuaspeedrun.com/). These systems use different models and serving setups. The comparison cannot tell us what pipelining alone contributed.

The [client and server](https://github.com/Pranjal2041/FlashCUA/blob/98aa3f468634443458114c77ca95f7e33ae1edc1/live/session.py#L521-L554) track which commands had executed when each screenshot was captured. That tells the agent when an input was sent. The application may take longer to display the result. Of 34 suspected typing failures in the [engineering notes](https://github.com/Pranjal2041/FlashCUA/blob/98aa3f468634443458114c77ca95f7e33ae1edc1/live/DESIGN.md#L149-L167), at least 22 were late arrivals.

A separate experiment in [CUA-Speedrun](https://arxiv.org/html/2609.40284v1#S3.F5) held the agent fixed. Switching GPT-6 Astra low to its FastCUA I/O mode cut average environment processing from 12.68 to 0.34 seconds per task. Across five seeds, mean total time rose from 89.5 to 99.0 seconds. The agent often requested another view. FastCUA is the benchmark’s I/O mode. FlashCUA is the system above.

## Did the command arrive in time?

[LiveWorldBench](https://arxiv.org/html/2612.08593v1#S6.F8) changed how quickly events unfolded. Eight closed model configurations attempted the same 12 tasks three times at each speed. While the world was paused, the task still had a wall-clock budget.

| World speed | Passes | Pass rate |
| --- | --- | --- |
| Paused | 66 / 288 | 22.9% |
| Half | 35 / 288 | 12.2% |
| Native | 22 / 288 | 7.6% |
| Double | 1 / 288 | 0.3% |

These counts combine software, games and simulated robot consoles. We separately summed the [published robot results](https://agentfrontierlab.org/LiveWorldBench/assets/data.js) across 18 configurations. They passed 8 of 486 trials. With faster service, GPT-6 Astra gained one robot pass and lost one game pass. Both runs scored 10 of 57 overall.

In [SocialVLA](https://arxiv.org/html/2610.02360v1#S5.T2), the median time from detector output to a stop request was 48 ms over 22 events. From a person’s first observable reaction to a physical hold it was 1.021 seconds over 14 matched events. One new participant supplied these observations. A stop request and a stationary robot are two different acceptance criteria.

## Would the simulator select the same policy as hardware?

We recalculated rank correlations for the nine policies per task with physical results in [AsyncRoboSim](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15). Each policy had 400 simulations per mode and 20 trials per task on a real arm. Tied scores share their average rank.

| Task | Paused simulation vs hardware | Asynchronous simulation vs hardware |
| --- | --- | --- |
| Can | 0.485 | 0.664 |
| Square | 0.782 | 0.975 |

On Square, the diffusion policy with eight-action chunks led BC-TF-GMM by three points when physics waited. It trailed by ten points in both asynchronous simulation and hardware tests. The physical samples are small. On Can, BC-GMM still scored 93% in asynchronous simulation and 30% on hardware. A good ranking can coexist with a large error in expected yield.

[LAGEN](https://arxiv.org/html/2612.08038v1#S3.F4) asks how faithfully a simulator must reproduce fluctuations in inference time. Across 30 combinations of policy, task and GPU, modeling bursts lowered normalized return error from 4.58 to 3.81 points compared with independent delay samples. Our [recount](audit/runtime/results.txt) of the ten robot interception combinations gives 3.957 versus 3.967 points, effectively tied. The reference here is a virtual task running with measured GPU delays.

## What to test in a robotics sandbox

**Sim Infra.** Let physics advance during inference. Record actual capture, dispatch, execution and observation times. Also provide replay with controlled delays. Include controller state and pending actions in restore tests. In a [branching experiment](https://arxiv.org/html/2612.32650v1#S6.T6), restoring the previous actuator command changed 35 of 3,840 outcomes at one deadline.

**Synthetic data.** Keep the first frame after a command and the first frame that reveals its effect. Label whether waiting, updating a target or cancelling was still possible. Measure how often the student repeats an action too early.

**Evaluation.** Hold starts and disturbances fixed. Compare a paused run, a real-time run and a replay of the observed delays. Report task completion, premature retries, actual stop time and ranking against hardware. [EngineTailor’s paired timing log](https://github.com/qhy991/EngineTailor/blob/a8bfdb7c42573eee6fd30c8d25c6e1ff12eab831/docs/cases/PI05-ORIN.md#L13-L35) shows why even model-only comparisons need matched sessions.
