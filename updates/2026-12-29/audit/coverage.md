# Search coverage for 29 December 2026

The discovery window opened **after 28 December 07:45 UTC** and closed **at 29 December 02:56 UTC** (15:45 to 10:56 the next day in UTC+8). The [baseline](https://github.com/lylechan42/Robot-Agent-Atlas/tree/a6262f54397125b3d00ec2fc4732b68cd9a60cfc/updates/2026-12-28) fixes the prior reviews. A new search result can be an older work or another announcement of a known result. The counts below describe discovery before editorial decisions.

| Public source | Pages | Returned rows | Rows retained before deduplication | Distinct items |
| --- | ---: | ---: | ---: | ---: |
| [arXiv](arxiv.tsv) | 5 searches + 10 ID batches | 2,671 | 2,671 | 1,526 IDs |
| [GitHub](github.tsv) | 22 | 1,148 | 1,135 | 574 repositories |
| [Hugging Face](hf.tsv) | 20 | 832 | 34 | 31 repositories |
| [X](social-scope.tsv) | 2 | 159 | 101 | 96 posts |

The [57 search and ID requests](queries.tsv) include full query URLs, retrieval times and response digests. They ran between 02:58 and 03:00 UTC on 29 December. Live responses can change. We kept the full arXiv pages to check older work and filtered the other sources by their own timestamps. The two X searches are recorded separately. Direct lookups supplement these pages.

## Papers and revisions

The five bounded searches returned 1,896 rows for 1,065 distinct IDs. Two sampled cs.RO by latest update and first submission. Three used terms for robot agents and harnesses, simulation and evaluation, and skill development. All five stopped at their first page. Their newest paper update was **25 December 09:05:27 UTC**. No returned paper had an update timestamp inside the window. Later submissions may still be missing from these results.

Ten batches retrieved every one of the 775 arXiv IDs in the prior reviews' primary sources. Of these, 314 also appeared in the five searches. A total of 772 matched the previous version. The three changes were [HINT v4 to v5](https://arxiv.org/abs/2609.02653v5), [URAI v1 to v2](https://arxiv.org/abs/2609.39018v2) and the [smoothness audit v1 to v2](https://arxiv.org/abs/2610.17427v2). A version change flags the source for comparison.

The other 751 IDs include six first submitted before 2025. Against the previous **search** snapshot, 697 of the 751 kept the same version, four changed version and 50 were absent. The separate `baseline_version` and `previous_screen` columns keep the reviews and the earlier search distinct. Examples include [planner timing](https://arxiv.org/abs/2612.41960v1), [offline policy development](https://arxiv.org/abs/2612.41881v1), [memory across layouts](https://arxiv.org/abs/2612.41662v1) and [warehouse contact modeling](https://arxiv.org/abs/2612.41737v1). The separate [HWM-0 lookup](https://arxiv.org/abs/2612.24933v1) falls outside these 1,526 IDs.

The [Awesome-RUA cross-check](awesome-rua.tsv) uses the dated rows in [All papers](https://github.com/hushuguo/Awesome-RUA/blob/33a5b926aa3d1a04a97df8950c8d8d0beb9f2e0f/README.md#L69-L466). Of 345 distinct IDs, 12 predate 2025. Of the remaining 333, 289 match prior review sources. All 44 others appear in earlier screening logs. Their locators start at the Atlas `updates` directory. A log entry alone establishes only prior discovery. The sole ID added since the [previous directory](https://github.com/hushuguo/Awesome-RUA/blob/6afc4d91388a40616973ec8f1c7373470c8b5e04/README.md#L69) was [RoboAgentLab](https://arxiv.org/abs/2611.39431v1), already reviewed.

## Code, model and data releases

GitHub searches covered public repositories excluding forks. Five queries exceeded the 100-result page limit (q0, q1, q3, q7 and q8). The broad coding-agent query q8 alone reported 996 matches. We excluded 13 rows across nine repositories whose returned push times were past cutoff. For example, DRUA fell outside the push screen while a direct lookup located a [commit before cutoff](https://github.com/SMU-DIGA/drua/commit/5c19895e9921db994a44846b9105d615a395ee7e). The table groups by owner and repository. It marks 22 repositories that appear in prior graph URLs. It also gives the commit IDs from 19 separate lookups within this set of 574. A shared repository can serve several studies.

Hugging Face searches paired ten terms with model and dataset listings, sorted by last modification. Eight pages reached the 75-item cap. The 31 distinct matches comprise 17 models and 14 datasets. Search pages supplied dataset revisions. Detail pages supplied four model revisions with matching timestamps. Thirteen model entries lack a recorded revision. NativeRUA has separate standard and real-time result datasets. The two RUA-R1 checkpoint entries alone do not demonstrate two evaluations.

## Public discussion

The [two X queries](social-scope.tsv) excluded reposts and requested up to 100 results each. Filtering by creation time gave 92 and nine posts, with five shared IDs. Only the first page of each was checked. The first query offered another page, though its oldest returned post was already before the window. Coverage can miss replies, other spellings, quoted sources and late indexing.

Of 96 unique posts, 46 contained the word “Hypa” in the returned text, ignoring case. [Selected links](social-leads.tsv) separate the [publisher's announcement](https://x.com/i/status/2137539261385826754), related ablations and a question about RoboDojo settings from recirculated studies. Post counts cannot establish independent replications or comparable benchmark settings.
