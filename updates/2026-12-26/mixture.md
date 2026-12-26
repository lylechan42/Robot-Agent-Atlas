# Which simulations actually trained the agent?

The tasks a team launches and the examples that update a model can have very different distributions. RUA-R1 shows why this matters. Some environments finish twenty times sooner than others. A completed group can still supply no learning signal.

[RUA-R1, Tables 3–4](https://arxiv.org/html/2612.41437v1#S5.T4) · [Training buffer](https://github.com/RLinf/RLinf/blob/d45c347e64c23febb91e6d3eb2de691830ae704f/rlinf/workers/rollout_buffer/rollout_buffer_worker.py#L979-L1049) · [Checks and sources](audit/README.md)

## One comparison worth keeping

The authors held the starting model, tools, 1,500 LIBERO scenes and 65 updates fixed. The second run added 318 scenes from two RoboDojo tasks. Each update used 128 groups of eight episodes after filtering.

| What changed | LIBERO alone | With RoboDojo |
| --- | --- | --- |
| LIBERO share of accepted groups | 100% | 63.8% |
| LIBERO on the three training suites | 94.7% | 92.7% |
| Full LIBERO-PRO | 79.0% | 83.1% |
| RoboTwin | 49.0% | 47.0% |

Exposure to the target environment fell while performance on its perturbed tasks improved. That finding earns RUA-R1 an S. The effect varies by test. The intervention changes tasks, cameras, robot and engine together. The five- and seven-simulator rows use 78 and 200 updates respectively. The latter also changes the curriculum. This experiment leaves the best mix open.

## Where the distribution changes

[Table 9](https://arxiv.org/html/2612.41437v1#A2.T9) gives median episode times of 46.4 seconds for LIBERO and 946.8 for RoboDojo under a common limit of 100 turns. Median turn counts were seven and 100. These are whole episodes, including different amounts of work. Training uses a separate turn budget.

If the trainer takes the first groups to finish, fast tasks can dominate. Even with equal starts, a group with the same reward on all eight attempts is filtered out. A long episode may also have started under a policy version that is now too old.

In the published two-environment configuration the sampler requests 120 LIBERO groups and 40 RoboDojo groups. The buffer reserves at least 64 and 38 places respectively in a batch of 128. The other 26 places permit variation within the limits. The requested proportion, guaranteed minimum and measured training share answer three different questions.

For a fair experiment, report the number of groups requested, completed, rejected and actually trained on for each simulator. Compare mixtures at equal accepted updates and again at equal wall time. The first measures learning per update. The second measures what the infrastructure can deliver in a day.

## What counts as a new test?

We counted 2,465 scheduled episodes in [RPent](https://github.com/RLinf/RPent/blob/d24dc9436b0fabf9da43eaa8e64d0a40086e55f8/robots/rl/eval/benchmarks/tier1/manifest.json#L1-L35). One RoboTwin entry is marked invalid, leaving 2,464. The standard LIBERO evaluation uses initial states 40–44. The manifest distinguishes a training split using 0–39 from earlier pools spanning 0–49. [Table 8](https://arxiv.org/html/2612.41437v1#A2.T8) lists 0–49. Without the actual training lists for each checkpoint, the overlap is unresolved. This check concerns standard LIBERO. It does not establish overlap on LIBERO-PRO.

[OpenETA-RL](https://github.com/OpenMOSS/OpenETA-RL/blob/647b6a352e55d4738d49c648504e3c6b23d4b5e5/eta_rl/eval/control_v1_plan.py#L250-L289) makes a different distinction. Its two rosters have 438 variants with five distinct seeds each and 72 variants with the same seed repeated eight times each. Repetition estimates variability within a start. New seeds can test coverage across starts. Both deserve separate counts.

## The same issue returns at deployment

[Auriga-Atom](https://arxiv.org/html/2612.40608v1#S6.SS3.SSS0.Px1.p1.1) reports 89 gains and 67 losses over 800 paired episodes. Among 254 episodes in which the action model actually moved the robot, each system had 189 successes. All 22 net gains came from the remaining episodes. Routing was selective, so this breakdown cannot tell us what would happen if delegation were forced. The useful next test is to branch from the same eligible decision and change only who takes control.

The other new studies cover related decisions. [RUA-Forget](https://arxiv.org/html/2612.41181v1#S2.T1) changes history after a slip or an intact grasp. [GroundedRUA](https://arxiv.org/html/2612.41331v1#S3.T3) separates reaching a command target from lifting an object. [AWKN-Mark](https://arxiv.org/html/2612.41209v1#S4.T2) separates solving a supplied stage from choosing it. Each comparison needs a record of the actual state at the decision.

[Individual reviews](audit/review.tsv) · [Reassessed studies](audit/peers.tsv) · [中文](mixture-zh.md)
