# Which parts of a robot task are worth simulating?

A robot deciding its next move may need just enough geometry to rule out a collision. A developer choosing a control parameter needs repeated trials from the same state. A team extending a physics engine needs independent evidence that a new solver captures the missing behavior.

24 December 2026 · [WorldRUA](https://arxiv.org/html/2612.38306v1#A3.T7) · [Litchi](https://arxiv.org/pdf/2612.38163v1#page=11) · [中文](rehearsal-zh.md) · [Source checks](audit/README.md)

## Rehearse until the next observation can change the decision

WorldRUA gives a robot-use agent a local geometric model of the workspace. Its [runtime](https://github.com/WURO-AI/WorldRUA/blob/d22db312b518f69ca1be5a09ffdde1f2ad89faa3/rsr/runtime/program.py#L27-L83) saves the internal state, rehearses the proposed program, then restores that state. A failure before the first look can block motion entirely. When a step depends on something the robot has yet to see, the robot can execute the verified part, get a fresh view and [check the next step again](https://github.com/WURO-AI/WorldRUA/blob/d22db312b518f69ca1be5a09ffdde1f2ad89faa3/rsr/runtime/steps.py#L12-L44).

In 500 RoboTwin 2.0 episodes with Opus 5.5, the authors classified 24,774 of 26,000 individual steps as feasible. Only 2,124 of 3,892 programs were feasible throughout. Of the remaining programs, 833 were infeasible, 188 undecided and 747 stopped during rehearsal. Those are program decisions. [The episode comparison](https://arxiv.org/html/2612.38306v1#S4.T2) reports 90.6% success and 8.0 minutes for WorldRUA versus 85.0% and 12.7 minutes for ORA. It compares complete systems.

The practical question is where the robot should pause to observe. A partial model can answer a clearance question, while a fresh view can settle whether a contact worked. Saving an internal model does not make a physical action reversible.

## Test the parameter, then the whole program

[Leap OS Preview](https://worldleap-ai.github.io/Leap-OS-Preview/#workflow) develops a controller offline. Its [routing code](https://github.com/worldleap-ai/Leap-OS-Preview/blob/3d3447b3f69a587eaf79cf39292a7933667f4272/code_policy/hang_mugs/V4R/rdskills/scripts/_hang_mugs_rl4.py#L12-L31) estimates the clearance between a lifted mug and a rack post. It takes a detour below 60 mm. The authors report replaying 645 saved lifts twice per setting.

| Rule | Cups hung after a saved lift |
| --- | --- |
| Always go straight | 89.4% |
| Detour below 45 mm | 95.7% |
| Detour below 60 mm | 95.7% |
| Detour below 75 mm | 95.9% |
| Always detour | 94.7% |

The team chose the middle of a relatively flat range. A small measurement error would have little effect on the reported rate, and unnecessary detours cost about 20 control steps. We checked the code and calibration notes. The individual sweep results were unavailable.

A complete episode also has to find and lift the mugs. We summed the three seeds in the [published task table](https://github.com/worldleap-ai/Leap-OS-Preview/blob/3d3447b3f69a587eaf79cf39292a7933667f4272/eval_result/RoboDojo/_summary.md#L35-L36). The frozen program completed 64/75 standard layouts and 50/75 randomized layouts. Dividing these rates by the conditional success rate would give a misleading estimate of grasp failures. The trials start in different states and count different events.

## Decide what carries over

[CoSiT](https://arxiv.org/html/2612.34071v1#S4.SS3) resets both physics and video history between attempts, while retaining an agent's record of strategies and recoveries. A fixed policy reads this record and live cameras on the robot. The [released table](https://github.com/cyw-3d/CoSiT/blob/92f778913119375b76ea012ac83f6d817b5c6e1d/results/real_robot.csv) has one physical run per task and condition.

| Source of the trial record | Action segments across four tasks | Active seconds |
| --- | --- | --- |
| None | 121 | 1,029.2 |
| CoSiT | 46 | 621.1 |
| GigaWorld | 198 | 1,512.2 |
| Ctrl-World | 262 | 1,743.2 |

Some records led to more work on hardware. [The timing notes](https://github.com/cyw-3d/CoSiT/blob/92f778913119375b76ea012ac83f6d817b5c6e1d/results/README.md) also show that only arm motion was counted for CoSiT on the bottle task. Dropping that task on both sides gives 856.1 seconds without a record and 531.0 with CoSiT, a **38.0%** reduction across three tasks. The authors report 39.7% across four. Both omit exploration and resets.

[KARD version two](https://arxiv.org/html/2612.01893v2#S6.T8) tests how to prepare a record. Review can discard a practice layout's coordinates and retain how to check a grasp. Across 24 matched cases, 17 finished with raw notes and 22 with reviewed skills. [RoboWeave](https://arxiv.org/html/2612.38929v1#S5.p7.1) adds another check. A rule accepted in development never fired on the held-out composite cases discussed by the authors. A change in score on those runs cannot establish the value of the rule.

## When the simulator itself needs work

[Litchi](https://arxiv.org/pdf/2612.38163v1#page=11) lets an agent add a missing physical mechanism to the solver library. Humans check the simulated response. Over successive groups of 25 tasks, the authors report **17/25, 8/25 and 6/25** needing a new solver. Tasks arrived in a particular order. In a separate comparison on seven related tasks, library access saved 5.2% of development time. The paper reports physical results for three tasks. The [release checklist](https://github.com/Litchi-AI/LitchiCore/blob/134e96ef778493974f64988050ba9e062bcb57ac/README.md#L22-L39) still marks the core implementations as pending.

[F4R](https://arxiv.org/html/2609.35575v3#S4.SS2) changes the distribution of practice after a physical failure. On new configurations of known failures, targeted randomization passed 72/80 physical trials versus 62/80 for broad randomization at matched budgets. The authors also checked whether simulation predicted the direction of change. It did so in 14 of 16 comparisons.

**What a robotics sandbox should record.** For live use, log which step triggered another observation and whether the verdict changed. For development, keep the saved state, the program revision and the full run from the beginning. For a solver change, keep calibration evidence separate from held-out physical trials. These records let a team ask which decisions improved and which earlier successes were lost.

[Earlier field note on TensorOrbit](../2026-12-23/orbit.md) · [Review changes](reassessments.tsv)
