# What should survive the next action?

Eric Li’s Pantheon demos raise a question for anyone building a robotics sandbox. After a simulated cloth wipes a spill, can a robot use the water it picked up in its next action? The clips show a visual change. Testing whether the change persists takes a second experiment.

[Table scene](https://x.com/ericli_/status/2130737962032017731) · [Server room](https://x.com/ericli_/status/2131808004307886342) · [Lab](https://x.com/ericli_/status/2135032958772015216) · [Source audit](audit/creation/README.md)

## What the author disclosed

| Date in 2026 | Report | Evidence boundary |
|---|---|---|
| 9 Dec | A morning with Opus to make a dining scene in Blender. | This is the only post that specifies Blender. |
| 12 Dec | Two days developing the pipeline and about one day on the server room, using Opus 5.5 Medium and Astra 6.3 for finishing. | The [author’s reply](https://x.com/ericli_/status/2131808096720998585) acknowledges a mismatch between the motherboard and the surrounding racks. No target scan or reconstruction error is provided. |
| 21 Dec | Li says a policy drives the arm, with MuJoCo and custom solvers computing the resulting states. The team plans to use it for online RL. | The posts leave the solver implementation, model’s share of the work, policy observation stream and training outcomes open. |

Pantheon quoted the [server room](https://x.com/PantheonInc/status/2131815274399899910) and the [lab](https://x.com/PantheonInc/status/2135038192470327535). We group the posts as one demonstration series under a descriptive title. The team quotes supply attribution. They do not supply additional experiments.

## One useful test for the lab scene

In the lab clip the wiping material changes color as the visible spill shrinks around 1:15–1:45. A sponge deforms and drips around 1:55–2:05. These shots show what to measure. They do not establish a shared water balance between the two shots.

**Proposed experiment.** Start with measured dry, partly wet and saturated sponges. Vary compression at each starting condition. Measure water left on the surface, water retained by the tool and water collected on release. Save a snapshot after uptake, then repeat the squeeze with different compression. Compare with measured hardware curves. Check that a reset clears the water state and an adjacent simulated world remains unchanged. A controller should see only the sensors it could use on the robot.

[Alloy](https://github.com/argonrobotics-ai/alloy/blob/2dd548c9bcbac5b42f0783c1352ccef47faa096d/alloy/coupling/liquid_cloth_absorb.py#L2-L22) exposes one part of that problem. Its opt-in cloth model transfers particle mass to vertices, with a capacity, an uptake rate and optional wicking. It models cloth uptake. Predicting how much liquid a compressed sponge expels needs its own measurements. [CoDimRecon](https://arxiv.org/html/2609.36024v3#S4.F5.fig3) offers an instructive control. One second after the same gripper motion released a sheet, the elastic rerun retained a fold of 4.48° and the plastic model retained 114.97°. Both passed the basic physical checks.

## Who created the behavior?

[Litchi](https://arxiv.org/pdf/2612.38163v2#page=11) tests what changes when an agent may extend a solver. [Alloy](https://arxiv.org/html/2611.16312v1#S4.T2) tests whether an agent can use a supplied engine to author a task and train a policy. The supplied pouring task reached 118/128 and a different agent-written task reached 256/256. Each setup had one training run, with different tasks and budgets.

In a separate audit of a later Alloy release, seven of ten marker points inside the bowl’s horizontal radius passed the E15 pouring endpoint checks both 2 cm and 50 cm above the reference plane. This is a synthetic test of a single [helper](https://github.com/argonrobotics-ai/alloy/blob/2dd548c9bcbac5b42f0783c1352ccef47faa096d/bench/newenv/checkers/cup_pour.py#L58-L70). The paper used a different 75% criterion. We did not reproduce a pour or rerate its trials.

[Steel](https://github.com/skild-ai/steel/blob/6386f2a0fb0006b2998a05e890b7140f75b079de/agents/workflows/validate-a-solver-change/README.md) records regressions between revisions. [NVIDIA’s physics workflow](https://github.com/NVIDIA-Omniverse/usd-content-agents/blob/0709377ed35fb066361a0d6735d21984b885fe36/agentic/examples/physics/tire-bounce/README.md) binds the selected asset to a particular parameter sweep. [Nano Code2Video](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/nano-code2video/harness/docs/PROOF.md) compares simulated state with motion in the final frames. Each check leaves a separate question about physical calibration.

[What happens when a policy uses the generated world?](worlds.md) · [Local checker probes](audit/creation/checks_source.txt)
