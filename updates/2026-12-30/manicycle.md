# When has a robot policy earned an update?

ManiCycle’s second update improved eight tasks and left nine unchanged. Yet three previously successful starts failed. The task averages hide those regressions. A robotics sandbox should keep the evidence needed to decide whether to replace the deployed policy.

[ManiCycle](https://manicycle.github.io/) · [Paper, Table II](https://arxiv.org/html/2612.30834v1#S3.T2) · [Reference implementation](https://github.com/ManiCycle/manicycle/tree/bd2883fabaedbfe1494b80d0cd221204861a1335) · [Recounts and code checks](audit/manicycle/README.md)

## The unit of work is a policy revision

A coding agent develops the task and reset programs, collects successful demonstrations with usable recordings and trains an ACT policy. After a failure, it compares the rollout with nearby successes and decides what to try. A new pose may call for a corrective demonstration. A repeatable late release may justify changing the action head. It can try both from one frozen parent and keep the parent if neither helps.

That is a Robot-Dev Agent at work. The student controls the robot during evaluation. Accepted weights and demonstrations carry over to the next round. The study shows that the policy improves across rounds. It does not establish that the method of choosing repairs improves too.

In the [released reference loop](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/manicycle/agent/cycle.py#L94-L168), the caller supplies the diagnosis. With identical trial records, changing two flags in our offline test routed the same failure to corrective training, weight editing or both. The release gives us a way to test the decisions that follow a diagnosis. The original agent sessions would be needed to evaluate how it reached those diagnoses.

## What was actually measured?

We combined the published per-task percentages with the [start counts in the release](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/simulation/configs/libero_tasks.json#L25-L43). The authors selected checkpoints on development starts, froze them and tested on the same 372 starts across 17 LIBERO tasks.

| Policy | Successful starts | Success |
| --- | --- | --- |
| Initial ACT | 240 | 64.52% |
| Extra demonstrations from random starts | 276 | 74.19% |
| First update | 296 | 79.57% |
| Second update | 315 | 84.68% |

The final policy solved 39 more starts than random augmentation. Across the final two versions, 293 starts succeeded under both, 22 improved, three regressed and 54 failed under both. The authors report the 22 and three in [Section IV-C](https://arxiv.org/html/2612.30834v1#S4.SS3.SSS0.Px3.p1.1). We derived the other cells from the totals. Public aggregate rates cannot identify which starts changed.

The hardware study uses another protocol. Across 13 paired xArm starts per task, cup handover rose from 2 to 10 successes and bowl placement from 9 to 11. The SO-101 coin tests use separate batches. The 60-demonstration update combines fine-tuning and editing. Neither the hardware tests nor the main table separates the value of choosing a route from the value of the repairs themselves.

## Three checks a sandbox can perform

We ran all 17 upstream offline tests and [additional synthetic probes](audit/manicycle/interfaces.txt) on the pinned code. These probes exercise the reference interfaces. They do not reproduce the authors’ robot experiments.

**Did an edit change the command?** We shifted the predicted jaw opening from 50 to 65 mm. The linear replay check passed. With the jaw currently at 20 mm the LIBERO converter clipped both commands to −1. With the jaw at 55 mm the commands differed, +0.5 and −1. Store the requested target, the command after conversion and the observed motion separately. Only the first two were tested here.

**Did each candidate run the same cases?** We passed two starts to the [selection helper](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/manicycle/eval/protocol.py#L72-L146). One repair and one regression kept the parent. Removing the regression record caused the helper to select the edit on the remaining shared start. The [LIBERO driver](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/simulation/evaluate_act.py#L143-L164) passes the same schedule to both policies. There is no evidence of a missing trial in the paper. Check completeness before using this helper with distributed workers.

**Did success last?** The LIBERO rule counts a hit within 600 steps. In [a supplementary S08 trial](https://arxiv.org/html/2612.30834v1#A1.F12), the predicate first held at step 501, held intermittently through 508 and was false at 600. This example was excluded from the main table. Log the first hit, the duration of success and the final state so a later review can apply the intended criterion.

## Where simulation adds value

| Area | Existing capability | What the development loop adds |
| --- | --- | --- |
| Sim Infra | Run a controller, vary the layout, reset the scene | Restore the physical state and relevant controller history. Verify drift after settling. Check task execution and return to the next valid start separately. |
| SDG | Record expert trajectories and train a student | Link every correction to the failed version, first deviation and intervention time. Retest the student without the teacher. |
| Evaluation | Score closed-loop success | Freeze a parent, rerun it unchanged, compare both candidates on a complete development schedule and reserve hidden starts for a final check. |

The [workstation twin](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/manicycle/twin/screening.py#L77-L170) checks sampled geometry. In our synthetic test it accepted two clear endpoints and rejected the same segment when a midpoint inside an obstacle was supplied. Use that screen to reject obvious motion problems. Contacts, successful manipulation and the next reset still need separate checks. A simulator can restore saved state directly. A robot that moves its arm back may leave the object elsewhere.

## The counterexamples worth reading

- [WeightSmith](https://arxiv.org/html/2611.11894v1#S4.T1) removed 19 of 21 premature releases in action-head replay. On 64 held-out starts, five successes became zero. An edit in the vision-language model reached 55. In a separate stacking test, unchanged weights gained 17 successes and lost 20 on a rerun. The rerun measures noise in that setup only.
- [TILDE](https://arxiv.org/html/2610.25376v2#S4.T8) moved teacher takeover 50 steps earlier. The teacher finished 106 of 136 flagged trials instead of 75. With 50 episodes sampled per strategy for distillation, student success fell from 80.8% to 75.8%.
- [SimDAgger](https://github.com/ClubbedBHS/SimDAgger/blob/55bbb5c0a8d2aac4d5dbe340a0a2400fc5e9d58e/script/smarter_dagger_collect.py#L786-L909) checks drift after a restore. [Rewind-IL](https://arxiv.org/html/2604.16683v2#S4.T2) provides a hardware comparison where the arm can retrace its motion but the object cannot be restored by loading a snapshot.

## Why B/L3?

ManiCycle is a useful reference for connecting these checks. [ALTER](https://arxiv.org/html/2612.16706v1#S4.T2) measures new and retained skills across four independent sessions. [Cléo](https://arxiv.org/html/2612.07934v1#S4.F7.sf2) follows physical failures back into simulator and training changes. Both remain first reads for their questions.

The experiment most likely to change the rating would fix the parent, observations, interaction budget and compute. Compare editing alone, targeted demonstrations alone and the agent’s choice across independent development runs. Test each selected policy on the same hidden starts against repeated parent runs. This would tell us when it pays to delegate the decision.
