# Which revisions should a robot keep?

An agent can improve a skill, change the simulator that trained it or rewrite the rule that scores it. A useful evaluation keeps track of which component changed and which earlier successes disappeared.

23 December 2026 · [TouchICL, Figure 5](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1) · [USDCraft v2, Table 5](https://arxiv.org/html/2612.03411v1#S4.T5.fig1) · [中文](iteration-zh.md) · [Audit](audit/iteration/README.md)

## Count losses alongside repairs

TouchICL updated its tactile skill library using failures on twelve tasks. The team froze the library after each round and tested it on the same 120 scenarios with different seeds from development. The [released counts](https://github.com/Jeffry-wen/TouchICL-Project-Page/blob/2bcb7e2b7f6e37ecf1bdd6e3d892d09e208de4ba/media/paper/results.csv) let us separate new successes from lost ones. **Every row compares with the original library.**

| Library | Passed | Success | Fixed | Lost |
| --- | --- | --- | --- | --- |
| Original | 89 | 74.17% | 0 | 0 |
| Update 1 | 101 | 84.17% | 18 | 6 |
| Update 2 | 95 | 79.17% | 16 | 10 |
| Update 3 | 91 | 75.83% | 16 | 14 |
| Update 4 | 94 | 78.33% | 17 | 12 |

The fourth update recovered nearly as many failures as the first. It also lost twice as many earlier successes. The aggregate cannot tell us whether the same cases changed between those two versions. Selecting the best of five snapshots on this panel would require another test set for a fresh estimate. Physical trials in the paper evaluated the full system separately.

[RoboAgentLab](https://github.com/RoboAgentLab/RoboAgentLab/blob/f12f20246b253b3387a23e4c75d9433acb9632be/packages/embodied/src/infra/gate.ts#L588-L610) now offers a related check. It looks at episodes where only one version succeeded and asks how unusual that split would be under equal odds. Applying its formula to the published counts gives 0.011 for update one and 0.229 for update four. This is our illustrative calculation. Repeated comparisons and shared tasks limit the statistical interpretation.

## Hold the judge fixed

USDCraft v2 changes the tooling used to create physical assets. An agent revised the compiler, stability rules and checks in four rounds on 24 development objects. It retained 20 of 24 edits. Both versions then generated the 60 held-out objects twice.

| Generator | Validator | Expected physical response |
| --- | --- | --- |
| Initial | Final | 64.4% |
| Final | Final | 76.4% |
| Final | Initial | 73.8% |

With the same final validator, the new generator gained 12 percentage points. Rescoring the final assets with the earlier validator reduced the score by 2.6 points. These two comparisons answer different questions. The authors ran this improvement process once. Their separate 90% result for deformable objects used a more extensively developed system.

The [earlier USDCraft study](https://arxiv.org/html/2610.11322v1#S4.T4) shows why the external check matters. Two generators each supported 20 successful drawer openings in 20 simulations. On a real UR7e, policies trained from those assets passed 0 and 18 times out of 20. Each pipeline trained its own policy. Three physical tasks limit the claim.

## What the sandbox needs to preserve

**Sim Infra.** Preserve the initial state, asset generator, controller and validator versions. After changing the validator, score the same outputs again. Also rerun the old and new generators against one fixed test.

**Synthetic data.** A useful repair can occur inside a failed episode. [RUA-Scope](https://huggingface.co/datasets/EricsXt/RUA-Scope-RoboDojo/blob/30401d6a88f28a31e4dae7279ec78554efd7653c/README.md#motion-recovery) labels 131 such cases for evaluation only. Keep the local correction, overall outcome and permitted split separate.

**Evaluation.** Check that previously satisfied conditions still hold. In [Talk2Switch](https://arxiv.org/html/2612.37610v1#S3.T1), reaching the revised target gave 81.43%. Enforcing the full instruction gave 73.57%. In [RobotArena 360](https://github.com/pcseanlo/RobotArena360/blob/2b1a6e586a524fd1ce83480b08f5ac28de4b5777/robotarena360/scoring/spec.py#L227-L295), partial progress and strict terminal success have separate rules.

Our proposed release check is simple. Choose a version on development cases. Freeze it and its evaluator. Run both versions from matched unseen starts, publish the repairs and losses, then verify the ranking on hardware.
