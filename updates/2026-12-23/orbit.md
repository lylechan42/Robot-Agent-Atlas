# Can an agent debug robot code in a learned world?

TensorOrbit lets a coding agent try a robot program, inspect the consequences and change the program before it touches hardware. The most useful test for this kind of simulator is whether it leads a developer to keep the same changes that would work on the robot.

23 December 2026 · [TensorOrbit §3](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution) · [TensorAxiom §4](https://research.tensorworld.com/blog/tensoraxiom?lang=en#applications-industry-level-precision) · [中文](orbit-zh.md) · [Audit](audit/orbit/README.md)

## Two decisions happen at different times

**During a trial, the program decides how to move.** An image or video initializes a learned representation of the scene. Astra receives the goal and initial observation and writes a program. The program sends a short trajectory describing gripper position, orientation and opening over time. TensorOrbit predicts the resulting observations. The program can use them to decide whether to close, adjust or stop. [The demonstrations](https://research.tensorworld.com/blog/tensororbit?lang=en#fine-grained-action-control) show synchronized front and two wrist views. The authors describe an end-to-end model without an explicit reconstruction or numerical solver in this loop.

**Between trials, Astra decides what to rewrite.** It inspects the trace for the point where motion stopped having the intended effect. It can change an approach angle, perception threshold, success check or recovery branch, then try the resulting program. This is robot development by an agent (RDA). The deliverable is reusable perception, planning and control code. A robot-use agent (RUA) could call it later. The report does not specify how many model calls remain at deployment.

[Section 3.1](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-follow-the-learning-process) says a single trial can exceed 20 action chunks. A chunk is one exchange with the simulator. The report also describes more than 20 interactions in its broader discussion. Neither statement gives a per-task count of distinct program versions.

## What actually changed

The [zipper record](https://tensorworld-blog.cdn.bcebos.com/blog/_files/content/orbit/v1.0/3417cf210e1897f9cbb8f95e88b29367123e9326/assets/development-v27/zipper/console.json?v=183ddaf5f808) shows four excerpts. The first three carry a missed-grasp label. In the fourth, the arm checks that the slider moves relative to the bag before committing to a longer pull.

| Version | Change visible in the record | Evidence available to the developer |
| --- | --- | --- |
| 1 | Approach and close on the tab | The gripper moved away while the slider stayed put. |
| 2 | Align from the wrist view and bound the number of regrasp attempts | A new approach alone did not secure the tab. |
| 3 | Reopen, roll the wrist and realign | The displayed clip does not show a secure subsequent grasp. |
| 4 | Verify the grasp, brace the bag with the other arm and make a short test pull | Relative motion and separation of the zipper bands support continuing. |

The display shows observation and action calls, saved versions and a retained routine. These are clues to the development workflow. A callable simulator interface, full controller source and exact restore semantics remain undisclosed.

The [tissue record](https://tensorworld-blog.cdn.bcebos.com/blog/_files/content/orbit/v1.0/3417cf210e1897f9cbb8f95e88b29367123e9326/assets/development-v27/tissue/demo.json?v=de4f74e22005) shows why a developer also needs to check the evidence. One entry distinguishes a plan from an executed action. Another blocks transport until the bin has settled, the grasp has released and the other hand has cleared. A later check considers the projected paper outline because the pinch point can be inside the bin while the paper hangs outside. It caught an error in 27 samples on a prior observation. The record does not establish that the next execution used the fix.

The last replay shows the tissue staying inside after both hands withdraw. It uses a fixed recorded placement and withdrawal sequence, and the reviewer flags a thin, split rim around seconds 13–15. A run can satisfy the task criterion while leaving its contact dynamics in doubt. The [physical comparison index](https://tensorworld-blog.cdn.bcebos.com/blog/_files/content/orbit/v1.0/3417cf210e1897f9cbb8f95e88b29367123e9326/assets/development-v27/real-tests-data.json?v=59340d2ea01c) contains one earlier and one revised clip per task. The authors report the same starting pose and camera for each pair.

## What transferred to hardware

[TensorWorld's four-way comparison](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-compare-four-learning-conditions) uses GPT-6.2 Astra on ten tasks with ten layouts each. Each task shares a goal and success criterion across conditions. All success rates below refer to physical execution.

| How Astra worked | Development including setup | One physical run | Success |
| --- | --- | --- | --- |
| Decided online on the robot | No prior program | ~12 min | 97% |
| Developed in a reconstructed simulator | ~3.5 hours | ~3 min | 47% |
| Developed on the real robot | Days | ~3 min | 88% |
| Developed entirely in TensorOrbit | ~2 hours | ~3 min | 85% |

The cleanest comparison is between the two simulated development workflows. The reported gap is 38 percentage points. The authors describe the largest differences on deformable objects. The reconstructed baseline includes scene construction and tuning. Solver details, equal trial budgets, layout holdouts and paired outcomes are missing. The gap describes the workflows as tested.

All three prewritten programs ran in roughly three minutes. Crediting that time saving to TensorOrbit alone would miss the effect of doing development in advance. The online agent achieved the highest success. The physical development estimate covers one person and robot across ten tasks. Both virtual environments allow tasks to run in parallel. These numbers do not establish how many deployments recover the development cost.

The [30-task gallery](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-inspect-successes-and-failures) is separate. More than 100 agents reportedly explored in parallel and shared findings on a task. The authors also describe [two arms absent from training](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-cross-embodiment). Astra wrote separate programs for UR and Tianji using the same world model. Neither demonstration establishes that the developer improved at solving later tasks. That would require a fresh task comparison with and without retained experience.

## Where TensorAxiom fits

TensorWorld [identifies TensorAxiom as a foundation for TensorOrbit](https://research.tensorworld.com/blog/tensoraxiom?lang=en#shared-research-agenda). The public description leaves open whether this happens during training, inference or both. There is no published component comparison connecting TensorAxiom to the 85% result.

[TensorAxiom](https://research.tensorworld.com/blog/tensoraxiom?lang=en#prompting-tensoraxiom) combines mesh geometry, physical conditions at points and a learned token for a governing mechanism. The team reports pretraining on over 100 million examples covering eight families of equations and over a million geometries. It fine-tunes the common model separately for each downstream task.

We recomputed the [30 published comparisons](https://research.tensorworld.com/blog/tensoraxiom?lang=en#applications-industry-level-precision) across 12 domains. TensorAxiom has the lowest relative L2 error in every row. Taking the percentage reduction against training from scratch within each row and then the median gives **39.3%**. The two robotics rows make the scope clear.

| Predicted quantity | Scratch | GeoPT | TensorAxiom |
| --- | --- | --- | --- |
| PET-Grasp, bottle stress | 0.1192 | 0.0832 | 0.0626 |
| RoboCFD-4D, velocity over the first three frames | 0.1176 | 0.1128 | 0.0949 |

These results leave open whether an object slips or a policy recovers. In [the separate design experiment](https://research.tensorworld.com/blog/tensoraxiom?lang=en#closed-loop-ai-designer), Astra selects which geometry to change. An optimizer proposes shapes and reads objectives derived from predicted fields. Astra periodically reviews the design and updates the CAD program. Ten optimizations started from existing CAD models, and three cases also had physical prototypes. Here the revised artifact is the part geometry.

## How to test the value of the feedback

**Let the developer run a diagnostic experiment.** [RoboAuto](https://arxiv.org/html/2610.36533v1#A2.T9) lets an agent write a short probe, such as a test lift, separately from the program it will ship. Every probe costs a trial. In LIBERO-PRO Long, the frozen programs scored 73.4% against 30.8% for ASPIRE. This comparison includes several changes. To isolate the probe, grant both developers the same budget and vary only that permission.

**Control for another chance.** In [a code retry study](https://arxiv.org/html/2611.06863v1#S4.T2), five retries recovered 68.3% of 252 failures without guidance, 85.3% with failure-specific guidance and 86.1% with a fixed task hint. These two tasks offer state access. A fair follow-up would hold hints, retries and inference budgets constant, then compare relevant, shuffled and withheld traces.

**Test the decision to keep a change.** [TwinTrial](https://arxiv.org/html/2612.26425v1#S4.T3) found that five other learned simulators agreed with individual physical outcomes only 47.5–52.3% of the time in closed loop. Repeated hardware trials agreed 71.4% of the time. [Rehearsal](https://arxiv.org/html/2612.34257v1#S6.T3) found that a better predictor on four metrics produced a weaker trained policy, 50.72% versus 54.08%. Neither study tested TensorOrbit.

Our proposed experiment freezes a parent program and a revision. Run both from matched unseen starts in each environment and repeat on hardware. Record which failures become successes, which successes disappear and which simulated transitions look invalid. Use independent physical checks. The key outcome is how often a change selected in simulation helps on hardware, alongside how many good changes the simulator would reject.

Existing reset, rollout and scoring tools can do much of this work. The extra requirement is a trace that links each development decision to its input evidence, executed version and independent retest. Keep diagnostic trials separate from demonstrations used for training. Preserve both successes and failures so that future developers can check the same claim.
