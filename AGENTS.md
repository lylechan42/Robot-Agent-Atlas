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

Use **S** when a result could change a research direction. Use **A** for the first study to read on a concrete subproblem or a counterexample that changes how to interpret it. **B** is a specialist reference and **C** is background. The working targets are 15–20 S and 50–70 A, with **80 places shared across S and A**. Leave places open when the evidence is weak. The release check enforces the upper bounds only. B and C have no cap.

Start with a question and the strongest alternative already selected, across communities when needed. Identify what decision would change after reading the candidate. Compare evidence under matched starts, budgets, task definitions, holdouts, attempts and independent development runs. Check for regressions and alternative explanations. Prefer the most informative comparison. Keep both when each resolves a different uncertainty and state it explicitly. Keep an incremental detail or narrow replication in B unless it changes the decision. A verification level, popularity, publication date or remaining vacancy never earns a grade by itself.

### Maintain the shortlist on every update

1. For a new priority entry, name an incumbent S/A study addressing the closest question. An S promotion competes against an existing S. If full, identify what can leave, explain why, and reassess that work in the same batch. A candidate can remain B while the comparison is unresolved. Never drop a paper automatically.
2. Run `python3 scripts/review.py --prepare --write` after proposing the adopted grades. Complete the batch's `competition.tsv` for entries into, out of or between S and A, and revisions of a priority study. Include an explicit competitive review of a retained study by adding a row. Use the stable node ID, prior grade (`new` on first admission), final grade, a distinct peer ID, a question and a specific comparative reason in both languages. Use one shared question per problem. A demotion must point to a retained alternative. This peer answers what to read first. The original experimental comparison stays in `edition.tsv`. Keep study findings and depth unchanged unless new evidence supports a change.
3. Prepare again to populate `@shortlist` in `impact.tsv`. Include the previously graded candidates and competitors it names. Explain the selection and any cross-topic displacement. Merge its triggers with any other evidence reviews in `reassessments.tsv`, using one row per study per day. Keep both judgments when an earlier same-day review addressed a different question. Follow the ledger steps below. Re-run preparation and check for omissions before building. Both the local build and CI replay these decisions. The 28 December 2026 reset included that day's first admissions and compared all 245 initial priority studies against the retained set.
4. At monthly calibration, revisit coverage gaps and overlapping selections alongside the usual S review. Consider B studies whose limitations have been resolved. Grade changes preserve historical contributions, the evidence record and full-library access.

Record verification separately for the claim under review. L0 means a search hit, L1 an abstract or overview, L2 the paper and experimental conditions, L3 code or individual data checked, and L4 independent verification or reproduction. Historical contribution is a separate field.

## Update a dated snapshot

1. Run `python3 scripts/review.py --check`. Read the open questions in [the reading list](data/reading.md). Start from the latest snapshot and combine changes on the same day in one `updates/YYYY-MM-DD/` directory. The 18–19 December 2026 batches retain early search material. The grade baseline is 20 December 2026. Replay every subsequent batch in date order.
2. Carry forward `communities.tsv`, `network.json` and `edition.tsv`. Create `mapping.tsv` with only added and revised nodes, including resources. Match the action in the `update_YYYYMMDD` column of the node table. An older paper reassessed because of a new result belongs in the impact scope. Mark it revised only when its own source changed.
3. Append decisions to [decisions.tsv](data/decisions.tsv). Use `proposal` for a candidate, `adopt` for a grade, `attach` for a resource and `exclude` for an exclusion. A proposal preserves the active grade. Each new or revised paper needs one adoption for the batch. If a different source document appears later in that batch and the grade holds, append a `refresh` with the new source, locator and justification. Keep the adoption and any original grade change in the ledger. A change of URL fragment alone does not qualify. Update the English interpretation, bilingual findings, peer, evidence URL, SHA-256 digest and locator in `edition.tsv`. Preserve the ledger's original Chinese text fields. Append historical contributions with both languages to [significance.tsv](data/significance.tsv).
4. Run `python3 scripts/review.py --prepare --write`. Complete `impact.tsv`. Check both directions of comparisons, resource links and parent works across both snapshots, including a revised paper itself. Look across communities and lower grades for alternatives, replications and counterexamples. Topic matches and citations are leads. Explain each inclusion or absence of related work in `rationale`. Separate `related_ids` with spaces.
5. The first update of a calendar month adds `@monthly`. Recheck every S paper, possible promotions from A, and areas with substantial change. Record the selections in the impact table.
6. Run the preparation command again. Review each affected paper once in `reassessments.tsv`, combining all trigger IDs. Supply the date, grades before and after, English and Chinese reasons, a source and a locator. Explain unchanged grades too. Append a new adoption and update the edition for a grade change. Keep the current grade if evidence conflicts and record the test that could resolve it.
   A priority review uses `@shortlist`. For an explicit full-library review, add an `@scope` row to `impact.tsv` listing every previously rated study and any studies already adopted that day. Keep this list fixed for later intake. Use `adopt` for changes to earlier batches. For either type of review, if it changes a first adoption from the same day, append one `regrade` row with the new grade and both the comparison and evidence fields. The original adoption remains in the ledger. Record the transition in the same reassessment table.

7. Build and verify from the repository root.

```sh
python3 scripts/review.py --check --write
python3 scripts/build.py
python3 scripts/build.py --check
python3 -m unittest discover -s scripts
```

After the first build of a new batch, freeze `communities.tsv`, `paper-reviews.tsv` and `rating-history.tsv` from `data/` in that batch. Repeat the checks. Resolve historical discrepancies through the review process and preserve the published record.

8. Summarize additions, revisions, changed and retained grades, budget exceptions, open questions and one to three recommended readings. Refresh the date, counts and links in [README.md](README.md) and the [notes index](updates/README.md). Include both generated pages and the current exports.
9. Review the complete diff, including generated files, for private information, local paths, access tokens, internal URLs and redistribution restrictions. Follow the delivery rules below.

## Deliver a Research Graph update

Check `git config --local --bool --get atlas.autoPush`. When it returns `true`, automatically commit and push each verified Research Graph update without asking again. Honor any exception in the current request.

Only enable this clone-local setting with the owner's explicit authorization for recurring pushes. If the setting is absent or false, summarize the changes and checks for a pull request and require an explicit request before pushing.

- Finish the applicable review, build and test checks. Skip empty updates. Stage only this update, inspect the staged diff and run `git diff --cached --check`. Use the owner's public GitHub noreply identity for automated commits.
- Confirm the branch is `main` and the only push URL from `git remote get-url --push --all origin` is `https://github.com/lylechan42/Robot-Agent-Atlas.git`. Check that the outgoing commits contain only the requested update.
- Run `git push origin HEAD:refs/heads/main`. Never force-push. If checks fail, the target differs or the histories conflict, leave the changes intact and report the blocker.
- Compare `git ls-remote --exit-code origin refs/heads/main` with `git rev-parse HEAD`. Report the verified commit link and check results, or explain what remains unverified.

Each push to `main` automatically runs [Publish Atlas](.github/workflows/pages.yml). Follow the [release guide](docs/publishing.md) to verify the checks and the deployed revision. Keep lookups, discussions and screening read-only. Changing remotes, manually deploying Pages and other publication actions require a separate explicit request.

## Data and rendering

- The English records in `network.json` define node order. The `zh` object supplies display overrides by ID. Keep `analysis.nodes` aligned with `records`, preserve existing IDs and append new nodes. Both `o` and `resources` use zero-based indices. Recalculate total in-degree and out-degree in `d`. Keep source/target locators in `citations` for actual citations only. Use `resources` for project links and labeled editorial comparisons.
- Set the batch date and either `new-YYYY-MM-DD` or `rev-YYYY-MM-DD` in each changed node's `sets`. Add `earlier-YYYY-MM-DD` for backfills and keep older tags.
- Keep external evidence in `urls` as public HTTPS links. For an optional research note, set `report` to a repository path stem such as `updates/2026-12-23/roboras`. Supply English `.md` and Chinese `-zh.md` files. Start each with a level-one title, a plain-text summary and a line containing a public Markdown source link, separated by blank lines. The graph embeds these previews for offline use.
- Follow the [clustering guide](scripts/clustering/README.md) for text and network changes. The clustering inputs are paper text, citations and shared references. Grades and editorial tags remain independent.
- Edit templates and interaction code under `scripts/graph/`. Follow the [interface guide](scripts/graph/DESIGN.md) for shared navigation, the journal index and bilingual tests. Regenerate both pages and reading lists through the build. For browser changes, run `node scripts/graph/test.cjs .` and `node scripts/graph/test-views.cjs .` with Playwright and Chromium. The optional `PLAYWRIGHT_MODULE` and `CHROMIUM_PATH` variables select local installations.
