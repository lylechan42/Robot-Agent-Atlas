# Simulator mixtures, feedback and repeated trials

[Research map](https://lylechan42.github.io/Robot-Agent-Atlas/?rn-scope=2026-12-26&rn-priority=all) · [Field note](../mixture.md) · [Individual reviews](review.tsv) · [Changes to the graph](../mapping.tsv)

This update covers material available by 26 December 2026 at 22:30 UTC+8. The baseline is [a45f7ab](https://github.com/lylechan42/Robot-Agent-Atlas/tree/a45f7ab9b035da398a07af47746a28caefcc169d), after the 25 December review of agent-callable policies. We looked for evidence about when simulation changes a learning result, when feedback should change the next action and which improvements survive a new test.

## What changed

- 26 independent additions, including 18 papers first submitted on 24 December and absent from the preceding broad feed, five public project studies and three earlier studies. QuickGameBench, TrustIntervene and SimSure are backfills. Submission date, first indexing and the date of this review can differ.
- Two accompanying records document the RUA-R1 training buffer and the RPent evaluation schedule. We attached them to RUA-R1. OpenETA-RL has its own training objective, evaluation schedule and reported experiments. It received a separate review from η₀. Five projects use repository evidence without requiring an arXiv paper.
- Three existing entries have updated sources, with the original IDs preserved. Across [46 reassessments](peers.tsv) all priorities stand. [93 new citations](citations.tsv) have source locations. Editorial comparisons are separately labeled.
- The new studies carry one S, 17 A and eight B priorities. We read 18 to L2 and checked source code or individual records for eight at L3. The collection now has 830 studies, 278 resources and 2,415 citations. The reading budgets are exceeded by 11 S, 137 A and 290 B studies. RUA-R1 warrants a new S because changing the training environment mixture can alter transfer at equal accepted updates and raises a scheduling question for the simulator. PEAR tests a different intervention on the instruction. The new A studies isolate individual mechanisms, including interruption timing, routing and asset readiness. B retains narrow comparisons, prototypes and counterexamples. The individual records state which prior result each complements and what would change the assessment.

## Three readings

1. [RUA-R1, §5.3](https://arxiv.org/html/2612.41437v1#S5.T4) compares training with one and two simulators at the same 65 updates. The budget fixes retained groups. It leaves the cost of collecting them open.
2. [RUA-Forget](https://arxiv.org/html/2612.41181v1#S2.T1) holds 131 histories fixed. Clearing the conversation raises success from 24 to 82 after a slip and lowers it from 113 to 58 if the grasp holds. Averaging over both states hides the sign change. This is a within-episode intervention.
3. [Auriga-Atom](https://arxiv.org/html/2612.40608v1#S6.SS3.SSS0.Px1.p1.1) distinguishes giving a planner access to a policy from letting that policy execute physical steps. Paired results reveal both gains and regressions. Assignment to the two routing groups was not randomized.

Two independent checks also change how we read deployment claims. For GroundedRUA the released episodes yield 212 successes in 300 runs. Only 55 of 100 tasks succeeded in all three instances. For FlowRUA the replay holds decisions and delays fixed. All 45 early holds succeeded and the controller rejected all 90 later requests across two conditions. This diagnoses a timing window in that controller. It does not measure unconstrained speech understanding or hardware stopping latency.

## What the public schedules establish

We checked the [RLinf two-environment recipe](https://github.com/RLinf/RLinf/blob/d45c347e64c23febb91e6d3eb2de691830ae704f/examples/agent/rpent/config/ablations/train_qwen3.8_27b_rpent_async_grpo_stage1_2env_libero_robodojo2_rua_r1_128gpu.yaml#L29-L56) and [buffer logic](https://github.com/RLinf/RLinf/blob/d45c347e64c23febb91e6d3eb2de691830ae704f/rlinf/workers/rollout_buffer/rollout_buffer_worker.py#L979-L1049). The minimum contributions are 64 LIBERO and 38 RoboDojo groups. These are lower bounds for admission. Candidate sampling is 120 and 40 groups. The 63.8% LIBERO share comes from the paper. The configuration alone cannot reproduce the realized batch mixture. Training defaults to 40 turns with overrides for RoboDojo (60) and RoboPaint (80). The comparative timing study uses a common 100-turn cap.

All nine RPent files match the checksums in the [pinned manifest](https://github.com/RLinf/RPent/blob/d24dc9436b0fabf9da43eaa8e64d0a40086e55f8/robots/rl/eval/benchmarks/tier1/manifest.json#L1-L35). The roster has 2,465 scheduled episodes and one identified upstream invalid case in RoboTwin. The [paper calls standard LIBERO in-domain](https://arxiv.org/html/2612.41437v1#A3.I1.i1.p1.1). Its evaluation uses states 40–44 and its training table lists 0–49. The manifest reports zero overlap against named split files, and also describes earlier pools spanning all 50 states. The [builder](https://github.com/RLinf/RPent/blob/d24dc9436b0fabf9da43eaa8e64d0a40086e55f8/robots/rl/eval/benchmarks/tier1/build_tier1_benchmarks.py#L336-L366) checks standard training files when present. The pinned repository lacks those training lists. The numerical range test cannot establish actual exposure. The 780 LIBERO-PRO episodes use a separate set of perturbations.

[OpenETA-RL](https://github.com/OpenMOSS/OpenETA-RL/blob/647b6a352e55d4738d49c648504e3c6b23d4b5e5/eta_rl/eval/control_v1_plan.py#L250-L289) expands distinct seeds and repeated seeds differently. Full-Bench supplies 2,190 variant-seed pairs. OOD-72 requests 576 episodes but supplies 72 distinct pairs. The rosters do not contain all the published result cells or an execution log. We did not infer a head-to-head score against RUA-R1.

## Source revisions

- [RoboRAS v3](https://arxiv.org/html/2612.12589v3#S3.SS2) adds one author in the extracted text comparison with v2. No numerical change was found in the calibration method or the transfer tables. The earlier [implementation check](../../2026-12-23/audit/roboras/README.md) still applies.
- [LoopRUA](https://arxiv.org/html/2612.40549v1#S5.SS4.p4.1) now has an arXiv version of the earlier challenge report. It confirms seven rejected changes out of 15, including five favored by cheaper preliminary tests. The published program remains simulation-only.
- [SkydivetoLab](https://arxiv.org/html/2612.40507v1#S3.T2) now links the paper to the prior paired trial data. The 108 interface trials partially overlap the larger study. The instrument tests are separate.
- [VersalScope](https://github.com/LatentVerseTech/VersalScope/commit/07d7b5608) added a report link. The public metrics file has the same Git blob as the preceding [IF check](../../2026-12-25/audit/callable/README.md). No new score was inferred.

## Recount files

[Input inventory](sources.tsv) gives public links, filenames and file digests. Supply raw content in the named directories. No raw episode logs or third-party packages are included. Use Python 3.11 or later. The GroundedRUA count also needs PyArrow. The checks read data and source text. We did not train or execute the policies, run the physics demonstrations or repeat hardware experiments.

| Script | Inputs, in order | Recorded output |
| --- | --- | --- |
| [schedule.py](schedule.py) | RPent directory of manifest and nine JSONL files, then OpenETA-RL directory of two rosters | [Episode counts](schedule.txt) |
| [grounded.py](grounded.py) | GroundedRUA episodes.parquet | [Three instances per task](grounded.txt) |
| [flow.py](flow.py) | Directory of interruptions.csv and outcomes.csv | [Timing and outcomes](flow.txt) |
| [development.py](development.py) | Directory of versioned STARS*, SCTC and Obs2Act HTML files | [Repairs and regressions](development.txt) |
| [projects.py](projects.py) | Directory of closed.json, episodes.json and robodojo.md | [Memory and evaluation results](projects.txt) |
| [litchi.py](litchi.py) | Recursive GitHub tree saved as coretree.json | [Demo registration count](litchi.txt) |

## Search boundaries

The [query ledger](queries.tsv) records five arXiv discovery feeds, ten batches of previously indexed IDs and 22 public GitHub searches. The feeds returned 928 distinct discovery IDs. The [combined arXiv index](arxiv.tsv) contains 1,405 IDs including all 742 previous arXiv sources. Of these previous sources, 741 retained their version and RoboRAS advanced. The two earlier project studies gaining arXiv links kept their original keys. Other papers came through targeted searches and the [Awesome-RUA directory](https://github.com/hushuguo/Awesome-RUA/tree/6afc4d913).

The [GitHub index](github.tsv) contains 649 distinct public repositories after the time filter. Queries were limited to 100 results each. Seven had larger totals. A URL hit alone establishes neither relevance nor a substantive revision. The X search returned HTTP 402, so this pass has no direct X coverage. Public announcements, references, project pages and individual repositories supplemented the feeds.

The screens for [runtime](rua-screen.tsv), [development](rda-screen.tsv), [simulation](sim-screen.tsv) and [additional leads](leads.tsv) distinguish primary reads from candidate discovery. Search coverage is selective. Retain missing split lists, independent training runs and hardware confirmation as open questions.
