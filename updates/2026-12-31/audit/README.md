# 31 December 2026 · Evidence and release notes

[Full update](https://lylechan42.github.io/Robot-Agent-Atlas/?rn-scope=2026-12-31&rn-priority=all) · [Previous release](https://github.com/lylechan42/Robot-Agent-Atlas/tree/0707d661ae7aef9b1115f3ef5afcab75594a900e) · [Intake](intake.tsv) · [Evidence cards](review.tsv) · [Screening](screening.tsv) · [Reassessments](../reassessments.tsv) · [Competition](../competition.tsv)

The update adds 18 papers and four public reports or independent audits. It revises 14 studies and one code record. Of 99 previously rated works checked, 98 retain their grade. The collection now has 1,063 studies and 302 related resources. The selection remains at 19 S and 61 A. No budget exception was used.

## What changed the reading list?

[Second Nature](../habit.md) enters A. A final success can conceal an error that the next policy repeats more often. The useful control compares learning whole successful episodes with learning only the turns after intervention and then measures each policy without that intervention. This evidence is limited to two simulated goals. [COHERE](../cohere.md) keeps A for an independent frozen-library hardware test. Its v3 protocol changes both the counting unit and the comparison, so the new rates cannot measure a gain over v2.

**Correction.** On 30 December the authors [withdrew arXiv 2612.32182](https://arxiv.org/abs/2612.32182v2) for experimental flaws in the evaluation. The previous A entry moves to C with a visible withdrawal note. L1 refers to the public notice. No numerical conclusion from v1 is retained as current evidence. During this review the unversioned page still served a cached v1, while the versioned notice and the arXiv feed both identified v2. [The correction](../notice.md) supersedes the December 22 and 28 descriptions. Read [SimuGuard](https://arxiv.org/html/2610.41857v2#S4) for independent intervention controls, a different question from IK sensitivity.

Further comparisons:

- [Action replay](../replay.md) keeps B. It separates reuse of an action sequence from a fresh closed-loop trial. TwinTrial keeps S for hardware pairing.
- [ThinkTime-Bench](../clock.md) keeps a specialist place for varying the price of reasoning. The supplied skill interface, one test seed and token-derived clock limit comparisons to RUABench or RoboClock.
- [SPARTA and the Fast-RUA check](../sparta.md) separate sampling, test-time attempts and membership of the configured training pool. No estimate of actual training visits is available.
- [RUABench change](https://github.com/RLinf/RUABench/commit/6ba72c993056dfe43eaab9995c4ac8523303a6df). A full-file comparison changes only the four initial quaternion components for the non-target pliers in B-TOOLBOX-01. No measured change to policy rankings follows from this check.

## Discovery window

The target cutoff was 31 December 2026 at 11:36 Asia/Shanghai (03:36 UTC). Retrieval, comparison and live publication checks continued later. The overlapping GitHub, Hugging Face and X window starts at 11:00 UTC on 29 December, before the preceding focused update. We retained first submission dates for papers and the stated report or experiment dates for other work. Three additions carry dates before 29 December and are tagged as earlier work. A new Atlas entry can be a backfill or a delayed announcement.

- [arXiv coverage](coverage.tsv) and [deduplicated records](arxiv.tsv). Five overlapping searches cover cs.RO by submission and update, robot-use terminology, robotics simulation and evaluation, and skill learning. In addition we requested every previously indexed versioned arXiv source in 12 groups of at most 83. All 923 returned. Of 1,704 distinct IDs, 14 had a newer version than the stored source. The freshest visible paper timestamp was 30 December at 12:00:58 UTC. Feed timestamps reflect submission or replacement, not when a title reached the index. All 14 prior files matched their stored digests. [Versions](versions.tsv) records changes, including metadata-only revisions. A second submission or an author announcement does not add a duplicate.
- [Public repositories](github.tsv) and [search definitions](queries.tsv). Twenty GitHub searches requested the first 100 public non-forks sorted by update. Of 836 unique repositories, 823 had a returned push time inside the requested window. Later pushes returned during collection are marked outside the window. We checked official repositories, reports, author pages and release files. Hugging Face discovery covered models, datasets and spaces for RUA, RoboDojo, Robot-Agent, Real2Sim, sim2real, EmbodiedAgent and skydive, with 44 distinct matching names by modification time.
- Six X recent searches took up to 80 results each, excluding retweets. Among 377 unique results we followed selected links, author replies and referenced posts. [Post log](posts.tsv) gives identifiers and digests of UTF-8 text, using the long form where supplied. Two quoted experiments concern heuristic learning and insertion. Both remain leads. Publicity for Galbot-RUA and Phycoder was matched to existing records.
- Search matches are leads. [Screening](screening.tsv) records individual decisions on selected candidates. [New references](citations.tsv) point to cited works. Editorial comparisons have separate edges. Neither admission dates nor graph proximity establish novelty. Open questions include matched new physical starts, generalization beyond the two changed goals, and corrected solver evidence.

## Reproduce the checks

Use Python 3.11 with lxml. Place the exact public files listed in [inputs.tsv](inputs.tsv) under the indicated filenames in INPUT. For GitHub blob links use the corresponding raw file. Verify digests because public reports can change. From this folder, run the commands below with INPUT set to the corresponding directory. No third-party models, raw runs or full papers are distributed.

| Command | What it checks |
|---|---|
| `python3 check_public.py INPUT` | [Matching starts](check_public.txt), configured task and trial IDs, and SPARTA’s public chart arrays. For the LIBERO sample keys, the published suite name libero_10 maps to long. |
| `python3 check_runtime.py INPUT` | [Five papers](check_runtime.txt). Paired failure counts, simulated timing profiles, component ablations, order delivery and percentage-derived habit counts. |
| `python3 check_sim.py INPUT` | [Three papers](check_sim.txt). AVeG checks, WoVR replay and TOWER. Correlations use 48 matched cells across separately trained checkpoints. Normalization changes the correlation. Rankings by disturbance rate also differ across domains. |
| `python3 check_revisions.py INPUT` | [COHERE and SCTC](check_revisions.txt). The COHERE group ghi overlaps two other reporting groups. Do not add it to the overall total. |
| `python3 check_contrapt.py INPUT` | [Contrapt](check_contrapt.txt). Check 234 published results and two task specifications. The README reports that the implementation is not public. The scoring code was not executed. |
| `python3 check_cross.py CHECKOUT` | [CrossBench](check_cross.txt). Use the [fixed checkout](https://github.com/terrense/rua-crossbench/tree/118ff65fa8f239e4bfbd589d5aedea7a358d6988) with [file digests](cross.sha256). In the 32-episode ablation, all 28 queries against memory returned no observations and no writes occurred. Equal outcomes do not establish the value of a populated memory. |

These checks cover source inspection and calculations from posted results. No new simulations, hardware trials or model training were run.
