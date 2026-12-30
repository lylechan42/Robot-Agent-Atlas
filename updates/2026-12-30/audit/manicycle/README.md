# ManiCycle · What does a policy-repair sandbox have to verify?

[English note](../../manicycle.md) · [中文解读](../../manicycle-zh.md) · [Focused map](https://lylechan42.github.io/Robot-Agent-Atlas/?rn-scope=policy-repair&rn-priority=all) · [Full decisions](review.tsv) · [Related reassessments](peers.tsv)

## Decision

ManiCycle keeps **B** and moves from **L2 to L3**. The public code makes this a useful reference for implementing the development loop. The new verification covers specific offline behavior. It stops short of reproducing the 372 simulation trials or the hardware experiments. In particular, the [reference controller](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/manicycle/agent/cycle.py#L94-L168) takes the diagnosis as input. The [public package](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/README.md#L7-L13) omits the original demonstrations, trained checkpoints and workstation calibrations. No conclusion about the authors’ exact development sessions follows from testing the reference controller alone.

The [comparative review](../../competition.tsv) retains ALTER and Cléo at A. For the first, four independent development sessions expose the gap between an average edit and the best edit. For the second, deployment on hardware changes how the next simulator and student are built. ManiCycle makes it possible to ask a third question. Once a policy fails, should an agent request more demonstrations, edit weights or do both? The study combines those options without a matched comparison of an adaptive selector with each fixed route.

The relevant next experiment would fix the same parent, set aside an untouched schedule, give each route the same interaction and compute budgets and run independent development sessions. Charge for failed trials, resets and teacher intervention. Test the frozen candidates and rerun the parent. The role of simulation here is to supply comparable interventions, capture the proposed and applied action, and separate progress during development from behavior after deployment.

## What was checked

The paper is [2612.30834v1](https://arxiv.org/html/2612.30834v1). We compared the project page with the [pinned site](https://github.com/ManiCycle/manicycle.github.io/tree/88486ce0a925ac11ac91fd861f16004c9fcb9219) and verified all 55 files of [the code release](https://github.com/ManiCycle/manicycle/tree/bd2883fabaedbfe1494b80d0cd221204861a1335) by Git blob ID. See [article inputs](inputs.tsv) and [code digests](code.tsv). The data files and upstream source are not bundled.

| Evidence | Result | Limit |
| --- | --- | --- |
| [Table II](https://arxiv.org/html/2612.30834v1#S3.T2) and [task counts](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/simulation/configs/libero_tasks.json#L25-L43) | R1 240, random augmentation 276, R2 296, R3 315 of 372. R3 beat random augmentation on 16 tasks and lost on L39. | The 22 gains and three losses come from §IV-C. Rates alone do not identify the discordant pairs. The eight improved task totals mask individual regressions. |
| [Offline tests](upstream.txt) | All 17 tests passed under Python 3.11.6 and NumPy 1.26.4 on CPU. | These are the package's own tests of functions, data and release integrity. |
| [Synthetic interface probes](interfaces.txt) | The default promotion decision flipped when one regression was omitted. A record with an unverified reset was counted by the helper. Assisted completion alone gave no gain. | The helper intersects start IDs. The [standard evaluation path](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/simulation/evaluate_act.py#L143-L164) schedules common IDs. We found no evidence of missing results or invalid resets in the paper. |
| [Linear head check](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/manicycle/wsp/editor.py#L236-L284) and [command conversion](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/simulation/libero_env.py#L21-L29) | An injected 15 mm edit passed linear replay. At a 20 mm jaw gap both commands clipped to −1. A 55 mm gap produced distinct commands. | These are synthetic features processed by the published functions. No robot was moved. |
| [Workstation geometry](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/manicycle/twin/screening.py#L77-L170) | Two points on opposite sides of a box passed. Supplying a third point inside the box failed. | This tests the sampling boundary of a geometric screen. It says nothing about the sampling density in the hardware study. |
| [Supplementary S08 trial](https://arxiv.org/html/2612.30834v1#A1.F12) | First hit at 501, intermittent through 508, false at 600. | Both Figure 12 examples were excluded from Table II. Do not subtract this trial from the main result. |

## Related studies

This pass updates one existing study, adds 19 B studies (16 arXiv papers, a technical blog and two project reports) and attaches two code resources. The [source index](intake.tsv) links every entry and the [citation ledger](citations.tsv) records 45 new located references. Editorial links are separate. Of the 19 additions, 15 are L2 and four L3. The [focused view](https://lylechan42.github.io/Robot-Agent-Atlas/research-graph-zh.html?rn-scope=policy-repair&rn-priority=all) contains those 22 nodes plus eight existing comparisons. The [earlier evening audit](../evening/README.md) and [Sim-RUA audit](../README.md) remain unchanged. We revisited 26 existing studies including ManiCycle. Seven also had a review earlier that day, giving 80 distinct daily reassessments.

| Question | Sources to compare |
| --- | --- |
| Does local repair survive feedback? | [WeightSmith](https://arxiv.org/html/2611.11894v1#S4.T1) distinguishes replay and closed-loop effects. Its [unchanged reruns](https://arxiv.org/html/2611.11894v1#A2.T5) concern a different stacking test. [Targeted repair](https://arxiv.org/pdf/2611.31715v2#page=4) and [Astra Weight Edit](https://lingxiao-guo.github.io/blog/astra-weight-edit/#vla-all) report different outcomes across tasks and layouts. |
| What should survive the edit? | [Lexical repair](https://arxiv.org/html/2611.09376v1#S4.T6), [DriveSurgeon](https://arxiv.org/html/2612.16385v1#S5.T2) and [Reshaping Action Flow](https://arxiv.org/html/2612.19798v1#S4.T3) test different ways to protect unaffected behavior. [V2W](https://arxiv.org/html/2612.46069v1#S5.T1) supplies a hardware-only comparison. |
| Can the same failure be recreated? | [SimDAgger](https://github.com/ClubbedBHS/SimDAgger/blob/55bbb5c0a8d2aac4d5dbe340a0a2400fc5e9d58e/script/smarter_dagger_collect.py#L786-L909) checks drift after restoring the simulator. [Rewind-IL](https://arxiv.org/html/2604.16683v2#S4.T2) and [REVERSAL-BENCH](https://arxiv.org/html/2609.17745v1#S5.T2) test physical reversibility. [RoboBuilder](https://arxiv.org/html/2611.23855v1#A4.T12) requires the old failure to recur in a revised simulator. |
| Which correction should become training data? | [TILDE](https://arxiv.org/html/2610.25376v2#S4.T8), [RoboCoEvo](https://arxiv.org/html/2611.19081v1#S4.T3), [Twin-DAgger](https://arxiv.org/html/2612.33920v1#S4.T1) and [Skill-Space Shooting](https://arxiv.org/html/2609.38178v1#S4.T1) separate teacher recovery, intervention timing and later student performance. The TILDE set includes 12 alerts on trajectories that would have succeeded unaided. |
| Where does a repair live? | [OopsieRecover](https://arxiv.org/html/2611.08462v1#S4.p8.1) steers the policy during execution. [Mixture of Policies](https://arxiv.org/html/2612.00939v1#S4.T4) changes the harness around a frozen model. [Pixel Code Policy](https://arxiv.org/html/2611.40331v1#S4.T2) selects programs from demonstrations. In [LetThereBeSims](https://github.com/zglyn/Let-There-Be-Sims/blob/1a8e9dfde2facb21c7eccc758beef0d3a86f30a3/src/server/pipelineOrchestrator.ts#L945-L959), the built-in path receives parameters while the separate external path also receives controller code. We did not run that service. |

## Reproduce the checks

Use the exact upstream commit above in a clean checkout called REPO. Place the article HTML in INPUT as 2612.30834v1.html. For the other scripts, use filenames and digests from [weights-inputs.tsv](weights-inputs.tsv), [recovery-inputs.tsv](recovery-inputs.tsv) and [pixel-inputs.tsv](pixel-inputs.tsv). The table readers use lxml. Run from this audit directory.

```sh
(cd REPO && python3 -B -m unittest discover -s tests -v)
python3 -B interfaces.py REPO
python3 -B recount.py INPUT/2612.30834v1.html REPO/simulation/configs/libero_tasks.json
python3 -B weights.py INPUT
python3 -B recovery.py INPUT
python3 -B pixel.py INPUT
```

The [ManiCycle counts](recount.txt) and [recovery counts](recovery.txt) use public aggregates. The [WeightSmith check](weights.txt) pairs individual slots in two public ledgers. Those ledgers cover 128 starts and a separate 64-start blind edit. The 19/21 and 0/64 contrast comes from Table 1. The [Pixel Code Policy comparison](pixel.txt) uses task-level margins.

## Search coverage

This targeted backfill used the [2dcde83 collection](https://github.com/lylechan42/Robot-Agent-Atlas/tree/2dcde8355e6e2c23adcc815b1210010b48837a76) and a cutoff of 30 December 2026 at 18:46 Asia/Shanghai (10:46 UTC). Source verification continued afterward. We searched from January 2025 for intervention records, policy editing, reset logic, simulator rollback, autonomous evaluation and controlled handoff. We compared source IDs, titles, project links and implementations against the collection. The [screening log](screening.tsv) includes separate discovery efforts, overlaps and deferred candidates. The intake table is definitive for this pass.

Three central arXiv searches returned [270 unique IDs](arxiv.tsv) before filtering. [API queries](queries.tsv) also include eight model and data registry searches. [Nine GitHub searches](github.tsv) yielded 502 rows before deduplication, four limited to their first 100. Two [X queries](social.tsv) returned 13 posts before filtering. Social posts and search snippets were used only for discovery. Other searches were targeted rather than exhaustive. Raw logs, third-party articles, datasets and model weights are excluded.
