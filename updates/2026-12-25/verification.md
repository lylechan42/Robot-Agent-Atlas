# How do we know a simulation test works?

A simulator can reward a broken asset, an incorrect verdict or a physical glitch. Each fault calls for a different experiment. Start by showing which flaw the test can detect, then ask whether fixing it changes robot behavior.

[Nanolize](https://arxiv.org/html/2612.10354v1#S2.SS4.p3.1) · [SimuGuard](https://arxiv.org/html/2610.41857v2#S4.SS3) · [Review and calculations](audit/validation/README.md)

## Test the test

Nanolize disables individual capabilities in the original code. If the tests still pass, the designer adds checks before freezing the suite. The author gets failure summaries while the verifier controls the tests. Two hidden cases, one expected to pass and one expected to fail, check the runner. Editing a verified file invalidates the verdict.

On nine Python repositories the rewrites cut source and configuration tokens by 45.3% on average and passed 715/715 checks. Goal mode saved 38.5% and passed 703/722. The suites differ and only Nanolize used the frozen checks to guide repairs. Seven of 14 additional projects dropped features by design. These are software results.

The stronger robotics comparison comes from [RoboCodeVerse](https://arxiv.org/html/2612.10470v3#S4.T1). The authors changed known-good assets and also retested unchanged copies.

| Intervention | Flagged |
| --- | --- |
| Turn the joint axis 90°, multiply moving mass by 40, add a 5 mm obstruction or cut travel to 0.2% | 100% for each |
| Fuse collision shapes into one convex hull | 31.7% |
| Deliver an exact copy again | 11.7% |

The verifier sometimes rejected an intact copy. That sets a baseline for interpreting failures. On 200 shared kitchen briefs, supplying simulation tools, rules, reports and structural review raised verified deliveries from 7.5% to 51.0%. [Training with all deliveries](https://arxiv.org/html/2612.10470v3#A6.SS13.p1.1) raised policy success from 47.6% to 51.9% on 279 kitchen tasks. The 95% interval for the gain was 0.2 to 8.5 points. The downstream gain was much smaller than the change in asset qualification.

## Hold the right thing fixed

**Check the verdict on one trajectory.** [SimAudit](https://arxiv.org/html/2611.25179v1#S4.T2) found 40 false credits and 21 false rejections across 49 tasks. These were constructed counterexamples. On 11 affected RoboDojo tasks with ten layouts each, the repaired judges raised VPP from 30.0% to 39.1% on the same continued runs. Policy order held. The [Epoch review](expansion.md) involved a different comparison in which task-specific reruns could change the order.

**Check the physics with a fixed action log.** SimuGuard first matched 69 replay prefixes bit for bit across two policies. For LingBot-VA we recounted 59 flagged episodes on five tasks. Limiting separation velocity on one body from 0.1 seconds before to 0.2 seconds after the anomaly rescued 21 of 40 failures and lost 10 of 19 successes. None of the 97 unflagged controls in this slice flipped. The policy could not react to the changed trajectory during replay.

**Run the policy again.** The authors repaired a collision threshold and ran [a separate closed-loop test](https://arxiv.org/html/2610.41857v2#S4.T5). LingBot-VA passed 89/100 on the released engine, 95/100 with an intermediate contact offset and 98/100 after repair. Recorded artifacts fell from 12 to zero. This is stronger evidence for fixing the simulator than for discarding every flagged trial.

## Check what the robot or viewer receives

The later [Nano Code2Video harness](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/nano-code2video/harness/docs/PROOF.md#L46-L115) compares integration rates, intervenes on inputs and checks the timing and magnitude of motion through Blender and rendered frames. Its extra proof is off by default and runs asynchronously. Delivery can finish first.

In [four runs](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/nano-code2video/harness/docs/LIMITATIONS.md#L74-L78), the measured distance between a glove and a handle was 0.00 mm. Reviewers still saw fingers that failed to wrap around the handle. The check measured the palm pad. To verify a grasp, test whether the object stays in hand under motion.

**A proposal for robotics sandboxes.** Preserve an intact case, a deliberately broken case and hidden controls for each consequential check. Record passed, failed, skipped and inconclusive separately. Bind acceptance to the tested asset, solver and judge revisions. Require an independent physical reference before drawing conclusions about real-world accuracy.

[All studies in this comparison](audit/validation/review.tsv) · [中文](verification-zh.md)
