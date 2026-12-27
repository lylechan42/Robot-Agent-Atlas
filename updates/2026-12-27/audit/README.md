# What a benchmark score measures

[27 December map](https://lylechan42.github.io/Robot-Agent-Atlas/?rn-scope=2026-12-27&rn-priority=all) · [Research note](../verdict.md) · [Individual reviews](review.tsv) · [Retained ratings](peers.tsv)

This pass covers material available by 27 December 2026 at 14:35 UTC+8. The previous cutoff was 26 December at 22:30 UTC+8. The baseline is [7e5aa20](https://github.com/lylechan42/Robot-Agent-Atlas/tree/7e5aa20616795bf48fa9736ace0f6f73e9fcf4c7). The main question was whether a change in a reported score reflects new behavior, a different set of starts or a change in measurement.

## Decisions

- 19 independent studies entered the library, ten A and nine B. Thirteen received L3 reviews of implementations or detailed data and six received L2 reviews. Eight records cover new or newly updated public evidence, including a correction to xembench. Eleven are backfills, including eight older papers. Dates of first release and dates of new evidence can differ.
- VersalScope and RUA-RSI received source revisions. The separate VersalScope scoring record also changed. Two new resources preserve the drill predicates and Rehearse outcome pairs. [24 graph records](../mapping.tsv) changed. The [37 new citations](citations.tsv) are distinct from editorial comparisons.
- All 44 reassessed studies retain their grades. There are 849 studies and 280 supporting records. The collection exceeds the suggested upper reading budgets by 11 S, 147 A and 299 B entries. No new result justified a new S. The A studies change how a particular experiment should be designed or read. Several B studies isolate timing, data quality or termination behavior in one implementation. The comparison reasons and the unresolved tests are recorded individually. None of the narrow timing tests substitutes for a hardware transfer experiment.
- For a short reading list, start with [RoboLab’s outcome rules](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/submission/robolab/SUBMIT.md#L64-L69), [NetScribe on editing a policy after failure](https://arxiv.org/html/2612.40615v1#S4.SS6.p1.1) and [YUBI on predicting which policy wins](https://arxiv.org/html/2610.17521v2#S5.T2).

## Changes to earlier evidence

**VersalScope.** The [27 December commit](https://github.com/LatentVerseTech/VersalScope/commit/3e8ffcc278303b252aceadc5029bf10d943aca79) removes a second multiplication by 100 when averaging instruction-following scores. On the same two synthetic completed rows the value changed from 5,000 to 50. Adding an unscored completion and one pending episode left the IF denominator at two. SR used three completed attempts. The [earlier diagnosis](../../2026-12-25/audit/callable/README.md) applies to the older revision.

The task manifest, runner and instruction components checked byte for byte are unchanged. The [motion planner](https://github.com/LatentVerseTech/VersalScope/blob/3e8ffcc278303b252aceadc5029bf10d943aca79/env/planner_manager/curobo_planner.py#L766-L777) now preserves the incoming numerical precision when extracting IK solutions. The authors changed the reported Versal rows for all three embodiments. The [technical report](https://latentversetech.com/assets/docs/versal_technical_report.pdf#page=13) has the same digest as the prior review. Its Astra comparison covers a different experiment. We could not check the old and new leaderboard rows against matched raw runs.

**RUA-RSI.** The [updated author PDF](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/5db2c9110bfa2d45ad565d6824f2f15307d2d221/assets/RUA-RSI.pdf#page=10) adds a reference to [RoboLiveMem](https://arxiv.org/html/2611.30047v1#S5.T5). We checked the earlier and current reports. The rehearsal results and the comparison of continuing versus frozen skills stand. The current code still needs a matched test of cumulative cost and regression before adopting a saved skill. The memory paper examines whether a decision remains current at execution, a different question from skill reuse.

**OpenETA-RL.** The [new package](https://github.com/OpenMOSS/OpenETA-RL/commit/96ad9b246e42fb65bfbb562cc25b2cae7cac3a6b) adds training and packaging changes. We checked the plan loader, scorer and both rosters. The roster bytes and the reviewed experimental results are unchanged. The prior snapshot still identifies the evidence used for the study. The RLinf and RPent reproduction branches also retained the previously checked revisions.

## Results worth separating

- **Progress and completion.** All 1,200 RoboLab booleans match between the author release and the leaderboard. The 57 full-score failures cover different tasks. The drill case is supported by task code and all ten state archives. We checked the recorded progress series, episode lengths and outcome flags. We did not rerun the underlying contact sensor. A gripper contact check and the simultaneous clearance check have different meanings.
- **Exposure and layout.** On RoboDojo, 2,073 of 2,100 sample IDs in each submission match. In the shared precision subset PyRUA succeeds on 31 IDs and SPAR on five with no shared success. The authors disclose 13 replacement layouts for PyRUA. The 27 unmatched IDs per submission describe the intersection of two lists. They do not count replacements in one run. The training split totals are author-reported. Membership per row is missing.
- **Training and coverage.** The Rehearse visual branch gains 164 and loses 129 completions. Another study, Goal4Manip, reports its lowest five-epoch training loss with two goal images. In the matched five-epoch tests, supplying only the subtask goal achieved 36/200 versus 18/200 for π₀.₅ and 37/200 versus 16/200 for OpenWAM. Trial records span both training budgets. No completed matched no-goal comparison was available.
- **Corrections.** The [xembench clarification](https://github.com/Janga786/xembench/blob/915a50bdd16b519bb3abe76448e90e27c3fe92d7/README.md#L114-L136) changes which demonstration-selection conclusions can be drawn. It revises the interpretation of July trials. Data duplication counts rely on the author's disclosure.

## Reproducing the counts

[Inputs](sources.tsv) specify the raw files, pinned public URLs where available and SHA-256 digests. For each script place the matching inputs under the given filenames in one directory and pass the directory as its only argument. Use Python 3.11 or later and NumPy for the numerical archives. For repository links retrieve the raw file at the specified revision. No full third-party logs or papers are redistributed.

| Script | Scope | Recorded output |
| --- | --- | --- |
| [scale.py](scale.py) | Checks two known file digests and evaluates only the inspected summary function on synthetic rows. Compares the two manifests and scoring inputs. | [Scale and denominators](scale.txt) |
| [outcomes.py](outcomes.py) | Joins RoboLab, RoboDojo and Rehearse results and checks all ten drill state files with object deserialization disabled. | [Trial counts](outcomes.txt) |
| [calls.py](calls.py) | Counts Duplex robot harness and Goal4Manip trials by condition. | [Controller and goal comparisons](calls.txt) |
| [development.py](development.py) | Reads the Uzumaki case manifest and itwalks validation report. | [Expected verdicts and design outcomes](development.txt) |
| [simulation.py](simulation.py) | Recalculates selected results for YUBI, Lab2Sim, PokeBot and xembench. | [Simulation checks](simulation.txt) |

These are code and record checks. We did not train models, execute robot policies, run physics simulations or conduct hardware trials.

## Search coverage

The [query inventory](queries.tsv) includes five general arXiv feeds, ten batches of previously recorded IDs, 22 GitHub repository searches and 16 Hugging Face searches. The [combined arXiv index](arxiv.tsv) contains 1,459 IDs. All 765 earlier arXiv IDs retained their versions. The discovery feeds returned 990 distinct IDs, with no newly dated arXiv release after the earlier cutoff. The RUA-RSI reference and prior screening lists prompted deeper reads. The arXiv screen marks five backfills. Three more came through the [simulation search](sim-screen.tsv).

The [GitHub screen](github.tsv) lists 480 public repositories in the push window. Three queries exceeded the 100-result cap. The [Hugging Face screen](hf.tsv) covers recent changes among up to 75 returned results per query. A matching keyword is only a discovery signal. Web searches also checked project announcements and benchmarks. The X request returned HTTP 402, leaving no direct X coverage.

The [runtime](rua-screen.tsv), [development](rda-screen.tsv), [simulation](sim-screen.tsv) and [additional project](leads.tsv) records preserve exclusions and remaining leads. The search does not establish exhaustive coverage.
