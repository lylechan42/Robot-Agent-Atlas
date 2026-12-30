# What does a useful contact gradient buy?

Toccata measures two costs that matter when a robot learns from a human motion. A developer might want a usable tracker as soon as possible, or the best tracker available at the end of training. The same experiment gives very different cost ratios for those two decisions.

[Toccata](https://toccata-dex.github.io/) · [Paper, Tables I–III](https://arxiv.org/html/2612.06199v4#S4.T1) · [Recalculation](audit/sandbox/gradient.txt) · [Methods and search](audit/sandbox/README.md)

## What the simulator teaches

A recorded human hand motion can move a virtual object without applying enough force to lift it. A robot needs a controller that establishes and maintains contact. Before the fingers touch, moving them slightly may have no effect on the object. At contact, a tiny change may switch the finger that supports the load.

Toccata starts short practice segments at settled states along the reference. Its two variants learn which action changes improve tracking. Toccata-WM predicts contact forces and torques in a learned model and uses physics to integrate motion. Toccata-Sim differentiates through a modified NablaEngine and clips extreme gradients for each sample.

| Training method | Tracking success | GPU-hours |
|---|---:|---:|
| PPO in physics | 46.4% | 28.2 |
| PPO in the learned model | 32.9% | 17.2 |
| Toccata-WM | 52.1% | 15.1 |
| Toccata-Sim | 50.2% | 12.6 |

These are the 50 bimanual **training motions** with the largest object movements, tested from frame zero under randomized conditions. The two rows that use the learned model differ by 19.2 percentage points. The way the learner uses the model matters.

## Which cost goes down?

On a separate set of 20 training motions, Toccata-WM first reached DexMimic’s final success in 0.80 GPU-hours. DexMimic reached that level in 22.3. The ratio is 27.9×. Full training took 10.8 and 23.1 GPU-hours, a ratio of 2.14×. At 1,425 motions, the full-run ratio was 5.22×. On previously unseen objects the two policies scored 19.9% and 20.3%.

The hardware demonstration tested ten motions, each repeated three times. All 30 open-loop replays finished without dropping the object. How well the controller recovers from a shifted object on the physical hand remains open.

## How to check the training signal

[NablaEngine](https://arxiv.org/html/2612.14423v1#S3.T4) shows why a single derivative test is insufficient. As foot contacts stiffened, one-step derivatives stayed accurate while parameter identification error grew from under 0.2% to 44%. [∇Mimic](https://arxiv.org/html/2610.41654v2#S7.SS2) tests a proposed update by taking a step in a reference simulator. [∇PO](https://arxiv.org/html/2611.39503v1#A6.T29) keeps the forward simulation fixed while changing the backward calculation.

A sandbox can support all three checks. Compare the gradient to a numerical reference, measure the gain from the proposed step, then evaluate the frozen controller from the beginning of the motion. [DexRetargetBench](https://github.com/DexRetargetBench/h2r-bench/blob/6adda6248e9ba84608a59bcb3aaec35b12774b46/docs/evaluation/protocol.md#conditions) separates an imported trace from a controller run under common physics. That distinction would help test Toccata independently.

[How Simify checks a candidate plan](search.md) · [What Raiden predicts on hardware](raiden.md) · [How DeployBench counts output](orders.md)
