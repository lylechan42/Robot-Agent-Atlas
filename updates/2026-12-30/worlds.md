# Does a generated world predict the same failures?

A scene can match the robot’s total number of successes while disagreeing on individual attempts. SceneRig measured the difference by replaying recorded commands and comparing each simulated outcome with hardware.

[SceneRig](https://arxiv.org/html/2610.28585v1#S5.T6) · [SceneAgent](https://arxiv.org/html/2610.34745v1#S4.SS4) · [Recounts](audit/creation/scene.txt) · [Evidence audit](audit/creation/README.md)

## Same totals, different outcomes

For π₀.₅ across five tasks with ten attempts each, the robot succeeded 33 times in both environments. The two records agreed on 36 attempts.

| Real outcome | Simulation passed | Simulation failed |
|---|---:|---:|
| Passed | 26 | 7 |
| Failed | 7 | 10 |

Across two policies, SceneRig matched the physical verdict in 69 of 100 trials. The [NVIDIA SimFoundry](https://arxiv.org/html/2606.28276v4) baseline matched 54. Of the 100 decisions, 25 changed for the better and ten for the worse. The robot study used measured depth and calibrated cameras. The two [SimFoundry](https://arxiv.org/html/2612.44077v1) projects have different authors and objectives.

## What changes during repair?

On 25 successful demonstrations, SceneRig reproduced eleven with scene code edits alone. Enabling bounded object moves raised that to twenty. [Code2Worlds-2](https://arxiv.org/html/2610.17651v1#S5.T5) tested the feedback supplied during repair on 36 generated packages. With five held-out physics trials per package, 50/180 passed without repair, 67 with visual feedback, 81 with state feedback and 62 with both. State feedback included task predicates. In 23 of 36 combined runs compile failures consumed the repair allowance.

## What changes during training?

[EmbodiedGen V2](https://arxiv.org/html/2607.07459v3#S3.T4) reported 83.3% manual acceptance of 150 generated worlds. The RL results in the following table come from a [separate policy study](https://arxiv.org/html/2603.18532v4#S4.T1). With training compute held fixed, increasing generated scenes from one to fifty raised held-out simulation success from 53.2% to 77.9%, while success in the training scenes fell from 94.3% to 80.5%.

SceneAgent offers a counterexample on eggplant pick-and-place. Increasing synthetic demonstrations from 40 to 4,000 raised simulated successes from 57/200 to 127/200 and lowered physical successes from 24/50 to 6/50. The simulation and hardware layouts were not paired. This shows why a developer needs a physical holdout. It does not identify the cause of the drop.

The [Moonlake report](https://moonlakeai.com/blog/simulation-enabled-scaling-paradigm#sim-real-correlation) gives a similar warning for checkpoint selection. We recovered a correlation of 0.925 from fifteen displayed points. Only one of three simulation winners also had the highest mean physical progress in its task. The [Raiden audit](raiden.md) asks the same question for five systems.

[How to check a material response](pantheon.md) · [What can be reused across tasks?](invar.md)
