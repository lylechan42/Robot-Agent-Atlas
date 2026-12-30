# What does the simulator verify?

30 December 2026 · [Map of 38 related nodes](https://lylechan42.github.io/Robot-Agent-Atlas/?rn-scope=sandbox-feedback&rn-priority=all) · [New decisions](review.tsv) · [Affected studies](peers.tsv) · [Selection record](../../competition.tsv)

An optimizer needs a direction that improves the next step. Search needs a way to reject fragile plans. Evaluation needs evidence that a selected controller still works on hardware and that finished work survives until delivery. The units of evidence change at each stage.

| Question | English | 中文 | Independent checks |
|---|---|---|---|
| How useful is the contact gradient? | [Toccata](../../gradients.md) | [训练成本](../../gradients-zh.md) | [Training and threshold costs](gradient.txt) |
| Which plan survives placement error? | [Simify](../../search.md) | [搜索与复验](../../search-zh.md) | [Three studies](search.txt) |
| Does the simulated winner transfer? | [Raiden 2.0](../../raiden.md) | [真机选型](../../raiden-zh.md) | [Rankings](tri.txt) and [index coverage](coverage.txt) |
| How many acceptable units remain? | [DeployBench](../../orders.md) | [工单产出](../../orders-zh.md) | [All 180 endpoints](orders.txt) |

## Decisions

This addition contributes 18 new B studies, two refreshed records and four linked data resources to the combined daily snapshot. We revisited 34 existing studies, including five already reviewed on other questions earlier today. No priority changed in this pass. The 80 selections remain at 19 S and 61 A. Among the additions, start with Toccata for a controlled comparison inside the same learned dynamics, SIMPACT for its physical proposal ablation and the DexRetargetBench protocol for independent reruns. Treat the ∇PO and ∇Mimic motion experiments as overlapping evidence.

- Toccata and Simify receive B/L2. The first separates ways to train reference tracking. The second measures candidate reliability in the same geometry used during search. Neither tests a developer agent choosing its own training procedure. VerifLM remains the first comparison for physical selection across uncertain parameters.
- Raiden retains B/L3. The linked hardware records qualify the pooled result but do not identify the cause of rank reversals. YUBI changes reconstruction conditions. PyRUA-DataFarm isolates observations on five tasks. The new resources attach to the existing Raiden study, including a gated listing with metadata only. The paper and simulator remain linked. See [TRI’s unchanged evaluation path](https://github.com/TRI-ML/raiden-sim/blob/07f9be16cc6e1dc1b325002f7eb8b5718d6049f9/raiden_sim/policy/episode.py).
- DeployBench retains A/L3 for order accounting. RoboClock remains a separate A for elapsed-time experiments. [Atlas at Hyundai](https://bostondynamics.com/blog/actions-and-agents-for-long-horizon-work/) adds real intervention data but lacks independent order records. No matched performance comparison between these works is implied.

The new [13 citation links](citations.tsv) point to bibliography entries. Additional links between studies are editorial comparisons. Resource links do not imply independent replication.

## Verification

These are local checks of public results, source and metadata. No new training, physics or hardware trials were performed. Save the named upstream inputs in a local directory. The [input manifest](inputs.tsv) records retrieval time, HTTP status, digest and URL. All reproducible scripts run offline.

### DeployBench

From this folder, run `python3 orders.py` for an offline recount using the [original endpoint table](../../../2026-12-23/audit/deploybench-cells.tsv) and [five additional rows](new-cells.tsv). Each row holds observations on seeds 0, 1 and 3. To check all 180 against the viewer, save the [official page](https://robotdeploybench.org/) as deploy.html and run `python3 orders.py deploy.html`. Compare with [orders.txt](orders.txt). The supplied HTML must contain the same cases and identical retained units, ticks and stopping reasons. The latest 15 are a separate Opus 5.6 run on another machine. The [protocol](https://robotdeploybench.org/protocol.html#opus-56) gives the 677/1,047 count and excluded restarts. Neither can be reconstructed from endpoint fields.

The [scoring source](https://github.com/robotdeploybench/deploybench/blob/32cc46d77bca68a614aab474af8b2cc0e9bde87e/deploybench/evaluation/protocol.py) matches the earlier digest. We reran the [original monitor probes](../../../2026-12-23/audit/deploybench-monitor.py) against that file. These exercise synthetic states and the 165 historical endpoints. The 0.914% expert throughput is author-reported. The public viewer alone cannot verify all expert times.

### What do the contact-gradient comparisons measure?

Run `python3 gradient.py INPUT` with lxml. Save the arXiv HTML for [Toccata v4](https://arxiv.org/html/2612.06199v4) and [NablaEngine v1](https://arxiv.org/html/2612.14423v1) in INPUT as `2612.06199v4.html` and `2612.14423v1.html`. The [calculation](gradient.py) uses the displayed means, so [differences and ratios](gradient.txt) can vary slightly from those based on unrounded runs. No training, hardware trials or per-seed reanalysis were performed.

- [Toccata Table I](https://arxiv.org/html/2612.06199v4#S4.T1) tests 50 challenging bimanual training motions under randomized conditions. Using PPO inside the learned model gave 32.9% tracking success. Differentiating through that model gave 52.1%, a gain of 19.2 percentage points. PPO in the physics simulator reached 46.4%.
- [Table II](https://arxiv.org/html/2612.06199v4#S4.T2) answers two cost questions. At 20 motions, first reaching DexMimic’s final training success took 22.3 GPU-hours for DexMimic and 0.80 for Toccata-WM, a 27.88× ratio. Their full runs took 23.1 and 10.8 GPU-hours, a 2.14× ratio. WM compute includes collecting reference rollouts and fitting the model. At 1,425 motions the threshold figure for WM covers only two of five seeds. The full-run training costs have a 5.22× ratio, while WM trails DexMimic on unseen objects by 0.4 points. The separate 72× fine-tuning claim in Figure 5c uses 20 unseen motions and is outside this calculation.
- [Table III](https://arxiv.org/html/2612.06199v4#S4.T3) measures each ablation against its own baseline. Stopping gradients at contact changes cost WM 7.4 points on 200 motions. Removing per-sample clipping cost Sim 19.7 points on 20 motions. These differences come from distinct experiments.
- [NablaEngine Table IV](https://arxiv.org/html/2612.14423v1#S3.T4) compares open-loop planners within a fixed time budget for each task. Fixed-step gradient descent tied CMA-ES on carrying but trailed it by 11.3 points on pushing. A later step-size schedule brought pushing to 99.2% without retuning the baselines.

### Comparing search results

Run `python3 -B search.py INPUT` with Python 3.10+ and lxml. Place `2609.33982v1.html`, `2512.05955v2.html` and `2609.33104v1.html` in INPUT. Compare with [search.txt](search.txt). The script checks published aggregates. It does not reproduce the simulations or hardware experiments.

- [Simify, Table I](https://arxiv.org/html/2609.33982v1#S5.T1). Averaging three normalized simulation scores gives 64.0 without final validation and 87.5 with it. Cantilever gains the most, 40.3 points. This tests selection under placement noise. Simulation evaluation reuses each method’s search meshes. Hardware progress is reported separately.
- [SIMPACT, Tables 3–4](https://arxiv.org/html/2512.05955v2#S4.T3). Inverting the reported rates at ten trials per task gives 10/70 without rollout context, 32/70 without iterative refinement and 50/70 in full. The three shared default results agree across tables. Increasing proposals from ten to twenty raised pushing success but lowered bowl stacking from 6/10 to 2/10 and rope shaping from 9/10 to 8/10. These differences do not establish which individual trials changed.
- [VPTwin, Table 2 and Appendix E](https://arxiv.org/html/2609.33104v1#S4.T2). The script finds the unique integer counts matching each success fraction and the reported precision, recall and F1. Across these separate hardware tests, SIMPACT accepted five failed plans and VPTwin accepted none. VPTwin accepted just three of seven cup plans. The critic audit completed rejected plans for testing. Normal execution would stop. Stage decomposition and demonstration guidance also differed between planners.

### Raiden 2.0

Run `python3 tri.py INPUT` with Python 3.10 or later. Save each public file in INPUT under the name at the start of its line in [tri.txt](tri.txt). The log gives each SHA-256 digest and source URL. The benchmark uses the 20 December configuration. The script checks 35 distinct scheduled starts per task and split, all 180 task/policy/world/split cells and the duplicate ID exports. It stops on missing cells. The published arrays lack individual bank IDs, so this verifies counts and aggregates, without reconstructing matched episode outcomes.

The five policies have the same pooled order by rubric progress in both worlds. Across nine tasks the mean Pearson correlations are 0.8214 ID and 0.8622 OOD. Selecting the highest mean progress separately on each task returns the hardware leader on 6/9 and 7/9 tasks. For Build Sprinkler ID, π0.5 leads Flex-π by 0.95 percentage points in simulation but trails by 49.52 points on hardware. These are sample rankings with no significance filter. Of 90 unordered policy pairs per split, 77 and 79 agree strictly. One OOD pair ties in simulation. MMRV uses the directed comparisons in [§5](https://arxiv.org/html/2612.36361v1#S5).

Counting progress equal to one reproduces all 180 printed success percentages in [Table 11](https://arxiv.org/html/2612.36361v1#S15.T11). The site's separate success field disagrees with those counts in 11 cells. In the separate [Sort Utensils study](https://arxiv.org/html/2612.36361v1#S7.SS2), real successes agree under both definitions at 5/40 and 12/40. The co-trained student's twin result is 12/40 by the site field and Figure 4, but 8/40 by full progress. Three selected previews mark 0.8333 as a success. The cause remains unresolved. The reported ninefold speed ratio compares successful real medians across two sessions, 287.9 s for the teacher (16 timed successes in 35 attempts) and 32.1 s for the student (12 in 40). The video gallery is selected and cannot estimate the effect.

### Raiden initial-condition coverage

[TRI dataset card](https://huggingface.co/datasets/TRI-ML/raiden-multitask-eval-rollouts/blob/d1956db048b4a47777594766251b799007a3bb5f/README.md) · [Recount](coverage.txt) · [Offline script](coverage.py)

Toyota Research Institute’s [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) release plans nine tasks, 35 in-distribution (ID) and 35 out-of-distribution (OOD) conditions each, and five policies. The two public episode indexes contain **2,919 of 3,150 planned policy runs**. These are 2,327 LeRobot rows and 592 ASPIRE verdicts. Keep the 231 absent rows out of success denominators. Three human successes have progress below one, so substituting a progress threshold for the verdict changes the count.

The LeRobot file labels tasks by instruction. Shared distribution and condition IDs establish an unambiguous mapping from nine instructions to nine ASPIRE task names. We then intersect the full **task, distribution and condition ID** across policies, rejecting duplicate runs and duplicate keys within a policy. Four LeRobot policies share 578 conditions. Adding ASPIRE leaves **546 (256 ID and 290 OOD)**. The formal evaluation ID and station agree within each of these groups. The metadata cannot establish exact physical resets.

Two ID tasks have 35 scored rows per policy but different sets of identifiers. HangMugs shares 28 across the five policies and PlaceTeaBagInTeapot shares ten. Their respective unions have 42 and 60 keys. The union of 624 keys across the entire release therefore cannot serve as a count of covered slots on a single 630-condition schedule.

Of the 546 shared conditions, the ASPIRE index flags 482 with trajectories, including 476 direct matches and six matched by timing and trace. Keep all 546 for verdict coverage. We did not inspect any trajectories, images or simulation assets, or compare policy success rates.

To reproduce, save the pinned [ASPIRE index](https://huggingface.co/datasets/TRI-ML/raiden-multitask-eval-rollouts/resolve/d1956db048b4a47777594766251b799007a3bb5f/aspire/episodes/index.parquet) at `INPUT/aspire/episodes/index.parquet` and the [LeRobot index](https://huggingface.co/datasets/TRI-ML/raiden-multitask-eval-rollouts/resolve/d1956db048b4a47777594766251b799007a3bb5f/meta/episodes/chunk-000/file-000.parquet) at `INPUT/meta/episodes/chunk-000/file-000.parquet`. Run `python3 -B coverage.py INPUT` with PyArrow (tested with 24.0.0). Compare both SHA-256 digests and the counts with [coverage.txt](coverage.txt).

## Search coverage

Cutoff for candidate discovery was 30 December 2026 at 19:25 Asia/Shanghai (11:25 UTC). Verification and source retrieval continued after the cutoff. Records were checked against the [previous collection](https://github.com/lylechan42/Robot-Agent-Atlas/tree/dd93aa94bca4c0f8f13b524ef3386543937f4bd1). The corpus covers releases since January 2025. Source versions and source dates matter more than the day of discovery. For DexRetargetBench the date refers to the reviewed implementation snapshot.

- [Queries](queries.tsv) include three targeted arXiv searches returning [220 unique identifiers](arxiv.tsv), eight GitHub repository searches with [305 distinct repositories](github.tsv) and six public Hugging Face registry searches. The repository queries returned up to 100 results each. The logs show discovery, not full-text review of every result.
- [Screening decisions](screening.tsv) cover references, independent searches, previous coverage, deferred leads and rejected cases. Each of the twelve recommendations was adopted. [Intake](intake.tsv) records the controlling source and [reviews](review.tsv) supply the evidence boundary. Project pages, reported conditions and comparisons were checked separately.
- The actual training and submission packages were not rerun. The [DexRetargetBench protocol](https://github.com/DexRetargetBench/h2r-bench/blob/6adda6248e9ba84608a59bcb3aaec35b12774b46/docs/evaluation/leaderboard.md) separates author evidence, held-out controller evaluation and training reproduction. Its reference list alone cannot verify Toccata. For NablaEngine we inspected the [perturbation check](https://github.com/sailab-ai/NablaEngine/blob/9263880ec90d0d0ee4769910e23392dc91b96df6/scripts/gradient_check.py#L114-L175). The released engine differs from the modified simulator in Toccata.
- The two HTTP 401 responses are for gated Raiden simulation files. The public site and the ungated physical episode indexes support distinct checks. The private simulation trajectories were not used. No raw datasets, trajectory files, upstream source trees or model weights are included.
