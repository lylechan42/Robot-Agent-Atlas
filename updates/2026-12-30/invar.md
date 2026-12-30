# Which parts of visual randomization can be shared across tasks?

INVAR spends simulation time on paired views before any task-specific action head is trained. The durable asset is a set of states that can be rendered again. It includes grasps that failed.

[INVAR, method](https://arxiv.org/html/2612.23888v1#S3.SS1) · [Teacher comparisons](https://arxiv.org/html/2612.23888v1#S4.T5) · [Recount](audit/creation/invar.txt) · [Evidence audit](audit/creation/README.md)

## What enters pretraining?

The team starts from DINOv3. A moving-average teacher sees a nominal rendering. The student sees the same camera and physical configuration with randomized appearance. The training target encourages agreement across the two views. The resulting encoder stays frozen for downstream behavior cloning.

| Source | What was reused | Image pairs |
|---|---|---:|
| Dexterous hand | Successful and failed grasp attempts | 4,425,179 |
| Parallel grippers | Five recorded ABC tasks replayed with three cameras | 1,852,485 |
| Humanoid | G1 clips rendered with three lighting variants | 18,324 |

There are 6,295,988 pairs from 13,962 episodes. Multiple cameras and lighting variants can describe the same physical state. Raw pair counts give neither the number of unique states nor the sampling weights during optimization.

## What does pairing buy?

At matched pretraining budget, Table 5 reports a physical score of 0.42 when teacher and student receive augmentations of one randomized image. The nominal teacher and randomized student reach 0.84. Nominal simulation changes only from 0.94 to 0.95.

[Table 6](https://arxiv.org/html/2612.23888v1#S4.T6) asks a narrower question. Both arms already use two renders of the same state. What if the teacher also sees an independently randomized image?

| Physical task | Both randomized independently | Nominal teacher |
|---|---:|---:|
| Grasp hammer | 90% | 92% |
| Grasp spray bottle | 68% | 76% |
| Place bottle in bin | 71% | 83% |

Much of the benefit survives a randomized teacher. The 42-point difference in Table 5 cannot all be credited to a clean teacher. With INVAR frozen, clean policy data reached 0.84 and randomized policy data 0.79 in this ablation. A new task still needs a separate action head and successful demonstrations, including 1,700 training examples for bottle placement.

## What should a data service keep?

Keep a state identifier, camera geometry, episode and frame, asset versions and separate appearance seeds. Preserve the trial outcome independently of whether the frame is usable for representation learning. A failed grasp may still show a valid configuration. The paper has no matched test removing only the failures. A controlled next step would fix the number of distinct states, rendering budget and training steps while varying inclusion of failed attempts.

[PAIR-VLA](https://arxiv.org/html/2605.13105v1#S5.T2) also distinguishes the changes an agent should ignore from those it must respond to. A new background can leave the action unchanged. Moving the target can require a different command. For recorded videos with no state snapshot, [ManyWorlds](manyworlds.md) measures the extra screening needed before reusing actions.

## Reading priority

INVAR moves from B to A for the paired-view comparison and reuse across tasks. [PyRUA-DataFarm](https://arxiv.org/html/2611.05320v1) retains A for comparing observation sources with motions fixed. [Virtual Hand](https://arxiv.org/html/2612.40013v1#S4.T4) moves to B under the shared 80-study limit. Its controlled arm redraw remains valuable for insertion, but a new part requires another twin and pose estimator.

The visual adaptation used simulation. The study does not establish a reduction in total production costs, correction of dynamics errors, downstream RL performance or resistance to video compression. The latter is a [commentator’s proposal](https://x.com/pham_blnh/status/2135533252295172348).
