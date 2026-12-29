# Search coverage for the second 29 December 2026 update

The discovery window opened **after 02:56 UTC** and closed **at 15:15 UTC** on 29 December 2026 (10:56–23:15 UTC+8). The [earlier snapshot](https://github.com/lylechan42/Robot-Agent-Atlas/tree/90bc3c189bc8f3d4acc93b4846155d2a5e3a133a/updates/2026-12-29) fixes the prior editions and search history. The counts below cover the search pages before editorial review. Direct source checks supplement them.

| Source | Pages | Returned rows | Retained rows before deduplication | Distinct items |
| --- | ---: | ---: | ---: | ---: |
| [arXiv](arxiv.tsv) | 5 searches + 10 ID batches | 2,700 | 2,700 | 1,580 IDs |
| [GitHub](github.tsv) | 22 | 1,035 | 1,029 | 535 repositories |
| [Hugging Face](hf.tsv) | 20 | 829 | 21 | 21 repositories |
| [X](social-scope.tsv) | 2 | 163 | 97 | 95 posts |

The [request ledger](queries.tsv) records the final successful response for each of 57 queries and ID batches, including retries. It lists public URLs, response digests and retrieval times from 15:16 to 15:18 UTC. The two X queries are recorded separately. Search indexes can change between pages. All four sources used the first page of each search.

## Papers and revisions

The five arXiv searches returned 1,913 rows for 1,093 unique IDs. Two sorted cs.RO by update or submission date. Three covered robot agents, simulation and evaluation, and skill development. We kept the full pages to catch delayed indexing and older work. The newest returned update was **28 December 18:59:09 UTC**, before this discovery window. Newly discovered papers can carry earlier submission dates.

All 787 arXiv IDs in the prior reviews’ primary sources returned in ten batches. Of these, 300 also appeared in the topical searches. Versions matched for 772 and changed for 15, including [WorldRUA](https://arxiv.org/abs/2612.38306v2) and [RUA-R1](https://arxiv.org/abs/2612.41437v2). A version change flags a source for comparison. Of the other 793 IDs, 504 matched the earlier search version, six changed and 283 were absent from that search. Nine of the 793 predate 2025. The two comparison columns distinguish the earlier review version from presence in the earlier search. An ID outside the primary-source list can still belong to an existing report, as with [RUA-RSI](https://arxiv.org/abs/2612.43061v1).

The [Awesome-RUA index check](awesome-rua.tsv) found the same 345 arXiv IDs as in the [morning directory](https://github.com/hushuguo/Awesome-RUA/blob/33a5b926aa3d1a04a97df8950c8d8d0beb9f2e0f/README.md#L69). Twelve predate 2025, 289 match a prior review and 44 have earlier screening records only. Prior locators start at the Atlas `updates` directory. The [new dated index](https://github.com/hushuguo/Awesome-RUA/blob/b5a3d50c1e13f3d44e27abc8d974fd7c3a04e80e/README.md#L69-L468) also lists [two reports without arXiv links](https://github.com/hushuguo/Awesome-RUA/blob/b5a3d50c1e13f3d44e27abc8d974fd7c3a04e80e/README.md#L85-L86). DM1-Flash and LightManip-0 already have reviews.

## Code, models and datasets

GitHub searches excluded forks and used repository push time. Three queries exceeded the 100-row page limit. Queries q3, q7 and q8 reported 118, 130 and 872 results. Six rows from six repositories carried push times after cutoff and were excluded. Of the retained repositories, 22 match earlier graph URLs and 12 have a commit from a separate lookup. We grouped names without regard to letter case and linked JayCheng113/Rehearse-4B to the renamed [RUA-RunUp](https://github.com/JayCheng113/RUA-RunUp/commit/da330f24dbb0bcf28073337d3e965875d2644a74). Several studies can share a repository.

Hugging Face searches paired ten terms with model and dataset listings sorted by modification time. Eight pages reached the 75-row limit. Fourteen datasets provided revision IDs and seven models lacked a revision in their listings. The search term RUA also matched unrelated names. The retained rows include those matches so the counts can be checked.

## Public discussion

The [X queries](social-scope.tsv) excluded reposts and used post creation times. They returned 88 and nine in-window results with two shared IDs. The first page of the first query included one post 31 seconds past cutoff and reached back before the window. A further page was available. Search can miss late-indexed releases, replies, aliases and quoted sources. The [direct arXiv links](social-leads.tsv) use aggregate counts with no post text or user identifiers. One link pointed to [PodeRUA](https://arxiv.org/abs/2612.45377v1), already in the arXiv search.
