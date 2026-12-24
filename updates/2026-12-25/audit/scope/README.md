# What changed in the full collection review

This section records the [705-study release](https://github.com/lylechan42/Robot-Agent-Atlas/tree/c56f27aca7846b0c05036a0ec9ed2c6b2843559c). The [subsequent 44-resource review](../independent/README.md) resolved the candidates below and added 34 studies.

[217 priority changes](changes.tsv) · [705 decisions in English and Chinese](../../reassessments.tsv) · [Source checks](sources.tsv) · [266 resource assessments](resources.tsv) · [OpenSauce](../../opensauce.md)

The 25 December 2026 review used the [previous release](https://github.com/lylechan42/Robot-Agent-Atlas/tree/a6ee2859791f40a7515885067551082e62500b31) as its starting point. We reassessed all 705 papers and technical reports already in the collection. The set of papers, 266 resource nodes, citations, embeddings and eight research communities are unchanged.

**The central question was what decision would change after reading the work.** A result can matter because it changes how a robot acts, how a developer builds a skill, or what experience survives the next deployment. We also looked for evidence that changes how to construct a simulation, choose training data or accept a result. One study can answer several of these questions.

## Decisions

| Previous priority | Now S | Now A | Now B | Now C | Previous total |
| --- | ---: | ---: | ---: | ---: | ---: |
| S | 23 | 11 | 0 | 0 | 34 |
| A | 5 | 99 | 67 | 0 | 171 |
| B | 0 | 28 | 225 | 18 | 271 |
| C | 0 | 8 | 80 | 141 | 229 |
| Current total | 28 | 146 | 372 | 159 | 705 |

121 moved up, 96 moved down and 488 stayed at their previous priority. The default map now has 174 studies. Of the original 205, 67 move out and 36 enter. Changes within S and A do not affect membership of that view.

S points to a research choice that could change direction. A preserves a key method, control or counterexample needed for a particular decision. B has a narrower use such as reproducing an interface, scheduling a test or interpreting a failure. C provides context or an example. A small study can identify a decisive failure mode. A large study can leave the central comparison unresolved.

### Five new S priorities

| Work | What it changes | Limit on the inference |
| --- | --- | --- |
| [Emelia](https://arxiv.org/html/2612.16207v1#S4.SS2) | Process checks barely change training-engine success, 76.7% to 77.9%, but change cross-engine success from 40.7% to 74.1%. Validate the movement used to expand a skill library. | The second engine is MuJoCo. Human labels calibrate the checks. |
| [Predictive Code Worlds](https://arxiv.org/pdf/2611.36808v1#page=8) | Inject faults into the agent's own checks. After disruption of a confirmed subgoal, the same programs score 14% with predictions off and 29% with them on. A separate baseline scores 11%. | Recovery re-executes subgoals. Most disturbed episodes still fail. |
| [RDUA](https://arxiv.org/html/2612.30328v1#S4.T2) | With an hour, up to 100 simulations and eight bodies per suite, joint morphology and control search reaches 60.38% versus 36.18% with an extendable base. Robot design becomes a decision for the agent. | Deterministic simulation and privileged workspace access. Assembly alone leaves physical performance open. |
| [TwinTrial](https://arxiv.org/html/2612.26425v1#S4.T3) | Before trusting a model with the diagnosis of one failure, compare individual outcomes. Five closed-loop models agree with hardware on 47.5–52.3% of trials. Physical repeats agree 71.4% of the time. | Video judging also contributes error. These results do not test every learned simulator. |
| [World-model RL](https://arxiv.org/pdf/2612.35592v2#page=30) | Agents help construct tasks for training inside a world model. Hardware successes rise from 474 to 806 out of 1,140. Scaling from 256 to 1,024 training tasks still produces 41 task regressions alongside 65 gains and 122 ties. | Total training exposure also increases. Each physical task repeats a fixed start. |

For a short reading route, start with Predictive Code Worlds for testing checks, Emelia for data generation and TwinTrial for evaluation fidelity.

### Why the boundary moved

- **Runtime and development.** X-Harness stays S because it changes how to allocate decisions between development and execution across models. PyRUA-Coder moves to A. The matched reasoning annotation ablation answers a narrower question about what to keep in training traces.
- **Reuse and improvement.** Robota-RSI moves to A. Its paired wins and regressions are measured during development. TouchICL stays S because the same held-out scenarios reveal how successive frozen releases lose initial gains. [OpenSauce](../../opensauce.md) moves from B/L2 to A/L3. It changes the comparator for skill sharing. A task-specific reference can help even when reusing a general reference widely hurts. Prospective selection remains open.
- **Overlooked comparisons.** Kinex and Skill2Real move from C to A. A frozen library used by four new executors tests portability. Holding the executor and interface fixed while adding task composition tests what the library must contain. GigaEvo also moves from C to A because a reset in a familiar kitchen exposes substantial development overfitting even before considering any new kitchen.
- **Generating data.** AgenticTask moves to A for the difference between a constructed task and an observed complete execution. FOCUS remains A for student observability. The smoothness audit moves to B because its comparison uses a mixed pool with many failed demonstrations. Extrapolating to curation of successful demonstrations would change the question.
- **Simulation and evaluation.** Demo2Eval moves to A. Only one of five within-task policy rankings changes. TensorOrbit also moves to A. Its hardware comparison is valuable, with incomplete trial budgets and revision histories. Neither settles whether a specific failure will recur on hardware. RoboRAS stays A because mapping measured calibration errors into simulator controls has a physical comparison against manual randomization. FlashCUA moves to C for robotics. Its desktop timings remain useful context.

The reading guides of 20 S, 60 A and 150 B are exceeded by 8, 86 and 222. We kept separate comparisons when replacing one with another would change the object being tested, the feedback available, the trial budget or the acceptance criterion. The B set is a reference collection. It need not be read sequentially. Every row in the [review export](../../paper-reviews.tsv) identifies a comparison, an evidence boundary and a next test.

## Evidence coverage

The review covers the collection as of the starting release. The primary file checks ran on 25 December 2026 between 02:18 and 02:34 UTC+8 using previously retrieved public material and targeted source retrieval. It was a reassessment of existing entries, with no new search intake. Each priority was judged from the recorded method, experimental comparison, result and limitation. The [source table](sources.tsv) separates the editorial decision from a file check.

- 327 source files were checked against the recorded digest and for the presence of the cited HTML anchor or PDF page. This covers all 217 changes, all 34 former S entries and all five new S entries. A file check alone does not establish the claim. Selected methods, tables and code were inspected again. The other 378 decisions use the existing review record. This was not a new cover-to-cover reading of 705 full texts.
- 323 files match the recorded digest. For the 217 changes, 215 match. [ENPIRE](https://arxiv.org/html/2606.19980v2#S3.SS3) still reports the Push-T time comparison and [FlashCUA](https://cmu-l3.github.io/blog/2026/flashcua/#results-cuaspeedrun) still reports the target and OSWorld measurements. Two unchanged priorities, [Recova](https://arxiv.org/html/2610.01178v1#S4.SS2.SSS0.Px2.p1.1) and [COAP](https://arxiv.org/html/2610.12369v1#S4.SS2.p1.1), also returned different bytes. The relevant results remain visible. We preserve the original digests and leave the cause of the differences open.
- Verification depth changes only for OpenSauce. The new distribution is 1 L1, 640 L2 and 64 L3. The L1 project remains limited to its published overview. The four digest differences add no verification credit.
- [HardwareRSI, Fig. 5](https://arxiv.org/html/2611.39816v1#S4.F5) measures the reduction in control steps to the shortest successful attempt. [Native-RUA, Appendix C.1](https://arxiv.org/html/2612.28879v1#A3.SS1) preserves a namespace across turns within the task. We corrected these descriptions without changing either priority. Kinex now identifies [the cross-model test](https://arxiv.org/html/2612.12448v1#S5.SS3) separately from timing on the YAM robot.

### Resources and open questions

Of 266 resources, 133 are companions, 89 provide context and 44 deserve screening for independent results. The [resource table](resources.tsv) contains one judgment per item. Its disposition describes the resource's evidential role, while attached_to preserves any existing ledger parent. The review uses the recorded releases and selected material checks. The links are not a fresh availability test of all 266 sites.

Three candidates worth following are [BiGym 2.0](https://arxiv.org/abs/2610.07594), whose paper ID is absent despite the [code entry](https://github.com/swirl-uk/BiGym2/blob/b46d0903c64c1aca48ff61cc5d8876e285144b38/README.md), [Ultrafast-Embodied](https://github.com/ultrafast-embodied/ultrafast-embodied/tree/582229304b28c576f6187780c3dbcff95a3f6b34), whose engine evidence goes beyond the parent model, and [PhyDive](https://github.com/manifoldai-research/phydive/blob/8551edd75aa12a87ed38c430ea9a94b87b83fe90/index.html#L137-L154), whose submission deadlines differ across systems. They retain their current resource status pending an independent study review.

### Replaying the decisions

The full collection trigger `@scope` includes 662 previously rated works and 43 already admitted earlier on 25 December. The 25 earlier reassessments keep their original evidence and triggers in the same dated records. The total is 375 earlier events plus 705 current events. Thirteen changes to same-day intake appear as `regrade` rows in the [append-only ledger](../../../../data/decisions.tsv). The 43 original adoptions are still available.

For the OpenSauce review, [recount.py](recount.py) accepts a local copy of [the v2 HTML](https://arxiv.org/html/2612.17072v2) and uses lxml. Compare its output with [results.txt](results.txt). For [verify_packages.py](verify_packages.py), save the [published index](https://robot-opensauce.com/downloads/environment/mcp/index.json) as `mcps.json` beside the eight V1.0 archives named by environment ID, such as `libero.zip`. Pass that directory as the sole argument. [The output](environment-check.tsv) verifies hashes and summarizes author validation flags. No external code is imported, and no independent robot rollout is claimed.
