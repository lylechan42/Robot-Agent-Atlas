# Reviewing skill, simulator and evaluator changes

[Field note](../../iteration.md) · [Chinese edition](../../iteration-zh.md) · [Intake and evidence locators](../../iteration-intake.tsv) · [Recounts](results.txt)

## Scope of the refresh

Searches ran on 23 December 2026 from 17:34 to 17:41 UTC+8 against Atlas revision f59706e. The preceding publication was at 16:33. We overlapped the earlier window for code and data to catch late indexing. All 16 newly reviewed papers were public before the preceding publication. They are backfills. Some code and dataset changes are more recent.

- The [query ledger](discovery.tsv) covers eight arXiv category lists, three arXiv searches, Awesome-RUA, eleven GitHub searches and 38 Hugging Face searches. We also followed primary sites and references. The [screen](screen.tsv) records discovery separately from adoption. It includes 1,719 distinct IDs across searches, category pages, direct lookups and public links. Entries marked discovery only have no new grade. Query caps, aliases and unavailable repositories limit recall. X search returned HTTP 402.
- The [version check](versions.tsv) matched all 597 existing papers keyed by arXiv ID. Six later versions were already documented in the [earlier ledger](../../midday-versions.tsv). We retained those specific evidence versions. Existing project aliases include StreamingRUA and RUA-Arena.
- The [repository check](projects.tsv) began at 03:00 UTC. We queried 177 public repository paths for up to 30 recent commits each. Three queries were unavailable. Twenty-two paths returned activity. Redirects can identify the same repository twice. The [hub check](hubs.tsv) includes model, dataset and candidate collection paths. We received 46 metadata responses. Five queries returned 401, including two collection routes. This does not establish access restrictions on their underlying releases.
- We compared content changes with the existing claims. The RoboAgentLab platform, PyRUA-Lean and Loop-RUA records were revised. New evidence includes the RUA-Arena adapter, PRIORA command termination and the Robota-PD replication. Documentation or demo updates alone did not change grades. An unchanged paper ID does not imply a frozen implementation.

The map has 627 papers and technical reports plus 241 resources. Natural clustering returned seven groups. Fifteen of 32 runs gave seven groups, fifteen gave eight and two gave nine. The selected run maximized modularity. The earlier whole-body group mostly joined skill development. No community or quota determines priority.

## What changes the reading order

**TouchICL, S/L3.** The published transitions expose both gains and losses across repeated updates. The alert comparison uses the same starting state for each intervention pair. Its 175 outcome pairs, 172 displacement pairs and 110 call-count pairs require separate denominators. The main benchmark used a fixed initial library. Its three-benchmark average is distinct from the evolution experiment. The physical comparison used different protective settings and human judgments. We inspected published results, not an independently trained system.

**USDCraft v2, S/L2 for the evolution claim.** An agent changes the machinery used to generate training environments. The authors evaluate fresh objects with the same validator, then change validation on a fixed set of outputs. This combination changes how a sandbox should test its own upgrades. The study used one evolution run. Separate L3 checks cover [compiler checks](https://github.com/NVlabs/USDCraft/blob/8522224eb333df7752bd7b8fe291720e3e54e467/usdcraft/compile/physics_checks.py#L1155-L1173), physical rules and the release inventory. The [SDK roadmap](https://github.com/NVlabs/USDCraft/blob/8522224eb333df7752bd7b8fe291720e3e54e467/README.md#L60-L67) leaves parts of the interactive loop open. The text-generated asset set has a separate origin from the controlled photographs.

**Other controls.** USDCraft v1 and SimNet++ test the relationship between geometry, physical stability and deployment. STRING and MXI SimWorld test the use of physical information at execution. BoTBench, Talk2Switch and LoopEngine change a program, a collector or a policy respectively. RobotArena 360 tests agent-written scorers against preferences. The six B additions narrow the scope to policy history, latent state, scan coverage and cross-domain evaluation. Earlier RobotArena and PolaRiS were used as context for the scoring and transfer comparisons. Their results are not extra trials of the new experiments.

The suggested reading budgets are exceeded by 11 S, 71 A and 85 B entries. We retained separate tests for outcome transitions, evaluator changes, skill acquisition, physical transfer and failure attribution. The [same-day reassessments](../../reassessments.tsv) combine all triggers. This pass reconsidered 32 prior papers. Seventeen already had other triggers and fifteen were newly affected. No grade changed in this pass. The earlier StreamingRUA promotion remains in the same daily batch.

## Calculations and caveats

1. We checked the published TouchICL totals against the initial count plus repairs minus losses. The illustrative one-sided tail sums binomial probabilities from wins through wins plus losses, following the optional [RoboAgentLab rule](https://github.com/RoboAgentLab/RoboAgentLab/blob/f12f20246b253b3387a23e4c75d9433acb9632be/packages/embodied/src/infra/gate.ts#L664-L705). The paper did not run that gate. This calculation assumes independent fair signs under the null. The repeated panel is clustered by task. It cannot resolve adjacent transitions or supply an independent model-selection test.
2. We recovered Talk2Switch counts by rounding each rate times its own group size and checking that each reconstructed count reproduces the published percentage. SHINE receives extra data. We converted the ten STRING rows to counts using twenty physical trials per task. The full comparison changes multiple components.
3. R2S-Eval Table II gives 42 paired success rates from independently trained systems. Its Table IV lists eight human-agreement values averaging 90.9375%, while the printed mean is 91.9%. We retained both. Soft-body Real2Sim-Eval lists 300 toy outcomes in Table VIII but describes 320 in the text. We use the table denominator and cannot resolve the omissions.
4. Daily-10K lists 10,000 distinct IDs, paths and declared PhysX digests. We checked the presence of three files per object in the release index. We did not fetch asset payloads, verify their binary hashes or run interactions. Twelve family IDs and eleven use settings describe separate classifications.
5. RUA-Scope is evaluation-only. Source reports list warnings alongside passing validation. Marked recovery decisions inside failed episodes do not become successful training trajectories. We left the Loop-RUA batch incomplete. OAR renamed its FastRUA source. We recounted the [new index](https://huggingface.co/datasets/open-agentic-robotics/OpenAgenticRobotics/blob/6ed7c5b198bdeb80675769c07e3eb1940cef473d/sources/fastrua/manifest.json), which retained 3,557 unique records, 2,757 successful and 800 failed. The [OmniAct update](https://huggingface.co/datasets/xiangfan00/omniact-bench/tree/165e765408b76e24429fa1286bae76c1522ce84a) moved shard files and placed indexes in archives. Counts remain 2,800 numbered archives per group. We preserved the previous ID inventory at its original revision. Matching archive counts cannot prove matching contents.

For code and data with an uncertain release day, the node date is the inspection date. Live sources may change. No policy training, simulation rollouts or hardware tests were repeated in this review.

## Verify published numbers

Use Python 3.10 or newer. Save the public sources from [sources.tsv](sources.tsv) under the filenames in its first column. Set INPUTS to that directory. From the repository root run

```sh
python3 -B updates/2026-12-23/audit/iteration/recount.py "$INPUTS"
```

Compare the output with [results.txt](results.txt). The script checks source bytes. For revision-pinned dataset API responses, it checks the revision then hashes the sorted file paths joined by a single line feed without a trailing newline. This excludes changing traffic metadata.
