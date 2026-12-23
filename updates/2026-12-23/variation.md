# INVAR and CORES. When can a simulator reuse an action?

A change in lighting can leave the right action intact. A change in control rate can change the commands needed for the same motion. The difference determines what a simulator has to generate and what a policy has to learn.

23 December 2026 · [INVAR, Table 1](https://arxiv.org/html/2612.23888v1#S4.T1) · [CORES, Figure 6](https://arxiv.org/html/2612.31577v1#S4.SS2) · [中文](variation-zh.md) · [Evidence audit](audit/variation/README.md)

## Which changes can the policy ignore?

INVAR renders a simulated state twice. A teacher sees a standard image. A student sees a different appearance and learns to recover the teacher’s visual features. The training signal comes from knowing which two images share a state. Even a missed grasp can supply that pair.

The [three training sources](https://arxiv.org/html/2612.23888v1#A1.T7) add up to 6,295,988 image pairs from 13,962 episodes. The team freezes the encoder and trains a separate action head for each task on successful demonstrations from clean simulation. This distinction matters when estimating the cost of adding a task. Visual pretraining is shared. Successful demonstrations remain a task expense.

The bottle placement results show why real trials matter. Both encoders were frozen. INVAR used clean images for policy training and CAIP used visual domain randomization. The authors ran 50 simulated episodes and 24 physical trials per method.

| Encoder and policy training | Standard simulation | Randomized appearance | Hardware |
| --- | --- | --- | --- |
| INVAR, full pretraining and clean images | 94% | 54% | 83% |
| CAIP, randomized images | 92% | 54% | 46% |

Randomized simulation gave the two methods identical scores. Their hardware scores differed by 37 percentage points on this task. The comparison changes both the encoder and the training images. It cannot isolate the effect of a single augmentation.

[RoboRender](https://arxiv.org/pdf/2610.09254v1#page=7) asks whether more appearances can replace more actions. Its video generator learned from real footage. Our sum across eight physical tasks gives 57 successes in 80 attempts with generated video, 16 with visual randomization and 8 with plain simulation. On two opening tasks, doubling videos per trajectory in a smaller pool reached 65%. The full trajectory pool reached 80%.

Feature alignment also depends on the training mixture. In a [separate co-training study](https://arxiv.org/html/2604.13645v1#S4.T2), we held the authors’ mixture weight fixed across three tasks and summed each column. Adding optimal transport changed success from 41 to 34 at a weight of 0.016, from 33 to 41 at 0.1 and from 30 to 30 at 0.3. Each total covers 90 trials. This study used real demonstrations.

## Which changes must the policy know about?

CORES estimates a distribution of robot designs from 50 arms. It derives mass and inertia from geometry, sizes the actuators and adjusts controller gains. It checks feasibility and camera visibility, plans a demonstration and executes it with each robot’s own controller. The policy receives the physical description, including the control rate.

The strongest evidence comes from two [simulated comparisons](https://arxiv.org/html/2612.31577v1#S4.SS2). The frequency experiment changes only the rate from 5 to 50 Hz. An image alone gives little clue about how much motion fits in one control step.

| Held-out condition | Without robot parameters | With parameters |
| --- | --- | --- |
| Drawer opening on unfamiliar arms | 46% | 61% |
| Pick-and-place at unfamiliar rates | 38% | 77% |

The [physical evaluation](https://arxiv.org/html/2612.31577v1#S4.SS1) tested the full system. Training combined 1.4 million demonstrations across about 86,000 generated embodiments with 550,000 MolmoB0T trajectories and 79,000 real DROID episodes. The authors report 68% and 72% on Kinova and YAM pick-and-place, and 74% on xArm7 whole-arm drawer **closing**. They restricted RAX to exploration in simulation. These results do not isolate conditioning on hardware.

The closest comparisons count different things. [OmniAct](https://arxiv.org/html/2611.33158v2#S2.SS3) reports 800,196 embodiments and 1,029,605 trajectories. [EmbodiX](https://arxiv.org/html/2612.07456v2#S2.SS4.p3.1) pretrains on 110,602 morphology graphs. [SynREACH](https://arxiv.org/html/2612.24500v1#S6.T3) tests unfamiliar objects with four familiar robots. Only a test that holds out robots measures transfer to new hardware designs.

## What to change in a robotics sandbox

**Simulation infrastructure.** Save the scene, physical state and camera time for each pair. The [ABC replay renderer](https://github.com/amazon-far/abc/blob/365761dea4834f081b1a5362751855738c606133/abc_sim/rendering/replay/renderer.py#L134-L147) already supports rendering recorded poses. If a new controller can alter contact, execute the plan again and measure where the trajectories diverge.

**Synthetic data.** Keep failed attempts eligible for visual pairing. For new arms, log the number sampled, feasible, successfully executed and accepted for training. Store the robot and controller parameters with each action.

**Evaluation.** Hold the total number of demonstrations fixed and trade additional views against additional motions or arms. Test unfamiliar objects, robots and rates separately. Check whether the simulated ranking survives on hardware. The CORES scaling curve changes the number of arms without reporting a fixed total demonstration budget, leaving this comparison open.
