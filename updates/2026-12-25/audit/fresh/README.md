# Robot development, execution and independent acceptance

[Map of this search](https://lylechan42.github.io/Robot-Agent-Atlas/?rn-scope=expansion&rn-priority=all) · [Field note](../../expansion.md) · [Individual decisions](review.tsv) · [Affected studies](peers.tsv)

This pass compares the [739-study release](https://github.com/lylechan42/Robot-Agent-Atlas/tree/109920c9ee9c204a5dff580d6f8909701a055114) with public evidence available by 25 December 2026 at 10:45 UTC+8. The last broad screen ran on 24 December. The intervening reviews focused on demonstrations, priorities and independent studies among previously listed resources. Search results may overlap those windows.

## What changed

- **16 current additions.** Eight arXiv submissions absent from the preceding general feed and eight public reports or data studies. A new index entry can follow an earlier project announcement. Dates on arXiv records refer to v1 in UTC. For reports we use the dated release, public record or revision behind the result. The RoboDive v3 commit at 22:44 UTC on 24 December falls on 25 December locally.
- **Four backfills.** LoopRUA references 35, 45 and 50 led to PyRUA-Dex, SketchMate and RoboRSI. The Epoch review of RoboDojo has a review date of 2 December and an author response on 17 December. We could not establish the first public posting date. The LoopRUA clothing task and the older Loop-RUA demonstration collection have different authors and protocols.
- **Four attachments.** The RoboRSI release checks, InteractionGym scripted arm example and the PyRUA-Coder and PEAR-Go episode files support their parent studies. Attachments receive no independent grade. The SPAR count in the leaderboard and the audit of the default round limit come from the same 2,000 attempts. The audit answers a separate question about how much the cap changes that count.
- **Two revisions.** Agentic-Teacher v3 changed the LIBERO table and the account of base-policy evaluation. Its earlier B to A decision remains intact. A same-day evidence refresh records the new document. DreamTamer v2 changed authorship. Its extracted paragraphs and tables match v1. Both versions are indexed in [the source checks](supplements.tsv) and [the review table](review.tsv).
- **37 affected studies.** All retain their incoming priority. The daily [reassessment record](../../reassessments.tsv) combines multiple reasons for each study. The [full-review cohort](../scope/README.md) stays fixed at 705. An additional comparison with RoboDive v2, itself first rated earlier on the same date, is in the RoboDive v3 review. No new grade transition came from this search.

The 20 additions include **1 S, 7 A, 11 B and 1 C**, with nine L2 and eleven L3 checks. They comprise eleven arXiv papers, one author PDF, six evaluation reports and two technical reports. Descriptive titles identify individual comparisons within larger releases. We inspected evidence and recalculated public tables. We did not run models, robot experiments or third-party training code. L3 applies only to the identified code or data.

The Atlas now includes 759 studies, 270 resources and 2,247 internal citations. The [73 additional citation locators](citations.tsv) are distinct from curated comparison links. Bibliography matching uses paper IDs, normalized titles and the numbered LoopRUA references. This does not recover every citation. Recomputing the network returned eight communities. Labels follow membership overlap with the previous release, including the exchanged positions of demonstration quality and runtime systems.

## Reading priorities and remaining tests

The reading budgets remain exceeded at 29 S, 162 A and 406 B. The highest priority goes to evidence that could change an experimental design. A-grade additions isolate different choices in development, data allocation, deployment or testing. B studies remain useful for narrower methods, imperfect comparisons and negative results. The Qwen history comparison stays at C because none of the compared systems completed a full task by the deadline.

1. [PyRUA-Dex, Table 2](https://arxiv.org/html/2611.33144v2#S4.T2) earns S for varying whether a developer agent can restore an intermediate state, then scoring the resulting program from the beginning. Cléo studies transfer after simulation corrections. StED matches interaction counts in policy training. Neither answers the program development question. Repeat the five-task ablation across independent builds under matched time, tokens and steps.
2. [OCE, Tables III and VII](https://arxiv.org/html/2612.40243v1#A4.T7) earns A for comparing unchanged, revised and freshly developed programs. Broader evidence needs more than two work-order changes. Test previous orders again after every revision.
3. [Epoch AI and RoboDojo](https://robodojo-benchmark.com/report/epoch-ai-response#reruns) merit A for a documented sensitivity of the published order to two reruns. The original Astra study retains B as a historical record. Replacing the two scores is a sensitivity calculation. Estimating current error rates requires independent adjudication of ordinary trials under one protocol.

[LoopRUA](https://github.com/jiaming-ai/looprua/blob/964e871d029ac140871039bace796bcd5accc9e7/looprua.pdf#page=6) supplies direct evidence for testing changes on new full episodes. Its developers supervised the process. [RoboRSI](https://arxiv.org/html/2610.12424v1#S4.SS5.SSS3.p2.1) isolates compound skills, while [BudgetMix](https://arxiv.org/html/2612.39999v1#S4.T2) asks which demonstrations to collect next. [Virtual Hand](https://arxiv.org/html/2612.40013v1#S4.T4) tests live rerendering at a fixed checkpoint. [SwiftRTC](https://arxiv.org/html/2612.39884v1#S4.F7) tests movement continuity under a running clock. Their limits and closest alternatives are recorded individually.

## Coverage and gaps

- **arXiv.** [Five topic and category requests](arxiv-search.tsv) returned 1,570 rows, 887 unique IDs. One query succeeded after a timeout. Nine ID batches checked every one of 689 prior arXiv identities. The union contains [1,318 IDs](arxiv-screen.tsv), including 687 unchanged versions. A search hit indicates discovery only. An additional eight-ID lookup followed citations and neighboring submissions. [Adjacent work](adjacent.tsv) includes useful controls outside the chosen comparisons. No venue or keyword search is exhaustive.
- **GitHub.** [41 queries](github-search.tsv), 1,163 distinct repositories before assessing relevance, [21 closer checks](github-screen.tsv). [Search limits](github-scope.txt) include 16 queries with more results than the first page. See also the [targeted code searches](paper-search.tsv).
- **Hugging Face.** [84 terms](hf-scope.txt) across three types yielded 158 distinct public records modified in the window. Counts include unrelated matches and repeated announcements. The [paper checks](paper-checks.txt) distinguish published trials from interactive examples.
- **Web and social.** [Project sites, result pages and responses](web-scope.tsv) supplement paper and repository searches. X search returned HTTP 402. No X search results entered this pass. Time filters can miss older posts, late indexing and revisions.

## Recalculate public results

Use Python 3 and local copies of the inputs below. Save files under the manifest names. The public URLs and digests identify inputs. Web pages, access dates, generated charts and repository availability can change. The repository contains no copied papers, model weights or third-party trajectories.

| Check | Inputs | Code | Recorded output |
| --- | --- | --- | --- |
| Layout swaps and handover delays | [GitHub revisions](github-inputs.tsv) | [github_recount.py](github_recount.py) | [16,840 trials and event gaps](github_results.txt) |
| LIBERO 40, SPAR, Qwen | [47 inputs](hf-inputs.tsv) | [recount.py](recount.py) | [Episode checks](results.txt) |
| Leaderboard, historical reruns, LightManip | [41 inputs](web-inputs.tsv) | [web-recount.py](web-recount.py) | [Matched outcomes](web-results.txt) |
| BudgetMix, Virtual Hand and Parts | [Tables and site files](paper-inputs.tsv) | [paper_totals.py](paper_totals.py) | [Counts](paper_totals.txt) |
| SwiftRTC and Everett | [Figure files and inspected code](figure_inputs.tsv) | [figure_recount.py](figure_recount.py) | [Derived counts and plot ratios](figure_results.txt) |

Run the GitHub check on extracted Aditya100907/rua-harness at c81d8527 and VisionChengzhuo/robodive-v3 at 043d01eb. The first 680 CSV files matched digest d8d66f1b907cbf5637dff79340bc03f8e34aedccf6076190afc3bb1196d2e52a when concatenated in filename order. The second project includes selected wins. The intervals are differences between logged motion events. The figure check reads published SVG coordinates. A ratio inferred from plotted lines is approximate.

```sh
python3 github_recount.py RUA_HARNESS_ROOT ROBODIVE_V3_ROOT
python3 recount.py HF_INPUT_DIR
python3 web-recount.py WEB_INPUT_DIR
python3 paper_totals.py PAPER_INPUT_DIR
python3 figure_recount.py FIGURE_DIR/sw7.svg FIGURE_DIR/ev12.svg
```
