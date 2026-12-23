# What can transfer from rehearsal?

[Field note](../../rehearsal.md) · [中文](../../rehearsal-zh.md) · [Intake](../../midday-intake.tsv) · [Impact](../../impact.tsv) · [Reviews](../../reassessments.tsv)

## Scope and limits

This pass covers the gap after the 22 December 2026 20:40:29 UTC+8 broad screen. It preserves the two earlier 23 December topic reviews in the same snapshot. Discovery used public listings and repositories through 23 December 12:25 UTC+8, with later checks of the selected sources. Search services index submissions on different schedules.

- The [weekly queue](../../../../scripts/screen.py) returned 100 distinct arXiv IDs on retry. Ten public category lists (cs.RO, AI, CV, LG, MA, SY, HC, CL, ET and SE) still showed 22 December. The [arXiv OAI feed](https://oaipmh.arxiv.org/oai?verb=Identify) already exposed 23 December changes. The screen combined arXivRaw records across all subjects from 22 December, computer science from 18 December and a robotics refresh for 23 December. Of the 12,494 distinct IDs with version metadata, [188 candidates](../../midday-screen.tsv) matched the 23 December change date, the 2025 cutoff and either robotics or a broad embodiment and interaction filter outside the previous paper set. A screen row is a lead, never a claim of full review.
- The [version ledger](../../midday-versions.tsv) compares all 555 earlier arXiv IDs with the change feeds. These contained 107 of those IDs, including 13 newer versions than the cited evidence. Seven had been screened on [22 December](../../../2026-12-22/evening-versions.tsv). Seven dated evidence records now use the updated versions, including COHERE, whose unchanged main text had already been checked. Six other earlier anchors remain as previously reviewed, including the R²SI v1 ablation. For IDs outside the feeds we used the preceding ledger or checked the 15 missing version histories on arXiv directly. Repeated bulk Atom requests were rate limited or timed out. A missing change record cannot establish that a later version does not exist.
- The [search log](../../midday-search.tsv) records 11 public GitHub queries and 22 Hugging Face dataset and model queries. Results returned 483 distinct repositories and 303 distinct type and repository pairs respectively, before relevance review. GitHub was capped at 100 per query and Hugging Face at 40. We also screened [Awesome-RUA](https://hushuguo.github.io/Awesome-RUA/) and the [Robot Use Agent directory](https://kairunwen.github.io/Awesome-Robot-Use-Agent/). The X search returned HTTP 402. A project or model announcement is insufficient evidence for a behavior gain.
- [Robota-PD](https://robota-ai.github.io/robota-pd/) is an author report. Its figure data support a check of one rollout. We found no complete training trace or directly comparable hardware latency series. The linked RoboRSI project [source repository](https://github.com/williamzhangNU/robo_rsi) was not publicly readable in this check. Loop-RUA showed additional upload activity without a verified replacement for the cited validation summary. Presentation changes to RUA-Arena and RoboEvo² did not warrant new scores.

## Decisions

This pass adds **16 works and 13 resources**, revises **8 works and 4 resources**, and revisits **56 previously graded works**. Seven of those 56 had earlier 23 December triggers. The daily ledger combines all triggers into one decision per work. Two additions reach S because they change what a robotics sandbox can test.

1. [RUA-RSI](https://rua-rsi.github.io/) separates rehearsal from carrying a procedure forward. Keep the earlier RUA-Arena practice control because RUA-RSI adds preparation time. Keep the 123-round counterexample because compilation alone leaves behavioral regression unresolved.
2. [Raiden](https://arxiv.org/html/2612.36361v1#S7) combines matched evaluation and a physical student comparison. ASPIRE tests skill reuse, while Demo2Eval addresses selection reliability. Neither comparison alone tests whether demonstrations from an agent in the twin help the student on hardware.
3. [StreamingRUA](https://arxiv.org/html/2612.37232v1#S1.T1) moves from B to A. The six clock settings, delayed dispatch and the separate bracket-contact intervention give a concrete test for reasoning that arrives too late. Its [earlier manuscript](https://zenodo.org/records/25306657) reports the same catch intervention. We retained the existing node and added the arXiv ID as a searchable alias. The upgrade reflects a broader review of the evidence. The shared result counts once.

The other 55 reassessments retain their grades. At 29 S, 114 A and 208 B, the library exceeds the upper suggested budgets by 9, 54 and 58. Overlap was reviewed within each affected comparison. In particular, keep the controller-only VSAP ablation separate from timed VLA rankings, and keep the FlashRobo and Robota-PD compute results at B. Their budgets and deployment measurements differ. The first two readings above are the shortest route through the new material.

## Reproduce the local counts

Retrieve only the 17 public files in [sources.tsv](sources.tsv) under the listed filenames in a separate input folder. With Python 3.10+ and Poppler available, run the following command from the repository root. The [script](recount.py) checks the input hashes and reads declarative data. No third-party code is run.

```sh
python3 -B updates/2026-12-23/audit/rehearsal/recount.py "$ATLAS_INPUTS"
```

Compare stdout with [results.txt](results.txt). The local PDF reader reported font and dictionary warnings for the world-model study. Table 6 yielded 228 rows and all five recomputed rates match the printed totals after rounding. The authors used five trials per task with the same initial configuration. Counting tasks with decreases gives a descriptive result, not a test of significance.

RUA-RSI uses the official MAX case ID and the suite, task and initialization tuple for PRO and Plus. Zero overlap refers to those identifiers. Table A1 reports 1,578 comparable scenes out of 1,580 scheduled. For Duplex C2 we checked grouped attempt counts and the new training manifest without joining individual videos. For the OAR releases we counted IDs, recorded outcomes and available action fields. For Robota-PD we summed the per-turn counts for one illustrated case. The results do not reproduce policy training or hardware trials.
