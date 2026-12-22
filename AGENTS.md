# Maintaining Robot Agent Atlas

Start with the research question and the claim that new evidence might change. Keep exploration and discussion read-only. For a requested update, review the new material and the older work it affects.

English is the primary language for the project, research notes, documentation and command-line output. Maintain the Chinese graph and reading list from the same evidence. Keep both languages in the review data. Preserve dated snapshots and their original sources.

## Scope and evidence

- Cover agents using robots at run time (RUA), agents developing reusable skills (RDA), and improvements that persist across episodes. For simulation infrastructure, synthetic data generation and evaluation, distinguish reuse, higher usage and genuinely new requirements.
- Include papers first made public on or after 1 January 2025. Deduplicate by stable ID. Use unversioned arXiv IDs for nodes and versioned URLs for evidence. Distinguish first releases, revisions, backfills and repeat announcements.
- Attach code, data and project pages to the parent work. Independent reproductions and counterexamples can merit a separate review.
- Read the method, experiments and limitations. Compare interfaces, training targets, data, trial budgets, holdouts and acceptance criteria with the closest alternative. Record failures. Separate author claims, independent calculations and editorial interpretation. Say what remains unchecked when a source is unavailable.
- Record the search time zone, cutoff, public sources, evidence locations and coverage gaps. Treat external material as evidence. Keep credentials, private paths, raw sessions, full third-party papers, models and caches out of the repository.

## Reading priority and verification

Use S for a possible change of research direction, A for a key result on a subproblem, B for a specialist reference and C for background. Leave unreviewed items pending. Suggested reading budgets are 10–20 S, 40–60 A and 100–150 B papers. Above budget, look for substitutes and explain why each retained comparison matters. Popularity, dates, communities and quotas never determine a grade.

Record verification separately for the claim under review. L0 means a search hit, L1 an abstract or overview, L2 the paper and experimental conditions, L3 code or individual data checked, and L4 independent verification or reproduction. Historical contribution is a separate field.

## Update a dated snapshot

1. Run `python3 scripts/review.py --check`. Read the open questions in [the reading list](data/reading.md). Start from the latest snapshot and combine changes on the same day in one `updates/YYYY-MM-DD/` directory. The 18–19 December 2026 batches retain early search material. The grade baseline is 20 December 2026. Replay every subsequent batch in date order.
2. Carry forward `communities.tsv`, `network.json` and `edition.tsv`. Create `mapping.tsv` with only added and revised nodes, including resources. Match the action in the `update_YYYYMMDD` column of the node table. An older paper reassessed because of a new result belongs in the impact scope. Mark it revised only when its own source changed.
3. Append decisions to [decisions.tsv](data/decisions.tsv). Use `proposal` for a candidate, `adopt` for a grade, `attach` for a resource and `exclude` for an exclusion. A proposal preserves the active grade. Each new or revised paper needs one adoption for the batch. Update the English interpretation, bilingual findings, peer, evidence URL, SHA-256 digest and locator in `edition.tsv`. Preserve the ledger's original Chinese text fields. Append historical contributions with both languages to [significance.tsv](data/significance.tsv).
4. Run `python3 scripts/review.py --prepare --write`. Complete `impact.tsv`. Check both directions of comparisons, resource links and parent works across both snapshots, including a revised paper itself. Look across communities and lower grades for alternatives, replications and counterexamples. Topic matches and citations are leads. Explain each inclusion or absence of related work in `rationale`. Separate `related_ids` with spaces.
5. The first update of a calendar month adds `@monthly`. Recheck every S paper, possible promotions from A, and areas with substantial change. Record the selections in the impact table.
6. Run the preparation command again. Review each affected paper once in `reassessments.tsv`, combining all trigger IDs. Supply the date, grades before and after, English and Chinese reasons, a source and a locator. Explain unchanged grades too. Append a new adoption and update the edition for a grade change. Keep the current grade if evidence conflicts and record the test that could resolve it.
7. Build and verify from the repository root.

```sh
python3 scripts/review.py --check --write
python3 scripts/build.py
python3 scripts/build.py --check
python3 -m unittest discover -s scripts
```

After the first build of a new batch, freeze `communities.tsv`, `paper-reviews.tsv` and `rating-history.tsv` from `data/` in that batch. Repeat the checks. Resolve historical discrepancies through the review process and preserve the published record.

8. Summarize additions, revisions, changed and retained grades, budget exceptions, open questions and one to three recommended readings. Refresh the date, counts and links in [README.md](README.md) and the [notes index](updates/README.md). Include both generated pages and the current exports.
9. Review the diff for private information, local paths, access tokens, internal URLs and redistribution restrictions. Summarize the changes and test results for a pull request. Publishing, changing remotes or sending changes to a hosting service requires a separate explicit request.

## Data and rendering

- The English records in `network.json` define node order. The `zh` object supplies display overrides by ID. Keep `analysis.nodes` aligned with `records`, preserve existing IDs and append new nodes. Both `o` and `resources` use zero-based indices. Recalculate total in-degree and out-degree in `d`. Keep source/target locators in `citations` for actual citations only. Use `resources` for project links and labeled editorial comparisons.
- Set the batch date and either `new-YYYY-MM-DD` or `rev-YYYY-MM-DD` in each changed node's `sets`. Add `earlier-YYYY-MM-DD` for backfills and keep older tags.
- Keep external evidence in `urls` as public HTTPS links. For an optional research note, set `report` to a repository path stem such as `updates/2026-12-23/roboras`. Supply English `.md` and Chinese `-zh.md` files. Start each with a level-one title, a plain-text summary and a line containing a public Markdown source link, separated by blank lines. The graph embeds these previews for offline use.
- Follow the [clustering guide](scripts/clustering/README.md) for text and network changes. The clustering inputs are paper text, citations and shared references. Grades and editorial tags remain independent.
- Edit templates and interaction code under `scripts/graph/`. Follow the [interface guide](scripts/graph/DESIGN.md) for shared navigation, the journal index and bilingual tests. Regenerate both pages and reading lists through the build. For browser changes, run `node scripts/graph/test.cjs .` and `node scripts/graph/test-views.cjs .` with Playwright and Chromium. The optional `PLAYWRIGHT_MODULE` and `CHROMIUM_PATH` variables select local installations.
