# Can a policy follow an agent’s next instruction?

A policy may finish a task when called from reset and still fail when an agent changes the goal halfway through. Four comparisons separate the effects of the supervisor, the instruction, the state left by the previous skill and the timing of the call.

[Versal, Figure 13](https://latentversetech.com/assets/docs/versal_technical_report.pdf#page=13) · [VersalScope](https://github.com/LatentVerseTech/VersalScope/blob/f2fa3c882910900fd9763fee6685ed770fddd55a/README.md#L15-L25) · [Evidence and calculations](audit/callable/README.md)

## What did delegation buy?

In the Versal study, GPT-6.3 Astra can delegate a subtask to Versal-9B, watch it run, take direct control of the end effectors and hand control back. The authors tested 42 RoboDojo tasks with three layouts each.

| System | Completed | Mean time | Model calls per episode |
| --- | --- | --- | --- |
| Astra alone | 45/126 | 205.0 s | 40.3 |
| Astra with Versal | 51/126 | 146.6 s | 25.3 |

The team finished six more episodes in aggregate while calling Astra less often. How many individual starts improved or regressed remains unknown. The reported 54% share of steps under Versal comes from one rollout. The comparison changes delegation, monitoring and direct control together. It lacks a Versal-only arm on the same full tasks.

[Kairos 3.2](https://arxiv.org/html/2612.00978v1#S5.T8) asks the complementary question. With the executor fixed, adding a supervisor lifted reported RoboTwin success from 82.8% to 90.6%. A further change in candidate selection reached 91.3%. Neither study shows that the executor learned from interventions across deployments. Versal’s separate 4B adaptation used human corrections.

## Did the command change the action?

VersalScope tests a policy on its own. Tasks 47 and 48 share the same destination for a green block. One requires a direct push, the other a push with a cup held in the gripper. The final position alone cannot tell us whether the robot obeyed. The benchmark scores how the policy acted (IF) separately from physical success (SR).

We counted 360 atomic tasks on ARX and the same 120-task subset on each of Franka and Tianji. Three layouts per task give 1,800 jobs. The 47 recovery tasks supply an intermediate state and a corrective goal. The agent’s ability to notice trouble and choose a correction remains open.

The authors report that the best standalone result gave full IF credit for both instructions on just 2 of 93 paired ARX layouts. We could verify the job counts. We could not reconstruct the paired scores. At the pinned release the [summary function](https://github.com/LatentVerseTech/VersalScope/blob/f2fa3c882910900fd9763fee6685ed770fddd55a/versalscope/metrics.py#L167-L185) returned 5,000 for synthetic IF scores of 0 and 100. Their mean is 50. The original scoring logs are unavailable. This check concerns the public IF aggregation only.

An agent also needs to know when the policy will act without a usable goal. Across the same 200 [LIBERO-Goal starts](https://arxiv.org/html/2610.41609v1#S5.T3), GR00T N1.7 reached the newly requested goal 192 times. Given an impossible request it still reached some goal 146 times. Test both responses.

## Which intervention helped?

| Question | Evidence | What to keep fixed |
| --- | --- | --- |
| Did a correction help? | On [390 failures](https://arxiv.org/html/2610.21251v2#S3.T1), a new seed recovered 28.2%, a correction 12.8% and an inverted correction 11.8%. | All runs restarted. Cross the same set of seeds with every prompt before crediting the wording. |
| Can the next skill start here? | [RoboCombine](https://arxiv.org/html/2610.15425v1#S5.T2) supplied order and switch cues. Two-stage success was 2.63% over 380 trials. Training on a mix of ordinary and demonstration-derived starts reached 69/380. | Replay the actual handoff state with a fixed first skill. Training both stages can alter where the second one starts. |
| Can the agent redirect an action already in progress? | In the [ReSteer](https://arxiv.org/html/2603.17300v1#S3.T1) release, baseline and refined policies scored 97% and 92% at step zero, then 34% and 88% at step 25. | Report changes after motion begins separately. Record what happened to queued actions. |

[InSight](https://arxiv.org/pdf/2606.24884v2#page=6) measured 16/16 clean stops at intended primitive boundaries. In [DeRail](https://arxiv.org/html/2611.28803v1#A4.T14), after 25 actions toward a drawer, OpenVLA-OFT still opened it on 98% of unshifted trials after a request to stay still. These are different policies and tests. Finishing a primitive on cue gives no assurance of immediate cancellation.

## What should the simulator preserve?

A useful test starts at the moment the agent has a choice. Save the world state, the policy’s history, the random seed and any pending actions together. Replay the original command, a valid alternative and a cancellation. Score completion of each goal, prohibited contacts and motion after cancellation. Then let the supervisor choose freely on held-out episodes and count recoveries and regressions by start. That last comparison measures how much of the available control the agent actually uses.

[Study records](audit/callable/review.tsv) · [Earlier comparisons](audit/callable/peers.tsv) · [中文](callable-zh.md)
