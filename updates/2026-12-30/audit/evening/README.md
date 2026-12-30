# Evening update · 30 December 2026

[Timing and completion](../../runtime.md) · [选优与校准](../../selection-zh.md) · [Study decisions](review.tsv) · [Affected studies](peers.tsv) · [New citations](citations.tsv)

## What changed

This pass added 20 independent studies, two companion resources and 121 located citations. It updated six existing studies and reviewed 50 previously graded entries. Seven of those entries already had a review in the [earlier topical pass](../README.md). The combined day has 44 changed nodes and 61 distinct reassessments. The [day’s graph](../../network.json) retains the original IDs and history. The [intake](intake.tsv) and [reviews](review.tsv) in this folder refer to the evening pass only.

- [RS2R](https://arxiv.org/html/2612.46234v1#S4.T4) replaces the Human2Sim preview as primary evidence and moves from C to B. The paper keeps the original five performances and adds repeated hardware tests and calibration with fixed trajectories. Some runs contributed to fitting. Among near-successful versions the simulation ranking deteriorates. The [selection note](../../selection.md) explains why this limits what can be delegated to simulation.
- [Robota-PD](https://arxiv.org/html/2612.46308v1#S4.T1) and [Instant-RUA](https://arxiv.org/html/2612.46283v1#S4.T4) now point to formal papers under their project IDs. [PreAct](https://arxiv.org/html/2612.34891v2#S4.T3) is the new title of FoCo-WAM. The contact gains and the decline on free-space tasks remain. [E5prit](https://arxiv.org/html/2612.43366v2#A1.T1) changed nine of its online task rates. [DRUA](https://github.com/SMU-DIGA/drua/blob/be386ae40e63604f91751b78c96177199fe6acf2/data.json) advanced to another accepted generation on RoboDojo.
- [Robo-Pi](https://henryliu0405.github.io/robo-pi/blog/#supplement) retains B/L3. The supplement adds a convenient way to inspect shared successes, with the measurements already in the paper. The repository still pointed to the reviewed revision. A second resource links the [PRIORA fall replays](https://github.com/EchO-NN/PRIORA/blob/c368d9f85284b27631c21dc57ea2b28184819509/docs/results.md#L68-L102) to the existing study. They restore three missing progress values while retaining the original failures.
- All 20 new admissions are B, 13 at L2 and seven at L3. No shortlist position changed. L3 identifies code or individual records checked. No training, simulation suite or hardware experiment was independently rerun.

## What to read first

| Decision | New evidence | Why keep the current priority? |
| --- | --- | --- |
| Should a simulator pick the policy for deployment? | RS2R tests many versions of one physical routine. Selection Regret measures choices on recorded video. | YUBI changes reconstruction inputs and tests hardware winners. TwinTrial compares simulation outcomes with physical outcomes on matched trials. The two new studies sharpen what to report while leaving the direct simulation tests useful. |
| When should a runtime act early? | ActAhead separates shared successes from newly gained and lost trials. The full variant also changes motion. Galbot-RUA reports serial and streaming aggregates. | S²Ctrl fixes a suggestion and varies its delivery time. LiveRUA keeps a larger controlled perturbation set than the independent four-block tracker study. |
| Can a coding agent teach a policy? | CGPL revises the teacher after student failures. Its [released loop](https://github.com/yutong021/CGPL/blob/e310fea8f3bee7715afc547bf004154cac1de2c2/cgpl/loop.py#L109-L157) can stop on perfect results on either split. The frequency of test-only stopping is unknown. | Agentic Data Curation traces a student's first divergence and evaluates revised demonstrations on independent scenes. WoRV-0 checks causal availability of labels but leaves the benefit of that check unmeasured. |
| Which prior skill should be used? | SchemaRUA compares versions by trying them in revisited conditions. Instant-RUA measures repeat use. | RoboRSI shows individual gains and losses under controlled skill composition. Testing prior versions consumes additional adaptation trials. |
| Is speed improving training? | RoboX reports a higher fraction of mixed-outcome rollout groups with identical Qwen starting weights. | RUA-R1 measures what actually entered training from different simulators. The RoboX comparison also changes the harness and action interfaces. |

## Search scope and limitations

We resumed from the last broad search at 23:15 on 29 December and set the cutoff at 18:09 on 30 December 2026 in Asia/Shanghai (10:09 UTC). Earlier public backfills and revisions are included. The prior Sim-RUA search was topical and is preserved. Verification continued after the cutoff. First submission, publication in the daily listing, publication on social media and entry into the Atlas can occur on different days. The Robo-Pi article uses its intake date. The RS2R project retains the earlier Human2Sim date.

- [arXiv](arxiv.tsv) includes 1,609 unique IDs returned by five overlapping discovery feeds and ten ID batches. We checked all 819 previously indexed arXiv IDs against the returned versions. [Eleven versions changed](versions.tsv). The latest timestamp returned in this scan was 29 December at 18:54:39 UTC. Results after this point may not yet have been announced. [Query log](queries.tsv) includes feed and Hugging Face requests.
- [GitHub search](github.tsv) collected 1,149 rows before deduplication across 22 repository queries. Five exceeded the 100-result page. [Pinned project heads](projects.tsv) cover 38 targeted checks, including the leaderboard and Awesome-RUA. We verified the public Galbot project source, the ActAhead trial ledger and the independent LiveRUA fork separately. [Hugging Face](hf.tsv) lists 27 distinct in-window registry hits before relevance filtering. Search hits are candidates only.
- [X coverage](social-scope.tsv) includes 54 distinct in-window posts across three queries with overlap. [Screening](screening.tsv) includes web queries, primary leads and deferrals. Posts supplied leads only. Search indexing, privatized links, unannounced revisions and incomplete result pages limit coverage. The WoRV-0 site failed a direct check, so the entry uses the paper. AlphaBrain 2.0’s prompt latency comparison leaves open how often asynchronous overrides improve completion.
- The dated papers and resources retain their own source hashes. The [citation ledger](citations.tsv) counts located references only. Comparisons between studies and links to associated data are separate. The community labels were checked after 32 new clustering runs at the default resolution. Labels and reading grades do not determine membership.

## Six checks of published results

Use Python with lxml. Place the public inputs named in each manifest in a directory called INPUT. Resolve GitHub blob links to the file at that revision. For the last two checks use the dataset locations in [review.tsv](review.tsv). The DM1 digest applies to the uncompressed member output/episode_results.jsonl in the pinned archive. We read that member using a byte range. Raw trials, posts and papers are not redistributed.

| Script | Input | Checked results |
| --- | --- | --- |
| [paired.py](paired.py) | [Trial CSV, both E5prit versions and DRUA snapshot](paired-inputs.tsv) | [ActAhead pairing, nine updated rates and accepted generations](paired.txt) |
| [selection.py](selection.py) | [ArmnetBench scores, labels and durations](selection-inputs.tsv) | [Eight judges plus a duration rule](selection.txt) |
| [probes.py](probes.py) | [REAL tables and gripper ledger](probes-inputs.tsv) | [Paired door outcomes and command retention](probes.txt) |
| [recount.py](recount.py) | [LAW and DriveSys² tables](recount-inputs.tsv) | [Camera sensitivity and changes in route outcomes](recount.txt) |
| [dm1.py](dm1.py) | [DM1-Flash archive](https://huggingface.co/datasets/TalentBoy/robolab-results-dm1-flash/tree/bb1251898fe92bdfdca871ad39844dd34c7ee7aa) | [1,200 trials and field disagreement](dm1.txt) |
| [wild.py](wild.py) | [RoboWild table](https://huggingface.co/datasets/cuikq/robowild-rua-trajectories/blob/664c0dda6dd9382d6df939263b967395f7ac61d7/scoreboard.csv) | [Task-matched prompt comparisons](wild.txt) |

```sh
python3 paired.py INPUT
python3 selection.py INPUT
python3 probes.py INPUT
python3 recount.py INPUT
python3 dm1.py INPUT/episode_results.jsonl
python3 wild.py INPUT/scoreboard.csv
```

The ActAhead comparison follows the [published filters](https://github.com/thr-0731/ActAhead/blob/8b5783a12b24916b216dd25cbe09f8dc816eec6c/experiments/report_flow.py#L37-L66). With a disturbance, it conditions on both sides receiving it. We used 51 matched target moves and 45 matched destination moves, smaller than the 52 and 50 assigned starts in the front-page table. Only 38 of the partially completed switch schedules pair. We report that comparison separately from matching by task label in RoboWild, where physical initial conditions are unknown. The arithmetic mean of rounded E5prit dimension rates can differ from the published overall rate in the last decimal place.
