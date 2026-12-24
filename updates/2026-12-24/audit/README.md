# Evidence checks for 24 December 2026

The focus was whether rehearsal changes a later decision, how a developer retains a useful change, and when changing the simulator itself is warranted. The [English note](../rehearsal.md) and [Chinese note](../rehearsal-zh.md) separate these questions. The [intake ledger](intake.tsv) ties each new or revised record to an evidence location and a digest.

## Coverage

Public discovery on 24 December from 16:45 to 16:58 UTC+8. The snapshot uses the first public date where known. Many papers first posted on 23 December appeared in the 24 December digest. An older item added here is a backfill. A source on an existing node can also change independently of the manuscript.

- [Discovery queries](discovery.tsv) include the latest 320 cs.RO entries and targeted feeds of 150 agent and 220 simulation results. We also looked at [Awesome-RUA](https://hushuguo.github.io/Awesome-RUA/), the [agentic robotics directory](https://github.com/RoboAgentLab/Awesome-Agentic-Robotics), author sites, GitHub and Hugging Face. The [merged screen](screen.tsv) contains 704 distinct arXiv identifiers from the three feeds and directory links. It records coverage and leads, including 400 screen-only items. It does not imply full-text review of every hit.
- Five GitHub searches returned 157 distinct repositories in the inspected windows. We also followed direct links to source trees, data cards, project reports and experiment tables. X search was unavailable with HTTP 402. Name searches and public repository histories miss some unindexed or renamed projects.
- The separate [version scan](versions.tsv) matched all 623 arXiv sources in the previous snapshot, including RUA-Arena under its stable project ID. We compared the relevant methods, tables and limits for all 14 revisions. Other reports and resources were checked selectively. Page-level changes such as a new project link are distinguished from changes to experiment results.
- A review of [CoSiT's released table](https://github.com/cyw-3d/CoSiT/blob/92f778913119375b76ea012ac83f6d817b5c6e1d/results/real_robot.csv) is the fifteenth study revision. The paper remains at v1. Its A grade stays in place and verification rises to L3 for the released rows. The author repository contains examples, configuration and results, without a complete runnable simulation and deployment system.
- EndoForge is the name in the [version two manuscript](https://arxiv.org/html/2610.13376v2#Sx2.T1). Its arXiv metadata still uses EndoRSI. The graph retains that alias. KARD keeps the former KnowinAgent record. WorldRUA and HERON-WorldRUA are independent projects. Leap OS Preview predates this search and is distinct from LEAP. Its frozen local tests have different development permissions from the online agent track.

A follow-up at 22:23 UTC+8 checked the [embodied harness evaluation matrix](harness/README.md). This sixteenth revised review keeps the original v1 manuscript and adds a separate, versioned source for the 26 rows. The counts and intersections have their own [reproduction script](harness/recount.py).

## Decisions and comparisons

The batch adds 25 studies and 15 associated resources, revises 16 studies and [reassesses 88 earlier studies](../reassessments.tsv). The [impact table](../impact.tsv) covers direct comparisons, linked resources and selected counterexamples. Three grades changed. KARD rises from C to A because version two directly varies whether prior practice is reviewed. R²SI rises from C to B after checking how its aggregate conceals opposite movements in paired ablations. Anatomy of Embodied Agent Harnesses rises from B to A for separating verifier accuracy from the effect of verifier judgments on subsequent execution. Grid defines the outcomes to distinguish. The harness survey explains how to test the difference. The other 85 retain their previous priorities.

The resulting 34 S, 151 A and 249 B records exceed the suggested budgets. Read the two new S entries and Leap OS first. Each of these changes a different decision. L3 marks code or individual records examined here, never an independent replication of the headline result.

| Priority | New studies | Why keep these comparisons |
| --- | --- | --- |
| S | [WorldRUA](https://arxiv.org/html/2612.38306v1#A3.T7) | The local model can decline to predict a contact. Inspect which actions the robot actually attempts before its next observation. |
| S | [Litchi](https://arxiv.org/pdf/2612.38163v1#page=11) | Changes the solver library instead of only the policy. Human review, three physical tasks and a small controlled time gain limit the stronger claims. The software release is incomplete. |
| A | [Leap OS Preview](https://worldleap-ai.github.io/Leap-OS-Preview/#workflow), RoboWeave, The Harness | Restore a particular state to tune a rule, verify it actually ran, then ask whether it adds anything to a strong starting system. |
| A | Robo-Pi, SKIM, JevBot | Separate tool use, context filtering and the cost of physical execution. Jointly successful episodes can understate operating cost. |
| A | Agent-guided RL, Multivac-RSI, EndoForge | Three different development interventions use failure diagnoses, sealed test access and hardware feedback. No one result proves the whole development process improves itself. |
| A | F4R, IFRoboEval, DexGauge, LATCH | Vary the training distribution, requested rule, tactile evidence or recovery supervision. Each changes what counts as success. |
| B | DreamTamer, WAM-Guard, Action-risk halting | Compare repeat predictions, failure signals and the decision to trust a forecast. These have different error costs. |
| B | MARPLE, Code of Conduct, Role-VOI, OVOK | Isolate generation time, a local code change, inspection budget and the transfer of a frozen perception workflow. |
| B | OpenXNav, Fast-CogNav, SPM-Nav | Motion during inference, processing per step and within-episode search memory are distinct navigation controls. |

## Recount public data

From this directory run `python3 recount.py CACHE --fetch` using an empty temporary directory outside the checkout. Run without the flag for a local cache. The [manifest](sources.tsv) lists 34 public inputs at recorded revisions. The script checks file digests before analysis and never imports code from a source repository. Compare with [the saved output](results.txt). Re-fetching into an empty cache reproduced these figures. A changing upstream manifest can require a fresh review.

- CoSiT uses one physical deployment per task per condition. The incomplete box attempt is counted as work performed. The restricted timing comparison excludes the bottle on both sides because the CoSiT timer excludes gripper motion.
- Leap OS reports a margin sweep in the code comments. We recounted the complete-task trials using the summary rows, including three seeds and 25 starts per layout type. The standard Hang Mugs seed-zero file also yields 19/25 and 84.6 points. Pooling the 42 tasks gives 5,388/6,300 completions across all five suites. Equal suite weighting in the report gives a different measure. The sweep cannot be rebuilt from those full trials.
- HexaShell reports 50 configurations, two without trials. Raw counts and episode-weighted scores refer to local runs with skills disabled. Official results use other model and evaluation conditions.
- The RUA-Arena registry contains 100 distinct USD paths found in the pinned file inventory. No assets were loaded. The DexGauge paper used 700 demonstrations for two hands. Three current manifests list 1,050 across L20, O6 and O30. We did not download the demonstration archives.
- RoboAgentLab's exporter can use independent negative verdicts to override self-reported success. Unknown labels still require inspection. The 44/50 LIBERO replay count is the authors' report on original starts. Neither item establishes an improvement in downstream training.

Open checks include whether the same program modification helps on matched hardware starts, which rejected actions would have succeeded, and whether old tasks regress after a solver update. Reuse existing test infrastructure where possible. Record fresh observations, selected branches, versions and independently graded outcomes for the new comparisons.
