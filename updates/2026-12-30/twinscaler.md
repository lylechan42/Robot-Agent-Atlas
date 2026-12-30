# Does fitting object physics improve the deployed policy?

TwinScaler holds object geometry and training volume fixed. Replacing visual estimates with physics fitted across demonstrations raises real robot success from 68.13% to 77.19% across eight tasks.

[TwinScaler, Table 4](https://arxiv.org/html/2611.41005v1#S4.T4) · [Project](https://dexhand.github.io/TwinScaler_Official/) · [Recount and sources](audit/capture/README.md)

## Which part of the reconstruction helped?

A controller that lags can make a box appear harder to push. TwinScaler aligns scale and initial poses first, then matches simulated joints to recorded robot motion. With geometry fixed, it replays actions and searches for shared mass, friction and, where relevant, joint or material parameters. Replay success, object masks and position error all enter the objective.

| Reconstruction | Replay, 16 tasks | Position error | Hardware policy, 8 tasks |
|---|---:|---:|---:|
| Initial geometry and visual priors | 92/160 | 5.81 cm | 61.88% |
| Aligned geometry and visual priors | 126/160 | 3.24 cm | 68.13% |
| Aligned geometry and fitted physics | 151/160 | 2.21 cm | 77.19% |

The last two rows isolate the fitting step. Each variant supplies 100 in-distribution and 200 shifted synthetic trajectories per task. Each trains one policy. The physical test uses ten starts per task in each of four conditions. Differences between training runs remain unmeasured. The replay counts are reconstructed from the rounded percentages.

## A fresh recording tests a different claim

The authors froze assets, controllers and physical parameters. They collected five new demonstrations per task, estimated initial object states and replayed recorded commands. **75 of 80** replays succeeded. Those tasks were familiar. A run using only visual priors on the same new recordings is missing. Accurate replay can still result from several combinations of parameters.

[AuRA](https://arxiv.org/html/2610.34452v1#S4.T3) shows why these checks matter. For 26 recorded manipulations, using robot state to track the gripper produced 26 successful reconstructions against two with visual tracking. But when one selected asset per object underwent a new interaction, the two acquisition pipelines gave similar errors. The two comparisons use different subsets and controls.

## Reading priority

TwinScaler takes an A place for isolating the value of identification. [Narcissus](https://arxiv.org/html/2612.26114v1#S4.T4) moves to B for this question. It still shows a frozen assembly system filling 99 cells across five unseen layouts, but safeguards and recovery changed alongside calibration. [RoboRAS](https://arxiv.org/html/2612.12589v3#S3.SS2) retains A for converting robot calibration residuals into training distributions.

The practical implication for data collection is to keep commands, observed joints and object tracks on a common clock. Reserve entire interactions before fitting. Test both models on the same held-out actions and train policies at equal data budgets. TwinScaler reports one policy per variant and lists its code and data as forthcoming.
