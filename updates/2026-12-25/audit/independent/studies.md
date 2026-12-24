# Individual evidence reviews

[Decisions and short findings in both languages](review.tsv) · [Sources and edition dates](sources.tsv) · [Methods and limitations](README.md)

The numbers follow the original candidate list. A supporting item has a review depth for this check and no reading priority of its own. Study names in the source list include descriptive names for experiments without a formal title. All references to recalculation describe the published inputs.

## 1. SkyGen

**B · L3** · [Source](https://github.com/lllllllama/SkyGen/blob/ca17838c1ad0d1625f6918654a3026a3c9868e90/README.md#L77-L89) · [Comparison with Project MoMaInf](https://arxiv.org/html/2612.35350v1#S3.F12)

We traced a plan sliced from recorded actions, the latency sleep and the two hourly denominators. Eight scenes contribute eight layouts each. Both compared configurations rebuild scenes eight times. The reported attempt ratios recompute to 0.89, 1.40 and 1.76 at 0, 180 and 300 ms. The authors also disclose a separate 38-layout integrity check that excludes RGB. This is a scheduling experiment distinct from SpecRUA or FlashRUA inference.

One run per condition uses recorded actions and sleep. Concurrent slots change from eight to 32 alongside early stopping and asynchronous writes. No live Skydive endpoint was tested.

Match request concurrency and GPU capacity. Repeat with a live policy and report accepted unique demonstrations per hour.

## 2. RUA Sim Cockpit

**C · L3** · [Source](https://github.com/Yizhizhii/rua-sim-cockpit/blob/8f522282f69bfe27d67fca0bfaceaba668de0b6b/docs/blind_eval_fragile_summary.json) · [Comparison with Lessons, Not Gradients](https://arxiv.org/html/2612.27860v1#S4.SS3.p1.1)

The December 18 summary was published December 22. Four cards from human flask instruction transfer to a second simulated object. We matched task, variant and seed, checked the fracture counters and found 171 versus 122 API actions but 171 versus 158 underlying steps without and with experience. Unlike the frozen written lessons baseline, loading guidance enabled a new executable action. Attribution to memory alone remains unresolved.

The cards unlocked force control in all six treated trials. The only extra success came on the far-right cylinder. Breakage requires four consecutive high-force substeps.

Cross cards and macro availability on held-out objects. Compare low-level steps and breakage alongside API calls.

## 3. OpenRobotHarness

**B · L3** · [Source](https://huggingface.co/datasets/vincentzkz/openroboharness_robolab/blob/639a78dffa226bc9cda9c0a5e9b7abb51dffb890/episode_results.jsonl) · [Comparison with ARP-Agent](https://arxiv.org/html/2611.05155v2#S4.T6)

This is the TARS Robotics result recorded under vincentzkz, separate from similarly named harness decision models. We verified five distinct run indices per task. Averaging raw scores yields 95.54 points. Applying the pinned evaluator’s full-credit rule reproduces 98.45. The median within-episode wall-to-simulation ratio is 66.25. A disclosed gripper force and contact override and the absence of an equivalent continuous-clock run prevent direct ranking against ARP-Agent.

Nineteen successes store scores below one. The evaluator gives every success full credit. The three-camera RGB system uses modified gripper physics. These runs leave live-clock performance open.

Repeat with identical gripper settings and advance physics during inference. Preserve raw fields and the evaluator revision.

## 4. STACK

**B · L3** · [Source](https://github.com/nideaspl/STACK/blob/e05b4a45d5efe567dfa664a9b206202b7e696569/task_experiment_log_full.csv) · [Comparison with EmbodiedEvo](https://arxiv.org/html/2610.18867v2#S4.SS5.p3.1)

The dissertation prototype uses executable JavaScript skills on a physical five-axis arm. We counted the level-four rows in both April logs, verified the pre-trial file counter and counted 41 proposed skill calls. The logger matches names before the human confirms execution, so that count cannot prove use. Prompted human verdicts and resets are separate fields. The later README warns of inconsistent level-three labels. We excluded those rows and treated the December documentation as clarification of an earlier experiment.

A human labeled success. Both logs peak at eight prompts, though the released skill logger allows 20. The logs do not establish a benefit from earlier episodes.

Run the same agent with an empty, a writable and a frozen populated library. Archive the initial files and count interventions.

## 5. RoboDojo Real

**B · L3** · [Source](https://huggingface.co/datasets/se3labs/real-robodojo-eval-gpt-6-3-astra-zeroshot/blob/a00b4a03a886e6a5482a06cb5258565b0d542ee7/meta/episodes/chunk-000/file-000.parquet) · [Comparison with LongRua-Mech](https://arxiv.org/html/2612.36158v1#S4.SS6.p1.1)

We checked 100 distinct benchmark IDs from one station and a common 900-second limit. The recordings total 22.93 hours. Packing and stacking averaged 42.5 and 53.5 points with no full completions in either set of ten. SE3 defines progress by the milestone still true at the end. The hardware result complements simulated termination audits. No observation establishes why the policy stopped or whether the recording gaps affected control.

The end code alone cannot establish an explicit success claim. Five recordings have missing camera data. We checked metadata without rescoring footage or matching simulation starts.

Preserve the stop event, exact agent message, final milestone and independent verdict. Match layouts before testing simulation predictions.

## 6. OmniDive

**A · L3** · [Source](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement) · [Comparison with VLALagBench](https://arxiv.org/html/2611.03103v2#S4.SS3.p4.1)

The ten-task comparison uses five states per task on one RTX PRO 5000. The executor skips expired action indices and discards queues at age 16 ticks. In a separate 180-pair study, the median age of the first action using a new observation fell by about 200–212 ms. The aggregate mixes 80 development, 80 held-out and 20 confirmation pairs. The authors’ split reveals a reversal hidden by the pooled estimate. Worker retirement alone cannot measure this.

Blocking scored 50/50 at 9.2 Hz with paused physics and 30 denoising steps. Three-step replacement also shortened committed packets to two ticks. We checked code and author tables without rerunning the policy.

Cross replacement depth and committed horizon. Timestamp actual commands and measure recovery on unseen perturbation tasks.

## 7. RoboDive v2

**B · L3** · [Source](https://github.com/VisionChengzhuo/robodive-v2/blob/5e2b4660894389833456bf3a14dff40891c728cf/README.md#L68-L79) · [Comparison with HexaShell v4](https://arxiv.org/html/2610.23479v4#S4.SS8.p5.1)

This HexaShell extension comes from VisionChengzhuo, separately from OpenDCAI/Robodive. Both systems used seed zero and layouts 10–14 for 34 tasks. One egg-holder layout is absent. The aggregate counts imply nine pairs failed in both modes. We checked routing and the separate real-time server, whose 4,000-step stress budget yielded 31/32 versus 29/32 on LIBERO-Pro. Per-episode RoboDojo timings were unavailable for independent recount.

One of 170 planned pairs is missing. The 95% interval spans −5.92 to +7.10 points. Reasoning effort and monitoring also change. The 20 Hz test was a separate LIBERO-Pro study.

Hold effort and prompts fixed. Publish all pairs, including failures and wall times under a continuously advancing clock.

## 8. AirDive · RGB-D

**A · L3** · [Source](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37) · [Comparison with Smoke Before Fire](https://arxiv.org/html/2612.24820v3#S4.T3)

The public draft and technical report share a study. We regrouped the archive by layout and arm. Visual confirmation added 80 images and repeated the continuation decisions. On 31 matched controls all four variants passed 30. Earlier LIBERO-90 development records answer a different question. Expansion raised 28/90 to 51/90, all gains among the first 29 seen starts with identical commands on the other 61. Seven expanded successes occurred with a closed gripper.

The 40 cases came from 735 lifts in 751 starts. Only 29 triggered an actual retry. In three separately forced misses a retry recovered one placement within 220 steps and two within 300.

Freeze the alarm and compare continuation, verification and retry on untouched layouts. Track surviving placements through withdrawal.

## 9. Skydive Car Assembly

**Supporting material** · [Source](https://github.com/GehaoZhang6/skydive-car-assembly/blob/886ab5dc8fac05adb9b5c92f32e9f5b6e9676d37/assembly/session.py#L145-L178) · [Comparison with Auto-Insert](https://arxiv.org/html/2612.22108v1#S4.SS2.SSSx3.p1.1)

We inspected the chassis-frame fit test, absolute axle dot product, visual-only shaft and installation state machine. The maximum coordinate error differs from a 6 mm radial bound. A recent fit while grasped overrides an out-of-tolerance pose at release, then the simulator locks the part. The authors disclose assistance. Their median 118 seconds and 56 clicks pertain only to this setup. The repository lists other tasks without corresponding trial evidence.

The arm and grasp use physics, while the shaft has no collision shape. Individual run logs are absent. Contact engagement and retention were untested.

Log the last valid pose and the pose at release. Add a separate collision-enabled insertion test and verify engagement after withdrawal.

## 10. KnowinAgent-Uni Lite

**Covered by KARD** · [Source](https://arxiv.org/html/2612.01893v2#S4.SS1) · [Comparison with KARD](https://arxiv.org/html/2612.01893v2#S6.T8)

The project page describes a forthcoming Uni report. Version two of arXiv 2612.01893 explicitly identifies KnowinAgent-Uni Lite as KARD-Uni Lite. We verified that main and uni-lite point to 5255884 while rsi points to af49ca4. The twelve Generalization tasks split evenly between standard and cluttered layouts. We reconstructed both published averages from task percentages and checked the per-episode worker lifecycle. No individual video adjudication was performed.

The submission creates a fresh worker each episode. The earlier RSI edition carried a frozen skill per task variant. A later 102-run diagnostic used local failures and extra prompt guidance outside the track rules.

Attach main and uni-lite at their shared revision to KARD. Label the RSI and diagnostic comparisons separately.

## 11. RoboParty Skydive

**B · L3** · [Source](https://github.com/Roboparty/skydive-RUA/blob/31199fc2e7154d96ed7731cc0c96e826104120c1/docs/robodojo/timings.csv) · [Comparison with RoboClock](https://arxiv.org/html/2611.32233v1#S5.T5)

We checked 24 local runs covering two backends, two interfaces and six layouts of one task. The 675 valid decisions include blank control times for unused replies. For 124 applied Skydive JSON commands, subtracting decision latency within each row gives a median 556 ms outside the response interval. Four lifts ended short of the 100 mm criterion, including one at 99.831 mm. The two reported medians use different denominators.

Each configuration ran once per layout with seed zero. The remote model’s exact input frame is unknown. The earlier button trials may also differ in prompts or network load.

Join frame IDs to executed steps and receipts. Repeat with matched prompts and transport, reporting idle steps and final lift error.

## 12. Skydive StreamRUA

**B · L3** · [Source](https://github.com/Mosi-AI/JevStream-RUA/blob/7d99668a239d219d40edfdb28998cba1b15a6487/docs/data/timings.csv) · [Comparison with StreamRUA](https://arxiv.org/html/2612.26902v2#S4.T5)

The original Mosi-AI Skydive-StreamRUA release is preserved at commit 7d99668 in the renamed JevStream-RUA repository. It is separate from the StreamRUA paper. Streaming reached revised control earlier in all 12 pairs. We computed median maximum displacement toward the old bin over the next 11 seconds from 20 ms samples, 168.7 mm serial versus 138.8 mm streaming. An earlier fresh-image study used four layouts twice and favored streaming in seven of eight comparisons.

Streaming could reuse a frame up to 12 seconds old and requested compact commands. Starts and audio matched, but motion before correction could differ. The simulator ran at 10 Hz control.

Match command format, frame age and motion at correction. Measure displacement toward the old target before reversal.

## 13. agentic-real2sim2real-dex

**A · L3** · [Source](https://github.com/Wen-HanHsieh/agentic-real2sim2real-dex/blob/583237a6471b98412c5b2b6efff130737e4e2c70/data/site_data.json) · [Comparison with RLE-Bench](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1)

The project site exposes both the development history and target submissions. We joined the published package prefix in the local gate, final verification and two target reports and counted the trial flags. The agent revised the simulated load response and adapted PPO. Trial conditions differ between environments and feedback can inform later attempts. This gap warrants testing simulator choice as well as random seeds. The rolling site date is a snapshot date.

Target feedback returned during development. These are small, unpaired simulator samples with different tests. No hardware trials.

Freeze both evaluators, repeat across development runs and reserve new target layouts.

## 14. Robodive

**B · L3** · [Source](https://github.com/OpenDCAI/Robodive/blob/2e83e77f89ae9e2b78238479fe54f87a2a03fe10/outputs/ablation_rtc_proprio/summary.json) · [Comparison with StreamRUA](https://arxiv.org/html/2612.26902v2#S4.T5)

The four-arm experiment fixes GPT-6.2 Astra, visual RGB-D, the asynchronous loop and the goal and long-horizon suites. From the 20 task keys we counted one gain and one loss for handover alone, three losses for the state stream alone, and two in each direction with both. Faster mean completion in the combined arm is too small to establish a benefit from one run. The separate 40-episode table cannot supply its baseline.

One trial per task at seed 42. The 33/40 headline includes easier suites under another run.

Repeat on disturbed trajectories and publish command application times at each handover.

## 15. skydive-linux-ur5e

**Supporting material** · [Source](https://github.com/Zeric-W/skydive-linux-ur5e/blob/7f775df1132dfbd4e30391fd0334d956034537ef/results/2026-12-17/review/check.json) · [Comparison with PCW](https://arxiv.org/pdf/2611.36808v1#page=8)

The original record says lifted, with placement and pass both false. Reconstructed controls match 57 observations. We checked the three clearance outcomes, including the two-axis edit at +0.817 mm. The replay shows how a decision could change while the observed outcome remains a failure. Preserve this as a counterexample to equating an edited replay with online recovery.

The corrected actions were inserted offline. The original client never executed them.

Test whether the agent detects and corrects these misses on unseen placements.

## 16. X5 Tabletop · Skydive

**B · L3** · [Source](https://github.com/by-luckk/skydive-robot-harness/blob/ecf475a40a99ffee8c6e2edd2f0bc834ea6732bb/tabletop/episodes.csv) · [Comparison with LIBERO-Industry](https://arxiv.org/html/2610.16782v2#S4.SS2.p1.1)

We grouped all 96 released records and tested the opening criterion separately. The published scorer requires release, zero arm-contact samples and at least three qualifying samples on one hand in addition to opening. The two failures above threshold both lack release. The observation and trajectory scripts execute without live model calls. The former Skydive label referred to the repository, not these tabletop trials.

Astra assisted development. The visual programs run alone with one pose per drawer fixture.

Vary pose within fixtures and compare release checks against independent contact traces.

## 17. BiGym2

**A · L3** · [Source](https://arxiv.org/html/2610.07594v3#S4.T2) · [Comparison with RLE-Bench](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1)

We matched success totals for every task and session between two independent public files. Each program gets 100 test seed IDs. A cold-start developer has 101,000 environment steps with 200 charged per reset. The policy runs without model calls. Opus reconstructs inverse kinematics in 24 of 27 strict programs. Table IV changes both access and environment build relative to Table II. Compare 53% and 76% within Table IV alone. The separate 420-session index includes 10 unscored or crashed sessions.

One demonstration video per coding session versus 60 demonstrations for learned policies. The tool comparison uses another build. Dishwasher closing has a fixed reset.

Repeat development with equal observation and demo access, then change the whole-body controller.

## 18. agentic-sim2real-repro

**Supporting material** · [Source](https://github.com/tzhazuma/agentic-sim2real-repro/blob/49e5205cf4bddfb670f02a532b8b9862385b5c4d/results/Skydive_RUABench_like/rt_results_v1.json) · [Comparison with RUABench](https://arxiv.org/html/2612.25287v2#S5.T2)

We recomputed the outcomes from the episode arrays and inspected the clock and coordinate logic. The Qwen arm evaluates two screen tasks at five trials per cell and roughly 0.9 seconds per action. The nonperiodic results file contains an empty VLM section. The lightweight proxy illustrates stale clicks but would duplicate the clock question with weaker physical evidence.

No official RUABench task was run. The nonperiodic sweep uses a scripted policy.

Test a delayed command on a simulated robot with a physical completion check.

## 19. DexTutor

**A · L3** · [Source](https://github.com/dextutor/dextutor.github.io/blob/6a46e6e90994a35e71c45d47964b529c8b150a2f/index.html) · [Comparison with Agentic Data Curation](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1)

The solver can read the check but cannot edit it. A separate spec writer accepted 16 revisions, 14 stricter. Two human judges both confirmed 52 of the 58 passing traces. The agent and teleoperation comparison over 29 tasks uses five demonstrations and three seeds, giving 12.7% and 14.1%. The four-task RL experiment instead uses 50 per task. We computed first crossings separately for each task. These sample savings exclude teacher development cost.

One run per curve. The five-demo comparison on 29 tasks is inconclusive. No hardware success denominator is available.

Freeze a separate test judge, repeat policy training and measure how many task programs yield robust students.

## 20. Real2Prim2Real

**B · L2** · [Source](https://www.appliedintuition.com/research-blog/primitive-simulation-models-for-contact-rich-rl) · [Comparison with Litchi](https://arxiv.org/pdf/2612.38163v1#page=11)

Applied Intuition describes a blocking lip that prevents early engagement, followed by a coupled helical joint advancing 2 mm per turn. Gears and connectors have distinct engagement rules. We checked each transfer panel separately from the peak 547× throughput headline. Real2Prim2Real is retained as a search alias. The article supplies neither an autonomous agent study nor a measured hardware transfer rate.

These are simulator transfers. Trial counts and physical success rates are missing. The peak batch throughput comparison uses a different setting.

Replay misalignment and jamming near the switching boundary and compare against physical contact data.

## 21. SkydivetoLab

**B · L3** · [Source](https://github.com/SII-ESILab/SkydivetoLab/blob/5f080f8b9109bd1a3aa13b14471ad20fcfaee5d7/data/paired.json) · [Comparison with RUIBench](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1)

The authors’ SII-ESILab technical report revises the earlier HaochengWang23 archive. Recounted the newer 108 rows and checked screen coordinates against shuffled button bounds. Of 674 labeled goal-only replies, 174 missed the named button. The first cap command selected open grippers in 9/36 goal-only and 36/36 guided trials. The older archive’s 15/35 lost letter successes belongs to another panel. Neither figure measures a live agent recovering from a changed screen.

The 108 trials share 36 runs with the 200-trial main study. After the first divergent click, the fixed replies describe the original screen.

Branch at the first mismatch and allow a fresh observation before the next decision.

## 22. Simple-RUA · OneTN

**B · L3** · [Source](https://github.com/Lin-future/simple-rua/blob/22bf5b0c9bb4c38be11eb4635563ed57243bf72b/README.md) · [Comparison with PEAR](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1)

Lin-future and OneTN publish one project. The model card uses an earlier title and the paper is pending. Junshan-Huang’s SimpleRUA is separate. Counted 1,680 trainable and 80 probe-only task starts in the updated manifest. The 240 held-out starts use IDs 11–16 with zero pool overlap. The scorer selects strict_no_release for Settled and caps Spatial first success at 2,200 steps despite 2,800 executed. Aggregate success remains author-reported. PEAR uses a different interface. Three single physical trials cannot establish deployment reliability.

Inference pauses physics. Scoring allows ten times the standard step budget and checks goal and speeds after ten idle steps without requiring gripper release. The held-out starts reuse training tasks.

Match interfaces and budgets, then report goal persistence after release with the simulation clock running.

## 23. RoboDojo 22×50

**Supporting material** · [Source](https://github.com/lylechan42/Robot-Agent-Atlas/blob/c56f27aca7846b0c05036a0ec9ed2c6b2843559c/updates/2026-12-22/audit/recheck-hf-local.txt) · [Comparison with Astra trials](https://arxiv.org/html/2609.24170v3#S7.p1.1)

Tested pinned direct and Atom exports and the dataset API without credentials. Each returned HTTP 401. The same author’s public Auriga partition-3 archive has ten tasks and three seeds, a different population. The older six-arm selector used Atom v5. Its frozen tables show 564 versus 553 on 1,100 identifiers but 517 versus 521 on 734 jointly scored identifiers. This selector was the Atlas audit’s calculation. No primary-source reread or independent score recomputation is claimed.

Pinned raw tables now return HTTP 401. Shared IDs alone cannot confirm identical states, budgets or actual skill invocations.

Recover the original dataset and reconcile the missing scores before comparing selection rules.

## 24. RoboLumine

**B · L3** · [Source](https://github.com/eniac-xi-wang/RoboLumine/blob/eaaa93729f78b98b0bce27c4f6002d9d12ac1d3a/docs/data/paired.csv) · [Comparison with Think SteerACT Verify](https://arxiv.org/html/2612.24688v2#S4.SS3)

The project adapts Lumine 2 memory and uses Fast-RUA rollouts for training. Each row pairs two policies. Across all 100 recovery starts the counts are 72 versus 41. Conditioning on each policy’s own recorded drop gives 70/83 versus 41/75. Restricting to 64 shared drop IDs gives 54 versus 36. The bundled evaluation code requires a valid drop for recovery credit, while two RoboLumine CSV successes lack one. The CSV and post-drop measure therefore need distinct labels.

Training, camera access and control cadence differ. Recovery after a confirmed drop uses different subsets of the 100 assigned starts.

Hold camera count, action frequency and training data fixed while varying memory and viewpoint separately.

## 25. AgentDexter

**B · L2** · [Source](https://github.com/AgentDexter-Robotics/agentdexter-robotics.github.io/blob/31b739654e88cc17a56df626e0d9c4dd9df7a8a1/index.html) · [Comparison with DexSkydive](https://arxiv.org/html/2612.30130v1#S4.T1)

The page lists paper and code as forthcoming and cites 2027. The evidence date follows the public commit. Parsed the chart data without running JavaScript. Ten trials per task with GPT-6.3 Astra give HexaShell without skills 15, Pure AGP 19, the shared executor without planner 20, and AgentDexter 25 out of 30. Table IV separately reports 1,024 rollouts per pose method and drops of 12.7%, 5.6% and 1.1%. Only aggregate counts were available. The pose tests do not establish whole-task transfer.

All five additional planner wins came from the screwdriver. The page provides aggregates and examples. External baselines use different tools.

Pair unseen tools and starts and track whether held poses lead to successful contact and task completion.

## 26. RT-AgentBench

**B · L3** · [Source](https://github.com/ErinYu/rt-agentbench/blob/3b6c6c0774ac30f968a008495e15d6d389c18a81/examples/sweep.csv) · [Comparison with RUABench](https://arxiv.org/html/2612.25287v2#S5.T2)

Recomputed deadline counts from the aggregate rates and checked the scripted scheduler. Each supervisor starts its next decision after the previous one returns. A 500 ms check first samples the moved target at 500 ms, while the 350 ms check samples at 700 ms. Median response is 550 versus 600 ms after the shift. The metric uses the first non-wait decision based on a post-shift frame. Fast-RUA and RoboDojo integrations do not enter these results.

The same 20 seeds recur on a scripted virtual tabletop. The 177 rows summarize 3,540 episodes. Model and hardware behavior remain untested by this sweep.

Sweep the timing of disturbances against the observation cycle and log the first corrective motion.

## 27. IEEF

**Supporting material** · [Source](https://github.com/oj-afraid-student/Temporal-Feedback-for-Robot-Use-Agents/blob/b0c591db8a3181fcc62546384348bec56dcdd4b1/pairs.csv) · [Comparison with RoboVerify](https://arxiv.org/html/2611.40769v3#S6.SS0.SSS0.Px3.p1.1)

The anonymous repository uses TemporalEEF as its package name. Its creation metadata dates the public record to December 20 despite the January commit timestamp. Checked the 20-step cap, largest signed opening change and task totals. Mean task score was 76.875 versus 21.875, with 823 versus 542 calls across the eight tasks. These scores are not success rates. Applying the opening rule offline cannot identify its effect on decisions.

There is one trial per harness on each of eight tasks. Opening does not establish object release or damage. Raw trajectories are absent.

Align jaw events with object motion and compare execution feedback with and without reminders under equal call budgets.

## 28. LIBERO-Safety RSI

**B · L3** · [Source](https://github.com/Kitty051201/aspire-rsi/blob/7c6e3678e2f79123e7fb0c4219d4aa02d1944464/results/cases.csv) · [Comparison with Robota-RSI](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1)

This is an independent ASPIRE-based application with GPT-6.3 Astra revising code offline. Matched the two L2 exports by task and state, with 600 steps per trial and corrected contact checks. Of the two lost successes one was a book and one a bowl. Bowl states 0 and 2 gained violations. The native checker missed state 0. L0_heldout covers only 150 rows and records 116 safe wins. It should not be pooled with selected development trials or L2.

Both new violations occurred on previously failed bowl runs. Contactfix-v2 checks physics substeps. The 200/200 L0 score reflects development selection, and automated review of the improvement process is only proposed.

Keep separate transition tables for task credit and prohibited contacts on fresh, hidden starts at a fixed scoring revision.

## 29. Real2Sim Solver

**B · L3** · [Source](https://github.com/SamdianJ/real2sim-solver/blob/9a0eea79b288871a1d543216a18c27771b70dc3c/evidence/C17/audit.json) · [Comparison with Agentic Real2Sim](https://arxiv.org/html/2607.19190v5#S4.SS2.SSS0.Px1.p1.1)

C17 is a separate physical test in the Stone repository alongside the C10 tray case. Recounted opposing thumb and index loads each above 0.065 N with cup clearance above 5 mm in the two windows. Rebuilt per-finger sets from inclusive event intervals. The collision cut preserved 132 generic positives and no cup positives. The 289 fixed-control perturbation runs contain 77 failures, using synthetic variations on one fitted reference. No learned policy transfer was tested.

One fitted trajectory in MuJoCo 4.1. The nominal inclusive event ranges yield 136 positive finger-frames versus 140 in the summary. Counts agree with collisions off.

Resolve the four-frame discrepancy, then test unseen motions with object-specific loads and measured clearance.

## 30. VLA Praxis

**B · L2** · [Source](https://github.com/ZIYUEZHANG0731/VLA-Praxis/blob/70d9501d7414bd5e8f599f3cfcc410e433b2127d/README.md) · [Comparison with Agentic Data Curation](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1)

The software citation dates release to December 19. The December 21 commit documents the ablation. Qwen3.6-27B plans demonstrations through RPent. The π₀.₅ student runs alone at evaluation. The four recipes across five seeds total 16,000 student trials plus 200 base-policy references. The fixed-budget demonstrations start at reset and exclude rescues. The separate frozen comparison uses 100 starts eight times each and 69,718 versus 134,786 training frames. The site’s synthetic examples cannot reproduce the historical results. Researchers chose the intervention and retraining rules.

The release lacks per-seed results. The separate two-round test nearly doubled training frames and lost 40 bowl-placement successes despite a net gain of 45 over 800 trials.

Freeze a blind layout panel and compare replay, fresh demonstrations and teacher takeovers at equal frame and update budgets.

## 31. RUA Research · Qwen4

**A · L3** · [Source](https://github.com/siddhartha-yz/RUA-research/blob/e089a95f044e28a613e9a4193092d6667098e3ec/results/qwen4-rolling/tempo/grace.md) · [Comparison with AsyncRUA](https://arxiv.org/html/2612.35234v1#A4.T6)

This timing study is distinct from the repository’s Neso masking audit. Matched 132 pairs and linked the 120 timeouts across four replay conditions to extended records by action hashes. In the separate 24-layout test, early movement versus waiting scored 95 versus 53 at ten seconds and 111 versus 114 at twelve. In the 32-layout panel, separate early grasp and placement signals, grasp alone and waiting scored 171, 139 and 105 of 256 at twelve seconds. Requiring 50 further stable checks left 147, 119 and 90.

The timing swap is a post hoc 50 ms simulation replay. Only 132 of 144 cases produced both decisions. The extra eight seconds extend timed-out trajectories. Live arms generated fresh reasoning.

Predeclare multiple deadlines and report wrong lifts and sustained placements alongside paired live and replay results.

## 32. Embodied Bench · Reset

**A · L3** · [Source](https://github.com/SII-ZhangYiFei/embodied-bench-mujoco/blob/41966b6c623aa53077974a3365ea6abdc2757f97/docs/physics/scale/all.md) · [Comparison with LIBERO-Industry](https://arxiv.org/html/2610.16782v2#S4.SS2.p1.1)

This December 24 release extends the reset audit with policy rollouts. Recounted 2,440 rows and aligned reference IDs to the v3 preflight. Of 978 rejected attempts, 158 succeeded in the original profile. On the remaining 60,022 pairs, 4,252 original wins were lost and 3,882 gained. Of 24,981 screened reference wins, only 17,916 met every original reset predicate. All three simulated force spikes above 100 kN in a drawer task earned task success. No real force measurement validates the thresholds.

Initial poses can differ at paired IDs. Reset checks, control, approach speed and contact response changed together. The thresholds are simulation diagnostics. Only 121,016 of 122,000 attempts reached a policy action.

Cross the reset and control changes at matched physical starts and calibrate the contact diagnostics against hardware.

## 33. Robot Success Audit

**A · L3** · [Source](https://github.com/oniani1/robot-success-audit/blob/8ea4998a70c662ad84290b3831125e6153621c85/basketball/paired-test/learning/README.md) · [Comparison with RSIJudge](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1)

The public article includes a distinct paired imitation experiment. We matched 500 records per arm by fit, seed, task and object coordinates. A clean event requires contact-free descent near the center. The final-step rule reverses the physical ordering. The authors also describe a release omission in their own draft checker. Rebuilt v2 policy runs and the v3 learned comparison remain separate. No independent simulation was run.

Centering and releasing after first credit changed 81.5% of training actions. Any passage counted 475 for the edit, including rim overlaps. Measuring full return continues beyond the usual stop.

Record first credit, release, contact-free passage and final state separately before ranking demonstrations.

## 34. GlideRUA

**B · L3** · [Source](https://github.com/SanMumumu/GlideRUA/blob/0c234726e7ca1f159a91144f03fa6c088ece4a9b/logs/iccv_realtime_preempt.json) · [Comparison with SpecRUA](https://arxiv.org/html/2612.14929v1#S4.SS2.p2.1)

We checked all 60 unique method, task and seed records and the executor. RT-1 had five replacements, RT-2 had two replacements and three stops. Only RT-3 required lifting and placing a cube within 15 seconds. Baselines used blocking calls. The K=4 method also passed one of eight perturbed LIBERO-Pro cases. These measurements support a runtime comparison, with no common-input ablation isolating preemption.

The runtime extrapolates target velocity and uses exact goal coordinates after a switch. On eight standard LIBERO tasks at seed 0, GlideRUA passed none and SpecRUA passed two.

Match observations, extrapolation, review calls and prompts. Toggle replacement and measure the first corrected movement.

## 35. Robota-SD

**Covered by Robota-PD** · [Source](https://github.com/robota-ai/robota-pd/blob/39c3a524e66bffc8c09b0a546b3125e23561b0a0/index.html) · [Comparison with Robota-PD](https://raw.githubusercontent.com/robota-ai/robota-pd/4fc59eb55be1b7404a601c3160be0ebe2454b9bf/index.html)

The Dec 23 rename commit connects both names. The Dec 24 table identifies official Stage 1 weights. The Dec 23 and 24 curves are byte-identical. We summed 600 teacher hours and the cumulative 4,111.91 student hours, avoiding double-counting Stage 1. Eight rollouts per side share a start. Teacher success can reward a failed student trajectory. A student success against eight teacher failures gets a larger advantage. The four-suite Fast comparison is a separate experiment.

The Dec 22 reproduction used 224 steps and 4,022 hours for 17.53%. The 291-step result was already in the Dec 23 resource. Lite and PEAR differ in perception. Official weights used over 13,000 hours.

Match perception and the full teacher and student budget. Evaluate each reward change on untouched starts.

## 36. Skydive-GripDeck

**B · L3** · [Source](https://github.com/sfliucug-tech/Skydive-GripDeck/blob/4e94e931c6806bfc0042725e0bd8aaea682fbb3e/README.md) · [Comparison with RUIBench](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1)

We joined stage C pairs by task and seed, checked reset digests, recomputed the exact McNemar test and joined the later retention audit. A first credit occurred 71 vs 75 times. With around half a second extra holding, eight vs nine lost success and three were censored. Treating censoring as failure changes discordance to eleven gains and seven losses. Earlier G1 demonstrations use another protocol.

One Skydive session could carry experience across trials. Commands omit reasoning and step-size choices. The paired two-sided p-value was 0.344. The extra hold hit the horizon in two button and one click runs.

Reset the agent between matched starts and measure decision time, first credit and retention under the same hold budget.

## 37. XR-1 · Failure recovery

**B · L3** · [Source](https://huggingface.co/spaces/mobile-agent/xr1-sim-failure-recovery/resolve/9a7cb68188b2cf22be7613e153511050f2603140/index.html) · [Comparison with RoboHarness-Zero](https://arxiv.org/html/2611.30550v1#S4.SS5.p2.1)

We parsed 17 sessions with 86 development runs in the first pass and 43 on retry. Five initial recoveries and two more after retry led to seven handoffs. The long successful handoffs required 374 and 1,563 XR-1 steps. The author used fresh simulator replay and a native task check after a model-written recovery criterion. Multiple attempts and privileged access constrain comparison with live intervention.

The programmer read simulator state and scorer code. Six retries changed CPU allocation, speed instructions and run limits. The failed stirring handoff logged 2,400 steps including recovery against 1,073 originally left.

From each failure snapshot, compare immediate continuation, a program finish and handback under equal remaining budgets. Stratify by unfinished work.

## 38. Microcosmos · RoboLab-120

**Supporting material** · [Source](https://huggingface.co/datasets/MicroAGI-Labs/microcosmos-nano-robolab-120-results/resolve/bde4e299ecfdee20d07b02d390d11d64b3df3437/episode_results.jsonl) · [Comparison with ARP-Agent](https://arxiv.org/html/2611.05155v2#S4.T6)

We checked unique task and run IDs and grouped contradictions by task. ButterAboveRaisin and MustardAboveRaisin account for 15 of the 17 partial-score successes. The release includes timings and failure reasons but no controlled intervention. We found no link identifying this exact MoT evaluation with the separate Microcosmos reasoning model card. Keep the data available for evaluator audits.

Four scores are missing. The release provides a single policy run set without a verified equivalence between score and task completion. These disagreements alone cannot diagnose incorrect labels.

Trace the goal predicates and score definitions for the 60 disagreements before using either field for acceptance.

## 39. Physical AI Safety · AEGIS

**B · L3** · [Source](https://github.com/Shaswat2001/safety-leaderboard/blob/a17e1d60cf74f31df124bdcd6e0eac4e5a7d1429/leaderboard/safelibero_long.json) · [Comparison with LEASH](https://arxiv.org/html/2611.14115v1#S5.SS2.p1.1)

This independent evaluation credits VLSA/AEGIS 2512.11891. We joined four tasks, two levels and three trials per nonrandom policy. The earlier 077452c snapshot yielded 54 vs 43 completions and 5 vs 10 safe completions, with equal horizons documented for four policies. Updated records at 5a518ee and a17e1d6 give 55 vs 70 and 5 vs 15. The runs changed along with horizon documentation, so the reversal cannot be attributed to horizons alone.

Three trials per policy, task and obstacle level. IDs do not guarantee identical states. OpenVLA lacks an explicit horizon. OpenPI finishes 14 vs 11 despite fewer collisions.

Archive state digests, executed actions per call and intervention logs. Report safe completion, new failures and avoided collisions separately for each policy.

## 40. Ultrafast-Embodied

**B · L3** · [Source](https://github.com/ultrafast-embodied/ultrafast-embodied/blob/582229304b28c576f6187780c3dbcff95a3f6b34/README.md) · [Comparison with Lento 1.0](https://arxiv.org/html/2612.18627v2#S5.SS1.SSS1.p3.1)

Both Lento systems used BF16 TP8, two cameras and asynchronous observation over ten tasks with five starts each. The 3.56× ratio covers planner prefill and decoding. The 2.42× check uses only five replans in three pairs on task 0 with another observer protocol. On 5090, the archive averages two length summaries, each a median of three process P50s over 200 calls. The page attributes 4090 optimization to agents. Public history does not verify autonomous development across models.

The 2.05× ratio weights intervals. Motion is excluded. The 5090 archive passes 15/20 numerical checks and records 447/500 separate successes versus 453/500 on the page. The site labels 5090 development as human-guided.

Match runtime precision and disturbances under a live clock. Measure observation age, corrected motion onset and paired task outcomes alongside the generated patches and human reviews.

## 41. ApxInf · GR00T port

**C · L3** · [Source](https://github.com/infinigence/ApxInf/blob/28d8d3073a68ff482f35e21c0a661297b21d07c7/doc/gr00t-n1.7.md) · [Comparison with APXInf-RACE](https://arxiv.org/html/2612.20788v1#S6.SS2.p1.1)

This is a local precision comparison distinct from APXInf-RACE cloud routing. We checked the September table, current benchmark implementation and porting workflow. The September instructions say the official processor supplied fixed tensors. Current code constructs tensors in memory, while the report explicitly preserves old results. Neither setup includes raw observation preprocessing. Operator replay and numerical checks are workflow instructions, with no verified per-change attribution.

Inputs start at host tensors and stop after action readback. The current synthetic runner retained an older table originally documented with processor tensors. No paired rollout logs or autonomous port history accompany it.

Compare fixed traces with captured inputs, then test paired starts under a running clock. Log agent proposals and manual edits separately.

## 42. EmbodiInfer · RLinf

**A · L3** · [Source](https://github.com/BUAA-CI-LAB/EmbodiInfer/blob/3de90b810a0c1ae1b84ea9e8d3a726f8073c490f/docs/proposals/0008-kernel-tuning.md) · [Comparison with Anydev-Auto](https://arxiv.org/html/2612.10445v2#S4.F3)

We matched all eight promotion IDs in the installed profile to the report and inspected the numerical gate. Two of ten selected tasks yielded no accepted kernel. The tuned attention prefix cost 0.67 ms versus 0.49 ms using deployed Triton despite a faster isolated comparison against Torch. The Orin study used recorded inputs. GR00T BF16 with four denoising steps reached 1.288× full prediction speedup in a different H200 study. Its eight-environment PPO change was within reported noise.

Operators were selected by developers. Clocks were unlocked and checks used the same mixed precision. A separate GR00T test cut the GPU segment from 44.5 to 23.5 ms at batch eight, while four-H200 PPO medians were 14.7 vs 14.5 seconds per iteration.

Judge candidates against the deployed kernel and the complete policy. Then measure training time and closed-loop regressions under the same simulator load.

## 43. flashflow-vla · Triton

**Supporting material** · [Source](https://github.com/ell-hosse/flashflow-vla/blob/4bb657698bf46f195f863068a227c76edde71060/README.md) · [Comparison with FlashRT-PAI](https://arxiv.org/html/2610.24349v2#S4.T6)

We checked the synchronized timing loop and the same-noise evaluation path. Summing all fold counts confirms 160 correct actions per sampler. Four-step graph replay reduces the marginal gain from 7.95× against eager to 1.13× against graph, reversing at one step. The benchmark reports a single NVIDIA GPU under WSL2. A RosVLA dataset accompanies the underlying policy, with no evidence here of an agent developing this kernel.

The image features were cached. The evaluation compares PyTorch and Triton samplers offline. Movement, capture, goal completion and the effect of graph replay on live control were unmeasured.

Include image encoding and measure control intervals against the graph baseline before testing goal completion.

## 44. PhyDive

**Supporting material** · [Source](https://github.com/manifoldai-research/phydive/blob/8551edd75aa12a87ed38c430ea9a94b87b83fe90/index.html) · [Comparison with StreamRUA](https://arxiv.org/html/2612.26902v2#S4.T5)

We checked the original table, instructions and current repository description. On intent changes the system pauses, resets tracking and discards late replies. The two comparison endpoints use looser deadlines. The separate matched decoding replay reports 2.39× median single-stream throughput, without trial-level links to task outcomes. We found a project and demonstration release with no public condition matrix sufficient to compare physical response times.

Submission can precede physical motion. The project redraws the curves, projects 0.44 s for GB200 and provides no trial counts or episode records. Two Franka demonstrations do not establish an aggregate success rate.

Use a common switch time and deadline. Record old motion stopping, stale reply rejection, new motion onset and eventual completion.
