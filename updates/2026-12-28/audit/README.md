# What survives a change of test conditions?

The [field note](../holdouts.md) asks whether a gain survives when the starts used to choose a change are taken out of its evaluation. [Review decisions](review.tsv) give the result, comparison, caveat and next test for each of the 21 entries. Each [source record](intake.tsv) identifies the artifact used for the decision.

The decisions here describe the [original evidence update](https://github.com/lylechan42/Robot-Agent-Atlas/tree/26ca8cdaf54d017276ab89baca9b4e2549603c46/updates/2026-12-28). The subsequent [shortlist review](../shortlist.md) compared all 245 S and A entries on the same day. The [combined history](../reassessments.tsv) records the final priority once for each affected study. Twenty entries were in both reviews.

A separate [MoMaInf review](momainf/README.md) at 21:51 UTC+8 adds the project website as supporting material and reassesses 12 studies, nine already covered on this date. The following search counts and initial decisions refer to the earlier window.

## Reading order

1. **[mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76)** separates 400 development starts from 1,600 other starts per model. We found 287 gains and 147 losses for GPT-6 Astra on the latter. A single total makes the change look much smaller than the number of affected starts.
2. **[DRUA](https://github.com/SMU-DIGA/drua/blob/ffdc0ee4b172de23328ac4b158a2c097a1f83b56/index.html#L171-L196)** records which changes the agent kept. Its five acceptances coexist with a drop in the third generation on unseen single-step tasks. The larger endpoint retest supports a gain. Its aggregate alone cannot tell us whether changing the practice method caused it.
3. **[SolveSim2Real](https://github.com/Ido-Zuk-Git/solvesim2real/blob/7f4e4b279769fe1434a96dd55038cf4131c7bffa/contributions/robocasa/open-drawer/2026-12-26-nevobiton8-r1/cases/open_drawer-R01/ruling.md#L36-L60)** tests whether correcting a drawer force changes outcomes. Planned and exploratory pairs answer different questions. The separate reviewer found 0/24 changes. A stronger coupled grip also opened the corrected drawer on seed 14. The available evidence does not establish a calibrated physical model or an accepted fix.

## A second check on speed

A [public observation](https://x.com/i/status/2137190446862639540) suggested counting a success only if it finished within 60 seconds. We checked the [release records](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/results/release_setting_episodes.csv) and added two more cutoffs. Each column covers 2,000 runs of mini-RUA. Each task has 50 starts. Times come from the recorded wall field. The comparison includes development starts.

| Recorded time allowed | GPT-6.2 Astra successes | Opus 5.6 successes | Tasks led by Astra | Tasks led by Opus | Tied |
| --- | ---: | ---: | ---: | ---: | ---: |
| 60 seconds | 1,138 | 522 | 35 | 0 | 5 |
| 90 seconds | 1,350 | 1,077 | 28 | 9 | 3 |
| 120 seconds | 1,441 | 1,349 | 19 | 16 | 5 |
| Original run limits | 1,584 | 1,871 | 3 | 27 | 10 |

This is a retrospective filter on the same runs. A deadline announced in advance could change the agent's behavior. The field does not measure physical action latency. No new robot episodes were run.

## Scope and decisions

The window starts after 27 December 2026 at 14:35 and ends on 28 December at 15:45, UTC+8. Retrieval continued afterward against the pinned revisions. The baseline is [338bf51](https://github.com/lylechan42/Robot-Agent-Atlas/tree/338bf515cbf7dcdd37bac487701a6a3a53528b53).

- The 17 additions comprise 12 new releases or results and five backfills. The backfills are mini-RUA, robocoder, Chamber, WorldComposer and RoboSimStudio. The cross-submission LIBERO comparison is a separate analysis. We attached the Native-RUA rollout file to its original study. OraSim was revised, along with the PRIORA and RUA-Scope resources. The PRIORA panel dates from 23 December.
- Seven additions received A and ten B. The two L2 reviews use the WorldComposer and DM1-Flash reports. The other 15 new studies reached L3 for specific code, tables or artifacts. No L4 claim follows from counting labels or inspecting code.
- All [29 reassessments](peers.tsv) held, including nine S, eleven A, eight B and one C. No new result displaced the leading evidence on repeatable hardware outcomes, transfer after skill development or matched evaluation clocks. The reading budgets remain exceeded. The seven A cases isolate harness choice, uptake of simulated advice, intervention losses, transfer after edits, explicit reasoning on hardware, data allocation and sensitivity to physics. Their strongest tests differ. B preserves narrower protocol and replication evidence. The decision for each comparison is in the linked table.
- [Seven citation locators](citations.tsv) come from the bibliographies of RoboSimStudio and DM1-Flash. Other new links label shared artifacts or editorial comparisons. The eight community names follow the greatest overlap with the previous groups. Grades play no part in clustering.

## Discovery limits

The [57 requests](queries.tsv) cover five arXiv searches, ten ID batches, 22 GitHub repository queries and 20 Hugging Face searches. The [arXiv screen](arxiv.tsv) contains 1,493 distinct IDs. All 773 previously tracked versions matched. The newest returned timestamp was 24 December at 18:59:57 UTC. The other 720 entries are leads. The two older papers came from separate follow-up reading.

The [GitHub screen](github.tsv) covers 645 public repositories returned within the window. Seven queries exceeded the first 100 matches. The [Hub screen](hf.tsv) contains 35 matching model or dataset updates from search pages capped at 75 per query. Direct lookups supplemented both lists. Push times and card edits alone do not establish a new experiment.

Two recent X searches covered robot-use agents, RoboDojo, RUA-R1, robot development agents, mini-RUA and DM1-Flash. They returned 48 distinct posts in the window after overlap removal. [Selected leads](leads.tsv) include a header-only leaderboard. The [execution](rua-screen.tsv), [development](rda-screen.tsv) and [simulation](sim-screen.tsv) logs preserve additional searches and close exclusions. Index delays, incomplete public results and missing repositories limit coverage. Screening did not confer a grade.

## What we could verify

- [OraSim](https://github.com/yunbeiz/OraSim/blob/025add4400ecd62e43cdffa57d729c11cbff2846/benchmarks/robotwin/README.md#L7-L61) reports 54.8% and 54.4%. The [published summary](https://github.com/yunbeiz/OraSim/blob/025add4400ecd62e43cdffa57d729c11cbff2846/benchmarks/robotwin/summary.py#L8-L21) averages tasks. The rounded task rows average 54.432% and 54.306%. We found feasible pooled counts under the disclosed episode ranges. Per-task counts are needed to identify the actual aggregation. Both seed manifests agree on their first 20 entries for each task and scene type.
- [PRIORA](https://github.com/EchO-NN/PRIORA/blob/cdb7b16cfbfa9fdfb2e6ed2418e9eff828197569/website/robocoliseum/results.csv) has 230 successes in 500 retained trials. Of the 270 failures, 238 earned stage credit and exactly four had stage equal to 1. The score averages 55.89 over episodes and 57.12 across the four dimensions. Five repeated starts had a previous scored failure. Only one of those ended in success.
- [RUA-Scope](https://huggingface.co/datasets/EricsXt/RUA-Scope-RoboDojo/blob/3efd0b38f94981c2741a9b19d2c35bc7a7204788/README.md#cli-v24-evaluation) selected 531 successes within the extended action budget. Of those, 251 finished within the standard budget. The selection omits the denominator needed to estimate a budget effect.
- [DM1-Flash](https://raw.githubusercontent.com/dexmal/opendm/68804d3efef1b905d115448aad725c11e43d6dd4/docs/paper/DM1-Flash-Towards-Dexterous-Intelligence.pdf#page=16) compares reasoning modes on hardware. The published simulation scores lack the same switch comparison. [S²Ctrl](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/s2ctrl/controller.py#L524-L545) records a literal zero in one stall field. For both systems the elapsed observation-to-action time remains an open measurement.

## Recounting published results

Use the [input manifest](sources.tsv) to retrieve each script's inputs under the given filenames. For GitHub file views, use the raw bytes at that revision. Check the listed SHA-256 digests. Run each script with Python 3 and the input directory as its only argument. Keep the accompanying [call index](call-inputs.tsv) and [LIBERO index](libero-inputs.tsv) beside the scripts. Source data and model files remain with their publishers.

| Check in manifest | Script | Expected output |
| --- | --- | --- |
| libero | [LIBERO and PRIORA](libero.py) | [Paired gains, time limits and stage credit](libero.txt) |
| calls | [Robot decisions](calls.py) | [Recovery, intervention and edit checks](calls.txt) |
| development | [Development budgets](development.py) | [Telos, robocoder and Chamber](development.txt) |
| simulation | [Scene and action evidence](simulation.py) | [Task means, asset checks and replay](simulation.txt) |
| orasim | [OraSim aggregation](orasim.py) | [Seed and pooling checks](orasim.txt) |
