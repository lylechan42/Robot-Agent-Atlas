# RUA-RSI and Raiden. What survives rehearsal?

Simulation can leave a robot with a better plan for this scene, a reusable procedure for later scenes or training data for another policy. Each claim needs a different comparison.

23 December 2026 · [RUA-RSI, Tables 1 and 4](https://rua-rsi.github.io/assets/RUA-RSI.pdf#page=5) · [Raiden, section 7](https://arxiv.org/html/2612.36361v1#S7) · [中文](rehearsal-zh.md) · [Recounts](audit/rehearsal/results.txt)

## Better on this scene

In [RUA-RSI](https://rua-rsi.github.io/), a coding agent builds a small MuJoCo world from the initial camera views. It tries motions, varies the scene and writes down steps, checks and repairs. A fresh session takes the procedure and the tested skills to the target environment. The external benchmark decides whether the task succeeded.

The authors used Claude Opus 5.5 on 640 held-out scenes across LIBERO-MAX, PRO and Plus. Table A2 separates time spent preparing from time spent with the robot.

| Method | Success | Preparation | Live stage | Total API cost |
| --- | --- | --- | --- | --- |
| Write a program once | 63.3% | — | 2.3 min | $0.29 |
| Act online | 67.8% | — | 3.2 min | $0.43 |
| Rehearse for this scene | 79.7% | 7.8 min | 2.5 min | $1.62 |
| Start with a frozen prior and rehearse | 83.6% | 7.4 min | 1.9 min | $1.75 |

Preparation can reduce time on the robot while increasing total cost. Under the frozen prior, the average live stage took 1.3 minutes less than online control. The agent spent another 7.4 minutes preparing. The comparison with directly paired online outcomes covers 540 scenes, with 99 gains and 33 losses. The aggregate table and paired count have different denominators.

The [hardware experiment](https://rua-rsi.github.io/assets/RUA-RSI.pdf#page=8) involved two Franka tasks with five attempts each. Rehearsal finished 10/10, online control 5/10 and the single program 0/10. The team chose a rehearsal per task before the hardware trials. The size of the gain on a new task remains uncertain.

## Better on the next scene

The cleanest comparison for accumulated experience is in [Table 4](https://rua-rsi.github.io/assets/RUA-RSI.pdf#page=7). Both arms start with the same general procedure and see the same 540 test scenes. One starts over each time. The other carries procedures, skills and lessons along the sequence. Success rises from 83.9% to 86.7%. LIBERO-Plus improves, PRO stays level and MAX falls from 87% to 83%.

The [version handoff](https://github.com/RUA-RSI/RUA-RSI/blob/07e5c33ca566e1078cfd23cf9a808532e1c3799f/rua_rsi/continual.py#L120-L139) checks for a usable procedure, a library and compilable Python. It does not rerun old tasks before carrying a version forward. The MAX decline makes a case for testing old skills after each change. It does not identify which edit caused a loss.

## Better for another policy

[Raiden](https://arxiv.org/html/2612.36361v1#S7.SS2) puts ASPIRE in a digital twin. Successful simulated runs become demonstrations for a student policy. Holding the number of fine-tuning steps fixed, the real-data control finished 5 of 40 held-out utensil-sorting trials. Adding the simulated demonstrations raised that to 12 of 40. This is direct evidence for using a robot agent to generate training data on one task.

The same twins ranked five systems in the same pooled order as hardware across nine tasks. Within tasks, the twins ordered 86% of system pairs correctly on familiar starts and 88% on shifted starts. Humans tuned each twin against ten development starts. ASPIRE was outside that tuning loop. A comparison of several agents on the same model, with whole workstations held out, remains open.

## What to record

- **Simulation infrastructure.** Save the world that the agent built alongside the separate target scene. Record initialization, perturbations and both clocks. A live-time saving can require a larger total compute budget.
- **Data generation.** Preserve attempts before filtering. In the [Duplex C2 generation summaries](https://huggingface.co/datasets/robot-duplex-agent/robot-duplex-agent-c2-episodes), 6,332 of 7,424 baseline runs and 4,746 of 7,424 perturbed runs succeeded. The training set retains those counts of successes. Estimating the cost of a disturbance requires the missing attempts too.
- **Evaluation.** Run each retained version on old and new starts. [Table 6 of the world-model RL study](https://arxiv.org/pdf/2612.35592v1#page=30) shows why. Increasing the training pool from 256 to 1,024 tasks raised real success from 66.23% to 70.70%. Of 228 test tasks, 65 improved, 122 tied and 41 declined. Each had only five trials and total training rollouts increased with the pool.

[Search scope and grade decisions](audit/rehearsal/README.md) · [New and revised entries](midday-intake.tsv) · [Reassessments](reassessments.tsv) · [More research notes](../README.md)
