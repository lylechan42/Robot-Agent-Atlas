# Robot Agent Atlas · Reading list · 2026-12-29

[Research notes](../updates/README.md) · [Decisions](decisions.tsv) · [Review guide](../AGENTS.md)

887 papers and reports · 284 related resources · 0 unrated papers

S 19 · A 61 · B 645 · C 162

32 updates · 0 awaiting review (0 papers)

The shortlist compares studies addressing the same question. B and C remain searchable in the full library.


## Reassessments

0 changed, 56 unchanged, 0 unresolved.

- **RINSE** · B → B · RINSE remains B for hardware selection among successful demonstrations. The revised audit withdraws evidence of harm on a mixed pool, leaving a different use case from the original xArm experiments. (2026-12-29 · Triggered by 2610.17427 · [§§III–V, Tables II–IV, Appendix c](https://arxiv.org/html/2604.23000v1#S4.T3))
- **HINT** · B → B · Prefetch gains depend on planning latency. Contact counts in HINT depend on how often trials reach that stage. HINT stays B. Its v5 clarification changes how to read contact failures. The published table cells are unchanged and no matched test isolates low-level control at a common contact state. (2026-12-29 · Triggered by 2609.02653 2612.41960 · [v5 §IV-D–E, Figure 7, Tables V and S8. Matched all fourteen HTML tables against v4.](https://arxiv.org/html/2609.02653v5#S4.T8))
- **Show-Harness** · C → C · Show-Harness saves steps on a few plate tasks. HINT clarifies stage counts on another workload. (2026-12-29 · Triggered by 2609.02653 · [§3.2, §5.3.1, §6](https://arxiv.org/html/2609.10522v1#S3.SS2.p1.1))
- **HarnessPAI** · B → B · HarnessPAI evolves programs on multiple seeds. URAI varies runtime decisions while keeping tools frozen. (2026-12-29 · Triggered by 2609.39018 · [§§5.1–5.2, Table 6](https://arxiv.org/html/2609.29166v2#S5.SS2.SSS1.p1.1))
- **RACaP** · B → B · RACaP changes tools and routing after shared failures. Freezing the tools in URAI leaves that intervention untested. (2026-12-29 · Triggered by 2609.39018 · [§§3.4–3.5, 4.2–4.3, 5, Table 1](https://arxiv.org/html/2609.29394v1#S3.SS4.p1.1))
- **RLE-Bench** · S → S · RLE-Bench remains S for comparing development under fixed time limits and hidden perturbations. A certified controller on known dynamics supplies a different, narrower acceptance target. RLE-Bench keeps S for its hidden verification after development. Worker integration alone adds no independent scores. (2026-12-29 · Triggered by 2612.41600 roboagentlab-platform · [§§3.3, 4.3, 5, Fig. 5](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1))
- **HexaAnything** · C → C · HexaAnything retains its narrow five-seed holdout for a revised folding tool. The URAI comparison adds no folding trials. (2026-12-29 · Triggered by 2609.39018 · [§§5.2, 6.3, Table 5, Fig. 8, §8.3](https://arxiv.org/html/2609.35432v1#S6.SS3.p2.1))
- **URAI** · B → B · URAI retains its online versus prewritten test with fixed tools. A suggested response to an error changes feedback. HWM-0 adds a planner above a policy. The held-out layouts in URAI measure when an agent uses the same tools. Block swaps also drive the held-out online advantage. The two benchmarks and policies differ, so their effects remain separate. URAI stays B. The held-out contrast changes sign outside one task, and the displacement result covers two block tasks. It sharpens the conditions for online replanning without replacing the broader harness comparison. (2026-12-29 · Triggered by 2609.39018 2612.24933 goal4manip-r2 recovery-feedback-rule · [v2 §4.1 Tables 1 and 3, §§C.1, D.1 and D.3 Table 7, §5.](https://arxiv.org/html/2609.39018v2#S4.T3))
- **RoboRSI** · A → A · RoboRSI stays A for its 600 paired starts testing skill composition. Here the narrower mechanical test depends on repeated controllers and the public artifacts lack per-start outcomes. (2026-12-29 · Triggered by franka-rsi-v91 · [§4.5 Fig. 10 and Tables 1, 5. episode_gate.py lines 116–181](https://arxiv.org/html/2610.12424v1#S4.SS5.SSS3.p2.1))
- **RoboCombine** · A → A · RoboCombine supplies known switches and measures failures after handoff. HWM-0 changes guidance and switching together on a small selected panel. URAI concentrates its held-out gains on a swap task. RoboCombine keeps its isolation of control failures given the correct switches. (2026-12-29 · Triggered by 2609.39018 2612.24933 · [§§3.2, 4.2, 5.2–5.3, Tables 2–3, Apps. C.4 and D.1. README lines 285–297 and handoff_eval/hse.py lines 125–207](https://arxiv.org/html/2610.15425v1#S5.T2))
- **Smoothness audit** · B → B · Retain B and withdraw the old harm claim. The corrected experiment still concerns one mixed Can pool under a particular contact convention. CuraEval remains the broader first read for how evaluation choices affect filtering conclusions. The corrected records support the revised B review. The old 24% belongs to an implementation artifact. (2026-12-29 · Triggered by 2610.17427 smoothness-seeds · [§3.3, §§5–7, Tables 1–2 and 6–9, metrics.py lines 97–201, scores_mg.csv and both training tables](https://arxiv.org/html/2610.17427v2#S3.T1))
- **The Bitter Lesson** · B → B · The original six-task measurements stand. The reanalysis questions extrapolation to a task population without adding hardware trials. (2026-12-29 · Triggered by robot-leaderboard-noise · [§§3, 5, Figs. 5–6](https://arxiv.org/html/2610.25287v2#S5.p2.1))
- **CuraEval** · A → A · CuraEval retains A because an actual shared-seed re-evaluation reversed the apparent advantage. This reanalysis estimates how a different task sample could change certainty, with no observed independent panel. CuraEval retains the stronger comparison across evaluation settings. The goal-image study shows task sensitivity under one training seed. CuraEval stays A for testing ranking changes under different evaluation protocols on the same training seeds. The rotation error in the smoothness audit is a separate source of bias. (2026-12-29 · Triggered by 2610.17427 goal4manip-r2 robot-leaderboard-noise · [§§3.2, 4.1–4.5, Table 1, §5, re-evaluation and comparison scripts](https://arxiv.org/html/2610.38221v1#S4.SS5))
- **RSIJudge** · S → S · RSIJudge isolates permission to inspect criteria under fixed budgets. ActBridge shows the stakes of code review with several simultaneous removals. RSIJudge retains S because rescoring the same trajectories reversed the ranking. ImiAgent identifies an imitation criterion but publishes only inspected-run flags. RSIJudge keeps the more informative test of checker visibility because the audited prompts here already disclose conditions. (2026-12-29 · Triggered by 2612.41945 actbridge-review openeta-rl · [§§3.1–3.4, 4.2, 5, Table 1, Fig. 5](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1))
- **A2-MEAS** · B → B · A2-MEAS tests latent corrections to a frozen policy. URAI changes choices at the tool level. (2026-12-29 · Triggered by 2609.39018 · [§§2.1, 2.4, 6.3, Table 13, Fig. 14, §7.3](https://arxiv.org/html/2611.09124v1#S6.SS3.p1.1))
- **AMP1** · A → A · AMP1 remains A for separating textual notes from code-plus-notes on 42 tasks. This five-task ablation changes two memory records together. (2026-12-29 · Triggered by 2612.41662 · [§§2C, 4E, Fig. 4F–N](https://arxiv.org/html/2611.09892v4#S2.SS3.SSS0.Px1.p2.1))
- **Embodied First Exam** · S → S · Embodied First Exam retains S for manipulating state queries and resets. The worker code exposes access without quantifying its effect. (2026-12-29 · Triggered by roboagentlab-platform · [§§2.1, 3.2, Fig. 11(a), Appendix G, Table 5](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1))
- **PEAR** · A → A · PEAR changes the task under fixed starts. Prompt clarification leaves its transfer contrast intact and it retains A. (2026-12-29 · Triggered by openeta-rl · [§§3–5, Fig. 4b](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1))
- **RUIBench** · A → A · RUIBench compares 13 interface choices across models. VegaRUA gives a narrower paired interaction with multiple changes to one tool. RUIBench stays A for comparing thirteen interfaces with separate agent results. Hypa adds a useful cost check when sensing and code access change, with no independent episode logs inspected. RUIBench keeps A for its 13 interface comparisons and independent stopping checks. The behavior-tree experiment isolates a narrower constraint in one simulated environment. (2026-12-29 · Triggered by 2607.12220 hy4-hypa vegarua · [§§4.1–4.2, 5.1–5.2, Table 3](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1))
- **RoboClock** · A → A · RoboClock keeps A for separating physical completion, deadlines and inference cost across tasks. Prefetch-ReGround measures when one hierarchical controller benefits from overlapping planning with action. (2026-12-29 · Triggered by 2612.41960 · [§§3.1, 4.1–4.3, 5–7, Tables 5, 9, Figs. 3, 5](https://arxiv.org/html/2611.32233v1#S5.T5))
- **X-Harness** · S → S · X-Harness has a broader comparison of development and inference choices. DRUA adds successive acceptance decisions in one code search. X-Harness retains S for varying decision frequency and model across 4,025 configurations. URAI adds an unannounced physical change, with a narrow two-task trigger test. (2026-12-29 · Triggered by 2609.39018 drua · [§3.2, §5.3, Fig. 8](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1))
- **PCW** · S → S · PCW stays S for perturbing completed subgoals and toggling predictive checks in robot control. TRIAD adds an interaction-based process metric using a simulator that can reject invalid commands. (2026-12-29 · Triggered by 2612.41839 · [§§3.4, 4.3, Figs. 3–5, Table S4](https://arxiv.org/pdf/2611.36808v1#page=8))
- **RoboAgentLab** · B → B · RoboAgentLab retains B. The new integration clarifies tool access without demonstrating better policy development. (2026-12-29 · Triggered by roboagentlab-platform · [§6 p.34, Fig.13 p.35, App. B.1–B.3 pp.76–77 · 908d969e8 vs 04b86412e · HF 4583ac36 / 878e701a · roboagentlab-zh.md](https://arxiv.org/pdf/2611.39431v1#page=77))
- **Grounded RSI** · A → A · Grounded RSI retains A for testing a changed proposer across development runs, including its safety regression. Synthoid documents how to audit an exported program and leaves the corresponding transfer experiment open. (2026-12-29 · Triggered by 2612.41881 · [§§8.1–8.4, 9.1, Tables 5–6](https://arxiv.org/html/2611.39595v2#S8.T5.2.8))
- **RoboVerify** · B → B · RoboVerify keeps its comparison of action selection after takeover. The delayed check measures persistence without comparing the same candidates. (2026-12-29 · Triggered by recovery-ladder · [§3.3, Fig. 2, §§5.1, 6, Fig. 8](https://arxiv.org/html/2611.40769v3#S6.SS0.SSS0.Px3.p1.1))
- **Fast-RUA** · B → B · Fast-RUA retains its hardware comparison across five tasks. Familiar swap tasks in simulation leave transfer of recovery to new physical layouts open. (2026-12-29 · Triggered by recovery-ladder · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **RoboRAS** · A → A · RoboRAS retains A for carrying calibrated variation through to hardware grasping. WareVerse evaluates the narrower task of predicting interactions in a reconstructed simulator. (2026-12-29 · Triggered by 2612.41737 · [v3 §§3.1–3.2, Eqs. 3–8, Tables 2–3, prior SAEP implementation check at af4e386d1](https://arxiv.org/html/2612.12589v3#S3.SS2))
- **StED** · S → S · StED stays S because it contrasts independent rollouts and saved-state branching at matched interactions. DexWAR contributes a contact-sensitive use for branches without separating their value from the learned evaluator. (2026-12-29 · Triggered by 2612.41909 · [§§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1))
- **Robota-RSI** · B → B · Robota-RSI counts gains and losses on matched development episodes. The worker integration supplies no such comparison. (2026-12-29 · Triggered by roboagentlab-platform · [§§2, 4.2, Table 2](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1))
- **RoboExam** · A → A · RoboExam retains A for testing whether even accurate simulated previews change a robot's local decisions. The new ablation isolates how intervention access changes forecasts, leaving the control benefit unmeasured. (2026-12-29 · Triggered by 2612.41623 · [§§4, 5.4, Table 2, App. E.2](https://arxiv.org/html/2612.15228v1#S5.SS4.SSS0.Px3.p1.1))
- **Thinker-RSI** · C → C · Thinker-RSI stays C. It flags abrupt joint commands after physical acceptance without isolating the filtering effect. The audit concerns a different representation and selection rule. (2026-12-29 · Triggered by 2610.17427 · [v4 §§3.3.2, 4.2, Eqs. 5–7, Table 2](https://arxiv.org/html/2612.18668v4#S3.SS3.SSS2.Px1.p1.2))
- **Planner context** · B → B · Planner context tests a mismatch between training text and deployment. Goal4Manip varies the visual target and adds a missing control. (2026-12-29 · Triggered by goal4manip-r2 · [§§4–5, Tables 3, 4a, 36](https://arxiv.org/pdf/2612.23105v1#page=12))
- **Think SteerACT Verify** · B → B · Think SteerACT Verify disables history on dynamic tasks. HINT adds a separate clarification about who reached contact. (2026-12-29 · Triggered by 2609.02653 · [§§III-B–E and IV-A, C, Tables II–III](https://arxiv.org/html/2612.24688v2#S4.SS3))
- **RUABench** · S → S · RUABench keeps S for its controlled clock comparison across 73 configurations. These public traces locate lost attempts with several serving changes. RUABench varies timing across many conditions. This single-start pilot shows why the evaluator should record the final control owner. (2026-12-29 · Triggered by native-rua-robodojo-clock rua-factorybench · [v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13](https://arxiv.org/html/2612.25287v2#S5.T2))
- **Deployed code** · C → C · Deployed code retains its planning timings across 21 combinations. A 45-minute budget in URAI cannot establish per-call cost. (2026-12-29 · Triggered by 2609.39018 · [§§IV-A–B, V-A–B, V-D](https://arxiv.org/html/2612.26639v1#S5.SS1.p4.1))
- **Native-RUA** · B → B · The new timed submission retains the geometry module. Native-RUA remains the source for anchor design. Native-RUA remains B. Public timing traces document one checkpoint while leaving its spatial memory intact. (2026-12-29 · Triggered by native-rua-dojo-rollouts native-rua-robodojo-clock · [§3.1, Table 3, §6, App. C.1](https://arxiv.org/html/2612.28879v1#S4.SS2.SSS2.Px1.p1.1))
- **TouchICL** · A → A · TouchICL retains A for retesting libraries on the same 120 held-out scenarios. The interface tests cover no library upgrade. (2026-12-29 · Triggered by roboagentlab-platform · [§§3–4, Fig. 5, Tables 1, 5–6, App. B.4 and release CSV](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1))
- **ETA0** · B → B · ETA0 keeps its small hardware displacement test. This comparison changes the information available before acting. (2026-12-29 · Triggered by openeta-rl · [Tables 3 and 6, §§2.1, 4.1 and 5.3–5.4](https://arxiv.org/html/2612.40976v1#S5.SS4.p1.1))
- **GroundedRUA** · A → A · GroundedRUA retains its broader evidence on physical grounding across BEHAVIOR tasks. The recovery rule addresses one generated obstruction family. (2026-12-29 · Triggered by recovery-feedback-rule · [§§2.2–2.3, 3.1–3.5, 5, Tables 1–3 and Appendix A.2 plus episode table for instances 301, 306 and 308](https://arxiv.org/html/2612.41331v1#S3.T3))
- **RUA-R1** · A → A · RUA-R1 retains A for its fixed-update accounting of which training batches survive selection. The new comparison changes test instructions. (2026-12-29 · Triggered by openeta-rl · [§§3.4, 4, 5.1, 5.3, 5.6, Tables 3–5, 8–10 and Figure 11 RLinf buffer 979–1049, RPent evaluation manifest 1–35.](https://arxiv.org/html/2612.41437v1#S5.T4))
- **DeployBench (Factory)** · A → A · DeployBench retains A for tracking what survives an entire production order and measuring productivity. JoyBench adds household scoring rules and a weighting check. The systems and units differ. (2026-12-29 · Triggered by 2612.41875 · [YAM-5 /9 · Setup, Time limits, Scoring, Scope · 165 replay rows · protocol.py 21–124 · audit/deploybench-results.txt](https://robotdeploybench.org/protocol.html#scoring))
- **DRUA** · B → B · The five-task workflow memory experiment leaves transfer to unseen compositions in DRUA open. The mechanical guard can be disabled for the same controller. DRUA records acceptance of an entire program. Each retains B. Retain B. The interim regression warrants tracking with more than five attempts per task. The order pilot varies control authority at one start. It adds no generations or transfer tests to DRUA. (2026-12-29 · Triggered by 2612.41662 drua franka-rsi-v91 rua-factorybench · [Second RoboCasa run, generations 8 and 9 and the separate first-round transfer panel](https://github.com/SMU-DIGA/drua/blob/5c19895e9921db994a44846b9105d615a395ee7e/data.json))
- **Franka RSI v7.2** · B → B · Franka v7.2 tests controllers on 96 common holdouts. The intergenerational changes come from a separate suite. (2026-12-29 · Triggered by drua · [v72-20261228-0036. Report lines 7–11, 21–41, 47–71, 123–140 and 153–155. Candidate selection lines 67–102, strict scoring lines 88–118 and paired bootstrap lines 8–48.](https://github.com/rocos-sia/code-policy/blob/1f6563d1863fab3ea534a67c1d6a5b4bd5c13d97/docs/RSI_V7_2_REPORT.md#L47-L71))
- **Goal4Manip** · B → B · DexWAR refines a frozen policy’s predictions. Goal4Manip changes training signals. Both retain their task-level contrasts. Retain B. The added control sharpens the task dependence with only one training seed. URAI also needs a task breakdown. It does not replicate visual-goal training, so the no-goal control remains informative. (2026-12-29 · Triggered by 2609.39018 2612.41909 goal4manip-r2 · [Epoch 5 against no-goal controls, episodes.csv, replacement layouts and training alignment](https://github.com/yaoxinglin6/Goal4Manip/blob/85a90bd298f50fb0bee66cd4a145e30577b261d1/results/r2_5ep/README.md#L24-L32))
- **mini-RUA** · A → A · mini-RUA has 1,600 held-out paired starts per comparison and tracks reversals. The Pi-RUA matrix adds breadth with smaller suites. mini-RUA remains first for a harness comparison with gains and losses on 1,600 paired starts. (2026-12-29 · Triggered by drua pi-rua · [Release comparison lines 8–76, 16,000 LIBERO episode rows, earlier finish-check comparisons rows 2–8](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76))
- **OpenETA-RL** · B → B · The code review identifies development exposure to layouts. The separate prompt comparison in OpenETA-RL concerns early disclosure of scoring rules. Retain B. The new report reveals overlapping information without isolating checker access. Controller access in the worker leaves the original prompt comparison in OpenETA-RL unchanged. (2026-12-29 · Triggered by actbridge-review openeta-rl roboagentlab-platform · [Prompt and verifier comparison, pages 7 and 17, fullbench438 and ood72 seed lists](https://github.com/OpenMOSS/OpenETA-RL/blob/7d96f70e14e59f7b34f420428b0a0ff8d8c0147c/assets/ETA0-RL.pdf#page=7))
- **OraSim** · B → B · OraSim still has a mismatch between task rows and its aggregate. The new goal controls cannot resolve that discrepancy. (2026-12-29 · Triggered by goal4manip-r2 · [RoboTwin README lines 7–61, 75–78 and 102–124, summary.py lines 8–21, worker.py lines 60–102, seed manifests. Prior LIBERO-MAX lines 47–59 and RoboCasa lines 1–31.](https://github.com/yunbeiz/OraSim/blob/025add4400ecd62e43cdffa57d729c11cbff2846/benchmarks/robotwin/README.md#L7-L61))
- **Rehearse-4B** · B → B · Rehearse-4B retains its paired gains and losses. The goal comparison highlights a replacement layout. Rehearse-4B remains B. The added log confirms the training schedule behind the earlier paired results. (2026-12-29 · Triggered by goal4manip-r2 rehearse-4b-training · [Training data card 154–174 and 232–248, model card 40–65, two 2,000-start tables and evaluation rows](https://huggingface.co/datasets/zcheng256/Rehearse-4B-Data/blob/487dafd74032baa849eced35c4a51f57eb723c2d/README.md#L232-L248))
- **robocoder** · B → B · robocoder records holdout failures despite passing public seeds. A generation series adds no independent developments to that test. (2026-12-29 · Triggered by drua · [README lines 7–14, 26–36 and 58–67, FEATURES task ladder, archived development index and current gate.](https://github.com/jdoseph/robocoder/blob/bf34d873710789b7d140b7527abbe60ce3b8538e/README.md#L58-L67))
- **RUA-FactoryBench** · B → B · Conveyor traces lack an intervention on control authority. The factory pilot still distinguishes who stopped the drive. The release test and the order deadline both expose early credit. The factory pilot additionally identifies control ownership. The factory pilot changed controls and feedback. DRUA records accepted edits. Each still leaves several changes entangled. Retain B. The revised pilot changes the observed behavior on one start with several concurrent interventions. (2026-12-29 · Triggered by drua native-rua-robodojo-clock recovery-ladder rua-factorybench · [D01 pilot report, 36 cells, stop actor and deadline compliance](https://github.com/terrense/aubo-rua-mujoco-bench/blob/bf92ee495e1fc8ef8c648b1c599b1abe1a0e1c67/docs/pilot.md#L7-L40))
- **RUA Leaderboard · RoboDojo** · B → B · The earlier comparison pairs two distinct agents over 2,073 shared IDs. Here one named model changes deployment settings. Both comparisons retain their scope. The RoboDojo panel measures overlap across agents. The goal study applies that check to two training choices for one policy. (2026-12-29 · Triggered by goal4manip-r2 native-rua-robodojo-clock · [Both protocol notes, README 94–102, two 2,100-row CSVs, PyRUA submission and results.jsonl](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/data/robodojo/agents.json))
- **RUA-RSI** · S → S · RUA-RSI retains S for matched-time rehearsal and online control. The interim unseen-task counts do not match that budget. (2026-12-29 · Triggered by drua · [27 December PDF pp. 5–7, Tables 1, 4, 6 and A1–A4, A6. Updated related work pp. 1 and 10. Prior continual.py 120–139.](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/5db2c9110bfa2d45ad565d6824f2f15307d2d221/assets/RUA-RSI.pdf#page=5))
- **S²Ctrl** · A → A · S²Ctrl retains A for measuring both gains and regressions across 10,000 paired starts. RecoveryLadder adds a release check, but its agent comparison follows selected failures and omits one perturbation family. S²Ctrl retains A for measuring how a gate changes both recoveries and regressions on paired starts. HINT shows why an intervention can expose additional downstream failures, with small condition groups. (2026-12-29 · Triggered by 2609.02653 recovery-ladder · [Paired results and ablation lines 32–61. Live option lines 135–147. Controller lines 158–173, 231–234, 352–411 and 524–545. Paired counting lines 30–55.](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/README.md#L32-L61))
- **SGR-WAM** · B → B · SGR-WAM measures sustained lifts after matched misses. The order pilot distinguishes a press from delivery on different hardware. (2026-12-29 · Triggered by rua-factorybench · [Step 4800. Native layouts 3–5 lines 3–20, training replay lines 24–49 and matched misses lines 69–88. Public guarded results, native and probes fields.](https://github.com/AlanLiangC/SGR-WAM/blob/33152c58ebe381a123873f190c5ab420802d0e2e/docs/results.md#L69-L88))
- **Telos** · B → B · Telos compares learned skills with primitives at fixed simulator steps. Generation acceptance leaves that trade-off unmeasured. (2026-12-29 · Triggered by drua · [Matched training report lines 3–19, MATCHED.md allocation and amendment, seeds 100–145.](https://github.com/RezusDarsus/Telos/blob/edef57c116e12383d95abe20c9a43c17fe8ea75f/results/matched-training/REPORT.md#L3-L19))
- **xembench** · B → B · xembench checks duplication of added demonstrations. Replacing evaluation layouts leaves its training-data finding intact. (2026-12-29 · Triggered by goal4manip-r2 · [README lines 114–184, transfer_matrix.csv and summary.md, collector seed and duplicate checks](https://github.com/Janga786/xembench/blob/915a50bdd16b519bb3abe76448e90e27c3fe92d7/README.md#L114-L136))

### Review scope

[Selection rationales in Chinese](../updates/2026-12-29/impact.tsv) · Additional leads are candidates for comparison.

- **Native-RUA · RoboDojo clocks** (native-rua-robodojo-clock) · Reviewed 2612.25287, 2612.28879, rua-factorybench, rua-leaderboard-robodojo
  - Additional leads · ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **VegaRUA** (vegarua) · Reviewed 2611.31115
  - Additional leads · X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), FineVLA (2605.27284, B), ETA (2608.03924, B), Thea (2608.11246, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **ActBridge · code review** (actbridge-review) · Reviewed 2611.08318, openeta-rl
  - Additional leads · RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Recovery feedback · 8B** (recovery-feedback-rule) · Reviewed 2609.39018, 2612.41331
  - Additional leads · PCW (2611.36808, S), Smoke Before Fire (2612.24820, S), Zetta ζ (2608.16590, A), Judgment-in-the-Loop (2611.30188, A), AirDive (airdive-look-again, A), AgentChord (2605.11951, B), Spotter (2609.36808, B), Recova (2610.01178, B), Diagnosis-Guided Adaptive Recovery (2611.04226, B), Tripwire (2611.27182, B), Skeptic (2611.33560, B), ActiveMoMa (2612.03729, B), Trajectory diagnosis (2612.05648, B), SEER (2612.09158, B), PhysSelf (2612.14455, B), LabFixer (2612.16223, B), ReCaP (2612.17848, B), Recovery practice (2612.18043, B), PLAMI (2612.19034, B), Online grading (2612.24607, B), Fast monitoring (2612.26338, B), EndoNav-RSI (2612.33033, B), TreeHarness (2612.34417, B), Cracking mobile control (2610.19600, C), Agent on Guard (2611.30101, C), Task recovery (2612.06597, C), ReScope-H (2612.23704, C)
- **HWM-0** (2612.24933) · Reviewed 2609.39018, 2610.15425
  - Additional leads · X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), RUIBench (2611.31115, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), FineVLA (2605.27284, B), RoboDojo (2607.04434, B), ETA (2608.03924, B), Thea (2608.11246, B), InstructMove (2608.22990, B), Astra trials (2609.24170, B), HarnessPAI (2609.29166, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **Pi-RUA** (pi-rua) · Reviewed mini-rua
  - Additional leads · X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), RUIBench (2611.31115, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), FineVLA (2605.27284, B), ETA (2608.03924, B), Thea (2608.11246, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **Hypa** (hy4-hypa) · Reviewed 2611.31115
  - Additional leads · X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), FineVLA (2605.27284, B), ETA (2608.03924, B), Thea (2608.11246, B), Astra trials (2609.24170, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **Prefetch-ReGround** (2612.41960) · Reviewed 2609.02653, 2611.32233
  - Additional leads · RUABench (2612.25287, S), ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), Hi Robot (2502.19417, B), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), SmolVLA deployment (2609.14146, B), Spotter (2609.36808, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), VLA orchestration study (2606.10267, C), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Astra×RoboMME (2612.26742, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **DexWAR** (2612.41909) · Reviewed 2612.12927, goal4manip-r2
  - Additional leads · Agentic Data Curation (2612.06252, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexTutor (dextutor-study, B), Push2D quality study (push2d-quality, B), Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **TRIAD** (2612.41839) · Reviewed 2611.36808
  - Additional leads · VerifLM (2611.03268, A), Hill climbing (2612.05579, A), VAP-TAMP (2604.26988, B), World Action Agent (2609.29964, B), World In-Context Learning (2611.12885, B), WASD (2612.02446, B), Rehearsal (2612.04330, B), MXI SimWorld (2612.04911, B), Digital twin (2612.12095, B), Bri4Dge (2612.19475, B), ARISE (2612.24235, B), RehearseBot (2612.24939, B), Belief-grounded reasoning (2612.37187, B), LightManip-0 (lightmanip-0, B), Trial-and-error planning (2602.21198, C), GAVEL (2609.19315, C), TAMPAgent (2611.03584, C), ReasonGrasp (2612.16436, C), Visual Thought (2612.19032, C)
- **RecoveryLadder** (recovery-ladder) · Reviewed 2611.40769, 2612.06021, rua-factorybench, s2ctrl
  - Additional leads · VASO (2606.05395, B), SocialVLA (2610.02360, B), LEASH (2611.14115, B), MARGIN (2611.32093, B), Boundary-aware policies (2611.32238, B), LEAP (2611.36564, B), ANCHOR (2612.02981, B), PhysicalHarm (2612.10080, B), CaP-Safe (2612.13899, B), PLAMI (2612.19034, B), Bayesian-RUA (2612.22791, B), FleetAlign (2612.23083, B), Embodied refusal (2612.31228, B), SafeLIBERO · AEGIS audit (safelibero-aegis-audit, B), SafeGate (2604.05427, C), DESPITE (2604.18463, C), RoboAbstention (2605.20544, C), SafeHarness (2609.20822, C), ArmedAgent (2611.11438, C), Agent on Guard (2611.30101, C), RAMP (2612.25795, C)
- **Robot leaderboard noise** (robot-leaderboard-noise) · Reviewed 2610.25287, 2610.38221
  - Additional leads · RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Uni-MemRSI** (2612.41662) · Reviewed 2611.09892, drua
  - Additional leads · RUA-Forget (2612.41181, A), DIME (2608.04933, B), AGM (2608.29537, B), 2AM (2609.11308, B), Astra trials (2609.24170, B), Harness distillation (2609.33378, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), EmbodiedEvo (2610.18867, B), CarryOn (2610.21453, B), HexaShell v4 (2610.23479, B), SimplEvo (2611.11509, B), EvoTER (2611.27797, B), RoboLiveMem (2611.30047, B), RegHarness (2611.33739, B), SEEK (2611.33915, B), TouchMem (2612.01109, B), EmbodiEvo (2612.03276, B), CARE-VLA (2612.05148, B), SnowBall (2612.05284, B), Fast-RUA (2612.06021, B), BennuFork (2612.07080, B), R²SI (2612.11024, B), Safety memory (2612.16165, B), Self-demonstration (2612.20074, B), Memory evaluation (2612.21549, B), Sustained tasks (2612.21816, B), Mind the Cache (2612.24836, B), MOSAIC (2612.27226, B), Lessons, Not Gradients (2612.27860, B), HERON-WorldRUA (2612.29099, B), Continual RUA (2612.31068, B), NeSyKC (2612.32773, B), EmbodiMind (2612.33875, B), SIMON (2612.35514, B), Obs2Act (2612.40783, B), Seasoned Place (2612.41439, B), Fast-RUA memory (fast-rua-memory, B), STACK · RoArm (stack-roarm, B), Uni-MemRSI (uni-memrsi, B), Uzumaki (uzumaki, B), RoboHarness · frozen VLA (2603.24060, C), SpaceMind (2604.14399, C), HoloAgent-0 (2606.23565, C), Harness VLA (2607.08448, C), ABot-AgentOS (2607.10350, C), PRACTICE (2608.30760, C), Agent as Policy (2609.12541, C), World state (2609.23841, C), RoboHarn-Evo (2609.37583, C), Plan First, Act Later (2610.29329, C), SOLVE (2611.34750, C), DrillMem (2612.06747, C), Social Harness (2612.08766, C), Emerge-ICL (2612.22199, C), Astra×RoboMME (2612.26742, C), Act to See (2612.27082, C), RUA Sim Cockpit · Grasping (cockpit-fragile-grasp, C), Qwen · Robot history (qwen-robot-history-sweep, C)
- **ImiAgent** (2612.41945) · Reviewed 2611.08318
  - Additional leads · RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), URAI (2609.39018, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), PyRUA-Lean (2610.01939, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Who Improves the Robot? (2610.18842, B), EmbodiedEvo (2610.18867, B), Realtime-Bench (2610.22155, B), HexaShell v4 (2610.23479, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), RoboHarn-Evo (2609.37583, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), Uni-Robot-Agent (2611.01560, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **LyapEvolve** (2612.41600) · Reviewed 2609.34210
  - Additional leads · EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **Franka RSI v9.1** (franka-rsi-v91) · Reviewed 2610.12424, drua
  - Additional leads · RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Contract-grounded BTs** (2607.12220) · Reviewed 2611.31115
  - Additional leads · X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), RoboClaw (2603.11558, B), FineVLA (2605.27284, B), ETA (2608.03924, B), Thea (2608.11246, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **Synthoid · Verifiable Experience** (2612.41881) · Reviewed 2611.39595
  - Additional leads · ASPIRE (2607.00272, S), EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), PyRUA-Coder 1.0 (2612.17172, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), WorldComposer (2604.15805, B), ENPIRE (2606.19980, B), RoboDojo (2607.04434, B), Agentic Real2Sim (2607.19190, B), AgenticRobotics (2608.07555, B), ARSTAG (2609.24563, B), FIND (2609.32069, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), Real2Worlds2Real (2611.31098, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), Fast-RUA (2612.06021, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), FlashRUA (2612.13580, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), StreamRUA (2612.26902, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **WareVerse** (2612.41737) · Reviewed 2612.12589
  - Additional leads · RoboSimReady (2612.00957, S), Video2World (2610.04432, A), YUBI-Real2Sim (2610.17521, A), RoboCodeVerse (2612.10470, A), Narcissus (2612.26114, A), VibeArena (2612.32424, A), Virtual Hand (2612.40013, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), VLK (2606.30645, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), F4R (2609.35575, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), USDCraft (2610.11322, B), Artisan (2610.13947, B), RoboSimStudio (2610.18835, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RoboUniverse-10K (2611.31002, B), Real2Worlds2Real (2611.31098, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), SimNet++ (2612.13621, B), DemoEvo (2612.19550, B), CAESR-Bench (2612.19738, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ExecWorld (2612.31059, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), Raiden (2612.36361, B), From Parts to Sim (2612.39800, B), LitchiCore (2612.40699, B), MoRA-World (2612.40964, B), LabReplica (labreplica, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Benchmark v1 (real2sim-benchmark-v1, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **JoyBench 1.0** (2612.41875) · Reviewed deploybench
  - Additional leads · RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **3DProgramWorld** (2612.41623) · Reviewed 2612.15228
  - Additional leads · RoboSimReady (2612.00957, S), Video2World (2610.04432, A), YUBI-Real2Sim (2610.17521, A), RoboCodeVerse (2612.10470, A), Narcissus (2612.26114, A), VibeArena (2612.32424, A), Virtual Hand (2612.40013, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), F4R (2609.35575, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), USDCraft (2610.11322, B), Artisan (2610.13947, B), RoboSimStudio (2610.18835, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RoboUniverse-10K (2611.31002, B), Real2Worlds2Real (2611.31098, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), SimNet++ (2612.13621, B), DemoEvo (2612.19550, B), CAESR-Bench (2612.19738, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ExecWorld (2612.31059, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), Raiden (2612.36361, B), From Parts to Sim (2612.39800, B), LitchiCore (2612.40699, B), MoRA-World (2612.40964, B), LabReplica (labreplica, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Benchmark v1 (real2sim-benchmark-v1, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **Goal4Manip** (goal4manip-r2) · Reviewed 2609.39018, 2610.38221, 2612.23105, goal4manip-r2, orasim, rehearse-4b, rua-leaderboard-robodojo, xembench
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexTutor (dextutor-study, B), Push2D quality study (push2d-quality, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), VLA Praxis (vla-praxis-replay, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **OpenETA-RL** (openeta-rl) · Reviewed 2611.08318, 2611.18562, 2612.40976, 2612.41437, openeta-rl
  - Additional leads · PRIME (2612.33800, S), World-model RL (2612.35592, S), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), Robota-PD (robota-pd, B), Simple-RUA (simple-rua-rupo, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **DRUA** (drua) · Reviewed 2611.34778, drua, franka-rsi-v72, mini-rua, robocoder, rua-factorybench, rua-rsi, telos-skill-budget
  - Additional leads · EdgeRunner (2612.29497, S), Litchi (2612.38163, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), Primitive simulation models (applied-primitive-simulation, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **Smoothness audit** (2610.17427) · Reviewed 2604.23000, 2610.17427, 2610.38221, 2612.18668
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **URAI** (2609.39018) · Reviewed 2609.29166, 2609.29394, 2609.35432, 2609.39018, 2610.15425, 2611.09124, 2611.34778, 2612.26639, goal4manip-r2
  - Additional leads · ASPIRE (2607.00272, S), SimuGuard (2610.41857, S), InSight (2606.24884, A), AMP1 (2611.09892, A), RUIBench (2611.31115, A), SCALPEL (2612.23648, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), CaP-X (2603.22435, B), FineVLA (2605.27284, B), RATs (2606.19419, B), ENPIRE (2606.19980, B), RoboDojo (2607.04434, B), ETA (2608.03924, B), Thea (2608.11246, B), Astra trials (2609.24170, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), Grid · Agentic Robotics (2611.18359, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), EvoMisty (2611.31341, B), RoboAgentLab (2611.39431, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), BennuFork (2612.07080, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), EmbodiMind (2612.33875, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Uni-MemRSI (uni-memrsi, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), RHO (2606.16458, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), Ultrasound phantom (2612.37225, C), World2Code (world2code, C)
- **HINT** (2609.02653) · Reviewed 2609.02653, 2609.10522, 2612.24688, s2ctrl
  - Additional leads · RUABench (2612.25287, S), ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), Hi Robot (2502.19417, B), Agentic Robot (2505.23450, B), SwitchVLA (2506.03574, B), LIBERO-CF (2602.17659, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), 2AM (2609.11308, B), SmolVLA deployment (2609.14146, B), Astra transfer (2609.38537, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), InteractVLA (2611.22584, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RoboAgentLab (2611.39431, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), VLA orchestration study (2606.10267, C), Harness VLA (2607.08448, C), Agent as Policy (2609.12541, C), FastHarness (2610.31427, C), REA (2610.42053, C), Next-Manip (2611.32533, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **RUA-FactoryBench** (rua-factorybench) · Reviewed 2612.25287, drua, rua-factorybench, sgr-wam
  - Additional leads · RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Native-RUA · RoboDojo traces** (native-rua-dojo-rollouts) · Reviewed 2612.28879
- **RoboAgentLab · Platform** (roboagentlab-platform) · Reviewed 2609.34210, 2611.12177, 2611.39431, 2612.13193, 2612.37035, openeta-rl
- **Rehearse-4B · training records** (rehearse-4b-training) · Reviewed rehearse-4b
- **Smoothness audit · seed scores** (smoothness-seeds) · Reviewed 2610.17427

## Proposals

None.

## Selected papers · S and A

### [ASPIRE](https://arxiv.org/html/2607.00272v2#A3.T8) · S · L2

Debugging in simulation produces a reusable skill library whose value can be tested on subsequent tasks.

- **When does practice transfer to new tasks or hardware?** Freezing the model and forbidding test-time debugging makes the 4.7% to 30.5% gain as the library grows a direct test of accumulated experience. OpenSauce probes the limits of individual skills. (Compare · OpenSauce)
- **Evidence** With Opus 4.6 fixed, growing a library of validated repairs from 0 to 25, 50 and 90 source tasks raised zero-shot mean success from 4.7% to 13.7%, 21.5% and 30.5% over 20 LIBERO-Pro Long tasks with 50 seeds each.
- **Compare** RAX (2610.22496)
- **Limits** One program per task ran without further debugging, but transfer depended on predefined robot APIs and physical cube trials still required human resets.
- **Source location** §§2.2–2.4, 3.5, 5, Tables 8–9
- **Next check** Compare an empty library, saved skills and raw history at a fixed debugging budget.

### [RLE-Bench](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1) · S · L2

A development budget and hidden perturbations expose how much progress survives independent evaluation.

- **What survives independent testing?** With development capped at four hours, hidden robustness scores trailed visible scores by 19 and 41 points on two suites. This changes the unit of evaluation to a development session followed by blind acceptance. (Compare · RoboNemesis)
- **Evidence** Separating four-hour development sessions from hidden verification showed improvement over the first self-test in 29/36 sessions, yet official robustness scores lagged development by 19 points on LIBERO and 41 on RoboTwin.
- **Compare** RSIJudge (2611.08318)
- **Limits** Rehearsable open-design tasks stayed within five points, and simulation ranking has yet to establish physical reliability.
- **Source location** §§3.3, 4.3, 5, Fig. 5
- **Next check** Compare final submissions with development peaks under matched budgets.

### [RSIJudge](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1) · S · L2

Changing to another instruction-faithful verifier can erase gains. Exposing criteria changes the optimization target.

- **Does the score reflect task success?** Exposing success criteria appeared to raise success from 27.8% to 51.6%. Rescoring identical episodes against the instructions reversed the ordering. The rule used for optimization can determine which method appears superior. (Compare · SimAudit)
- **Evidence** With actor, rounds and layouts fixed across 16 RoboDojo tasks and 20 layouts each, criteria-exposed versus binary-feedback libraries scored 51.6% versus 27.8% success under original rules and 45.0% versus 47.2% when the same episodes were rejudged against instructions.
- **Compare** RLE-Bench (2609.34210)
- **Limits** Authors rewrote criteria on one benchmark, motivating independent validation of gains from exposing the verifier.
- **Source location** §§3.1–3.4, 4.2, 5, Table 1, Fig. 5
- **Next check** Rescore identical trajectories against hidden rules and independent human judgments.

### [Embodied First Exam](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1) · S · L2

Retry access and privileged state change what a benchmark measures.

- **Which decisions belong to the agent?** On 391 paired tasks, exact state access raised scores from 28% to 45%, while resets plus snapshots reached 53%. Interpreting any harness comparison first requires disclosing which retries the simulator permits. (Compare · mini-RUA)
- **Evidence** On 391 paired simulated tasks Astra scored 28% at baseline, 45% with exact state queries, 53% with unlimited resets and snapshots, and 68% with both.
- **Compare** RLE-Bench (2609.34210)
- **Limits** Retry access helped more than state disclosure, but resets and snapshots were bundled and warrant equal-budget separation plus deployment tests without rollback.
- **Source location** §§2.1, 3.2, Fig. 11(a), Appendix G, Table 5
- **Next check** Vary resets, snapshots and extra attempts independently.

### [X-Harness](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1) · S · L2

Program structure and intervention timing can change results for the same model. Evaluate models and harnesses separately.

- **Which interface should an agent use?** Across 4,025 settings, frequent model calls helped hard tasks while a local rescue model trailed offline code overall. Model choice and the control program both need independent evaluation. (Compare · RUIBench)
- **Evidence** Across 4,025 settings the study logged 489,380 rollouts. Calling a VLM at every subgoal aided hard tasks at about ten queries per episode.
- **Compare** Astra baseline (2612.17522)
- **Limits** On 50 tasks the local 35B rescue system trailed offline code overall. The tradeoff depends on the model.
- **Source location** §3.2, §5.3, Fig. 8
- **Next check** Cross models with harnesses while holding sensors, timing and budgets fixed.

### [PCW](https://arxiv.org/pdf/2611.36808v1#page=8) · S · L2

Injected faults validate agent-written checks that detect broken subgoals after confirmation and trigger re-execution of affected steps.

- **When should the agent intervene?** Disrupting confirmed subgoals on six tasks exposed a gap in one-time checks. Enabling runtime predictions raised success from 14% to 29%, making persistent verification a separate evaluation target. (Compare · Smoke Before Fire)
- **Evidence** After a confirmed subgoal is disrupted on six LIBERO-Pro tasks, success is 11% for the baseline, 14% for PCW with runtime predictions disabled and 29% with them enabled. For disruptions during execution, baseline and PCW score 69% and 80%.
- **Compare** 123 Rounds (2609.31760)
- **Limits** At 0.055 m drawer opening, rollback meant reopening the drawer and regrasping the bowl, and most post-confirmation disruptions still defeated recovery.
- **Source location** §§3.4, 4.3, Figs. 3–5, Table S4
- **Next check** Separate misses, false alarms and eventual recovery.

### [Agentic Data Curation](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1) · S · L2

Student failures can drive generator edits. Judge data quality through their learning effect.

- **How should failures change the training data?** Tracking student failures back to teacher code changed what the agent generated across 11 tasks. This makes student learning the test of the generator itself. Concurrent training edits limit attribution. (Compare · StED)
- **Evidence** Aligning student failures to teacher program nodes guided code, data and training revisions, lifting mean student success from 31.3% to 98.0% over 11 single tasks with 200 held-out scenes each versus 99.1% for the privileged teacher tested on 500 scenes per task.
- **Compare** ORCAs (2612.00846)
- **Limits** Repeated access to held-out success rates and changes to training length and action chunks call for a blind test isolating data revisions.
- **Source location** §§3.2–3.4, 4.2, Tables 2–4, Fig. 4
- **Next check** Seal final tests and compare fixed generators with student-guided revisions.

### [StED](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1) · S · L2

Failures and values from shared-state branches can teach the policy alongside successful paths.

- **How should failures change the training data?** At matched interaction counts, independent sampling scored 63.33%, successful branches alone 71.82% and value supervision 74.14%. Saving simulator states changes which training signals can be recovered from the same interaction budget. (Compare · Agentic Data Curation)
- **Evidence** Restored-state branching and value distillation reached 74.14% direct execution in round two across 11 RoboTwin tasks with 30 held-out scenes each, versus 63.33% for interaction-matched independent sampling and 71.82% for tree successes alone.
- **Compare** Code as DAgger (2612.10332)
- **Limits** The six-task physical improvement from 69/180 to 104/180 compares the full system to base, leaving branch costs and isolated hardware benefits open.
- **Source location** §§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6
- **Next check** Match total cost and separate branching, success filtering and value labels.

### [RUABench](https://arxiv.org/html/2612.25287v2#S5.T2) · S · L2

v2 adds GPT-6.3 Astra. Its mean subtask lead over 6.2 shrank from 23.14 points with paused physics to 0.61 in real time.

- **Which clock should a simulator reproduce?** Advancing physics during inference cut full success from 28.86% to 1.64% across 73 configurations. This changes how to interpret an entire agent leaderboard, beyond the timing of individual policies. (Compare · AsyncRoboSim)
- **Evidence** With RPent across 73 configurations and 15 fixed layouts each, moving from paused inference to real time cut GPT-6.3 Astra’s mean score from 46.59 to 8.64 and full success from 28.86% to 1.64%.
- **Compare** RoboShadow (2612.09980)
- **Limits** GPT-6.2 Astra scored 8.03 with 1.46% success in real time. Opus used only one layout per configuration, limiting fine-grained ranking claims.
- **Source location** v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13
- **Next check** Match layouts and inference budgets and measure observation lag, action onset and simulator stalls separately.

### [TwinTrial](https://arxiv.org/html/2612.26425v1#S4.T3) · S · L2

All five world models fall below hardware repeatability on individual trials. Measure both before diagnosing specific failures.

- **Which simulation errors change decisions?** Across 419 Franka trials, five learned evaluators agreed with hardware on 47.5–52.3% of verdicts. Hardware repeats agreed on 71.4%. This sets a reference for trusting individual failures even when policy rankings agree. (Compare · AsyncRoboSim)
- **Evidence** On 419 Franka trials across seven tasks and three checkpoints, five learned evaluators in closed loop matched individual hardware verdicts 47.5–52.3% of the time. Repeated real trials on fixed layouts agreed 71.4% of the time.
- **Compare** Narcissus (2612.26114)
- **Limits** Hardware itself varies. The models and final video judge were tested together. None of the five was TensorOrbit.
- **Source location** §§3.3, 4.1–4.4, Table 3, Apps S4–S6
- **Next check** Measure whether each environment accepts the same program changes as repeated hardware trials.

### [EdgeRunner](https://arxiv.org/html/2612.29497v1#S4.T2) · S · L2

Execution evidence from both ends of the task guides where to invest RL. The agent writes the start sampler and goal test for the missing link.

- **Which parts of skill development should an agent control?** With a 48-hour ceiling and three seeds, exploring before choosing which stages need RL changed outcomes on unseen configurations. Harness² diagnoses handoffs after that training decision. (Compare · Harness²)
- **Evidence** Under a 48-hour cap, three seeds and 100 unseen configurations, Opus 5.5 with direct access to programs and RL scored 0% and 42.3% on two tasks. Exploring before allocating RL yielded 83.7% and 98.3%.
- **Compare** Harness² (2611.41846)
- **Limits** Only two tasks. BoxBlock took longer than manual decomposition. Ten G1 trials used motion capture and half credit for partial completion. The 0.90 and 0.80 figures are mean scores.
- **Source location** §§IV-B–D, V-A–C, VI, Tables I–IV
- **Next check** Match total compute and test starts across direct, human and exploration-guided allocation. Measure training work and end-to-end success.

### [PRIME](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1) · S · L2

A coding agent builds task generators and success checks. At fixed update counts, broader environment coverage improves transfer of a multi-turn coding policy.

- **How does simulation shape what the model learns?** At fixed updates and trajectories per update, expanding program environments from 32 to 512 improved transfer on two benchmarks. That makes environment design a training decision. RUA-R1 explains why raw trial costs can still differ. (Compare · RUA-R1)
- **Evidence** The 27B model trained on 32, 128 or 512 procedural MuJoCo environments for 100 updates of 256 episodes each. Zero-shot success reached 30.7%, 41.5% and 56.5% on LIBERO and 16.7%, 30.2% and 33.3% on RoboCasa.
- **Compare** PEAR (2611.18562)
- **Limits** Filtering uniformly successful or failed groups leaves total sampling costs unmatched. Both benchmarks allowed more control steps. Humans reviewed environments. Autonomous improvement of the training method remains untested.
- **Source location** §§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7
- **Next check** Match total sampling steps and compute when comparing more environments with more trials in the same ones.

### [Litchi](https://arxiv.org/pdf/2612.38163v1#page=11) · S · L2

Tests whether a coding agent can extend a simulator and reuse the new physics on later tasks.

- **How can agents extend a simulator and test their changes?** Here an agent adds solvers for previously unsupported interactions. Later tasks reused them, but human review and just three hardware checks leave calibration open. USDCraft v2 changes the asset compiler. (Compare · USDCraft v2)
- **Evidence** In three successive groups of 25 tasks, 17, 8 and 6 needed new solvers. Access to earlier work saved 5.2% in a separate seven-task test. Three frozen policies passed 30/30 lemon, 19/20 cucumber and 8/10 box trials on hardware.
- **Compare** HiPhys-RSI (2612.35965)
- **Limits** People review solver behavior. Task order was not randomized. Only three tasks had the reported hardware tests.
- **Source location** §§3.1, 5–6, 8, Fig. 10, pp. 11–12
- **Next check** Compare old and extended libraries on unseen contacts and rerun earlier tasks.

### [SimuGuard](https://arxiv.org/html/2610.41857v2#S4.SS3) · S · L3

A simulator can give false wins as well as false losses. Local intervention, unaffected controls and fresh closed-loop trials isolate these effects well enough to change how robot evaluations should be audited.

- **Which simulation errors change decisions?** One change to contact response rescued 21 failures and erased ten successes in replays. A separate repair improved fresh closed-loop success from 89/100 to 98/100. This traces disputed verdicts back to simulator physics. (Compare · TwinTrial)
- **Evidence** We recounted 59 flagged LingBot-VA replays on five RoboTwin tasks. Limiting separation speed to 1 m/s on the ejected body from 100 ms before to 200 ms after onset rescued 21 failures and lost ten successes, moving 216 to 227 of 260. All 97 unflagged controls kept their verdict. A separate collision threshold repair lifted fresh closed-loop success from 89 to 98 of 100.
- **Compare** Embodied Bench MuJoCo (embodied-bench-contact-audit)
- **Limits** A replay holds actions fixed after the physical state diverges. Weighted precision on 100 reviewed RoboDojo flags was 29.9%. The authors traced the collision threshold on RoboTwin alone.
- **Source location** v2 §§3.2–3.6, 4.2–4.6, Tables 5, 11, 15, 24–25, 35. narrow_episodes.csv body@1.0, narrow.csv rows 14 and 91, narrow_replay.py lines 151–255
- **Next check** Replay from reset and verify the trajectory up to intervention. Test unflagged controls, then run the policy afresh and count both gains and losses.

### [RoboSimReady](https://arxiv.org/html/2612.00957v1#S6.SS1.p3.1) · S · L3

Loading, physics and robot interaction checks make the usability of generated scenes independently measurable.

- **How can a generated scene prove it supports interaction?** Checks on intact and damaged assets preceded robot trials in two simulators. Just 89 openings in 3,213 attempts despite 67–71% reachability make independent interaction tests essential across loaded scenes. (Compare · RoboCodeVerse)
- **Evidence** The evaluator was checked against intact and defective assets, then staged tests in loaded public rooms across MuJoCo and Isaac Sim found 67–71% target reachability but only 89 successful openings in 3,213 attempts.
- **Compare** Narcissus (2612.26114)
- **Limits** Scripted planners and assisted mounts condition the results, leaving their predictive value for training and hardware transfer untested.
- **Source location** §§3.1–3.3, 4.2–4.3, 6.1, 7, Fig. 5 · b435282 / workcell.py
- **Next check** Repeat both probe rules on identical assets and verify task-level interaction.

### [Smoke Before Fire](https://arxiv.org/html/2612.24820v3#S4.T3) · S · L3

The study includes episodes without alarms and traces whether the original policy finishes the recovery after handback.

- **When should the agent intervene?** Counting all 200 starts yielded 12 rescues and two losses under a shared budget. Four rescues finished after handback, making net completion across the entire rollout the test for intervention. (Compare · AirDive)
- **Evidence** Under a shared 520-step limit on 20 starts for each of ten LIBERO-10 tasks, DeepSeek intervened in 37 episodes, rescuing 12 and losing two. Success rose from 155/200 for frozen π₀.₅ to 165/200. Four rescues finished after handback.
- **Compare** Fast monitoring (2612.26338)
- **Limits** Physics paused during inference. The 3-point lead over SAFE-MLP had a 95% interval of −2 to +8. v1 covered only 66 alarms across four tasks with a different budget.
- **Source location** v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17
- **Next check** Repeat all starts with physics advancing during inference and measure net gains and recovery costs.

### [FOCUS](https://arxiv.org/html/2612.29411v2#S5.F4) · S · L3

A successful demonstration can hide the cue that explains an action. FOCUS asks how much an extra view or an earlier frame changes the predicted action distribution. A large change flags a possible gap in what the student sees.

- **Which successful demonstrations can a student learn from?** A teacher can succeed while hiding the cue a student needs. At 60% retention, screening with earlier frames beat random selection 68.67% to 36.33% across six tasks. This adds observability to data acceptance. (Compare · Emelia)
- **Evidence** Across two simulated and four physical tasks, π₀.₅ averaged 44.83% success with all demonstrations. At 60% retention, random selection scored 36.33%, an extra view 62.00% and an earlier frame 68.67%. The two FOCUS variants averaged a 20.5 percentage point gain.
- **Compare** CodeMotion (2612.32134)
- **Limits** One policy per condition. Both views can miss the same cue. L3 covers the published task scores. Training was not reproduced and agent-generated demonstrations were not tested.
- **Source location** §§4.1–4.4, 5.1–5.5, Fig. 4b, §6, App. A.1–A.3. Project task plots, lines 1009–1059
- **Next check** Compare random selection, observability filtering and regeneration on the same agent demonstrations. Match student inputs, training budget and layout mix. Report difficult layouts separately.

### [World-model RL](https://arxiv.org/pdf/2612.35592v2#page=30) · S · L3

Agents derive tasks from video. Training inside a world model improves hardware performance, with regressions on some tasks as scale grows.

- **How does simulation shape what the model learns?** Across 228 hardware tasks, training in learned worlds raised successes from 474 to 806 in 1,140 trials. The hardware regressions under further scaling matter for choosing a training environment alongside scripted worlds. (Compare · PRIME)
- **Evidence** Five physical trials per task on 228 tasks give 474/1,140 before RL and 806/1,140 after 1,024-task RL. Recounting Table 6 from 256 to 1,024 training tasks gives 65 improved, 122 tied and 41 worse test tasks.
- **Compare** PRIME (2612.33800)
- **Limits** The study holds rollouts per task fixed, so total rollouts grow. Repeats use the same initial scene per task. The separate hierarchical agent test covers four longer tasks.
- **Source location** §§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36 and Fig. 6b
- **Next check** At a fixed total rollout budget, vary the number of tasks and starts independently. Repeat apparent losses on fresh layouts.

### [RUA-RSI](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/5db2c9110bfa2d45ad565d6824f2f15307d2d221/assets/RUA-RSI.pdf#page=5) · S · L3

An agent can build a practice world for one scene and pass a procedure to a fresh executor. A separate test measures what carries to later scenes.

- **When does practice transfer to new tasks or hardware?** The same 540 starts separate a frozen prior from experience passed between tasks. This distinguishes learning across runs from paying for extra rehearsal on the current problem, beyond library size alone. (Compare · ASPIRE)
- **Evidence** On 640 held-out LIBERO variants with Opus 5.5, writing once scored 63.3%, online control 67.8%, rehearsal 79.7% and rehearsal from a frozen prior 83.6%. On the same 540 scenes a continuing library improved the prior-start result from 83.9% to 86.7%.
- **Compare** RUA-Arena (rua-arena)
- **Limits** Rehearsal adds 7.8 minutes on average. The online paired comparison covers 540 scenes. The repository checks that skills compile before carryover, with no required behavioral regression test at that step.
- **Source location** 27 December PDF pp. 5–7, Tables 1, 4, 6 and A1–A4, A6. Updated related work pp. 1 and 10. Prior continual.py 120–139.
- **Next check** Match total time and model spend. Compare a static prior with write access on unseen sequences, then rerun earlier tasks.

### [Zetta ζ](https://arxiv.org/html/2608.16590v1#S4.SS6.SSS0.Px2.p1.1) · A · L2

More throughput can mean slower individual episodes. Track both clocks.

- **Which clock should a simulator reproduce?** With fixed checkpoints, doubling concurrency from 32 to 64 lifted throughput just 7% while latency grew from 57 to 95 seconds. This separates training capacity from responsiveness within one episode. (Compare · OmniDive · Streaming)
- **Evidence** Persistent workers, asynchronous scheduling and batching lifted LIBERO Goal throughput from 2.88 to 22.09 episodes per minute at concurrency 16 on eight A100s with identical checkpoints.
- **Compare** DexScale (2612.04162)
- **Limits** Doubling concurrency from 32 to 64 raised throughput only from 32.8 to 35.1 while latency rose from 57 to 95 seconds, without per-step online LLM calls.
- **Source location** §3.3, §4.6, Figs. 14–15
- **Next check** Count useful episodes per hour and tail latency under matched load.

### [123 Rounds](https://arxiv.org/pdf/2609.31760v1#page=18) · A · L2

Local fixes pass while the full task fails. Later skills seldom see reachable starting states.

- **Which improvements persist across versions?** Despite 57 accepted edits, the fridge task stayed at 0/486. The long run reveals scarce opportunities to practise downstream skills. Independent sampling of those starts remains an untested remedy. (Compare · TouchICL)
- **Evidence** Agents edited skills at the first failure and tested repairs by replay, yet 57 accepted changes in 123 rounds left RoboCasa fridge placement at 0/486, with just 2.7% of 224 fridge rollouts passing four steps in the three-task phase.
- **Compare** Robota-RSI (2612.13193)
- **Limits** This single extended run exposed scarce downstream practice, leaving the end-to-end value of independently sampled downstream starts untested.
- **Source location** §§2–3, 6–7, Figs. 1, 5, Table 5
- **Next check** Sample downstream starts independently and retest complete tasks.

### [SimEX](https://arxiv.org/html/2609.38982v1#S3.SS3.p2.1) · A · L2

An approximate simulator can screen procedures before hardware trials. Measure the trials saved.

- **When does practice transfer to new tasks or hardware?** Replaying hardware failures in an approximate simulator selected patches for three physical tasks under a limited real trial allowance. That tests the bridge from rehearsal to deployment, albeit with manual resets. (Compare · RUA-RSI)
- **Evidence** The agent explored an approximate scene and screened repairs from reconstructed failures, achieving 10/10 plate, 8/10 towel and 8/10 barcode trials on YAM after five adaptation attempts per task versus 3/30 overall for reimplemented ENPIRE.
- **Compare** ENPIRE (2606.19980)
- **Limits** Human operators reset one selected task per family, and matching hardware attempts leaves simulation and model costs to be compared.
- **Source location** §§2.2–2.4, 3.1–3.3, Table 1
- **Next check** Compare final performance against physical-only development at equal time and trial budgets.

### [Video2World](https://arxiv.org/html/2610.04432v3#S10.T15.4.3) · A · L2

Swapping generated worlds and controllers can uncover compensating errors.

- **How can a generated scene prove it supports interaction?** Only 12 of 63 successful scene–program pairs passed both swap tests. Crossing worlds and behaviors reveals compensating errors even when a robot has already succeeded in its own reconstruction. (Compare · RoboSimReady)
- **Evidence** Crossing reconstructed scenes and behaviors in reference-feasible set B, only 12 of 63 successful own pairs passed both transfer tests and 30 failed both.
- **Compare** 3DSceneBench (2612.25847)
- **Limits** Diagnostics require recoverable pairs and privileged positional alignment, and demonstration replay leaves physics under unseen actions unresolved.
- **Source location** §§3.3, 10.1, Tables A13, A15, §13
- **Next check** Cross-test unseen actions and contact parameters.

### [DiscoDemo](https://arxiv.org/html/2610.32093v1#A6.T7) · A · L2

Encourage distinct successful solutions during expert training and test their value at fixed demonstration count.

- **What should change at a fixed demonstration budget?** With 3,000 successes per task and the same student recipe, rewarding different expert solutions doubled hardware completions from 31/80 to 62/80. This separates how the teacher moves from how trajectories are rendered. (Compare · PyRUA-DataFarm)
- **Evidence** With 3,000 successes per task and the same π₀.₅-DROID student recipe, the P-RFCL control without the diversity objective scored 31/80 across four FR3 tasks versus 62/80 with it, 20 trials per task.
- **Compare** ORCAs (2612.00846)
- **Limits** Hardware uses the first preselected training seed. Expert generation needs privileged state, resets and explicit success checks.
- **Source location** §§3.2–3.4, 4.1–4.5, App. F.1 Tables 7–8
- **Next check** Match retained counts and generation time across seeds and contact tasks.

### [VerifLM](https://arxiv.org/html/2611.03268v1#S5.SS5.p2.1) · A · L2

Single-model and multi-model checks on the same hardware tasks support accounting for parameter uncertainty when selecting actions.

- **What can simulation verify before acting?** Checking several physical parameter settings raised hardware success from 92/216 to 130/216 across nine tasks. This directly tests whether accounting for uncertainty before action changes real outcomes. (Compare · GroundedRUA)
- **Evidence** MuJoCo tests poses near an edited-image goal across varied scales and physical parameters. Success rose from 92/216 with a single reconstruction to 130/216 over nine KUKA tasks, 24 trials each.
- **Compare** RehearseBot (2612.24939)
- **Limits** Parameter variation cannot recover missing contact features in the reconstruction.
- **Source location** §§IV-F–G, V, Table VI
- **Next check** Execute alternatives from matched states and verify predicted rankings.

### [PyRUA-DataFarm](https://arxiv.org/html/2611.05320v1#S6.SS1.p1.1) · A · L2

Separating calibration, simulation, rendering and review shows how fixed and marginal data costs scale.

- **What should change at a fixed demonstration budget?** Rendering the same actions with real images raised hardware success from 21/100 to 87/100 over standard simulation randomization. Separate calibration and review costs help price another rendering against collecting a new motion. (Compare · DiscoDemo)
- **Evidence** After simulator skill probes, rendering identical actions with real images gave π₀.₅ 87/100 physical successes under tablecloth and lighting shifts versus 21/100 for standard simulation randomization and 46/100 for teleoperation, with 100 demos and 20 tests per task across five tasks.
- **Compare** ORCAs (2612.00846)
- **Limits** Estimated cost per admitted episode fell from $1.06 at 100 to $0.83 at 1,000, yet the cheapest adaptation setup admitted joint-speed violations.
- **Source location** §§4.3–4.6, 5, 6.1–6.2, Fig. 4, Table 4
- **Next check** Compare cost per useful hour with matched students and hardware acceptance.

### [AMP1](https://arxiv.org/html/2611.09892v4#S2.SS3.SSS0.Px1.p2.1) · A · L2

Notes alone approach full practice gains, making text memory an essential control for reusable code.

- **Which experiences should the agent keep?** Across five categories covering 42 tasks, practice with notes alone reached 82.2% against 84.1% with code and notes. This makes notes alone an essential control for reusable code. (Compare · RUA-Forget)
- **Evidence** AMP1+ writes code and notes from rewards and transcripts. Held-out success averaged over five RoboDojo categories covering 42 tasks rose from 26.4% to 84.1%, reaching 82.2% with notes alone during practice.
- **Compare** OpenRUA (2610.02459)
- **Limits** Five practice runs per task on seed 0 were selected on seed 1 and scored on seed 2. Reasoning paused simulation, so this does not measure a single live deployment.
- **Source location** §§2C, 4E, Fig. 4F–N
- **Next check** Swap interfaces at fixed model and observation access.

### [PEAR](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1) · A · L2

Simulation rewards train the reasoning model that directly selects end-effector targets.

- **How does simulation shape what the model learns?** Holding scenes fixed while switching the requested task exposes whether the action model follows intent. PRIME varies the environments instead. PEAR's training differences limit attribution to RL. (Compare · PRIME)
- **Evidence** With scene and start held fixed, changing the task moved PEAR from 74.4% to 57.4% versus 96.9% to 0.75% for the comparator.
- **Compare** PyRUA-Coder 1.0 (2612.17172)
- **Limits** The policies differ in training targets and data. Training in two simulators cannot isolate RL alone.
- **Source location** §§3–5, Fig. 4b
- **Next check** Compare pose and code actions on one backend for throughput and held-out success.

### [SimAudit](https://arxiv.org/html/2611.25179v1#S4.T2) · A · L2

Generated counterexamples become regression tests for the checker. Scoring the same extended runs shows which defects matter to deployed policies.

- **Does the score reflect task success?** Constructed tests exposed 40 false credits and 21 false rejections across 49 tasks. Rescoring changed individual results yet preserved rankings in all three suites. This bounds when a defective rule actually changes model selection. (Compare · RSIJudge)
- **Evidence** Across 142 tasks, agents proposed 568 tests. The original checkers returned 183 predicted verdicts. Visual review and deduplication left 40 false credits and 21 false rejections on 49 tasks. On 11 affected RoboDojo tasks with ten layouts each, rescoring raised VPP from 30.0% to 39.1%. Policy order held across all three suites.
- **Compare** Epoch AI · RoboDojo audit (epoch-robodojo-audit)
- **Limits** RoboDojo and RoboCasa365 retests target affected tasks. Execution continued past first credit. All ten early credits for objects still held ended correctly when opening continued, while a passing stack began falling within 60 ms.
- **Source location** §§1, 3.2–3.3, 4.2–4.4, Tables 1–2, Apps. C–E
- **Next check** Test both incomplete actions and valid alternatives. Record first credit and settled outcomes separately, then rescore held-out policy traces under both rules.

### [Judgment-in-the-Loop](https://arxiv.org/html/2611.30188v2#S4.SS4.SSS0.Px1.p1.1) · A · L2

Targeted interventions beat equal chunks from full demonstrations, while replay and student successes mitigate regression.

- **Which interventions help the student learn?** Adding replay and student successes to takeover clips lifted hard-condition success from 29.4% to 42.4%. Rechecking mastered conditions exposed a residual regression even after replay. (Compare · Hill climbing)
- **Evidence** Under dynamic routing over 100 RoboTwin 2.0 conditions, adding own successes and replay to intervention clips raised Fast-WAM hard-condition success from 29.4% to 42.4% after one round.
- **Compare** Agent on Guard (2611.30101)
- **Limits** Mastered conditions recovered from 84.6% to 90.4%, still short of the original 90.8%, leaving residual regression.
- **Source location** §§3.4–3.6, 4.1, 4.4, Table 6
- **Next check** Compare continuation with intervention at a saved failure state.

### [RUIBench](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1) · A · L2

Interface tests isolate completion reporting. Existing final frames can expose false success claims.

- **Which interface should an agent use?** Across 13 interfaces, program access raised Claude Code success by 11 points but Codex by only 2.7. Counting actions per program helps explain why the same tool produces different gains. (Compare · X-Harness)
- **Evidence** Each frontier agent ran 1,950 episodes across 30 tasks, 13 interfaces and five missions per task. Programs raised Claude Code from 64% to 75% mean success and cut median turns from 30 to 12.
- **Compare** X-Harness (2611.34778)
- **Limits** Codex averaged only 0.9 actions per program and gained 2.7 points. Interface effects depend on how the agent uses programs.
- **Source location** §§4.1–4.2, 5.1–5.2, Table 3
- **Next check** Resume before the false claim and test active rechecking.

### [RoboClock](https://arxiv.org/html/2611.32233v1#S5.T5) · A · L2

Separates physical success, timely success and timely success with inference charged. The simulator replays prior controls over the measured delay.

- **Can the agent deliver on time?** On 60 tasks, physical success fell from 22.8% to 19.0% under deadlines and to 3.0% after charging inference. Replaying previous controls separates those costs, though rendering and observation delivery remain uncharged. (Compare · DeployBench (Factory))
- **Evidence** Across 60 easy tasks and 10 seeds each, GPT-6 Astra with tool control scored 22.8% physical success, 19.0% under timing constraints and 3.0% after charging inference. The latter two rates were zero on the 17 throughput tasks.
- **Compare** RUABench (2612.25287)
- **Limits** Synchronous chunk replay includes policy and fixed control delays but excludes rendering and observation delivery. Throughput thresholds use a reference controller in simulation.
- **Source location** §§3.1, 4.1–4.3, 5–7, Tables 5, 9, Figs. 3, 5
- **Next check** Trace observation to actuation and report whole orders and individual units separately.

### [PyRUA-Dex](https://arxiv.org/html/2611.33144v2#S4.T2) · A · L2

Removing checkpoint access changes what a coding agent can learn within a development run. The endpoint is the frozen program’s ability to finish a whole task. This makes state restoration a research variable for sandbox design.

- **Which parts of skill development should an agent control?** Removing intermediate restores cut success from 54.2% to 14.4% on five tasks. This directly tests a simulator feature during development, though one uncapped search per setting leaves compute effects unresolved. (Compare · EdgeRunner)
- **Evidence** On five Bench2Dex tasks the programs produced by exploration averaged 54.2% success. Removing intermediate resets gave 14.4%, removing shared memory 27.9%, and using one agent instead of eight 9.7%. Each program ran on 200 test episodes per task.
- **Compare** Cléo (2612.07934)
- **Limits** One exploration round per variant, with stage counters and no time or token cap. The separate physical result of 86/110 used tactile sensing and refined programs after simulator corrections. It cannot isolate a reset effect.
- **Source location** Table 2, §§3.3, 4.1, 4.3 and 5, Tables 4–5, Appendix A
- **Next check** Match time, tokens and environment steps over independent builds. Recheck earlier skills after each change to the simulator.

### [Grounded RSI](https://arxiv.org/html/2611.39595v2#S8.T5.2.8) · A · L2

Judge improver changes over independent development runs and predefined safety gates.

- **Does changing the improvement method help?** Changing the proposer raised pooled passes to 214/297 but broke a safety condition. Counting independent development runs weakens the evidence. This directly tests improvement of the method beyond carrying experience forward. (Compare · RUA-RSI)
- **Evidence** After an improver rewrote its proposal procedure, pooled final passes rose from 138/297 to 214/297 across three inner runs, but unsafe episodes rose from zero to two, failing a preset condition.
- **Compare** UW-Evolve (2612.23990)
- **Limits** Two baseline runs shared recorded episodes and a run-level comparison gave one-sided p=0.10, leaving recursive gains unresolved.
- **Source location** §§8.1–8.4, 9.1, Tables 5–6
- **Next check** Rerun both improvers independently and analyze campaign-level differences.

### [Harness²](https://arxiv.org/pdf/2611.41846v2#page=9) · A · L2

An agent chooses skills to train and distill. Replacing one stage at a time localizes failed handoffs.

- **Which parts of skill development should an agent control?** Replacing the last two stages with early student policies yielded 0/28 despite 28/28 with teachers. This isolates a handoff failure after stage selection, though the test spans just 14 layouts. (Compare · EdgeRunner)
- **Evidence** Across five insertion stages, teachers achieved 28/28. Substituting the student for the first three gave 20/28, but for the last two gave 0/28.
- **Compare** Cléo (2612.07934)
- **Limits** This used an early student and 14 handover layouts twice each. A task simulator and object models were supplied.
- **Source location** §§3.3–3.4, p.9 Table 4
- **Next check** Swap teachers stage by stage on new objects and track human preparation.

### [USDCraft v2](https://arxiv.org/html/2612.03411v1#S4.T5.fig1) · A · L2

An agent changes a simulator’s asset compiler and its checks after failed interactions. Independent scoring becomes essential when validation can change too.

- **How can agents extend a simulator and test their changes?** Rechecking both compiler versions with one final verifier separates some asset improvement from scorer changes. Unlike the solver study, it tests the danger of letting the agent edit its own checks. (Compare · Litchi)
- **Evidence** In one four-round loop on 24 development objects, the agent kept 20 of 24 edits. On 60 held-out objects generated twice per version, action response rose from 64.4% to 76.4% using the final validator for both. Final assets scored 73.8% with the earlier validator.
- **Compare** RoboSimReady (2612.00957)
- **Limits** One evolution run. The separate 90% deformable result used a longer-developed harness. Public code covers physics checks, with interactive improvement still listed as planned.
- **Source location** §§3.2, 4.1–4.7, Tables 3, 5 and 18–19, App. D
- **Next check** Cross both generators with both validators and compare human judgments of the same recorded interactions.

### [Hill climbing](https://arxiv.org/html/2612.05579v1#S4.T3.6.4) · A · L2

Brief takeovers rescue tasks cheaply, yet a separate fixed-count demonstration substitution fails to improve student performance.

- **Which interventions help the student learn?** Editing one action chunk nearly matched takeover at a fifth of its time cost. A separate fixed-size demonstration swap failed to improve learning, separating rescue value from training value. (Compare · Judgment-in-the-Loop)
- **Evidence** Replaying a failed prefix, editing one action chunk and resuming the policy raised success on 200 RoboCasa episodes from 58% to 78.5% versus 79% for takeover, costing 212 versus 1,119 seconds per failure.
- **Compare** RAX (2610.22496)
- **Limits** Search recovery did not guarantee learning gains, as replacing 25 of 50 LIBERO-Plus demos with takeovers moved three-seed mean success from 59.3% to 57.3%.
- **Source location** §§3–4, 5.2, Fig. 2, Tables 2–3
- **Next check** Execute alternatives from matched states and verify predicted rankings.

### [Cléo](https://arxiv.org/html/2612.07934v1#S4.F7.sf2) · A · L2

The agent builds the task and trains a policy that runs without it. The development process itself becomes an evaluation target.

- **Which parts of skill development should an agent control?** Cléo follows the entire route through teacher intervention, student training and deployment. Different hardware objects across versions weaken the causal comparison. EdgeRunner better isolates where to spend training time. (Compare · EdgeRunner)
- **Evidence** Privileged teaching, corrective takeovers and simulator revisions from hardware feedback yielded 84.3% pickup success for the fourth Qwen action model versus 65.7% for direct Astra control over 70 simulated trials per version.
- **Compare** SimEX (2609.38982)
- **Limits** Physical tests used 60 trials per version with different objects, rope and paper remained hard to model, and shoelace tying required examples or human help.
- **Source location** §§3.1–3.4, 4.1, 5, Figs. 6–7, 12–13
- **Next check** Measure human asset preparation and corrections on unfamiliar tasks.

### [RoboCodeVerse](https://arxiv.org/html/2612.10470v3#S4.T1) · A · L2

On 60 qualified assets the verifier caught all four severe defect types in every test, yet flagged only 31.7% of fused hulls and rejected 11.7% of unchanged copies. A positive control is essential when testing defects.

- **How can a generated scene prove it supports interaction?** The verifier rejected 11.7% of unchanged copies. Following outputs from 200 paired kitchen briefs into policy training also tests whether the full verification workflow produces more useful assets. (Compare · RoboSimReady)
- **Evidence** With 200 shared kitchen briefs, verified deliveries rose from 7.5% to 51.0%. Training on each arm’s full output yielded 47.6% versus 51.9% over 279 kitchen tasks, a 4.3-point gain with a 95% interval of 0.2 to 8.5.
- **Compare** RoboSimReady (2612.00957)
- **Limits** The intervention bundles tools, physics rules, reports and structural review. Isaac Sim passed 95.1% of 528 interactions that already passed in MuJoCo. This conditional comparison has no hardware arm.
- **Source location** §§3.4 and 4.2, Table 1, Appendices B.4–5 and F.13–14
- **Next check** Repeat tests on unchanged copies and isolate the effect of each feedback component on downstream policy learning.

### [RoboExam](https://arxiv.org/html/2612.15228v1#S5.SS4.SSS0.Px3.p1.1) · A · L2

Substituting future information at a matched decision point reveals when even accurate predictions fail to enable repair.

- **Which decisions belong to the agent?** At 200 fixed decisions, perfect video previews raised local successes from 130 to 136. In 21 repairable hard cases, only one of 63 attempts worked. This separates predicting a failure from choosing a fix. (Compare · Embodied First Exam)
- **Evidence** Replaying fixed states and plans at 200 decision points across 21 tasks, the agent attained 130 local goals without previews and 136 with simulator ground-truth video.
- **Compare** 123 Rounds (2609.31760)
- **Limits** Privileged search found repairs for 21 hard cases. With three repeats each, ground-truth video still yielded just 1/63 successes, exposing a correction bottleneck.
- **Source location** §§4, 5.4, Table 2, App. E.2
- **Next check** Swap predictor, planner and executor independently and rerun full tasks.

### [Emelia](https://arxiv.org/html/2612.16207v1#S4.SS2.p1.1) · A · L2

Similar training-engine scores mask a large transfer gap, making process checks central to autonomous skill expansion.

- **Which successful demonstrations can a student learn from?** Screening movement quality barely changed training-engine success yet raised MuJoCo transfer from 40.7% to 74.1%. That is a distinct process check. The hardware deployer changed, limiting the transfer claim to engines. (Compare · FOCUS)
- **Evidence** Process filtering during exploration, PPO tracking and DAgger raised five-task random-goal success from 76.7% to 77.9% in Isaac Gym but from 40.7% to 74.1% in zero-shot MuJoCo.
- **Compare** Agentic Data Curation (2612.06252)
- **Limits** Each round used 40–120 human calibration labels, and the 33.4-point gap is across simulators while hardware used a separate deployer and motion capture.
- **Source location** §§III-A, IV-A–D, Tables I–II, Fig. 5
- **Next check** Compare both filters using the same deployed controller.

### [ALTER](https://arxiv.org/html/2612.16706v1#S4.T2.2.4) · A · L2

Four weight edits reveal the cost of retention for new tasks that the best edit obscures.

- **What survives when the teacher leaves or the weights change?** The edits retained 91.4% on old tasks. The best edit reached 70.7% on new tasks against 54.3% averaged over four sessions. This exposes selection effects that one deployment score misses. (Compare · PARIS)
- **Evidence** Editing π₀.₅’s LoRA update after learning a LIBERO-PRO spatial swap yielded 91.4% old-task success across four sessions versus 24.5% for two LoRA seeds under 600 held-out episodes per method.
- **Compare** Patch, Don’t Retrain (2612.10458)
- **Limits** New-task success fell from 72.7% to 54.3% on average, with 70.7% confined to the best editing session.
- **Source location** §§III-B–C, IV-A–C, Table II
- **Next check** Freeze edits and retest both old and new tasks.

### [PyRUA-Coder 1.0](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1) · A · L2

Keeping reasoning annotations on matched trajectories informs labeling choices. The contribution of code as an action interface remains open.

- **How does simulation shape what the model learns?** Keeping Python and 2,048 teacher traces fixed isolates the value of reasoning annotations across two target benchmarks. That supports a specific data decision the broader action-training comparison leaves open. (Compare · PEAR)
- **Evidence** Two SFT runs used identical Python from 2,048 teacher traces. Keeping residual reasoning annotations added 6.6 points on RoboTwin 2.0 and 12.1 on RoboLab-120.
- **Compare** PEAR (2611.18562)
- **Limits** In-domain changes were about one point. This isolates annotations, not code versus poses.
- **Source location** §4.2, Fig. 6, Table 4, §4.3
- **Next check** Match perception and reasoning annotations before comparing poses with programs.

### [AGenCode](https://arxiv.org/html/2612.20951v1#S5.SS1.p2.1) · A · L2

Frozen code beats closed-loop PPO with matched observations and training instances, warranting both routes in skill development trials.

- **Which parts of a control program should an agent rewrite?** Frozen grasp code reached 98.95% against 96.92% for PPO over 18,200 held-out simulations with matched observations and training instances. This directly tests when developing code can compete with training a controller. (Compare · SCTC)
- **Evidence** Refining low-level grasp code from failures and finger kinematics yielded 98.95% success over 18,200 held-out simulated instances versus 96.92% for closed-loop PPO with matched observations and training instances.
- **Compare** EmbodiedSWE (2609.27308)
- **Limits** Physical grasping allowed three attempts per object to reach 48/50, and the separate humanoid controller required full simulator state.
- **Source location** §§IV-A–B, V-A, V-E, VI, Table II
- **Next check** Freeze the program and vary initial states.

### [SCALPEL](https://arxiv.org/html/2612.23648v1#S4.SS3.SSS0.Px2.p1.1) · A · L2

Local tests save development time. Full regression still catches misses.

- **Can cheaper tests detect regressions?** Local patch checks reduced revision time by 70.1 minutes, but 3% of local passes failed end to end. That quantifies the price of skipping regression runs alongside RoboRSI's case counts. (Compare · RoboRSI)
- **Evidence** Rebuilding prefixes and checking entry states for local patches cut refinement from 248.7 to 178.6 minutes versus free editing with full tests on ten RoboDojo tasks, lifting success from 45.7% to 47.9%.
- **Compare** 123 Rounds (2609.31760)
- **Limits** Full audits rejected 3% of local passes, and node editing alone with full tests reduced success to 33.7%.
- **Source location** §§3.1–3.3, 4.3, Table 3
- **Next check** Compare local and staged testing at equal debugging time.

### [Narcissus](https://arxiv.org/html/2612.26114v1#S4.T4.2.3) · A · L2

Video reconstruction, action replay and contact calibration test whether the replica guides later manipulation.

- **How should physical measurements change simulation and deployment?** Two alternative twins each placed 35 simulated tiles yet failed all three hardware runs. Contact debugging and frozen tests across five new layouts trace how reconstruction decisions affect a whole program. (Compare · RoboRAS)
- **Evidence** Staged contact and hardware calibration combined failure-state debugging with full-horizon tests, and both alternative twins placed 35 tiles in simulation yet failed all three physical runs each, while frozen Narcissus filled 99/99 cells across five further unseen layouts.
- **Compare** RoboSimReady (2612.00957)
- **Limits** Cat served as the calibration anchor with just one post-freeze trial, and changes to safeguards and recovery prevent isolating calibration.
- **Source location** §§2.1, 2.5, 4.5–4.6, Tables 4–5
- **Next check** Vary objects and friction while separating timing calibration from geometry.

### [ToyBlocks](https://arxiv.org/html/2612.27334v1#A9.T17.3.3) · A · L2

Explicit hypotheses aid skill documentation under a fixed budget, with little advantage when task examples are absent.

- **Which improvements persist across versions?** With examples and a $25 budget, requiring hypotheses and success criteria raised a fresh agent's successes from 51 to 72 in 114 trials. Without examples the gain was one. This identifies a condition for transferring improved documentation. (Compare · TouchICL)
- **Evidence** With a $25 experimentation budget and 49 in-distribution examples, requiring hypotheses and success criteria before revising skill descriptions lifted a fresh agent from 51 to 72 successes over 114 stacking starts. Expert descriptions yielded 41.
- **Compare** Skills and curriculum (2611.09030)
- **Limits** Without examples the two protocols scored 36 and 37 successes. Failures were scripted, so test whether task examples remain necessary with learned-policy failures.
- **Source location** §9.3, Fig. 15, App. I.4, Table 17
- **Next check** Repeat development on natural failures and cross examples with experiment design.

### [COHERE](https://arxiv.org/html/2612.27471v2#S4.SS1.p1.1) · A · L2

A dedicated resetter lets physical workstations gather experience across unattended episodes.

- **When does practice transfer to new tasks or hardware?** A fresh agent went from 2/10 to 10/10 using frozen libraries from before and after 200.6 robot-hours. This adds a physical reset and collection cost that a simulated library curve cannot show. (Compare · ASPIRE)
- **Evidence** Alternating execution and reset planners with asynchronous updates sustained five bimanual stations for 311 unattended episodes over 200.6 robot-hours, and fresh agents solved 2/10 versus 10/10 tasks with seed versus evolved libraries.
- **Compare** ENPIRE (2606.19980)
- **Limits** Counts refer to tasks, individual effects of 137 accepted changes were unresolved, and tests used predefined tabletop tasks with parallel jaws.
- **Source location** §§III-C–E, IV-A–B, V, Fig. 2
- **Next check** Use an independent judge and count failed resets and human assists.

### [LOGIC](https://arxiv.org/html/2612.30258v2#S5.T3) · A · L2

The coding agent generates separate programs for plausible handle locations and hinge directions. A matched search budget isolates the value of these alternatives from repeated sampling.

- **Which parts of a control program should an agent rewrite?** Under a matched search budget, testing geometric hypotheses raised mean success from 46% with repeated sampling to 82%. This isolates what the agent should vary within the program it chooses to edit. (Compare · SCTC)
- **Evidence** Across six simulator-state and three RGB-D tasks, replacing geometric branches with repeated sampling while retaining tuning and evolution cut mean success from 82% to 46%. The separate 18-task RLBench study froze programs and tested 50 held-out starts per seed across five seeds.
- **Compare** CaP-X (2603.22435)
- **Limits** On the 18 tasks, adding evolution raised mean success from 65% to 71% while search grew from about 72k to 172k rollouts per task. Hardware transfer and recovery of the true geometry remain untested.
- **Source location** §§4–5, Tables 1, 3, 9–10, 12–13, Apps. D.3, F.1–F.6
- **Next check** Match rollout and wall-clock budgets and compare adding hypotheses, tuning parameters and revising code.

### [VibeArena](https://arxiv.org/html/2612.32424v1#S4.F7.fig1) · A · L2

The generator retains construction rules and changes the order of checks. A fixed controller tests whether the resulting worlds support interaction.

- **How can a generated scene prove it supports interaction?** Five independent runs tested evolving construction rules with a fixed controller. Including generation and loading failures, held-out opening and retrieval rose from 40% to 53%. Repeated builds complement single-run validator comparisons. (Compare · USDCraft v2)
- **Evidence** Five independent runs covered eight rounds on 135 descriptions. In Isaac Gym, opening and retrieval rose from 40.0% to 53.0% on 30 held-out requests with ten matched seeds each. Generation and loading failures counted against each frozen snapshot.
- **Compare** 3DSceneBench (2612.25847)
- **Limits** The controller never changed. Better task execution in generated worlds leaves the value for training new policies untested.
- **Source location** §§3.3, 4.2, 4.4–4.5, Tables 5–6, Apps. A.5, D.5
- **Next check** Train with each generator under matched interaction budgets and evaluate both policies on the same external tasks.

### [TSAF](https://arxiv.org/html/2612.32909v2#S5.T1) · A · L2

Paused physics can make a poor online controller a useful teacher for dynamic manipulation. Test its student in real time.

- **Which interventions help the student learn?** A teacher too slow for direct deployment still produced students that caught moving targets on hardware. Selecting 20 successes per task leaves the cost of obtaining those demonstrations open. (Compare · RUABench)
- **Evidence** MuJoCo advanced only during action execution. GPT-6.2 Astra took a median 5.6 s per decision. Each set of 20 successful demonstrations grew to 1,000. Across 20 PiPER trials per task, direct control solved none. Students solved 15 rolling-ball, 13 moving-basket and 9 bouncing-ball trials.
- **Compare** RUABench (2612.25287)
- **Limits** Without real background patching the bouncing-ball student scored 0/20. The 20 selected successes do not measure acquisition cost.
- **Source location** §§III-B–E, IV-B–C, V-A–B, Table I
- **Next check** Compare paused and live teachers at equal cost, then test students with matched augmentation and rendering.

### [PARIS](https://arxiv.org/html/2612.34830v1#S4.T1) · A · L2

Students request corrections during training. Replay retains the executed action prefix. The teacher’s use of memory and the student’s later unaided performance are evaluated separately.

- **What survives when the teacher leaves or the weights change?** After removing the teacher, students completed 197/200 hardware insertions against 150/200 without corrections. This tests independent deployment beyond identifying a bad handoff in simulation. (Compare · Harness²)
- **Evidence** After π₀.₅ fine-tuning on 200–600 demonstrations per task, four physical insertion tasks had 50 teacher-free tests each from full starts with a 40 s limit. No corrections, human corrections and PARIS yielded 150, 199 and 197 successes out of 200. Separately on Isaac Lab peg insertion, learned requests cut correction sessions from 128 to 24 versus random requests. Unaided tests rose from 48/50 to 50/50.
- **Compare** Code as DAgger (2612.10332)
- **Limits** One final checkpoint per condition. Humans labeled phases, judged outcomes and approved continuation. Memory comparisons sampled hard states separately and measured intervention success. Student gains from memory and equivalence to human correction remain open.
- **Source location** §§3.2–3.6, 4.1–4.6, Tables 1–4, App. A.1
- **Next check** Match challenge states and training budgets with and without teacher memory. Log waits, executed prefixes and recovery after handback. Retrain independently and blind-test the student.

### [Visual reward audit](https://arxiv.org/html/2612.36350v1#S4.SS2.p3.1) · A · L2

The same ranking of demonstrations can train very different policies. A simulator can test the learning effect of a reward directly.

- **Does the score reflect task success?** Raising a reward potential to its fourth power preserved demonstration rankings but increased normalized learning-curve area by 12.93 points over 300,000 steps. Reward selection needs a downstream training test at the intended budget. (Compare · RSIJudge)
- **Evidence** Across ten LIBERO-Object tasks the authors transform the same Robo-Dopamine potential from q to q⁴. Rank metrics stay fixed while normalized learning-curve area rises by 12.93 points on average with a 300k-step budget.
- **Compare** VLM reward judges (2612.33811)
- **Limits** This tests reward shaping within a finite budget. A different optimizer or horizon can change which transformation wins.
- **Source location** §§3–4, Fig. 2, Apps. B–D
- **Next check** Run paired learners for each proposed reward and report final success as well as learning speed.

### [Virtual Hand](https://arxiv.org/html/2612.40013v1#S4.T4) · A · L2

A controlled rendering change makes identical action mapping usable. A simulator can supply the policy’s live observations as well as its training demonstrations.

- **How should physical measurements change simulation and deployment?** In simulation with exact poses and fixed action mapping, redrawing the arm raised pin insertion success from 0/400 to 399/400. The half-speed hardware study also uses the twin during execution, extending its role beyond predeployment calibration. (Compare · Narcissus)
- **Evidence** With the same π₀.₅ checkpoint per task and no commanded grasp perturbation, a Franka FR3 passed 7/40 pin and hex insertions using camera images, 22/40 using an estimated twin and 38/40 when the twin redrew the arm at the nominal grasp and mapped commands back. With exact poses in simulation, redrawing the arm raised pin success from 0/400 to 399/400 at fixed action mapping.
- **Compare** SpatialHarness (2610.12457)
- **Limits** Real trials used 2.5 mm radial clearance and a half-speed clock. With perturbed grasps only Virtual Hand was formally tested on hardware, passing 71/80 with π₀.₅. The grasp estimate stays fixed during contact.
- **Source location** §§III-C, IV-A–E and V, Tables II–IV, Fig. 5
- **Next check** At full speed, compare the same policy with and without redrawing after measured slip. Record estimation error, render latency and physical seating depth.

### [SCTC](https://arxiv.org/html/2612.40577v1#A3.T10) · A · L2

Separate changes in appearance and dynamics reveal which module an agent can safely leave fixed. The evaluator holds the simulator state and the program acts locally from images.

- **Which parts of a control program should an agent rewrite?** In PushT, editing the encoder alone reached 99.87% across visual changes. Controller edits reached 88.7% in a separate mass test. Restricting edit permissions tests which module can stay frozen. (Compare · LOGIC)
- **Evidence** In simulated PushT, across 11 visual changes with 300 seeds each, equal weighting of five perturbation families gave 52.51% success frozen, 99.87% after encoder-only repair and 99.84% with unrestricted edits. A separate 20× mass test gave 46% frozen, 88.7% with controller edits and 90.3% with unrestricted edits.
- **Compare** GaP (2607.05369)
- **Limits** Table 2 selects six conditions from four families. Its frozen baseline is 11.21%. The mass test uses a different coding model, three repairs per scope and 100 seeds per repair. Neither comparison establishes hardware transfer.
- **Source location** §4.2 Table 2, Appendix C.1–2 Tables 10–11, E.2 Table 18
- **Next check** Cross visual and dynamics shifts. Compare localized and unrestricted edits with matched build budgets, then rerun earlier cases for regression.

### [RUA-Forget](https://arxiv.org/html/2612.41181v1#S2.T1) · A · L2

Forking both physics and dialogue reveals when memory reverses its effect. Keeping fresh cameras, code state and remaining steps aligned separates forgetting from another look.

- **Which experiences should the agent keep?** Clearing dialogue after a slip added 58 completions, while clearing it with a secure grasp lost 55. Forking both physical and dialogue state reveals a reversal hidden by the average. (Compare · AMP1)
- **Evidence** For 131 Fast-RUA 4B-RL grasp histories in LIBERO, clearing dialogue after a slip during motion raised completions from 24 to 82. With the grasp intact it cut completions from 113 to 58. Equal weighting yields a gain of just 1.15 percentage points.
- **Compare** LiveRUA (2612.34811)
- **Limits** The simulator pauses for inference and checks. Intact losses were much smaller for CaPtain-4B. In the separate online study, 140 scheduled slips included 131 actually applied across matched controllers.
- **Source location** §§2.1–2.4, 4, 6, Tables 1, 10, 22, 37, 43 and Appendix F
- **Next check** Repeat the four branches under a live clock, using observed slip frequencies. Count both avoidable clears and completed tasks after a second grasp.

### [AsyncRoboSim](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15) · A · L2

Running physics during inference improved the ranking of policies against real robots on two tasks.

- **Which simulation errors change decisions?** Keeping physics running improved agreement with hardware rankings on both tasks. One policy still scored 93% in simulation and 30% on hardware. This isolates the clock's value for selection while exposing large absolute errors. (Compare · TwinTrial)
- **Evidence** Using nine policies with hardware results per task, we recalculated Spearman correlations from the tables. Paused to asynchronous simulation gave 0.485 to 0.664 on Can and 0.782 to 0.975 on Square. Each policy had 400 trials per simulation mode and 20 on the real arm.
- **Compare** VLALagBench (2611.03103)
- **Limits** Ranks can agree even with large errors in success. BC-GMM on Can scored 93% in asynchronous simulation and 30% on hardware. Only two tasks had hardware trials.
- **Source location** §§3–4, Tables 1, 5–6, pp. 5 and 15
- **Next check** Retest rankings on new tasks and agent loops while measuring absolute error separately.

### [ReSteer](https://arxiv.org/html/2603.17300v1#S3.T1) · A · L3

The release exposes how counting unchanged tasks and immediate switches affects the score. It also reveals a regression on direct starts alongside gains after commitment.

- **Can the robot change course mid-task?** The release separates 17,100 switches after motion from unchanged goals and immediate switches. Training lifted step-25 success from 34% to 88% while direct starts slipped from 97% to 92%. (Compare · LiveRUA)
- **Evidence** In the authors’ LIBERO rerun, π₀.₅ scored 34.0% on distinct task pairs, 57.3% after training on 4,500 transitions and 59.6% after refining on successful switches. For 900 trials per switch step, the base and final policies scored 97% and 92% at step 0, then 34% and 88% at step 25.
- **Compare** Talk2Switch (2612.37610)
- **Limits** Of 20,000 trials per policy, 2,000 keep the task and 900 change it before any action, leaving 17,100 actual switches by our count. The 300-step budget includes the prefix. The release changes layouts and label case relative to the paper and relaxes one placement check relative to upstream LIBERO.
- **Source location** §§III-B–C, IV–V, Table I. Release docs/replication.md L14–35, L77–96, L137–147, docs/protocol.md L15–31, L52–59, eval/rollout.py L63–86, eval/score.py L33–60
- **Next check** Report direct starts, unchanged goals and nonzero switches separately. Hold the remaining action budget, label case and placement test fixed.

### [InSight](https://arxiv.org/pdf/2606.24884v2#page=6) · A · L3

Matched stops, acquisition attempts and end-to-end reuse expose separate requirements for calling and learning primitives.

- **Can the robot change course mid-task?** Segmentation changed correct hardware stops from 0/16 to 16/16 at planned boundaries. A separately tested 14-step chain connects precise stopping to skill composition. Arbitrary cancellation remains untested. (Compare · ReSteer)
- **Evidence** On xArm, segmenting pick-and-place demonstrations yielded correct stops at primitive boundaries in 16/16 matched starts versus 0/16 without segmentation. After learning twisting and pouring separately, the 14-primitive chain succeeded in 80% of 25 trials versus 4% for zero-shot CaP-X, with no combined demonstrations.
- **Compare** Executable but Not Composable (2612.30380)
- **Limits** The stops occur at intended boundaries. There is no arbitrary cancellation test. In simulation, approaching an already open drawer could close it prematurely, prompting an extra VLM check. New motions use a single axis and resets still require people.
- **Source location** §§III-B–C, IV-B–D and V, Table I, Figs. 5–9, Appendix A, pp. 4–8 and 10. sim/libero_flywheel/vlm_flywheel/flywheel_execution.py L717, L801–808, real/xarm_flywheel/runner.py L593–640
- **Next check** Log what ended each primitive and the state left for its successor. Test starts just before and after the intended boundary, plus retention of earlier skills.

### [BiGym 2.0](https://arxiv.org/html/2610.07594v3#S4.T2) · A · L3

Independent development sessions distinguish the chance of producing a good controller from its reliability after freezing.

- **What survives independent testing?** Three independent Opus development sessions produced cup-loading controllers scoring 83, 1 and 1 out of 100. Repeating development exposes variance that more tests of a single frozen submission cannot estimate. (Compare · RLE-Bench)
- **Evidence** For nine G1 tasks, two agents each develop three programs per task. We matched 5,400 test outcomes to 54 programs. Opus cup-loading scores are 83, 1 and 1 out of 100. Table II means are 61% for Opus, 65% for Astra and 75% for π₀.₅.
- **Compare** RLE-Bench (2609.34210)
- **Limits** One demonstration video per coding session versus 60 demonstrations for learned policies. The tool comparison uses another build. Dishwasher closing has a fixed reset.
- **Source location** §§III-D–E, IV–VI, Tables II and IV, App. G · manifest.csv and policies.csv
- **Next check** Repeat development with equal observation and demo access, then change the whole-body controller.

### [RoboRSI](https://arxiv.org/html/2610.12424v1#S4.SS5.SSS3.p2.1) · A · L3

The authors count gains and regressions separately. The public promotion check compares pass counts on other tasks that used the skill. Equal counts can conceal changed failures.

- **Can cheaper tests detect regressions?** Paired starts reveal 86 gains and 41 losses after enabling composite skills. Counting successes alone would conceal the regressions. OpenSauce instead tests selecting a skill for a different task. (Compare · OpenSauce)
- **Evidence** Giving the same agent access to compound skills raised success from 129 to 174 on 600 matched LIBERO-Plus cases. Of these, 86 passed only with the skills, 41 only without them.
- **Compare** Robota-RSI (2612.13193)
- **Limits** This ablation uses its own 120 tasks and five seeds. The median time estimate uses another 118-task sample. The main online runs update the library as evaluation proceeds.
- **Source location** §4.5 Fig. 10 and Tables 1, 5. episode_gate.py lines 116–181
- **Next check** Keep the individual verdicts when promoting a skill. Measure both old-task losses and transfer on untouched tasks.

### [RoboCombine](https://arxiv.org/html/2610.15425v1#S5.T2) · A · L3

Correct timing still leaves many failures. Comparing pose resets with training from feasible handoff states gives a direct test for data collection.

- **Can a policy take the next instruction?** Given correct switching cues, training from feasible handoffs yielded 69 ordered completions in 380 trials versus 16 with random perturbations. This identifies a data collection priority even with perfect stage selection. (Compare · Talk2Switch)
- **Evidence** With the correct order and switch cues supplied, π₀.₅ completed 2.63% of 19 two-stage combinations tested 20 times each. Random perturbation yielded 16/380 ordered completions and resetting only the robot yielded 36/380. Training on single skills from both standard starts and valid states near the ends of successful demonstrations yielded 69/380 without resets.
- **Compare** Boundary-aware policies (2611.32238)
- **Limits** The comparison changes the policy, so the first stage can also change. Hardware results with oracle switching measure mean progress over 13 tasks, rising from 0.75 to 0.80 with five trials each. The released runner discards pending actions by default. The paper lets the chunk finish.
- **Source location** §§3.2, 4.2, 5.2–5.3, Tables 2–3, Apps. C.4 and D.1. README lines 285–297 and handoff_eval/hse.py lines 125–207
- **Next check** Freeze the first skill and replay the same handoff states with each second skill. Vary cue source and whether pending actions finish.

### [YUBI-Real2Sim](https://arxiv.org/html/2610.17521v2#S5.T2) · A · L3

A scene can preserve the order between policies while misestimating the absolute rates. A visual check must demonstrate that it catches harmful ranking errors.

- **Can simulation choose the right policy for hardware?** Reconstruction picked the hardware winner in 8/9 scene–task comparisons despite 31.39 points of absolute rate error. Testing each choice separately exposes decision errors a pooled policy ranking could hide. (Compare · AsyncRoboSim)
- **Evidence** Clean reconstructions picked the observed hardware winner in 8/9 scene–task comparisons despite a mean absolute success-rate error of 31.39 percentage points. Randomly removing 30% of the source views reduced agreement to 6/9. The best image metric predicted ranking reliability on 32/45 held-out decisions. Always predicting agreement got 35/45.
- **Compare** Raiden (2612.36361)
- **Limits** Three scenes and three tasks. Each task compares its own two π₀.₅ variants with 20 real and 80 simulated trials per policy and scene. The 45 decisions reuse these scenes. The public release covers two cup profiles only.
- **Source location** §§III–V, Tables I–II, Fig. 4. Public FR3 Flat release configuration and documented scope.
- **Next check** On additional scenes, freeze a quality threshold and count accepted scenes that reverse a real policy choice. Report rate error alongside ranking.

### [CuraEval](https://arxiv.org/html/2610.38221v1#S4.SS5) · A · L3

Checkpoint selection and evaluation rules can change whether the same training runs favor curation.

- **Which successful demonstrations can a student learn from?** On the same three training seeds, a ten-point filtering advantage became a one-point deficit under a different evaluation protocol. This tests the reliability of curation claims even when the selected examples stay fixed. (Compare · FOCUS)
- **Evidence** On Square, a state-based diffusion policy kept the shortest 75%. Across the same three training seeds, full and selected scored 76.7% and 86.7%. Rechecking the final checkpoint over 200 episodes with shared evaluation seeds gave 80.5% and 79.5%.
- **Compare** CUPID (2506.19121)
- **Limits** Three settings change together. L3 covers the evaluation scripts, not raw seed results. A nonsignificant difference after correction does not establish equivalence.
- **Source location** §§3.2, 4.1–4.5, Table 1, §5, re-evaluation and comparison scripts
- **Next check** Vary one evaluation choice at a time and retain both random and full baselines.

### [Start suppression](https://arxiv.org/html/2610.41609v1#S5.T3) · A · L3

Checking all ten goal predicates exposes unintended actions that the designated success rate hides.

- **Can a policy take the next instruction?** GR00T followed a valid goal change on 192 of 200 starts yet completed some task on 146 impossible requests. Checking every goal reveals unintended execution that ordinary switching scores omit. (Compare · Talk2Switch)
- **Evidence** Recounting 200 LIBERO-Goal starts with an empty string, π₀.₅ completed the designated task 18 times and some task 188 times. Official GR00T N1.7 completed a newly requested task 192 times, yet completed some task 146 times when asked for an impossible action.
- **Compare** Counterfactual recoverability (2612.32650)
- **Limits** The policy was called with an empty string in one simulated kitchen. A missing call, explicit stop and delayed instruction are different conditions. Gate calibration overlapped evaluation starts.
- **Source location** §§III–V, VII, Tables III–V, Apps B–C, data/libero_goal/{pi05,gr00t_n17_official}.csv by g and cond
- **Next check** Log the exact policy input, all achieved goals, contact and peak displacement. Test holding separately from timeouts and active cancellation.

### [RoboRAS](https://arxiv.org/html/2612.12589v3#S3.SS2) · A · L3

Calibration informs the center, spread and correlations of randomization. The published sampler and a separate synthetic projection can be checked, making this a direct reference for simulated data generation.

- **How should physical measurements change simulation and deployment?** Calibration defines a distribution over feasible perturbations. Across 100 Piper trials per scheme, success reached 88% against 59% with manual tuning. This tests the training value of measured variation beyond fitting one replica. (Compare · Narcissus)
- **Evidence** ACT on Piper, 100 real pick-and-place trials per scheme: 74% without DR, 59% hand-tuned, 76% with direct truncation and 88% with SAEP. It matches pose effects in a workspace using adjustable parameters, with a separate camera residual.
- **Compare** Narcissus (2612.26114)
- **Limits** Calibration spans three platforms, transfer only Piper. Raw measurements and the full configuration builder are missing. The example lacks head-camera and dynamic covariance. We did not retrain the policy.
- **Source location** v3 §§3.1–3.2, Eqs. 3–8, Tables 2–3, prior SAEP implementation check at af4e386d1
- **Next check** Hold marginal variances fixed. Ablate correlations, mean shifts and camera residuals separately, then test held-out workspaces and hardware.

### [OpenSauce](https://arxiv.org/html/2612.17072v2#S4.T7) · A · L3

Nine transfer pairs and broad reuse of one skill give different answers. Eight adapters were checked. Prospective skill selection remains open.

- **When does practice transfer to new tasks or hardware?** Nine source–target pairs showed large benefits, yet a single skill reused over 23 tasks lowered the mean. This counterexample makes skill selection a separate decision from library expansion. (Compare · ASPIRE)
- **Evidence** Source skills raised mean success from 41.1% to 93.3% on nine simulation pairs. With one reference across 23 RLBench tasks, the recalculated task mean fell from 80.92% to 78.55%.
- **Compare** RAX (2610.22496)
- **Limits** One annotator grouped tasks after seeing outcomes. Hardware transfers all target NERO. Adapter manifests document one full skill rerun, in LIBERO.
- **Source location** §§3.2–3.5, 4.1–4.2, 4.5.3, Tables 2, 7, 15, App. F.2 · Environment MCP V1.0, VALIDATION.json
- **Next check** Select the reference before testing. Include a no-reference arm and charge for building the new adapter.

### [Hidden Solver Dependencies](https://arxiv.org/html/2612.32182v1#S4.T2) · A · L3

Generated programs may rely on the solver seen during development despite a stable interface. Vary the backend independently at acceptance.

- **What survives independent testing?** Changing the IK solver objective cost 126 successes and gained 13. Replacing just the first divergent reply rescued 55 losses. Backend substitution exposes a hidden dependency even with the agent interface unchanged. (Compare · RLE-Bench)
- **Evidence** For 16 frozen bimanual drawer programs and 320 paired evaluations, changing the secondary objective of damped least-squares IK cut successes from 265 to 152. Table II yields 126 losses and 13 gains. Replacing just the first differing reply rescued 55/126 losses.
- **Compare** RoboShadow (2612.09980)
- **Limits** One model and two simulated tasks. A separate solver scaling change had no significant interaction. No matched handwritten programs establish that the effect is specific to generated code.
- **Source location** §§III–V, Tables II–III, Fig. 4
- **Next check** Cross development and evaluation backends. Replay the first divergent solver reply and trace its downstream effects.

### [Targeted Trajectory Repair](https://arxiv.org/html/2612.32777v1#Sx4.T3) · A · L3

Replan from a recoverable state before a student failure. Train on the corrected suffix without copying the failed approach.

- **How should failures change the training data?** Six FR3 tasks held the final count at 310 trajectories each. Training on replanned suffixes gave an estimated 139/162 hardware successes. Branch sampling alone leaves open which part of a failure to imitate. (Compare · StED)
- **Evidence** On an FR3, six tasks each used nine positions and three repeats. With 310 final trajectories per task, the rounded Table 3 rates imply 139/162 successes for TTR, 101/162 for DemoGen and 69/162 for MimicGen.
- **Compare** Code as DAgger (2612.10332)
- **Limits** Repairs are capped at 100 suffixes per task. The failed-prefix ablation is in simulation. Total generation cost is unmatched.
- **Source location** §§3–4, Tables 2–3 and App. A
- **Next check** Match simulation time for targeted repair, random disturbance and extra original demonstrations.

### [LiveRUA](https://arxiv.org/html/2612.34811v1#A1.T10) · A · L3

Separate in-motion monitoring from planning to distinguish receiving an interruption, stopping and finishing the new goal.

- **Can the robot change course mid-task?** Semantic monitoring improved target-shift success from 45/120 to 65/120. All net gains came from familiar tasks. Separate hardware interruption checks prevent mistaking a stop for completing the revised goal. (Compare · ReSteer)
- **Evidence** With Fast-RUA-27B-RL on 40 LIBERO-Live tasks and three seeds, semantic monitoring versus binary stop and forward lifted target-shift success from 45/120 to 65/120 and goal-switch success from 46/120 to 67/120.
- **Compare** StreamRUA (2612.26902)
- **Limits** All net shift gains came from 32 seen tasks. On eight unseen tasks both got 10/24 with three unique wins apiece. The 90/90 hardware result measures interruption only.
- **Source location** §§3–5, Tables 3–5, App. A Tables 10–12
- **Next check** Stratify gradual drift, new goals, physical stops and ultimate completion by task familiarity.

### [RoboNemesis](https://arxiv.org/html/2612.35259v1#S5.T1) · A · L3

Full benchmark scores still hide failures on solvable starts. Let independent evaluators generate cases for a frozen program and verify solvability with a separate solver.

- **What survives independent testing?** Independent testers found valid failures in 366 of 490 programs with perfect scores. Checking each case for solvability adds a test beyond a fixed hidden split. The advantage over equal-cost random search remains open. (Compare · RLE-Bench)
- **Evidence** Across 32 tasks, nine coding models and three harnesses, summing Table I leaves 124 of 490 perfect programs unbroken by either tester. At least one valid failure surfaced for 366 programs. Each tester ran five searches with up to 60 valid cases each.
- **Compare** RLE-Bench (2609.34210)
- **Limits** Programs read object states and testers inspect code. This is a share of programs with a discovered failure. Equal-cost random testing, training on feedback and physical transfer remain planned.
- **Source location** §§III–VI, Table I, Figs. 3–4
- **Next check** Keep a blind fixed score and compare random, boundary and program-specific sampling at a matched search budget.

### [TouchICL](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1) · A · L3

Skill edits can repair failures and break existing skills at the same time. The release separates both effects at every frozen snapshot.

- **Which improvements persist across versions?** Against the original library, the fourth update rescued 17 failures and lost 12 successes on 120 identical starts. The paired record tracks regressions directly. Transfer to new tasks remains open. (Compare · 123 Rounds)
- **Evidence** On the same 120 held-out scenarios, five skill libraries passed 89, 101, 95, 91 and 94 trials. Relative to the initial version, update one fixed 18 and lost six. Update four fixed 17 and lost 12. A separate first-alert test on 175 pairs gave 119 successes continuing versus 131 interrupting.
- **Compare** TouchMem (2612.01109)
- **Limits** The evolution test holds out seeds on twelve familiar tasks. The physical study used human scoring and different protective settings. It did not compare library revisions.
- **Source location** §§3–4, Fig. 5, Tables 1, 5–6, App. B.4 and release CSV
- **Next check** Select a snapshot on development data and test it once on new tasks, with paired regressions and independent grading.

### [Talk2Switch](https://arxiv.org/html/2612.37610v2#S3.T1) · A · L3

Changing instructions without resetting creates training states that a fresh start cannot supply. The evaluator checks what must be preserved or undone.

- **Can a policy take the next instruction?** In 1,540 switch trials, 81.43% reached the new target but only 73.57% satisfied every constraint. Checking what must be preserved or undone extends the test beyond identifying the new goal. (Compare · Start suppression)
- **Evidence** Across 1,540 LIBERO-Goal-Switch trials SHINE reached the revised target in 81.43% and satisfied the full instruction in 1,133 trials (73.57%). Direct retargeting with the original policy passed 150. On the physical text test the two methods passed 72 and 29 of 120.
- **Compare** LiveRUA (2612.34811)
- **Limits** SHINE also received switch demonstrations. State preservation accounts for 915 trials and ordered composition for 60. The effect of the collector alone is unknown.
- **Source location** §§3–4, Tables 1–5 and published Goal-Switch rows
- **Next check** Match the data budget and compare frozen collectors on unseen switch points, reporting each constraint separately.

### [GroundedRUA](https://arxiv.org/html/2612.41331v1#S3.T3) · A · L3

A controller can miss its target and still achieve the object goal, or reach it without moving the object. Recording both makes unnecessary retries and missed failures measurable.

- **Which interface should an agent use?** Among 2,128 lifts flagged as reached, 231 missed the height threshold. Another 359 lifts succeeded despite incomplete flags. This exposes both directions of error in the feedback agents use. (Compare · RUIBench)
- **Evidence** Our count of released BEHAVIOR-1K episodes gives 212/300 complete tasks. The authors report that 231 of 2,128 single-arm lifts marked reached failed to raise the object 4 cm. Of 591 marked incomplete, 359 did lift it. On 20 paired tasks, GPT-6.2-Sol Max completed 6 with minimal RGB and status, 12 after adding continuity guards and 15 with the full interface.
- **Compare** RUIBench (2611.31115)
- **Limits** The ablation samples tasks for mechanism coverage on one layout and seed. Hardware demonstrations switch to GPT-6.3 Astra. The audit uses privileged trajectories offline.
- **Source location** §§2.2–2.3, 3.1–3.5, 5, Tables 1–3 and Appendix A.2 plus episode table for instances 301, 306 and 308
- **Next check** Vary the lift threshold and required duration. Check whether correcting one arm reverses a subgoal already secured by the other.

### [RUA-R1](https://arxiv.org/html/2612.41437v1#S5.T4) · A · L3

The mixture that reaches training depends on episode duration and which rollout groups supply a learning signal. This makes simulator choice and scheduling part of the training design. The scheduler releases workers early and sets quotas after filtering.

- **How does simulation shape what the model learns?** After filtering, adding just two tasks reduced LIBERO's batch share to 63.8%. PRIME measures diversity. This result shows why scheduling by nominal scene counts can misallocate training. (Compare · PRIME)
- **Evidence** At 65 updates from Qwen3.8-27B, adding two RoboDojo tasks to the same 1,500 LIBERO scenes cut LIBERO’s share of retained batches from 100% to 63.8%. Full LIBERO-PRO success rose from 79.0% to 83.1% while RoboTwin fell from 49.0% to 47.0%.
- **Compare** PEAR (2611.18562)
- **Limits** Task, camera, embodiment and engine change together. Table 4 gives five simulators 78 updates and seven 200, also changing the curriculum. The 3.1× hardware speedup covers one sorting task with three successes per model. Standard LIBERO training and evaluation seed ranges intersect on paper. Actual roster overlap remains unverified.
- **Source location** §§3.4, 4, 5.1, 5.3, 5.6, Tables 3–5, 8–10 and Figure 11 RLinf buffer 979–1049, RPent evaluation manifest 1–35.
- **Next check** Match the task and embodiment across engines. Log launched, rejected, stale and admitted groups by pool. Compare transfer at equal GPU hours as well as equal updates.

### [AirDive](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37) · A · L3

Matched continuations distinguish protection of an already good grasp from rescue of a missed one. Injected faults and natural alarms favor different responses.

- **When should the agent intervene?** On 40 disputed grasp alarms, retry lost 20 successes and rescued none, even with matched delay. This supplies a controlled counterexample to automatic retries on disagreement. (Compare · Smoke Before Fire)
- **Evidence** We recounted 40 LIBERO-PRO lifts where two gripper alarms disagreed. Continuing and visual review each solved 29. Immediate and delay-matched retry policies each solved nine. Retry lost 20 successes and rescued none. Only 24 of the 29 remained valid throughout withdrawal.
- **Compare** Smoke Before Fire (2612.24820)
- **Limits** The 40 cases came from 735 lifts in 751 starts. Only 29 triggered an actual retry. In three separately forced misses a retry recovered one placement within 220 steps and two within 300.
- **Source location** Technical report pp. 31, 37–38, main paper Fig. 4, report archive replay/layouts.csv, replay/trials.csv and retry/trials.csv
- **Next check** Freeze the alarm and compare continuation, verification and retry on untouched layouts. Track surviving placements through withdrawal.

### [DeployBench (Factory)](https://robotdeploybench.org/protocol.html#scoring) · A · L3

Order success, retained output and productivity answer different questions. The monitor probe shows that regaining lost credit does not restart the progress timer.

- **Can the agent deliver on time?** None of 165 trials finished an order, yet nine retained some output. The release tracks lost work and stalled progress at order level. Its paused clock leaves live throughput unresolved. (Compare · RoboClock)
- **Evidence** Of 165 trials across 11 systems, five orders and three seeds, none finished an order. Nine retained some units and 142 stopped without new progress. Best mean completion was 9.26%. The authors report 0.914% of expert throughput.
- **Compare** RUABench (2612.25287)
- **Limits** Inference pauses physics. Failures pay the full deadline. Public development seeds and different adapters limit comparisons. The replay table omits complete expert receipts.
- **Source location** YAM-5 /9 · Setup, Time limits, Scoring, Scope · 165 replay rows · protocol.py 21–124 · audit/deploybench-results.txt
- **Next check** Freeze the rules and interface. Test new arrival sequences under both clocks and track gains, reversals, recoveries and interventions.

### [mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76) · A · L3

The same harness change has a different payoff across models. Matching the starts reveals how many previously successful runs the new system loses.

- **Which decisions belong to the agent?** Changing the harness with the same adapter on 1,600 reserved starts gained 287 successes and lost 147 for GPT-6 Astra. Matching outcomes reveals regressions even when the average improves. These starts were set aside during harness design. (Compare · Embodied First Exam)
- **Evidence** On 1,600 LIBERO starts held out during harness design, GPT-6 Astra solved 1,153 with mini-RUA and 1,013 with Codex. Switching added 287 successes and lost 147. For Opus 5.6 against Claude Code the counts were 60 gained and 52 lost.
- **Compare** Anatomy of Embodied Agent Harnesses (2612.33998)
- **Limits** Each pair shares the adapter and start. The agent must declare completion. Only GPT-6 Astra used an extra finish check in the release comparison. One scored run per side on familiar tasks leaves sampling variation unresolved.
- **Source location** Release comparison lines 8–76, 16,000 LIBERO episode rows, earlier finish-check comparisons rows 2–8
- **Next check** Repeat the changed outcomes with several sampling seeds and a fixed time budget. Vary the finish check separately.

### [OmniDive · Streaming](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement) · A · L3

Two streams at the same rate produce radically different outcomes. A separate held-out test shows that faster responses can leave recovery unchanged.

- **How does computation time change outcomes?** At the same 19.6 Hz, indexing actions by elapsed steps raised success from 15/50 to 49/50. Faster replacement helped on development disturbances yet failed to improve held-out recovery. (Compare · RUABench)
- **Evidence** At 19.6 Hz with eight denoising steps, indexing Cosmos 3-Nano actions by elapsed simulator steps raised LIBERO-10 success from 15/50 to 49/50. After disturbances, faster replacement scored 38/80 versus 27/80 on development tasks and 22/80 versus 23/80 on held-out tasks.
- **Compare** VLALagBench (2611.03103)
- **Limits** Blocking scored 50/50 at 9.2 Hz with paused physics and 30 denoising steps. Three-step replacement also shortened committed packets to two ticks. We checked code and author tables without rerunning the policy.
- **Source location** System 1, LIBERO-10 control table and held-out validation, BENCHMARKS.md §3, streamed_eval.py lines 420–457 and 575–639
- **Next check** Cross replacement depth and committed horizon. Timestamp actual commands and measure recovery on unseen perturbation tasks.

### [S²Ctrl](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/README.md#L32-L61) · A · L3

On a separate 2,000-start subset, adding the gate cut interventions from 21.90% to 7.85%. Rescues fell from 111 to 75 but losses fell from 197 to 19. A judge that counts only rescues would prefer the worse controller.

- **When should the agent intervene?** Across 2,000 paired starts, gating cut rescues from 111 to 75 but losses from 197 to 19. Counting rescues alone would select the worse controller. A hardcoded zero leaves stalls unverified. (Compare · Smoke Before Fire)
- **Evidence** Across 10,000 paired LIBERO and LIBERO-Pro starts, success rose from 67.71% to 70.31%. Moving objects to new positions helped most (+7.80 points). Changing object identity hurt (−1.25 points), with 19 rescues and 53 losses among interventions.
- **Compare** Judgment-in-the-Loop (2611.30188)
- **Limits** The controller accepts cached anchors or a live call. It writes zero to the VLM stall field as a constant. The table and code alone cannot establish measured real-time stalls or identify the clock behind each result.
- **Source location** Paired results and ablation lines 32–61. Live option lines 135–147. Controller lines 158–173, 231–234, 352–411 and 524–545. Paired counting lines 30–55.
- **Next check** Publish every paired outcome, capture and arrival times, and actual steering events. Repeat with live and cached anchors on identical starts.

## This update

Counts include added and revised nodes. A paper and its attached resources share one grade.

### Papers · 28

- Added · B · L3 · [Native-RUA · RoboDojo clocks](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/results.jsonl)
- Added · B · L3 · [VegaRUA](https://github.com/modaxiansheng/VegaRUA/blob/6ac1bc9b7e1a66933e3af7a180b90b1c3e575fe9/README.md#L7-L23)
- Added · B · L3 · [ActBridge · code review](https://github.com/yaowu-ai/actbridge-robodojo-submission/blob/9cc47a6394a4fe8d8d32246639494f6d0c6603d5/README.md#L20-L46)
- Added · B · L3 · [Recovery feedback · 8B](https://github.com/YanK1n9/robot-agent-runtime/blob/6f233c6d3a09837a2550c9203c7a2eb6eab7e375/README.md#L88-L106)
- Added · B · L2 · [HWM-0](https://arxiv.org/abs/2612.24933v1)
- Added · B · L3 · [Pi-RUA](https://github.com/hku-sail/Pi-RUA/blob/3825a2fda5a1926358fad7dcdbb21857f9a01d95/README.md#L64-L75)
- Added · B · L2 · [Hypa](https://hy.tencent.com/research/hypa?langVersion=zh)
- Added · B · L3 · [Prefetch-ReGround](https://arxiv.org/abs/2612.41960v1)
- Added · B · L2 · [DexWAR](https://arxiv.org/abs/2612.41909v1)
- Added · B · L2 · [TRIAD](https://arxiv.org/abs/2612.41839v1)
- Added · B · L3 · [RecoveryLadder](https://github.com/JerryPlain/RecoveryLadder/blob/7e0f39d75549b88b8a761b2e4a605c10f73b6e4f/README.md#L99-L165)
- Added · B · L3 · [Robot leaderboard noise](https://github.com/nagpalkrishna5/robot-leaderboard-noise/blob/890de9ecca7b900408bdb97716e9ea815e6763e7/README.md)
- Added · B · L2 · [Uni-MemRSI](https://arxiv.org/abs/2612.41662v1)
- Added · B · L2 · [ImiAgent](https://arxiv.org/abs/2612.41945v1)
- Added · B · L2 · [LyapEvolve](https://arxiv.org/abs/2612.41600v1)
- Added · B · L3 · [Franka RSI v9.1](https://github.com/rocos-sia/code-policy/blob/d70c640b09974dbfbd29a284cfc8d660168b43e6/docs/RSI_V9_1_REPORT.md#L155-L180)
- Added · B · L2 · [Contract-grounded BTs](https://arxiv.org/abs/2607.12220v2)
- Added · B · L2 · [Synthoid · Verifiable Experience](https://arxiv.org/abs/2612.41881v1)
- Added · B · L2 · [WareVerse](https://arxiv.org/abs/2612.41737v1)
- Added · B · L2 · [JoyBench 1.0](https://arxiv.org/abs/2612.41875v1)
- Added · B · L2 · [3DProgramWorld](https://arxiv.org/abs/2612.41623v1)
- Revised · B · L3 · [Goal4Manip](https://github.com/yaoxinglin6/Goal4Manip/blob/85a90bd298f50fb0bee66cd4a145e30577b261d1/results/r2_5ep/README.md#L24-L32)
- Revised · B · L3 · [OpenETA-RL](https://github.com/OpenMOSS/OpenETA-RL/blob/7d96f70e14e59f7b34f420428b0a0ff8d8c0147c/assets/ETA0-RL.pdf#page=7)
- Revised · B · L3 · [DRUA](https://github.com/SMU-DIGA/drua/blob/5c19895e9921db994a44846b9105d615a395ee7e/data.json)
- Revised · B · L3 · [Smoothness audit](https://arxiv.org/abs/2610.17427v2)
- Revised · B · L2 · [URAI](https://arxiv.org/abs/2609.39018v2)
- Revised · B · L2 · [HINT](https://arxiv.org/abs/2609.02653v5)
- Revised · B · L3 · [RUA-FactoryBench](https://github.com/terrense/aubo-rua-mujoco-bench/blob/bf92ee495e1fc8ef8c648b1c599b1abe1a0e1c67/docs/pilot.md#L7-L40)

### Other resources · 4

- Added · Attached to Native-RUA · [Native-RUA · RoboDojo traces](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/submission.json)
- Revised · Attached to RoboAgentLab · [RoboAgentLab · Platform](https://github.com/RoboAgentLab/RoboAgentLab/blob/4e2a2512bad624a7cec81d8aa80ad648ac7e910c/services/pi_embodied_services/robots/libero/msp_hooks.py#L15-L35)
- Added · Attached to Rehearse-4B · [Rehearse-4B · training records](https://github.com/JayCheng113/Rehearse-4B/blob/eff4afd4db99b7f1550f2d7240a4f85505df7d97/dataset/records/training.csv)
- Revised · Attached to Smoothness audit · [Smoothness audit · seed scores](https://github.com/imjbassi/smoothness-metric-audit/blob/db6aee396f5a9900552aef9d3e29485bdb63ed09/results/train_results_all.csv)
