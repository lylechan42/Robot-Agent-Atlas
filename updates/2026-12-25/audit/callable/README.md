# Evaluation for Agent-callable Policies

The question is whether an agent can change what an executor does from the state it actually encounters. A high score on isolated tasks gives limited evidence about this ability. The [research note](../../callable.md) separates the effect of delegation from the tests of an individual policy.

## Scope and intake

This search covers first releases since 1 January 2025, with a cutoff of 25 December 2026 at 15:10 UTC+8. It extends the [previous edition](https://github.com/lylechan42/Robot-Agent-Atlas/tree/cec3a8fc35d82ea42e08149e08294ba65dcc7f92). The [collection](https://lylechan42.github.io/Robot-Agent-Atlas/?rn-scope=callable&rn-priority=all) includes 26 new study records, four supporting resources and ten existing studies selected as comparisons. Priorities, citations and computed communities are independent of the filter.

- Versal, VersalScope and ETA0 are recent releases. The other 23 studies fill earlier gaps. Some previously appeared only in search logs. Versal and VersalScope share a release. They have different experimental units and are not independent confirmations of the same result.
- [Reviews](review.tsv) include 15 A and 11 B additions, nine checked to L3 and 17 to L2. Four attached records document the interface, score aggregation, retry seeds and goal checks. No new S, grade change or revision to an old source. [27 comparisons](peers.tsv) retain their previous grades. The reasons extend the existing daily reassessments. No duplicate history rows were added.
- The updated totals are 804 studies and 276 resources. Of 2,322 citations, [49 were added](citations.tsv). Reciprocal editorial links include comparisons the authors did not cite.
- The totals of 30 S, 180 A and 432 B remain above the suggested reading budgets. The A studies isolate different decisions, including supervision, requested method, suppression, recovery and timing. B retains narrower tests such as transfer controls and controller substitutions. No direction change is established by a system comparison with several simultaneous changes or by a single benchmark with open scoring questions. For a short reading list start with [Versal](https://latentversetech.com/assets/docs/versal_technical_report.pdf#page=13), [VersalScope](https://github.com/LatentVerseTech/VersalScope/tree/f2fa3c882910900fd9763fee6685ed770fddd55a) and [RoboCombine](https://arxiv.org/html/2610.15425v1#S5.T2).

## What the evidence establishes

**Versal, A/L2.** The [release](https://latentversetech.com/blog/versal.html) and report compare the complete asynchronous system against direct control. The 126-episode comparison gives a net gain of six completions, 58.4 seconds less mean time and 15 fewer calls per episode. The outcome transitions by start are unavailable. The public policy interface is useful evidence for deployment, but it does not reproduce this system comparison. A matched run of the executor alone, the planner alone, language-only correction and direct takeover would separate their contributions.

**VersalScope, A/L3.** The [manifest](https://github.com/LatentVerseTech/VersalScope/blob/f2fa3c882910900fd9763fee6685ed770fddd55a/suites/versalscope/selection.json) and [task list](https://github.com/LatentVerseTech/VersalScope/blob/f2fa3c882910900fd9763fee6685ed770fddd55a/suites/versalscope/tasks_360.csv#L48-L49) let us verify individual jobs and distinguish two instructions with the same end state. The 42 scenes have 54 native variants. Of 360 conditions, 180 use familiar instructions, 180 use novel ones, 83 use random layouts and 47 start in recovery conditions. These categories overlap. Each condition specifies three layouts with seed zero.

| Group | Case IDs | Jobs | Control steps relative to native | Recovery initialization |
| --- | --- | --- | --- | --- |
| ARX X5 | 360 | 1,080 | 1× | 129 prefix, 12 reset |
| Franka 2F-85 | 120 | 360 | 2× | 21 synthesized, 9 reset |
| Tianji Marvin | 120 | 360 | 2× | 21 synthesized, 9 reset |

The two smaller groups use the same 60 familiar and 60 novel cases. The case IDs, layouts and seeds match the ARX subset. Step budgets differ, and their relationship to elapsed physical time requires a clock check. Matching keys cannot establish identical rendered observations or difficulty. The 31 contrasting pairs and their 93 layout results come from the authors. Rechecking them needs the pairing key, first frames and per-run judgments.

**Scoring check.** At f2fa3c88 the [instruction judge](https://github.com/LatentVerseTech/VersalScope/blob/f2fa3c882910900fd9763fee6685ed770fddd55a/versalscope/capability/instruction_components.py#L626-L667) emits points on a 0–100 scale. The [runner](https://github.com/LatentVerseTech/VersalScope/blob/f2fa3c882910900fd9763fee6685ed770fddd55a/versalscope/runner.py#L328-L340) and [rescoring path](https://github.com/LatentVerseTech/VersalScope/blob/f2fa3c882910900fd9763fee6685ed770fddd55a/versalscope/metrics.py#L156-L185) preserve the score. The summary multiplies the mean by 100. For two completed synthetic episodes with scores 0 and 100, one successful, the published function returned IF 5,000 and SR 50%. Adding a completed episode with no IF and a pending job left two IF scores and three completed episodes for SR. Report each denominator. This test neither reconstructs the report's original IF tables nor changes the separate full-system comparison.

**Handoffs and intervention.** Atomic-quality probes provide a useful counterpoint to the missing pair table. Of 100 matched starts, 59 gained success and seven lost it after exchanging one controller. In ReSteer’s public protocol, 17,100 of 20,000 jobs actually change the goal after motion has started. The other 2,900 include 2,000 same-task cells and 900 changes at step zero. The counts describe the release protocol. The authors report different results for the original paper. In HARP-Bench, 3,403 manifest entries are scheduled starts, not outcomes. For the How-level diagnosis the launcher changes the retry seed only. These differences determine which comparisons can answer a question about the command itself.

## Recheck the calculations

Use the exact files listed in [sources.tsv](sources.tsv), with the listed local names under a directory per check. Use the raw file contents for GitHub links. Run the following with Python 3.11 or newer and the corresponding input directory as the only argument. No simulator, checkpoint or network is required during calculation. The scope check verifies two digests before extracting the one inspected function. The others read public tables, episodes or manifests. We did not run a robot or policy.

| Input directory | Check | Recorded output |
| --- | --- | --- |
| raw | [scope-check.py](scope-check.py) | [Manifest and synthetic scores](scope-check.txt) |
| language | [language-check.py](language-check.py) | [Empty and changed instructions](language-check.txt) |
| handoff | [handoff-check.py](handoff-check.py) | [Paired controller substitutions](handoff-check.txt) |
| intervene | [intervention-check.py](intervention-check.py) | [DeRail, HARP-Bench and ReSteer](intervention-check.txt) |

## Search limits

The [public search terms and four arXiv queries](queries.tsv) returned [465 unique arXiv IDs in the feeds](arxiv-screen.tsv). Of these, 110 matched existing IDs and 12 match this intake. The counts describe discovery, not full-text review. A revision can bring an older first release into a feed. Searches also followed references, official reports, project pages, datasets and pinned GitHub code. The exact Versal name query also finds unrelated hardware. Some GitHub search and commit lookups timed out or hit access limits. Paper and project searches were used alongside direct repository inspection. The list cannot establish exhaustive coverage.

See the screens for [language](language-screen.tsv), [handoff queries](handoff-queries.tsv), [composition](handoff-screen.tsv), [interruption](intervene-screen.tsv) and [additional candidates](other-screen.tsv). Promising but unresolved leads include the training-task substitutions in Encoded but Not in Control and the hardware trial counts in Sight. These remain outside the graded collection in this pass.
