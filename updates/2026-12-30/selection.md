# Can a better simulator pick the right policy?

A simulator can screen out poor policies and still struggle to choose among the finalists. In RS2R, recalibration raised the rank correlation with hardware from 0.30 to 0.84 on 172 versions of one performance. Among versions with fewer than 30 real errors, it was only 0.35.

[RS2R, Table 4](https://arxiv.org/html/2612.46234v1#S4.T4) · [Selection Regret](https://arxiv.org/html/2612.47170v1#A12.T35) · [Evidence and recounts](audit/evening/README.md)

## Freeze what the robot did

The public Human2Sim preview tracked five successive attempts on a piano. [Recursive Sim-to-Real](https://arxiv.org/html/2612.46234v1#S2.SS4) describes the development process. The agent alternates between improving a residual policy in simulation and improving the simulator against recordings from the robot. It can keep a movement fixed while changing the physics.

Two replays help diagnose errors. Drive the simulated mechanism with the measured joint positions to test contact and key response. Then drive it with the issued commands so errors in the actuator model can also appear. Some quantities come from probes and others are fitted. A fitted parameter can compensate for another error. Recheck the result of the whole motion.

| Question | Observation from the authors | What remains open |
| --- | --- | --- |
| Does calibration improve ranking? | Across 172 versions, correlation rose to 0.84. The calibrated simulator predicted 29 errors on average, against 37 on the robot. | Some recordings contributed to fitting. The panel measures agreement on that archive. |
| Can it distinguish finalists? | The accepted versions ranged from 13 real errors down to zero. The simulator predicted 19 or 20 throughout. | The best hardware version is difficult to distinguish in simulation. |
| Do the same failures recur? | A separate fit recovered 80 of 93 errors on the recording used for fitting and only one of 21 on the next version. | A new control program can expose a different physical error. |

The authors deploy a fixed simulated rollout on a repeatable instrument. They still make local corrections on hardware. The additional experiments justify raising the existing Human2Sim entry from C to B. They leave closed-loop transfer to changing objects and layouts open.

## Price the wrong choice

[Selection Regret](https://arxiv.org/html/2612.47170v1#S3.T1) asks how much success an evaluator sacrifices when it chooses a policy. We recomputed the choices from 2,518 ArmnetBench trials covering seven policies and 12 tasks. The reference is the strict on-site verdict. Five of eight video evaluators chose the reference winner. The other three gave up 12.5, 21.0 and 32.6 percentage points.

| Selection rule | Single-trial AUROC | Policy selected | Reference success |
| --- | --- | --- | --- |
| Prefer shorter recordings | 0.879 | GR00T N1.7 | 106/360 (29.4%) |
| Qwen2.5-VL-72B | 0.573 | π0.5 | 171/359 (47.6%) |
| RoboReward-4B | 0.667 | π0 | 126/359 (35.1%) |

The duration rule ranks a random success above a random failure more often than any of the eight video judges. Successful clips end at completion. Sorting by duration can exploit that convention. Its selected policy nevertheless gives up 18.2 points. These are recorded hardware videos, with independently sampled initial states across policies. The study offers a way to audit simulation choices. It did not evaluate a simulator.

## What to ask of a robotics sandbox

Keep the calibration runs, next revision and final hardware trials separate. Freeze the candidate pool, select a version using simulation alone, then measure its hardware success against the strongest tested alternative. Report the cost of the choice alongside the broad ranking and the result among finalists. If repeated hardware runs cannot distinguish the top two, report that uncertainty too.

First check what each result field means. In a [DM1-Flash archive](https://huggingface.co/datasets/TalentBoy/robolab-results-dm1-flash), 38 of 1,200 trials had full score with a false success flag. Another 47 were flagged successful below full score. These fields need separate interpretation. The disagreement alone cannot establish a physical error. [PRIORA](https://github.com/EchO-NN/PRIORA/blob/c368d9f85284b27631c21dc57ea2b28184819509/docs/results.md#L68-L102) illustrates another distinction. Action replay supplied progress after three falls. It added no new successful attempts.
