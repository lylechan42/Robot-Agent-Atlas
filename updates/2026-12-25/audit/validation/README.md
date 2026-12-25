# Automated simulation checks · Scope and evidence

[Study map](https://lylechan42.github.io/Robot-Agent-Atlas/?rn-scope=verification&rn-priority=all) · [Reading note](../../verification.md) · [Decisions](review.tsv) · [Peer review](peers.tsv) · [Citation locators](citations.tsv)

The targeted search used public releases available by 25 December 2026, 11:30 UTC+8. Its baseline was [a767486](https://github.com/lylechan42/Robot-Agent-Atlas/tree/a7674864f77a30e9ee1f3af48a24ec5bcb1b2044). It found 18 studies, including Nanolize and 17 additional studies, plus one supporting implementation. The separate [Cardea review](../cardea/README.md) adds one paper and one implementation. All are backfills except the newly checked Code2Video implementation, dated by its repository revision. Some papers previously appeared in search lists without an independent evaluation.

**Scope.** Follow the chain from writing simulation code to checking its outputs, detecting failures of the judge itself and testing whether a correction changes the outcome. Most entries here study enabling methods or simulators. Coding agents can improve simulation software without demonstrating autonomous robot skill development. Numerical self-consistency alone cannot establish hardware fidelity.

## Priority decisions

- **S · SimuGuard.** The authors reproduce a trajectory up to the instant of intervention, localize the physical change, check unaffected controls and retest the policy after a solver repair. These controls change what evidence we should require before attributing failures to a policy. On RoboDojo the estimated weighted precision of the flags was only 29.9%. Automatic exclusion would introduce a different selection effect.
- **A · RoboCodeVerse, CAESR-Bench and SimAudit.** These supply distinct controls for deliberately broken and intact assets, responses to unseen inputs, and competing verdicts on the same execution. RoboCodeVerse bundles several changes in its main policy comparison. Its separate component removals test asset verification. CAESR scores different tasks across categories. SimAudit’s constructed defects establish specific errors without estimating their natural frequency.
- **B · 14 further studies.** Nanolize transfers a way to test the tests. GPUPhysBench checks numerical kernels. WorldSolver includes choosing the model itself. PhysCodeGym tests alternate interactions. PhysCodeBench separates portable execution from physics checks. SimReadyBench compares a reconstruction to an OpenUSD reference. Artisan, ArtiLogic and DiagGen cover demonstration yield, appliance state and deformation. Real2SimLab checks frozen reruns. PhysVideo, Text2Sim and ChronoAgentic cover distinct ways to evaluate pictures and motion. Faster and Better? tests the effect of changing benchmark assumptions on acceleration claims.

The [earlier comparisons](peers.tsv) cover 14 studies in this search, including four first rated earlier the same day. We keep these four comparisons in the audit and impact rationale so that the previously frozen full-review cohort stays unchanged. Across both topics there are 19 distinct prior studies, all retained. The Atlas now has 30 S, 165 A, 421 B and 162 C. The first three tiers exceed their reading budgets. The reasons above and in the review table identify the distinct intervention or unresolved comparison for each. All 26 new bibliographic edges have primary anchors. Related experiments use separate editorial links.

## Results worth checking

[SimuGuard replay](https://arxiv.org/html/2610.41857v2#A4.SS5) has several denominators. Section 4.3 gives 69 flagged episodes and 133 controls across two policies. Our [five-task LingBot-VA subset](contact-counts.txt) contains 59 flagged and 97 control episodes. The narrow intervention changed 216/260 into 227/260 after substituting flagged outcomes. A different intervention on all bodies through termination gives 239/260. Its file contains no corresponding broad controls. Neither is the separate 89 to 98 out of 100 closed-loop test. The five-model rank calculation has a tie and limited hardware coverage.

[RoboCodeVerse](https://arxiv.org/html/2612.10470v3#A2.SS5.p2.1) shows why checking against the intended design matters. Without comparison to the plan, only 20.0% of the shortened ranges were flagged. A simulator can correctly run the wrong specification. The 95.1% cross-engine agreement is conditional on the 528 interactions that passed MuJoCo across 130 assets. The downstream policy comparison used 196 versus 195 assets yielding training data across three training seeds.

[SimReadyBench](https://github.com/hcltech-robotics/simreadybench/blob/fae1b13d1b8bd5d3eafea76bee899fea478c9d8d/README.md#L151-L169) is distinct from RoboSimReady. The entry uses the dated, pinned leaderboard, including the number of measured attempts for each metric. The live page can change. [Nano Code2Video](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/nano-code2video/harness/docs/RESULTS.md#L242-L245) reports two attempts where the second candidate simulation used another 13–14 session minutes and changed neither choice. The optional report may finish after delivery or omit checks without a verdict. The paired software study and the later video code share a repository but have different evaluation targets.

## Coverage and reproduction

The [solver screen](screen-solv.tsv), [asset screen](screen-assets.tsv) and [verification screen](screen-verifier.tsv) record 42 checks, including repeated sources. We also searched for simulation-generated videos measured against physical state, code verification, contact and consistency of motion. The [other sources](sources.tsv) include the pinned implementation, result snapshots and public pages. We compared against existing IDs, titles, project names and search archives. Final grades appear in the decision table. A source in a screening sheet is not necessarily an accepted study.

We retained [RigidBench](https://arxiv.org/abs/2608.15555) as adjacent video-model evidence. [Moonlake](https://moonlakeai.com/blog/evaluating-3d-agent) describes functional probes with an ideal gripper. Its internal comparisons need accessible per-asset trials for independent review. The [OpenUSD agent methodology](https://github.com/NVIDIA-Omniverse/usd-content-agents/blob/main/agentic/docs/benchmarks.md) includes internal evaluation splits. We did not count these sources as additional independent results. The search is targeted, with incomplete coverage of software without papers and private validation protocols.

**Recounting the evidence.** L3 applies to source or individual records inspected. No training, third-party solver, rendering or robot trial was rerun. Copy the named public inputs locally and verify their digests. The first command uses both paper HTML files and the pinned leaderboard. The last command reads the four listed SimuGuard CSVs in its working directory.

```sh
python3 tables.py TABLE_INPUTS
python3 solver-counts.py gymtree.json gputree.json 2604.23580v2.html
python3 contact-counts.py
```

- [Cardea and Nanolize tables plus SimReadyBench](tables.py) · [Results](tables.txt) · [Cardea source manifest](../cardea/sources.tsv) · [Other inputs](sources.tsv)
- [Solver counts](solver-counts.py) · [Inputs](solver-inputs.tsv) · [Results](solver-counts.txt)
- [Contact counts](contact-counts.py) · [Inputs](sources.tsv) · [Results](contact-counts.txt)

Recommended reading starts with [SimuGuard](https://arxiv.org/html/2610.41857v2#S4.SS3), [RoboCodeVerse](https://arxiv.org/html/2612.10470v3#S4.T1) and [SimAudit](https://arxiv.org/html/2611.25179v1#S4.T2). The next test is to measure intact-copy rejection and fault sensitivity under a frozen judge, then repeat the downstream policy comparison on independent assets.
