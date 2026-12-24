# Demonstration quality and learnability

The 25 December 2026 follow-up added **40 arXiv papers, two technical reports and five supporting resources** after the earlier FOCUS entry. The [English note](../../sdg.md) and [Chinese note](../../sdg-zh.md) summarize the results. Start with [CAST](https://arxiv.org/html/2612.01738v1#S5.T4) for transfer, [Targeted Trajectory Repair](https://arxiv.org/html/2612.32777v1#Sx4.T3) for recovery and [CuraEval](https://arxiv.org/html/2610.38221v1#S4.SS5) for evaluation design.

## How these entries were found

The reference point is the [first 25 December publication](https://github.com/lylechan42/Robot-Agent-Atlas/tree/a029ca615976f263c064a923d869576ae1f4f82b). The [provenance table](provenance.tsv) accounts for the 42 additions. For a local path in that table, consult the cited line at the reference revision.

| Earlier evidence | Count | Interpretation |
| --- | ---: | --- |
| Substantive review | 1 | The [18 December evidence table](../../../2026-12-18/cross-source/evidence.tsv) analyzed Persim Labs Human2Sim and its five hardware runs. It had no graded entry. |
| Full text retrieved for a different question | 3 | AgenticTask, AutoRSR and WorldContact were screened for deployment or calibration. Fetching the paper did not constitute a student-learning review. |
| Abstract or discovery screen | 11 | MMPF had an abstract check. Ten further IDs appeared in earlier search lists. |
| FOCUS comparison or reference | 8 | DemInf appeared in the first FOCUS results as a baseline. Seven others are identified through the bibliography. Each has its own review now. |
| Other search and source follow-up | 19 | No prior standalone review was located. |

We searched archived notes and screening tables, then matched the results against the paper catalog by ID, title and project identity. The current [intake ledger](../intake.tsv) contains the earlier FOCUS pair and this follow-up. New records are backfills. A new review date does not imply a new publication.

From 01:26 to 01:37 UTC+8 on 25 December we checked public sources, including [eight arXiv result pages](queries.tsv), author projects, article references, web searches for demonstration learnability and counterfactual coverage, and three GitHub searches. The [arXiv screen](screen.tsv) has 2,177 distinct identifiers. The newest first submission visible in these results was dated 23 December UTC. The search was bounded by query and pagination. The 2025 cutoff applies to adoption. Only shortlisted sources underwent full review. Twenty-six additions came up in those feeds. The other sixteen came from the archive, references and supplementary searches.

The [GitHub list](repositories.tsv) has 79 distinct repositories from up to 60 results per query sorted by recent updates. GH1 queried `"demonstration curation" "robot" in:readme`, GH2 queried `"data curation" "imitation learning" in:description` and GH3 queried `"demonstration quality" "robot" in:readme`. GH2 returned zero results. A directory hit alone is insufficient for inclusion. Patch Your Policy remains an existing code record. The [Curated-VLA log](https://github.com/imjbassi/curated-vla/blob/7661164b95f6bb026b752db240036bcda41e39b9/docs/phase3_log.md) did not establish a curated-versus-random student gain. The RoboPAD poster and the smoothness audit are one study. GFC changes the generative model's corruption process, so we left it outside this comparison of demonstration quality.

## Grades and graph at intake

The [later collection review](../scope/README.md) reassesses these papers. Counts in this section describe the [intake release](https://github.com/lylechan42/Robot-Agent-Atlas/tree/a6ee2859791f40a7515885067551082e62500b31).

The new priorities are 19 A, 22 B and one C. The [25 earlier papers reassessed today](https://github.com/lylechan42/Robot-Agent-Atlas/blob/a6ee2859791f40a7515885067551082e62500b31/updates/2026-12-25/reassessments.tsv) retain their grades. Five already had a FOCUS review this morning. Their entries combine all triggers and preserve earlier reasoning. FOCUS remains A/L3. Its student-input diagnostic complements active observation, physical replay and failure recovery. Its authors did not establish that filtering improves agent-generated data.

The reading budgets remain exceeded at 34 S, 171 A and 271 B. Keep the comparisons that change which evidence to collect. For example, timestamp edits, missing sensor cues, load variation and behavior coverage require different interventions. Single-task audits and offline proxies carry narrower claims. The [impact table](../../impact.tsv) records the alternatives considered. No single addition establishes a new direction across tasks and deployments.

[65 new citations](citations.tsv) use identified references in the papers. They include eight links from FOCUS. Editorial comparisons and associated code use separate links. The citation check covered the available HTML bibliographies and selected prior sources. PDF-only references, reports and incoming links from the wider literature are not exhaustive.

The highest-modularity run places 35 additions alongside FOCUS, StED, Demonstration repair and Bimanual costs in a 39-paper community. The group emerged from text, citations and shared references, with no grade or SDG tag input. There are eight groups in 25 of 32 runs and nine in seven runs. A targeted intake changes the sample. The new community is a useful way to explore this collection, not evidence of an independent field-wide trend.

## Recalculate the numbers

The [table inputs](sources.tsv) and [supplementary checks](support.tsv) identify public versions and SHA-256 digests. For the commands below, put the five HTML files listed in the first manifest and the three CSV or JSON result files in the second into the same directory. The two standard-library scripts accept a path to that directory and check the downloaded files before parsing. Run from this folder with Python 3.10 or newer.

```sh
python3 recount.py "$INPUTS" | diff -u results.txt -
python3 seeds.py "$INPUTS" | diff -u seed-results.txt -
```

- [Published table recalculations](results.txt) reconstruct integer counts when the reported percentage and trial budget admit exactly one answer. CAST and TTR use different tests and budgets. MMPF pools primitive tests. DataMIL's LIBERO mean is 37.76% and it leads outright on two tasks. One baseline differs from the published mean by 0.01 point using rounded cells.
- [Seed summaries](seed-results.txt) distinguish detection from downstream utility. [One paper](https://arxiv.org/html/2606.10229v1#S3.SS2) gives 16 clean examples. Its [script](https://github.com/aaravbedi/structural-defect-curation/blob/388279b61db923301f2e19c1c8a4141e45cc3744/run_curation_eval.py#L34-L39) sets 20 and its [results](https://github.com/aaravbedi/structural-defect-curation/blob/388279b61db923301f2e19c1c8a4141e45cc3744/results/libero_curation_results.json#L45-L55) include 19 clean examples in one selection. Both the seven published rows and the unrounded released scores give Spearman +0.07143. Section V-B gives −0.14. The actual training manifest remains unresolved. Use this B-grade study as a warning about the test protocol.
- The [smoothness audit](https://arxiv.org/html/2610.17427v1#S5.T3) includes failed examples. Its results cannot invalidate a success-conditioned ranking on their own. The two random halves use the labels random and nocuration. Push2D repeats the clean controls across corruption types, so we count only the designated clean group.
- RAIL verification covers the checked QuarterCheetah training path. CuraEval verification covers comparisons and adjustment for multiple tests. L3 applies to the specific code or numerical material inspected. None of these checks involved independent policy training or hardware reproduction.
