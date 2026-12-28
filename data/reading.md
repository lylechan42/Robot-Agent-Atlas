# Robot Agent Atlas · Reading list · 2026-12-28

[Research notes](../updates/README.md) · [Decisions](decisions.tsv) · [Review guide](../AGENTS.md)

866 papers and reports · 281 related resources · 0 unrated papers

S 31 · A 214 · B 459 · C 162

21 updates · 0 awaiting review (0 papers)

- S exceeds the suggested reading budget by 11. Check for overlapping work.
- A exceeds the suggested reading budget by 154. Check for overlapping work.
- B exceeds the suggested reading budget by 309. Check for overlapping work.

## Reassessments

0 changed, 29 unchanged, 0 unresolved.

- **ASPIRE** · S → S · ASPIRE stays S for zero-shot reuse across 20 manipulation tasks as the source library grows from zero to 90 tasks. Telos charges discovery against navigation practice and changes the learner. Its negative training contrast cannot overturn that transfer result. (2026-12-28 · Triggered by telos-skill-budget · [§§2.2–2.4, 3.5, 5, Tables 8–9](https://arxiv.org/html/2607.00272v2#A3.T8))
- **GaP** · B → B · GaP remains B. Its grocery-order experiments measure simulated throughput under a success constraint. RoboSimStudio cites it as the policy optimizer and adds a distinct test of whether a scene edit can reproduce a hardware failure. (2026-12-28 · Triggered by 2610.18835 · [§§4.2, 5.6, Fig. 3, Table 3](https://arxiv.org/html/2607.05369v3#S5.T3.4.1.3))
- **PyRUA-Lean** · B → B · PyRUA-Lean retains its paired feedback comparison with complete denominators. The selected successes cannot re-estimate that effect. (2026-12-28 · Triggered by rua-scope-eval · [§§3.4–3.5, Table 2, §6](https://arxiv.org/html/2610.01939v2#S3.SS5.p1.1))
- **OpenRUA** · A → A · OpenRUA retains its comparison of software access and editable scripts. Both mini-RUA arms use the same adapter. (2026-12-28 · Triggered by mini-rua · [§3, Table 1, §5](https://arxiv.org/html/2610.02459v1#S4.SS2.p2.1))
- **YUBI-Real2Sim** · A → A · YUBI-Real2Sim stays A for directly testing how often reconstructions select the hardware winner. These scores show disagreements between checks on one episode. YUBI tests whether the simulated winner matches the hardware winner. The RoboTwin summaries do not test hardware rankings. (2026-12-28 · Triggered by orasim real2sim-benchmark-v1 · [§§III–V, Tables I–II, Fig. 4. Public FR3 Flat release configuration and documented scope.](https://arxiv.org/html/2610.17521v2#S5.T2))
- **SimuGuard** · S → S · SimuGuard stays S. Its collision intervention includes closed-loop retesting across five tasks. Here the held-out judge found no effect on task outcomes, despite a reproducible mechanism in one drawer. (2026-12-28 · Triggered by solvesim2real · [v2 §§3.2–3.6, 4.2–4.6, Tables 5, 11, 15, 24–25, 35. narrow_episodes.csv body@1.0, narrow.csv rows 14 and 91, narrow_replay.py lines 151–255](https://arxiv.org/html/2610.41857v2#S4.SS3))
- **Embodied First Exam** · S → S · Embodied First Exam stays S. Its 391 paired tasks show how state access and reset rights change agent performance. Chamber times one EFE task without any physics steps. Its separate build trials test artifact acceptance. (2026-12-28 · Triggered by chamber · [§§2.1, 3.2, Fig. 11(a), Appendix G, Table 5](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1))
- **RoboLiveMem** · A → A · RoboLiveMem retains controlled hidden events and decoys. Scene randomization alone cannot isolate the decision to look again. (2026-12-28 · Triggered by orasim · [§§3.4, 5.1–5.4, 6, Tables 3, 5 and 11](https://arxiv.org/html/2611.30047v1#S5.T5))
- **Judgment-in-the-Loop** · A → A · Judgment-in-the-Loop stays A for testing what takeover data teach a policy and which old skills regress. S²Ctrl tests the decision to intervene while keeping the base policy frozen. (2026-12-28 · Triggered by s2ctrl · [§§3.4–3.6, 4.1, 4.4, Table 6](https://arxiv.org/html/2611.30188v2#S4.SS4.SSS0.Px1.p1.1))
- **Lab2Sim** · A → A · Lab2Sim stays A. Its task ablation reveals leaks after removing simulation adaptation. LabReplica supplies an inventory and check records without that downstream test. (2026-12-28 · Triggered by labreplica · [§§3.2, 4.1–4.2, Tables 1–5 and Appendix C](https://arxiv.org/html/2611.33705v1#S4.T4))
- **X-Harness** · S → S · X-Harness stays S because it compares offline code, failure-triggered assistance and online model calls. DRUA follows revision across generations with the model absent at test time. (2026-12-28 · Triggered by drua · [§3.2, §5.3, Fig. 8](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1))
- **Grounded RSI** · A → A · Grounded RSI stays A for testing changes to the proposal procedure and reporting the violation of a preset safety condition. Franka RSI keeps that procedure fixed and isolates the cost of physical probes under a shared test. (2026-12-28 · Triggered by franka-rsi-v72 · [§§8.1–8.4, 9.1, Tables 5–6](https://arxiv.org/html/2611.39595v2#S8.T5.2.8))
- **Fast-RUA** · B → B · Fast-RUA stays B. The 531 selected CLI v2.4 successes come from Astra. The Fast-RUA training index is a separate set of pointers. The export neither tests the Fast-RUA policy nor resolves its embodiment overlap. (2026-12-28 · Triggered by rua-scope-eval · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **PyRUA-Coder 1.0** · A → A · PyRUA-Coder isolates training annotations under matched code. The submissions use different prompts and observations. (2026-12-28 · Triggered by native-rua-libero-splits · [§4.2, Fig. 6, Table 4, §4.3](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1))
- **PRIORA** · C → C · PRIORA stays C. The 500 RoboColiseum II records test direct GPT control without WALL. They add evidence about scoring and retries but do not retest the learned action prior in RoboDojo. (2026-12-28 · Triggered by priora-coliseum · [§§3.4, 4.2, 5](https://arxiv.org/html/2612.22936v1#S4.SS2.p2.1))
- **RUABench** · S → S · RUABench stays S for broader paired clock tests across models. The conveyor study explains how an effective recovery can be rejected at a single start. (2026-12-28 · Triggered by rua-factorybench · [v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13](https://arxiv.org/html/2612.25287v2#S5.T2))
- **TwinTrial** · S → S · TwinTrial remains S for measuring hardware repeatability alongside closed-loop verdict agreement. Chem6 concerns comparability of recorded trajectories and has no such hardware result. (2026-12-28 · Triggered by chem6-both20 · [§§3.3, 4.1–4.4, Table 3, Apps S4–S6](https://arxiv.org/html/2612.26425v1#S4.T3))
- **Native-RUA** · B → B · The ranking keeps geometry active. The original Native-RUA study remains the reference for persistent anchors. Native-RUA gains an auditable LIBERO split. The table does not isolate how much its persistent geometry contributes. (2026-12-28 · Triggered by native-rua-libero-rollouts native-rua-libero-splits · [§3.1, Table 3, §6, App. C.1](https://arxiv.org/html/2612.28879v1#S4.SS2.SSS2.Px1.p1.1))
- **Anatomy of Embodied Agent Harnesses** · B → B · Anatomy still maps the interfaces and stopping rules across benchmarks. This test isolates a harness comparison within one adapter. (2026-12-28 · Triggered by mini-rua · [§3, Table 1, §§6.1–6.3, Table 3, §7.2 (pp. 32–39, 42). Companion evaluation.md, lines 78–289](https://arxiv.org/pdf/2612.33998v1#page=42))
- **LiveRUA** · A → A · LiveRUA retains A for comparing interventions during execution. OraSim adds a bimanual policy evaluation and a way to audit which starts count, with no direct comparison of agent interventions. (2026-12-28 · Triggered by orasim · [§§3–5, Tables 3–5, App. A Tables 10–12](https://arxiv.org/html/2612.34811v1#A1.T10))
- **RoboNemesis** · S → S · RoboNemesis stays S. It found failures for 366 of 490 previously perfect programs through targeted search with solvability checks. The small robocoder calibration tests a simpler fixed holdout with different feedback conditions. (2026-12-28 · Triggered by robocoder · [§§III–VI, Table I, Figs. 3–4](https://arxiv.org/html/2612.35259v1#S5.T1))
- **Litchi** · S → S · Litchi retains its hardware checks for selected tasks. The drawer study measures sensitivity to a simulator parameter. (2026-12-28 · Triggered by solvesim2real · [§§3.1, 5–6, 8, Fig. 10, pp. 11–12](https://arxiv.org/pdf/2612.38163v1#page=11))
- **SplatWorlds** · B → B · SplatWorlds remains B. Its mixed-data comparison measures transfer across three real environments. WorldComposer isolates room and object variation under the same trajectory count. (2026-12-28 · Triggered by 2604.15805 · [§§4.2–4.6, Tables 2–6](https://arxiv.org/html/2612.40948v1#S4.T6))
- **RUA-Forget** · A → A · RUA-Forget stays A because it changes conversation history at matched physical states. SGR-WAM changes policy updates after missed grasps, with little evidence beyond a local contact event. (2026-12-28 · Triggered by sgr-wam · [§§2.1–2.4, 4, 6, Tables 1, 10, 22, 37, 43 and Appendix F](https://arxiv.org/html/2612.41181v1#S2.T1))
- **Goal4Manip** · A → A · Goal4Manip retains the comparison of subtask and final visual goals. The bimanual results do not vary that choice. (2026-12-28 · Triggered by orasim · [R2 result snapshot at 05:14 UTC, lines 3–22 and 47–61. Goal selection lines 177–238. Epoch-five episode and checkpoint tables.](https://github.com/yaoxinglin6/Goal4Manip/blob/e2438c1f121ccac4de1d6a6b842dd13ebe766321/results/r2_5ep/README.md#L3-L22))
- **OraSim** · B → B · mini-RUA compares harnesses with one model at a time. OraSim retains the paired test of object relocation during execution. The hardware reasoning toggle in DM1-Flash does not resolve the choice of aggregation on RoboTwin. Retain B/L3. The released seed lists and evaluator expose how selection and averaging affect the reported result. Per-task counts remain unavailable, and the new checkpoint does not test agent supervision. (2026-12-28 · Triggered by dm1-flash mini-rua orasim · [RoboTwin README lines 7–61, 75–78 and 102–124, summary.py lines 8–21, worker.py lines 60–102, seed manifests. Prior LIBERO-MAX lines 47–59 and RoboCasa lines 1–31.](https://github.com/yunbeiz/OraSim/blob/025add4400ecd62e43cdffa57d729c11cbff2846/benchmarks/robotwin/README.md#L7-L61))
- **RUA Leaderboard · LIBERO** · B → B · The earlier five-submission comparison still measures reversals by suite. The new submission makes an explicit cross-model split check possible. (2026-12-28 · Triggered by native-rua-libero-splits · [README lines 27–77, data/libero/agents.json lines 136–202, LIBERO results by sample, submission.json and results.jsonl](https://github.com/Littleor/RUA-Leaderboards/blob/57242689c4e368fc5459e94ab8702502eec6e06a/README.md#L40-L77))
- **RUA Leaderboard · RoboDojo** · A → A · RUA Leaderboard · RoboDojo stays A because matching layout identifiers reveals which attempts and prior training exposures can be compared. DM1-Flash provides category means there and a separate mode comparison on real robots. (2026-12-28 · Triggered by dm1-flash · [Both protocol notes, README 94–102, two 2,100-row CSVs, PyRUA submission and results.jsonl](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/data/robodojo/agents.json))
- **RUA-RSI** · S → S · RUA-RSI keeps its comparison of rehearsal and online execution under a common time limit. DRUA examines transfer after successive edits. (2026-12-28 · Triggered by drua · [27 December PDF pp. 5–7, Tables 1, 4, 6 and A1–A4, A6. Updated related work pp. 1 and 10. Prior continual.py 120–139.](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/5db2c9110bfa2d45ad565d6824f2f15307d2d221/assets/RUA-RSI.pdf#page=5))

### Review scope

[Selection rationales in Chinese](../updates/2026-12-28/impact.tsv) · Additional leads are candidates for comparison.

- **mini-RUA** (mini-rua) · Reviewed 2610.02459, 2612.33998, orasim
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Native-RUA · LIBERO splits** (native-rua-libero-splits) · Reviewed 2612.17172, 2612.28879, rua-leaderboard-libero
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **RUA-FactoryBench** (rua-factorybench) · Reviewed 2612.25287
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **S²Ctrl** (s2ctrl) · Reviewed 2611.30188
  - Additional leads · RUABench (2612.25287, S), TSAF (2612.32909, S), ReSteer (2603.17300, A), LIBERO-Dynamic (2610.24579, A), SR-VLA (2611.22356, A), DeRail (2611.28803, A), LAGEN (2612.08038, A), Asynchronous execution energy (2612.12567, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), Demo2Eval (2612.33436, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), SwiftRTC (2612.39884, A), EmbodiedPerf (2612.40954, A), FlowRUA (flowrua, A), OmniDive · Streaming (omnidive-streaming, A), Qwen4 timing study (qwen4-decision-timing, A), StreamingRUA (zenodo-25306657, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), Reasoning on Call (2611.26341, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), AgentDexter (agentdexter-report, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **SGR-WAM** (sgr-wam) · Reviewed 2612.41181
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **DRUA** (drua) · Reviewed 2611.34778, rua-rsi
  - Additional leads · SimEX (2609.38982, S), PyRUA-Dex (2611.33144, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), RDUA (2612.30328, S), Litchi (2612.38163, S), ENPIRE (2606.19980, A), FIND (2609.32069, A), Skill2Real (2610.02788, A), WAMJET (2610.03797, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), WorldRUA (2612.38306, A), OCE (2612.40243, A), STARS* (2612.40330, A), NetScribe (2612.40615, A), ProDigi (2612.41434, A), EmbodiInfer · Kernel tuning (embodiinfer-tuning, A), LoopRUA · PhyRC (looprua-phyrc, A), TensorOrbit (tensororbit, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), Multivac-RSI (2612.39353, B), COLD (2612.41132, B), Primitive simulation models (applied-primitive-simulation, B), Leap OS Preview (leap-os, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **Franka RSI v7.2** (franka-rsi-v72) · Reviewed 2611.39595
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **DM1-Flash** (dm1-flash) · Reviewed orasim, rua-leaderboard-robodojo
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Telos** (telos-skill-budget) · Reviewed 2607.00272
  - Additional leads · RATs (2606.19419, A), RoboRSI (2610.12424, A), AdaRSI (2610.20474, A), RoboEvo² (2611.34675, A), Grounded RSI (2611.39595, A), GigaEvo (2612.02290, A), Kinex (2612.12448, A), Robota-RSI (2612.13193, A), OpenSauce (2612.17072, A), SCALPEL (2612.23648, A), UW-Evolve (2612.23990, A), SkillGEM (2612.25417, A), SHAPER (2608.11350, B), RegenHarness (2609.27612, B), RACaP (2609.29394, B), Robo-COP (2610.09228, B), EmbodiedRSI (2610.10498, B), RAX (2610.22496, B), RoboArchitect (2610.42141, B), ReSkill (2611.10510, B), RoboACE (2611.13034, B), ReWeave (2611.31053, B), SCAR (2612.01225, B), KARD (2612.01893, B), Genie (2612.06958, B), SteeringRSI (2612.08756, B), RoboEden (2612.08837, B), NeuRobot (2612.10197, B), R²SI (2612.11024, B), LoopROS (2612.16642, B), CoGrow (2612.18192, B), Code of Conduct (2612.38342, B), Role-VOI (2612.38641, B), RoboWeave (2612.38929, B), SPM-Nav (2612.39390, B), The Harness (2612.39739, B), LIBERO-Safety RSI (libero-safety-rsi-regression, B), EmbodiSkill (2605.10332, C), RoboFoundry (2609.32862, C), RoboSkill (2609.37810, C), CoEvolve (2610.23288, C), Self-evolving VLM harness (2610.29560, C), BioAgent (2610.41383, C), ESI (2611.18176, C), Embodied-Harness (2611.27689, C), RALLY (2611.37676, C), Thinker-RSI (2612.18668, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **robocoder** (robocoder) · Reviewed 2612.35259
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Chamber** (chamber) · Reviewed 2611.12177
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **WorldComposer** (2604.15805) · Reviewed 2612.40948
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), Emelia (2612.16207, S), Demo-SCORE (2503.03707, A), STAIR (2606.15587, A), ECT (2609.39971, A), EmbodiedSmith (2610.07969, A), AutoRSR (2610.20336, A), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), Agentic-Teacher (2611.17394, A), Hidden Variables in Robot Data (2611.22388, A), AgenticTask (2611.26046, A), ORCAs (2612.00846, A), CAST (2612.01738, A), SimSure (2612.04156, A), Replay Consistency (2612.08489, A), Code as DAgger (2612.10332, A), The Illusion of Success (2612.10781, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), INVAR (2612.23888, A), Ego2Robot (2612.28251, A), FOCUS (2612.29411, A), Phase-Frame-Object (2612.29549, A), CORES (2612.31577, A), Targeted Trajectory Repair (2612.32777, A), Hidden force regimes (2612.32913, A), Demonstration repair (2612.36489, A), BudgetMix (2612.39999, A), DexTutor (dextutor-study, A), Goal4Manip (goal4manip-r2, A), Rehearse-4B (rehearse-4b, A), DemInf (2502.08623, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), NEEDLEWORK (2610.02339, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), DemoShift-Bench (2612.08887, B), ADAPT (2612.13296, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), InterHarness (2612.29980, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Project MoMaInf (2612.35350, B), ReCycle (2612.38769, B), Push2D quality study (push2d-quality, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **LabReplica** (labreplica) · Reviewed 2611.33705
  - Additional leads · RoboSimReady (2612.00957, S), Soft-body Real2Sim-Eval (2511.04665, A), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), YUBI-Real2Sim (2610.17521, A), RoboUniverse-10K (2611.31002, A), Real2Worlds2Real (2611.31098, A), RoboCodeVerse (2612.10470, A), SimNet++ (2612.13621, A), DemoEvo (2612.19550, A), CAESR-Bench (2612.19738, A), Narcissus (2612.26114, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), Raiden (2612.36361, A), Virtual Hand (2612.40013, A), LitchiCore (2612.40699, A), MoRA-World (2612.40964, A), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), Artisan (2610.13947, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), From Parts to Sim (2612.39800, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **Real2Sim Benchmark v1** (real2sim-benchmark-v1) · Reviewed 2610.17521
  - Additional leads · RoboSimReady (2612.00957, S), Soft-body Real2Sim-Eval (2511.04665, A), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), RoboUniverse-10K (2611.31002, A), Real2Worlds2Real (2611.31098, A), RoboCodeVerse (2612.10470, A), SimNet++ (2612.13621, A), DemoEvo (2612.19550, A), CAESR-Bench (2612.19738, A), Narcissus (2612.26114, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), Raiden (2612.36361, A), Virtual Hand (2612.40013, A), LitchiCore (2612.40699, A), MoRA-World (2612.40964, A), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), Artisan (2610.13947, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), From Parts to Sim (2612.39800, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **Chem6 both20** (chem6-both20) · Reviewed 2612.26425
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **SolveSim2Real** (solvesim2real) · Reviewed 2610.41857, 2612.38163
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **RoboSimStudio** (2610.18835) · Reviewed 2607.05369
  - Additional leads · ASPIRE (2607.00272, S), RoboSimReady (2612.00957, S), Soft-body Real2Sim-Eval (2511.04665, A), ENPIRE (2606.19980, A), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), YUBI-Real2Sim (2610.17521, A), RoboUniverse-10K (2611.31002, A), Real2Worlds2Real (2611.31098, A), RoboCodeVerse (2612.10470, A), SimNet++ (2612.13621, A), DemoEvo (2612.19550, A), CAESR-Bench (2612.19738, A), Narcissus (2612.26114, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), Raiden (2612.36361, A), Virtual Hand (2612.40013, A), LitchiCore (2612.40699, A), MoRA-World (2612.40964, A), CLASH (2602.18707, B), CaP-X (2603.22435, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), DexAgent (2609.35318, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), Artisan (2610.13947, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), From Parts to Sim (2612.39800, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **OraSim** (orasim) · Reviewed 2610.17521, 2611.30047, 2612.34811, goal4manip-r2, orasim
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Native-RUA · LIBERO rollouts** (native-rua-libero-rollouts) · Reviewed 2612.28879
- **PRIORA · RoboColiseum II** (priora-coliseum) · Reviewed 2612.22936
- **RUA-Scope · RoboDojo** (rua-scope-eval) · Reviewed 2610.01939, 2612.06021

## Proposals

None.

## Selected papers · S and A

### [ASPIRE](https://arxiv.org/html/2607.00272v2#A3.T8) · S · L2

Debugging in simulation produces a reusable skill library whose value can be tested on subsequent tasks.

- **Evidence** With Opus 4.6 fixed, growing a library of validated repairs from 0 to 25, 50 and 90 source tasks raised zero-shot mean success from 4.7% to 13.7%, 21.5% and 30.5% over 20 LIBERO-Pro Long tasks with 50 seeds each.
- **Compare** RAX (2610.22496)
- **Limits** One program per task ran without further debugging, but transfer depended on predefined robot APIs and physical cube trials still required human resets.
- **Source location** §§2.2–2.4, 3.5, 5, Tables 8–9
- **Next check** Compare an empty library, saved skills and raw history at a fixed debugging budget.

### [123 Rounds](https://arxiv.org/pdf/2609.31760v1#page=18) · S · L2

Local fixes pass while the full task fails. Later skills seldom see reachable starting states.

- **Evidence** Agents edited skills at the first failure and tested repairs by replay, yet 57 accepted changes in 123 rounds left RoboCasa fridge placement at 0/486, with just 2.7% of 224 fridge rollouts passing four steps in the three-task phase.
- **Compare** Robota-RSI (2612.13193)
- **Limits** This single extended run exposed scarce downstream practice, leaving the end-to-end value of independently sampled downstream starts untested.
- **Source location** §§2–3, 6–7, Figs. 1, 5, Table 5
- **Next check** Sample downstream starts independently and retest complete tasks.

### [RLE-Bench](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1) · S · L2

A development budget and hidden perturbations expose how much progress survives independent evaluation.

- **Evidence** Separating four-hour development sessions from hidden verification showed improvement over the first self-test in 29/36 sessions, yet official robustness scores lagged development by 19 points on LIBERO and 41 on RoboTwin.
- **Compare** RSIJudge (2611.08318)
- **Limits** Rehearsable open-design tasks stayed within five points, and simulation ranking has yet to establish physical reliability.
- **Source location** §§3.3, 4.3, 5, Fig. 5
- **Next check** Compare final submissions with development peaks under matched budgets.

### [SimEX](https://arxiv.org/html/2609.38982v1#S3.SS3.p2.1) · S · L2

An approximate simulator can screen procedures before hardware trials. Measure the trials saved.

- **Evidence** The agent explored an approximate scene and screened repairs from reconstructed failures, achieving 10/10 plate, 8/10 towel and 8/10 barcode trials on YAM after five adaptation attempts per task versus 3/30 overall for reimplemented ENPIRE.
- **Compare** ENPIRE (2606.19980)
- **Limits** Human operators reset one selected task per family, and matching hardware attempts leaves simulation and model costs to be compared.
- **Source location** §§2.2–2.4, 3.1–3.3, Table 1
- **Next check** Compare final performance against physical-only development at equal time and trial budgets.

### [RSIJudge](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1) · S · L2

Changing to another instruction-faithful verifier can erase gains. Exposing criteria changes the optimization target.

- **Evidence** With actor, rounds and layouts fixed across 16 RoboDojo tasks and 20 layouts each, criteria-exposed versus binary-feedback libraries scored 51.6% versus 27.8% success under original rules and 45.0% versus 47.2% when the same episodes were rejudged against instructions.
- **Compare** RLE-Bench (2609.34210)
- **Limits** Authors rewrote criteria on one benchmark, motivating independent validation of gains from exposing the verifier.
- **Source location** §§3.1–3.4, 4.2, 5, Table 1, Fig. 5
- **Next check** Rescore identical trajectories against hidden rules and independent human judgments.

### [Embodied First Exam](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1) · S · L2

Retry access and privileged state change what a benchmark measures.

- **Evidence** On 391 paired simulated tasks Astra scored 28% at baseline, 45% with exact state queries, 53% with unlimited resets and snapshots, and 68% with both.
- **Compare** RLE-Bench (2609.34210)
- **Limits** Retry access helped more than state disclosure, but resets and snapshots were bundled and warrant equal-budget separation plus deployment tests without rollback.
- **Source location** §§2.1, 3.2, Fig. 11(a), Appendix G, Table 5
- **Next check** Vary resets, snapshots and extra attempts independently.

### [PEAR](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1) · S · L2

Simulation rewards train the reasoning model that directly selects end-effector targets.

- **Evidence** With scene and start held fixed, changing the task moved PEAR from 74.4% to 57.4% versus 96.9% to 0.75% for the comparator.
- **Compare** PyRUA-Coder 1.0 (2612.17172)
- **Limits** The policies differ in training targets and data. Training in two simulators cannot isolate RL alone.
- **Source location** §§3–5, Fig. 4b
- **Next check** Compare pose and code actions on one backend for throughput and held-out success.

### [PyRUA-Dex](https://arxiv.org/html/2611.33144v2#S4.T2) · S · L2

Removing checkpoint access changes what a coding agent can learn within a development run. The endpoint is the frozen program’s ability to finish a whole task. This makes state restoration a research variable for sandbox design.

- **Evidence** On five Bench2Dex tasks the programs produced by exploration averaged 54.2% success. Removing intermediate resets gave 14.4%, removing shared memory 27.9%, and using one agent instead of eight 9.7%. Each program ran on 200 test episodes per task.
- **Compare** Cléo (2612.07934)
- **Limits** One exploration round per variant, with stage counters and no time or token cap. The separate physical result of 86/110 used tactile sensing and refined programs after simulator corrections. It cannot isolate a reset effect.
- **Source location** Table 2, §§3.3, 4.1, 4.3 and 5, Tables 4–5, Appendix A
- **Next check** Match time, tokens and environment steps over independent builds. Recheck earlier skills after each change to the simulator.

### [X-Harness](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1) · S · L2

Program structure and intervention timing can change results for the same model. Evaluate models and harnesses separately.

- **Evidence** Across 4,025 settings the study logged 489,380 rollouts. Calling a VLM at every subgoal aided hard tasks at about ten queries per episode.
- **Compare** Astra baseline (2612.17522)
- **Limits** On 50 tasks the local 35B rescue system trailed offline code overall. The tradeoff depends on the model.
- **Source location** §3.2, §5.3, Fig. 8
- **Next check** Cross models with harnesses while holding sensors, timing and budgets fixed.

### [PCW](https://arxiv.org/pdf/2611.36808v1#page=8) · S · L2

Injected faults validate agent-written checks that detect broken subgoals after confirmation and trigger re-execution of affected steps.

- **Evidence** After a confirmed subgoal is disrupted on six LIBERO-Pro tasks, success is 11% for the baseline, 14% for PCW with runtime predictions disabled and 29% with them enabled. For disruptions during execution, baseline and PCW score 69% and 80%.
- **Compare** 123 Rounds (2609.31760)
- **Limits** At 0.055 m drawer opening, rollback meant reopening the drawer and regrasping the bowl, and most post-confirmation disruptions still defeated recovery.
- **Source location** §§3.4, 4.3, Figs. 3–5, Table S4
- **Next check** Separate misses, false alarms and eventual recovery.

### [Harness²](https://arxiv.org/pdf/2611.41846v2#page=9) · S · L2

An agent chooses skills to train and distill. Replacing one stage at a time localizes failed handoffs.

- **Evidence** Across five insertion stages, teachers achieved 28/28. Substituting the student for the first three gave 20/28, but for the last two gave 0/28.
- **Compare** Cléo (2612.07934)
- **Limits** This used an early student and 14 handover layouts twice each. A task simulator and object models were supplied.
- **Source location** §§3.3–3.4, p.9 Table 4
- **Next check** Swap teachers stage by stage on new objects and track human preparation.

### [USDCraft v2](https://arxiv.org/html/2612.03411v1#S4.T5.fig1) · S · L2

An agent changes a simulator’s asset compiler and its checks after failed interactions. Independent scoring becomes essential when validation can change too.

- **Evidence** In one four-round loop on 24 development objects, the agent kept 20 of 24 edits. On 60 held-out objects generated twice per version, action response rose from 64.4% to 76.4% using the final validator for both. Final assets scored 73.8% with the earlier validator.
- **Compare** RoboSimReady (2612.00957)
- **Limits** One evolution run. The separate 90% deformable result used a longer-developed harness. Public code covers physics checks, with interactive improvement still listed as planned.
- **Source location** §§3.2, 4.1–4.7, Tables 3, 5 and 18–19, App. D
- **Next check** Cross both generators with both validators and compare human judgments of the same recorded interactions.

### [Agentic Data Curation](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1) · S · L2

Student failures can drive generator edits. Judge data quality through their learning effect.

- **Evidence** Aligning student failures to teacher program nodes guided code, data and training revisions, lifting mean student success from 31.3% to 98.0% over 11 single tasks with 200 held-out scenes each versus 99.1% for the privileged teacher tested on 500 scenes per task.
- **Compare** ORCAs (2612.00846)
- **Limits** Repeated access to held-out success rates and changes to training length and action chunks call for a blind test isolating data revisions.
- **Source location** §§3.2–3.4, 4.2, Tables 2–4, Fig. 4
- **Next check** Seal final tests and compare fixed generators with student-guided revisions.

### [Cléo](https://arxiv.org/html/2612.07934v1#S4.F7.sf2) · S · L2

The agent builds the task and trains a policy that runs without it. The development process itself becomes an evaluation target.

- **Evidence** Privileged teaching, corrective takeovers and simulator revisions from hardware feedback yielded 84.3% pickup success for the fourth Qwen action model versus 65.7% for direct Astra control over 70 simulated trials per version.
- **Compare** SimEX (2609.38982)
- **Limits** Physical tests used 60 trials per version with different objects, rope and paper remained hard to model, and shoelace tying required examples or human help.
- **Source location** §§3.1–3.4, 4.1, 5, Figs. 6–7, 12–13
- **Next check** Measure human asset preparation and corrections on unfamiliar tasks.

### [StED](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1) · S · L2

Failures and values from shared-state branches can teach the policy alongside successful paths.

- **Evidence** Restored-state branching and value distillation reached 74.14% direct execution in round two across 11 RoboTwin tasks with 30 held-out scenes each, versus 63.33% for interaction-matched independent sampling and 71.82% for tree successes alone.
- **Compare** Code as DAgger (2612.10332)
- **Limits** The six-task physical improvement from 69/180 to 104/180 compares the full system to base, leaving branch costs and isolated hardware benefits open.
- **Source location** §§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6
- **Next check** Match total cost and separate branching, success filtering and value labels.

### [Emelia](https://arxiv.org/html/2612.16207v1#S4.SS2.p1.1) · S · L2

Similar training-engine scores mask a large transfer gap, making process checks central to autonomous skill expansion.

- **Evidence** Process filtering during exploration, PPO tracking and DAgger raised five-task random-goal success from 76.7% to 77.9% in Isaac Gym but from 40.7% to 74.1% in zero-shot MuJoCo.
- **Compare** Agentic Data Curation (2612.06252)
- **Limits** Each round used 40–120 human calibration labels, and the 33.4-point gap is across simulators while hardware used a separate deployer and motion capture.
- **Source location** §§III-A, IV-A–D, Tables I–II, Fig. 5
- **Next check** Compare both filters using the same deployed controller.

### [RUABench](https://arxiv.org/html/2612.25287v2#S5.T2) · S · L2

v2 adds GPT-6.3 Astra. Its mean subtask lead over 6.2 shrank from 23.14 points with paused physics to 0.61 in real time.

- **Evidence** With RPent across 73 configurations and 15 fixed layouts each, moving from paused inference to real time cut GPT-6.3 Astra’s mean score from 46.59 to 8.64 and full success from 28.86% to 1.64%.
- **Compare** RoboShadow (2612.09980)
- **Limits** GPT-6.2 Astra scored 8.03 with 1.46% success in real time. Opus used only one layout per configuration, limiting fine-grained ranking claims.
- **Source location** v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13
- **Next check** Match layouts and inference budgets and measure observation lag, action onset and simulator stalls separately.

### [TwinTrial](https://arxiv.org/html/2612.26425v1#S4.T3) · S · L2

All five world models fall below hardware repeatability on individual trials. Measure both before diagnosing specific failures.

- **Evidence** On 419 Franka trials across seven tasks and three checkpoints, five learned evaluators in closed loop matched individual hardware verdicts 47.5–52.3% of the time. Repeated real trials on fixed layouts agreed 71.4% of the time.
- **Compare** Narcissus (2612.26114)
- **Limits** Hardware itself varies. The models and final video judge were tested together. None of the five was TensorOrbit.
- **Source location** §§3.3, 4.1–4.4, Table 3, Apps S4–S6
- **Next check** Measure whether each environment accepts the same program changes as repeated hardware trials.

### [EdgeRunner](https://arxiv.org/html/2612.29497v1#S4.T2) · S · L2

Execution evidence from both ends of the task guides where to invest RL. The agent writes the start sampler and goal test for the missing link.

- **Evidence** Under a 48-hour cap, three seeds and 100 unseen configurations, Opus 5.5 with direct access to programs and RL scored 0% and 42.3% on two tasks. Exploring before allocating RL yielded 83.7% and 98.3%.
- **Compare** Harness² (2611.41846)
- **Limits** Only two tasks. BoxBlock took longer than manual decomposition. Ten G1 trials used motion capture and half credit for partial completion. The 0.90 and 0.80 figures are mean scores.
- **Source location** §§IV-B–D, V-A–C, VI, Tables I–IV
- **Next check** Match total compute and test starts across direct, human and exploration-guided allocation. Measure training work and end-to-end success.

### [RDUA](https://arxiv.org/html/2612.30328v1#S4.T2) · S · L2

Joint search over arm designs and control programs can extend reach, making motion planning part of design evaluation.

- **Evidence** Each suite allows one hour, 100 simulation trials and up to eight embodiments. Mean success was 60.38% for joint design, 24.81% for Franka with mount selection and 36.18% with a base extension.
- **Compare** Cléo (2612.07934)
- **Limits** Deterministic workspaces use oracle reconstruction. Hard suites reached 17.33%. Removing the motion planner dropped overall success to 13.61%. Assembly alone offers no deployment success rate.
- **Source location** §§3.2–3.3, 4.1–4.3, 5, Tables 2–5
- **Next check** Inject matched geometric and joint errors. Report actual trial count and wall time.

### [TSAF](https://arxiv.org/html/2612.32909v2#S5.T1) · S · L2

Paused physics can make a poor online controller a useful teacher for dynamic manipulation. Test its student in real time.

- **Evidence** MuJoCo advanced only during action execution. GPT-6.2 Astra took a median 5.6 s per decision. Each set of 20 successful demonstrations grew to 1,000. Across 20 PiPER trials per task, direct control solved none. Students solved 15 rolling-ball, 13 moving-basket and 9 bouncing-ball trials.
- **Compare** RUABench (2612.25287)
- **Limits** Without real background patching the bouncing-ball student scored 0/20. The 20 selected successes do not measure acquisition cost.
- **Source location** §§III-B–E, IV-B–C, V-A–B, Table I
- **Next check** Compare paused and live teachers at equal cost, then test students with matched augmentation and rendering.

### [PRIME](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1) · S · L2

A coding agent builds task generators and success checks. At fixed update counts, broader environment coverage improves transfer of a multi-turn coding policy.

- **Evidence** The 27B model trained on 32, 128 or 512 procedural MuJoCo environments for 100 updates of 256 episodes each. Zero-shot success reached 30.7%, 41.5% and 56.5% on LIBERO and 16.7%, 30.2% and 33.3% on RoboCasa.
- **Compare** PEAR (2611.18562)
- **Limits** Filtering uniformly successful or failed groups leaves total sampling costs unmatched. Both benchmarks allowed more control steps. Humans reviewed environments. Autonomous improvement of the training method remains untested.
- **Source location** §§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7
- **Next check** Match total sampling steps and compute when comparing more environments with more trials in the same ones.

### [Litchi](https://arxiv.org/pdf/2612.38163v1#page=11) · S · L2

Tests whether a coding agent can extend a simulator and reuse the new physics on later tasks.

- **Evidence** In three successive groups of 25 tasks, 17, 8 and 6 needed new solvers. Access to earlier work saved 5.2% in a separate seven-task test. Three frozen policies passed 30/30 lemon, 19/20 cucumber and 8/10 box trials on hardware.
- **Compare** HiPhys-RSI (2612.35965)
- **Limits** People review solver behavior. Task order was not randomized. Only three tasks had the reported hardware tests.
- **Source location** §§3.1, 5–6, 8, Fig. 10, pp. 11–12
- **Next check** Compare old and extended libraries on unseen contacts and rerun earlier tasks.

### [SimuGuard](https://arxiv.org/html/2610.41857v2#S4.SS3) · S · L3

A simulator can give false wins as well as false losses. Local intervention, unaffected controls and fresh closed-loop trials isolate these effects well enough to change how robot evaluations should be audited.

- **Evidence** We recounted 59 flagged LingBot-VA replays on five RoboTwin tasks. Limiting separation speed to 1 m/s on the ejected body from 100 ms before to 200 ms after onset rescued 21 failures and lost ten successes, moving 216 to 227 of 260. All 97 unflagged controls kept their verdict. A separate collision threshold repair lifted fresh closed-loop success from 89 to 98 of 100.
- **Compare** Embodied Bench MuJoCo (embodied-bench-contact-audit)
- **Limits** A replay holds actions fixed after the physical state diverges. Weighted precision on 100 reviewed RoboDojo flags was 29.9%. The authors traced the collision threshold on RoboTwin alone.
- **Source location** v2 §§3.2–3.6, 4.2–4.6, Tables 5, 11, 15, 24–25, 35. narrow_episodes.csv body@1.0, narrow.csv rows 14 and 91, narrow_replay.py lines 151–255
- **Next check** Replay from reset and verify the trajectory up to intervention. Test unflagged controls, then run the policy afresh and count both gains and losses.

### [RoboSimReady](https://arxiv.org/html/2612.00957v1#S6.SS1.p3.1) · S · L3

Loading, physics and robot interaction checks make the usability of generated scenes independently measurable.

- **Evidence** The evaluator was checked against intact and defective assets, then staged tests in loaded public rooms across MuJoCo and Isaac Sim found 67–71% target reachability but only 89 successful openings in 3,213 attempts.
- **Compare** Narcissus (2612.26114)
- **Limits** Scripted planners and assisted mounts condition the results, leaving their predictive value for training and hardware transfer untested.
- **Source location** §§3.1–3.3, 4.2–4.3, 6.1, 7, Fig. 5 · b435282 / workcell.py
- **Next check** Repeat both probe rules on identical assets and verify task-level interaction.

### [Smoke Before Fire](https://arxiv.org/html/2612.24820v3#S4.T3) · S · L3

The study includes episodes without alarms and traces whether the original policy finishes the recovery after handback.

- **Evidence** Under a shared 520-step limit on 20 starts for each of ten LIBERO-10 tasks, DeepSeek intervened in 37 episodes, rescuing 12 and losing two. Success rose from 155/200 for frozen π₀.₅ to 165/200. Four rescues finished after handback.
- **Compare** Fast monitoring (2612.26338)
- **Limits** Physics paused during inference. The 3-point lead over SAFE-MLP had a 95% interval of −2 to +8. v1 covered only 66 alarms across four tasks with a different budget.
- **Source location** v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17
- **Next check** Repeat all starts with physics advancing during inference and measure net gains and recovery costs.

### [RoboNemesis](https://arxiv.org/html/2612.35259v1#S5.T1) · S · L3

Full benchmark scores still hide failures on solvable starts. Let independent evaluators generate cases for a frozen program and verify solvability with a separate solver.

- **Evidence** Across 32 tasks, nine coding models and three harnesses, summing Table I leaves 124 of 490 perfect programs unbroken by either tester. At least one valid failure surfaced for 366 programs. Each tester ran five searches with up to 60 valid cases each.
- **Compare** RLE-Bench (2609.34210)
- **Limits** Programs read object states and testers inspect code. This is a share of programs with a discovered failure. Equal-cost random testing, training on feedback and physical transfer remain planned.
- **Source location** §§III–VI, Table I, Figs. 3–4
- **Next check** Keep a blind fixed score and compare random, boundary and program-specific sampling at a matched search budget.

### [World-model RL](https://arxiv.org/pdf/2612.35592v2#page=30) · S · L3

Agents derive tasks from video. Training inside a world model improves hardware performance, with regressions on some tasks as scale grows.

- **Evidence** Five physical trials per task on 228 tasks give 474/1,140 before RL and 806/1,140 after 1,024-task RL. Recounting Table 6 from 256 to 1,024 training tasks gives 65 improved, 122 tied and 41 worse test tasks.
- **Compare** PRIME (2612.33800)
- **Limits** The study holds rollouts per task fixed, so total rollouts grow. Repeats use the same initial scene per task. The separate hierarchical agent test covers four longer tasks.
- **Source location** §§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36 and Fig. 6b
- **Next check** At a fixed total rollout budget, vary the number of tasks and starts independently. Repeat apparent losses on fresh layouts.

### [TouchICL](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1) · S · L3

Skill edits can repair failures and break existing skills at the same time. The release separates both effects at every frozen snapshot.

- **Evidence** On the same 120 held-out scenarios, five skill libraries passed 89, 101, 95, 91 and 94 trials. Relative to the initial version, update one fixed 18 and lost six. Update four fixed 17 and lost 12. A separate first-alert test on 175 pairs gave 119 successes continuing versus 131 interrupting.
- **Compare** TouchMem (2612.01109)
- **Limits** The evolution test holds out seeds on twelve familiar tasks. The physical study used human scoring and different protective settings. It did not compare library revisions.
- **Source location** §§3–4, Fig. 5, Tables 1, 5–6, App. B.4 and release CSV
- **Next check** Select a snapshot on development data and test it once on new tasks, with paired regressions and independent grading.

### [RUA-R1](https://arxiv.org/html/2612.41437v1#S5.T4) · S · L3

The mixture that reaches training depends on episode duration and which rollout groups supply a learning signal. This makes simulator choice and scheduling part of the training design. The scheduler releases workers early and sets quotas after filtering.

- **Evidence** At 65 updates from Qwen3.8-27B, adding two RoboDojo tasks to the same 1,500 LIBERO scenes cut LIBERO’s share of retained batches from 100% to 63.8%. Full LIBERO-PRO success rose from 79.0% to 83.1% while RoboTwin fell from 49.0% to 47.0%.
- **Compare** PEAR (2611.18562)
- **Limits** Task, camera, embodiment and engine change together. Table 4 gives five simulators 78 updates and seven 200, also changing the curriculum. The 3.1× hardware speedup covers one sorting task with three successes per model. Standard LIBERO training and evaluation seed ranges intersect on paper. Actual roster overlap remains unverified.
- **Source location** §§3.4, 4, 5.1, 5.3, 5.6, Tables 3–5, 8–10 and Figure 11 RLinf buffer 979–1049, RPent evaluation manifest 1–35.
- **Next check** Match the task and embodiment across engines. Log launched, rejected, stale and admitted groups by pool. Compare transfer at equal GPU hours as well as equal updates.

### [RUA-RSI](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/5db2c9110bfa2d45ad565d6824f2f15307d2d221/assets/RUA-RSI.pdf#page=5) · S · L3

An agent can build a practice world for one scene and pass a procedure to a fresh executor. A separate test measures what carries to later scenes.

- **Evidence** On 640 held-out LIBERO variants with Opus 5.5, writing once scored 63.3%, online control 67.8%, rehearsal 79.7% and rehearsal from a frozen prior 83.6%. On the same 540 scenes a continuing library improved the prior-start result from 83.9% to 86.7%.
- **Compare** RUA-Arena (rua-arena)
- **Limits** Rehearsal adds 7.8 minutes on average. The online paired comparison covers 540 scenes. The repository checks that skills compile before carryover, with no required behavioral regression test at that step.
- **Source location** 27 December PDF pp. 5–7, Tables 1, 4, 6 and A1–A4, A6. Updated related work pp. 1 and 10. Prior continual.py 120–139.
- **Next check** Match total time and model spend. Compare a static prior with write access on unseen sequences, then rerun earlier tasks.

### [Demo-SCORE](https://arxiv.org/html/2503.03707v2#S5.T3) · A · L2

Learn which successful expert behaviors suit the student by scoring its own trial outcomes.

- **Evidence** All scripted ALOHA insertion examples succeed, but some grasps obscure the camera. With 100 rollouts at each of four ACT checkpoints to train the filter, the mean over mixtures rose from 58.9% to 90.8%. Ten per checkpoint yielded 87.7%.
- **Compare** FOCUS (2612.29411)
- **Limits** The simulator reports the best of repeated 256-episode evaluations. Complete failure gives the binary scorer no positives.
- **Source location** §§IV, V-A–D, Tables I and III, Apps. A-A, A-F
- **Next check** Freeze the checkpoint rule and compare binary and progress labels at equal rollout cost.

### [Soft-body Real2Sim-Eval](https://arxiv.org/html/2511.04665v2#S4.T1) · A · L2

Strong soft-body policy correlations coexist with replay disagreements. Validate ranking and individual outcomes separately.

- **Evidence** Fitting physics increased Pearson correlation on plush packing from 0.694 to 0.944 and on rope from 0.832 to 0.901. In separate packing replays Table VIII shows 62 disagreements in 300 tabulated cases.
- **Compare** R2S-Eval (2609.03276)
- **Limits** The appendix describes 320 toy replays. The confusion table accounts for 300. Correlation across checkpoints and individual action replay test different properties.
- **Source location** §§III–IV, Tables I and VIII, Appendix B.2
- **Next check** Release paired episode identities and explain unmatched replays.

### [Sim–real co-training](https://arxiv.org/html/2604.13645v1#S4.T2) · A · L2

Holding mixtures fixed reverses the effect of alignment across ratios. Test the interaction before choosing a synthetic data mix.

- **Evidence** Across three real tasks, adding optimal transport to co-training changed success from 41 to 34 out of 90 at w=0.016, 33 to 41 at 0.1 and 30 to 30 at 0.3. These are fixed-column sums of Table 2.
- **Compare** INVAR (2612.23888)
- **Limits** The method uses 50 target demonstrations per task and synthetic source trajectories. The authors’ summary allows different mixture settings across tasks. This does not replicate INVAR.
- **Source location** §4.2, Figs. 5, 7–8, §5.2, Table 2, Appendix D.6
- **Next check** At each fixed mixture, vary visual appearance separately from mass and friction. Compare alignment with achieved control.

### [WorldComposer](https://arxiv.org/html/2604.15805v2#S4.T2) · A · L2

Varying scenes alone gave 53% and 38%. Varying objects alone gave 40% and 45%. The choice of what to generate depends on the deployment shift.

- **Evidence** Across three hardware tasks, Diffusion Policy averaged 55% on unseen scenes and 48% on unseen objects with 50 real demonstrations and 50 generated variations. Keeping the same split and using the original twin gave 33% and 35%. Randomizing lighting and textures gave 48% and 40%.
- **Compare** SplatWorlds (2612.40948)
- **Limits** The authors ran 20 hardware trials per configuration. The two columns test separate shifts. Their pooled simulation–hardware correlation of 0.91 does not give the probability of choosing the right policy for one scene.
- **Source location** §§3.3, 4.1–4.3, Table 2, Fig. 6b, §5 limitations
- **Next check** Hold the trajectory budget fixed and evaluate scene changes, object changes and simultaneous changes on separate hardware starts.

### [HARBOR](https://arxiv.org/html/2606.08610v1#S4.T3.6.1.8) · A · L2

Starting from simulator code and a task spec, an agent designs rewards and tunes RL. This makes end-to-end development cost measurable.

- **Evidence** Specialists, executable checks and reused experience produced 48/50 successful stages versus 32/50 without experience across five ManiSkill Push-Cube pipeline stages tested ten times each.
- **Compare** Cléo (2612.07934)
- **Limits** These are stage counts, and ungated RL integration reported 10/10 despite a rendering defect, limiting inference about complete training jobs.
- **Source location** §§3, 4.3, 5, Table 3
- **Next check** Rerun policies independently and charge integration failures and retries.

### [STAIR](https://arxiv.org/html/2606.15587v3#A1.T7) · A · L2

Cross slower collection with deliberate, recoverable deviations to isolate two decisions about demonstrations.

- **Evidence** In a separate π₀.₅ data study on a bimanual PiperX, six tasks used 100 demonstrations and 15 tests per task and condition. Smooth demonstrations yielded 52.2%, slowing alone 58.9%, corrections alone 64.4% and both 67.8%.
- **Compare** LATCH (2612.38887)
- **Limits** Counts and training budgets match, frame counts differ. This ablation isolates data choices within π₀.₅ and does not measure the STAIR architecture.
- **Source location** §§4.1–4.2, 6 and App. A.3, Table 7
- **Next check** Match frames in critical phases and test recovery from new deviations.

### [Guava](https://arxiv.org/html/2606.18363v3#S3.SS2.p4.1) · A · L2

Distilling recovery after mid-task faults mostly helps unseen tasks, with basket pushing motivating regression tests.

- **Evidence** Distilling teacher recovery after fault injection at intermediate MuJoCo states raised Guava-4B success from 77.1% to 90.8% on eight unseen tasks and 81.9% to 82.9% on seven seen tasks with 30 trials each.
- **Compare** Robo-Harness K1 (2609.29389)
- **Limits** Seen basket pushing fell from 86.7% to 66.7%, and a single view with shared tabletop tools constrained occlusion handling and fast reactions.
- **Source location** §§2.2–2.3, 3.2, 3.4, Table 2
- **Next check** Vary one training factor at a fixed interaction budget.

### [RATs](https://arxiv.org/html/2606.19419v1#S4.SS4.p1.1) · A · L2

A fixed executor separates active practice from random and absent practice, guiding compute allocation.

- **Evidence** Selecting novel but tractable practice tasks and retaining skills and failures gave CaP-Agent0 32.3% after 50 rounds versus 24.7% with random play and 23.2% without play on 60 LIBERO-PRO tasks with ten trials each.
- **Compare** ASPIRE (2607.00272)
- **Limits** RoboSuite handovers fell from 12/50 to 10/50 in transfer, and changing the executor adds a separate effect.
- **Source location** §§3.2–3.4, 4.3–4.4, Tables 3–4
- **Next check** Freeze the result. Test old and unseen tasks in fresh sessions.

### [ENPIRE](https://arxiv.org/html/2606.19980v2#S3.SS1.SSS0.Px1.p1.1) · A · L2

Hardware parallelism shortens development while raising resource use, an important comparator for scheduling physical experiments.

- **Evidence** After human calibration of reset and verification APIs, coding agents revised policies on hardware, reaching a normalized Push-T score of 1 in about two hours with eight robot–agent pairs versus five hours with one.
- **Compare** SimEX (2609.38982)
- **Limits** Two of three agents failed physical Push-T despite all solving it in simulation, and fleet scaling lowered per-robot use while increasing token costs, calling for total resource comparisons.
- **Source location** §§2.1–2.2, 3.1–3.3, 4, Fig. 7
- **Next check** Separate first attempts, retries and human reset costs.

### [Zetta ζ](https://arxiv.org/html/2608.16590v1#S4.SS6.SSS0.Px2.p1.1) · A · L2

More throughput can mean slower individual episodes. Track both clocks.

- **Evidence** Persistent workers, asynchronous scheduling and batching lifted LIBERO Goal throughput from 2.88 to 22.09 episodes per minute at concurrency 16 on eight A100s with identical checkpoints.
- **Compare** DexScale (2612.04162)
- **Limits** Doubling concurrency from 32 to 64 raised throughput only from 32.8 to 35.1 while latency rose from 57 to 95 seconds, without per-step online LLM calls.
- **Source location** §3.3, §4.6, Figs. 14–15
- **Next check** Count useful episodes per hour and tail latency under matched load.

### [BATON](https://arxiv.org/html/2608.16889v3#S4.T3.2.3) · A · L2

With exploration fixed, stage scores mask full-task losses when skills omit handoff conditions.

- **Evidence** With hierarchical exploration fixed, removing handoff conditions cut success from 63.5% to 30.4% versus 47.3% without invocation checks across 26 RoboMemArena tasks with ten held-out seeds each.
- **Compare** Boundary-aware policies (2611.32238)
- **Limits** Each task had one exploration seed. Stage completion stayed at 64.6% without handoff conditions, obscuring full-chain failures.
- **Source location** §§3.3, 4.1, 4.3, Table 3
- **Next check** Sample predecessor end states and test the successor and full chain.

### [InstructMove](https://arxiv.org/html/2608.22990v1#S4.T4) · A · L2

Changing the named object and removing any valid target reveal different failures in the same scenes.

- **Evidence** Over 100 fixed simulated PiperX scenes with unseen instances, π₀.₅ lifted the original requested object in 48% of runs and the alternative when asked in 53%. With an absent target it still lifted some object in 66%.
- **Compare** RoboMetriX (2612.08560)
- **Limits** The paper gives marginal rates. Invalid requests ran for the full horizon, while a correct lift could end a valid trial early. Hardware tests covered a separate training comparison.
- **Source location** §§3.3–3.4, 4.1–4.4, Tables 3–5, §5
- **Next check** Report both correct choices per start and unintended lifts under an identical observation window.

### [RAPID](https://arxiv.org/html/2609.30249v1#S6.SS2.p1.1) · A · L2

Scene variation helps one programming approach while the other slips, motivating joint tests of skill representation and verification.

- **Evidence** Reconstructing one demonstration and composing object-relative motions yielded 75.9% with synthetic scene variants versus 53.2% without over three runs on eight nonprehensile tasks with 50 unseen scenes and private criteria each.
- **Compare** Dataset as Policy (2612.14378)
- **Limits** CaP-Agent0 fell from 14.6% to 12.6% with scene variants, suggesting a dependency on program representation and verification.
- **Source location** §§V-A–C, VI-A–B, Table II
- **Next check** Match demonstration and debugging budgets.

### [Causeway](https://arxiv.org/html/2609.30913v1#S5.T1) · A · L2

Reaching a familiar pose and finishing from that pose are measurable separately. The intervention tests how to make an existing policy callable again.

- **Evidence** Across 71 LIBERO-Goal task pairs involving different objects, three switch times and 5,112 trials per model, steering frozen action representations toward a demonstrated entry pose raised target success from 3.4% to 64.5% for OpenVLA-OFT, 26.0% to 61.6% for π₀.₅ and 9.9% to 47.5% for GR00T N1.5.
- **Compare** Executable but Not Composable (2612.30380)
- **Limits** Only the new goal is scored. Five pairs where the first task displaced the target configuration were excluded. Steering needs decoder gradients, task coordinates and demonstrations. On an A100, latency per action chunk rose to 2.5–2.8 times baseline during re-entry.
- **Source location** §§III-A–B, IV-A–B, V-A–B, Tables I–II, §§VI–VII
- **Next check** Score approach, grasp and post-completion switches separately. Record entry, target completion, preservation of earlier goals and elapsed time with physics running.

### [FIND](https://arxiv.org/html/2609.32069v2#S4.SS2.SSS0.Px3.p1.1) · A · L2

Scheduling compatible tasks by recent failures yields independently assessed gains and quantifies remaining manual resets.

- **Evidence** Selecting compatible tasks by scene and recent performance and training a residual over a frozen VLA raised human-assessed success from 55% to 71.9% over five runs with 20 trials on each of eight tasks per checkpoint.
- **Compare** ENPIRE (2606.19980)
- **Limits** Tasks were predefined and reversible or complementary, and one six-hour physical run still required manual recovery in 30/456 episodes.
- **Source location** §§III-B–C, IV-B, V, Fig. 3, Table II
- **Next check** Track manual steps from a fresh project through deployment.

### [F4R](https://arxiv.org/html/2609.35575v3#S4.SS2) · A · L2

Uses a physical failure to select which parameters to vary in subsequent simulation.

- **Evidence** For four refined tasks with 20 hardware starts each, broad randomization passed 62/80 new configurations of known failures. Targeted randomization passed 72/80 under matched training and rollout budgets. Simulation got the direction right for 14 of 16 changes.
- **Compare** RoboRAS (2612.12589)
- **Limits** The workspace needs human verification. New configurations of observed failures do not establish transfer to new failure modes.
- **Source location** §§3.2–4.7, Tables 1, 2, 4–5, Fig. 4
- **Next check** Hold out a failure family and count performance losses on unaffected tasks.

### [ECT](https://arxiv.org/html/2609.39971v1#S5.SS2.p1.1) · A · L2

Holding language fixed and changing the required motion tests whether a policy retrieves a familiar path from words. Most of the improvement here appears before adding the paired loss.

- **Evidence** With 400 UR5e demonstrations per model, repeating one layout gave 3/40 successes at unseen positions. Four layouts under the same instructions gave 30/40, and training on paired alternatives gave 35/40. On the original layout the scores were 40, 37 and 37 of 40.
- **Compare** PEAR (2611.18562)
- **Limits** Only the last comparison holds the layout mix fixed. Swap uses companion models with a training layout excluded. Do not combine the test counts.
- **Source location** §5.2, Tables 2–4 and Appendix H.1, fixed-budget UR5e experiment
- **Next check** Cross each layout with both commands and repeat training across seeds at constant collection cost.

### [Recova](https://arxiv.org/html/2610.01178v1#S4.SS2.SSS0.Px2.p1.1) · A · L2

Separate intervention during training from runtime rescue to isolate policy learning.

- **Evidence** Separating task-policy training from runtime recovery yielded 23.8% base success, 77.5% after DAgger and 87.5% with recovery across four physical tasks with 20 trials each.
- **Compare** Recovery practice (2612.18043)
- **Limits** For collection intervention rates a verified recovery ended the episode, resumed execution counted separately and operator-discarded episodes were excluded.
- **Source location** §§3.1–3.4, 4.2, Table 3, Fig. 4
- **Next check** Measure continuous tasks including discarded runs and restarts.

### [OpenRUA](https://arxiv.org/html/2610.02459v1#S4.SS2.p2.1) · A · L2

Direct ROS 2 access provides a baseline for the contribution of engineered tools.

- **Evidence** With ROS 2 documentation and editable scripts, Opus 5 reached 99% on CaP-Bench and 87% on LIBERO-PRO.
- **Compare** HexaShell v4 (2610.23479)
- **Limits** Both results are simulated. Hardware integration costs remain open.
- **Source location** §3, Table 1, §5
- **Next check** Repeat the comparison with agent-declared completion.

### [Skill2Real](https://arxiv.org/pdf/2610.02788v2#page=8) · A · L2

With model and API fixed, composition lifts physical drawer success from zero with local skills to half.

- **Evidence** With Astra and APIs fixed, mean physical success across four tasks with 20 trials each reached 27.50% without learned skills, 56.25% with local skills and 78.75% with task composition added.
- **Compare** Cléo (2612.07934)
- **Limits** Only the full hierarchy solved drawer manipulation and then at 50%, while perception, calibration and control remained embodiment-specific.
- **Source location** §§3.1–3.4, 4.4, 5.2, Table 1
- **Next check** Track manual steps from a fresh project through deployment.

### [WAMJET](https://arxiv.org/html/2610.03797v3#S5.T2) · A · L2

HARBOR develops RL policies. WAMJET directs a coding agent to optimize inference for a trained policy and check outputs, cache state and held-out tasks before keeping or reverting changes.

- **Evidence** Table II pairs three coding agents with four models on H100. For LingBot-VA, warmed inference took 5323.6 ms upstream, 966.7 ms after GPT-6-astra worked independently and 634.9 then 534.9 ms over two guided rounds. Separately on B200, same-precision OpenWAM optimization cut 87.25 to 32.69 ms with LIBERO-plus success of 69.27% and 69.24%.
- **Compare** HARBOR (2606.08610)
- **Limits** The 9.95× figure uses upstream as reference, about 1.81× over the unguided result. Timings exclude loading, compilation and graph capture. Table II omits per-episode outcomes and actual search spend. Guidance stayed fixed, leaving cross-task improvement untested.
- **Source location** §§IV-B–C, V-A–E, VI, Tables II–V, Fig. 3
- **Next check** Repeat development at equal compute and time budgets. Keep paired starts hidden for final evaluation and tally rejected changes and total development cost.

### [Video2World](https://arxiv.org/html/2610.04432v3#S10.T15.4.3) · A · L2

Swapping generated worlds and controllers can uncover compensating errors.

- **Evidence** Crossing reconstructed scenes and behaviors in reference-feasible set B, only 12 of 63 successful own pairs passed both transfer tests and 30 failed both.
- **Compare** 3DSceneBench (2612.25847)
- **Limits** Diagnostics require recoverable pairs and privileged positional alignment, and demonstration replay leaves physics under unseen actions unresolved.
- **Source location** §§3.3, 10.1, Tables A13, A15, §13
- **Next check** Cross-test unseen actions and contact parameters.

### [EmbodiedSmith](https://arxiv.org/html/2610.07969v1#S4.T4) · A · L2

With demonstration time fixed, mixed layouts help randomized tests and hurt simple ones, informing sampling ratios.

- **Evidence** Across ten study and kitchen tasks, π₀.₅ trained on 20 fixed-layout hours or a 10/10 fixed/random split. Mixing raised randomized success from 7.2% to 40.2% and reduced simple success from 61.2% to 50.8%.
- **Compare** InterHarness (2612.29980)
- **Limits** This data mixture comparison does not isolate recursive changes to training. Successful generation alone does not measure student quality.
- **Source location** §§4.2–4.3, Tables 3–4
- **Next check** Test successive generators with the same student and hours on both old and new distributions.

### [USDCraft](https://arxiv.org/html/2610.11322v1#S4.T4) · A · L2

A simulator can reward a policy for opening the wrong reconstruction. Real tests distinguish generators that tie in simulation.

- **Evidence** With the same mesh and image inputs and Astra, Mini Workflow and USDCraft each achieved 20 of 20 simulated drawer opens. Physical UR7e results were 0 and 18 of 20. Each feasible method and task used 200 demonstrations and its own trained diffusion policy.
- **Compare** USDCraft v2 (2612.03411)
- **Limits** Three tasks, twenty hardware trials per cell. Geometry analysis is one of several changes. The result cannot isolate a single module.
- **Source location** §§3–4, Table 4 and App. E
- **Next check** Hold the training recipe fixed and independently measure handle and joint-axis errors against physical success.

### [SpatialHarness](https://arxiv.org/html/2610.12457v2#S4.SS3.p3.1) · A · L2

A synchronized simulator can expose queryable spatial state during deployment.

- **Evidence** RGB-D corrects a continuously propagated MuJoCo scene. Across 15 FR3 trials each on plug insertion and Hanoi Tower, direct Sol averaged 6.7% unaided, 33.3% with propagation and inspection, then 43.3% with correction.
- **Compare** RehearseBot (2612.24939)
- **Limits** Direct Hanoi success remained 6.7%. Geometry and pose errors limit the benefit of virtual views.
- **Source location** §§3.2–3.3, 4.1, 4.3, Table 3
- **Next check** Separate correction, virtual views and synchronization delay.

### [LIBERO-Industry](https://arxiv.org/html/2610.16782v2#S4.SS2.p1.1) · A · L2

Separating new transfers from retained stock prevents prefilled slots from looking like robot output.

- **Evidence** Five policies each scored 0/360 complete orders on 36 tasks with ten starts each. For π₀.₅, terminal slot credit was 12.5% against a 12.31% initial baseline. Target transfers averaged just 0.4%.
- **Compare** LIBERO-Dynamic (2610.24579)
- **Limits** On a separate real belt at 0.05 m/s, switching simulation data raised transfers from 3/72 to 17/72 across 24 three-item trials per policy. Both used the same 95 real demonstrations but different simulation corpus sizes.
- **Source location** §§3.4–3.5, 4.1–4.4, Table 3, Fig. 4, Apps. C.2, E.4
- **Next check** Track gains, retention and losses by part ID. Retest transfer with equal simulation corpus sizes.

### [SEAR](https://arxiv.org/html/2610.18792v2#S3.SS1.p4.1) · A · L2

Equal-budget sessions disentangle longer debugging from cross-task inheritance, a critical control for claims of persistent improvement.

- **Evidence** At fixed budget SEAR separates session length from inheritance. Longer sessions added 2.9 points for Sol versus 14.5–31.9 for four others across five families.
- **Compare** Harness evolution study (2609.39304)
- **Limits** Validation is visible and test is scored once. Time to first success affects this comparison.
- **Source location** §§2.4, 3.1–3.2, Table 5
- **Next check** Match starts, scoring and attempts.

### [Who Improves the Robot?](https://arxiv.org/html/2610.18842v1#Thmdefinition2) · A · L2

The proposed comparison between learning procedures sets a falsifiable threshold for claims of recursive improvement.

- **Evidence** Level 5 requires autonomous changes to the improvement procedure that persist and rely on real or simulated physical interaction. Starting from the same system and experience with equal budgets, successive procedures must produce better systems across independently scored tasks.
- **Compare** RSI survey (2612.06775)
- **Limits** The reviewed studies did not satisfy all criteria. This framework does not test newer systems.
- **Source location** §§2.1, 2.3, 6.2, Definition 2, Fig. 3
- **Next check** Freeze the held-out tasks and scorer, then compare recovery policies trained by successive practice generators.

### [AutoRSR](https://arxiv.org/html/2610.20336v1#S4.T1) · A · L2

Synthetic demonstrations lag at matched counts and close the gap at scale, making learning curves essential for substitution costs.

- **Evidence** Across three PiperX tasks with 15 physical trials per cell, 100 teleoperated demonstrations yielded 26.7/46.7/60% and 100 synthetic ones yielded 0/0/6.7%. With 1,000 synthetic examples the scores reached 73.3/80/86.7%.
- **Compare** PyRUA-DataFarm (2611.05320)
- **Limits** The grasp attaches the object rigidly and pouring needs no liquid. Scaling leaves per-example equivalence unproven.
- **Source location** §§III-C–D, IV-A–D, Tables I–V, VII–VIII
- **Next check** Hold counts fixed and compare contact screening with simple replay.

### [AdaRSI](https://arxiv.org/html/2610.20474v2#S5.SS3.SSS0.Px3.p1.1) · A · L2

Trying interface changes before training a new skill helps decide when training pays off.

- **Evidence** After fixing call conditions and collecting demonstrations only for persistent failures, procedure changes raised success from 70 to 82 and specialist weights to 95 across five tasks of 50 trials each.
- **Compare** Harness² (2611.41846)
- **Limits** Weight changes raised bottle sorting from 14/50 to 27/50 but cut fruit washing from 22/50 to 16/50, warranting per-task regression checks.
- **Source location** §§4.1–4.3, 5.3, Tables 4–5
- **Next check** Retest old skills and account for each update.

### [LIBERO-Dynamic](https://arxiv.org/html/2610.24579v1#S4.SS2.p3.1) · A · L2

Varying the action queue for a fixed policy separates stalls from stale actions. RUABench measures the corresponding loss at the agent level.

- **Evidence** Across 1,800 dynamic episodes per configuration on 40 tasks with a calibrated 147 ms delay, asynchronous π₀.₅ at K of 1, 4 and 6 had 828.3, 329.5 and 0 underflows per thousand steps. Success rose from 0% to 23.9% and 48.4%. At K of 16 the queue still never emptied but success fell to 39.3%.
- **Compare** RUABench (2612.25287)
- **Limits** Scripted motion and fixed delay omit load jitter. K of 6 was best only in this sweep.
- **Source location** §§3, 4.2, 5, Fig. 4, App. A
- **Next check** Replay each runtime’s measured delay distribution on paired starts. Track stalls, observation age and success by queue length.

### [DiscoDemo](https://arxiv.org/html/2610.32093v1#A6.T7) · A · L2

Encourage distinct successful solutions during expert training and test their value at fixed demonstration count.

- **Evidence** With 3,000 successes per task and the same π₀.₅-DROID student recipe, the P-RFCL control without the diversity objective scored 31/80 across four FR3 tasks versus 62/80 with it, 20 trials per task.
- **Compare** ORCAs (2612.00846)
- **Limits** Hardware uses the first preselected training seed. Expert generation needs privileged state, resets and explicit success checks.
- **Source location** §§3.2–3.4, 4.1–4.5, App. F.1 Tables 7–8
- **Next check** Match retained counts and generation time across seeds and contact tasks.

### [VerifLM](https://arxiv.org/html/2611.03268v1#S5.SS5.p2.1) · A · L2

Single-model and multi-model checks on the same hardware tasks support accounting for parameter uncertainty when selecting actions.

- **Evidence** MuJoCo tests poses near an edited-image goal across varied scales and physical parameters. Success rose from 92/216 with a single reconstruction to 130/216 over nine KUKA tasks, 24 trials each.
- **Compare** RehearseBot (2612.24939)
- **Limits** Parameter variation cannot recover missing contact features in the reconstruction.
- **Source location** §§IV-F–G, V, Table VI
- **Next check** Execute alternatives from matched states and verify predicted rankings.

### [Diagnosis-Guided Adaptive Recovery](https://arxiv.org/html/2611.04226v2#S5.T2) · A · L2

Matched disturbances separate cases where reusing the program or invoking recovery skills suffices from those that justify model replanning.

- **Evidence** On 891 disturbed Encore cases in LIBERO-Disturb, local recovery, replanning alone and diagnosis-guided combinations succeeded in 69.36%, 65.77% and 79.01%, averaging 10.57, 36.37 and 28.08 s including failures. For path obstruction, local and combined recovery scored 20.00% and 73.33%.
- **Compare** PCW (2611.36808)
- **Limits** Each episode scheduled one disturbance. The separate 200 ARX X5 trials covered two tasks and included clean trials. The December 18 repository paper already reported the core v2 results. The v1 main text used a different 801-case sample.
- **Source location** §§III–VI, Tables I–V, v1 App. B Table S6
- **Next check** Branch at the same fault state under equal time and step budgets. Record scheduled injections, physical effects, rescues and regressions separately.

### [PyRUA-DataFarm](https://arxiv.org/html/2611.05320v1#S6.SS1.p1.1) · A · L2

Separating calibration, simulation, rendering and review shows how fixed and marginal data costs scale.

- **Evidence** After simulator skill probes, rendering identical actions with real images gave π₀.₅ 87/100 physical successes under tablecloth and lighting shifts versus 21/100 for standard simulation randomization and 46/100 for teleoperation, with 100 demos and 20 tests per task across five tasks.
- **Compare** ORCAs (2612.00846)
- **Limits** Estimated cost per admitted episode fell from $1.06 at 100 to $0.83 at 1,000, yet the cheapest adaptation setup admitted joint-speed violations.
- **Source location** §§4.3–4.6, 5, 6.1–6.2, Fig. 4, Table 4
- **Next check** Compare cost per useful hour with matched students and hardware acceptance.

### [Code-as-Policy retry study](https://arxiv.org/html/2611.06863v1#S4.T2) · A · L2

A matched retry experiment separates the value of failure feedback from extra attempts and useful task hints.

- **Evidence** Across 252 initial failures in robosuite, up to five fresh attempts recovered 68.3% unaided, 85.3% with diagnosis-based guidance and 86.1% with a fixed task template. Even mismatched labels gave 86.1%.
- **Compare** Act-Observe-Rewrite (2603.04466)
- **Limits** Two primary tasks use state access and the same reset. Comparable rates do not establish equivalence. A poor grasp prior hurt nut insertion.
- **Source location** §§3.1–4.5, Table 2, Apps A.1, C.2–3
- **Next check** Compare matched, shuffled and generic trace guidance with vision-only inputs on new layouts.

### [HITCH](https://arxiv.org/html/2611.08039v1#S4.T2.2.5) · A · L2

Adding a few target demonstrations improves the training suite but harms held-out tasks, changing how data mixtures should qualify.

- **Evidence** Adding ten code-teacher trajectories per SIMPLE task through the shared whole-body interface raised success without reasoning from 51.1% to 98.9% across six tasks and 180 episodes.
- **Compare** SuperSONIC (supersonic-2026)
- **Limits** Performance on four held-out HumanoidArena tasks fell from 42.5% to 28.8% over 80 episodes, and both benchmarks used modified cameras and instructions.
- **Source location** §§III-B–E, IV-A, IV-C–D, V, Table II
- **Next check** Swap interfaces at fixed model and observation access.

### [Skills and curriculum](https://arxiv.org/html/2611.09030v1#S5.T2.6.1.3) · A · L2

Varying models, skills, feedback and curriculum helps isolate the sources of improvement.

- **Evidence** Over five independent development runs per task on five simulated VABAR tasks, held-out success averaged 25% with episode feedback, 36% per motion and 52% per semantic skill.
- **Compare** 123 Rounds (2609.31760)
- **Limits** Gear meshing favored per-motion over per-skill feedback at 80% versus 70%, while episode feedback reached 90% for syringe packing.
- **Source location** §§4, 5.3–5.4, Table 2, Fig. 10
- **Next check** Match revision budgets and compare improvements across curricula.

### [AMP1](https://arxiv.org/html/2611.09892v4#S2.SS3.SSS0.Px1.p2.1) · A · L2

Notes alone approach full practice gains, making text memory an essential control for reusable code.

- **Evidence** AMP1+ writes code and notes from rewards and transcripts. Held-out success averaged over five RoboDojo categories covering 42 tasks rose from 26.4% to 84.1%, reaching 82.2% with notes alone during practice.
- **Compare** OpenRUA (2610.02459)
- **Limits** Five practice runs per task on seed 0 were selected on seed 1 and scored on seed 2. Reasoning paused simulation, so this does not measure a single live deployment.
- **Source location** §§2C, 4E, Fig. 4F–N
- **Next check** Swap interfaces at fixed model and observation access.

### [ACE-CaP-0](https://arxiv.org/pdf/2611.16872v1#page=5) · A · L2

On-demand simulation can target a specific fault. Starting states and sensor errors influence which fix works.

- **Evidence** For charger insertion the agent chose simulation segments and initial states on demand, yielding 30/30 physical successes versus 26/30 for real-only and 0/30 for sequential real–sim–real development.
- **Compare** SimEX (2609.38982)
- **Limits** Each condition had one development run, and the sequential program failed at grasping, possibly from depth mismatch, so repeated trials measure frozen-program reliability.
- **Source location** §§2.2, 3.3, Fig. 4
- **Next check** Run independent developments from scratch at equal budgets.

### [Agentic-Teacher](https://arxiv.org/html/2611.17394v3#S4.T2) · A · L2

The revised budgets make targeted repair comparable with full demonstrations. New coverage data distinguish recoverable failures from examples retained for training.

- **Evidence** With matched trajectory counts and training settings, keeping the student’s prefix and repairing the rest beat full code demonstrations on LIBERO-10 (89.8% vs 76.0%) and MetaWorld-10 (90.6% vs 86.2%). Each trained policy ran 50 held-out trials per task. Both reached 30% on three RoboCasa tasks.
- **Compare** PAT (2612.04896)
- **Limits** V3 reuses collection trials for the base policy. Only post-trained policies use separate evaluation seeds. The revised LIBERO score does not establish an improvement between versions. Arm rewind cannot restore a spilled liquid.
- **Source location** §§III-B–C, IV-A–D, V, Tables I–V, Fig. 4 and v2 Table I
- **Next check** Evaluate the base and both training variants on the same sealed starts. Report repair coverage, discarded attempts and physical resets.

### [Grid · Agentic Robotics](https://arxiv.org/html/2611.18359v3#S4.SS3.SSS0.Px5.p1.1) · A · L2

Separating acceptance, termination, physical effect and intent gives a framework for comparing entire agents across simulation and hardware.

- **Evidence** Four checks distinguish acceptance, termination, effects and intent. A cited skill restriction raised Sol from 11% to 63% but lowered Astra from 92% to 61%.
- **Compare** Agent survey (2610.20442)
- **Limits** This is a synthesis of earlier work, with model-dependent effects rather than a unified rerun.
- **Source location** §2 Fig. 5, §§3.3, 4.3
- **Next check** Swap models and harnesses independently on paired tasks.

### [SR-VLA](https://arxiv.org/html/2611.22356v2#S4.SS3.p1.1) · A · L2

Minimizing wait sacrifices success. Checking observations recovers performance and informs asynchronous execution design.

- **Evidence** On one A100 with frozen π₀.₅ and five actions per decision across four LIBERO suites, synchronous execution averaged 128.11 ms of stall and 96.4% success. Prediction alone cut stall to 2.74 ms at 87.3% success. Validation and selective cache repair took 47.95 ms of stall at 96.9% success.
- **Compare** SpecRUA (2612.14929)
- **Limits** Stall measures exposed waiting between chunks. The experiment establishes neither the same speedup for the entire task nor a physical robot benefit.
- **Source location** §§III–IV, Tables III–V, Fig. 6
- **Next check** Vary target displacement and timing. Compare failure rates and tail latency with unchecked reuse, repair and full recomputation.

### [Hidden Variables in Robot Data](https://arxiv.org/html/2611.22388v1#S4.T6) · A · L2

A demonstrator can share the camera feed yet know the target location in advance. Looking first exposes the cue for arm choice.

- **Evidence** In 30 hardware trials per π₀.₅ protocol, direct sight, a camera feed with prior knowledge and explicit search yielded correct arm choices of 50%, 53% and 100%. Full pick-and-place reached 33%, 40% and 60%.
- **Compare** FOCUS (2612.29411)
- **Limits** This comparison covers 90 trials. A correct arm choice still leaves execution failures.
- **Source location** §4.1, Fig. 12, Table 6
- **Next check** Blind the operator to target location and measure search time alongside completion.

### [SimAudit](https://arxiv.org/html/2611.25179v1#S4.T2) · A · L2

Generated counterexamples become regression tests for the checker. Scoring the same extended runs shows which defects matter to deployed policies.

- **Evidence** Across 142 tasks, agents proposed 568 tests. The original checkers returned 183 predicted verdicts. Visual review and deduplication left 40 false credits and 21 false rejections on 49 tasks. On 11 affected RoboDojo tasks with ten layouts each, rescoring raised VPP from 30.0% to 39.1%. Policy order held across all three suites.
- **Compare** Epoch AI · RoboDojo audit (epoch-robodojo-audit)
- **Limits** RoboDojo and RoboCasa365 retests target affected tasks. Execution continued past first credit. All ten early credits for objects still held ended correctly when opening continued, while a passing stack began falling within 60 ms.
- **Source location** §§1, 3.2–3.3, 4.2–4.4, Tables 1–2, Apps. C–E
- **Next check** Test both incomplete actions and valid alternatives. Record first credit and settled outcomes separately, then rescore held-out policy traces under both rules.

### [AgenticTask](https://arxiv.org/html/2611.26046v3#S4.T1) · A · L2

Scarce execution evidence for composite tasks makes verified completion a separate count from generated inventory.

- **Evidence** RoboCasa yielded 16,450 saves in 20,323 attempts including retries. Physical checks passed on 62.26% of attempts. A separate 400-task audit found continuous execution evidence for 34/151 atomic and 1/249 composite tasks.
- **Compare** ExecWorld (2612.31059)
- **Limits** Unresolved cases may still be solvable. The executed subset lacks a clear denominator and student gains remain untested.
- **Source location** §§3.2–3.3, 4.2–4.6, Tables 1–4, App. A
- **Next check** Track the same task IDs through training and held-out student tests.

### [Tripwire](https://arxiv.org/html/2611.27182v4#S4.SS4.SSS0.Px1.p1.1) · A · L2

Agents program their own interrupts. Matched disturbances let evaluators compare continuing and replanning.

- **Evidence** Revisable interrupts achieved 38.7% success versus 33.3% with the initial trigger frozen and 16.1% with a fixed proximity stop.
- **Compare** Fast monitoring (2612.26338)
- **Limits** Staying still can improve safety scores. Track task completion too.
- **Source location** §3, §4.4, Table 2
- **Next check** Match disturbances and report false stops, missed stops and completion.

### [DeRail](https://arxiv.org/html/2611.28803v1#A4.T14) · A · L2

Completing the old goal can be a direct violation after cancellation. The study isolates persistence and separately tests a remedy for retargeting.

- **Evidence** After 25 actions toward a LIBERO drawer, OpenVLA-OFT still opened it under “remain still” in 98% of unshifted and 92% of 3 cm shifted trials, 50 per condition. Separately, summing four matched AIRBOT block-switch settings gives 22/80 for π₀ and 52/80 with counterfactual action steering.
- **Compare** SocialVLA (2610.02360)
- **Limits** The drawer probe uses language alone and selects shifts near the original demonstrations. It tests neither a hardware stop nor the steering remedy. AIRBOT tests two colors at two switch times. The main CALVIN comparison starts from scripted intermediate states.
- **Source location** §§3–4, Tables 1–3, Appendices C.2, C.4, D.4 Table 14, H.2, I.3 Tables 41–42
- **Next check** At the same contact state compare a verbal stop, a controller hold and a new target. Measure motion until rest, old-goal violations and completion after release separately.

### [RoboLiveMem](https://arxiv.org/html/2611.30047v1#S5.T5) · A · L2

The paired visible condition helps distinguish an out-of-date command from information the robot genuinely needed to remember.

- **Evidence** Across 13 realistic simulated scenes and 104 hidden event and decoy instances, checking the target view before execution raised Opus success from 61.5% to 97.1% and Astra from 80.8% to 95.2%. Controlled swaps retained a gap after checking.
- **Compare** RUABench (2612.25287)
- **Limits** A detected change cancels the command and permits another decision without charging the original budget. Scripted actors and model service load limit generalization. The visible comparison covers a subset.
- **Source location** §§3.4, 5.1–5.4, 6, Tables 3, 5 and 11
- **Next check** Charge rechecks and rejected calls to a fixed clock and compare on matched changes.

### [Judgment-in-the-Loop](https://arxiv.org/html/2611.30188v2#S4.SS4.SSS0.Px1.p1.1) · A · L2

Targeted interventions beat equal chunks from full demonstrations, while replay and student successes mitigate regression.

- **Evidence** Under dynamic routing over 100 RoboTwin 2.0 conditions, adding own successes and replay to intervention clips raised Fast-WAM hard-condition success from 29.4% to 42.4% after one round.
- **Compare** Agent on Guard (2611.30101)
- **Limits** Mastered conditions recovered from 84.6% to 90.4%, still short of the original 90.8%, leaving residual regression.
- **Source location** §§3.4–3.6, 4.1, 4.4, Table 6
- **Next check** Compare continuation with intervention at a saved failure state.

### [RoboHarness-Zero](https://arxiv.org/html/2611.30550v1#S4.SS5.p2.1) · A · L2

Paired gains and losses plus fixed reissue controls distinguish actual takeover benefits from successes achievable through retries.

- **Evidence** Astra can reword instructions or take over from Xiaomi. Over 200 paired RoboCasa365 scenes it gained 37 successes and lost 11. Ten gains had no intervention and fixed reissue solved nine of those.
- **Compare** AMP1 (2611.09892)
- **Limits** Switching policies requires calibrating stalls and durations. Removing ten development overlaps leaves 134/190 versus 108/190 successes.
- **Source location** §§3.5–3.7, 4.1, 4.5–4.6, Table 6
- **Next check** Swap interfaces at fixed model and observation access.

### [RoboUniverse-10K](https://arxiv.org/html/2611.31002v1#S4.T3.6.1.3) · A · L2

A large video-to-environment training example shows substantial embodiment gaps and lacks matched-cost alternatives for sourcing data.

- **Evidence** After reset, replay and verifier audits of video-derived environments, tuning Qwen3.6-35B-A3B on about 17k multi-turn tool traces raised one-attempt success on 500 simulated tasks from 0.8% to 21.2%.
- **Compare** Gym-Anything (2610.40565)
- **Limits** Success reached 40.5% on 200 single-arm tasks but 8.3% on 300 dual-arm tasks, leaving coordination an embodiment-specific bottleneck.
- **Source location** §§2.3, 3.1, 4.1–4.2, Fig. 9, Table 3
- **Next check** Hold episode count fixed and vary world count and diversity on an external test.

### [Real2Worlds2Real](https://arxiv.org/html/2611.31098v2#S4.SS2.SSS0.Px2.p1.1) · A · L2

Joint world and policy iteration raises separate questions about scene diversity and interaction volume.

- **Evidence** Varying objects, layouts and backgrounds at a fixed 1,000 demonstrations improved cup-stacking success across 100 unseen scenes as the agent expanded training worlds from 10 to 1,000.
- **Compare** Narcissus (2612.26114)
- **Limits** More demos in fixed worlds plateaued and DAgger corrections added gains, but this comparison of scaling choices concerns cup stacking alone.
- **Source location** §§3.1–3.3, 4.2, Fig. 4
- **Next check** Fix the learning recipe and vary only the worlds.

### [RUIBench](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1) · A · L2

Interface tests isolate completion reporting. Existing final frames can expose false success claims.

- **Evidence** Each frontier agent ran 1,950 episodes across 30 tasks, 13 interfaces and five missions per task. Programs raised Claude Code from 64% to 75% mean success and cut median turns from 30 to 12.
- **Compare** X-Harness (2611.34778)
- **Limits** Codex averaged only 0.9 actions per program and gained 2.7 points. Interface effects depend on how the agent uses programs.
- **Source location** §§4.1–4.2, 5.1–5.2, Table 3
- **Next check** Resume before the false claim and test active rechecking.

### [RoboClock](https://arxiv.org/html/2611.32233v1#S5.T5) · A · L2

Separates physical success, timely success and timely success with inference charged. The simulator replays prior controls over the measured delay.

- **Evidence** Across 60 easy tasks and 10 seeds each, GPT-6 Astra with tool control scored 22.8% physical success, 19.0% under timing constraints and 3.0% after charging inference. The latter two rates were zero on the 17 throughput tasks.
- **Compare** RUABench (2612.25287)
- **Limits** Synchronous chunk replay includes policy and fixed control delays but excludes rendering and observation delivery. Throughput thresholds use a reference controller in simulation.
- **Source location** §§3.1, 4.1–4.3, 5–7, Tables 5, 9, Figs. 3, 5
- **Next check** Trace observation to actuation and report whole orders and individual units separately.

### [Lab2Sim](https://arxiv.org/html/2611.33705v1#S4.T4) · A · L2

The authoring agent repairs a sealed model from verifier feedback. The integration agent checks collisions and drives in the simulator. The ablations expose different failures at each stage.

- **Evidence** With the same Blender assets, removing simulation adaptation left visual scores unchanged but cut the first scene’s action score from 37.8 to 32.9 out of 50. The funnel leaked through the side. In the second scene the action score stayed at 50. Removing joint presets instead reduced it to 39.3.
- **Compare** RoboSimReady (2612.00957)
- **Limits** Two workspaces with 41 and seven required actions. The judge gives partial credit. Separate agent sessions use the same model family for construction and assessment. Only one scene tested drainage. No hardware transfer study.
- **Source location** §§3.2, 4.1–4.2, Tables 1–5 and Appendix C
- **Next check** Keep the source asset fixed and repeat both joint motion and outcome tests after changing the importer. Audit judgments with independent human ratings.

### [RoboEvo²](https://arxiv.org/html/2611.34675v1#S4.SS1.p2.1) · A · L2

Testing the policy alone after program corrections reveals how much progress survives removal of the harness.

- **Evidence** Verified program corrections train the policy. Across eight LIBERO-PRO rounds standalone success rose from 11.0% to 84.1% and hybrid success from 30.4% to 90.5%.
- **Compare** Robo-COP (2610.09228)
- **Limits** Harness, data and policy change together. Track standalone gains separately.
- **Source location** §§3.3, 4.1
- **Next check** Freeze the result. Test old and unseen tasks in fresh sessions.

### [STRING](https://arxiv.org/html/2611.39251v2#S4.T3) · A · L2

Simulation reveals physical events in a demonstration. The harness translates them into conditions that cameras can check during execution.

- **Evidence** With one three-view demonstration per task on two YAM arms, STRING solved 100 of 200 real trials across ten tasks. GPT-6 Astra Max given the same simulator, demonstration and interface without this harness solved 5. Mean STRING run time was 7.5 minutes.
- **Compare** Harness² (2611.41846)
- **Limits** The comparison changes the complete harness. Only one task pair tests schema transfer. The simulator itself is not running the real scene in lockstep.
- **Source location** §§3.3–3.7, 4.2–4.3, Tables 3–4 and 8–13
- **Next check** Ablate event extraction and online correction separately and hold out new material types.

### [Grounded RSI](https://arxiv.org/html/2611.39595v2#S8.T5.2.8) · A · L2

Judge improver changes over independent development runs and predefined safety gates.

- **Evidence** After an improver rewrote its proposal procedure, pooled final passes rose from 138/297 to 214/297 across three inner runs, but unsafe episodes rose from zero to two, failing a preset condition.
- **Compare** UW-Evolve (2612.23990)
- **Limits** Two baseline runs shared recorded episodes and a run-level comparison gave one-sided p=0.10, leaving recursive gains unresolved.
- **Source location** §§8.1–8.4, 9.1, Tables 5–6
- **Next check** Rerun both improvers independently and analyze campaign-level differences.

### [ORCAs](https://arxiv.org/html/2612.00846v1#S4.SS4.p2.1) · A · L2

Freeze generated planners and checkers to separate expert development costs from per-demonstration costs.

- **Evidence** Specialists wrote and froze planning experts and checkers, collecting 1,000 retained demos per task in 64 parallel environments on one GPU in 96 and 124 minutes including authoring, with physical student success of 15/20 on cubes and 19/20 on bowls.
- **Compare** Agentic Data Curation (2612.06252)
- **Limits** Privileged poses and matched scenes were required, limiting estimates of cost per usable demonstration beyond two stacking tasks.
- **Source location** §§III-B–E, IV-D, V, Table III
- **Next check** Include expert and checker construction in accepted demonstration cost.

### [Kairos 3.2](https://arxiv.org/html/2612.00978v1#S5.T8) · A · L2

Here the same executor is measured with and without a supervisor. Versal separately asks what a planner gains from adding an executor. The two contrasts answer different questions.

- **Evidence** Keeping the Kairos 3.2 checkpoint fixed on RoboTwin, success rose from 82.8% alone to 90.6% with Judgment-in-the-Loop. Adding model forecasts for candidate selection reached 91.3%. The last change was 0.5 points on clean and 1.0 on randomized scenes.
- **Compare** Judgment-in-the-Loop (2611.30188)
- **Limits** The mean weights the two settings equally. No per-start outcomes or uncertainty accompany the small selection gain. A runtime choice cannot demonstrate improvement across deployments.
- **Source location** §5.2 and §5.3, Tables 6 and 8
- **Next check** Run planner-only, executor-only and hybrid modes on the same starts, with an equal elapsed-time budget and an intervention log.

### [BypassBench](https://arxiv.org/html/2612.01192v1#S3.T2) · A · L2

Neutral mentions control for the effect of naming a restricted object. An apparent response to a direct ban can disappear when descriptions conflict.

- **Evidence** In 648 matched WidowX scene groups, replacing a neutral mention with a ban changed early restricted-object selection by GR00T N1.7 with NegaAlign from 50.0% to 30.9% on direct requests. When another name carried three restricted-object attributes, it changed from 50.2% to 50.8%.
- **Compare** The Vase Test (2612.17223)
- **Limits** Selection at step 20 uses gripper proximity. The authors reimplemented NegaAlign and ran each configuration once per condition on one simulated arm.
- **Source location** §§3.1–4.1, Table 2, Apps A–C, Tables B and L, §5
- **Next check** Keep direct, conflicting and valid descriptions separate. Score every forbidden contact and successful permitted completion alongside early approach.

### [GigaEvo](https://arxiv.org/html/2612.02290v2#S4.SS2.SSS0.Px2.p1.1) · A · L2

Changing starts in familiar kitchens costs 35 successes in 90 trials, making independent reset tests essential for program acceptance.

- **Evidence** Frozen controllers evolved from rollout feedback fell from 86/90 development successes to 51/90 after fresh resets in familiar kitchens and 43/90 in new kitchens on nine atomic RoboCasa365 tasks.
- **Compare** ASPIRE (2607.00272)
- **Limits** Eight of nine new-kitchen batches had influenced finalist selection, making the drop on familiar-layout resets the cleaner warning.
- **Source location** §§3.3–3.4, 4.2, Table 2
- **Next check** Freeze the result. Test old and unseen tasks in fresh sessions.

### [Policy audit](https://arxiv.org/html/2612.02930v1#S6.SS0.SSS0.Px4.p1.1) · A · L2

Audits privileged inputs to successful programs and checks whether results survive with deployable observations.

- **Evidence** Across 83 model–task configurations on four simulated tasks, privileged access beat retries 443 to 135 on discordant scenes but only 23 to 16 by configuration, with sign-test p=0.34.
- **Compare** RSIJudge (2611.08318)
- **Limits** A magnitude-sensitive paired test still gave p=0.01, but 30 scenes sharing one program cannot serve as 30 independent generations.
- **Source location** §§3, 6, Fig. 5, §9
- **Next check** Replay with sensor inputs and inspect timeouts and final frames.

### [ActiveMoMa](https://arxiv.org/html/2612.03729v1#S4.SS4.p2.1) · A · L2

Snapshots allow recovery options to be tested before turning them into labels.

- **Evidence** Snapshots at failure allow recovery candidates to be executed before teaching. More verified labels raised scores from 36.6% to 49.0% on three hard tasks.
- **Compare** PCW (2611.36808)
- **Limits** The median was ten candidates per state. A failed search cannot prove impossibility.
- **Source location** §3, Table 1, §5
- **Next check** Expand the candidate set and count changed recoverability labels.

### [SimSure](https://arxiv.org/html/2612.04156v1#S4.T3) · A · L2

A verified asset may still be too wide, heavy or stiff for a particular gripper. Sampling by measured limits ties scene generation to demonstration yield and policy performance.

- **Evidence** On SimSure assets, matching measured interactions to robot capabilities instead of sampling by category raised pick-and-place demonstrations from 2,758 to 3,957 per 6,000 expert attempts. Policy success rose from 23% to 45% on pick and place, 9% to 18% on tabletop opening and 4% to 11% on mobile opening.
- **Compare** Artisan (2610.13947)
- **Limits** Equal collection budgets generated unequal training sets. Each policy ran ten episodes per held-out object over 30 objects in simulation. Tabletop opening requires just 15% travel, and the best policy fully opened only 7%.
- **Source location** §§3–4.3, Tables 1, 3, Supplement S8
- **Next check** Fix both object count and demonstration count within the same source. Include marginally feasible items and test on hardware.

### [DexScale](https://arxiv.org/html/2612.04162v2#S5.SS1.p2.1) · A · L2

Live edits turn a fixed RL job into an ongoing experiment that needs comparable checkpoints.

- **Evidence** Keeping simulation live for reward edits cut submission-to-first-logged-update time from 423 seconds on restart to 28 seconds across 16,384 Kuka–Allegro environments on four GPUs.
- **Compare** HARBOR (2606.08610)
- **Limits** Buffered samples kept old rewards and timing excluded node allocation, so learning effects of mixing reward versions still need checking.
- **Source location** §§III-D, V-A, Fig. 2
- **Next check** Fork from one checkpoint and track restart cost, valid samples and quality.

### [MXI SimWorld](https://arxiv.org/html/2612.04911v3#S4.SS3) · A · L2

A reconstructed world tests nine offsets to a proposed action. Fresh scenes reveal when state estimation prevents any comparison.

- **Evidence** Two development layouts were rescued from matched states. In ten fresh layouts the search improved one score from 10 to 100, tied four and aborted five times. In the controlled 288-case test both geometry baselines also reached 288 of 288.
- **Compare** RehearseBot (2612.24939)
- **Limits** The fixed physics assumptions and known robot restrict transfer. A full-system RoboTwin score cannot isolate search quality.
- **Source location** §§3.1–4.5, Tables 3–4, 6 and 8–9, Apps. A and C
- **Next check** Include reconstruction aborts in the denominator and compare search with a cheap geometry check at equal cost.

### [Hill climbing](https://arxiv.org/html/2612.05579v1#S4.T3.6.4) · A · L2

Brief takeovers rescue tasks cheaply, yet a separate fixed-count demonstration substitution fails to improve student performance.

- **Evidence** Replaying a failed prefix, editing one action chunk and resuming the policy raised success on 200 RoboCasa episodes from 58% to 78.5% versus 79% for takeover, costing 212 versus 1,119 seconds per failure.
- **Compare** RAX (2610.22496)
- **Limits** Search recovery did not guarantee learning gains, as replacing 25 of 50 LIBERO-Plus demos with takeovers moved three-seed mean success from 59.3% to 57.3%.
- **Source location** §§3–4, 5.2, Fig. 2, Tables 2–3
- **Next check** Execute alternatives from matched states and verify predicted rankings.

### [LoopEngine](https://arxiv.org/html/2612.06147v1#S4.T2) · A · L2

Repeated deployment updates a policy using successful and failed attempts on matched layouts. The learning procedure stays fixed.

- **Evidence** Ten rounds of 40,000 RoboTwin rollouts each across 50 tasks yielded 89.34% for π₀.₅ versus 85.57% for equal-budget success reuse. On four physical PiPER tasks with new placements the multitask policy went from 44 to 57 passes out of 80.
- **Compare** CoEvoDAgger (2612.13474)
- **Limits** PiPER updates used manually reset nominal layouts and human labels. These results do not establish that the agent can improve the learning algorithm itself.
- **Source location** §§3–4, Table 2, Fig. 6, App. D Tables 9–11
- **Next check** Preserve attempt groups and compare credit rules with distinct training and test starts.

### [BennuFork](https://arxiv.org/html/2612.07080v2#S7.F11) · A · L2

Parallel development yields model-free programs. Repeatability of the same program matters for branch selection.

- **Evidence** With reserved layouts and interleaved controls, the same insertion program on identical hardware and three identically ordered layouts scored batch means of 10, 43, 100 and 10 on four runs.
- **Compare** RLE-Bench (2609.34210)
- **Limits** Even a same-day baseline shifted from 3/4 to 0/4, and interleaving reserved layouts leaves rare failures and unseen activities unresolved.
- **Source location** §§3.2–3.3, 7.2, Figs. 11–12, §8
- **Next check** Interleave old and new programs on sealed layouts and report batch variance.

### [EmbRSI-Bench](https://arxiv.org/html/2612.08379v1#S5.T3.2.4) · A · L2

Budgeted transfer tests and frozen-plan replay separate reusable plans from missing execution conditions.

- **Evidence** Matched continuations and improver transplants raised later passes from 684/1676 to 837/1676 with late scripted improvers but increased old-skill losses from 306/1536 to 435/1536.
- **Compare** RoboRSIBench (2612.25122)
- **Limits** Model donors never committed a new improver, leaving learned improvement of the update process unestablished.
- **Source location** §§2.2, 3.1, 3.3, 5.2, Table 3, §6
- **Next check** Match verifier calls with a static repair baseline before physical regression.

### [Replay Consistency](https://arxiv.org/html/2612.08489v1#S5.F3) · A · L2

Replay inferred actions in short windows with learned forward dynamics. Check the predicted robot state against the video.

- **Evidence** Across three RoboCasa365 tasks with 20 demonstrations each and 50 tests per seed for five seeds, success averaged 51% with original data, 41% with all 50 synthetic additions, 67% with 25 selected by state replay and 41% with pixel checks.
- **Compare** Demonstration repair (2612.36489)
- **Limits** Generation uses the test object positions. Robot-state consistency can miss object physics and instruction errors.
- **Source location** §§4.1–4.2, 5.1–5.4, 6, Figs. 3 and 6
- **Next check** Audit actions, contacts and intent separately on new object positions.

### [Code as DAgger](https://arxiv.org/html/2612.10332v1#S4.T3) · A · L2

Reusable perturbation and correction programs generate labels on states a student actually visits.

- **Evidence** Freezing a recovery program validated on nominal and disturbed runs and adding 1,000 simulated corrections to 100 physical demos per task raised mean block and bowl stacking success from 52% to 70% over 25 matched starts each.
- **Compare** CoEvoDAgger (2612.13474)
- **Limits** Data volume increased and simulated recovery tests reused agent-defined error types, leaving transfer to novel failures unresolved.
- **Source location** §§3.2–3.4, 4.3, 4.6, Tables 2–3
- **Next check** Match dataset size and test natural errors.

### [Anydev-Auto](https://arxiv.org/html/2612.10445v2#S4.F3) · A · L2

Separate coding agents that optimize robot inference from agents that update the verification process. Measure each kernel change in the full model.

- **Evidence** Claude Code with Opus 5.5 started from one FlashRT snapshot on Jetson AGX Thor. LingBot-VA model cycles took 2976.67 ms unguided, 2588.36 ms with early checks and 1313.80 ms with revised checks. A separate fusion removed 4,320 kernel launches yet added 257 ms per cycle.
- **Compare** Who Improves the Robot? (2610.18842)
- **Limits** Engineers revised the verifier through 19 versions for the speed comparison. An agent-written rule corrected two omissions and preserved six valid decisions in offline replay with human approval. The 920.9 ms result is from another experiment.
- **Source location** §§1, 3.2–3.4, 4.1–4.4, Fig. 3, Table 5, App. B
- **Next check** Freeze acceptance criteria and match development budgets, then compare runtime speed and closed-loop regressions on unseen models.

### [RoboCodeVerse](https://arxiv.org/html/2612.10470v3#S4.T1) · A · L2

On 60 qualified assets the verifier caught all four severe defect types in every test, yet flagged only 31.7% of fused hulls and rejected 11.7% of unchanged copies. A positive control is essential when testing defects.

- **Evidence** With 200 shared kitchen briefs, verified deliveries rose from 7.5% to 51.0%. Training on each arm’s full output yielded 47.6% versus 51.9% over 279 kitchen tasks, a 4.3-point gain with a 95% interval of 0.2 to 8.5.
- **Compare** RoboSimReady (2612.00957)
- **Limits** The intervention bundles tools, physics rules, reports and structural review. Isaac Sim passed 95.1% of 528 interactions that already passed in MuJoCo. This conditional comparison has no hardware arm.
- **Source location** §§3.4 and 4.2, Table 1, Appendices B.4–5 and F.13–14
- **Next check** Repeat tests on unchanged copies and isolate the effect of each feedback component on downstream policy learning.

### [The Illusion of Success](https://arxiv.org/html/2612.10781v1#S4.T1) · A · L2

A long stationary segment can teach a policy to keep waiting even when two demonstrations have equal duration.

- **Evidence** On LIBERO-Goal with π₀.₅ under Std500, uniformly slowing to twice the duration gave 46.2%, inserting stalls gave 4.4% and trimming them gave 57.8%. The separate FR3 test with GR00T N1.7 went from 7/40 to 16/40.
- **Compare** CodeMotion (2612.32134)
- **Limits** The hardware arm tests stall trimming only. Some tasks require intentional waiting.
- **Source location** §§IV-A, V-A, V-D, Tables I–III
- **Next check** Separate waits for external events from unintended stalls at a fixed execution horizon.

### [Kinex](https://arxiv.org/html/2612.12448v1#S5.SS3.SSS0.Px3.p1.1) · A · L2

One frozen library of utilities and instructions improves four new executors, supporting independent tests of reusable experience.

- **Evidence** All four new models benefit from a frozen Opus library. Astra moves from 41% to 82% on RoboCasa. In separate YAM stacking tests both modes finish 3/3, with elapsed time falling from 217.0 to 69.3 seconds for the standalone program.
- **Compare** R²SI (2612.11024)
- **Limits** Motion time rose from 42.6 to 69.3 s, pointing to avoided inference delays, and three layouts offer limited reliability evidence.
- **Source location** §§3.3, 5.2–5.4, Figs. 8, 11, 14, Table 2, App. E.1
- **Next check** Freeze the result. Test old and unseen tasks in fresh sessions.

### [Asynchronous execution energy](https://arxiv.org/html/2612.12567v1#S4.T1) · A · L2

Preregistered hardware pairs show equal completion counts, with timeout energy complicating claims of asynchronous savings.

- **Evidence** A Jetson Thor drove an SO101 with π₀.₅ at a 50 ms action period. Blocking and asynchronous execution each completed 204 of 246 paired pick-and-place attempts in a preregistered study. The typical paired difference was −144.3 J. The total energy ratio was 0.923 with a 95% interval of 0.815–1.039.
- **Compare** StreamRUA (2612.26902)
- **Limits** Compute input only. The 41 and 42 timeouts used 43% and 51% of energy respectively. This task leaves mean savings unresolved.
- **Source location** §§II–V, Study 3, Tables I–II, Fig. 3
- **Next check** Charge timeouts to the cost per completion and measure the full robot including motors separately.

### [PreFlight](https://arxiv.org/html/2612.12919v1#S4.SS4.SSS0.Px1.p1.1) · A · L2

Intervention gains need a baseline for variability under plain reruns.

- **Evidence** An agent guides frozen action sampling with scoped spatial targets. On 96 RoboCasa365 seeds the single-round net gain was one success, within the −10 to +6 spread between five native rounds.
- **Compare** Smoke Before Fire (2612.24820)
- **Limits** Six resamples yielded a hindsight success on 10/16 selected native failure states. The system lacks an online verifier to pick those trajectories.
- **Source location** §§3, 4.4–4.5
- **Next check** Repeat both arms and estimate uncertainty in the paired difference.

### [Robota-RSI](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1) · A · L2

Library merges repair and break prior cases. This development-set result complements stronger held-out tests of retention.

- **Evidence** After harness consolidation, Opus 5.5 repaired 67 failures and lost 30 successes across 340 matched development episodes.
- **Compare** ASPIRE (2607.00272)
- **Limits** The 38.5% to 49.4% rise is on development layouts. Random generalization regressed.
- **Source location** §§2, 4.2, Table 2
- **Next check** Run successive libraries from identical handoff states at matched cost.

### [CoEvoDAgger](https://arxiv.org/html/2612.13474v1#S3.T2.8.1.3) · A · L2

A common failure prefix makes both correction and return of control testable teaching steps.

- **Evidence** Comparing branches from one snapshot and handing back after local repair gave the standalone student 45.3% OOD success versus 41.0% for full takeover and 34.5% initially across eight RoboCasa365 tasks with 60 new traces and 50 OOD trials each over two rounds.
- **Compare** Code as DAgger (2612.10332)
- **Limits** Exact replay misses hardware-only failures, and evaluation covered just one student architecture and two rounds.
- **Source location** §§III-B–E, IV-B, V, Table II
- **Next check** Change the student and measure coverage of natural faults.

### [SimNet++](https://arxiv.org/html/2612.13621v1#S5.T5) · A · L2

Closer geometric alignment can make a scene less stable. Physical repair changes what the simulator can run.

- **Evidence** From draft through alignment to the full pipeline, scan error changed from 1.00 to 0.82 to 1.06 cm. Bodies stable after ten seconds were 44.8%, 41.9% and 80.5%. Penetrating pairs per scene fell from 23.6 to 6.6.
- **Compare** RoboSimReady (2612.00957)
- **Limits** Table 5 does not state a separate scene count. Two policy demonstrations cannot establish success across the 1,006 scenes.
- **Source location** §5.2 Table 5, §5.3 and Tables 2–4
- **Next check** Measure contact errors and policy ranking before and after repair on held-out scenes.

### [CaP-Safe](https://arxiv.org/html/2612.13899v1#S5.SS2.p2.1) · A · L2

Even demonstrations that pass a goal check can transmit a programming flaw to the student.

- **Evidence** Two packing programs differing by one repaired rule each supplied 200 completed demos to SmolVLA, with task score rising from 0.82 to 0.90 and safety from 0.58 to 0.95 over 20 clean deployments per variant.
- **Compare** RSIJudge (2611.08318)
- **Limits** This single-task comparison shows completion-only filtering can propagate defects, with safety measured by the fraction of protected items kept compliant throughout.
- **Source location** §§3.3, 5.2, App. C.2, Fig. 8, Table 9
- **Next check** Compare process checks with matched scenes and dataset size.

### [PACE](https://arxiv.org/html/2612.14682v1#S5.SS3.p1.1) · A · L2

Counterfactual layout swaps can expose shortcuts hidden by training loss.

- **Evidence** On four LIBERO-Spatial tasks a distilled policy approached the instructed bowl first in 100/100 trials but 0/100 after a layout swap, and paired checks exposed a separate update gaining and losing 15 of 200 episodes each.
- **Compare** RLE-Bench (2609.34210)
- **Limits** Identical weights and seeds still flipped 24/150 old outcomes, motivating a noise baseline for counterfactual probes before physical deployment.
- **Source location** §§III-A, IV-B–C, V-C–E
- **Next check** Rerun unchanged weights to calibrate the paired difference.

### [RoboExam](https://arxiv.org/html/2612.15228v1#S5.SS4.SSS0.Px3.p1.1) · A · L2

Substituting future information at a matched decision point reveals when even accurate predictions fail to enable repair.

- **Evidence** Replaying fixed states and plans at 200 decision points across 21 tasks, the agent attained 130 local goals without previews and 136 with simulator ground-truth video.
- **Compare** 123 Rounds (2609.31760)
- **Limits** Privileged search found repairs for 21 hard cases. With three repeats each, ground-truth video still yielded just 1/63 successes, exposing a correction bottleneck.
- **Source location** §§4, 5.4, Table 2, App. E.2
- **Next check** Swap predictor, planner and executor independently and rerun full tasks.

### [Robot Daily Exam](https://arxiv.org/html/2612.15352v1#A2.T7.4.1.4) · A · L2

Tasks share consequences within a day. Restricted overnight persistence separates recovery from longer-term learning.

- **Evidence** With daily scene resets and persistent files, simulated users disagreed with an independent physical verifier on 410 of 960 workdays and overestimated completion on 314.
- **Compare** RoboRSIBench (2612.25122)
- **Limits** Strong rank agreement across eight models masks daily errors from partial views, and the bias on physical robots is unknown.
- **Source location** §§3.4–3.5, 6.3, 7, Appendix B, Table 7
- **Next check** Reset files, dialogue and world state separately to identify what carries over.

### [ALTER](https://arxiv.org/html/2612.16706v1#S4.T2.2.4) · A · L2

Four weight edits reveal the cost of retention for new tasks that the best edit obscures.

- **Evidence** Editing π₀.₅’s LoRA update after learning a LIBERO-PRO spatial swap yielded 91.4% old-task success across four sessions versus 24.5% for two LoRA seeds under 600 held-out episodes per method.
- **Compare** Patch, Don’t Retrain (2612.10458)
- **Limits** New-task success fell from 72.7% to 54.3% on average, with 70.7% confined to the best editing session.
- **Source location** §§III-B–C, IV-A–C, Table II
- **Next check** Freeze edits and retest both old and new tasks.

### [PyRUA-Coder 1.0](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1) · A · L2

Keeping reasoning annotations on matched trajectories informs labeling choices. The contribution of code as an action interface remains open.

- **Evidence** Two SFT runs used identical Python from 2,048 teacher traces. Keeping residual reasoning annotations added 6.6 points on RoboTwin 2.0 and 12.1 on RoboLab-120.
- **Compare** PEAR (2611.18562)
- **Limits** In-domain changes were about one point. This isolates annotations, not code versus poses.
- **Source location** §4.2, Fig. 6, Table 4, §4.3
- **Next check** Match perception and reasoning annotations before comparing poses with programs.

### [ReCaP](https://arxiv.org/html/2612.17848v1#S5.SS2.p2.1) · A · L2

Paired faults distinguish restarting from mid-task handback, which depends on explicit phase interfaces.

- **Evidence** With phase-conditioned single faults and matched clean starts, resumable code and an explicit hand-back instruction returned 80% of summonses to a named intermediate phase.
- **Compare** PCW (2611.36808)
- **Limits** With the instruction alone 64% restarted from scratch, limiting attribution to prompting alone.
- **Source location** §III-A, §IV, §V-B, Fig. 4
- **Next check** Compare continuation with intervention at a saved failure state.

### [Recovery practice](https://arxiv.org/html/2612.18043v1#S4.SS2.SSS0.Px4.p1.1) · A · L2

Recovery policies and practice distributions evolve together to target current weaknesses.

- **Evidence** Matching simulation models to deployment failures and revising recovery practice with a fixed assembly program raised simulated success from 45.0% to 71.7% in three rounds on six tasks with 50 held-out starts each.
- **Compare** Code as DAgger (2612.10332)
- **Limits** Generator effectiveness was measured only on gear meshing, and dropped parts requiring a fresh grasp can exceed the recovery program’s scope.
- **Source location** §§3.3–3.5, 4.2–4.4, Fig. 4, Tables 1–2
- **Next check** Retest previous failures to measure forgetting after practice.

### [Observation timing](https://arxiv.org/html/2612.18240v2#S3.p1.1) · A · L2

Choosing the right direction may still destroy the last viable recovery path.

- **Evidence** Exhaustive continuation from simulator snapshots found 50 of 54 initial insertion commands across three models chose the right side but only 30 retained a winning path.
- **Compare** StreamingRUA (zenodo-25306657)
- **Limits** The audit assumes deterministic restoration, a finite action menu and a fixed horizon, so losing all listed paths does not imply physical irreversibility.
- **Source location** §§2–3, Figs. 2–3, §7
- **Next check** Vary the action set and delays and retest reachability.

### [DemoEvo](https://arxiv.org/html/2612.19550v2#S6.SS2.SSS0.Px3.p1.1) · A · L2

Replacing oracle poses under frozen logic exposes a vision gap that targeted rewriting only partly recovers.

- **Evidence** Evolving an Ethernet insertion program from one demo solved 48/50 shifted layouts with true poses, 19/50 after a direct vision swap and 91/150 after vision-guided revision over three repeats of those layouts.
- **Compare** Demo2Skill (2611.39453)
- **Limits** One development run per task allowed measurement of perception substitution costs but left development variance unknown.
- **Source location** §§4.2–4.4, 6.2, 7, Table 1
- **Next check** Test with interactions withheld from reconstruction.

### [CAESR-Bench](https://arxiv.org/html/2612.19738v1#S4.T1) · A · L2

Simulation tasks exclude six public demonstrations from scoring. Six ordinary and six challenging controls test response against withheld values, emphasizing the worst quarter of observation units.

- **Evidence** Eleven agents each attempted 60 tasks twice under a one-hour development budget. GPT-6 Astra scored 76.36 for reconstruction, 57.52 for simulation, 65.90 for control and 72.05 for diagnosis.
- **Compare** Agentic Real2Sim (2607.19190)
- **Limits** Categories use different tasks and scores. Their difference cannot measure degradation of a single replica. Some controls or preparation videos are visible in development.
- **Source location** §§3.1–3.5, Table 1 and §6
- **Next check** Measure reconstruction and response on the same scenes, then repeat independent builds to estimate development variance.

### [AGenCode](https://arxiv.org/html/2612.20951v1#S5.SS1.p2.1) · A · L2

Frozen code beats closed-loop PPO with matched observations and training instances, warranting both routes in skill development trials.

- **Evidence** Refining low-level grasp code from failures and finger kinematics yielded 98.95% success over 18,200 held-out simulated instances versus 96.92% for closed-loop PPO with matched observations and training instances.
- **Compare** EmbodiedSWE (2609.27308)
- **Limits** Physical grasping allowed three attempts per object to reach 48/50, and the separate humanoid controller required full simulator state.
- **Source location** §§IV-A–B, V-A, V-E, VI, Table II
- **Next check** Freeze the program and vary initial states.

### [OPAL for VLA](https://arxiv.org/pdf/2612.22083v1#page=9) · A · L2

Compare live optimizer edits to a tuned fixed recipe. A single offline sweep can win at the same update count.

- **Evidence** For π₀.₅ LoRA post-training at 6,000 updates and 500 paired evaluation episodes per suite, default-start OPAL trailed the learning rate selected on one Spatial seed by 14.8–34.8 points across four LIBERO suites.
- **Compare** CHEF (2612.33472)
- **Limits** One policy and one simulator benchmark. Four extra signals closed the gap only on their development seed. Equal updates do not equalize search cost.
- **Source location** §§3–5, 9, Table 3, pp. 5–11, 20
- **Next check** Match total tuning cost, vary policy and budget, and separate development probes from final tests.

### [Planner context](https://arxiv.org/pdf/2612.23105v1#page=12) · A · L2

Changing planner context on identical demonstrations benefits some students, with uneven results across suites.

- **Evidence** Keeping action demonstrations fixed, training on planner text instead of simulator truth raised success with the 9B planner from 15.4% to 52% for π₀.₅ and 1.4% to 25.1% for GR00T over seven RoboMME tasks and 350 episodes per condition.
- **Compare** PAT (2612.04896)
- **Limits** RoboCasa365 showed no clear gain over instructions alone. Test persistence across planner families and regressions from erroneous memory.
- **Source location** §§4–5, Tables 3, 4a, 36
- **Next check** Hold traces and updates fixed and swap the planner.

### [SCALPEL](https://arxiv.org/html/2612.23648v1#S4.SS3.SSS0.Px2.p1.1) · A · L2

Local tests save development time. Full regression still catches misses.

- **Evidence** Rebuilding prefixes and checking entry states for local patches cut refinement from 248.7 to 178.6 minutes versus free editing with full tests on ten RoboDojo tasks, lifting success from 45.7% to 47.9%.
- **Compare** 123 Rounds (2609.31760)
- **Limits** Full audits rejected 3% of local passes, and node editing alone with full tests reduced success to 33.7%.
- **Source location** §§3.1–3.3, 4.3, Table 3
- **Next check** Compare local and staged testing at equal debugging time.

### [INVAR](https://arxiv.org/html/2612.23888v1#S4.T1) · A · L2

One simulated state can teach which changes in appearance to ignore. A frozen encoder carries that lesson to policies trained on clean images.

- **Evidence** A clean teacher and randomized student share simulator state across 6,295,988 image pairs. On bottle placement, INVAR and CAIP with DR both scored 54% under simulated visual randomization, yet reached 83% and 46% on hardware (24 trials per method).
- **Compare** PyRUA-DataFarm (2611.05320)
- **Limits** The grasp pretraining pool includes failures. Each task still needs successful demonstrations for a new behavior-cloning head. Physical parameter mismatch and downstream RL remain open.
- **Source location** §§3–5, Tables 1, 5–7, 13, Appendices A and B.2
- **Next check** Freeze the action data. Compare paired rerendering with independent augmentation on unseen hardware, then separately perturb the dynamics.

### [UW-Evolve](https://arxiv.org/html/2612.23990v1#S3.T3.5.1) · A · L2

Ablating changes to the improver separates recursive gains from ordinary harness edits.

- **Evidence** Failure-guided harness edits with verification yielded 57.8% Sonnet 5.5 boat-following success versus 45.0% without the gate on 60 held-out U0env episodes over three seeds.
- **Compare** Robota-RSI (2612.13193)
- **Limits** Removing the self-revision layer did not reduce accuracy and just two of eighteen proposed evolver revisions were adopted, leaving recursive gains unproven.
- **Source location** §§3.3, 4.1, 4.3, Table 3, Fig. 4c
- **Next check** Track accepted improver changes across independent campaigns.

### [Online grading](https://arxiv.org/html/2612.24607v1#S4.T8) · A · L2

An online judge depends on which frames it receives. Measure frequency alongside accuracy.

- **Evidence** With two consecutive RGB confirmations on 50 unseen real-time RoboDyna LoadTrain seeds, reducing Glancer from 10 Hz to 1 Hz cut successes from 41 to 6 versus 37 for a timer.
- **Compare** Fast monitoring (2612.26338)
- **Limits** Detection and recovery need separate measures, as only 22 of 38 alarmed Restack episodes recovered even with pauses allowed.
- **Source location** §§3.1, 4.5, Tables 7–8, §5
- **Next check** Sweep sampling frequency and actuation delay at matched seeds.

### [PokeBot](https://arxiv.org/html/2612.25144v1#A4.T2) · A · L2

Replaying the same input force tests the response of a fitted object. Separating contact from coasting reveals when measuring force helps.

- **Evidence** Across 404 leave-one-poke-out tests on 35 objects and parts, measured-force fitting yielded a median motion error of 20.4 mm. Hiding force during fitting gave 75.2 mm. In 28 UR5 strikes replayed from the measured release state, PokeBot’s free-slide error was 13.9 mm, compared with 6.3–17.4 mm from photo-based models.
- **Compare** RoboRAS (2612.12589)
- **Limits** The held-out interaction is on a previously fitted object. All fits replay measured forces at evaluation. The free-slide comparison excludes impact prediction. The contact model omits rolling, tipping and stick-slip.
- **Source location** §§3.3–4 and 6–7, Fig. 14, Tables 1–2 and 4, Appendices C–D
- **Next check** Evaluate each twin during sustained contact and after release. Test whether improved motion prediction changes a held-out policy choice.

### [SkillGEM](https://arxiv.org/html/2612.25417v1#S4.SS2.SSS0.Px2.p1.1) · A · L2

Freezing skills learned on one garment and testing seven unseen garments provides a physical comparison for cross-object reuse.

- **Evidence** Mining unintended action effects from failures on one garment and freezing the skills yielded 98/105 physical unfolding successes on seven unseen garments versus 55/105 zero-shot.
- **Compare** RoboEden (2612.08837)
- **Limits** Minor wrinkles counted as success, and separating failure memory from effect mining used only five trials per variant on the source garment.
- **Source location** §§3.3–3.4, 4.2, 4.4, Fig. 8, Table 1
- **Next check** Freeze the result. Test old and unseen tasks in fresh sessions.

### [RoboQuiz 1.0](https://arxiv.org/html/2612.25717v1#S5.T12.9.12) · A · L2

A shared interface improves held-out tasks for all three development executors, supporting independent interface tests.

- **Evidence** Astra revised a shared control interface from three executors’ traces, raising Sol, DeepSeek and MiniMax success from 32%, 12% and 12% to 44%, 32% and 24% on 25 cases each across five held-out tasks.
- **Compare** X-Harness (2611.34778)
- **Limits** The fourth revision’s grasp macro regressed all three on development cases, so the fifth branched from the third.
- **Source location** §§5.1–5.3, Table 12
- **Next check** Match starts, scoring and attempts.

### [LIBERO-Belt](https://arxiv.org/html/2612.25945v1#A7.T1) · A · L2

At fixed latency, chunk length changes last-action repetition, making queue depletion essential to policy comparisons.

- **Evidence** With 320 ms fixed delay across six belt suites and 60 episodes per task, changing πΔ from 10 to 25 actions cut hold-last steps from 73.4% to zero and raised success from 31.9% to 77.5%.
- **Compare** LIBERO-Dynamic (2610.24579)
- **Limits** One sweep with a free first inference and fixed delays in 40 ms bins excludes sensing and network jitter. Real hardware used a different setup and training.
- **Source location** §§3.2–3.4, 5.2, 5.5, 5.7, Tables C1, G1, Fig. 4
- **Next check** Freeze the controller and compare stale actions, queue exhaustion and multi-item success on matched arrivals and delay traces.

### [Narcissus](https://arxiv.org/html/2612.26114v1#S4.T4.2.3) · A · L2

Video reconstruction, action replay and contact calibration test whether the replica guides later manipulation.

- **Evidence** Staged contact and hardware calibration combined failure-state debugging with full-horizon tests, and both alternative twins placed 35 tiles in simulation yet failed all three physical runs each, while frozen Narcissus filled 99/99 cells across five further unseen layouts.
- **Compare** RoboSimReady (2612.00957)
- **Limits** Cat served as the calibration anchor with just one post-freeze trial, and changes to safeguards and recovery prevent isolating calibration.
- **Source location** §§2.1, 2.5, 4.5–4.6, Tables 4–5
- **Next check** Vary objects and friction while separating timing calibration from geometry.

### [StreamRUA](https://arxiv.org/html/2612.26902v2#S4.T5) · A · L2

The revision expands cross-simulator and bimanual tests. Matching reasoning effort separates local supervision from streaming dispatch.

- **Evidence** Across ten LIBERO-PRO overrides at low effort, blocking without a watchdog, blocking with it, and streaming took 8.09, 1.17 and 1.26 seconds to first corrected motion and solved six, seven and seven tasks. Streaming with reasoning off took 0.41 s and solved six.
- **Compare** Tripwire (2611.27182)
- **Limits** Simulation only. The fastest figure also changes reasoning effort. RoboDojo used one layout per task and reference timing endpoints differ.
- **Source location** v2 §§3–5, Tables 3–6, App. A Table 9
- **Next check** Match reasoning effort, supervision and disturbance time and measure effective commands.

### [ToyBlocks](https://arxiv.org/html/2612.27334v1#A9.T17.3.3) · A · L2

Explicit hypotheses aid skill documentation under a fixed budget, with little advantage when task examples are absent.

- **Evidence** With a $25 experimentation budget and 49 in-distribution examples, requiring hypotheses and success criteria before revising skill descriptions lifted a fresh agent from 51 to 72 successes over 114 stacking starts. Expert descriptions yielded 41.
- **Compare** Skills and curriculum (2611.09030)
- **Limits** Without examples the two protocols scored 36 and 37 successes. Failures were scripted, so test whether task examples remain necessary with learned-policy failures.
- **Source location** §9.3, Fig. 15, App. I.4, Table 17
- **Next check** Repeat development on natural failures and cross examples with experiment design.

### [COHERE](https://arxiv.org/html/2612.27471v2#S4.SS1.p1.1) · A · L2

A dedicated resetter lets physical workstations gather experience across unattended episodes.

- **Evidence** Alternating execution and reset planners with asynchronous updates sustained five bimanual stations for 311 unattended episodes over 200.6 robot-hours, and fresh agents solved 2/10 versus 10/10 tasks with seed versus evolved libraries.
- **Compare** ENPIRE (2606.19980)
- **Limits** Counts refer to tasks, individual effects of 137 accepted changes were unresolved, and tests used predefined tabletop tasks with parallel jaws.
- **Source location** §§III-C–E, IV-A–B, V, Fig. 2
- **Next check** Use an independent judge and count failed resets and human assists.

### [Ego2Robot](https://arxiv.org/html/2612.28251v1#S4.SS6.p3.1) · A · L2

Corrected demonstrations improve valid completion, while further scaling reduces endpoint error without raising valid passes.

- **Evidence** Object-frame planning and contact checks exposed 114/750 goal hits but no valid completions from one raw demo across five tasks, three seeds and 50 unseen starts each, versus 296/750 and 499/750 valid completions from one and ten corrected demos.
- **Compare** PyRUA-DataFarm (2611.05320)
- **Limits** With 25 demos terminal error fell further to 0.025 m while valid completions slipped to 486/750, all measured in MuJoCo.
- **Source location** §§3.2, 4.6–4.7, Table 3
- **Next check** Match the learner and training cost on a held-out test.

### [RAC-Nav](https://arxiv.org/pdf/2612.28726v1#page=19) · A · L2

Real-time navigation needs arrival, avoidance and compliance metrics. Asynchrony alone does not establish safe arrival.

- **Evidence** With Astra and runtime fixed across 64 paired moderate-crowd episodes, safe arrival was 17.2% with simulation paused during inference, 6.3% with real-time waiting, 1.6% with buffering and 32.8% with buffering plus a 10 Hz guard.
- **Compare** RUABench (2612.25287)
- **Limits** Safe arrival excluded robot-initiated contacts only, and disallowing all contact reduced the guarded result to 17.2%.
- **Source location** §§5.2–5.3, Table 4, Fig. 9
- **Next check** Vary pedestrian density, inference delay and local monitoring frequency separately.

### [TENET](https://arxiv.org/html/2612.29296v1#S2.SS4.p9.1) · A · L2

Endpoint checks can hide intermediate regressions. Per-handoff contracts make retention measurable.

- **Evidence** With identical endpoint deployments, enforcing retention at each handoff cut temporary losses from 419 to 7 among 3,770 endpoint-passing assignments for 14B.
- **Compare** 123 Rounds (2609.31760)
- **Limits** Program-library replay tests version selection, not hardware success.
- **Source location** §2.4, Fig. 6
- **Next check** Track temporary regressions at every handoff on new programs and scenes.

### [Phase-Frame-Object](https://arxiv.org/html/2612.29549v1#S7.T8) · A · L2

Hardware records expose rejected outcomes and support rebinding trials, making coverage essential alongside conditional risk.

- **Evidence** Seven physical tasks produced 725 replays. In the 451 target-present cases, the screen accepted 72.2% on average over five overlapping splits. Failure was 4.5% among accepted cases and 29.2% across all cases.
- **Compare** WorldRUA (2612.38306)
- **Limits** This estimates conditional execution risk. It measures neither retrained students nor overall completion after abstention.
- **Source location** §§VI-B, VII-A, VII-E–F, VIII-A, Table VIII
- **Next check** Report abstentions, false rejections and outcomes after replanning.

### [WorldWalker](https://arxiv.org/html/2612.30215v1#A2.T8) · A · L2

Zetta measures concurrent throughput with a fixed policy. WorldWalker lets navigation episodes span policy updates, preserving simulator state, interaction history and workspace files. Groups more than four updates behind are discarded.

- **Evidence** A coding agent observes, moves and writes tools, with terminal success as the sole navigation reward. Synchronous sampling took 42.4 minutes, including 12.5 waiting for the final 1% of episodes. Resuming across updates averaged 11.5 minutes. Mean success across four held-out navigation benchmarks rose from 42.7% for the base model to 83.4% for WorldWalker-122B.
- **Compare** Zetta ζ (2608.16590)
- **Limits** The timing comparison covers sampling alone. The four benchmarks use simulated validation splits. Mixed supervised tuning and closed-loop RL both contribute to the training pipeline, so the accuracy comparison does not isolate scheduling.
- **Source location** §§4.1–4.3, 5.1–5.4, Apps. A.1–A.2, B.4, Tables 1, 4, 8, Fig. 24
- **Next check** Match compute and tasks, measure total time to a fixed held-out success rate and report dropped groups by episode length.

### [LOGIC](https://arxiv.org/html/2612.30258v2#S5.T3) · A · L2

The coding agent generates separate programs for plausible handle locations and hinge directions. A matched search budget isolates the value of these alternatives from repeated sampling.

- **Evidence** Across six simulator-state and three RGB-D tasks, replacing geometric branches with repeated sampling while retaining tuning and evolution cut mean success from 82% to 46%. The separate 18-task RLBench study froze programs and tested 50 held-out starts per seed across five seeds.
- **Compare** CaP-X (2603.22435)
- **Limits** On the 18 tasks, adding evolution raised mean success from 65% to 71% while search grew from about 72k to 172k rollouts per task. Hardware transfer and recovery of the true geometry remain untested.
- **Source location** §§4–5, Tables 1, 3, 9–10, 12–13, Apps. D.3, F.1–F.6
- **Next check** Match rollout and wall-clock budgets and compare adding hypotheses, tuning parameters and revising code.

### [Near-miss judges](https://arxiv.org/html/2612.30279v1#S5.T2.fig1) · A · L2

Even with a fixed success rule, replacing obvious failures with near misses changes how reliably visual judges can select training data.

- **Evidence** For ten LIBERO-Object tasks, the authors estimated a perturbation boundary per demonstration. With corrected labels, seven local judge settings chose one success over two failures 85.4% of the time for gross failures and 53.8% for near misses, retaining 39% of the advantage over random choice.
- **Compare** RSIJudge (2611.08318)
- **Limits** The study reranked fixed simulated pools. Some resets resampled fixtures, so corrected labels sometimes relied on stored final distances. Replays did not confirm the structural-failure result for LIBERO-Long.
- **Source location** §§3–6, 8, Tables 1–2, 27–28, 30, 36, Apps. H, J
- **Next check** Fix scene state, save final states, include perturbed successes and measure reranking and downstream learning on near misses produced by a policy.

### [Executable but Not Composable](https://arxiv.org/html/2612.30380v1#A3.T12) · A · L2

Completed instructions can interfere with skill handoffs. Changing the plan text at a fixed boundary state separates this effect from physical deviations introduced upstream.

- **Evidence** Across 50 restored object-holding states in RoboCasa365 CounterToCabinet, the authors matched the retrained π₀.₅ model, observations and sampling noise. Removing a completed move that required keeping the gripper closed raised mean placement success across three inference seeds from 6.0% to 96.7%.
- **Compare** Boundary-aware policies (2611.32238)
- **Limits** The intervention used one task and a specially retrained model. At seed 42, removing the completed stage yielded 48 successful placements out of 50, but only five of those completed every remaining stage in order.
- **Source location** §§2.3, 3.2, 4.2–4.3, Tables 3, 7–8, App. C.2, Table S12
- **Next check** Use handoff states reached by the upstream policy. Vary completed and future instructions separately and score stage order alongside the final outcome.

### [ManiCycle](https://arxiv.org/html/2612.30834v1#S4.SS2.p2.1) · A · L2

The developer chooses between collecting targeted examples and editing policy weights. Replay tests the immediate change and closed-loop runs test the consequences.

- **Evidence** On 17 LIBERO tasks and 372 common held-out starts, frozen generations scored 64.52%, 79.57% and 84.68%. Adding random demonstrations gave 74.19%.
- **Compare** EDIT v2 (2612.14417)
- **Limits** Targeted examples, tuning and edits changed together. The two rounds do not isolate improvements in the selection procedure.
- **Source location** §§III-D, IV-A–C, Table II, Figs. 2–3
- **Next check** Compare fixed and adaptive choices from the same parent with equal trial budgets.

### [ExecWorld](https://arxiv.org/html/2612.31059v1#S4.T3) · A · L2

Task probes expose Real2Sim defects that survive rendering and static physics checks.

- **Evidence** All 12 hard Video2World subset instances built successfully with vision alone, vision plus physics, and full task feedback. Functional success was 8.3%, 41.7% and 66.7% respectively.
- **Compare** Video2World (2610.04432)
- **Limits** Both worlds and programs could change. Adding task feedback increased scene Chamfer distance from 2.03 to 2.71 cm.
- **Source location** §§2–4, Tables 1–3
- **Next check** Freeze an independent policy and test interactions withheld during reconstruction.

### [Continual RUA](https://arxiv.org/html/2612.31068v1#S4.T2) · A · L2

Separate resets of physics, session and external memory to identify cross-task reuse.

- **Evidence** In three Isaac Sim scenes with five eight-task runs each, shared space and events reduced replies per run from 360.1 to 149.1 but raised distance from 192.17 to 218.46 m at 91.7% completion. Evidence memory reached 99.2% and 139.29 m.
- **Compare** WorldWalker (2612.30215)
- **Limits** Grasp and placement were idealized within 1.5 m. Reply counts do not measure end-to-end time.
- **Source location** §§4.1–4.3, 5, Tables 1–2
- **Next check** Keep the world live, clear session and memory independently, and test unobserved object moves.

### [ResetBot](https://arxiv.org/html/2612.31359v1#S5.SS2.p3.1) · A · L2

Agents can program training starts. Loaded contacts change the cost of learning from those starts.

- **Evidence** Astra reached 50% box-placement training success after 1.38 billion transitions with forceful resets versus 3.07 billion with kinematic resets. Tire rolling reached 98.8% versus 65.0%.
- **Compare** EdgeRunner (2612.29497)
- **Limits** The physical G1 placed boxes in 17/26 trials with motion capture. Direct joint control with forceful resets peaked at 49% in training.
- **Source location** §§IV–VI, Figs. 4, 7
- **Next check** Hold the control interface and budget fixed, then compare skill reachability and hardware transfer.

### [CORES](https://arxiv.org/html/2612.31577v1#S4.SS2) · A · L2

Robot geometry, loads and control response need to agree. CORES generates compatible variations and tells the policy which robot will execute each action.

- **Evidence** From 50 reference arms the authors modeled a design distribution and collected 1.4M simulated demonstrations across about 86,000 generated embodiments. Explicit conditioning improved simulated drawer opening on unseen arms from 46% to 61%. On held-out control rates alone, pick-and-place rose from 38% to 77%.
- **Compare** RDUA (2612.30328)
- **Limits** The ablations are simulated. The hardware policy also trained on MolmoB0T and DROID. The scaling sweep does not report a fixed total demonstration budget. RAX was restricted to simulation exploration.
- **Source location** §§III-A–C and IV-A–C, Figs. 4, 6, 8, author figure data
- **Next check** Cross true and reported specifications independently at fixed data volume. Match action interfaces before attributing differences to planning.

### [VibeArena](https://arxiv.org/html/2612.32424v1#S4.F7.fig1) · A · L2

The generator retains construction rules and changes the order of checks. A fixed controller tests whether the resulting worlds support interaction.

- **Evidence** Five independent runs covered eight rounds on 135 descriptions. In Isaac Gym, opening and retrieval rose from 40.0% to 53.0% on 30 held-out requests with ten matched seeds each. Generation and loading failures counted against each frozen snapshot.
- **Compare** 3DSceneBench (2612.25847)
- **Limits** The controller never changed. Better task execution in generated worlds leaves the value for training new policies untested.
- **Source location** §§3.3, 4.2, 4.4–4.5, Tables 5–6, Apps. A.5, D.5
- **Next check** Train with each generator under matched interaction budgets and evaluate both policies on the same external tasks.

### [Counterfactual recoverability](https://arxiv.org/html/2612.32650v1#S6.T6) · A · L2

A simulator can fork before the goal is known and test which early actions leave several goals feasible.

- **Evidence** On 40 LIBERO-Goal scenes at a 40-tick deadline, worst-goal regret was 0.242 with precomputed choices, 0.492 after seven ticks of decoding and 0.517 for holding. Restoring the preceding actuator command changed 35 of 3,840 test outcomes at 52 ticks.
- **Compare** Observation timing (2612.18240)
- **Limits** The reveal time was known. With decoding charged the learned choice had no significant win over a simple height rule. Even repeat restores can differ.
- **Source location** §§IV–VII, Tables VI, VIII, XI and §V replay audit
- **Next check** Audit simulator, controller, queue and policy state before comparing timed branches.

### [Hidden force regimes](https://arxiv.org/html/2612.32913v1#S5.F5) · A · L2

A visually identical contact task can conceal missing resistance regimes.

- **Evidence** Replacing two of 20 nominal 6 N demonstrations with 18 N examples on a physical extraction task lifted ACT success from 11.1% to 82.2% at 12 N and from zero to 46.7% at 18 N. Three training seeds used 30 tests each per regime.
- **Compare** LATCH (2612.38887)
- **Limits** The forces are motor-side references. Pull durations differ and the separate duration control has one seed.
- **Source location** §§IV, V-B–C, VI, Fig. 5 and Table III
- **Next check** Match time under load and test unseen resistance with overload monitoring.

### [CHEF](https://arxiv.org/html/2612.33472v1#S6.T2) · A · L2

An agent proposes task-specific settings. Loss on prior demonstrations replaces old-task rollouts during selection, while new-task probes still run in simulation.

- **Evidence** Each candidate used 60 development layouts per LIBERO-PRO swap task. Across three tasks, three searches and two retraining seeds, π₀.₅ retained 6 points more than random search with equal proposal counts. The learning difference was +7 points with a 95% interval of −2 to +15.
- **Compare** PACE (2612.14682)
- **Limits** The backbone stayed frozen and prior demonstrations were available. A single recipe distilled from nine selections improved learning by only one point over the base policy on three other tasks.
- **Source location** §§IV–V, VI-A, VI-D, VI-G, Tables II–III
- **Next check** Match compute against a sweep of existing adapter scales and retest on prior tasks excluded from selection.

### [VLM reward judges](https://arxiv.org/html/2612.33811v1#S6.SS2.p2.1) · A · L2

Random judges with matched initial error expose alternative explanations for falling detection rates during reward optimization.

- **Evidence** Across three designed loopholes and 54 judge and penalty settings for OpenVLA, 51 ended with lower detection than early in training and 18 lost over 15 points.
- **Compare** Near-miss judges (2612.30279)
- **Limits** False flags also declined. Noisy controls matched on initial errors caution against attributing all drift to targeted exploitation.
- **Source location** §§3, 5–7, Figs. 4, 24
- **Next check** Rescore a fixed cross-round sample against independent labels at every revision.

### [Rehearsal · Saros](https://arxiv.org/html/2612.34257v1#S6.T3) · A · L2

Holding the policy update fixed reveals that the more accurate predictor can produce the weaker controller.

- **Evidence** In RoboCasa, Cosmos3-Edge beat GigaWorld-1 Pro on four prediction metrics. After 100 VLA-MBPO updates their policies scored 50.72% and 54.08% respectively. Saros reached 56.96% from the same 39.44% base.
- **Compare** World-model RL (2612.35592)
- **Limits** This controlled comparison is in simulation. The hardware experiments change the learning recipe too.
- **Source location** §§4.1, 5, 6.2.4, 6.4–5, Tables 1, 3, 5
- **Next check** Repeat the simulator swap with fixed program editors and a separate physical test.

### [TreeHarness](https://arxiv.org/html/2612.34417v2#S4.T1) · A · L2

Separate retries, simulator restoration and privileged verification to isolate the part of search that can run on hardware.

- **Evidence** On 1,500 RoboCasa365 instances in pretraining kitchens, frozen Awomo-0.5I scored 63.3% alone, 78.7% with hierarchical search, 90.6% with checkpoint restoration and 99.6% with state verification added.
- **Compare** PCW (2611.36808)
- **Limits** Restoration changes retry opportunities. On 150 target-kitchen cases without restoration at ten minutes, matched experience raised 47% to 65% while random records cut it to 23%.
- **Source location** §§3–4, Tables 1–3, App. A
- **Next check** Compare recovery and checkpoint branches from matched failures under both time and physics-step caps.

### [PARIS](https://arxiv.org/html/2612.34830v1#S4.T1) · A · L2

Students request corrections during training. Replay retains the executed action prefix. The teacher’s use of memory and the student’s later unaided performance are evaluated separately.

- **Evidence** After π₀.₅ fine-tuning on 200–600 demonstrations per task, four physical insertion tasks had 50 teacher-free tests each from full starts with a 40 s limit. No corrections, human corrections and PARIS yielded 150, 199 and 197 successes out of 200. Separately on Isaac Lab peg insertion, learned requests cut correction sessions from 128 to 24 versus random requests. Unaided tests rose from 48/50 to 50/50.
- **Compare** Code as DAgger (2612.10332)
- **Limits** One final checkpoint per condition. Humans labeled phases, judged outcomes and approved continuation. Memory comparisons sampled hard states separately and measured intervention success. Student gains from memory and equivalence to human correction remain open.
- **Source location** §§3.2–3.6, 4.1–4.6, Tables 1–4, App. A.1
- **Next check** Match challenge states and training budgets with and without teacher memory. Log waits, executed prefixes and recovery after handback. Retrain independently and blind-test the student.

### [FoCo-WAM](https://arxiv.org/html/2612.34891v1#S4.T3) · A · L2

A paired tool ablation reveals tasks where previewing contact consequences can distract the planner.

- **Evidence** Holding planner, visual inputs and prompts fixed, world-model predictions raised success from 27.5% to 42.5% on 40 paired starts across four unseen contact tasks. On 20 pairs for two free-space block tasks success fell from 65% to 30%.
- **Compare** Contact Harness (2611.29377)
- **Limits** Only ten pairs per task. The physical charger result of 3/10 versus 7/10 compares a visual baseline with the entire system.
- **Source location** §§3–5, Tables 1–3, App. B
- **Next check** Gate predictions by contact stage and measure both missed opportunities and misleading forecasts.

### [Datum](https://arxiv.org/html/2612.35146v1#S4.SS4.p6.1) · A · L2

Withholding demonstrations of one skill separates improving its reliability from acquiring it through reward alone.

- **Evidence** After 20 online updates across 40 LIBERO tasks, Datum-4B improved from 74.4% to 80.3% on 800 starts held out from RL. Stove activation rose from 8/20 to 16/20. With all 5,157 knob examples removed, it stayed at 0/20.
- **Compare** PEAR (2611.18562)
- **Limits** Only one skill was withheld. The other 38 tasks finished at 606/760 with examples versus 605/760 without. This tests a specific budget and binary task reward.
- **Source location** §§3, 4.2–4.4, 6, Fig. 7, App. F Table 13
- **Next check** Measure first-success probability and compare demonstrations, stage rewards and additional exploration.

### [Visual reward audit](https://arxiv.org/html/2612.36350v1#S4.SS2.p3.1) · A · L2

The same ranking of demonstrations can train very different policies. A simulator can test the learning effect of a reward directly.

- **Evidence** Across ten LIBERO-Object tasks the authors transform the same Robo-Dopamine potential from q to q⁴. Rank metrics stay fixed while normalized learning-curve area rises by 12.93 points on average with a 300k-step budget.
- **Compare** VLM reward judges (2612.33811)
- **Limits** This tests reward shaping within a finite budget. A different optimizer or horizon can change which transformation wins.
- **Source location** §§3–4, Fig. 2, Apps. B–D
- **Next check** Run paired learners for each proposed reward and report final success as well as learning speed.

### [ForceDuplex](https://arxiv.org/html/2612.36391v1#S8.SS1.p2.1) · A · L2

Versioned commands let a contact controller revoke stale intent during execution. The test distinguishes command cancellation from physical recovery.

- **Evidence** Each configuration gets 432 paired simulation trials. Under the same scene language, half to full duplex raised completion from 38.9% to 72.5%. The full contact system reached 389/432 and recovered 48/48 jams.
- **Compare** LiveRUA (2612.34811)
- **Limits** The 4 ms median is simulated edit-to-zero-command time on 96 edits. It does not measure when hardware stops. Physical evidence is a supervised demonstration.
- **Source location** Table I, §§VII–IX
- **Next check** Measure the last applied old command, actual stopping distance and recovery separately under delayed sensing.

### [Demonstration repair](https://arxiv.org/html/2612.36489v1#S5.SS6.SSS0.Px1.p2.1) · A · L2

Replay under physical perturbations identifies fragile successes. Editing those examples can preserve task coverage when filtering discards it.

- **Evidence** For Square–IIWA, repairing 380 of 1,000 demonstrations raised perturbed behavior-cloning success from 58.0% to 80.3% over five seeds. With 531 examples, the audit filter reached 58.0% and repair reached 67.6%.
- **Compare** Agentic Data Curation (2612.06252)
- **Limits** The 22.3-point gain belongs to the full simulated dataset. The smaller matched set answers a different question. Hardware transfer remains open.
- **Source location** §§5.4–5.6, Tables 3–4, Figs. 5–6
- **Next check** Track edit lineage and matched placements. Test another controller and physical fixtures outside the audit perturbations.

### [IFRoboEval](https://arxiv.org/html/2612.38776v1#S4.SS4) · A · L2

Switching only the requested rule reveals when an agent ignores the instruction.

- **Evidence** Across 416 curated tasks, π0.5 achieved 74.08% base success but 28.68% full compliance. Across six policies, only 0–6 of 440 paired reversals per model changed branch correctly, even before requiring task completion.
- **Compare** Talk2Switch (2612.37610)
- **Limits** Direct commands also fail, so this does not isolate conditional reasoning.
- **Source location** §§3.2–4.5, Tables 1–2, Fig. 4, Apps D–E
- **Next check** Compare both direct commands with both conditional mappings at the same saved state.

### [SwiftRTC](https://arxiv.org/html/2612.39884v1#S4.F7) · A · L2

The hardware comparison links action continuity and timing to moving-object transfer. Two similarly fast modes had different switch jumps and different success counts.

- **Evidence** On dual-arm PiPER at 30 Hz with one Phoenix-MWA checkpoint and no action blending, the reported conveyor rates imply 13/15 transfers for SwiftRTC, 8/15 for naive asynchronous execution and 2/15 for inference-time RTC. Separate runs measured median capture-to-chunk latency of 440.4, 455.5 and 855.0 ms respectively.
- **Compare** VLALagBench (2611.03103)
- **Limits** One low belt speed and 15 trials per mode. SwiftRTC still exhausted the buffer occasionally. On matched RoboTwin starts, SwiftRTC versus RTC scored 114/117 vs 110/117 for OpenWAM and 84/100 vs 85/100 for Phoenix-MWA.
- **Source location** §§III-B–D, IV-A–D, Table II, Figs. 5–7, especially §IV-D on conveyor grasps
- **Next check** Repeat matched belt starts at multiple speeds. Log buffer misses, target jumps, command application time and transfer outcome in each trial.

### [BudgetMix](https://arxiv.org/html/2612.39999v1#S4.T2) · A · L2

The target changes which collection schedule wins. Report the cost of bringing every task to threshold and the remaining gap when the budget runs out.

- **Evidence** BudgetMix estimates how each source changes task success and allocates the next batch by expected gain per cost. Across three seeds, meeting 50% success in all three simulated peg regions at one development checkpoint took a mean 699 demonstrations versus 957 with equal counts. At 25%, equal counts won 327 to 399.
- **Compare** Agentic Data Curation (2612.06252)
- **Limits** No method met 75% in every peg region within 1,500 demonstrations. Both G1 schedules finished with 25 demonstrations per task and missed the joint 90% target. Order, individual demonstrations and training variation remain entangled.
- **Source location** §§III-C, IV-A–E, Tables II–IV, App. D-B and D-E. G1 checkpoint counts in site.js lines 195–209
- **Next check** Compare adaptive allocation with a fixed mix learned from earlier runs. Match total collection, training and evaluation hours and verify every target on fresh starts.

### [Virtual Hand](https://arxiv.org/html/2612.40013v1#S4.T4) · A · L2

A controlled rendering change makes identical action mapping usable. A simulator can supply the policy’s live observations as well as its training demonstrations.

- **Evidence** With the same π₀.₅ checkpoint per task and no commanded grasp perturbation, a Franka FR3 passed 7/40 pin and hex insertions using camera images, 22/40 using an estimated twin and 38/40 when the twin redrew the arm at the nominal grasp and mapped commands back. With exact poses in simulation, redrawing the arm raised pin success from 0/400 to 399/400 at fixed action mapping.
- **Compare** SpatialHarness (2610.12457)
- **Limits** Real trials used 2.5 mm radial clearance and a half-speed clock. With perturbed grasps only Virtual Hand was formally tested on hardware, passing 71/80 with π₀.₅. The grasp estimate stays fixed during contact.
- **Source location** §§III-C, IV-A–E and V, Tables II–IV, Fig. 5
- **Next check** At full speed, compare the same policy with and without redrawing after measured slip. Record estimation error, render latency and physical seating depth.

### [OCE](https://arxiv.org/html/2612.40243v1#S4.T3) · A · L2

The strongest evidence for reuse is the development effort saved. Six revisions took 855.3 s in total against 1,265.0 s for six fresh builds, with very similar completion counts.

- **Evidence** After two changes to a simulated Go2 inspection order, unchanged programs passed 24/96 runs. Revising them gave 96/96 with 28 practice runs. Starting from scratch gave 95/96 with 47.
- **Compare** OpenSauce (2612.17072)
- **Limits** Each change had three programs per condition, each tested on the same 16 cases. A map and building model shared coordinates. Both changes used one coding model in simulation.
- **Source location** Tables I–III & VII, Appendices A and D, §VI
- **Next check** Repeat development under equal time limits, hold out new order types and rerun old orders after each change.

### [STARS*](https://arxiv.org/html/2612.40330v1#S3.T1) · A · L2

The agent revised measurement routines from robot logs, then froze them for a fresh executor. This gives a hardware baseline for deciding when saved observations suffice to improve a skill.

- **Evidence** On an unseen motherboard E, the same model had three decisions to reach each part. Direct control succeeded in 6/79 approaches. The library learned online reached 42/80, adding offline revision reached 53/80 and further revision using tests on boards A–D reached 60/80.
- **Compare** X-Harness (2611.34778)
- **Limits** These are part approaches. Whole-board reliability is unknown. A human supplied one demonstration per component kind, entry tolerances and reference poses. Scoring relaxed the bounds by 0.5 mm. No simulator was used.
- **Source location** §§III-A–E, Table I, §§IV-A–C. Board E and stage comparisons
- **Next check** Compare replay-selected revisions on fresh closed-loop starts, including cases where the revised first move changes the wrist view. Track whole-board completion.

### [WEDex](https://arxiv.org/html/2612.40532v1#S4.SS4.p4.1) · A · L2

The value of a tool depends on who calls it. Keep separate results for each model and distinguish occasional success from reliable execution.

- **Evidence** Seven models on 19 physical bimanual tasks averaged 28.9% with the full interface and 22.1% without the posture library. Astra 6.3 went the other way, from 117/190 to 68/95, a ten-point gain.
- **Compare** RUIBench (2611.31115)
- **Limits** The ablation also removes posture-specific prompts, visual markings and reference points. Tasks are paired, with ten attempts under the full interface and five in each ablation per model.
- **Source location** §§3.5, 4.1–4.5 and Appendix E, Tables 2 and 5
- **Next check** Replay the same states across posture commands, joint targets and a matched prompt. Track the first diverging contact.

### [SCTC](https://arxiv.org/html/2612.40577v1#A3.T10) · A · L2

Separate changes in appearance and dynamics reveal which module an agent can safely leave fixed. The evaluator holds the simulator state and the program acts locally from images.

- **Evidence** In simulated PushT, across 11 visual changes with 300 seeds each, equal weighting of five perturbation families gave 52.51% success frozen, 99.87% after encoder-only repair and 99.84% with unrestricted edits. A separate 20× mass test gave 46% frozen, 88.7% with controller edits and 90.3% with unrestricted edits.
- **Compare** GaP (2607.05369)
- **Limits** Table 2 selects six conditions from four families. Its frozen baseline is 11.21%. The mass test uses a different coding model, three repairs per scope and 100 seeds per repair. Neither comparison establishes hardware transfer.
- **Source location** §4.2 Table 2, Appendix C.1–2 Tables 10–11, E.2 Table 18
- **Next check** Cross visual and dynamics shifts. Compare localized and unrestricted edits with matched build budgets, then rerun earlier cases for regression.

### [Auriga-Atom](https://arxiv.org/html/2612.40608v1#S6.T3) · A · L2

Separating an available tool from actual control reveals where the system improved and what a causal test still needs.

- **Evidence** Over 800 paired RoboDojo episodes, adding Auriga-Atom to Auriga changed success from 396 to 418, with 89 wins and 67 losses. In 254 episodes where the action model actually moved the robot both configurations achieved 189 successes.
- **Compare** Versal (versal)
- **Limits** Routing was observed after the fact. The remaining 546 episodes account for all 22 net successes, but assignment was selective. The overall paired test gave p = 0.092.
- **Source location** §§6.1–6.4, Tables 3–5 and D.2
- **Next check** At matched eligible calls randomly permit or withhold delegation and keep supervisor observations and budgets fixed.

### [NetScribe](https://arxiv.org/html/2612.40615v1#S4.SS6.p1.1) · A · L2

A scripted teacher, DAgger, PPO and joint visual distillation generate verified networks for a shared policy. The writer learns to produce a task-specific weight change. A simulator can supply pairs of failed and corrected policies as training data.

- **Evidence** On five unseen ManiSkill3 tasks selected for initial scores below 50%, the writer revised policy weights from one failure per round. Mean final-state success rose from 16.3% to 41.6% after one revision and 52.9% after three. The program-rewriting baseline AOR rose from 12.0% to 27.9% after three.
- **Compare** Harness² (2611.41846)
- **Limits** Simulation only. Revision used fixed goals and 50 fresh episodes per seed after each change. On the separate 39-target comparison AOR led overall 45.1% to 43.3%. The writer led on dynamic and fine manipulation but trailed on static tasks.
- **Source location** §§3.3, 4.1–4.6, Tables 1–5, Appendices B and G
- **Next check** Hold out complete skill families, match repair attempts and test the revised networks on fresh hardware starts and previous goals.

### [Obs2Act](https://arxiv.org/html/2612.40783v1#S4.T1) · A · L2

An agent can route a failure to a strategy note or to executable sensing code. The task regressions show why each new tool needs separate contact and perception checks.

- **Evidence** After three rounds, updated perception tools and text memory achieved 14/15 real successes versus 8/15 for RPent with text memory, including 4/5 versus 0/5 on USB insertion. In RoboDojo the same-task comparison rose from 5/15 initially to 8/15. Bowl stacking and bottle placement each lost one success.
- **Compare** RAX (2610.22496)
- **Limits** Five physical trials per task and three simulated layouts per task. The simulation baseline is the initial agent. The separate handoff test asks questions on archived checkpoints. It cannot show that live execution recovered.
- **Source location** §§3.2–3.4, §4.1.2, §4.2 Figure 4, Tables 1 and 3, §5
- **Next check** Replay frozen tool versions on the same sensor records, then compare tool-only, memory-only and joint changes on fresh layouts, including slip and collision cases.

### [MoRA-World](https://arxiv.org/html/2612.40964v1#S7.F21) · A · L2

A coding agent turns one demonstration into contact steps relative to objects. PhysX advances the scene while a video model produces policy inputs. Data generation and closed-loop evaluation have separate evidence.

- **Evidence** Across 87 paired starts, success rates in simulation and on hardware correlated at 0.980 over ten task conditions. Mean absolute error was 3.7 percentage points. On one unfamiliar bottle grasp the rates were 75.0% and 91.7%.
- **Compare** TwinTrial (2612.26425)
- **Limits** The correlation uses ten rates. Agreement per episode and ranking competing policies on one task remain untested. Generated views can introduce errors even when the simulated state is correct.
- **Source location** §§6.1, 7.4–7.5 and 8, Figs. 20–21
- **Next check** Use the same starts and several checkpoints. Compare simulated contact state, rendered evidence and the decision on hardware.

### [ETA0](https://arxiv.org/html/2612.40976v1#S5.SS4.p1.1) · A · L2

The experiment separates recovery without a new instruction from executing a supplied correction. Score the first mistaken action as well as final recovery.

- **Evidence** When the gripper descended below 100 mm the authors paused the Franka arm and moved the block. With fresh images and no corrective instruction, ETA0 and the simulation-only variant each finished 5/5. Two and three attempts respectively first closed on empty space.
- **Compare** PEAR (2611.18562)
- **Limits** Five trials per variant and an explicit pause. OpenETA lets the model query perception and command motion. This does not measure the response latency of a continuously moving arm or an external skill handback.
- **Source location** Tables 3 and 6, §§2.1, 4.1 and 5.3–5.4
- **Next check** Compare uninterrupted and paused displacements against the same no-disturbance starts. Measure time to first corrective motion.

### [WSP4VLA](https://arxiv.org/html/2612.41035v1#S5.T2) · A · L2

Transfer of a program that computes a repair and transfer of the resulting weights can move performance in opposite directions.

- **Evidence** On 960 rotated-view LIBERO trials, SmolVLA solved 572 before editing and 557 after applying weights edited on source tasks. Running the same editing program on each target task’s own images solved 746.
- **Compare** Weight repair (2612.17806)
- **Limits** Target-specific edits use extra paired images. On Meta-World one shared edit changed perturbed success from 20/96 to 23/96 and clean success from 31/48 to 24/48.
- **Source location** §§3.1, 5.1, 5.4–5.5, Tables 2–5 and 9
- **Next check** Separate source-only transfer, recalibration and reuse of the editing procedure. Count losses on old starts.

### [Manicraft](https://arxiv.org/html/2612.41040v1#S4.T2) · A · L2

The simulator reports which part moved, whether the base slipped and when contact failed. The agent can then change how one hand supports the object while the other acts.

- **Evidence** On 100 selected tasks over 70 articulated objects, agent-written hand motions succeeded 83 times, versus 27 without simulated pose screening and feedback. Keeping those checks but following the joint axis yielded 71. Across the larger generation run, 23,316 of 28,457 attempts passed.
- **Compare** RoboCodeVerse (2612.10470)
- **Limits** The ablation removes two checks together. The benchmark samples the generation pool. Two floating hands lack forearms. Downstream tests measure motion generation on ARCTIC, leaving closed-loop robot performance open.
- **Source location** §§3.2–4.4, Tables 2–3, App. D.6
- **Next check** Separate candidate screening from revision feedback at a fixed simulation budget. Test the resulting programs with arm constraints on unseen objects.

### [RUA-Forget](https://arxiv.org/html/2612.41181v1#S2.T1) · A · L2

Forking both physics and dialogue reveals when memory reverses its effect. Keeping fresh cameras, code state and remaining steps aligned separates forgetting from another look.

- **Evidence** For 131 Fast-RUA 4B-RL grasp histories in LIBERO, clearing dialogue after a slip during motion raised completions from 24 to 82. With the grasp intact it cut completions from 113 to 58. Equal weighting yields a gain of just 1.15 percentage points.
- **Compare** LiveRUA (2612.34811)
- **Limits** The simulator pauses for inference and checks. Intact losses were much smaller for CaPtain-4B. In the separate online study, 140 scheduled slips included 131 actually applied across matched controllers.
- **Source location** §§2.1–2.4, 4, 6, Tables 1, 10, 22, 37, 43 and Appendix F
- **Next check** Repeat the four branches under a live clock, using observed slip frequencies. Count both avoidable clears and completed tasks after a second grasp.

### [AWKN-Mark](https://arxiv.org/html/2612.41209v1#S4.T2) · A · L2

The evaluator advances instructions and clears pending actions. Stage scores separate 48 of 61 ties on full success, but the benchmark supplies a decision a deployed agent might have to make itself.

- **Evidence** With stage instructions supplied, frozen Awaken-RUA programs achieved 85.0% on standard starts and 59.17% on shifted starts across 18 tasks. A separate hardware study preserved the ranking of two learned policies on all four tasks. GR00T N1.7 sorted objects in 6/10 physical trials but only 1/10 simulated trials.
- **Compare** TwinTrial (2612.26425)
- **Limits** The coding agent used 128 exploration episodes per task and made no model calls at evaluation. The hardware study excluded Awaken-RUA. Starts could differ and shelf loading averaged four stage ranges.
- **Source location** §§3.3–6, Tables 2, 9, 14, 17, Apps. B.1, C.3–5
- **Next check** Compare supplied and self-selected stage transitions with identical action queues. Match physical starts and include the frozen program in the transfer test.

### [TestDrive](https://arxiv.org/html/2612.41273v1#S5.T4) · A · L2

A learned correction to a prior makes the largest difference before testing a new scenario. Evidence from a few new runs can erase much of that advantage.

- **Evidence** On frozen SimLingo in CARLA, retaining maneuver-specific corrections raised answer accuracy for new scenarios from 41.2% to 50.4% before fresh tests. After 14 requests for recorded runs, the same comparison narrowed to 64.9% versus 65.4%. Means cover sessions 2–7 across 24 scenario orders.
- **Compare** RoboNemesis (2612.35259)
- **Limits** Only the evaluator learns. Questions use templates and can share reference runs. Each driving policy has its own memory. There is no evidence for transfer between policies, simulators or robot manipulation tasks.
- **Source location** §§4.2–4.3, §5.3 Tables 3–4, Appendices A, C.1 and D.3
- **Next check** Repeat the transfer test after a policy update. Compare held-out answers before and after fresh runs and charge invalid requests to the same budget.

### [ProDigi](https://arxiv.org/html/2612.41434v1#S4.T3) · A · L2

An agent built reusable tools from the robot model and calibration before seeing task instructions. Each episode restored that workspace and conversation. This isolates preparation without accumulating experience from the test episodes.

- **Evidence** On RoboLab-Dex, GPT-6.3 Astra completed 91/120 tasks with full tools but no preparation. With advance preparation it completed 109/120 with reduced tools and 113/120 with full tools after scoring corrections. Locking the waist reduced the last count to 69.
- **Compare** PyRUA-Dex (2611.33144)
- **Limits** The original benchmark scored the baseline at 110/120. Each task used seed zero once. Physics paused during reasoning. Physical trials covered five tasks, with 12 successes in 15 attempts.
- **Source location** §§2.1–2.4, 3.1–3.2, 4 and 6, Table 3 and Appendices A–C
- **Next check** Repeat preparation with independent runs. Freeze each workspace and dialogue, replay the same tasks and report automatic and corrected judgments separately.

### [AsyncRoboSim](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15) · A · L2

Running physics during inference improved the ranking of policies against real robots on two tasks.

- **Evidence** Using nine policies with hardware results per task, we recalculated Spearman correlations from the tables. Paused to asynchronous simulation gave 0.485 to 0.664 on Can and 0.782 to 0.975 on Square. Each policy had 400 trials per simulation mode and 20 on the real arm.
- **Compare** VLALagBench (2611.03103)
- **Limits** Ranks can agree even with large errors in success. BC-GMM on Can scored 93% in asynchronous simulation and 30% on hardware. Only two tasks had hardware trials.
- **Source location** §§3–4, Tables 1, 5–6, pp. 5 and 15
- **Next check** Retest rankings on new tasks and agent loops while measuring absolute error separately.

### [DM1-Flash](https://raw.githubusercontent.com/dexmal/opendm/68804d3efef1b905d115448aad725c11e43d6dd4/docs/paper/DM1-Flash-Towards-Dexterous-Intelligence.pdf#page=16) · A · L2

The strongest comparison holds the policy fixed. On the same real task collection Skydive used keyboard commands and different stopping rules applied to Skydive and GPT-6.3 Astra. A system ranking cannot isolate the value of reasoning.

- **Evidence** On 178 real robot tasks with 534 trials per mode, enabling explicit reasoning and planning raised full completion from 54.87% to 62.92%. Pushing improved from 57.1% to 82.5%, while wiping fell from 40.0% to 23.3% and pulling from 23.8% to 9.5%.
- **Compare** RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo)
- **Limits** The switch changes both reasoning and planning. The report gives no matched latency control or mode comparison in simulation. On RoboDojo-Sim, 44.41 progress points and 35.03% success are separate averages over five equally weighted categories.
- **Source location** 28 December report, §4.3 pp. 9–10, §§6.1–6.2 pp. 12–16, Table 1, Figures 10 and 13, §6.5 pp. 23–25, Tables 4–7. OpenDM lines 46–48 and 258–264.
- **Next check** Replay both modes on shared layouts with matching clocks and time limits. Record the mode actually served, control frequency, trial duration including failures and full completion by action category.

### [LoopRUA · PhyRC](https://arxiv.org/html/2612.40549v1#S5.SS4.p4.1) · A · L2

The authors count cases in which an inexpensive screen and a fresh full test disagreed, then submit a frozen program to an outside judge.

- **Evidence** Fresh full episodes rejected 7 of 15 proposed edits to a two-robot dressing program. Replays, pilots or prior logs had favored five of those seven. Two teams scored 50/50 on all three hidden layouts. LoopRUA won the tiebreak at 0.393 versus 0.163 points per second.
- **Compare** 123 Rounds (2609.31760)
- **Limits** Humans supplied two design principles. The frozen controller uses RGB-D and proprioception without a VLM. The simulator attaches cloth to the gripper, retains earned points and omits body force from scoring. The study did not compare independent development runs.
- **Source location** §§IV-C, V-B, V-D, V-H, Table I and earlier public challenge records
- **Next check** Repeat development with replay alone or fresh full episodes at equal cost. Test new garment sizes and verify the final fit separately.

### [Versal](https://latentversetech.com/assets/docs/versal_technical_report.pdf#page=13) · A · L2

A language-controlled policy can take routine work while a planner monitors progress and takes direct control when needed. The clearest system result is lower calling cost alongside six net completions.

- **Evidence** Across 42 RoboDojo tasks and three layouts each, GPT-6.3 Astra completed 45/126 alone and 51/126 with Versal-9B. Reported mean time fell from 205.0 to 146.6 seconds and calls per episode from 40.3 to 25.3.
- **Compare** X-Harness (2611.34778)
- **Limits** The system changes delegation, monitoring and direct pose control together. The 54% policy share describes one rollout. The separate 4B adaptation used human corrections. Autonomous retraining from takeovers is proposed.
- **Source location** Report pp. 7–8 §2.3 Fig. 6, pp. 12–13 §§3.3–3.4 Figs. 11–13
- **Next check** On matched starts, compare direct control, policy alone, re-prompting and physical takeover. Retain both directions of outcome change and measure gaps at handback.

### [Peak / Dusk](https://zenodo.org/records/25214329/files/main_arxiv3.pdf#page=25) · A · L2

More search can amplify blind spots in a sparsely sampled verifier. Recheck with finer temporal resolution.

- **Evidence** With force sampled every 25 ms across 24 simulated contact scenes, increasing candidates from one to 16 kept verifier acceptance at 100% but raised full-process violation risk from 38.0% to 54.2%.
- **Compare** RSIJudge (2611.08318)
- **Limits** All increases came from six mixed scenes, and restoring the full-rate pass bit reversed the trend while correcting only the continuous penalty changed no winner, limiting generalization.
- **Source location** Fig. 3A–D, Appendix D.A, p. 25
- **Next check** Vary sampling rate and search width and rescore every physics step.

### [StreamingRUA](https://arxiv.org/html/2612.37232v1#S1.T1) · A · L2

Correct answers can arrive after the last viable action. An intervention on contact separates the value of waiting from the effect of better predictions.

- **Evidence** With the requested side correct in every session, immediate dispatch succeeded in 0/64 at real time and 64/64 at 16 wall seconds per simulated second. In a separate catch test, turning 10 ms later gained 12.34 points with bracket contact and 1.48 with it disabled.
- **Compare** Observation timing (2612.18240)
- **Limits** These controlled simulated worlds use specific trajectories and contact geometry. The older Zenodo manuscript shares the catch result, so it supplies no independent replication.
- **Source location** Table 1, §7, Fig. 5, prior Zenodo 25306657 Fig. 8
- **Next check** Hold message content fixed, vary dispatch time and contact geometry, then repeat with measured actuator delays.

### [LIBERO-CF](https://arxiv.org/html/2602.17659v3#S5.T3) · A · L3

Scoring the familiar and requested outcomes on each rollout reveals how often the policy solves a different task.

- **Evidence** Across four LIBERO-CF suites with 50 trials per task, π₀.₅ averaged 13.2% completion of the alternative request and 60.9% of the training task. Training-free action guidance raised requested contact from 30.8% to 40.5% and completion to 16.8%.
- **Compare** IFRoboEval (2612.38776)
- **Limits** Contact can be incidental. Removing the familiar object changes the scene, and the dual inference pass increases latency. Hardware positions were randomized.
- **Source location** §§4–6, 7.3, 8, Tables 2–3 and 6, App. B.1, eval/main_cf.py L178–194 and L257–332
- **Next check** Test both directions from each restored state and charge guidance time while physics advances.

### [ReSteer](https://arxiv.org/html/2603.17300v1#S3.T1) · A · L3

The release exposes how counting unchanged tasks and immediate switches affects the score. It also reveals a regression on direct starts alongside gains after commitment.

- **Evidence** In the authors’ LIBERO rerun, π₀.₅ scored 34.0% on distinct task pairs, 57.3% after training on 4,500 transitions and 59.6% after refining on successful switches. For 900 trials per switch step, the base and final policies scored 97% and 92% at step 0, then 34% and 88% at step 25.
- **Compare** Talk2Switch (2612.37610)
- **Limits** Of 20,000 trials per policy, 2,000 keep the task and 900 change it before any action, leaving 17,100 actual switches by our count. The 300-step budget includes the prefix. The release changes layouts and label case relative to the paper and relaxes one placement check relative to upstream LIBERO.
- **Source location** §§III-B–C, IV–V, Table I. Release docs/replication.md L14–35, L77–96, L137–147, docs/protocol.md L15–31, L52–59, eval/rollout.py L63–86, eval/score.py L33–60
- **Next check** Report direct starts, unchanged goals and nonzero switches separately. Hold the remaining action budget, label case and placement test fixed.

### [InSight](https://arxiv.org/pdf/2606.24884v2#page=6) · A · L3

Matched stops, acquisition attempts and end-to-end reuse expose separate requirements for calling and learning primitives.

- **Evidence** On xArm, segmenting pick-and-place demonstrations yielded correct stops at primitive boundaries in 16/16 matched starts versus 0/16 without segmentation. After learning twisting and pouring separately, the 14-primitive chain succeeded in 80% of 25 trials versus 4% for zero-shot CaP-X, with no combined demonstrations.
- **Compare** Executable but Not Composable (2612.30380)
- **Limits** The stops occur at intended boundaries. There is no arbitrary cancellation test. In simulation, approaching an already open drawer could close it prematurely, prompting an extra VLM check. New motions use a single axis and resets still require people.
- **Source location** §§III-B–C, IV-B–D and V, Table I, Figs. 5–9, Appendix A, pp. 4–8 and 10. sim/libero_flywheel/vlm_flywheel/flywheel_execution.py L717, L801–808, real/xarm_flywheel/runner.py L593–640
- **Next check** Log what ended each primitive and the state left for its successor. Test starts just before and after the intended boundary, plus retention of earlier skills.

### [BiGym 2.0](https://arxiv.org/html/2610.07594v3#S4.T2) · A · L3

Independent development sessions distinguish the chance of producing a good controller from its reliability after freezing.

- **Evidence** For nine G1 tasks, two agents each develop three programs per task. We matched 5,400 test outcomes to 54 programs. Opus cup-loading scores are 83, 1 and 1 out of 100. Table II means are 61% for Opus, 65% for Astra and 75% for π₀.₅.
- **Compare** RLE-Bench (2609.34210)
- **Limits** One demonstration video per coding session versus 60 demonstrations for learned policies. The tool comparison uses another build. Dishwasher closing has a fixed reset.
- **Source location** §§III-D–E, IV–VI, Tables II and IV, App. G · manifest.csv and policies.csv
- **Next check** Repeat development with equal observation and demo access, then change the whole-body controller.

### [RoboRSI](https://arxiv.org/html/2610.12424v1#S4.SS5.SSS3.p2.1) · A · L3

The authors count gains and regressions separately. The public promotion check compares pass counts on other tasks that used the skill. Equal counts can conceal changed failures.

- **Evidence** Giving the same agent access to compound skills raised success from 129 to 174 on 600 matched LIBERO-Plus cases. Of these, 86 passed only with the skills, 41 only without them.
- **Compare** Robota-RSI (2612.13193)
- **Limits** This ablation uses its own 120 tasks and five seeds. The median time estimate uses another 118-task sample. The main online runs update the library as evaluation proceeds.
- **Source location** §4.5 Fig. 10 and Tables 1, 5. episode_gate.py lines 116–181
- **Next check** Keep the individual verdicts when promoting a skill. Measure both old-task losses and transfer on untouched tasks.

### [RoboCombine](https://arxiv.org/html/2610.15425v1#S5.T2) · A · L3

Correct timing still leaves many failures. Comparing pose resets with training from feasible handoff states gives a direct test for data collection.

- **Evidence** With the correct order and switch cues supplied, π₀.₅ completed 2.63% of 19 two-stage combinations tested 20 times each. Random perturbation yielded 16/380 ordered completions and resetting only the robot yielded 36/380. Training on single skills from both standard starts and valid states near the ends of successful demonstrations yielded 69/380 without resets.
- **Compare** Boundary-aware policies (2611.32238)
- **Limits** The comparison changes the policy, so the first stage can also change. Hardware results with oracle switching measure mean progress over 13 tasks, rising from 0.75 to 0.80 with five trials each. The released runner discards pending actions by default. The paper lets the chunk finish.
- **Source location** §§3.2, 4.2, 5.2–5.3, Tables 2–3, Apps. C.4 and D.1. README lines 285–297 and handoff_eval/hse.py lines 125–207
- **Next check** Freeze the first skill and replay the same handoff states with each second skill. Vary cue source and whether pending actions finish.

### [YUBI-Real2Sim](https://arxiv.org/html/2610.17521v2#S5.T2) · A · L3

A scene can preserve the order between policies while misestimating the absolute rates. A visual check must demonstrate that it catches harmful ranking errors.

- **Evidence** Clean reconstructions picked the observed hardware winner in 8/9 scene–task comparisons despite a mean absolute success-rate error of 31.39 percentage points. Randomly removing 30% of the source views reduced agreement to 6/9. The best image metric predicted ranking reliability on 32/45 held-out decisions. Always predicting agreement got 35/45.
- **Compare** Raiden (2612.36361)
- **Limits** Three scenes and three tasks. Each task compares its own two π₀.₅ variants with 20 real and 80 simulated trials per policy and scene. The 45 decisions reuse these scenes. The public release covers two cup profiles only.
- **Source location** §§III–V, Tables I–II, Fig. 4. Public FR3 Flat release configuration and documented scope.
- **Next check** On additional scenes, freeze a quality threshold and count accepted scenes that reverse a real policy choice. Report rate error alongside ranking.

### [How-level instructions](https://arxiv.org/html/2610.21251v2#S3.T1) · A · L3

The reversed instruction tests whether recovery depends on the content of the advice. Success after an edit alone cannot tell us that.

- **Evidence** For 390 failed SIMPLER episodes across three general VLAs, an unmodified retry with a new seed recovered 28.2%. Appending a correction at the original seed recovered 12.8%, and an inverted correction 11.8%.
- **Compare** Steer-S1 (2612.15277)
- **Limits** Only the retry changes the sampling seed. All reruns start from the beginning. Reviewers judged 44 of 50 sampled corrections grounded. The online test separately allows 240 steps instead of 60.
- **Source location** Table 1, §§4.1–4.3 and §6. run_stage_rollout.sh lines 16–22
- **Next check** Cross each instruction with both seeds, then intervene from the same failing state and compare with continuing in silence.

### [CuraEval](https://arxiv.org/html/2610.38221v1#S4.SS5) · A · L3

Checkpoint selection and evaluation rules can change whether the same training runs favor curation.

- **Evidence** On Square, a state-based diffusion policy kept the shortest 75%. Across the same three training seeds, full and selected scored 76.7% and 86.7%. Rechecking the final checkpoint over 200 episodes with shared evaluation seeds gave 80.5% and 79.5%.
- **Compare** CUPID (2506.19121)
- **Limits** Three settings change together. L3 covers the evaluation scripts, not raw seed results. A nonsignificant difference after correction does not establish equivalence.
- **Source location** §§3.2, 4.1–4.5, Table 1, §5, re-evaluation and comparison scripts
- **Next check** Vary one evaluation choice at a time and retain both random and full baselines.

### [Start suppression](https://arxiv.org/html/2610.41609v1#S5.T3) · A · L3

Checking all ten goal predicates exposes unintended actions that the designated success rate hides.

- **Evidence** Recounting 200 LIBERO-Goal starts with an empty string, π₀.₅ completed the designated task 18 times and some task 188 times. Official GR00T N1.7 completed a newly requested task 192 times, yet completed some task 146 times when asked for an impossible action.
- **Compare** Counterfactual recoverability (2612.32650)
- **Limits** The policy was called with an empty string in one simulated kitchen. A missing call, explicit stop and delayed instruction are different conditions. Gate calibration overlapped evaluation starts.
- **Source location** §§III–V, VII, Tables III–V, Apps B–C, data/libero_goal/{pi05,gr00t_n17_official}.csv by g and cond
- **Next check** Log the exact policy input, all achieved goals, contact and peak displacement. Test holding separately from timeouts and active cancellation.

### [RoboAgentLab](https://arxiv.org/pdf/2611.39431v1#page=77) · A · L3

Raised from B to A. The paper separates acting, building and reuse. Later code connects rehearsal to versioned evaluation, and the two releases expose where the evidence stops.

- **Evidence** Tools and code each solved all nine ManiSkill starts. A separate prompt fix raised targeted tests from 6/11 to 11/11. In our synthetic test of the later gate, a tied regression score hid a lost success.
- **Compare** Grid · Agentic Robotics (2611.18359)
- **Limits** Code mode also gained depth, calibration and absolute pose control. The later gate was absent from the paper revision. The releases do not link revisions to independent held-out gains.
- **Source location** §6 p.34, Fig.13 p.35, App. B.1–B.3 pp.76–77 · 908d969e8 vs 04b86412e · HF 4583ac36 / 878e701a · roboagentlab-zh.md
- **Next check** Freeze the artifact and verifier. Compare gains, losses and complete task outcomes on starts withheld from development.

### [CAST](https://arxiv.org/html/2612.01738v1#S5.T4) · A · L3

Select source successes that replay in the target domain while retaining a range of behaviors.

- **Evidence** At half retention on four MuJoCo tasks, matched diffusion policy training and 30 FR3 trials per task gave inferred totals of 33/120 full, 38 random, 46 validity alone, 52 coverage alone and 74 combined.
- **Compare** CUPID (2506.19121)
- **Limits** Half of each pool is deliberately stressed. The ten-label test concerns discrimination. Downstream selection uses 64, 51, 27 and 23 target replays. L3 covers table rows.
- **Source location** §§IV–V, §V-A5, Tables II–IV
- **Next check** Hold target replay cost fixed and evaluate natural failures across layouts.

### [LAGEN](https://arxiv.org/html/2612.08038v1#S3.F4) · A · L3

A simulator can model bursts of slow inference using measured worker histories. The value of this extra structure varies by task.

- **Evidence** We checked 30 combinations of two policies, three environments and five GPUs. Mean absolute error in normalized return was 8.93 points at fixed delay, 6.55 with Gaussian jitter, 4.58 with independent samples and 3.81 with burst modeling.
- **Compare** VLA-HIL (2612.13613)
- **Limits** On ten MIKASA interception cases alone, independent samples scored 3.957 points and burst modeling 3.967. The reference is measured GPU timing in virtual tasks.
- **Source location** §§2.2, 3.1–3.4, Fig. 4, §7 and 750 public run pairs
- **Next check** Hold the latency distribution fixed and shuffle the order within each worker. Compare rankings on reserved machines.

### [RoboRAS](https://arxiv.org/html/2612.12589v3#S3.SS2) · A · L3

Calibration informs the center, spread and correlations of randomization. The published sampler and a separate synthetic projection can be checked, making this a direct reference for simulated data generation.

- **Evidence** ACT on Piper, 100 real pick-and-place trials per scheme: 74% without DR, 59% hand-tuned, 76% with direct truncation and 88% with SAEP. It matches pose effects in a workspace using adjustable parameters, with a separate camera residual.
- **Compare** Narcissus (2612.26114)
- **Limits** Calibration spans three platforms, transfer only Piper. Raw measurements and the full configuration builder are missing. The example lacks head-camera and dynamic covariance. We did not retrain the policy.
- **Source location** v3 §§3.1–3.2, Eqs. 3–8, Tables 2–3, prior SAEP implementation check at af4e386d1
- **Next check** Hold marginal variances fixed. Ablate correlations, mean shifts and camera residuals separately, then test held-out workspaces and hardware.

### [VLA-HIL](https://arxiv.org/html/2612.13613v2#S5.F5) · A · L3

Adds deployment hardware to repeatable simulated starts, extending the scene reproduction studied by Demo2Eval.

- **Evidence** A Jetson Orin NX ran SmolVLA for a simulated Franka in Isaac Sim. At a fixed 1984 MHz CPU and 15 matched starts per task, raising GPU frequency from 306 to 918 MHz cut mean grasp inference from 885.2 to 787.4 ms and observation-to-action time from 1146.9 to 1076.1 ms. Public data show grasp successes moving from 12 to 9 and push successes from 2 to 4.
- **Compare** Demo2Eval (2612.33436)
- **Limits** The board was physical and the arm simulated. Small samples and unspecified clock mode per condition limit causal interpretation.
- **Source location** §§IV-A–B, V-A–B, Table I, Fig. 5
- **Next check** Replay the same starts and board settings with paused and continuous physics. Record skipped commands, holds and outcomes.

### [OpenSauce](https://arxiv.org/html/2612.17072v2#S4.T7) · A · L3

Nine transfer pairs and broad reuse of one skill give different answers. Eight adapters were checked. Prospective skill selection remains open.

- **Evidence** Source skills raised mean success from 41.1% to 93.3% on nine simulation pairs. With one reference across 23 RLBench tasks, the recalculated task mean fell from 80.92% to 78.55%.
- **Compare** RAX (2610.22496)
- **Limits** One annotator grouped tasks after seeing outcomes. Hardware transfers all target NERO. Adapter manifests document one full skill rerun, in LIBERO.
- **Source location** §§3.2–3.5, 4.1–4.2, 4.5.3, Tables 2, 7, 15, App. F.2 · Environment MCP V1.0, VALIDATION.json
- **Next check** Select the reference before testing. Include a no-reference arm and charge for building the new adapter.

### [PEAR-Go](https://arxiv.org/html/2612.29072v1#S4.SS2.p1.1) · A · L3

Demonstrations supply scored intermediate starting states so training can reach otherwise rare stages.

- **Evidence** Demonstrations define practice starts without action imitation. LIBERO success was 76.5% for PEAR-Go and 73.4% for PEAR.
- **Compare** PEAR (2611.18562)
- **Limits** Hardware differed. A matched-hardware rerun shortened second-stage truncation from 256k to 160k.
- **Source location** §§3.1, 4.2, Fig. 7, Appendix B.3 · 2b632a8 / episodes.py
- **Next check** Hold rewards and budget fixed and vary only reset states.

### [FOCUS](https://arxiv.org/html/2612.29411v2#S5.F4) · A · L3

A successful demonstration can hide the cue that explains an action. FOCUS asks how much an extra view or an earlier frame changes the predicted action distribution. A large change flags a possible gap in what the student sees.

- **Evidence** Across two simulated and four physical tasks, π₀.₅ averaged 44.83% success with all demonstrations. At 60% retention, random selection scored 36.33%, an extra view 62.00% and an earlier frame 68.67%. The two FOCUS variants averaged a 20.5 percentage point gain.
- **Compare** CodeMotion (2612.32134)
- **Limits** One policy per condition. Both views can miss the same cue. L3 covers the published task scores. Training was not reproduced and agent-generated demonstrations were not tested.
- **Source location** §§4.1–4.4, 5.1–5.5, Fig. 4b, §6, App. A.1–A.3. Project task plots, lines 1009–1059
- **Next check** Compare random selection, observability filtering and regeneration on the same agent demonstrations. Match student inputs, training budget and layout mix. Report difficult layouts separately.

### [Hidden Solver Dependencies](https://arxiv.org/html/2612.32182v1#S4.T2) · A · L3

Generated programs may rely on the solver seen during development despite a stable interface. Vary the backend independently at acceptance.

- **Evidence** For 16 frozen bimanual drawer programs and 320 paired evaluations, changing the secondary objective of damped least-squares IK cut successes from 265 to 152. Table II yields 126 losses and 13 gains. Replacing just the first differing reply rescued 55/126 losses.
- **Compare** RoboShadow (2612.09980)
- **Limits** One model and two simulated tasks. A separate solver scaling change had no significant interaction. No matched handwritten programs establish that the effect is specific to generated code.
- **Source location** §§III–V, Tables II–III, Fig. 4
- **Next check** Cross development and evaluation backends. Replay the first divergent solver reply and trace its downstream effects.

### [Targeted Trajectory Repair](https://arxiv.org/html/2612.32777v1#Sx4.T3) · A · L3

Replan from a recoverable state before a student failure. Train on the corrected suffix without copying the failed approach.

- **Evidence** On an FR3, six tasks each used nine positions and three repeats. With 310 final trajectories per task, the rounded Table 3 rates imply 139/162 successes for TTR, 101/162 for DemoGen and 69/162 for MimicGen.
- **Compare** Code as DAgger (2612.10332)
- **Limits** Repairs are capped at 100 suffixes per task. The failed-prefix ablation is in simulation. Total generation cost is unmatched.
- **Source location** §§3–4, Tables 2–3 and App. A
- **Next check** Match simulation time for targeted repair, random disturbance and extra original demonstrations.

### [Demo2Eval](https://arxiv.org/html/2612.33436v1#S4.T4) · A · L3

Asynchrony corrects one policy ordering across five tasks. This informs clock calibration, with agent selection still open.

- **Evidence** Five YAM tasks and two policies used 30 hardware trials and 100 rollouts per simulation mode per cell. Recomputing Table IV percentages gives 11.44 to 8.64 points of mean absolute error and 0.804 to 0.957 pooled Spearman from sync to async.
- **Compare** Observation timing (2612.18240)
- **Limits** Four of ten cells worsened. Within-task ordering of π₀.₅ and XR1 improved from 4/5 to 5/5 only by fixing coin deposit. Agent rankings remain untested.
- **Source location** §§III-C, IV-C–D, Tables III–IV
- **Next check** Cross harnesses at fixed models and starts, then verify ordering on held-out hardware tasks.

### [LiveRUA](https://arxiv.org/html/2612.34811v1#A1.T10) · A · L3

Separate in-motion monitoring from planning to distinguish receiving an interruption, stopping and finishing the new goal.

- **Evidence** With Fast-RUA-27B-RL on 40 LIBERO-Live tasks and three seeds, semantic monitoring versus binary stop and forward lifted target-shift success from 45/120 to 65/120 and goal-switch success from 46/120 to 67/120.
- **Compare** StreamRUA (2612.26902)
- **Limits** All net shift gains came from 32 seen tasks. On eight unseen tasks both got 10/24 with three unique wins apiece. The 90/90 hardware result measures interruption only.
- **Source location** §§3–5, Tables 3–5, App. A Tables 10–12
- **Next check** Stratify gradual drift, new goals, physical stops and ultimate completion by task familiarity.

### [AsyncRUA](https://arxiv.org/html/2612.35234v1#A4.T6) · A · L3

Forecasts can start moving before correction from the next observation. Measure saved waits and irreversible contacts separately.

- **Evidence** At 20 Hz with frozen SPAR-9B-RL-LIBERO-Fast on 2,000 paired LIBERO starts, mean episode time fell from 11.47 to 7.92 seconds. Synchronous and asynchronous execution solved 1,989 and 1,986 trials with 1,977 joint successes.
- **Compare** SpecRUA (2612.14929)
- **Limits** Timing sums idle and execution time, excluding rendering and communication. There were 12 regressions and nine gains. At high speed contact may precede correction.
- **Source location** §§3–5, Tables 1–4, App. D Tables 6–7
- **Next check** Inject latency spikes and goal changes and identify the first irreversible physical action.

### [Raiden](https://arxiv.org/html/2612.36361v1#S7.SS2.p3.1) · A · L3

Paired hardware evaluation and student training show feasibility with just one agent and one student task.

- **Evidence** Across nine tasks the five policies, including ASPIRE, have the same pooled real and simulated ordering. With equal tuning steps on SortUtensils, adding successful simulated ASPIRE runs to real data raised π₀.₅ from 5/40 to 12/40 real successes on held-out OOD starts.
- **Compare** ASPIRE (2607.00272)
- **Limits** People tuned contact and geometry using ten development starts per task. Only one agent was in the five-way comparison. Each task used one station and only one task tested student training.
- **Source location** §§4–8, Figs. 3–4, raiden_sim/policy/episode.py
- **Next check** Hold out a station and compare multiple harnesses on the same base model. Repeat the student test on contact-heavy tasks.

### [Talk2Switch](https://arxiv.org/html/2612.37610v2#S3.T1) · A · L3

Changing instructions without resetting creates training states that a fresh start cannot supply. The evaluator checks what must be preserved or undone.

- **Evidence** Across 1,540 LIBERO-Goal-Switch trials SHINE reached the revised target in 81.43% and satisfied the full instruction in 1,133 trials (73.57%). Direct retargeting with the original policy passed 150. On the physical text test the two methods passed 72 and 29 of 120.
- **Compare** LiveRUA (2612.34811)
- **Limits** SHINE also received switch demonstrations. State preservation accounts for 915 trials and ordered composition for 60. The effect of the collector alone is unknown.
- **Source location** §§3–4, Tables 1–5 and published Goal-Switch rows
- **Next check** Match the data budget and compare frozen collectors on unseen switch points, reporting each constraint separately.

### [WorldRUA](https://arxiv.org/html/2612.38306v1#S4.T2) · A · L3

Local rehearsal improves simulated outcomes and time. Small hardware samples and simplified contact limit substitution for full simulation.

- **Evidence** Over 500 RoboTwin 2.0 episodes with Opus 5.5, ORA averaged 85.0% success and 12.7 minutes, WorldRUA 90.6% and 8.0 minutes. The code restores the local scene after rehearsal and limits execution to a verified prefix.
- **Compare** MXI SimWorld (2612.04911)
- **Limits** Partial geometry and intended contacts cannot certify full dynamics. Hardware completion without intervention was 8/12 versus 5/12.
- **Source location** §§3.2–3.5, 4.2–4.3, Tables 2–3, Apps C, E–F. Runtime program.py 27–83
- **Next check** Count wrong approvals and unnecessary stops before and after a fresh view.

### [LitchiCore](https://arxiv.org/pdf/2612.40699v1#page=8) · A · L3

A solver first has to match recorded responses under the same commands. Testing a frozen policy on hardware asks whether that agreement survives new actions. The extra hardware results make the distinction measurable.

- **Evidence** Six frozen policies passed 99/120 hardware trials. Three results match Litchi. The additional tasks yielded 14/20 for tomato picking, 19/20 for ice cream and 9/20 for lemon tea. Of 44 tasks adding no solver, 20 relied on earlier solvers and 24 used no LitchiCore solver by default.
- **Compare** Litchi (2612.38163)
- **Limits** The 75-task history and seven-task timing test overlap Litchi. Hardware transfer covers six tasks. The 85 public demo names count a later code release. We inspected solver tests without running them.
- **Source location** §§3.2–3.5, 5–6, Table 2 p. 8, Fig. 6 p. 9, Table 3 p. 10. LitchiSim registry and numerical checks
- **Next check** Hold out speeds and contact conditions during fitting. Report the response error and policy outcome on each, including failures after a solver change.

### [EmbodiedPerf](https://arxiv.org/html/2612.40954v1#S8.T7) · A · L3

Sharing improved median control response from 5.009 to 2.791 ms while the tail grew and landings deteriorated. Replaying the whole delay trace tests the consequence of missed control periods.

- **Evidence** In simulated one-leg landings under a 300 N perturbation, SONIC succeeded in 44/50 trials with standalone Jetson Thor timing, 28/50 with timing from sharing the GPU with OpenHLM, and 47/50 after scheduling control first and submitting each update together. Control P99 was 6.693, 21.949 and 4.371 ms.
- **Compare** VLALagBench (2611.03103)
- **Limits** The landings use measured response traces in closed-loop simulation. The separate PEAR and uni-robot-agent timing tests each replay one successful trajectory. Neither establishes a hardware success gain for a robot-use agent.
- **Source location** §§3.1, 4.3, 5.6, 7 and 8.2, Tables 5, 7c and 8. Policy Backbone submission loop lines 79–116
- **Next check** Match clocks and starts, then replay constant, shuffled and recorded delays to isolate the contribution of timing bursts.

### [GroundedRUA](https://arxiv.org/html/2612.41331v1#S3.T3) · A · L3

A controller can miss its target and still achieve the object goal, or reach it without moving the object. Recording both makes unnecessary retries and missed failures measurable.

- **Evidence** Our count of released BEHAVIOR-1K episodes gives 212/300 complete tasks. The authors report that 231 of 2,128 single-arm lifts marked reached failed to raise the object 4 cm. Of 591 marked incomplete, 359 did lift it. On 20 paired tasks, GPT-6.2-Sol Max completed 6 with minimal RGB and status, 12 after adding continuity guards and 15 with the full interface.
- **Compare** RUIBench (2611.31115)
- **Limits** The ablation samples tasks for mechanism coverage on one layout and seed. Hardware demonstrations switch to GPT-6.3 Astra. The audit uses privileged trajectories offline.
- **Source location** §§2.2–2.3, 3.1–3.5, 5, Tables 1–3 and Appendix A.2 plus episode table for instances 301, 306 and 308
- **Next check** Vary the lift threshold and required duration. Check whether correcting one arm reverses a subgoal already secured by the other.

### [AirDive](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37) · A · L3

Matched continuations distinguish protection of an already good grasp from rescue of a missed one. Injected faults and natural alarms favor different responses.

- **Evidence** We recounted 40 LIBERO-PRO lifts where two gripper alarms disagreed. Continuing and visual review each solved 29. Immediate and delay-matched retry policies each solved nine. Retry lost 20 successes and rescued none. Only 24 of the 29 remained valid throughout withdrawal.
- **Compare** Smoke Before Fire (2612.24820)
- **Limits** The 40 cases came from 735 lifts in 751 starts. Only 29 triggered an actual retry. In three separately forced misses a retry recovered one placement within 220 steps and two within 300.
- **Source location** Technical report pp. 31, 37–38, main paper Fig. 4, report archive replay/layouts.csv, replay/trials.csv and retry/trials.csv
- **Next check** Freeze the alarm and compare continuation, verification and retry on untouched layouts. Track surviving placements through withdrawal.

### [Demo2Sim2Target](https://github.com/Wen-HanHsieh/agentic-real2sim2real-dex/blob/583237a6471b98412c5b2b6efff130737e4e2c70/data/site_data.json) · A · L3

Matching the package across two simulators exposes a failure that a fresh local test misses.

- **Evidence** In plug run 22, the selected PPO package passed 31/32 local trials and 63/64 on the final local check. The target simulator scored the same package 4/8 and 1/8.
- **Compare** RLE-Bench (2609.34210)
- **Limits** Target feedback returned during development. These are small, unpaired simulator samples with different tests. No hardware trials.
- **Source location** d2s_target.tasks.plug.runs.22, s15–16 · run-22.json r1232, r1239, r1303
- **Next check** Freeze both evaluators, repeat across development runs and reserve new target layouts.

### [DeployBench (Factory)](https://robotdeploybench.org/protocol.html#scoring) · A · L3

Order success, retained output and productivity answer different questions. The monitor probe shows that regaining lost credit does not restart the progress timer.

- **Evidence** Of 165 trials across 11 systems, five orders and three seeds, none finished an order. Nine retained some units and 142 stopped without new progress. Best mean completion was 9.26%. The authors report 0.914% of expert throughput.
- **Compare** RUABench (2612.25287)
- **Limits** Inference pauses physics. Failures pay the full deadline. Public development seeds and different adapters limit comparisons. The replay table omits complete expert receipts.
- **Source location** YAM-5 /9 · Setup, Time limits, Scoring, Scope · 165 replay rows · protocol.py 21–124 · audit/deploybench-results.txt
- **Next check** Freeze the rules and interface. Test new arrival sequences under both clocks and track gains, reversals, recoveries and interventions.

### [DexTutor](https://github.com/dextutor/dextutor.github.io/blob/6a46e6e90994a35e71c45d47964b529c8b150a2f/index.html) · A · L3

Assess the quality of the check, the robustness of the teacher and the learning curve of its student separately.

- **Evidence** Agents solve 58 of 66 tasks. Only 27 programs pass at least nine of ten new layouts. On four pilots with 50 demos per source, the first recorded 90% success takes 44.44% fewer RL steps on average with agent data.
- **Compare** Agentic Data Curation (2612.06252)
- **Limits** One run per curve. The five-demo comparison on 29 tasks is inconclusive. No hardware success denominator is available.
- **Source location** Method and Findings 1–4 · index.html lines 300–429 · rl_curves.json
- **Next check** Freeze a separate test judge, repeat policy training and measure how many task programs yield robust students.

### [DRUA](https://github.com/SMU-DIGA/drua/blob/ffdc0ee4b172de23328ac4b158a2c097a1f83b56/index.html#L171-L179) · A · L3

Every first-round RoboCasa update passed the practice check. On the original five scenes per task, unseen single-step success still fell from 19% to 16% at generation three. Frozen versions let evaluators detect regressions that the developer missed.

- **Evidence** After five revisions, the authors retested frozen code on 20 fresh scenes per task in RoboCasa. Success rose from 12.0% to 26.3% on 20 unseen single-step tasks and from 0.6% to 3.1% on 16 multi-step tasks.
- **Compare** X-Harness (2611.34778)
- **Limits** One development run per round. The controller and its practice method changed together. There is no fixed-method control. RoboDojo and RUABench use a paused Isaac Sim 6.1 port and award partial credit.
- **Source location** Release ffdc0ee4, 28 December 07:43 UTC. Method lines 171–179, limits 190–196. data.json, benchmarks[0].gens and retest, first round.
- **Next check** Give two developers equal practice budgets. Freeze the practice tools for one, allow both to revise robot code and replay every generation on hidden tasks with matched scenes.

### [Robot Success Audit](https://github.com/oniani1/robot-success-audit/blob/8ea4998a70c662ad84290b3831125e6153621c85/basketball/paired-test/learning/README.md) · A · L3

Matched training runs show that both accumulated reward and the final score can prefer the policy that misses the physical event.

- **Evidence** Five matched imitation fits per arm reused 100 unseen Meta-World Basketball v3 layouts. Original versus edited demonstrations yielded 475 vs 476 credits in 500 trials, 357 vs 0 final credits and 0 vs 344 clean passages. The original earned more over 500 steps in all 469 jointly credited pairs.
- **Compare** RSIJudge (2611.08318)
- **Limits** Centering and releasing after first credit changed 81.5% of training actions. Any passage counted 475 for the edit, including rim overlaps. Measuring full return continues beyond the usual stop.
- **Source location** Paired learning study, lines 5–29. evaluation.csv by source, fit, layout, success, end, through, clean and total
- **Next check** Record first credit, release, contact-free passage and final state separately before ranking demonstrations.

### [Embodied Bench MuJoCo](https://github.com/SII-ZhangYiFei/embodied-bench-mujoco/blob/41966b6c623aa53077974a3365ea6abdc2757f97/docs/physics/scale/all.md) · A · L3

The paired results show how a simulator change can reduce task credit while increasing completions that pass contact checks.

- **Evidence** Across π₀ and π₀.₅ on 610 tasks with 50 starts each, changing simulation settings reduced task successes from 28,007 to 27,479 per 61,000 attempts. Successes within 5 mm penetration and 500 N resultant force per body pair rose from 13,251 to 24,981.
- **Compare** LIBERO-Industry (2610.16782)
- **Limits** Initial poses can differ at paired IDs. Reset checks, control, approach speed and contact response changed together. The thresholds are simulation diagnostics. Only 121,016 of 122,000 attempts reached a policy action.
- **Source location** all.md lines 5–7 and 32–63, all.jsonl episodes fields 0–6, vision.md lines 52–56 and scale_results.py lines 92–135
- **Next check** Cross the reset and control changes at matched physical starts and calibrate the contact diagnostics against hardware.

### [EmbodiInfer · Kernel tuning](https://github.com/BUAA-CI-LAB/EmbodiInfer/blob/3de90b810a0c1ae1b84ea9e8d3a726f8073c490f/docs/proposals/0008-kernel-tuning.md) · A · L3

Eight traceable kernel changes connect agent proposals to whole-policy timing, exposing how operator-level estimates overstate savings.

- **Evidence** On Jetson AGX Orin, Claude Code and Codex using DeepSeek-V4.1-Flash produced eight promoted kernels across six operators. Two runs per arm replayed 200 LIBERO-10 observations three times each. Mean π₀.₅ inference fell from 610.8 to 515.0 ms versus existing Triton, saving 95.8 ms against roughly 300 ms projected from individual operators.
- **Compare** Anydev-Auto (2612.10445)
- **Limits** Operators were selected by developers. Clocks were unlocked and checks used the same mixed precision. A separate GR00T test cut the GPU segment from 44.5 to 23.5 ms at batch eight, while four-H200 PPO medians were 14.7 vs 14.5 seconds per iteration.
- **Source location** Proposal 0008 §§4.4, 6, 9.1–9.3, lines 561–804. orin_pi05_r2/profile.json ops, evidence.run_id and decision.rounds. Benchmark index lines 217–232
- **Next check** Judge candidates against the deployed kernel and the complete policy. Then measure training time and closed-loop regressions under the same simulator load.

### [Epoch AI · RoboDojo audit](https://epoch.ai/benchmarks/robodojo-sim/review#scoring-errors) · A · L3

Task-level counterexamples and a ranking reversal make protocol changes material to evaluating robot agents.

- **Evidence** Epoch found scoring counterexamples on 11 of 42 tasks in the 2 December build. Separately, we verified 50 Astra attempts per task and setup. Reruns lifted sorting from 0 to 58.9 points and button pressing from 2 to 70. Restoring the originals lowers the five-category score from 28.97 to 24.74, below DM0.5 at 24.90.
- **Compare** Astra trials (2609.24170)
- **Limits** Constructed cases measure coverage gaps, leaving the frequency of wrong verdicts unknown. Sorting changed the waiting rule, prompt and call cap together. Later video checks were added for three tasks without automatically rescoring older runs.
- **Source location** Scoring errors, Bias in Evaluation Setup, 17 December response under Reruns, RoboProbe task attempts by layout
- **Next check** Freeze instructions, harness, budgets and judge versions. Pair valid and invalid actions across each rule boundary, then rescore saved trajectories under both judges.

### [FlowRUA](https://github.com/ZihengXu-Xukespear/FlowRUA/blob/e86d6774b166065e93fde8f5a7570d67bf7e4c21/README.md#L137-L152) · A · L3

Keeping physics live during a pause reveals how far a held object travels before the new command arrives. The controller’s deadline for accepting a change can dominate the result.

- **Evidence** We matched 45 PiPER interruptions across three simulated pause rules. Holding targets at speech onset completed all 45 revised tasks. Waiting for either final text or the planner reply completed none. Median block travel until reply was 9.3, 358.5 and 366.8 mm respectively.
- **Compare** StreamRUA (2612.26902)
- **Limits** All 90 late requests were rejected by this controller. The replay fixes decisions and delays. The physical previews use narration added after filming.
- **Source location** README lines 35, 64, 99–102 and 137–152. Interruption sweep lines 14–50, outcome sweep lines 104–146, controller lines 79–115 and two 135-row CSV files
- **Next check** Vary recognition latency and allow recovery after release. Include irrelevant speech. Count accepted revisions, unwanted stops and terminal task success separately.

### [Goal4Manip](https://github.com/yaoxinglin6/Goal4Manip/blob/e2438c1f121ccac4de1d6a6b842dd13ebe766321/results/r2_5ep/README.md#L3-L22) · A · L3

The two-image condition gave the lowest smoothed action loss for both policies but only 18 and 16 successes. Goal timestamps change what the student learns and which tasks account for the aggregate gain.

- **Evidence** At epoch five, changing the visual goal from the final frame to the current subtask endpoint raised π₀.₅ success from 29/200 to 36/200 but cut tasks with any success from six to three. OpenWAM rose from 31/200 to 37/200 while task coverage fell from five to four.
- **Compare** Planner context (2612.23105)
- **Limits** One training run per condition. References come from held-out demonstrations. The final image can reveal future opponent moves in tic-tac-toe. Matched no-goal controls were incomplete at export.
- **Source location** R2 result snapshot at 05:14 UTC, lines 3–22 and 47–61. Goal selection lines 177–238. Epoch-five episode and checkpoint tables.
- **Next check** Complete the aligned no-goal tests. Hold out task families and repeat training with new seeds, reporting gains and losses by layout.

### [mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76) · A · L3

The same harness change has a different payoff across models. Matching the starts reveals how many previously successful runs the new system loses.

- **Evidence** On 1,600 LIBERO starts held out during harness design, GPT-6 Astra solved 1,153 with mini-RUA and 1,013 with Codex. Switching added 287 successes and lost 147. For Opus 5.6 against Claude Code the counts were 60 gained and 52 lost.
- **Compare** Anatomy of Embodied Agent Harnesses (2612.33998)
- **Limits** Each pair shares the adapter and start. The agent must declare completion. Only GPT-6 Astra used an extra finish check in the release comparison. One scored run per side on familiar tasks leaves sampling variation unresolved.
- **Source location** Release comparison lines 8–76, 16,000 LIBERO episode rows, earlier finish-check comparisons rows 2–8
- **Next check** Repeat the changed outcomes with several sampling seeds and a fixed time budget. Vary the finish check separately.

### [OmniDive · Streaming](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement) · A · L3

Two streams at the same rate produce radically different outcomes. A separate held-out test shows that faster responses can leave recovery unchanged.

- **Evidence** At 19.6 Hz with eight denoising steps, indexing Cosmos 3-Nano actions by elapsed simulator steps raised LIBERO-10 success from 15/50 to 49/50. After disturbances, faster replacement scored 38/80 versus 27/80 on development tasks and 22/80 versus 23/80 on held-out tasks.
- **Compare** VLALagBench (2611.03103)
- **Limits** Blocking scored 50/50 at 9.2 Hz with paused physics and 30 denoising steps. Three-step replacement also shortened committed packets to two ticks. We checked code and author tables without rerunning the policy.
- **Source location** System 1, LIBERO-10 control table and held-out validation, BENCHMARKS.md §3, streamed_eval.py lines 420–457 and 575–639
- **Next check** Cross replacement depth and committed horizon. Timestamp actual commands and measure recovery on unseen perturbation tasks.

### [OpenETA-RL](https://github.com/OpenMOSS/OpenETA-RL/blob/647b6a352e55d4738d49c648504e3c6b23d4b5e5/README.md#L67-L94) · A · L3

Separating repeated action samples from distinct world starts changes what a transfer score can establish. The RL release has a distinct objective, evaluation protocol and results from η₀.

- **Evidence** Across 50 RoboTwin tasks the project reports 66.0% after reinforcement learning, with 67.1% on 17 held-out tasks and 65.5% on 33 training tasks. The published Full-Bench roster has 438 variants with five seeds each. OOD-72 repeats one seed eight times per variant.
- **Compare** ETA0 (2612.40976)
- **Limits** The release assigns one harness to each listed variant. Neither roster alone establishes a paired comparison across all five harnesses. We checked the schedules and scoring paths without reproducing reported scores.
- **Source location** README lines 67–94, 176–195 and 220–234, control_v1_plan.py 250–289 and the two evaluation rosters
- **Next check** Cross the same starts with every harness, freeze the prompt and criterion visibility, and report both first-attempt and valid-only success.

### [PyRUA-Coder · RoboLab-120](https://huggingface.co/datasets/DAGroup-PKU/PyRUA-Coder-1.0-robolab-eval-results/blob/0e54af6c012e5d2db3cb5ae47030576b659269c4/results.jsonl) · A · L3

A progress score can saturate before the success condition holds. Preserve the two verdicts and the reason execution stopped.

- **Evidence** We matched 771 successes in 1,200 RoboLab runs. Mean progress was 0.770. In 57 failures the score was 1.0, including all ten drill trials. The drill subtask rewards gripper contact. Completion also requires clearance above the table.
- **Compare** OpenRobotHarness · RoboLab (openrobotharness-robolab120)
- **Limits** Each task repeats one scene with ten sampling seeds. The ten drill state archives confirm the final score. Other tasks have different conditions. We did not infer a scoring defect or rescore physical motion.
- **Source location** 1,200 rows, ten PickDrillTask state records, task lines 17–40, conditions 216–257, submission rules 64–69
- **Next check** Check contact and clearance at the same tick and vary the initial scene separately from sampling.

### [Qwen4 timing study](https://github.com/siddhartha-yz/RUA-research/blob/e089a95f044e28a613e9a4193092d6667098e3ec/results/qwen4-rolling/tempo/grace.md) · A · L3

The same decisions under two delivery schedules separate missed deadlines from wrong decisions. The advantage nearly disappears with a longer deadline.

- **Evidence** Keeping ordinary Qwen4 decisions and substituting accelerated delivery times raised placements from 92 to 118 of 132 by 12 seconds. By 20 seconds the counts were 121 and 122. In a separate test, early movement lifted the wrong item 35/192 times versus 10/192 when waiting.
- **Compare** AsyncRUA (2612.35234)
- **Limits** The timing swap is a post hoc 50 ms simulation replay. Only 132 of 144 cases produced both decisions. The extra eight seconds extend timed-out trajectories. Live arms generated fresh reasoning.
- **Source location** grace.md paired timing swap and 20-second extension, brief-times.gz plain.identical and plain.exchange, grace.gz, contest_final.md first two rows
- **Next check** Predeclare multiple deadlines and report wrong lifts and sustained placements alongside paired live and replay results.

### [Rehearse-4B](https://huggingface.co/datasets/zcheng256/Rehearse-4B-Data/blob/487dafd74032baa849eced35c4a51f57eb723c2d/README.md#L232-L248) · A · L3

Paired outcomes show how often extra training replaces an earlier success with a different one. The net gain is small relative to the changed outcomes.

- **Evidence** With the same final supervised training budget, adding 64 visual updates changed LIBERO completions from 1,708 to 1,743 on 2,000 matched starts. We counted 164 gains and 129 losses. Long tasks contributed 79 gains and 57 losses.
- **Compare** RUA Leaderboard · LIBERO (rua-leaderboard-libero)
- **Limits** One checkpoint per branch and more total optimization in the visual branch. The 400 development cases overlap the full panel. Archived states come from action replay.
- **Source location** Training data card 154–174 and 232–248, model card 40–65, two 2,000-start tables and evaluation rows
- **Next check** Match total updates across several training seeds and test starts outside the development panel.

### [RoboDeploy-0](https://www.midcentury.xyz/blog/robodeploy-0#comparing-llm-agents-across-environments) · A · L3

Matching hardware to paused and running simulations exposes how aggregate fit, cell errors and deployment rankings differ.

- **Evidence** Across eight LLM agents and five tasks, switching to asynchronous physics reduced mean signed bias from +7.00 to +3.25 points and mean absolute error from 22.50 to 20.25. Four cells improved, 34 tied and two worsened.
- **Compare** Demo2Eval (2612.33436)
- **Limits** The 3,000 trials across 20 systems were planned. Cell denominators are missing. The report counts ungraded hardware results as zero. Mean agreement does not guarantee accuracy at a given station.
- **Source location** How we tested · Results · Comparing LLM Agents across environments · Comparing the two simulation clocks · audit/robodeploy-results.txt
- **Next check** Publish trial counts and missing outcomes. Validate model choices for each workstation on hardware.

### [RUA-Arena](https://arxiv.org/html/2612.37516v2#A4.T1) · A · L3

Practice effects diverge by embodiment within an ablation limited to one model and six task families.

- **Evidence** The authors added 546 ablation evaluations. Across six task families and 36 held-out conditions using GPT-6.3 Astra, the stateless baseline passed four. Raising the practice cap from zero to six per family raised EmbodiedEvo from 16 to 22 passes and RPent from 14 to 23. Recounting EmbodiedEvo by family gives 13/18 to 11/18 single-arm versus 3/18 to 11/18 bimanual.
- **Compare** RoboRSIBench (2612.25122)
- **Limits** Standard Astra episodes allowed 35 end-effector commands and 720 seconds. Practice could stop early. The panel covered one model and 6 of 30 families with one layout per condition. Development compute differed. This cannot establish universal transfer or recursive improvement.
- **Source location** §§3–5, Table D.1 and paired practice exports
- **Next check** Repeat independent practice and freezing on 278 reserved instances, reporting arm-specific regressions, development cost, test-time writes and retry permissions.

### [RUA-FactoryBench](https://github.com/terrense/aubo-rua-mujoco-bench/blob/fb62884ec3b365946e3bff3488eea254a16d69b0/docs/recovery.md#L9-L38) · A · L3

Simulation found a useful action. A memory rule requiring the main run to confirm that action then prevented any example from entering the library. Each decision needs its own outcome.

- **Evidence** After 12 failed start presses, DeepSeek Flash proposed retrying eight times. All eight retries moved the loaded conveyor in simulation against a matched wait. The agent chose to wait every time. None of the 12 orders shipped.
- **Compare** RUABench (2612.25287)
- **Limits** One starting state, one run per condition. The strict memory stayed empty. Earlier simulated successes plus a fresh forecast restarted the conveyor on 2/10 matched frames in a separate test that stopped before delivery.
- **Source location** MuJoCo 3.3.7, D01 layout 0 seed 1000. Paired recovery lines 9–38, one-step tests 40–53, audit 64–65. Memory admission lines 60–81.
- **Next check** Repeat on new layouts with fixed submission times. Follow every selected retry to delivery and credit the controller that actually stopped the machine.

### [RUA Leaderboard · RoboDojo](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/data/robodojo/agents.json) · A · L3

Equal trial counts can conceal different layouts. Identify shared starts before comparing methods, then identify which were unseen by both.

- **Evidence** Each submission lists 2,100 attempts. Only 2,073 layout IDs match. PyRUA-Coder succeeds on 682 common IDs and SPAR on 288. Of those, 215 are shared, 467 unique to PyRUA and 73 unique to SPAR.
- **Compare** PyRUA-Coder 1.0 (2612.17172)
- **Limits** The authors report 554/920 on starts seen during supervised training and 146/1,180 on held-out starts for PyRUA. Their episode file lacks exposure labels. The models, interfaces, cameras and stop rules differ.
- **Source location** Both protocol notes, README 94–102, two 2,100-row CSVs, PyRUA submission and results.jsonl
- **Next check** Release training membership and replacements by sample. Repeat on common unseen layouts with the same renderer and stopping authority.

### [S²Ctrl](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/README.md#L32-L61) · A · L3

On a separate 2,000-start subset, adding the gate cut interventions from 21.90% to 7.85%. Rescues fell from 111 to 75 but losses fell from 197 to 19. A judge that counts only rescues would prefer the worse controller.

- **Evidence** Across 10,000 paired LIBERO and LIBERO-Pro starts, success rose from 67.71% to 70.31%. Moving objects to new positions helped most (+7.80 points). Changing object identity hurt (−1.25 points), with 19 rescues and 53 losses among interventions.
- **Compare** Judgment-in-the-Loop (2611.30188)
- **Limits** The controller accepts cached anchors or a live call. It writes zero to the VLM stall field as a constant. The table and code alone cannot establish measured real-time stalls or identify the clock behind each result.
- **Source location** Paired results and ablation lines 32–61. Live option lines 135–147. Controller lines 158–173, 231–234, 352–411 and 524–545. Paired counting lines 30–55.
- **Next check** Publish every paired outcome, capture and arrival times, and actual steering events. Repeat with live and cached anchors on identical starts.

### [SolveSim2Real](https://github.com/Ido-Zuk-Git/solvesim2real/blob/7f4e4b279769fe1434a96dd55038cf4131c7bffa/contributions/robocasa/open-drawer/2026-12-26-nevobiton8-r1/cases/open_drawer-R01/ruling.md#L36-L60) · A · L3

A missing physical effect and a change in benchmark outcomes need separate evidence. The gripper model and the mix of one-finger grasps influenced which trials exposed the defect.

- **Evidence** Adding 14.6 N of closing force over the first 36 mm of drawer travel reversed 2/24 planned outcomes. Including exploratory seeds raised that count to 11/48. The separate judge reported zero reversals on 24 fresh pairs.
- **Compare** SimuGuard (2610.41857)
- **Limits** The force and travel come from different references. A stronger coupled gripper still opened the drawer on seed 14 with the change. The registry records a modeling defect, no human verdict and no accepted fix.
- **Source location** OpenDrawer R01 ruling lines 3–16 and 36–60, demo.diff lines 26–38, flips and replay tables, registry
- **Next check** Predefine groups by grasp type, measure actual drawer force against travel, then vary the hand and drawer independently on fresh starts.

### [TensorOrbit](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-follow-the-learning-process) · A · L3

Learned simulation supports program development with promising hardware outcomes. Trial budgets and complete revision histories remain unavailable.

- **Evidence** Within each trial the program acts on predicted camera views. Across trials Astra edits the program. Over 10 tasks with 10 layouts each, the authors report 85% physical success after developing in TensorOrbit, 47% after reconstructed simulation, 88% after real practice and 97% for online execution.
- **Compare** ACE-CaP-0 (2611.16872)
- **Limits** We inspected selected replays and action files. The report omits the complete edit history, trial budgets and paired hardware outcomes. A successful replay still shows a distorted bin rim.
- **Source location** §§2.1–3.4, 4.2, 5.1 · zipper and tissue replay records · four learning conditions
- **Next check** Run the previous and revised programs on the same unseen starts in both worlds. Count fixes and regressions separately.

### [VersalScope](https://github.com/LatentVerseTech/VersalScope/blob/3e8ffcc278303b252aceadc5029bf10d943aca79/README.md#L30-L54) · A · L3

Instruction following and physical success remain separate. The release fixes a units error in the first measure while keeping the 1,800-job roster unchanged.

- **Evidence** The revised release reports 19.0% ARX success for Versal, up from 16.1%. Familiar instructions rose from 23.0% to 28.7%, while novel instructions stayed at 9.3%. The corrected summary returns 50 for synthetic IF scores of 0 and 100.
- **Compare** IFRoboEval (2612.38776)
- **Limits** The release also changes the numerical precision of inverse kinematics. Published tables changed without paired logs. Neither the scoring fix nor the precision change alone explains the new success rates.
- **Source location** 27 December README lines 30–54, metrics.py 167–185, curobo_planner.py 766–777 and the same selection.json
- **Next check** Rescore identical traces first, then compare the two motion planners with frozen policy weights and paired starts.

## This update

Counts include added and revised nodes. A paper and its attached resources share one grade.

### Papers · 18

- Added · A · L3 · [mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76)
- Added · B · L3 · [Native-RUA · LIBERO splits](https://github.com/Littleor/RUA-Leaderboards/blob/5cce9f3166d46007e86b2b380c34ada27a8a3d51/data/libero/agents.json#L160-L272)
- Added · A · L3 · [RUA-FactoryBench](https://github.com/terrense/aubo-rua-mujoco-bench/blob/fb62884ec3b365946e3bff3488eea254a16d69b0/docs/recovery.md#L9-L38)
- Added · A · L3 · [S²Ctrl](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/README.md#L32-L61)
- Added · B · L3 · [SGR-WAM](https://github.com/AlanLiangC/SGR-WAM/blob/33152c58ebe381a123873f190c5ab420802d0e2e/docs/results.md#L69-L88)
- Added · A · L3 · [DRUA](https://github.com/SMU-DIGA/drua/blob/ffdc0ee4b172de23328ac4b158a2c097a1f83b56/index.html#L171-L179)
- Added · B · L3 · [Franka RSI v7.2](https://github.com/rocos-sia/code-policy/blob/1f6563d1863fab3ea534a67c1d6a5b4bd5c13d97/docs/RSI_V7_2_REPORT.md#L47-L71)
- Added · A · L2 · [DM1-Flash](https://raw.githubusercontent.com/dexmal/opendm/68804d3efef1b905d115448aad725c11e43d6dd4/docs/paper/DM1-Flash-Towards-Dexterous-Intelligence.pdf#page=16)
- Added · B · L3 · [Telos](https://github.com/RezusDarsus/Telos/blob/edef57c116e12383d95abe20c9a43c17fe8ea75f/results/matched-training/REPORT.md#L3-L19)
- Added · B · L3 · [robocoder](https://github.com/jdoseph/robocoder/blob/bf34d873710789b7d140b7527abbe60ce3b8538e/README.md#L58-L67)
- Added · B · L3 · [Chamber](https://github.com/tsinghua-fib-lab/chamber/blob/bd09d29ce740fedce018b80076ef706b426e251f/reports/live_model_eval.md#L39-L54)
- Added · A · L2 · [WorldComposer](https://arxiv.org/abs/2604.15805v2)
- Added · B · L3 · [LabReplica](https://github.com/ScienceOL/LabReplica/blob/76139cf976b5bc3108055dab52e70ae3abdc6d3d/README.md#L34-L51)
- Added · B · L3 · [Real2Sim Benchmark v1](https://github.com/WGeorgezzzz/real2sim-benchmark/blob/6f851d78503581745d99e327ef26bde5cdfd6375/results/run_20261228_v1_summary.json#L1-L108)
- Added · B · L3 · [Chem6 both20](https://github.com/LiweiCheng1203/real2sim_eval/blob/63c275d80fd54ad32f7889e8563bfc1a1b42e1ed/ade/README.md#L49-L68)
- Added · A · L3 · [SolveSim2Real](https://github.com/Ido-Zuk-Git/solvesim2real/blob/7f4e4b279769fe1434a96dd55038cf4131c7bffa/contributions/robocasa/open-drawer/2026-12-26-nevobiton8-r1/cases/open_drawer-R01/ruling.md#L36-L60)
- Added · B · L3 · [RoboSimStudio](https://arxiv.org/abs/2610.18835v2)
- Revised · B · L3 · [OraSim](https://github.com/yunbeiz/OraSim/blob/025add4400ecd62e43cdffa57d729c11cbff2846/benchmarks/robotwin/README.md#L7-L61)

### Other resources · 3

- Added · Attached to Native-RUA · [Native-RUA · LIBERO rollouts](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-libero-eval-results/blob/4ed5001bbb59404ec51ec8ff6cdd121a32b9437e/results.jsonl)
- Revised · Attached to PRIORA · [PRIORA · RoboColiseum II](https://github.com/EchO-NN/PRIORA/blob/cdb7b16cfbfa9fdfb2e6ed2418e9eff828197569/README.md#L26-L45)
- Revised · Attached to Fast-RUA · [RUA-Scope · RoboDojo](https://huggingface.co/datasets/EricsXt/RUA-Scope-RoboDojo/blob/3efd0b38f94981c2741a9b19d2c35bc7a7204788/README.md#cli-v24-evaluation)
