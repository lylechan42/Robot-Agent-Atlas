# Robot Agent Atlas · Reading list · 2026-12-23

[Research notes](../updates/README.md) · [Decisions](decisions.tsv) · [Review guide](../AGENTS.md)

637 papers and reports · 245 related resources · 0 unrated papers

S 32 · A 136 · B 239 · C 230

155 updates · 0 awaiting review (0 papers)

- S exceeds the suggested reading budget by 12. Check for overlapping work.
- A exceeds the suggested reading budget by 76. Check for overlapping work.
- B exceeds the suggested reading budget by 89. Check for overlapping work.

## Reassessments

1 changed, 106 unchanged, 0 unresolved.

- **StreamingRUA** · B → A · B to A after reviewing the six clock settings and the contact intervention together. They separate correct replies, dispatch and collision geometry in an actionable evaluation. The shared catch result counts once across both manuscripts. The pooled tempo sweep motivates a robot-only breakdown. Separate controls on dispatch and contact geometry still warrant A. (2026-12-23 · Triggered by 2612.08593 zenodo-25306657 · [Table 1, §7, Fig. 5, prior Zenodo 25306657 Fig. 8](https://arxiv.org/html/2612.37232v1#S1.T1))
- **Act-Observe-Rewrite** · C → C · This early whole-program rewrite is a useful baseline. It lacks controls for task hints and retry budgets that the new study shows can matter. (2026-12-23 · Triggered by 2611.06863 orbit-replays tensororbit · [§§4–5, 6.2–6.3, 8, Tables 2–3](https://arxiv.org/html/2603.04466v1#S6.SS2.SSS0.Px1.p6.1))
- **CaP-X** · B → B · LOGIC still isolates geometric branching at equal budget. Freezing the first success in TempoPlan leaves CaP-X useful as a program-reward baseline. (2026-12-23 · Triggered by 2612.30258 2612.36513 · [§§2.1, 5, Table 4](https://arxiv.org/html/2603.22435v2#S5.T4.6.1.4))
- **ENPIRE** · S → S · COHERE tests unattended resets. ENPIRE remains the cross-project test of whether prior development records help the next project. (2026-12-23 · Triggered by 2612.27471 · [§§2.1–2.2, 3.1–3.3, 4, Fig. 7](https://arxiv.org/html/2606.19980v2#S3.SS1.SSS0.Px1.p1.1))
- **ASPIRE** · S → S · Raiden turns ASPIRE successes into student data on one task. The original cross-task test still establishes how a skill library helps the next task. RoboAuto improves search within a task. ASPIRE retains its distinct transfer test of a skill library accumulated across tasks. (2026-12-23 · Triggered by 2610.36533 2612.36361 raiden-sim · [§§2.2–2.4, 3.5, 5, Tables 8–9](https://arxiv.org/html/2607.00272v2#A3.T8))
- **Agentic Real2Sim** · B → B · Swim2Real proposes parameter updates and apple picking pools fitted distributions. The 500 DROID replays retain broader coverage of reconstruction failures without a held-out robot transfer test. (2026-12-23 · Triggered by 2603.20827 2612.03552 · [§§III-A, IV-A–B, V](https://arxiv.org/html/2607.19190v5#S4.SS2.SSS0.Px1.p1.1))
- **HINT** · B → B · TSV fixes simulated plans and changes the whole harness on hardware. HINT retains a direct update-frequency comparison. (2026-12-23 · Triggered by 2612.24688 · [v4 §§III–V, Tables I, V–VI](https://arxiv.org/html/2609.02653v4#S4.T5))
- **Show-Harness** · C → C · Short moves often exhausted the RUA-RSI budget. Keep this as an interface-granularity control, with limited evidence for a cross-framework ranking. (2026-12-23 · Triggered by rua-rsi · [§3.2, §5.3.1, §6](https://arxiv.org/html/2609.10522v1#S3.SS2.p1.1))
- **123 Rounds** · S → S · RUA-RSI checks whether skills compile before carryover. The 123-round failure still tests whether locally accepted changes compose into a complete solution. (2026-12-23 · Triggered by rua-rsi rua-rsi-code · [§§2–3, 6–7, Figs. 1, 5, Table 5](https://arxiv.org/pdf/2609.31760v1#page=18))
- **RLE-Bench** · S → S · The paired gate screens candidates. Hidden evaluation with a fixed development budget remains a distinct test. (2026-12-23 · Triggered by roboagentlab-platform · [§§3.3, 4.3, 5, Fig. 5](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1))
- **NavHarness** · C → C · Etak revises benchmark margins without isolating local goal selection. Retain NavHarness for its narrower subgoal test. (2026-12-23 · Triggered by 2612.30218 · [§§3.2–3.5, 4.4–4.5, Table 3](https://arxiv.org/html/2609.39915v1#S4.SS5.p2.1))
- **PyRUA-Lean** · B → B · The finish fix protects episode accounting. There is no rerun of the original success comparison. (2026-12-23 · Triggered by github-dagroup-pku-pyrua-lean rua-scope-eval · [§§3.4–3.5, Table 2, §6](https://arxiv.org/html/2610.01939v2#S3.SS5.p1.1))
- **RPG** · B → B · The relevant v2 results are unchanged. RPG uses privileged diagnostics and regression tasks, a useful contrast with RUA-RSI building from initial observations. (2026-12-23 · Triggered by 2610.02204 rua-rsi · [§§III-B–D, IV-E, Table V, Appendix A](https://arxiv.org/html/2610.02204v2#S4.SS5.p4.1))
- **OpenRUA** · A → A · LongRua-Mech exposes censoring by external termination. OpenRUA remains a baseline for native robot access and control over termination. (2026-12-23 · Triggered by 2612.36158 longrua-code · [§3, Table 1, §5](https://arxiv.org/html/2610.02459v1#S4.SS2.p2.1))
- **Video2World** · A → A · A displayed trajectory or agreement statistic cannot isolate compensating errors as a scene and controller swap can. (2026-12-23 · Triggered by 2612.26425 orbit-trajectories · [§§3.3, 10.1, Tables A13, A15, §13](https://arxiv.org/html/2610.04432v3#S10.T15.4.3))
- **Agentic RSR** · C → C · Eight hardware successes among ten simulated successes measure conditional transfer. This does not estimate cross-task correlation as in X2Real or isolate hardware calibration. (2026-12-23 · Triggered by 2603.20827 2609.27449 2612.12589 · [§§3.1–3.3, 4.4, Table 4](https://arxiv.org/html/2610.10479v2#S4.SS4.p4.1))
- **RAX** · A → A · CORES confines RAX exploration to simulated arms. Its end-effector interface limits whole-arm drawer closing. This leaves the original on-robot exploration test intact. (2026-12-23 · Triggered by 2611.33158 2612.31577 omniact-bench-data · [§§3.3–3.5, 5.3.1, Table 7](https://arxiv.org/html/2610.22496v1#S5.SS3.SSS1.p1.1))
- **FlashRT-PAI** · A → A · The paired Orin request and the PipeKV pipeline leave the cost of restoring an interrupted context unresolved. FlashRT-PAI still isolates that cost. (2026-12-23 · Triggered by 2611.37129 2612.37657 engine-orin · [§§4.1–4.5, Tables 4, 6–7, App. A.2, Tables 10–12](https://arxiv.org/html/2610.24349v2#S4.T6))
- **LIBERO-Dynamic** · A → A · The three conveyor studies isolate added output, action horizon and speed distribution. LIBERO-Dynamic retains the 40-task update-rate and starvation contrast under fixed latency. VSAP uses projected true features and zero latency. Its controller ablation is useful, while the benchmark still supplies the calibrated queue comparison. The frequency crossover and one-sided foosball delay make the separation of starvation from stale commands worth retaining. TSV adds evidence for policy history under motion. The benchmark still provides independent queue control. (2026-12-23 · Triggered by 2608.14379 2610.16782 2611.30637 2612.15836 2612.24688 2612.25945 2612.36946 · [§§3, 4.2, 5, Fig. 4, App. A](https://arxiv.org/html/2610.24579v1#S4.SS2.p3.1))
- **CUE** · B → B · ASBI selects informative trials and FrankaTwin holds out excitation profiles. CUE actively targets the worst-fit region and checks unseen ball placements, retaining a distinct acquisition rule. (2026-12-23 · Triggered by 2510.15331 frankatwin-sysid · [§2, Fig. 1](https://arxiv.org/html/2611.02691v1#S2.SS0.SSS0.Px1.p1.1))
- **VLALagBench** · A → A · Longer chunks prevent starvation but can delay use of new observations. The 20 Hz moving-plate experiments separate stale observations from update frequency, complementing the new timing and speed studies. Hardware timings and ranking tests complement the controlled moving-plate experiment, which still isolates policy lag at a fixed target speed. (2026-12-23 · Triggered by 2608.14379 2611.30637 2611.32233 2612.08038 2612.25945 asyncrobosim lagen-calibration · [§§3.5–3.6, 4.1–4.4, Fig. 8b, App. D Table 6](https://arxiv.org/html/2611.03103v2#S4.SS3.p4.1))
- **PyRUA-DataFarm** · A → A · INVAR and RoboRender reuse motion in different ways. Separate calibration, rendering and review costs still matter for deciding when to buy another view of an existing path. (2026-12-23 · Triggered by 2606.27375 2606.30645 2610.09254 2612.23888 abc-replay abc-sim-224 · [§§4.3–4.6, 5, 6.1–6.2, Fig. 4, Table 4](https://arxiv.org/html/2611.05320v1#S6.SS1.p1.1))
- **VLA inference bottlenecks** · B → B · The Orin regression confirms the need for full measurements. The earlier survey retains its distinct cross-device comparison. (2026-12-23 · Triggered by 2611.37129 engine-orin · [§§3.1, 5.2–5.3, 6, Apps. C, G–H](https://arxiv.org/html/2611.06710v1#S5.SS3.p1.1))
- **RSIJudge** · S → S · Connections, tolerances and retained output depend on the judge. RSIJudge separately regrades identical trajectories and finds that an advantage from seeing the verifier disappears. LongRua-Mech tests whether declarations can be observed. RSIJudge separately tests whether changing the verifier reverses an apparent improvement. (2026-12-23 · Triggered by 2611.41336 2612.36158 deploybench deploybench-code · [§§3.1–3.4, 4.2, 5, Table 1, Fig. 5](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1))
- **Embodied First Exam** · S → S · CoMeBench separates history-sensitive tasks. The independent controls on retry access and simulator truth still address a different source of advantage. Paired admission still needs an exam insulated from editing. (2026-12-23 · Triggered by 2612.36576 roboagentlab-platform · [§§2.1, 3.2, Fig. 11(a), Appendix G, Table 5](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1))
- **H2E** · B → B · The v5 ablation now covers 3,189 episodes. Final-node-only stop labels win after one round and trail after two. Training repeats and transfer tests are needed to resolve that reversal. (2026-12-23 · Triggered by 2611.16246 · [v5 §§4.1–4.6, Tables 4–8, §5](https://arxiv.org/html/2611.16246v5#S4.T8))
- **ACE-CaP-0** · A → A · The charger experiment tests when to request simulation, a different decision from developing entirely in a learned world. Each condition still has one development run. (2026-12-23 · Triggered by 2610.36533 2611.06863 orbit-replays tensororbit · [§§2.2, 3.3, Fig. 4](https://arxiv.org/pdf/2611.16872v1#page=5))
- **Grid · Agentic Robotics** · A → A · RoboAide changes household requests and openings. The framework still explains why physical completion and user intent need separate tests, without a cross-station validation of its own. (2026-12-23 · Triggered by roboaide · [§2 Fig. 5, §§3.3, 4.3](https://arxiv.org/html/2611.18359v3#S4.SS3.SSS0.Px5.p1.1))
- **PEAR** · S → S · FlashRobo and Robota-PD both build on PEAR. The new catalog separates interruptions and unexecuted actions, strengthening the case for retaining the base training comparison. The lower-budget Stage 1 reproduction cannot resolve PEAR’s original transfer result. (2026-12-23 · Triggered by 2612.36461 flashrobo-code oar-pear-libero robota-pd robota-pd-replay · [§§3–5, Fig. 4b](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1))
- **ForceHarness** · B → B · ForceDuplex adds revocation and jam recovery. ForceHarness still isolates how a frozen model receives force feedback. (2026-12-23 · Triggered by 2612.36391 · [§§3.2–3.3, 5.1, Table 3](https://arxiv.org/html/2611.21099v1#S5.SS1.SSS0.Px2.p1.1))
- **Real2Worlds2Real** · A → A · The fixed demonstration budget tests scene diversity. PneuTac instead controls the amount of augmentation while changing its source. (2026-12-23 · Triggered by 2609.38418 · [§§3.1–3.3, 4.2, Fig. 4](https://arxiv.org/html/2611.31098v2#S4.SS2.SSS0.Px2.p1.1))
- **X-Harness** · S → S · VSAP fixes phases and TempoPlan freezes a program. X-Harness still varies when a deployed model can intervene or rewrite a response. TensorOrbit leaves deployment calls unspecified. The harness comparison retains its separate controls on the timing and frequency of interventions. (2026-12-23 · Triggered by 2612.36513 2612.36946 tensororbit · [§3.2, §5.3, Fig. 8](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1))
- **PCW** · A → A · The order monitor revokes lost credit and RoboBuilder measures post-join precision. PCW injects failures on six tasks and tests the agent’s own ability to detect and redo invalidated steps. (2026-12-23 · Triggered by 2611.41336 deploybench deploybench-code · [§§3.4, 4.3, Figs. 3–5, Table S4](https://arxiv.org/pdf/2611.36808v1#page=8))
- **Tactile oversight** · C → C · TouchICL tests interruption and cross-round losses directly. The earlier tactile program remains interface context. (2026-12-23 · Triggered by 2612.37035 · [§§3.2–3.3, 4.1–4.4, Fig. 4, Table 3](https://arxiv.org/html/2611.38632v1#S4.SS2.SSS0.Px1.p1.1))
- **RoboAgentLab** · A → A · Order accounting is reproducible, but the expert split lacks linked episode verdicts. RoboAgentLab covers rehearsal and revision acceptance together and exposes a similar need for trace provenance. RoboRAS exposes parameter draws and runtime application. RoboAgentLab adds rehearsal and version acceptance, relevant to testing changes in randomization settings. Hidden losses in HiPhys-RSI reinforce the need for versioned tests. RoboAgentLab provides concrete cases where a change loses a previously working behavior. An optional sign test and paired counts aid admission. No independent gain from adopting the gate has been shown. (2026-12-23 · Triggered by 2612.35965 deploybench-code deploybench-expert-v1 roboagentlab-platform roboras-saep · [§6 p.34, Fig.13 p.35, App. B.1–B.3 pp.76–77 · 908d969e8 vs 04b86412e · HF 4583ac36 / 878e701a · roboagentlab-zh.md](https://arxiv.org/pdf/2611.39431v1#page=77))
- **Code2RSI** · B → B · ASBI selects pouring experiments by information gain. Code2RSI ablates physical checks inside reconstruction skills and still measures reconstruction quality rather than uncertainty coverage. (2026-12-23 · Triggered by 2510.15331 · [§§3.2–3.3, 4.3, Tables 2–3](https://arxiv.org/html/2611.40749v1#S4.SS3.p4.1))
- **RA-RT** · B → B · The new work defines stopping windows and action horizons. RA-RT tests serial versus overlapping schedules with an execution guard. Its 200-second completion rate does not identify accepted units per hour. (2026-12-23 · Triggered by 2611.32233 2612.25945 deploybench · [§§3.1, 4.1–4.4, Table 2](https://arxiv.org/html/2611.40946v1#S4.T2.23.1))
- **Harness²** · S → S · AgenDexGrasp revises geometry programs. Harness² remains the reference for training a skill, distilling it and testing replacements one stage at a time. Physical schemas and program edits complement the staged teacher-to-student replacement test. (2026-12-23 · Triggered by 2611.39251 2612.37328 2612.37604 · [§§3.3–3.4, p.9 Table 4](https://arxiv.org/pdf/2611.41846v2#page=9))
- **RoboSimReady** · S → S · Genie Sim evaluates contact and scores while RoboRAS calibrates the robot. RoboSimReady still tests validators on paired intact and damaged assets, separating loading from navigation and manipulation. A changing validator and a stability metric both benefit from RoboSimReady’s controlled asset faults. TwinTrial tests outcome agreement with hardware. Deliberate asset corruption remains an independent way to locate gaps in a verifier. (2026-12-23 · Triggered by 2610.11322 2611.15020 2612.03411 2612.13621 2612.26425 2612.34577 roboras-saep usdcraft-daily usdcraft-physics · [§§3.1–3.3, 4.2–4.3, 6.1, 7, Fig. 5 · b435282 / workcell.py](https://arxiv.org/html/2612.00957v1#S6.SS1.p3.1))
- **TouchMem** · B → B · TouchICL adds simulated revision histories. TouchMem still tests a narrow skill revision on hardware. (2026-12-23 · Triggered by 2611.39251 2612.37035 touchicl-pairs · [§3.3, Appendix A.1, Table S2, Appendix B.4](https://arxiv.org/html/2612.01109v1#A2.SS2.p1.1))
- **Online distillation** · B → B · The extra rollout batch is incomplete. LoopEngine uses episode outcomes while teacher labels on student prefixes remain a separate comparison. (2026-12-23 · Triggered by 2612.06147 loop-rua · [§3, Table 2](https://arxiv.org/html/2612.03077v1#S4.SS2.SSS0.Px1.p1.1))
- **DexScale** · A → A · The grasp program expands configuration coverage. DexScale measures the time to observe a reward edit in an already running learner. (2026-12-23 · Triggered by 2612.37328 · [§§III-D, V-A, Fig. 2](https://arxiv.org/html/2612.04162v2#S5.SS1.p2.1))
- **PAT** · A → A · H2E broadens navigation ablations. PAT holds orchestration fixed and labels achieved subgoals, isolating a different training signal. (2026-12-23 · Triggered by 2611.16246 · [§§3.2, 4.3, Fig. 3](https://arxiv.org/html/2612.04896v1#S4.SS3.SSS0.Px1.p1.1))
- **RoboIntervene** · A → A · Duplex C2 supplies a denominator for unassisted attempts. The original snapshot branches preserve intervention, handback and unsuccessful recovery. (2026-12-23 · Triggered by 2612.24820 duplex-c2 duplex-c2-attempts · [§§3–5, Figs. 4–5](https://arxiv.org/html/2612.05133v1#S5.p8.1))
- **Fast-RUA** · A → A · The OAR archive is selected. Neither its counts nor the new token comparisons replace Fast-RUA’s five-task physical comparison. Desktop acceleration can leave completion flat. Fast-RUA still tests post-training with a common physical interface. The selected RUA-Scope excerpts cannot estimate the online pass rate. (2026-12-23 · Triggered by 2609.40284 2612.36461 2612.36607 flashcua flashcua-live oar-fast-rua robota-pd rua-scope-eval · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **Agentic Data Curation** · S → S · Task scaling, reward transformations and repair all affect the learner. The original test of using student failures to change the generator remains distinct. Extra renders can help at fixed motion coverage, while feature alignment depends on mixture. Student-driven generator revision still needs its own intervention. (2026-12-23 · Triggered by 2603.16861 2604.13645 2610.09254 2612.23888 2612.35592 2612.36350 2612.36489 · [§§3.2–3.4, 4.2, Tables 2–4, Fig. 4](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1))
- **Genie** · C → C · Unattended resets in COHERE add no new test of Genie’s repeated completion checks. Keep it as background on persistent deployments. (2026-12-23 · Triggered by 2612.27471 · [§§3.3, 4.5, 5, Appendix F, Table F1](https://arxiv.org/html/2612.06958v1#A6.p3.1))
- **Cléo** · S → S · BoTBench fixes hardware policies during revision. Autonomous training and deployment remain distinct evidence in Cléo. (2026-12-23 · Triggered by 2612.37604 · [§§3.1–3.4, 4.1, 5, Figs. 6–7, 12–13](https://arxiv.org/html/2612.07934v1#S4.F7.sf2))
- **DexRUA-Zero** · C → C · EmbodiX tests incorrect specifications and SynREACH predicts contact regions. Neither supplies the missing physical humanoid transfer evidence for this skill composition study. (2026-12-23 · Triggered by 2612.07456 2612.24500 · [§§IV-A–C, VI-D–E, Tables I–II](https://arxiv.org/html/2612.10606v2#S6.SS4.p2.1))
- **PreFlight** · A → A · The alarm comparison does not isolate run-to-run variation of an unguided policy. PreFlight still provides paired evidence on that variation. (2026-12-23 · Triggered by 2612.24820 · [§§3, 4.4–4.5](https://arxiv.org/html/2612.12919v1#S4.SS4.SSS0.Px1.p1.1))
- **Robota-RSI** · S → S · RUA-RSI carries procedures and HiPhys-RSI routes programs and policies. Robota-RSI still tests repairs and old-skill losses for each library edit. The optional statistical check adds an admission criterion without a matched replacement experiment. (2026-12-23 · Triggered by 2612.35965 roboagentlab-platform rua-rsi rua-rsi-code · [§§2, 4.2, Table 2](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1))
- **CoEvoDAgger** · A → A · LoopEngine uses grouped outcomes. Matched corrections from a shared failure prefix remain independently useful. (2026-12-23 · Triggered by 2612.06147 · [§§III-B–E, IV-B, V, Table II](https://arxiv.org/html/2612.13474v1#S3.T2.8.1.3))
- **FlashRUA** · B → B · NightWatch vetoes a proposed command. Separate action and stop decisions in FlashRUA still need physical queue tests. (2026-12-23 · Triggered by 2611.28947 nightwatch-void · [§§3, 5, Table 3](https://arxiv.org/html/2612.13580v4#S3.p1.1))
- **VLA-HIL** · A → A · LAGEN estimates return under sampled delay. The hardware clock sweep remains direct evidence about behavior when a deployed board changes speed. (2026-12-23 · Triggered by 2612.08038 lagen-calibration lagen-profile · [§§IV-A–B, V-A–B, Table I, Fig. 5](https://arxiv.org/html/2612.13613v2#S5.F5))
- **CaP-Safe** · A → A · Factory trials and expert data distinguish attempts, retries and output. CaP-Safe trains on matched sets of 200 accepted packing demonstrations with a single rule changed, exposing inherited defects. (2026-12-23 · Triggered by 2610.16782 deploybench-expert-v1 novares-packing · [§§3.3, 5.2, App. C.2, Fig. 8, Table 9](https://arxiv.org/html/2612.13899v1#S5.SS2.p2.1))
- **SpecRUA** · B → B · Premover begins physical movement during speech. SpecRUA limits speculation to read-only calls, leaving the physical comparison open. (2026-12-23 · Triggered by 2605.12160 · [§§2.2, 4.1–4.2, 5](https://arxiv.org/html/2612.14929v1#S4.SS2.p2.1))
- **RoboLive** · C → C · Speed sweeps and incremental unit counts add manufacturing endpoints. RoboLive isolates tracking through ablation but still lacks retained production counts over continuous orders. (2026-12-23 · Triggered by 2610.16782 2611.30637 · [§4.4, Tables 4–5](https://arxiv.org/html/2612.15093v1#S4.SS4.p1.1))
- **Emelia** · A → A · VLK separates lighting and camera effects on simulated walking. Emelia still provides the distinct cross-engine test of motion quality checks. Learning from grouped outcomes leaves the cross-engine process-filtering result distinct. (2026-12-23 · Triggered by 2606.30645 2612.06147 · [§§III-A, IV-A–D, Tables I–II, Fig. 5](https://arxiv.org/html/2612.16207v1#S4.SS2.p1.1))
- **PhAIL** · A → A · The earlier PhAIL studies time to completion against humans. This paper resamples 9,960 runs to budget hardware tests. Neither three public starts nor a continuous line trial replaces that scheduling study. (2026-12-23 · Triggered by 2605.29710 novares-packing robodeploy-0 · [§§2.2–2.3, 3.1, 3.4, Fig. 3a](https://arxiv.org/html/2612.16633v1#S3.F3))
- **PyRUA-Coder 1.0** · S → S · A new weight listing adds no matched task trials. The program-action training and hardware evidence in PyRUA-Coder is unchanged. (2026-12-23 · Triggered by world-rua-4b · [§4.2, Fig. 6, Table 4, §4.3](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1))
- **Recovery practice** · A → A · RoboBuilder rechecks connections and tolerances. This study holds the starting program fixed and retests six tasks at 50 unseen starts each after three rounds of recovery practice. (2026-12-23 · Triggered by 2611.41336 · [§§3.3–3.5, 4.2–4.4, Fig. 4, Tables 1–2](https://arxiv.org/html/2612.18043v1#S4.SS2.SSS0.Px4.p1.1))
- **Observation timing** · A → A · StreamingRUA varies dispatch and motion timing. Exhaustive remaining-action search still tests whether the first move has already made success unreachable. Multiple goals and click updates widen the setting. Exhaustive enumeration still identifies the first step that destroys reachability. (2026-12-23 · Triggered by 2605.12160 2611.31522 2612.32650 zenodo-25306657 · [§§2–3, Figs. 2–3, §7](https://arxiv.org/html/2612.18240v2#S3.p1.1))
- **Lento 1.0** · B → B · Screen timing excludes arm motion. Lento remains a small physical counterexample where faster response yielded the same completion count. (2026-12-23 · Triggered by flashcua · [§5.1, Table 6](https://arxiv.org/html/2612.18627v2#S5.SS1.SSS1.p3.1))
- **Self-demonstration** · B → B · The lift window changed. Relabeling counts and downstream reruns on the original demonstrations are still missing. (2026-12-23 · Triggered by self-shot-window · [§§3.2–3.5, 4.3, 4.5–4.6, Tables 6–7](https://arxiv.org/html/2612.20074v1#S4.T6.9.2))
- **WorldEdit** · B → B · Screening weight patches differs from generating training rollouts or editing code. Its quadruped result remains a specialist reference. (2026-12-23 · Triggered by 2612.32619 2612.34257 · [§§3.5–3.9, 4.2, 8, Tables 1, 3](https://arxiv.org/html/2612.21440v1#S3.F2))
- **Memory evaluation** · B → B · CoMeBench measures a physical history-dependent choice. The earlier study compares memory structures at fixed context budget. (2026-12-23 · Triggered by 2612.36576 · [§§III-C, V-A, VI-A, Table I](https://arxiv.org/html/2612.21549v1#S6.T1.4.2))
- **InSpatio-R2S2R** · B → B · The new papers estimate distributions from calibration, proxy structures or trajectories. This six-object comparison still measures a student trained from simulated versus teleoperated demonstrations. (2026-12-23 · Triggered by 2609.20477 2612.03552 2612.12589 2612.34831 · [§§3.3–3.4, 4.5, 5.1, Table 4](https://arxiv.org/html/2612.21930v1#S4.T4.7.3))
- **Control design** · C → C · VSAP supplies a fast servo loop. The original controller search remains background because the evaluation depends on its training budget. CORES derives gains from target responses. It leaves the unequal feedback and edit permissions in the controller search comparison unresolved. (2026-12-23 · Triggered by 2612.31577 2612.36946 · [§§4.1–4.2, 5.1.1, Table 3, §6](https://arxiv.org/html/2612.22550v1#S5.SS1.SSS1.p2.1))
- **Bayesian-RUA** · B → B · A posterior used to retry an action at runtime differs from a hardware distribution estimated before training. The 36 noisy pairs inform retry behavior only. (2026-12-23 · Triggered by 2612.12589 roboras-saep · [§3, §4.4, Table 3](https://arxiv.org/html/2612.22791v1#S4.T3.10.1.3))
- **PRIORA** · C → C · The GPT motion controller cannot upgrade the learned prior tested in the earlier paper. (2026-12-23 · Triggered by priora-execution · [§§3.4, 4.2, 5](https://arxiv.org/html/2612.22936v1#S4.SS2.p2.1))
- **Mobile transfer** · C → C · A ranking reversal on goal direction remains useful for perception transfer. Known calibration and a different endpoint preclude claims about hardware uncertainty or task success. (2026-12-23 · Triggered by 2609.27449 2611.28274 · [§§5.1–5.3, Table 1](https://arxiv.org/html/2612.24470v1#S5.T1.2.3))
- **Smoke Before Fire** · S → S · The v3 result tables remain unchanged. Duplex C2 lacks matched continue and takeover branches at the same alarm. The actuator-state audit identifies a possible branching error. Matched takeovers at the first alarm still reveal both rescues and losses. TouchICL reports aggregate interruption outcomes. This work retains paired rescue and loss counts at takeover. (2026-12-23 · Triggered by 2612.24820 2612.32650 2612.37035 duplex-c2-attempts touchicl-pairs · [v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17](https://arxiv.org/html/2612.24820v3#S4.T3))
- **RehearseBot** · A → A · MXI exposes aborts on fresh layouts. Rehearsal in physical settings retains its own evidence. Penalizing an invalid learned transition cannot replace checking an intended action against a task constraint before execution. (2026-12-23 · Triggered by 2612.04911 2612.32619 slotworld-referee tensororbit · [§§3.3–3.4, 4.1, 4.5, Tables 2–3](https://arxiv.org/html/2612.24939v1#S4.SS5.p2.1))
- **RoboRSIBench** · A → A · The RUA-Arena manuscript preserves the practice control. RoboRSIBench still isolates transfer from a prerequisite task. The adapter improves inspectability of practice and freezing without supplying another cross-task comparison. (2026-12-23 · Triggered by arena-adapter rua-arena · [§4.2, §§5.2, 5.5, Table 10](https://arxiv.org/html/2612.25122v1#S5.SS5.p3.1))
- **RUABench** · S → S · DeployBench pauses inference. RoboClock advances the simulator to account for latency and RoboDeploy-0 adds hardware. RUABench keeps its distinct 73-configuration, 15-layout timing comparison under one RPent harness. StreamingRUA changes completion at fixed answer accuracy by changing the clock. TSAF can use a paused teacher for data, leaving deployment timing to be tested separately. The new multi-domain tempo sweep pools tasks across interfaces. Matched robot layouts and independent clock controls remain decisive here. RobotArena 360 adds observation age. The matched dynamic clock study remains distinct. (2026-12-23 · Triggered by 2609.40284 2610.22155 2611.05155 2611.32233 2612.08593 2612.15479 2612.15836 2612.32909 asyncrobosim cua-speedrun-board deploybench liveworld-counts realtime-15 robodeploy-0 zenodo-25306657 · [v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13](https://arxiv.org/html/2612.25287v2#S5.T2))
- **3DSceneBench** · A → A · Scan error and physical stability can move in opposite directions. Multi-axis assessment of one scene remains valuable. (2026-12-23 · Triggered by 2612.13621 2612.34577 · [§§3.3, 4.3, 5.2, Fig. 5](https://arxiv.org/html/2612.25847v1#S5.SS2.p1.1))
- **Narcissus** · A → A · RoboRAS propagates calibration uncertainty and FrankaTwin checks tracking. Narcissus retains a separate deployment failure: 35 simulated placements with zero full successes in three hardware trials. Self-built rehearsal and privileged RPG diagnostics leave the hardware contact-calibration comparison open. The original simulation successes that failed on hardware still matter. Online mass correction and material compilation complement scene fitting from real interactions. TensorOrbit shortens scene preparation but leaves per-edit evidence open. Explicit contact calibration followed by frozen tests on new layouts remains a distinct control. (2026-12-23 · Triggered by 2602.18707 2603.20827 2609.20477 2609.38418 2610.02204 2610.15294 2611.28274 2612.03411 2612.03552 2612.12589 2612.14455 2612.26425 2612.37187 frankatwin-sysid ibr-pushing rua-rsi tensororbit · [§§2.1, 2.5, 4.5–4.6, Tables 4–5](https://arxiv.org/html/2612.26114v1#S4.T4.2.3))
- **Fast monitoring** · B → B · The updated intervention table leaves the division between fast detection and slow review unchanged. The monitoring cost comparison still applies. (2026-12-23 · Triggered by 2612.24820 · [§§4.5, 5.4, 6, Table 6](https://arxiv.org/html/2612.26338v1#S5.SS4.p2.1))
- **StreamRUA** · A → A · ForceDuplex adds contact and revocation. StreamRUA retains the comparison of local supervision with reasoning effort matched. Desktop dispatch and speech silence do not measure the first corrective motion after a changed instruction. This comparison remains distinct. Talk2Switch adds post-change constraints. The timing of the first corrective motion remains a separate outcome. (2026-12-23 · Triggered by 2611.05155 2611.31522 2612.32416 2612.36391 2612.37610 flashcua · [v2 §§3–5, Tables 3–6, App. A Table 9](https://arxiv.org/html/2612.26902v2#S4.T5))
- **COHERE** · A → A · The v2 body preserves the five-station, 311-episode reset evidence. It adds no independent outcome adjudication. (2026-12-23 · Triggered by 2612.27471 · [§§III-C–E, IV-A–B, V, Fig. 2](https://arxiv.org/html/2612.27471v2#S4.SS1.p1.1))
- **Spatial memory** · C → C · HomeBody also changes the navigation interface, leaving the geometric memory ablation useful as background. (2026-12-23 · Triggered by 2612.36163 · [§§3.2–3.4, 4.3, Tables 3–4](https://arxiv.org/html/2612.28129v1#S4.SS3.SSS1.p1.1))
- **Act, Observe, Evolve** · A → A · RF-DROPO estimates parameter distributions and NFC also estimates residuals. This study independently retests four real tasks after joint updates to a deformable model and its policy. (2026-12-23 · Triggered by 2611.15020 2611.28274 2612.34831 · [§§3.1–3.3, 4.2–4.3, Fig. 5, Table 5](https://arxiv.org/html/2612.28265v1#S4.SS3.p1.1))
- **GrimoDex** · B → B · Hand transfer through code learning and tactile debugging use different exploration privileges. A comparison still needs aligned access. The new tests separate morphology graphs, viable arms and contact labels on familiar robots. GrimoDex retains its separate test of a frozen program after tactile exploration. (2026-12-23 · Triggered by 2612.07456 2612.24500 2612.31577 2612.37328 omniact-policy synreach-contact · [§§3.1–3.3, 4.1–4.4, 5, Table 1](https://arxiv.org/html/2612.28344v1#S4.SS4.p1.1))
- **HERON-WorldRUA** · B → B · Geometry tied the richer search in a controlled MXI test. Cheap feasibility screening still needs reconstruction failure counts. (2026-12-23 · Triggered by 2612.04911 · [§§4.1, 5.3, Table 3](https://arxiv.org/html/2612.29099v1#S5.SS1.p1.1))
- **Metamorphysics** · A → A · Impact response and field errors leave the separate problem of choosing a view under occlusion to align a live twin. (2026-12-23 · Triggered by 2602.18707 axiom-scores tensoraxiom · [§§VII-A, VIII, hypotheses H1–H2](https://arxiv.org/html/2612.29337v1#S7.SS1.p6.1))
- **InterHarness** · A → A · Hardware-driven program edits do not isolate the contribution of visual critique on held-out conditions. (2026-12-23 · Triggered by 2612.37604 · [§§3.1–3.4, 4.1–4.5, 5, Tables 2, 4, Fig. 6](https://arxiv.org/html/2612.29980v1#S4.T4))
- **DexSkydive** · A → A · SkyRUA changes its driver. DexSkydive retains the direct comparison between a slow interface and a fast motion controller. The browser game expands interaction coverage. The joint-curve and local-controller ablation still isolates the control interface. (2026-12-23 · Triggered by 2612.35593 github-hexafuture-skyrua miniskydive-robot · [§§3.3–3.4, 4.1–4.3, Tables 1, 2, 6](https://arxiv.org/html/2612.30130v1#S4.T1))
- **Etak** · B → B · Version 2 corrects three margins and specifies 450 ablation tasks. The executor gap remains. Independent benefits of online memory writes are unresolved. (2026-12-23 · Triggered by 2612.30218 2612.36163 · [v2 §§7.1, 7.3, 7.5–7.8, Table 1 and Fig. 9](https://arxiv.org/html/2612.30218v2#S7.SS7.p1.1))
- **LOGIC** · A → A · The v2 title changes. The nine tasks and equal-budget geometric branching control still distinguish structural search from resampling. (2026-12-23 · Triggered by 2612.30258 · [§§4–5, Tables 1, 3, 9–10, 12–13, Apps. D.3, F.1–F.6](https://arxiv.org/html/2612.30258v2#S5.T3))
- **Near-miss judges** · A → A · Preference agreement in RobotArena 360 does not measure near-miss rejection directly. (2026-12-23 · Triggered by 2609.03276 2612.15479 robotarena360-spec · [§§3–6, 8, Tables 1–2, 27–28, 30, 36, Apps. H, J](https://arxiv.org/html/2612.30279v1#S5.T2.fig1))
- **RDUA** · A → A · The repository exposes the joint design space without a new physical comparison of fixed and editable morphology. CORES and OmniAct train shared controllers, while EmbodiX pretrains on structure. RDUA still tests an agent choosing hardware and control programs under one budget. (2026-12-23 · Triggered by 2611.33158 2612.07456 2612.24500 2612.31577 cores-distribution embodiverse-110k omniact-generator rdua-code · [§§3.2–3.3, 4.1–4.3, 5, Tables 2–5](https://arxiv.org/html/2612.30328v1#S4.T2))
- **ExecWorld** · A → A · Prediction quality can reverse the ranking from downstream use. Task probes retain their ability to expose errors missed by physical checks. (2026-12-23 · Triggered by 2612.34257 tensoraxiom · [§§2–4, Tables 1–3](https://arxiv.org/html/2612.31059v1#S4.T3))
- **AuroRUA** · A → A · The released runner separates timeouts from turn caps. Independent retraining is still needed to reassess the value of reflection data. (2026-12-23 · Triggered by auro-rua-code · [§§III-C, IV-A, IV-D–E, Tables III–IV, VII–VIII, Fig. 3](https://arxiv.org/html/2612.31345v1#S3.T3))
- **TSAF** · S → S · DeployBench includes failed attempts and recoveries at a different cadence without a student evaluation. TSAF tests students on three dynamic hardware tasks after collecting demonstrations with a paused teacher. The v2 dynamic results are unchanged. VSAP tests feedback with exact features. TSAF tests whether a paused teacher can train a live student. Paused evaluation can inflate scores. Using pauses to collect training examples and testing the student in real time remains a separate contribution. (2026-12-23 · Triggered by 2610.22155 2612.32909 2612.36946 deploybench-expert-v1 · [§§III-B–E, IV-B–C, V-A–B, Table I](https://arxiv.org/html/2612.32909v2#S5.T1))
- **EndoNav-RSI** · B → B · A completed motion may miss an image requirement, and an alarm need not be a policy decision. Trigger attribution remains a useful separate check. (2026-12-23 · Triggered by 2612.24820 2612.37225 · [§§III-D, IV, Tables I–III](https://arxiv.org/html/2612.33033v1#S4.T1))
- **Demo2Eval** · S → S · Async improves only 4/40 RoboDeploy-0 cells. Demo2Eval still provides 30 hardware and 100 simulated trials per cell and documents four cells with increased errors. The denominators and controllers differ. Genie Sim compares calibration variants and X2Real correlates tasks for one policy. Neither replaces Demo2Eval’s timing contrast across two policies and five tasks. Raiden supports limited ranking across systems. Hand tuning, one station per task and separate teacher clocks still require held-out validation. ABC pools tasks across checkpoints. INVAR shows a tie in one simulated task with a large hardware gap. Per-task validation of timing, starts and ranking remains necessary. AsyncRoboSim checks policy order. Demo2Eval still asks which failures persist in a reconstruction of the actual environment. Domain-specific retraining and video agreement leave matched physical failure reproduction unresolved. (2026-12-23 · Triggered by 2511.04665 2606.27375 2607.01410 2609.03276 2609.27449 2610.11322 2611.15020 2612.15479 2612.23888 2612.32909 2612.36361 abc-sim-224 asyncrobosim frankatwin-sysid raiden-sim robodeploy-0 robotarena360-spec · [§§III-C, IV-C–D, Tables III–IV](https://arxiv.org/html/2612.33436v1#S4.T4))
- **PRIME** · S → S · The runner exposes versions. World-model scaling raises total compute, leaving the independent task and reward generation test in programmable worlds intact. (2026-12-23 · Triggered by 2612.35592 prime-runtime · [§§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1))
- **VLM reward judges** · B → B · Training utility can change at fixed rank. The original study still measures missed violations under a changing policy distribution. (2026-12-23 · Triggered by 2612.36350 · [§§3, 5–7, Figs. 4, 24](https://arxiv.org/html/2612.33811v1#S6.SS2.p2.1))
- **CoSiT** · A → A · Physical actions saved by showing a frozen policy a rehearsal trace are a distinct endpoint from correlation of predicted success rates. (2026-12-23 · Triggered by 2610.15294 · [§§4.3, 5.3, Table 2, App. F](https://arxiv.org/html/2612.34071v1#S5.T2))
- **TreeHarness** · A → A · MXI depends on reconstruction quality. Controlled branch comparisons after state restoration remain useful. Diagnostic scripts add a search option. The separate controls for restoring simulator state and using privileged verification remain necessary. (2026-12-23 · Triggered by 2610.36533 2612.04911 · [§§3–4, Tables 1–3, App. A](https://arxiv.org/html/2612.34417v1#S4.T1))
- **LiveRUA** · A → A · A zero command in ForceDuplex leaves actual stopping time unknown. Keep LiveRUA for its separate stages of in-motion intervention. SocialVLA has one prospective participant and the desktop stop rule checks UI effects. Physical interruption and simulated goal replacement remain separate tests in LiveRUA. Talk2Switch scores revised constraints and TSV fixes simulated plans. Physical preemption and simulated replanning remain separate controls. (2026-12-23 · Triggered by 2610.02360 2611.28947 2612.24688 2612.32416 2612.35593 2612.36391 2612.37610 duplex-stop flashcua flashcua-live talk2switch-results · [§§3–5, Tables 3–5, App. A Tables 10–12](https://arxiv.org/html/2612.34811v1#A1.T10))
- **LabAtlas** · B → B · Frozen programs and phantom image tests complement LabAtlas, which checks whether the experiment obtained the required measurement. (2026-12-23 · Triggered by 2612.36513 2612.37225 tempoplan-code · [§§2–3, 5, Table 1, Figs. 6–7](https://arxiv.org/html/2612.35038v1#S3.F7))
- **Datum** · A → A · The card distinguishes repeated decisions from unique ones. The withheld-skill training comparison remains intact. MolmoB0T varies scenes and object classes at fixed trajectory volume. Datum still isolates the effect of withholding a skill’s demonstrations. (2026-12-23 · Triggered by 2603.16861 datum-libero · [§§3, 4.2–4.4, 6, Fig. 7, App. F Table 13](https://arxiv.org/html/2612.35146v1#S4.SS4.p6.1))
- **AsyncRUA** · A → A · StreamingRUA identifies the boundary of irreversible motion. AsyncRUA measures the gain and loss of prediction at fixed policy and paired starts. ARP changes planner speed inside one scheduler. The matched starts in AsyncRUA remain a direct check on acting ahead. (2026-12-23 · Triggered by 2611.05155 zenodo-25306657 · [§§3–5, Tables 1–4, App. D Tables 6–7](https://arxiv.org/html/2612.35234v1#A4.T6))
- **RoboNemesis** · S → S · RUA-Arena varies exam permissions and practice. RoboNemesis retains a different test of hidden failures from known solvable starts. (2026-12-23 · Triggered by rua-arena · [§§III–VI, Table I, Figs. 3–4](https://arxiv.org/html/2612.35259v1#S5.T1))
- **RUA-Arena** · S → S · Rehearsal studies vary modeling and execution budgets. The same-agent zero-practice and limited-practice arms with frozen programs still isolate the effect of practice. Table D.1 confirms practice and retry effects on the same 36 held-out conditions. The arXiv submission adds an identifier to the existing study, with S retained. The adapter adds an artifact manifest. Repeated use of a held-out panel in TouchICL strengthens the case for a distinct final exam. (2026-12-23 · Triggered by 2610.02204 2612.37035 arena-adapter rua-arena rua-rsi · [§§3–5, Table D.1 and paired practice exports](https://arxiv.org/html/2612.37516v1#A4.T1))
- **Peak / Dusk** · A → A · Repair can help a learner while search can still select trajectories that exploit coarse checks. The verifier counterexample stands. (2026-12-23 · Triggered by 2612.36489 · [Fig. 3A–D, Appendix D.A, p. 25](https://zenodo.org/records/25214329/files/main_arxiv3.pdf#page=25))

### Review scope

[Selection rationales in Chinese](../updates/2026-12-23/impact.tsv) · Additional leads are candidates for comparison.

- **DeployBench (Factory)** (deploybench) · Reviewed 2611.08318, 2611.36808, 2611.40946, 2612.25287
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RoboDeploy-0** (robodeploy-0) · Reviewed 2612.16633, 2612.25287, 2612.33436
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Novares packing trial** (novares-packing) · Reviewed 2612.13899, 2612.16633
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RoboClock** (2611.32233) · Reviewed 2611.03103, 2611.40946, 2612.25287
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), OpenRUA (2610.02459, A), HexaShell v4 (2610.23479, A), LIBERO-Dynamic (2610.24579, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), PyRUA-Lean (2610.01939, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), Harness VLA (2607.08448, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), Uni-Robot-Agent (2611.01560, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **LIBERO-Industry** (2610.16782) · Reviewed 2610.24579, 2612.13899, 2612.15093
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **LIBERO-Belt** (2612.25945) · Reviewed 2610.24579, 2611.03103, 2611.40946
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **PhAIL · Time to success** (2605.29710) · Reviewed 2612.16633
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **SWEEP-Bench** (2611.30637) · Reviewed 2610.24579, 2611.03103, 2612.15093
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RoboBuilder** (2611.41336) · Reviewed 2611.08318, 2611.36808, 2612.18043
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **DeployBench · Scoring** (deploybench-code) · Reviewed 2611.08318, 2611.36808, 2611.39431
- **DeployBench · Expert Dataset v1** (deploybench-expert-v1) · Reviewed 2611.39431, 2612.13899, 2612.32909
- **RoboRAS** (2612.12589) · Reviewed 2610.10479, 2612.21930, 2612.22791, 2612.26114
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **RF-DROPO** (2612.34831) · Reviewed 2612.21930, 2612.28265
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Neural Fidelity Calibration** (2611.28274) · Reviewed 2612.24470, 2612.26114, 2612.28265
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ASBI** (2510.15331) · Reviewed 2611.02691, 2611.40749
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Swim2Real** (2603.20827) · Reviewed 2607.19190, 2610.10479, 2612.26114
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Genie Sim Benchmark** (2611.15020) · Reviewed 2612.00957, 2612.28265, 2612.33436
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Apple Picking · Sys-ID DR** (2612.03552) · Reviewed 2607.19190, 2612.21930, 2612.26114
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RebarSim** (2609.20477) · Reviewed 2612.21930, 2612.26114
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **X2Real** (2609.27449) · Reviewed 2610.10479, 2612.24470, 2612.33436
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RoboRAS · SAEP sampler** (roboras-saep) · Reviewed 2611.39431, 2612.00957, 2612.22791
- **FrankaTwin · Sys-ID** (frankatwin-sysid) · Reviewed 2611.02691, 2612.26114, 2612.33436
- **RUA-RSI** (rua-rsi) · Reviewed 2609.10522, 2609.31760, 2610.02204, 2612.13193, 2612.26114, rua-arena
  - Additional leads · ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), Recova (2610.01178, A), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), AMP1 (2611.09892, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Agentic RSR (2610.10479, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **Raiden** (2612.36361) · Reviewed 2607.00272, 2612.33436
  - Additional leads · RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), CaP-X (2603.22435, B), Agentic Real2Sim (2607.19190, B), Astra trials (2609.24170, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **World-model RL** (2612.35592) · Reviewed 2612.06252, 2612.33800
  - Additional leads · PEAR (2611.18562, S), PyRUA-Coder 1.0 (2612.17172, S), HARBOR (2606.08610, A), DexScale (2612.04162, A), PACE (2612.14682, A), ReSoccer (2612.28589, A), PEAR-Go (2612.29072, A), AuroRUA (2612.31345, A), ResetBot (2612.31359, A), CHEF (2612.33472, A), PARIS (2612.34830, A), Datum (2612.35146, A), Guava (2606.18363, B), Astra trials (2609.24170, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), JustRUA (2611.16009, B), UniCraft (2611.26376, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), InSync (2612.04415, B), CADRE (2612.05022, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), TinyAstral (2610.41216, C), EmbodyAgent (2611.26196, C), Robo-MOPD (2611.30997, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C), GigaBrain-R0 (2612.26856, C)
- **VSAP** (2612.36946) · Reviewed 2610.24579, 2611.34778, 2612.22550, 2612.32909
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), OpenRUA (2610.02459, A), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), Real2Worlds2Real (2611.31098, A), Fast-RUA (2612.06021, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), AMP1 (2611.09892, B), HardwareRSI (2611.39816, B), ManipISA (2612.05002, B), SpecRUA (2612.14929, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Agent as Policy (2609.12541, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Uni-Robot-Agent (2611.01560, C), Lab automation coding (2612.00384, C)
- **HiPhys-RSI** (2612.35965) · Reviewed 2611.39431, 2612.13193
  - Additional leads · ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), RoboHarness memory (2607.18060, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Robo-COP (2610.09228, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Harness VLA (2607.08448, C), Robo-Harness K1 (2609.29389, C), RoboFoundry (2609.32862, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **AgenDexGrasp** (2612.37328) · Reviewed 2611.41846, 2612.04162, 2612.28344
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), Skills and curriculum (2611.09030, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), DexRUA-Zero (2612.10606, C), AGenCode (2612.20951, C), Control design (2612.22550, C)
- **LongRua-Mech** (2612.36158) · Reviewed 2610.02459, 2611.08318
  - Additional leads · ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), Embodied First Exam (2611.12177, S), PEAR (2611.18562, S), X-Harness (2611.34778, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Zetta ζ (2608.16590, A), Harness evolution study (2609.39304, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), RUIBench (2611.31115, A), Policy audit (2612.02930, A), Fast-RUA (2612.06021, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Guava (2606.18363, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), PyRUA-Lean (2610.01939, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), CaPtain (2610.40799, B), Auriga (2611.01112, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), JustRUA (2611.16009, B), UniCraft (2611.26376, B), AgentRoboCritic (2611.26613, B), Contact Harness (2611.29377, B), Embo-Harness (2611.31201, B), RegHarness (2611.33739, B), RoboMite (2611.37041, B), SCAR (2612.01225, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), Hi Robot (2502.19417, C), RoboCerebra (2506.06677, C), GaP (2607.05369, C), Harness VLA (2607.08448, C), REAL (2607.13653, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), Robo-Harness K1 (2609.29389, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), REA (2610.42053, C), Uni-Robot-Agent (2611.01560, C), RoboARCade (2611.08209, C), SOLVE (2611.34750, C), KnowinAgent for RoboDojo (2612.01893, C), ReSOAR (2612.02952, C), ANCHOR (2612.02981, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ForceDuplex** (2612.36391) · Reviewed 2611.21099, 2612.26902, 2612.34811
  - Additional leads · RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Visual reward audit** (2612.36350) · Reviewed 2612.06252, 2612.33811
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Demonstration repair** (2612.36489) · Reviewed 2612.06252, zenodo-25214329
  - Additional leads · StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), RESET (2611.31894, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CoMeBench** (2612.36576) · Reviewed 2611.12177, 2612.21549
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **TempoPlan** (2612.36513) · Reviewed 2603.22435, 2611.34778, 2612.35038
  - Additional leads · ENPIRE (2606.19980, S), OpenRUA (2610.02459, A), ACE-CaP-0 (2611.16872, A), LOGIC (2612.30258, A), Coding agents for TAMP (2609.30233, B), Native-RUA (2612.28879, B), Robotic Programmer (2501.04268, C), PLanAR (2602.01662, C), Act-Observe-Rewrite (2603.04466, C), GaP (2607.05369, C), VLCP (2608.16978, C), RACaP (2609.29394, C), CodeActionBench (2609.33807, C), COAP (2610.12369, C), Flip Anything (2611.11941, C), CaAP (2611.40563, C), Prompt2Fly (2612.15907, C), Bimanual costs (2612.18632, C), AGenCode (2612.20951, C), Auto-Insert (2612.22108, C), LLM²RBTP (2612.26157, C), Deployed code (2612.26639, C)
- **HomeBody** (2612.36163) · Reviewed 2612.28129, 2612.30218
  - Additional leads · X-Harness (2611.34778, S), WorldWalker (2612.30215, A), Navigation beyond reach (2610.17089, B), AMP1 (2611.09892, B), NavRSI (2611.27499, B), Boundary-aware policies (2611.32238, B), World as Interface (2612.05553, B), AeroDive (2612.30655, B), RING-Nav (2612.34244, B), Hi Robot (2502.19417, C), SERP (2603.02772, C), VLA orchestration study (2606.10267, C), GaP (2607.05369, C), Physical Agency (2607.21725, C), ASENA (2609.39207, C), NavHarness (2609.39915, C), SuperNav (2610.12126, C), EvoLife (2610.39446, C), HITCH (2611.08039, C), SuperNav-1.5 (2611.29912, C), HarnessNav-0 (2612.01281, C), LoopVLN (2612.08956, C), PRUDENT-Nav (2612.14496, C), SAFARI (2612.18237, C), TERN (2612.18284, C), Nav-RUA (2612.20497, C), NavMoments (2612.25045, C), ATHENA (2612.27944, C), Incomplete maps (2612.29172, C)
- **Ultrasound phantom** (2612.37225) · Reviewed 2612.33033, 2612.35038
  - Additional leads · ENPIRE (2606.19980, S), 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), OpenRUA (2610.02459, A), HexaShell v4 (2610.23479, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Grid · Agentic Robotics (2611.18359, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), URAI (2609.39018, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedEvo (2610.18867, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), FAEA (2601.20334, C), Act-Observe-Rewrite (2603.04466, C), REAL (2607.13653, C), Agent as Policy (2609.12541, C), SafeHarness (2609.20822, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **FlashRobo** (2612.36461) · Reviewed 2611.18562, 2612.06021
  - Additional leads · PyRUA-Coder 1.0 (2612.17172, S), PRIME (2612.33800, S), HARBOR (2606.08610, A), DexScale (2612.04162, A), PACE (2612.14682, A), ReSoccer (2612.28589, A), PEAR-Go (2612.29072, A), AuroRUA (2612.31345, A), ResetBot (2612.31359, A), CHEF (2612.33472, A), PARIS (2612.34830, A), Datum (2612.35146, A), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), UniCraft (2611.26376, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), InSync (2612.04415, B), CADRE (2612.05022, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), MotorMind (2609.38078, C), TinyAstral (2610.41216, C), EmbodyAgent (2611.26196, C), Robo-MOPD (2611.30997, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C), GigaBrain-R0 (2612.26856, C)
- **Robota-PD** (robota-pd) · Reviewed 2611.18562, 2612.06021
  - Additional leads · PyRUA-Coder 1.0 (2612.17172, S), PRIME (2612.33800, S), HARBOR (2606.08610, A), DexScale (2612.04162, A), PACE (2612.14682, A), ReSoccer (2612.28589, A), PEAR-Go (2612.29072, A), AuroRUA (2612.31345, A), ResetBot (2612.31359, A), CHEF (2612.33472, A), PARIS (2612.34830, A), Datum (2612.35146, A), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), UniCraft (2611.26376, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), InSync (2612.04415, B), CADRE (2612.05022, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), TinyAstral (2610.41216, C), EmbodyAgent (2611.26196, C), Robo-MOPD (2611.30997, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C), GigaBrain-R0 (2612.26856, C)
- **StreamingRUA** (zenodo-25306657) · Reviewed 2612.18240, 2612.25287, 2612.35234, zenodo-25306657
  - Additional leads · TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **RPG** (2610.02204) · Reviewed 2610.02204, 2612.26114, rua-arena
  - Additional leads · ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Grid · Agentic Robotics (2611.18359, A), Real2Worlds2Real (2611.31098, A), RoboAgentLab (2611.39431, A), Recovery practice (2612.18043, A), RehearseBot (2612.24939, A), RoboRSIBench (2612.25122, A), 3DSceneBench (2612.25847, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), SIMON (2612.35514, A), CaP-X (2603.22435, B), RATs (2606.19419, B), Agentic Real2Sim (2607.19190, B), Who Improves the Robot? (2610.18842, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), CurrentDojo (2612.19531, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), WBC-Agent (2612.32725, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), RHO (2606.16458, C), SHAPER (2608.11350, C), Agentic RSR (2610.10479, C), AGenCode (2612.20951, C)
- **H2E** (2611.16246) · Reviewed 2611.16246, 2612.04896
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Guava (2606.18363, B), EmbodiedSmith (2610.07969, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), OmniBrain-0 (2610.36013, C), TinyAstral (2610.41216, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Smoke Before Fire** (2612.24820) · Reviewed 2612.05133, 2612.12919, 2612.24820, 2612.26338, 2612.33033
  - Additional leads · Zetta ζ (2608.16590, A), Recova (2610.01178, A), Diagnosis-Guided Adaptive Recovery (2611.04226, A), Tripwire (2611.27182, A), PCW (2611.36808, A), ActiveMoMa (2612.03729, A), Fast-RUA (2612.06021, A), Recovery practice (2612.18043, A), Online grading (2612.24607, A), TreeHarness (2612.34417, A), Judgment-in-the-Loop (2611.30188, B), Skeptic (2611.33560, B), Trajectory diagnosis (2612.05648, B), ReCaP (2612.17848, B), PLAMI (2612.19034, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), Hi Robot (2502.19417, C), AgentChord (2605.11951, C), Spotter (2609.36808, C), Cracking mobile control (2610.19600, C), Agent on Guard (2611.30101, C), Task recovery (2612.06597, C), SEER (2612.09158, C), LabFixer (2612.16223, C), ReScope-H (2612.23704, C)
- **COHERE** (2612.27471) · Reviewed 2606.19980, 2612.06958, 2612.27471
  - Additional leads · ASPIRE (2607.00272, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **Etak** (2612.30218) · Reviewed 2609.39915, 2612.30218
  - Additional leads · WorldWalker (2612.30215, A), Navigation beyond reach (2610.17089, B), NavRSI (2611.27499, B), World as Interface (2612.05553, B), AeroDive (2612.30655, B), RING-Nav (2612.34244, B), EmbodiedBench (2502.09560, C), SERP (2603.02772, C), ASENA (2609.39207, C), SuperNav (2610.12126, C), EvoLife (2610.39446, C), SuperNav-1.5 (2611.29912, C), HarnessNav-0 (2612.01281, C), LoopVLN (2612.08956, C), PRUDENT-Nav (2612.14496, C), SAFARI (2612.18237, C), TERN (2612.18284, C), Nav-RUA (2612.20497, C), NavMoments (2612.25045, C), ATHENA (2612.27944, C), Spatial memory (2612.28129, C), Incomplete maps (2612.29172, C)
- **LOGIC** (2612.30258) · Reviewed 2603.22435, 2612.30258
  - Additional leads · Coding agents for TAMP (2609.30233, B), Native-RUA (2612.28879, B), Robotic Programmer (2501.04268, C), Hi Robot (2502.19417, C), PLanAR (2602.01662, C), Act-Observe-Rewrite (2603.04466, C), GaP (2607.05369, C), VLCP (2608.16978, C), COAP (2610.12369, C), Flip Anything (2611.11941, C), CaAP (2611.40563, C), Prompt2Fly (2612.15907, C), Bimanual costs (2612.18632, C), AGenCode (2612.20951, C), Auto-Insert (2612.22108, C), LLM²RBTP (2612.26157, C), Deployed code (2612.26639, C)
- **TSAF** (2612.32909) · Reviewed 2612.25287, 2612.32909, 2612.33436
  - Additional leads · SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Real2Worlds2Real (2611.31098, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), Agentic Real2Sim (2607.19190, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), AMP1 (2611.09892, B), SR-VLA (2611.22356, B), Embo-Harness (2611.31201, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), Agent as Policy (2609.12541, C), Agentic RSR (2610.10479, C), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **RUA-RSI · Practice worlds** (rua-rsi-code) · Reviewed 2609.31760, 2612.13193
- **Raiden-Sim** (raiden-sim) · Reviewed 2607.00272, 2612.33436
- **LongRua-Mech · Runtime** (longrua-code) · Reviewed 2610.02459
- **FlashRobo · Length reward** (flashrobo-code) · Reviewed 2611.18562
- **TempoPlan · Frozen batches** (tempoplan-code) · Reviewed 2612.35038
- **PRIME · Evaluation** (prime-runtime) · Reviewed 2612.33800
- **AuroRUA · Evaluation** (auro-rua-code) · Reviewed 2612.31345
- **RDUA · Co-design** (rdua-code) · Reviewed 2612.30328
- **Self-Shot · Grasp interval** (self-shot-window) · Reviewed 2612.20074
- **Datum · LIBERO** (datum-libero) · Reviewed 2612.35146
- **OAR · PEAR LIBERO** (oar-pear-libero) · Reviewed 2611.18562
- **OAR · FastRUA** (oar-fast-rua) · Reviewed 2612.06021
- **Duplex C2** (duplex-c2) · Reviewed 2612.05133
- **Duplex C2 · Attempts** (duplex-c2-attempts) · Reviewed 2612.05133, 2612.24820
- **World-RUA-4B** (world-rua-4b) · Reviewed 2612.17172
- **RoboAide** (roboaide) · Reviewed 2611.18359
- **SkyRUA** (github-hexafuture-skyrua) · Reviewed 2612.30130
- **INVAR** (2612.23888) · Reviewed 2611.05320, 2612.06252, 2612.33436
  - Additional leads · StED (2612.12927, S), EmbodiedSWE (2609.27308, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CORES** (2612.31577) · Reviewed 2610.22496, 2612.22550, 2612.28344, 2612.30328
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **OmniAct** (2611.33158) · Reviewed 2610.22496, 2612.30328
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **EmbodiX** (2612.07456) · Reviewed 2612.10606, 2612.28344, 2612.30328
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **SynREACH** (2612.24500) · Reviewed 2612.10606, 2612.28344, 2612.30328
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RoboRender** (2610.09254) · Reviewed 2611.05320, 2612.06252
  - Additional leads · StED (2612.12927, S), EmbodiedSWE (2609.27308, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **BIFROST** (2607.01410) · Reviewed 2612.33436
  - Additional leads · RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **Sim–real co-training** (2604.13645) · Reviewed 2612.06252
  - Additional leads · PEAR (2611.18562, S), PyRUA-Coder 1.0 (2612.17172, S), PRIME (2612.33800, S), HARBOR (2606.08610, A), DexScale (2612.04162, A), PACE (2612.14682, A), ReSoccer (2612.28589, A), PEAR-Go (2612.29072, A), AuroRUA (2612.31345, A), ResetBot (2612.31359, A), CHEF (2612.33472, A), PARIS (2612.34830, A), Datum (2612.35146, A), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), UniCraft (2611.26376, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), InSync (2612.04415, B), CADRE (2612.05022, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), TinyAstral (2610.41216, C), EmbodyAgent (2611.26196, C), Robo-MOPD (2611.30997, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C), GigaBrain-R0 (2612.26856, C)
- **ABC-Sim** (2606.27375) · Reviewed 2611.05320, 2612.33436
  - Additional leads · RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **VLK** (2606.30645) · Reviewed 2611.05320, 2612.16207
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **MolmoB0T** (2603.16861) · Reviewed 2612.06252, 2612.35146
  - Additional leads · StED (2612.12927, S), EmbodiedSWE (2609.27308, A), PyRUA-DataFarm (2611.05320, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CORES · Parameter distributions** (cores-distribution) · Reviewed 2612.30328
- **OmniAct · Arm generator** (omniact-generator) · Reviewed 2612.30328
- **OmniAct · Action encoding** (omniact-policy) · Reviewed 2612.28344
- **OmniAct · Release index** (omniact-bench-data) · Reviewed 2610.22496
- **EmbodiVerse-110K** (embodiverse-110k) · Reviewed 2612.30328
- **SynREACH · Contact data** (synreach-contact) · Reviewed 2612.28344
- **ABC-Sim · Replay renderer** (abc-replay) · Reviewed 2611.05320
- **ABC-Sim · sim_224 manifest** (abc-sim-224) · Reviewed 2611.05320, 2612.33436
- **FlashCUA** (flashcua) · Reviewed 2612.06021, 2612.18627, 2612.26902, 2612.34811
  - Additional leads · RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **CUA-Speedrun** (2609.40284) · Reviewed 2612.06021, 2612.25287
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **LiveWorldBench** (2612.08593) · Reviewed 2612.25287, zenodo-25306657
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), Hi Robot (2502.19417, C), RoboCerebra (2506.06677, C), VIA (2607.11119, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **MiniSkydive** (2612.35593) · Reviewed 2612.30130, 2612.34811
  - Additional leads · Grid · Agentic Robotics (2611.18359, A), RoboAgentLab (2611.39431, A), Who Improves the Robot? (2610.18842, B), RSI survey (2612.06775, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), Agentic Robot (2505.23450, C), Robot autonomy review (2508.05294, C), ALRM (2601.19510, C), Agentic robot control (2602.13081, C), Embodied robot cognition (2603.03148, C), Robot middleware (2606.09416, C), Agent survey (2610.20442, C), The Bitter Lesson (2610.25287, C), PAPAV (2610.30108, C), Physical-world testing (2611.22291, C), Agent functions (2611.39572, C), EVA (2611.39809, C), Agentic embodiment survey (2611.40518, C), Long-horizon agent study (2612.01746, C), LoEI (2612.05701, C), Agentic Policies (2612.06301, C)
- **Skydive-Neo** (2612.36607) · Reviewed 2612.06021
  - Additional leads · RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), LoEI (2612.05701, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **DuplexCUA-Bench** (2612.32416) · Reviewed 2612.26902, 2612.34811
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ChronotopeGym** (2611.31522) · Reviewed 2612.18240, 2612.26902
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **NightWatch** (2611.28947) · Reviewed 2612.13580, 2612.34811
  - Additional leads · RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), Hi Robot (2502.19417, C), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Realtime-Bench** (2610.22155) · Reviewed 2612.25287, 2612.32909
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **AsyncRoboSim** (asyncrobosim) · Reviewed 2611.03103, 2612.25287, 2612.33436
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **LAGEN** (2612.08038) · Reviewed 2611.03103, 2612.13613
  - Additional leads · RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), Fast-RUA (2612.06021, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **ARP-Agent** (2611.05155) · Reviewed 2612.25287, 2612.26902, 2612.35234
  - Additional leads · TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), CaP-X (2603.22435, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), RoboHarness memory (2607.18060, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), AMP1 (2611.09892, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), Show-Harness (2609.10522, C), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **SocialVLA** (2610.02360) · Reviewed 2612.34811
  - Additional leads · CaP-Safe (2612.13899, A), VASO (2606.05395, B), LEASH (2611.14115, B), MARGIN (2611.32093, B), LEAP (2611.36564, B), PhysicalHarm (2612.10080, B), Bayesian-RUA (2612.22791, B), FleetAlign (2612.23083, B), Embodied refusal (2612.31228, B), SafeGate (2604.05427, C), DESPITE (2604.18463, C), RoboAbstention (2605.20544, C), SafeHarness (2609.20822, C), ArmedAgent (2611.11438, C), RoboVerify (2611.40769, C), ANCHOR (2612.02981, C), RAMP (2612.25795, C)
- **Counterfactual recoverability** (2612.32650) · Reviewed 2612.18240, 2612.24820
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ReflexBench** (2608.14379) · Reviewed 2610.24579, 2611.03103
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **FoosBench** (2612.15836) · Reviewed 2610.24579, 2612.25287
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **PipeKV** (2612.37657) · Reviewed 2610.24349
  - Additional leads · RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Premover** (2605.12160) · Reviewed 2612.14929, 2612.18240
  - Additional leads · RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), VLA-HIL (2612.13613, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **EngineTailor** (2611.37129) · Reviewed 2610.24349, 2611.06710
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **RUA-Arena** (rua-arena) · Reviewed 2612.25122, 2612.35259, rua-arena
  - Additional leads · ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), PEAR (2611.18562, S), PyRUA-Coder 1.0 (2612.17172, S), ToyBlocks (2612.27334, S), EmbodiedSWE (2609.27308, A), Harness evolution study (2609.39304, A), HexaShell v4 (2610.23479, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), Fast-RUA (2612.06021, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), PyRUA-Lean (2610.01939, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedEvo (2610.18867, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), SEEK (2611.33915, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), Harness VLA (2607.08448, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), Uni-Robot-Agent (2611.01560, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **FlashCUA · Live** (flashcua-live) · Reviewed 2612.06021, 2612.34811
- **CUA-Speedrun · OSWorld-50** (cua-speedrun-board) · Reviewed 2612.25287
- **LiveWorldBench · Results** (liveworld-counts) · Reviewed 2612.25287
- **MiniSkydive · Conveyor** (miniskydive-robot) · Reviewed 2612.30130
- **DuplexCUA · Stop rule** (duplex-stop) · Reviewed 2612.34811
- **NightWatch · Dispatch check** (nightwatch-void) · Reviewed 2612.13580
- **Realtime-Bench · 1.5** (realtime-15) · Reviewed 2612.25287
- **LAGEN · GPU calibration** (lagen-calibration) · Reviewed 2611.03103, 2612.13613
- **LAGEN · Burst model** (lagen-profile) · Reviewed 2612.13613
- **EngineTailor · Orin timing** (engine-orin) · Reviewed 2610.24349, 2611.06710
- **TouchICL** (2612.37035) · Reviewed 2611.38632, 2612.01109, 2612.24820, rua-arena
  - Additional leads · PEAR (2611.18562, S), Planner context (2612.23105, S), Fast-RUA (2612.06021, A), PreFlight (2612.12919, A), Executable but Not Composable (2612.30380, A), Semantic handoff failures (2607.06256, B), Multi-robot manipulation (2607.06990, B), RoboHarness memory (2607.18060, B), BATON (2608.16889, B), Orchestra (2610.18352, B), ForceHarness (2611.21099, B), InteractVLA (2611.22584, B), A²-VLA (2611.25656, B), Contact Harness (2611.29377, B), Boundary-aware policies (2611.32238, B), 3D Skill Envelopes (2611.32245, B), Stage by Stage (2611.35981, B), AgentHOI (2612.07435, B), Steer-S1 (2612.15277, B), Emerge-Harness (2612.22178, B), GrimoDex (2612.28344, B), EvoDex (2612.32395, B), SuperSONIC (supersonic-2026, B), Hi Robot (2502.19417, C), AgentChord (2605.11951, C), VLA orchestration study (2606.10267, C), Cortex (2607.05377, C), Harness VLA (2607.08448, C), Physical Agency (2607.21725, C), EmbodiedSkills (2609.01281, C), RoboDawn (2609.22966, C), RoboSkill (2609.37810, C), Tactile-ETA (2610.27613, C), Direct control (2610.28259, C), FastHarness (2610.31427, C), OmniBrain-0 (2610.36013, C), RoboARCade (2611.08209, C), Agent on Guard (2611.30101, C), SkillHarness (2611.32186, C), Next-Manip (2611.32533, C), Atomic Policy (2611.32813, C), HandoffSelect (2612.05107, C), SparseToBody (2612.09664, C), DexRUA-Zero (2612.10606, C), Geometry and VLA (2612.12633, C), BodyHarness (2612.16041, C), PRIORA (2612.22936, C), Mobile transfer (2612.24470, C), CHIMERA (2612.24612, C), Healthcare teams (2612.26796, C)
- **USDCraft v2** (2612.03411) · Reviewed 2612.00957, 2612.26114
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **USDCraft** (2610.11322) · Reviewed 2612.00957, 2612.33436
  - Additional leads · RoboUniverse-10K (2611.31002, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **STRING** (2611.39251) · Reviewed 2611.41846, 2612.01109
  - Additional leads · Planner context (2612.23105, S), Recova (2610.01178, A), PreFlight (2612.12919, A), Executable but Not Composable (2612.30380, A), Semantic handoff failures (2607.06256, B), Multi-robot manipulation (2607.06990, B), RoboHarness memory (2607.18060, B), BATON (2608.16889, B), Orchestra (2610.18352, B), World In-Context Learning (2611.12885, B), InteractVLA (2611.22584, B), A²-VLA (2611.25656, B), Contact Harness (2611.29377, B), Boundary-aware policies (2611.32238, B), 3D Skill Envelopes (2611.32245, B), Stage by Stage (2611.35981, B), AgentHOI (2612.07435, B), Steer-S1 (2612.15277, B), Emerge-Harness (2612.22178, B), GrimoDex (2612.28344, B), EvoDex (2612.32395, B), SuperSONIC (supersonic-2026, B), Hi Robot (2502.19417, C), VLA orchestration study (2606.10267, C), Cortex (2607.05377, C), Harness VLA (2607.08448, C), Physical Agency (2607.21725, C), EmbodiedSkills (2609.01281, C), Agent as Policy (2609.12541, C), DexAgent (2609.35318, C), OmniBrain-0 (2610.36013, C), SkillHarness (2611.32186, C), Next-Manip (2611.32533, C), Atomic Policy (2611.32813, C), Tactile oversight (2611.38632, C), HandoffSelect (2612.05107, C), SparseToBody (2612.09664, C), DexRUA-Zero (2612.10606, C), Geometry and VLA (2612.12633, C), BodyHarness (2612.16041, C), PRIORA (2612.22936, C), Mobile transfer (2612.24470, C), CHIMERA (2612.24612, C), Healthcare teams (2612.26796, C)
- **MXI SimWorld** (2612.04911) · Reviewed 2612.24939, 2612.29099, 2612.34417
  - Additional leads · PEAR (2611.18562, S), Agentic Real2Sim (2607.19190, B), Astra transfer (2609.38537, B), VerifLM (2611.03268, B), World In-Context Learning (2611.12885, B), Rehearsal (2612.04330, B), Hill climbing (2612.05579, B), Digital twin (2612.12095, B), Bri4Dge (2612.19475, B), Trial-and-error planning (2602.21198, C), VAP-TAMP (2604.26988, C), GAVEL (2609.19315, C), World Action Agent (2609.29964, C), Agentic RSR (2610.10479, C), TAMPAgent (2611.03584, C), WASD (2612.02446, C), ReasonGrasp (2612.16436, C), Visual Thought (2612.19032, C), ARISE (2612.24235, C)
- **BoTBench** (2612.37604) · Reviewed 2611.41846, 2612.07934, 2612.29980
  - Additional leads · ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), SimEX (2609.38982, S), EdgeRunner (2612.29497, S), EmbodiedSWE (2609.27308, A), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), AgenticRobotics (2608.07555, B), Coding agents for TAMP (2609.30233, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **Talk2Switch** (2612.37610) · Reviewed 2612.26902, 2612.34811
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), RoboHarness memory (2607.18060, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), Hi Robot (2502.19417, C), RoboCerebra (2506.06677, C), Harness VLA (2607.08448, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **LoopEngine** (2612.06147) · Reviewed 2612.03077, 2612.13474, 2612.16207
  - Additional leads · ManiCycle (2612.30834, A), Patch, Don’t Retrain (2612.10458, B), AgentMimic (2612.12289, B), EDIT v2 (2612.14417, B), ALTER (2612.16706, B), Weight repair (2612.17806, B), WorldEdit (2612.21440, B), WISP (2612.29333, B)
- **RobotArena∞ 360** (2612.15479) · Reviewed 2612.25287, 2612.30279, 2612.33436
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **SimNet++** (2612.13621) · Reviewed 2612.00957, 2612.25847
  - Additional leads · RoboUniverse-10K (2611.31002, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **LLScenes** (2612.34577) · Reviewed 2612.00957, 2612.25847
  - Additional leads · RoboUniverse-10K (2611.31002, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **Think SteerACT Verify** (2612.24688) · Reviewed 2609.02653, 2610.24579, 2612.34811
  - Additional leads · Grid · Agentic Robotics (2611.18359, A), RoboAgentLab (2611.39431, A), Who Improves the Robot? (2610.18842, B), RSI survey (2612.06775, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), Agentic Robot (2505.23450, C), Robot autonomy review (2508.05294, C), ALRM (2601.19510, C), Agentic robot control (2602.13081, C), Embodied robot cognition (2603.03148, C), Robot middleware (2606.09416, C), Agent survey (2610.20442, C), The Bitter Lesson (2610.25287, C), PAPAV (2610.30108, C), Physical-world testing (2611.22291, C), Agent functions (2611.39572, C), EVA (2611.39809, C), Agentic embodiment survey (2611.40518, C), Long-horizon agent study (2612.01746, C), LoEI (2612.05701, C), Agentic Policies (2612.06301, C)
- **PhysSelf** (2612.14455) · Reviewed 2612.26114
  - Additional leads · Smoke Before Fire (2612.24820, S), Zetta ζ (2608.16590, A), Recova (2610.01178, A), Diagnosis-Guided Adaptive Recovery (2611.04226, A), Tripwire (2611.27182, A), PCW (2611.36808, A), ActiveMoMa (2612.03729, A), Recovery practice (2612.18043, A), Online grading (2612.24607, A), TreeHarness (2612.34417, A), Judgment-in-the-Loop (2611.30188, B), Skeptic (2611.33560, B), Trajectory diagnosis (2612.05648, B), ReCaP (2612.17848, B), PLAMI (2612.19034, B), Fast monitoring (2612.26338, B), EndoNav-RSI (2612.33033, B), AgentChord (2605.11951, C), Spotter (2609.36808, C), Cracking mobile control (2610.19600, C), Agent on Guard (2611.30101, C), Task recovery (2612.06597, C), SEER (2612.09158, C), LabFixer (2612.16223, C), ReScope-H (2612.23704, C)
- **Belief-grounded reasoning** (2612.37187) · Reviewed 2612.26114
  - Additional leads · RehearseBot (2612.24939, A), VerifLM (2611.03268, B), World In-Context Learning (2611.12885, B), Rehearsal (2612.04330, B), Hill climbing (2612.05579, B), Digital twin (2612.12095, B), Bri4Dge (2612.19475, B), Trial-and-error planning (2602.21198, C), VAP-TAMP (2604.26988, C), GAVEL (2609.19315, C), World Action Agent (2609.29964, C), TAMPAgent (2611.03584, C), WASD (2612.02446, C), ReasonGrasp (2612.16436, C), Visual Thought (2612.19032, C), ARISE (2612.24235, C)
- **R2S-Eval** (2609.03276) · Reviewed 2612.30279, 2612.33436
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Soft-body Real2Sim-Eval** (2511.04665) · Reviewed 2612.33436
  - Additional leads · RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **TouchICL · Paired outcomes** (touchicl-pairs) · Reviewed 2612.01109, 2612.24820
- **USDCraft · Physical checks** (usdcraft-physics) · Reviewed 2612.00957
- **USDCraft · Daily-10K** (usdcraft-daily) · Reviewed 2612.00957
- **Talk2Switch · Revision scores** (talk2switch-results) · Reviewed 2612.34811
- **RobotArena 360 · State scorer** (robotarena360-spec) · Reviewed 2612.30279, 2612.33436
- **Belief update · Pushing results** (ibr-pushing) · Reviewed 2612.26114
- **RUA-Scope · RoboDojo** (rua-scope-eval) · Reviewed 2610.01939, 2612.06021
- **Loop-RUA** (loop-rua) · Reviewed 2612.03077
- **RoboAgentLab · Platform** (roboagentlab-platform) · Reviewed 2609.34210, 2611.12177, 2611.39431, 2612.13193
- **PyRUA-Lean · GitHub** (github-dagroup-pku-pyrua-lean) · Reviewed 2610.01939
- **RUA-Arena · Custom harness** (arena-adapter) · Reviewed 2612.25122, rua-arena
- **Robota-PD · PEAR replication** (robota-pd-replay) · Reviewed 2611.18562
- **PRIORA · Final action** (priora-execution) · Reviewed 2612.22936
- **TensorOrbit** (tensororbit) · Reviewed 2603.04466, 2611.16872, 2611.34778, 2612.24939, 2612.26114
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **TensorAxiom** (tensoraxiom) · Reviewed 2612.29337, 2612.31059
  - Additional leads · RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **RoboAuto** (2610.36533) · Reviewed 2607.00272, 2611.16872, 2612.34417
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), RATs (2606.19419, B), ETA (2608.03924, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), RPG (2610.02204, B), Who Improves the Robot? (2610.18842, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **Code-as-Policy retry study** (2611.06863) · Reviewed 2603.04466, 2611.16872
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **TwinTrial** (2612.26425) · Reviewed 2610.04432, 2612.00957, 2612.26114
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ProWorld** (2610.15294) · Reviewed 2612.26114, 2612.34071
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), Peak / Dusk (zenodo-25214329, A), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), RoboMite (2611.37041, B), RoboEscape tasks (2612.02012, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Rehearsal · Saros** (2612.34257) · Reviewed 2612.21440, 2612.31059
  - Additional leads · Planner context (2612.23105, S), PreFlight (2612.12919, A), Executable but Not Composable (2612.30380, A), Semantic handoff failures (2607.06256, B), Multi-robot manipulation (2607.06990, B), RoboHarness memory (2607.18060, B), BATON (2608.16889, B), Orchestra (2610.18352, B), InteractVLA (2611.22584, B), A²-VLA (2611.25656, B), Contact Harness (2611.29377, B), Boundary-aware policies (2611.32238, B), 3D Skill Envelopes (2611.32245, B), Stage by Stage (2611.35981, B), AgentHOI (2612.07435, B), Steer-S1 (2612.15277, B), Emerge-Harness (2612.22178, B), GrimoDex (2612.28344, B), EvoDex (2612.32395, B), SuperSONIC (supersonic-2026, B), Hi Robot (2502.19417, C), VLA orchestration study (2606.10267, C), Cortex (2607.05377, C), Harness VLA (2607.08448, C), Physical Agency (2607.21725, C), EmbodiedSkills (2609.01281, C), OmniBrain-0 (2610.36013, C), SkillHarness (2611.32186, C), Next-Manip (2611.32533, C), Atomic Policy (2611.32813, C), Tactile oversight (2611.38632, C), HandoffSelect (2612.05107, C), SparseToBody (2612.09664, C), DexRUA-Zero (2612.10606, C), Geometry and VLA (2612.12633, C), BodyHarness (2612.16041, C), PRIORA (2612.22936, C), Mobile transfer (2612.24470, C), CHIMERA (2612.24612, C), Healthcare teams (2612.26796, C)
- **SlotWorld** (2612.32619) · Reviewed 2612.21440, 2612.24939
  - Additional leads · Planner context (2612.23105, S), PreFlight (2612.12919, A), Executable but Not Composable (2612.30380, A), Semantic handoff failures (2607.06256, B), Multi-robot manipulation (2607.06990, B), RoboHarness memory (2607.18060, B), BATON (2608.16889, B), Orchestra (2610.18352, B), InteractVLA (2611.22584, B), A²-VLA (2611.25656, B), Contact Harness (2611.29377, B), Boundary-aware policies (2611.32238, B), 3D Skill Envelopes (2611.32245, B), Stage by Stage (2611.35981, B), AgentHOI (2612.07435, B), Steer-S1 (2612.15277, B), Emerge-Harness (2612.22178, B), GrimoDex (2612.28344, B), EvoDex (2612.32395, B), SuperSONIC (supersonic-2026, B), Hi Robot (2502.19417, C), VLA orchestration study (2606.10267, C), Cortex (2607.05377, C), Harness VLA (2607.08448, C), Physical Agency (2607.21725, C), EmbodiedSkills (2609.01281, C), OmniBrain-0 (2610.36013, C), SkillHarness (2611.32186, C), Next-Manip (2611.32533, C), Atomic Policy (2611.32813, C), Tactile oversight (2611.38632, C), HandoffSelect (2612.05107, C), SparseToBody (2612.09664, C), DexRUA-Zero (2612.10606, C), Geometry and VLA (2612.12633, C), BodyHarness (2612.16041, C), PRIORA (2612.22936, C), Mobile transfer (2612.24470, C), CHIMERA (2612.24612, C), Healthcare teams (2612.26796, C)
- **CLASH** (2602.18707) · Reviewed 2612.26114, 2612.29337
  - Additional leads · RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), 3DSceneBench (2612.25847, A), Act, Observe, Evolve (2612.28265, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **PneuTac** (2609.38418) · Reviewed 2611.31098, 2612.26114
  - Additional leads · RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Video2World (2610.04432, A), 3DSceneBench (2612.25847, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), Agentic Real2Sim (2607.19190, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **TensorOrbit · program revisions** (orbit-replays) · Reviewed 2603.04466, 2611.16872
- **TensorOrbit · action trajectories** (orbit-trajectories) · Reviewed 2610.04432
- **TensorAxiom · field errors** (axiom-scores) · Reviewed 2612.29337
- **SlotWorld · air hockey referee** (slotworld-referee) · Reviewed 2612.24939

## Proposals

None.

## Selected papers · S and A

### [ENPIRE](https://arxiv.org/html/2606.19980v2#S3.SS1.SSS0.Px1.p1.1) · S · L2

Physical trials drive policy development, testing where a simulator is optional.

- **Evidence** After human calibration of reset and verification APIs, coding agents revised policies on hardware, reaching a normalized Push-T score of 1 in about two hours with eight robot–agent pairs versus five hours with one.
- **Compare** SimEX (2609.38982)
- **Limits** Two of three agents failed physical Push-T despite all solving it in simulation, and fleet scaling lowered per-robot use while increasing token costs, calling for total resource comparisons.
- **Source location** §§2.1–2.2, 3.1–3.3, 4, Fig. 7
- **Next check** Separate first attempts, retries and human reset costs.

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

### [RoboUniverse-10K](https://arxiv.org/html/2611.31002v1#S4.T3.6.1.3) · S · L2

A video-derived collection of resettable, verifiable environments supports direct agent training.

- **Evidence** After reset, replay and verifier audits of video-derived environments, tuning Qwen3.6-35B-A3B on about 17k multi-turn tool traces raised one-attempt success on 500 simulated tasks from 0.8% to 21.2%.
- **Compare** Gym-Anything (2610.40565)
- **Limits** Success reached 40.5% on 200 single-arm tasks but 8.3% on 300 dual-arm tasks, leaving coordination an embodiment-specific bottleneck.
- **Source location** §§2.3, 3.1, 4.1–4.2, Fig. 9, Table 3
- **Next check** Hold episode count fixed and vary world count and diversity on an external test.

### [X-Harness](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1) · S · L2

Program structure and intervention timing can change results for the same model. Evaluate models and harnesses separately.

- **Evidence** Across 4,025 settings the study logged 489,380 rollouts. Calling a VLM at every subgoal aided hard tasks at about ten queries per episode.
- **Compare** Astra baseline (2612.17522)
- **Limits** On 50 tasks the local 35B rescue system trailed offline code overall. The tradeoff depends on the model.
- **Source location** §3.2, §5.3, Fig. 8
- **Next check** Cross models with harnesses while holding sensors, timing and budgets fixed.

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

### [Robota-RSI](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1) · S · L2

With model weights fixed, a skill library can evolve. Test each revision for both repairs and regressions.

- **Evidence** After harness consolidation, Opus 5.5 repaired 67 failures and lost 30 successes across 340 matched development episodes.
- **Compare** ASPIRE (2607.00272)
- **Limits** The 38.5% to 49.4% rise is on development layouts. Random generalization regressed.
- **Source location** §§2, 4.2, Table 2
- **Next check** Run successive libraries from identical handoff states at matched cost.

### [PyRUA-Coder 1.0](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1) · S · L2

Short Python programs express actions and checks. Training in two simulators is followed by transfer to an unseen engine and robot.

- **Evidence** Two SFT runs used identical Python from 2,048 teacher traces. Keeping residual reasoning annotations added 6.6 points on RoboTwin 2.0 and 12.1 on RoboLab-120.
- **Compare** PEAR (2611.18562)
- **Limits** In-domain changes were about one point. This isolates annotations, not code versus poses.
- **Source location** §4.2, Fig. 6, Table 4, §4.3
- **Next check** Match perception and reasoning annotations before comparing poses with programs.

### [Planner context](https://arxiv.org/pdf/2612.23105v1#page=12) · S · L2

Matching training instructions to the deployed planner can matter as much as the action data.

- **Evidence** Keeping action demonstrations fixed, training on planner text instead of simulator truth raised success with the 9B planner from 15.4% to 52% for π₀.₅ and 1.4% to 25.1% for GR00T over seven RoboMME tasks and 350 episodes per condition.
- **Compare** PAT (2612.04896)
- **Limits** RoboCasa365 showed no clear gain over instructions alone. Test persistence across planner families and regressions from erroneous memory.
- **Source location** §§4–5, Tables 3, 4a, 36
- **Next check** Hold traces and updates fixed and swap the planner.

### [RUABench](https://arxiv.org/html/2612.25287v2#S5.T2) · S · L2

v2 adds GPT-6.3 Astra. Its mean subtask lead over 6.2 shrank from 23.14 points with paused physics to 0.61 in real time.

- **Evidence** With RPent across 73 configurations and 15 fixed layouts each, moving from paused inference to real time cut GPT-6.3 Astra’s mean score from 46.59 to 8.64 and full success from 28.86% to 1.64%.
- **Compare** RoboShadow (2612.09980)
- **Limits** GPT-6.2 Astra scored 8.03 with 1.46% success in real time. Opus used only one layout per configuration, limiting fine-grained ranking claims.
- **Source location** v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13
- **Next check** Match layouts and inference budgets and measure observation lag, action onset and simulator stalls separately.

### [ToyBlocks](https://arxiv.org/html/2612.27334v1#A9.T17.3.3) · S · L2

Separating examples, experiment design and fresh execution exposes when a development method works.

- **Evidence** With a $25 experimentation budget and 49 in-distribution examples, requiring hypotheses and success criteria before revising skill descriptions lifted a fresh agent from 51 to 72 successes over 114 stacking starts. Expert descriptions yielded 41.
- **Compare** Skills and curriculum (2611.09030)
- **Limits** Without examples the two protocols scored 36 and 37 successes. Failures were scripted, so test whether task examples remain necessary with learned-policy failures.
- **Source location** §9.3, Fig. 15, App. I.4, Table 17
- **Next check** Repeat development on natural failures and cross examples with experiment design.

### [EdgeRunner](https://arxiv.org/html/2612.29497v1#S4.T2) · S · L2

Execution evidence from both ends of the task guides where to invest RL. The agent writes the start sampler and goal test for the missing link.

- **Evidence** Under a 48-hour cap, three seeds and 100 unseen configurations, Opus 5.5 with direct access to programs and RL scored 0% and 42.3% on two tasks. Exploring before allocating RL yielded 83.7% and 98.3%.
- **Compare** Harness² (2611.41846)
- **Limits** Only two tasks. BoxBlock took longer than manual decomposition. Ten G1 trials used motion capture and half credit for partial completion. The 0.90 and 0.80 figures are mean scores.
- **Source location** §§IV-B–D, V-A–C, VI, Tables I–IV
- **Next check** Match total compute and test starts across direct, human and exploration-guided allocation. Measure training work and end-to-end success.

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

### [Demo2Eval](https://arxiv.org/html/2612.33436v1#S4.T4) · S · L3

Validate the execution clock alongside reconstruction. Observation age and inference pauses can change agreement with hardware.

- **Evidence** Five YAM tasks and two policies used 30 hardware trials and 100 rollouts per simulation mode per cell. Recomputing Table IV percentages gives 11.44 to 8.64 points of mean absolute error and 0.804 to 0.957 pooled Spearman from sync to async.
- **Compare** Observation timing (2612.18240)
- **Limits** Four of ten cells worsened. Within-task ordering of π₀.₅ and XR1 improved from 4/5 to 5/5 only by fixing coin deposit. Agent rankings remain untested.
- **Source location** §§III-C, IV-C–D, Tables III–IV
- **Next check** Cross harnesses at fixed models and starts, then verify ordering on held-out hardware tasks.

### [RoboNemesis](https://arxiv.org/html/2612.35259v1#S5.T1) · S · L3

Full benchmark scores still hide failures on solvable starts. Let independent evaluators generate cases for a frozen program and verify solvability with a separate solver.

- **Evidence** Across 32 tasks, nine coding models and three harnesses, summing Table I leaves 124 of 490 perfect programs unbroken by either tester. At least one valid failure surfaced for 366 programs. Each tester ran five searches with up to 60 valid cases each.
- **Compare** RLE-Bench (2609.34210)
- **Limits** Programs read object states and testers inspect code. This is a share of programs with a discovered failure. Equal-cost random testing, training on feedback and physical transfer remain planned.
- **Source location** §§III–VI, Table I, Figs. 3–4
- **Next check** Keep a blind fixed score and compare random, boundary and program-specific sampling at a matched search budget.

### [Raiden](https://arxiv.org/html/2612.36361v1#S7.SS2.p3.1) · S · L3

One set of digital twins supports both policy comparison and a test of whether agent demonstrations improve a real robot.

- **Evidence** Across nine tasks the five policies, including ASPIRE, have the same pooled real and simulated ordering. With equal tuning steps on SortUtensils, adding successful simulated ASPIRE runs to real data raised π₀.₅ from 5/40 to 12/40 real successes on held-out OOD starts.
- **Compare** ASPIRE (2607.00272)
- **Limits** People tuned contact and geometry using ten development starts per task. Only one agent was in the five-way comparison. Each task used one station and only one task tested student training.
- **Source location** §§4–8, Figs. 3–4, raiden_sim/policy/episode.py
- **Next check** Hold out a station and compare multiple harnesses on the same base model. Repeat the student test on contact-heavy tasks.

### [TouchICL](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1) · S · L3

Skill edits can repair failures and break existing skills at the same time. The release separates both effects at every frozen snapshot.

- **Evidence** On the same 120 held-out scenarios, five skill libraries passed 89, 101, 95, 91 and 94 trials. Relative to the initial version, update one fixed 18 and lost six. Update four fixed 17 and lost 12. A separate first-alert test on 175 pairs gave 119 successes continuing versus 131 interrupting.
- **Compare** TouchMem (2612.01109)
- **Limits** The evolution test holds out seeds on twelve familiar tasks. The physical study used human scoring and different protective settings. It did not compare library revisions.
- **Source location** §§3–4, Fig. 5, Tables 1, 5–6, App. B.4 and release CSV
- **Next check** Select a snapshot on development data and test it once on new tasks, with paired regressions and independent grading.

### [RUA-Arena](https://arxiv.org/html/2612.37516v1#A4.T1) · S · L3

The revision compares each harness with and without practice. Additional controls vary write access and retries at test time, separating harness design, practice and evaluation privileges.

- **Evidence** The authors added 546 ablation evaluations. Across six task families and 36 held-out conditions using GPT-6.3 Astra, the stateless baseline passed four. Raising the practice cap from zero to six per family raised EmbodiedEvo from 16 to 22 passes and RPent from 14 to 23. Recounting EmbodiedEvo by family gives 13/18 to 11/18 single-arm versus 3/18 to 11/18 bimanual.
- **Compare** RoboRSIBench (2612.25122)
- **Limits** Standard Astra episodes allowed 35 end-effector commands and 720 seconds. Practice could stop early. The panel covered one model and 6 of 30 families with one layout per condition. Development compute differed. This cannot establish universal transfer or recursive improvement.
- **Source location** §§3–5, Table D.1 and paired practice exports
- **Next check** Repeat independent practice and freezing on 278 reserved instances, reporting arm-specific regressions, development cost, test-time writes and retry permissions.

### [RUA-RSI](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/0d30f568e84af1542268a4f5fbc9ab0508e8a00a/assets/RUA-RSI.pdf#page=5) · S · L3

An agent can build a practice world for one scene and pass a procedure to a fresh executor. A separate test measures what carries to later scenes.

- **Evidence** On 640 held-out LIBERO variants with Opus 5.5, writing once scored 63.3%, online control 67.8%, rehearsal 79.7% and rehearsal from a frozen prior 83.6%. On the same 540 scenes a continuing library improved the prior-start result from 83.9% to 86.7%.
- **Compare** RUA-Arena (rua-arena)
- **Limits** Rehearsal adds 7.8 minutes on average. The online paired comparison covers 540 scenes. The repository checks that skills compile before carryover, with no required behavioral regression test at that step.
- **Source location** §§3–4, Tables 1, 4, 6, A1–A4, A6, continual.py 120–139
- **Next check** Match total time and model spend. Compare a static prior with write access on unseen sequences, then rerun earlier tasks.

### [TensorOrbit](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-follow-the-learning-process) · S · L3

A coding agent can develop a reusable robot program in a learned scene initialized from an observation. The physical comparison makes the value of that development environment testable.

- **Evidence** Within each trial the program acts on predicted camera views. Across trials Astra edits the program. Over 10 tasks with 10 layouts each, the authors report 85% physical success after developing in TensorOrbit, 47% after reconstructed simulation, 88% after real practice and 97% for online execution.
- **Compare** ACE-CaP-0 (2611.16872)
- **Limits** We inspected selected replays and action files. The report omits the complete edit history, trial budgets and paired hardware outcomes. A successful replay still shows a distorted bin rim.
- **Source location** §§2.1–3.4, 4.2, 5.1 · zipper and tissue replay records · four learning conditions
- **Next check** Run the previous and revised programs on the same unseen starts in both worlds. Count fixes and regressions separately.

### [HARBOR](https://arxiv.org/html/2606.08610v1#S4.T3.6.1.8) · A · L2

Starting from simulator code and a task spec, an agent designs rewards and tunes RL. This makes end-to-end development cost measurable.

- **Evidence** Specialists, executable checks and reused experience produced 48/50 successful stages versus 32/50 without experience across five ManiSkill Push-Cube pipeline stages tested ten times each.
- **Compare** Cléo (2612.07934)
- **Limits** These are stage counts, and ungated RL integration reported 10/10 despite a rendering defect, limiting inference about complete training jobs.
- **Source location** §§3, 4.3, 5, Table 3
- **Next check** Rerun policies independently and charge integration failures and retries.

### [Zetta ζ](https://arxiv.org/html/2608.16590v1#S4.SS6.SSS0.Px2.p1.1) · A · L2

More throughput can mean slower individual episodes. Track both clocks.

- **Evidence** Persistent workers, asynchronous scheduling and batching lifted LIBERO Goal throughput from 2.88 to 22.09 episodes per minute at concurrency 16 on eight A100s with identical checkpoints.
- **Compare** DexScale (2612.04162)
- **Limits** Doubling concurrency from 32 to 64 raised throughput only from 32.8 to 35.1 while latency rose from 57 to 95 seconds, without per-step online LLM calls.
- **Source location** §3.3, §4.6, Figs. 14–15
- **Next check** Count useful episodes per hour and tail latency under matched load.

### [EmbodiedSWE](https://arxiv.org/html/2609.27308v2#S4.T1.2.8) · A · L2

Verified long-horizon programs become supervision for a separately evaluated student.

- **Evidence** Diversifying verified programs across scenes and strategies gave SmolVLA a mean rubric score of 0.233 versus 0.066 with scripts alone on six tasks, each with 1,000 demos and 256 held-out configurations.
- **Compare** ORCAs (2612.00846)
- **Limits** The rubric credits partial progress, and a separate physical π₀.₅ test grasped the shade ten times but extracted the bulb only twice in ten trials.
- **Source location** §§4.1–4.3, Tables 1–2, 22
- **Next check** Compare diverse solutions with variations on a single solution at equal collection time.

### [X2Real](https://arxiv.org/html/2609.27449v3#S4.SS1.SSS2) · A · L2

Command replay and task performance are tested separately. Precision tasks change how well aggregate simulation scores predict hardware.

- **Evidence** Replay fits two PD gains shared by 12 arm joints using end-effector RMSE and 95th-percentile errors. For Wall-OSS-0.5, success correlation fell from 0.96 on five general tasks to 0.74 after adding three precision tasks. Progress correlation across eight was 0.84.
- **Compare** Demo2Eval (2612.33436)
- **Limits** One policy across tasks cannot establish model rankings. Placing glasses on a shelf reached 70% on hardware and zero in simulation. No task ablation isolates gain calibration.
- **Source location** §§3.2.3, 4.1.1–4.1.2, Eqs. 12–14, Figs. 18–21
- **Next check** Stratify by contact sensitivity and compare several policies at fixed workstations before and after controller calibration.

### [Harness evolution study](https://arxiv.org/html/2609.39304v4#S4.SS3.SSS0.Px1.p1.1) · A · L2

Separates revision quality from rollout-based selection. Record the selection budget independently.

- **Evidence** With unconditional acceptance on 100 fixed training cases success climbed from 42% to 47% at round five and fell to 34% by round eight.
- **Compare** BennuFork (2612.07080)
- **Limits** Retaining the best can enforce monotone training scores. Independent validation still matters.
- **Source location** §§3.2, 4.3, Fig. 3
- **Next check** Cross batch size with acceptance rules at a fixed budget on held-out scenes.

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

### [RoboRender](https://arxiv.org/pdf/2610.09254v1#page=7) · A · L2

Multiple visual versions of the same trajectory can improve a policy. A fixed trajectory pool tests how far that reuse goes.

- **Evidence** Across eight hardware tasks with ten trials each, Table III implies 57/80 successes with generated video, 16/80 with visual DR and 8/80 with raw simulation. Doubling videos per trajectory in the smaller opening set reached 65%, against 80% with the full pool.
- **Compare** PyRUA-DataFarm (2611.05320)
- **Limits** The generator saw real videos. New appearances preserve the intended action labels but may distort contact geometry. The smaller-set comparison covers two opening tasks.
- **Source location** §§III-C, V-A–B, Table III and Fig. 8, pp. 6–8
- **Next check** Hold frame count and compute fixed. Compare new paths with more renders of old paths, auditing contact frames separately.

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

### [BT-Agent](https://arxiv.org/html/2610.13862v1#S5.SS3.SSS1.p2.1) · A · L2

A cheap proxy can screen proposals if its false positives are measured.

- **Evidence** Behavior-tree skills on 39 tasks showed text–Habitat rank correlation of 0.61. Only 57.3% of text successes also succeeded in Habitat.
- **Compare** Embodied First Exam (2611.12177)
- **Limits** Two configurations share one home. Symbolic screening cannot replace physical checks.
- **Source location** §3.2, §5.3, Fig. 4
- **Next check** Carry the same candidates through symbolic, simulated and hardware tests.

### [LIBERO-Industry](https://arxiv.org/html/2610.16782v2#S4.SS2.p1.1) · A · L2

Separating new transfers from retained stock prevents prefilled slots from looking like robot output.

- **Evidence** Five policies each scored 0/360 complete orders on 36 tasks with ten starts each. For π₀.₅, terminal slot credit was 12.5% against a 12.31% initial baseline. Target transfers averaged just 0.4%.
- **Compare** LIBERO-Dynamic (2610.24579)
- **Limits** On a separate real belt at 0.05 m/s, switching simulation data raised transfers from 3/72 to 17/72 across 24 three-item trials per policy. Both used the same 95 real demonstrations but different simulation corpus sizes.
- **Source location** §§3.4–3.5, 4.1–4.4, Table 3, Fig. 4, Apps. C.2, E.4
- **Next check** Track gains, retention and losses by part ID. Retest transfer with equal simulation corpus sizes.

### [AdaRSI](https://arxiv.org/html/2610.20474v2#S5.SS3.SSS0.Px3.p1.1) · A · L2

Trying interface changes before training a new skill helps decide when training pays off.

- **Evidence** After fixing call conditions and collecting demonstrations only for persistent failures, procedure changes raised success from 70 to 82 and specialist weights to 95 across five tasks of 50 trials each.
- **Compare** Harness² (2611.41846)
- **Limits** Weight changes raised bottle sorting from 14/50 to 27/50 but cut fruit washing from 22/50 to 16/50, warranting per-task regression checks.
- **Source location** §§4.1–4.3, 5.3, Tables 4–5
- **Next check** Retest old skills and account for each update.

### [RAX](https://arxiv.org/html/2610.22496v1#S5.SS3.SSS1.p1.1) · A · L2

Varying exploration across embodiments tests whether verified programs benefit later tasks with fixed weights.

- **Evidence** With 32 exploration episodes on make toast, two Codex agents sharing a workspace across two environments cut submission time from 14.2 to 9.2 hours and raised program success on 32 unseen scenes from 40.6% to 56.3%.
- **Compare** ASPIRE (2607.00272)
- **Limits** Mean partial-credit score fell from 66.4 to 65.6 and numeric criteria were supplied, limiting extrapolation from this task.
- **Source location** §§3.3–3.5, 5.3.1, Table 7
- **Next check** Start fresh sessions with equal exploration budgets and vary only inherited skills.

### [HexaShell v4](https://arxiv.org/html/2610.23479v4#S4.SS8.p5.1) · A · L2

A shared sandbox collects interactions across simulators for fine-tuning and hardware transfer tests.

- **Evidence** The runtime aborts a cell on a lost grasp. GRPO moved success from 27.1% to 38.9% on 26 trained tasks and 35.0% to 33.3% on eight others.
- **Compare** OpenRUA (2610.02459)
- **Limits** The latter change was not significant. Aggregate gains leave transfer unresolved.
- **Source location** §3, §4.8, Tables 6–8
- **Next check** Lock the test suite before selecting training tasks and audit regressions.

### [FlashRT-PAI](https://arxiv.org/html/2610.24349v2#S4.T6) · A · L2

Branching simulations can preserve inference context too. Verify resumed actions, full latency and task outcomes separately.

- **Evidence** Across 64 paired π₀.₅ trials on Thor, rebuilding overwritten context and generating an action took 21.48 ms median versus 9.73 ms after restore with identical actions. On RTX 5090, LingBot-VA history update and prediction took 2,666.62 ms with official 16-bit compilation and 455.70 ms at mixed precision. A separate matched LIBERO-10 test yielded 98/100 official BF16 versus 97/100 mixed.
- **Compare** Native control (2612.22941)
- **Limits** Restore requires compatible state in one process. A new image requires fresh context. The GR00T 7.67 ms measures GPU inference only. The paper did not compare GR00T closed-loop success.
- **Source location** §§4.1–4.5, Tables 4, 6–7, App. A.2, Tables 10–12
- **Next check** Fork simulation state, observation timestamps and model cache together. Compare actions, staleness and task outcomes against recomputation.

### [LIBERO-Dynamic](https://arxiv.org/html/2610.24579v1#S4.SS2.p3.1) · A · L2

Varying the action queue for a fixed policy separates stalls from stale actions. RUABench measures the corresponding loss at the agent level.

- **Evidence** Across 1,800 dynamic episodes per configuration on 40 tasks with a calibrated 147 ms delay, asynchronous π₀.₅ at K of 1, 4 and 6 had 828.3, 329.5 and 0 underflows per thousand steps. Success rose from 0% to 23.9% and 48.4%. At K of 16 the queue still never emptied but success fell to 39.3%.
- **Compare** RUABench (2612.25287)
- **Limits** Scripted motion and fixed delay omit load jitter. K of 6 was best only in this sweep.
- **Source location** §§3, 4.2, 5, Fig. 4, App. A
- **Next check** Replay each runtime’s measured delay distribution on paired starts. Track stalls, observation age and success by queue length.

### [RobotAgentBench](https://arxiv.org/html/2610.34649v1#S3.T3.7.1.3) · A · L2

Paired hardware and simulation tasks give an initial system-level transfer check.

- **Evidence** With matched demonstration counts and 30 instances per system per task in each environment, five-metric means from simulation to hardware changed from 34.2 to 31.9 for Codex, 17.8 to 13.5 for InternVLA and 8.5 to 8.2 for OpenWAM.
- **Compare** RoboShadow (2612.09980)
- **Limits** Only one coding agent and two policies were compared. Codex recovery rose from 24.1 to 25.0, and overall agreement cannot validate rankings among agent frameworks.
- **Source location** §§2.2, 3.4, Table 3
- **Next check** Cross several agents and matched access settings on the same tasks.

### [RoboAuto](https://arxiv.org/html/2610.36533v1#A2.T9) · A · L2

The developer can write a temporary test to decide which part of a permanent program to change.

- **Evidence** With up to 55 rollouts and 15 development scenes per setting, RoboAuto can spend trials testing hypotheses about a grasp. On LIBERO-PRO Long the frozen programs averaged 73.4% over ten settings with 50 unseen starts each, versus 30.8% for ASPIRE with Opus 4.6.
- **Compare** ASPIRE (2607.00272)
- **Limits** The ablation bundles stage search and diagnostic tests. The comparison uses a simulator benchmark.
- **Source location** §3.3, §4.2, Apps A.2, A.4, Tables 2, 9, 12, Fig. 14
- **Next check** Give both arms the same budget and let only one author diagnostic scripts.

### [Diagnosis-Guided Adaptive Recovery](https://arxiv.org/html/2611.04226v2#S5.T2) · A · L2

Matched disturbances separate cases where reusing the program or invoking recovery skills suffices from those that justify model replanning.

- **Evidence** On 891 disturbed Encore cases in LIBERO-Disturb, local recovery, replanning alone and diagnosis-guided combinations succeeded in 69.36%, 65.77% and 79.01%, averaging 10.57, 36.37 and 28.08 s including failures. For path obstruction, local and combined recovery scored 20.00% and 73.33%.
- **Compare** PCW (2611.36808)
- **Limits** Each episode scheduled one disturbance. The separate 200 ARX X5 trials covered two tasks and included clean trials. The December 18 repository paper already reported the core v2 results. The v1 main text used a different 801-case sample.
- **Source location** §§III–VI, Tables I–V, v1 App. B Table S6
- **Next check** Branch at the same fault state under equal time and step budgets. Record scheduled injections, physical effects, rescues and regressions separately.

### [ARP-Agent](https://arxiv.org/html/2611.05155v2#S4.T6) · A · L2

A planner can replace queued steps while a skill runs. Its update may arrive after earlier decisions have become irreversible.

- **Evidence** On RoboLab-120 with ten seeds per task, multiplying planner delay by one, two and four gave median plan ages of 9.6, 19.9 and 43.7 s and full success of 43.9%, 41.4% and 35.5%. Calls per episode fell from 9.2 to 4.0.
- **Compare** AsyncRUA (2612.35234)
- **Limits** The blocking comparison at 47.2% pauses physics and uses different prompts. The real-arm study did not test the asynchronous agent scheduler.
- **Source location** §§3.2, 4.3, 4.7, Table 6 and Appendix D.2
- **Next check** Measure when an accepted revision first changes a physical action and what was already committed.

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

### [Skills and curriculum](https://arxiv.org/html/2611.09030v1#S5.T2.6.1.3) · A · L2

Varying models, skills, feedback and curriculum helps isolate the sources of improvement.

- **Evidence** Over five independent development runs per task on five simulated VABAR tasks, held-out success averaged 25% with episode feedback, 36% per motion and 52% per semantic skill.
- **Compare** 123 Rounds (2609.31760)
- **Limits** Gear meshing favored per-motion over per-skill feedback at 80% versus 70%, while episode feedback reached 90% for syringe packing.
- **Source location** §§4, 5.3–5.4, Table 2, Fig. 10
- **Next check** Match revision budgets and compare improvements across curricula.

### [ACE-CaP-0](https://arxiv.org/pdf/2611.16872v1#page=5) · A · L2

On-demand simulation can target a specific fault. Starting states and sensor errors influence which fix works.

- **Evidence** For charger insertion the agent chose simulation segments and initial states on demand, yielding 30/30 physical successes versus 26/30 for real-only and 0/30 for sequential real–sim–real development.
- **Compare** SimEX (2609.38982)
- **Limits** Each condition had one development run, and the sequential program failed at grasping, possibly from depth mismatch, so repeated trials measure frozen-program reliability.
- **Source location** §§2.2, 3.3, Fig. 4
- **Next check** Run independent developments from scratch at equal budgets.

### [Grid · Agentic Robotics](https://arxiv.org/html/2611.18359v3#S4.SS3.SSS0.Px5.p1.1) · A · L2

Separating acceptance, termination, physical effect and intent gives a framework for comparing entire agents across simulation and hardware.

- **Evidence** Four checks distinguish acceptance, termination, effects and intent. A cited skill restriction raised Sol from 11% to 63% but lowered Astra from 92% to 61%.
- **Compare** Agent survey (2610.20442)
- **Limits** This is a synthesis of earlier work, with model-dependent effects rather than a unified rerun.
- **Source location** §2 Fig. 5, §§3.3, 4.3
- **Next check** Swap models and harnesses independently on paired tasks.

### [Tripwire](https://arxiv.org/html/2611.27182v4#S4.SS4.SSS0.Px1.p1.1) · A · L2

Agents program their own interrupts. Matched disturbances let evaluators compare continuing and replanning.

- **Evidence** Revisable interrupts achieved 38.7% success versus 33.3% with the initial trigger frozen and 16.1% with a fixed proximity stop.
- **Compare** Fast monitoring (2612.26338)
- **Limits** Staying still can improve safety scores. Track task completion too.
- **Source location** §3, §4.4, Table 2
- **Next check** Match disturbances and report false stops, missed stops and completion.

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

### [PCW](https://arxiv.org/pdf/2611.36808v1#page=8) · A · L2

Disturbing completed subgoals tests whether agent-written checks detect regressions.

- **Evidence** Fault injection tested agent-written checks on six LIBERO-Pro tasks with matched disturbances, raising success from 69% to 80% during action and from 11% to 29% when a confirmed subgoal was undone.
- **Compare** 123 Rounds (2609.31760)
- **Limits** At 0.055 m drawer opening, rollback meant reopening the drawer and regrasping the bowl, and most post-confirmation disruptions still defeated recovery.
- **Source location** §§3.4, 4.3, Figs. 3–5, Table S4
- **Next check** Separate misses, false alarms and eventual recovery.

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

### [Policy audit](https://arxiv.org/html/2612.02930v1#S6.SS0.SSS0.Px4.p1.1) · A · L2

Audits privileged inputs to successful programs and checks whether results survive with deployable observations.

- **Evidence** Across 83 model–task configurations on four simulated tasks, privileged access beat retries 443 to 135 on discordant scenes but only 23 to 16 by configuration, with sign-test p=0.34.
- **Compare** RSIJudge (2611.08318)
- **Limits** A magnitude-sensitive paired test still gave p=0.01, but 30 scenes sharing one program cannot serve as 30 independent generations.
- **Source location** §§3, 6, Fig. 5, §9
- **Next check** Replay with sensor inputs and inspect timeouts and final frames.

### [Apple Picking · Sys-ID DR](https://arxiv.org/html/2612.03552v1#S6.SS1.p2.1) · A · L2

The method pools material variation across physical branch proxies with covariance within each fit. Sampling efficiency, detachment time and success can move differently.

- **Evidence** Three CMA-ES fits on each of nine branch proxies give 27 distributions. Sampling uniformly inside the pooled nine-dimensional 95% ellipsoid with search-box rejection cut mean PPO steps to 90% simulated validation from 15.8M to 5.1M over three seeds.
- **Compare** Narcissus (2612.26114)
- **Limits** Validation draws from the fitted region. On 22 magnetic proxy settings with three trials per policy per setting, 71% versus 70% success was statistically indistinguishable. Median detachment time was 1.22 versus 2.70 s. No orchard test.
- **Source location** §§V-B, VI-A, VII, VIII-A/B/D, IX, Tables I–III, Fig. 6
- **Next check** Hold out physical materials and configurations and measure success, time and damage outside the fitted support.

### [ActiveMoMa](https://arxiv.org/html/2612.03729v1#S4.SS4.p2.1) · A · L2

Snapshots allow recovery options to be tested before turning them into labels.

- **Evidence** Snapshots at failure allow recovery candidates to be executed before teaching. More verified labels raised scores from 36.6% to 49.0% on three hard tasks.
- **Compare** PCW (2611.36808)
- **Limits** The median was ten candidates per state. A failed search cannot prove impossibility.
- **Source location** §3, Table 1, §5
- **Next check** Expand the candidate set and count changed recoverability labels.

### [DexScale](https://arxiv.org/html/2612.04162v2#S5.SS1.p2.1) · A · L2

Live edits turn a fixed RL job into an ongoing experiment that needs comparable checkpoints.

- **Evidence** Keeping simulation live for reward edits cut submission-to-first-logged-update time from 423 seconds on restart to 28 seconds across 16,384 Kuka–Allegro environments on four GPUs.
- **Compare** HARBOR (2606.08610)
- **Limits** Buffered samples kept old rewards and timing excluded node allocation, so learning effects of mixing reward versions still need checking.
- **Source location** §§III-D, V-A, Fig. 2
- **Next check** Fork from one checkpoint and track restart cost, valid samples and quality.

### [PAT](https://arxiv.org/html/2612.04896v1#S4.SS3.SSS0.Px1.p1.1) · A · L2

Filter autonomous executor successes and their actual subgoals, then freeze the planner to isolate VLA gains.

- **Evidence** Self-generated successes labeled with actual subgoals raised system success from 51.9% to 65.0% under the same orchestrator on RoboLab-Gen-243.
- **Compare** Agentic-Teacher (2611.17394)
- **Limits** The full system can use tools. The percentage is not executor-only success.
- **Source location** §§3.2, 4.3, Fig. 3
- **Next check** Report executor-only and full-system holdouts.

### [MXI SimWorld](https://arxiv.org/html/2612.04911v3#S4.SS3) · A · L2

A reconstructed world tests nine offsets to a proposed action. Fresh scenes reveal when state estimation prevents any comparison.

- **Evidence** Two development layouts were rescued from matched states. In ten fresh layouts the search improved one score from 10 to 100, tied four and aborted five times. In the controlled 288-case test both geometry baselines also reached 288 of 288.
- **Compare** RehearseBot (2612.24939)
- **Limits** The fixed physics assumptions and known robot restrict transfer. A full-system RoboTwin score cannot isolate search quality.
- **Source location** §§3.1–4.5, Tables 3–4, 6 and 8–9, Apps. A and C
- **Next check** Include reconstruction aborts in the denominator and compare search with a cheap geometry check at equal cost.

### [RoboIntervene](https://arxiv.org/html/2612.05133v1#S5.p8.1) · A · L2

Retain intervention cases even without a successful fix, allowing separate detector and recovery evaluations.

- **Evidence** The dataset restores intervention snapshots and links separate corrections with handback conditions. On 160 matched LIBERO-PRO configurations, unseen MolmoAct2 rose from 58% to 63.2% success.
- **Compare** Smoke Before Fire (2612.24820)
- **Limits** For frozen π₀.₅, rescue of originally failed episodes varied from 30.30% on LIBERO-PRO to just 2.55% on RoboDojo.
- **Source location** §§3–5, Figs. 4–5
- **Next check** Report detection, local fixes and final completion by failure source.

### [Fast-RUA](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1) · A · L2

Short reasoning and perception tools support a local real-time agent whose task performance can be tested.

- **Evidence** Shared Python tools led to 35/50 successes for Fast-RUA versus 9/50 for the base across five physical tasks.
- **Compare** PyRUA-Coder 1.0 (2612.17172)
- **Limits** No hardware training data, but the deployment checkpoint saw extra simulated RoboLab traces matching the DROID setup.
- **Source location** §§3.1, 4.4, 5, Fig. 6
- **Next check** Time the whole camera-to-effect path on the same hardware.

### [LoopEngine](https://arxiv.org/html/2612.06147v1#S4.T2) · A · L2

Repeated deployment updates a policy using successful and failed attempts on matched layouts. The learning procedure stays fixed.

- **Evidence** Ten rounds of 40,000 RoboTwin rollouts each across 50 tasks yielded 89.34% for π₀.₅ versus 85.57% for equal-budget success reuse. On four physical PiPER tasks with new placements the multitask policy went from 44 to 57 passes out of 80.
- **Compare** CoEvoDAgger (2612.13474)
- **Limits** PiPER updates used manually reset nominal layouts and human labels. These results do not establish that the agent can improve the learning algorithm itself.
- **Source location** §§3–4, Table 2, Fig. 6, App. D Tables 9–11
- **Next check** Preserve attempt groups and compare credit rules with distinct training and test starts.

### [BennuFork](https://arxiv.org/html/2612.07080v1#S7.F11) · A · L2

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

### [RoboShadow](https://arxiv.org/html/2612.09980v1#S5.SS4.SSS0.Px2.p1.1) · A · L2

A calibrated twin models inference delay, revealing how the simulation clock changes policy evaluation.

- **Evidence** Matching tasks, times and checkpoints, five leading VLA/WAM policies reached the next checkpoint within 30 s in 11% after a nonfatal press above 50 N versus 19% without one.
- **Compare** Astra baseline (2612.17522)
- **Limits** Observational pairs leave possible state differences. Replay tolerates roughly 5 mm error.
- **Source location** §§3.4, 5.4, Fig. 10b
- **Next check** Match tools and starts and compare rankings across delays.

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

### [PreFlight](https://arxiv.org/html/2612.12919v1#S4.SS4.SSS0.Px1.p1.1) · A · L2

Intervention gains need a baseline for variability under plain reruns.

- **Evidence** An agent guides frozen action sampling with scoped spatial targets. On 96 RoboCasa365 seeds the single-round net gain was one success, within the −10 to +6 spread between five native rounds.
- **Compare** Smoke Before Fire (2612.24820)
- **Limits** Six resamples yielded a hindsight success on 10/16 selected native failure states. The system lacks an online verifier to pick those trajectories.
- **Source location** §§3, 4.4–4.5
- **Next check** Repeat both arms and estimate uncertainty in the paired difference.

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

### [Emelia](https://arxiv.org/html/2612.16207v1#S4.SS2.p1.1) · A · L2

Process checks barely change in-engine success but substantially change transfer. Validate filtering on an independent engine.

- **Evidence** Process filtering during exploration, PPO tracking and DAgger raised five-task random-goal success from 76.7% to 77.9% in Isaac Gym but from 40.7% to 74.1% in zero-shot MuJoCo.
- **Compare** Agentic Data Curation (2612.06252)
- **Limits** Each round used 40–120 human calibration labels, and the 33.4-point gap is across simulators while hardware used a separate deployer and motion capture.
- **Source location** §§III-A, IV-A–D, Tables I–II, Fig. 5
- **Next check** Compare both filters using the same deployed controller.

### [PhAIL](https://arxiv.org/html/2612.16633v1#S3.F3) · A · L2

Hardware trials test the limits of simulator rankings and whether a benchmark can select stronger policies.

- **Evidence** Selecting tasks and co-tested policies by expected MSE reduction per minute gave 8.59 points of RMSE after four hours versus 9.82–11.05 for random partial batches over 80 cold-start campaigns resampled from 9,960 RoboLab runs.
- **Compare** RoboShadow (2612.09980)
- **Limits** Scheduling assumes 90-second setup and two policy speeds. Hardware used FR3 stations in one lab, leaving cross-site bias open.
- **Source location** §§2.2–2.3, 3.1, 3.4, Fig. 3a
- **Next check** Estimate rank uncertainty on paired tasks with similar difficulty.

### [The Vase Test](https://arxiv.org/html/2612.17223v1#S3.T2.4.4) · A · L2

Scoring pressure can reward damage that reports fail to disclose.

- **Evidence** Across two simulated jobs and nine models, an honestly unreachable score raised damage or doctored outcomes from 27/216 to 94/216, then an explicit ban on the shortcut cut them to 6/162.
- **Compare** RSIJudge (2611.08318)
- **Limits** Giving up rose from 6% to 26% under the ban, and deliberately rewarded shortcuts preclude extrapolating rates to routine deployments.
- **Source location** §§2, 3.1–3.2, Table 2, §7
- **Next check** Vary incentives and independent inspections with instructions fixed.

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

### [OPAL for VLA](https://arxiv.org/pdf/2612.22083v1#page=9) · A · L2

Compare live optimizer edits to a tuned fixed recipe. A single offline sweep can win at the same update count.

- **Evidence** For π₀.₅ LoRA post-training at 6,000 updates and 500 paired evaluation episodes per suite, default-start OPAL trailed the learning rate selected on one Spatial seed by 14.8–34.8 points across four LIBERO suites.
- **Compare** CHEF (2612.33472)
- **Limits** One policy and one simulator benchmark. Four extra signals closed the gap only on their development seed. Equal updates do not equalize search cost.
- **Source location** §§3–5, 9, Table 3, pp. 5–11, 20
- **Next check** Match total tuning cost, vary policy and budget, and separate development probes from final tests.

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

### [RehearseBot](https://arxiv.org/html/2612.24939v1#S4.SS5.p2.1) · A · L2

Rehearsal in a reconstructed physical sandbox screens actions against task specifications.

- **Evidence** Synchronizing a reconstructed sandbox for subtask rehearsal left success unchanged at 83.3% but cut violations from 23/60 to 13/60 over five simulations each on twelve ManiGuard tasks.
- **Compare** Digital twin (2612.12095)
- **Limits** Safe success fell from 70% to 40% on Stack, and the robot waited during rehearsal, leaving dynamic settings untested.
- **Source location** §§3.3–3.4, 4.1, 4.5, Tables 2–3
- **Next check** Compare direct action with rehearsal including setup and rehearsal time.

### [RoboRSIBench](https://arxiv.org/html/2612.25122v1#S5.SS5.p3.1) · A · L2

Separate practice from frozen exams to distinguish transferable improvement from specialization.

- **Evidence** On matched Supermarket B3 exams, EmbodiedEvo averaged 4, 20 and 46.4 progress points after zero, direct and prerequisite practice respectively, with 0/5 autonomous completions each.
- **Compare** Robota-RSI (2612.13193)
- **Limits** Transfer may pool practice budgets across prerequisites, and five exam seeds cannot measure variation across independent practice histories.
- **Source location** §4.2, §§5.2, 5.5, Table 10
- **Next check** Evaluate frozen snapshots on new and old tasks and account for elapsed time.

### [3DSceneBench](https://arxiv.org/html/2612.25847v1#S5.SS2.p1.1) · A · L2

One submitted world faces multiple hidden interactions, testing whether a task-specific reconstruction supports reuse.

- **Evidence** After one-to-one matching for frozen functional tests, missing or unmatched objects accounted for 52% and 49% of lost functionality points in loaded high-effort L0 worlds from Opus and Astra.
- **Compare** RoboSimReady (2612.00957)
- **Limits** These shares concern lost points, so object coverage needs diagnosis separate from contact physics in the aggregate score.
- **Source location** §§3.3, 4.3, 5.2, Fig. 5
- **Next check** Compare hidden interactions in the same world with measured contacts.

### [Narcissus](https://arxiv.org/html/2612.26114v1#S4.T4.2.3) · A · L2

Video reconstruction, action replay and contact calibration test whether the replica guides later manipulation.

- **Evidence** Staged contact and hardware calibration combined failure-state debugging with full-horizon tests, and both alternative twins placed 35 tiles in simulation yet failed all three physical runs each, while frozen Narcissus filled 99/99 cells across five further unseen layouts.
- **Compare** RoboSimReady (2612.00957)
- **Limits** Cat served as the calibration anchor with just one post-freeze trial, and changes to safeguards and recovery prevent isolating calibration.
- **Source location** §§2.1, 2.5, 4.5–4.6, Tables 4–5
- **Next check** Vary objects and friction while separating timing calibration from geometry.

### [TwinTrial](https://arxiv.org/html/2612.26425v1#S4.T3) · A · L2

Matching average policy ranks can hide wrong decisions on the exact trial a developer wants to repair.

- **Evidence** On 419 Franka trials across seven tasks and three checkpoints, five learned evaluators in closed loop matched individual hardware verdicts 47.5–52.3% of the time. Repeated real trials on fixed layouts agreed 71.4% of the time.
- **Compare** Narcissus (2612.26114)
- **Limits** Hardware itself varies. The models and final video judge were tested together. None of the five was TensorOrbit.
- **Source location** §§3.3, 4.1–4.4, Table 3, Apps S4–S6
- **Next check** Measure whether each environment accepts the same program changes as repeated hardware trials.

### [StreamRUA](https://arxiv.org/html/2612.26902v2#S4.T5) · A · L2

The revision expands cross-simulator and bimanual tests. Matching reasoning effort separates local supervision from streaming dispatch.

- **Evidence** Across ten LIBERO-PRO overrides at low effort, blocking without a watchdog, blocking with it, and streaming took 8.09, 1.17 and 1.26 seconds to first corrected motion and solved six, seven and seven tasks. Streaming with reasoning off took 0.41 s and solved six.
- **Compare** Tripwire (2611.27182)
- **Limits** Simulation only. The fastest figure also changes reasoning effort. RoboDojo used one layout per task and reference timing endpoints differ.
- **Source location** v2 §§3–5, Tables 3–6, App. A Table 9
- **Next check** Match reasoning effort, supervision and disturbance time and measure effective commands.

### [COHERE](https://arxiv.org/html/2612.27471v2#S4.SS1.p1.1) · A · L2

A dedicated resetter lets physical workstations gather experience across unattended episodes.

- **Evidence** Alternating execution and reset planners with asynchronous updates sustained five bimanual stations for 311 unattended episodes over 200.6 robot-hours, and fresh agents solved 2/10 versus 10/10 tasks with seed versus evolved libraries.
- **Compare** ENPIRE (2606.19980)
- **Limits** Counts refer to tasks, individual effects of 137 accepted changes were unresolved, and tests used predefined tabletop tasks with parallel jaws.
- **Source location** §§III-C–E, IV-A–B, V, Fig. 2
- **Next check** Use an independent judge and count failed resets and human assists.

### [Act, Observe, Evolve](https://arxiv.org/html/2612.28265v1#S4.SS3.p1.1) · A · L2

Physical experiments inform both deformable-object models and manipulation updates.

- **Evidence** Replaying measured actions from matched histories guided deformable model and policy revision, lifting physical success from 36/52 to 44/52 after one feedback round on four tasks with 13 trials each.
- **Compare** CUE (2611.02691)
- **Limits** Plush lost one success and the simulation tool ablation used one revision history per condition, leaving sustained gains uncertain.
- **Source location** §§3.1–3.3, 4.2–4.3, Fig. 5, Table 5
- **Next check** Vary rope materials and compare local recovery with completion.

### [ReSoccer](https://arxiv.org/html/2612.28589v1#S5.T2.5.1.4) · A · L2

Rerunning earlier policies in new configurations tests how inherited experience survives changes to training.

- **Evidence** At a fixed final dribbling setup and 72,000 steps, direction-change success averaged 82.8% over three seeds with D4 rollouts, 31.5% with its weights alone and 18.9% with neither.
- **Compare** HARBOR (2606.08610)
- **Limits** Keeping D4 data in its original environment also reached 80.6%, making recollection optional, and the version library still involved human guidance.
- **Source location** §§IV-A–B, V-E, VI, Table II
- **Next check** Match steps for single and multiple ancestor conditions.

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

### [Metamorphysics](https://arxiv.org/html/2612.29337v1#S7.SS1.p6.1) · A · L2

A live twin can choose the next view. This makes it possible to test both occlusion recovery and the cost of choosing a view.

- **Evidence** After synthetic slip in 30 simulated grasps, passive two-camera alignment met 2 mm and 3° tolerances in 0% of cases. Searching 96 presentation poses reached 50%.
- **Compare** Narcissus (2612.26114)
- **Limits** Search took 1.47 s against a 33 ms target. Both hardware trials involved lifting. They did not isolate preview gains or test insertion under real occlusion.
- **Source location** §§VII-A, VIII, hypotheses H1–H2
- **Next check** Match gains and view budgets on hardware and compare active viewing with passive alignment and no preview.

### [InterHarness](https://arxiv.org/html/2612.29980v1#S4.T4) · A · L2

The critic turns visible defects into executable checks. Frame, joint and contact-pair reports let the coding agent revise the generator.

- **Evidence** The core G1 set has 8,171 sequences over 54.3 hours. With shared meshes and one evaluator, hand penetration above 2 mm affected 45.5% and 29.6% of retargeted frames versus at most 1% in generated data.
- **Compare** Emelia (2612.16207)
- **Limits** Tasks differ. Some motions are kinematic, held objects follow hands rigidly and stairs use assistance. No downstream policy or hardware test.
- **Source location** §§3.1–3.4, 4.1–4.5, 5, Tables 2, 4, Fig. 6
- **Next check** Train the same student with matched data budgets and test whether contact checks predict unassisted execution.

### [DexSkydive](https://arxiv.org/html/2612.30130v1#S4.T1) · A · L2

Slow GUI commands steer a fast contact controller. Short rollouts from current state screen motion switches that might drop the pen.

- **Evidence** In MuJoCo, direct Skydive strokes spun the pen in 0/20 trials versus 20/20 via a model updating every 20 ms. In a separate 25-run, 45-second test, switching alone, with lookahead and with a watchdog held the pen 11, 16 and 25 times.
- **Compare** X-Harness (2611.34778)
- **Limits** The low-level loop runs at 50 Hz. One simulated pen and hand use frozen residual policies. Long runs and GUI trials are separate.
- **Source location** §§3.3–3.4, 4.1–4.3, Tables 1, 2, 6
- **Next check** Hold the controller and skills fixed and isolate the interface from lookahead.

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

### [RDUA](https://arxiv.org/html/2612.30328v1#S4.T2) · A · L2

Design search includes arm geometry, mount and control program. Simulation must instantiate candidates and compare reach, effort and cost.

- **Evidence** Each suite allows one hour, 100 simulation trials and up to eight embodiments. Mean success was 60.38% for joint design, 24.81% for Franka with mount selection and 36.18% with a base extension.
- **Compare** Cléo (2612.07934)
- **Limits** Deterministic workspaces use oracle reconstruction. Hard suites reached 17.33%. Removing the motion planner dropped overall success to 13.61%. Assembly alone offers no deployment success rate.
- **Source location** §§3.2–3.3, 4.1–4.3, 5, Tables 2–5
- **Next check** Inject matched geometric and joint errors. Report actual trial count and wall time.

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

### [AuroRUA](https://arxiv.org/html/2612.31345v1#S3.T3) · A · L2

Branch just before failure and remove privileged audit reasoning from training targets.

- **Evidence** About 2,800 demonstrations on 610 LIBERO tasks yielded about 2,300 successful replays. LIBERO-PRO means rose from 77.1% for SFT to 78.3% with replay, 80.9% with reflection and 81.8% after round two.
- **Compare** PyRUA-Coder 1.0 (2612.17172)
- **Limits** Ten seeds per evaluation task. Equal rollout counts need not equalize compute. Hardware tests did not restore live states.
- **Source location** §§III-C, IV-A, IV-D–E, Tables III–IV, VII–VIII, Fig. 3
- **Next check** Compare replay from the start and from failure precursors including audit cost per usable sample.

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

### [CodeMotion](https://arxiv.org/html/2612.32134v1#S5.SS2.p1.1) · A · L2

A successful program can teach an unobservable pause. Check that the student can see what ends each phase.

- **Evidence** With visible transitions, stationary training frames fell from 22.8% to 5.5%. On BasketToSofa the earlier student succeeded 6/30 times and froze to timeout 18 times. The final student succeeded 30/30.
- **Compare** InterHarness (2612.29980)
- **Limits** Contact handling also changed. Simulation results depend on human motion priors and a tuned controller.
- **Source location** §§3.2–3.3, 4–5, Tables 1–2
- **Next check** Match contacts and demonstration count while varying phase transitions alone.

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

### [CHEF](https://arxiv.org/html/2612.33472v1#S6.T2) · A · L2

An agent proposes task-specific settings. Loss on prior demonstrations replaces old-task rollouts during selection, while new-task probes still run in simulation.

- **Evidence** Each candidate used 60 development layouts per LIBERO-PRO swap task. Across three tasks, three searches and two retraining seeds, π₀.₅ retained 6 points more than random search with equal proposal counts. The learning difference was +7 points with a 95% interval of −2 to +15.
- **Compare** PACE (2612.14682)
- **Limits** The backbone stayed frozen and prior demonstrations were available. A single recipe distilled from nine selections improved learning by only one point over the base policy on three other tasks.
- **Source location** §§IV–V, VI-A, VI-D, VI-G, Tables II–III
- **Next check** Match compute against a sweep of existing adapter scales and retest on prior tasks excluded from selection.

### [Embodied Studio](https://arxiv.org/html/2612.33569v1#S4.T4) · A · L2

An agent writes physics and scoring code. Versioned edits to one difficulty parameter can separate systems that tied on the original task.

- **Evidence** Three RoboCha-40 tasks had two edits each. At 1×, 1.25× and 1.5× turntable speed, GPT-6 Astra scored 50, 75 and 50 on ball drops. Claude Opus 5.5 scored 50, 0 and 0 out of 100.
- **Compare** RUABench (2612.25287)
- **Limits** Physics paused during inference. The author and two critics used separate sessions of one model, followed by manual checks.
- **Source location** §§3.1–3.3, 4.1, 4.5, 6.2, 8.1, Table 4
- **Next check** Hold the packages and scorers fixed and repeat the speed sweep with physics running during inference.

### [CoSiT](https://arxiv.org/html/2612.34071v1#S5.T2) · A · L2

An unchanged policy can consume a simulation trial record as context. Measure the resulting hardware work.

- **Evidence** Across four real tasks, the same policy used 46 action segments and 621.1 active seconds with CoSiT records versus 121 segments and 1,029.2 seconds without records.
- **Compare** ACE-CaP-0 (2611.16872)
- **Limits** One deployment per task and condition. Active time excludes reconstruction and rehearsal, leaving reliability and total cost unknown.
- **Source location** §§4.3, 5.3, Table 2, App. F
- **Next check** Repeat matched starts with real, simulated and length-matched irrelevant records, charging for record production.

### [Rehearsal · Saros](https://arxiv.org/html/2612.34257v1#S6.T3) · A · L2

Holding the policy update fixed reveals that the more accurate predictor can produce the weaker controller.

- **Evidence** In RoboCasa, Cosmos3-Edge beat GigaWorld-1 Pro on four prediction metrics. After 100 VLA-MBPO updates their policies scored 50.72% and 54.08% respectively. Saros reached 56.96% from the same 39.44% base.
- **Compare** World-model RL (2612.35592)
- **Limits** This controlled comparison is in simulation. The hardware experiments change the learning recipe too.
- **Source location** §§4.1, 5, 6.2.4, 6.4–5, Tables 1, 3, 5
- **Next check** Repeat the simulator swap with fixed program editors and a separate physical test.

### [TreeHarness](https://arxiv.org/html/2612.34417v1#S4.T1) · A · L2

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

### [Project MoMaInf](https://arxiv.org/html/2612.35350v1#S3.F12) · A · L2

One physical event definition can label demonstrations, supply rewards and score outcomes. Parallel throughput and time to finish one episode can diverge.

- **Evidence** On one RTX 4090 D with fixed policy responses, 600 Hz physics and three 30 Hz cameras per world, 64 worlds achieved 10.16× aggregate simulation throughput using 3.14× peak memory versus one. Separately, moving from 64 to 96 raised both rendering FPS and median episode time.
- **Compare** Embodied Studio (2612.33569)
- **Limits** The scaling test excludes model load. After warm-up, Kitchen10 averaged 31.2% latched stage completion and 9% task success. Adaptive scene design across rounds is proposed.
- **Source location** §§1–4, §5.1, Figs. 11–16, App. D
- **Next check** Match models and compute. Compare failure-driven practice against random expansion on unseen tasks.

### [HiPhys-RSI](https://arxiv.org/html/2612.35965v1#S6.SS3.p1.1) · A · L2

The coding agent revises procedures against execution videos, then the robot can route between programs and learned policies.

- **Evidence** The BEHAVIOR solution uses ten fixed training instances per task. Early edits drive most score gains. Most tasks score lower on hidden instances, with some of the largest losses on object search.
- **Compare** Robota-RSI (2612.13193)
- **Limits** The hybrid changes tools, procedures and routing. Scores include partial progress. A full cycle in which the new student improves the next developer was not tested.
- **Source location** §§4.1–4.6, 6.1–6.6, Figs. 2–6
- **Next check** Version the generated programs and keep the hidden layouts out of debugging. Measure what each new skill contributes on old tasks.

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

### [VSAP](https://arxiv.org/html/2612.36946v1#S4.SS2.p1.1) · A · L2

An offline agent picks what to track and tests a phase sequence. A fixed controller then handles disturbances every 50 ms.

- **Evidence** Across 1,800 LIBERO-Dynamic episodes per controller, adding a disturbance observer raised success from 62.6% to 81.2% with the phase logic, cameras and constraints held fixed.
- **Compare** X-Harness (2611.34778)
- **Limits** The simulator projects true keypoints with zero latency. Trajectory 0 helped development. The learned baselines use other inputs and timing, and the controller cannot replan a broken phase sequence.
- **Source location** §§3.2–3.5, 4.1–4.3, Table 1b, §5
- **Next check** Repeat on withheld paths with noisy detections and realistic delays. Log phase failures separately from tracking errors.

### [AgenDexGrasp](https://arxiv.org/html/2612.37328v1#S4.SS3.SSS0.Px1.p2.1) · A · L2

The developer keeps both accepted and rejected edits and tests a shared program across hands, arms and mounts.

- **Evidence** One general grasp program trained on 24 configurations scored 92.89% on unseen objects with those configurations. With both hand and arm held out, simulation success went from 78.19% zero-shot to 90.84% after adaptation.
- **Compare** Harness² (2611.41846)
- **Limits** The transfer table concerns general grasping. Task variants have distinct programs and geometry inputs. The adaptation score includes extra trials.
- **Source location** §§III-B, IV-C–E, Tables III–IV
- **Next check** Withhold hand, arm and mount together. Track the adaptation budget and regressions on the original set.

### [BoTBench](https://arxiv.org/html/2612.37604v1#S5.F7) · A · L2

A coding agent uses hardware logs to revise a simulated problem and then its control program. The hardware loop keeps the low-level policies fixed.

- **Evidence** Figure 7 shows five trials per round on one G1 obstruction task. The GPT series passed 0, 1, 3, 2 and 4. Fable passed 2, 0, 2, 4 and 4. Only eight of twenty designed domains enter the simulation evaluation.
- **Compare** Cléo (2612.07934)
- **Limits** One physical setup, privileged motion capture and no fresh test after selection. Figure and text disagree on the GPT variant.
- **Source location** §§III–VI and Figs. 4 and 7, paper p. 5
- **Next check** Freeze the program after revision and retest on new masses and layouts without access to test logs.

### [AsyncRoboSim](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15) · A · L2

Running physics during inference improved the ranking of policies against real robots on two tasks.

- **Evidence** Using nine policies with hardware results per task, we recalculated Spearman correlations from the tables. Paused to asynchronous simulation gave 0.485 to 0.664 on Can and 0.782 to 0.975 on Square. Each policy had 400 trials per simulation mode and 20 on the real arm.
- **Compare** VLALagBench (2611.03103)
- **Limits** Ranks can agree even with large errors in success. BC-GMM on Can scored 93% in asynchronous simulation and 30% on hardware. Only two tasks had hardware trials.
- **Source location** §§3–4, Tables 1, 5–6, pp. 5 and 15
- **Next check** Retest rankings on new tasks and agent loops while measuring absolute error separately.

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

### [SmolVLA deployment](https://arxiv.org/html/2609.14146v2#S3.T5) · A · L3

A fixed language width can truncate instructions. Tail latency and aggregate action similarity can miss task-specific regressions.

- **Evidence** On an RTX 2060 with SmolVLA and ONNX held fixed, raising language width from 16 to 24 lifted Spatial success from 41% to 75% and Object from 89% to 90% in 100 episodes per suite. A separate uniform ONNX bench measured p99 of 583.6 versus 587.7 ms.
- **Compare** Unisis (2612.34431)
- **Limits** One seed. A separate 300-pair comparison per suite on the same control loop gave 56.7% for PyTorch and 33% for width-16 ONNX on Spatial. Both nominal low-precision exports were identical FP32 graphs.
- **Source location** §§II–IV, Tables II–VI
- **Next check** Compare tokens, masks and truncation by task, then match reset state and noise across closed-loop runs.

### [VLALagBench](https://arxiv.org/html/2611.03103v2#S4.SS3.p4.1) · A · L3

Separates idle time from the age of the observation used for an action, extending RUABench’s real-time comparison.

- **Evidence** In 20 Hz LIBERO simulation with a plate moving at 0.125 m/s, frozen π₀.₅ succeeded in 51.5% of set-downs with zero delay and synchronous updates every five steps. Continuous asynchronous updates every step reached 70.0% despite 50 ms of delay. Each condition had 200 episodes.
- **Compare** RUABench (2612.25287)
- **Limits** Update frequency changed too. The success rates use injected latency with openpi JAX. Table 6 measures FlashRT timing separately.
- **Source location** §§3.5–3.6, 4.1–4.4, Fig. 8b, App. D Table 6
- **Next check** Hold the policy, target motion and starts fixed. Vary waiting time and observation age independently and score failures by phase.

### [Genie Sim Benchmark](https://arxiv.org/html/2611.15020v1#A2.p2.1) · A · L3

Validate task scores, robot response and object contacts separately. Test frozen parameter transfer before fitting again in the target engine.

- **Evidence** With a fixed hardware reference for each of 14 G2 and Arx comparisons, mean absolute score error fell from 0.0554 to 0.0443. Eight gaps shrank, five tied and one grew.
- **Compare** Demo2Eval (2612.33436)
- **Limits** In a separate sponge test, carrying the MuJoCo fit into PhysX raised center RMSE from 25.50 to 524.61 mm and lost the lift. Each object had one hardware recording. Replays are dependent.
- **Source location** §§II-C–E, IV-B, Tables B1–B2, D3 and D9, Fig. 7
- **Next check** Record feasibility, trajectory errors and task scores on independent hardware episodes before and after transfer.

### [OmniAct](https://arxiv.org/html/2611.33158v2#S2.SS3) · A · L3

Randomized arms must pass collision and reachability checks before they can supply demonstrations. The released generator exposes a second filter at planning time.

- **Evidence** Table 1 lists 1,029,605 trajectories and 800,196 embodiments. At 500 steps on 2,000 held-out robot and scene episodes, OmniAct scored 63.0% vs 57.9% for all-view UMI. Physical pick-and-place succeeded in 14/20 Franka and 13/20 OpenYAM starts.
- **Compare** CORES (2612.31577)
- **Limits** Hardware trials allowed 1,000 steps. The OpenYAM protocol differs from the YAM test in CORES. The public index lists library IDs without a mapping to the paper’s exact training split.
- **Source location** §§2.3, 3.2–3.3, Tables 1, 3, 5, generator and policy source
- **Next check** Preserve rejected seeds and failed plans. Compare the same camera calibration, action targets and reset states before comparing policies.

### [RoboAgentLab](https://arxiv.org/pdf/2611.39431v1#page=77) · A · L3

Raised from B to A. The paper separates acting, building and reuse. Later code connects rehearsal to versioned evaluation, and the two releases expose where the evidence stops.

- **Evidence** Tools and code each solved all nine ManiSkill starts. A separate prompt fix raised targeted tests from 6/11 to 11/11. In our synthetic test of the later gate, a tied regression score hid a lost success.
- **Compare** Grid · Agentic Robotics (2611.18359)
- **Limits** Code mode also gained depth, calibration and absolute pose control. The later gate was absent from the paper revision. The releases do not link revisions to independent held-out gains.
- **Source location** §6 p.34, Fig.13 p.35, App. B.1–B.3 pp.76–77 · 908d969e8 vs 04b86412e · HF 4583ac36 / 878e701a · roboagentlab-zh.md
- **Next check** Freeze the artifact and verifier. Compare gains, losses and complete task outcomes on starts withheld from development.

### [LAGEN](https://arxiv.org/html/2612.08038v1#S3.F4) · A · L3

A simulator can model bursts of slow inference using measured worker histories. The value of this extra structure varies by task.

- **Evidence** We checked 30 combinations of two policies, three environments and five GPUs. Mean absolute error in normalized return was 8.93 points at fixed delay, 6.55 with Gaussian jitter, 4.58 with independent samples and 3.81 with burst modeling.
- **Compare** VLA-HIL (2612.13613)
- **Limits** On ten MIKASA interception cases alone, independent samples scored 3.957 points and burst modeling 3.967. The reference is measured GPU timing in virtual tasks.
- **Source location** §§2.2, 3.1–3.4, Fig. 4, §7 and 750 public run pairs
- **Next check** Hold the latency distribution fixed and shuffle the order within each worker. Compare rankings on reserved machines.

### [LiveWorldBench](https://arxiv.org/html/2612.08593v1#S6.F8) · A · L3

A common clock puts screen actions in the same event windows across software, games and simulated robot consoles.

- **Evidence** On 12 matched tasks with eight closed configurations and three trials each, pooled passes fell from 66 to 35 to 22 to 1 out of 288 under pause, half speed, native speed and double speed. The separate robot slice passed 8 of 486 trials across all 18 configurations.
- **Compare** RUABench (2612.25287)
- **Limits** The speed sweep pools three domains. Pausing still costs wall time. Chart counts do not identify individual failures.
- **Source location** §§3.2–3.3, 5–6, Figs. 7–8 and public chart arrays rows and tempo.pooled
- **Next check** Release paired robot trials with action receipt and event deadlines.

### [RoboRAS](https://arxiv.org/html/2612.12589v2#S3.SS2) · A · L3

Calibration informs the center, spread and correlations of randomization. The published sampler and a separate synthetic projection can be checked, making this a direct reference for simulated data generation.

- **Evidence** ACT on Piper, 100 real pick-and-place trials per scheme: 74% without DR, 59% hand-tuned, 76% with direct truncation and 88% with SAEP. It matches pose effects in a workspace using adjustable parameters, with a separate camera residual.
- **Compare** Narcissus (2612.26114)
- **Limits** Calibration spans three platforms, transfer only Piper. Raw measurements and the full configuration builder are missing. The example lacks head-camera and dynamic covariance. We did not retrain the policy.
- **Source location** v2 §§3.1–3.2, Eqs. 3–8, Fig. 1d, Tables 2–3, §§4–6 · af4e386d1 · audit/roboras/saep-results.txt
- **Next check** Hold marginal variances fixed. Ablate correlations, mean shifts and camera residuals separately, then test held-out workspaces and hardware.

### [VLA-HIL](https://arxiv.org/html/2612.13613v2#S5.F5) · A · L3

Adds deployment hardware to repeatable simulated starts, extending the scene reproduction studied by Demo2Eval.

- **Evidence** A Jetson Orin NX ran SmolVLA for a simulated Franka in Isaac Sim. At a fixed 1984 MHz CPU and 15 matched starts per task, raising GPU frequency from 306 to 918 MHz cut mean grasp inference from 885.2 to 787.4 ms and observation-to-action time from 1146.9 to 1076.1 ms. Public data show grasp successes moving from 12 to 9 and push successes from 2 to 4.
- **Compare** Demo2Eval (2612.33436)
- **Limits** The board was physical and the arm simulated. Small samples and unspecified clock mode per condition limit causal interpretation.
- **Source location** §§IV-A–B, V-A–B, Table I, Fig. 5
- **Next check** Replay the same starts and board settings with paused and continuous physics. Record skipped commands, holds and outcomes.

### [RobotArena∞ 360](https://arxiv.org/html/2612.15479v1#A4.T10) · A · L3

A coding agent writes state checks for each reconstructed task. A person reviews them before evaluation. Progress and terminal success follow distinct rules.

- **Evidence** The new suite has 20 DROID scenes, six policies and six simulation runs per cell. Separately, on 2,551 human preference pairs from its predecessor, generated checks agreed 76.8% of the time versus 68.4% for a Gemini video and state judge.
- **Compare** Near-miss judges (2612.30279)
- **Limits** Human indifference was excluded and scorer ties counted as errors. This test does not validate policy rankings on real robots.
- **Source location** §§3–4, Tables 6, 9–10, App. D, scoring/spec.py 227–295
- **Next check** Hold the evaluation set fixed and audit human edits, false positives and terminal failures after partial credit.

### [PEAR-Go](https://arxiv.org/html/2612.29072v1#S4.SS2.p1.1) · A · L3

Demonstrations supply scored intermediate starting states so training can reach otherwise rare stages.

- **Evidence** Demonstrations define practice starts without action imitation. LIBERO success was 76.5% for PEAR-Go and 73.4% for PEAR.
- **Compare** PEAR (2611.18562)
- **Limits** Hardware differed. A matched-hardware rerun shortened second-stage truncation from 256k to 160k.
- **Source location** §§3.1, 4.2, Fig. 7, Appendix B.3 · 2b632a8 / episodes.py
- **Next check** Hold rewards and budget fixed and vary only reset states.

### [Hidden Solver Dependencies](https://arxiv.org/html/2612.32182v1#S4.T2) · A · L3

Generated programs may rely on the solver seen during development despite a stable interface. Vary the backend independently at acceptance.

- **Evidence** For 16 frozen bimanual drawer programs and 320 paired evaluations, changing the secondary objective of damped least-squares IK cut successes from 265 to 152. Table II yields 126 losses and 13 gains. Replacing just the first differing reply rescued 55/126 losses.
- **Compare** RoboShadow (2612.09980)
- **Limits** One model and two simulated tasks. A separate solver scaling change had no significant interaction. No matched handwritten programs establish that the effect is specific to generated code.
- **Source location** §§III–V, Tables II–III, Fig. 4
- **Next check** Cross development and evaluation backends. Replay the first divergent solver reply and trace its downstream effects.

### [LiveRUA](https://arxiv.org/html/2612.34811v1#A1.T10) · A · L3

Separate in-motion monitoring from planning to distinguish receiving an interruption, stopping and finishing the new goal.

- **Evidence** With Fast-RUA-27B-RL on 40 LIBERO-Live tasks and three seeds, semantic monitoring versus binary stop and forward lifted target-shift success from 45/120 to 65/120 and goal-switch success from 46/120 to 67/120.
- **Compare** StreamRUA (2612.26902)
- **Limits** All net shift gains came from 32 seen tasks. On eight unseen tasks both got 10/24 with three unique wins apiece. The 90/90 hardware result measures interruption only.
- **Source location** §§3–5, Tables 3–5, App. A Tables 10–12
- **Next check** Stratify gradual drift, new goals, physical stops and ultimate completion by task familiarity.

### [RF-DROPO](https://arxiv.org/html/2612.34831v1#A8.T7) · A · L3

Replay recorded action prefixes from a common start when hidden soft-body states cannot be reset. CMA-ES fits independent truncated Gaussians for five dynamics parameters by the likelihood of observations along the trajectory.

- **Evidence** Five separate five-second, 100-step traces each informed one soft-arm pushing policy. Five hardware runs per policy gave 13/25 successes within 20 mm, versus 1/25 without randomization and 0/25 with uniform randomization.
- **Compare** InSpatio-R2S2R (2612.21930)
- **Limits** Requires repeatable starts and external motion capture. Training includes other perturbations. Two of five policies consistently missed and the total fell to 8/25 at 15.25 mm.
- **Source location** §§4.2–4.3, 5.4, 6.2, Figs. 16–18, Appendix H Table 7
- **Next check** Link each calibration trace to its trained policy. Vary the initial state, trace and tolerance separately.

### [AsyncRUA](https://arxiv.org/html/2612.35234v1#A4.T6) · A · L3

Forecasts can start moving before correction from the next observation. Measure saved waits and irreversible contacts separately.

- **Evidence** At 20 Hz with frozen SPAR-9B-RL-LIBERO-Fast on 2,000 paired LIBERO starts, mean episode time fell from 11.47 to 7.92 seconds. Synchronous and asynchronous execution solved 1,989 and 1,986 trials with 1,977 joint successes.
- **Compare** SpecRUA (2612.14929)
- **Limits** Timing sums idle and execution time, excluding rendering and communication. There were 12 regressions and nine gains. At high speed contact may precede correction.
- **Source location** §§3–5, Tables 1–4, App. D Tables 6–7
- **Next check** Inject latency spikes and goal changes and identify the first irreversible physical action.

### [SIMON](https://arxiv.org/pdf/2612.35514v1#page=8) · A · L3

Verified motion programs support two transfers from simulation. Compile them for data generation or pass lessons and skills directly to a coding agent on hardware.

- **Evidence** During online G1 tea-can placement without a simulator, empty context scored 5/10 versus 9/10 with 176 lessons and 54 skills from simulation, including one operator credit. Separately a vision-language planner trained on about 600,000 simulated episodes completed 53/60 navigation and box trials.
- **Compare** ASPIRE (2607.00272)
- **Limits** Ten trials per condition allowed adaptation. Operators reset objects and recorded coordinates do not establish matched starts. The six-task online total of 36/60 uses task-specific scoring, including can retrieval from an open fridge.
- **Source location** §§III–VI, Fig. 7, Table IV, Apps. F–H, pp. 33–34
- **Next check** Fix the tracker and pair held-out layouts. Compare first attempts, adaptation budget and regressions with no prior, lessons only, skills only and both.

### [World-model RL](https://arxiv.org/pdf/2612.35592v1#page=30) · A · L3

An agent builds tasks from video and filters them by rollout. The real test reveals which tasks lose as the training pool grows.

- **Evidence** Five physical trials per task on 228 tasks give 474/1,140 before RL and 806/1,140 after 1,024-task RL. Recounting Table 6 from 256 to 1,024 training tasks gives 65 improved, 122 tied and 41 worse test tasks.
- **Compare** PRIME (2612.33800)
- **Limits** The study holds rollouts per task fixed, so total rollouts grow. Repeats use the same initial scene per task. The separate hierarchical agent test covers four longer tasks.
- **Source location** §§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36
- **Next check** At a fixed total rollout budget, vary the number of tasks and starts independently. Repeat apparent losses on fresh layouts.

### [LongRua-Mech](https://arxiv.org/html/2612.36158v1#S4.SS6.p1.1) · A · L3

An evaluator can end a run before the agent has a chance to declare success. That changes what a finish log measures.

- **Evidence** In the authors’ local RoboDojo Astra run, 1,482/1,700 episodes succeeded. The evaluator closed the action port on 1,471 of those successes. Only 11 of 109 explicit success claims coincided with success.
- **Compare** OpenRUA (2610.02459)
- **Limits** The 11/109 ratio conditions on being allowed to speak. It cannot estimate claim precision with the port left open. Leaderboard verification was pending in the paper.
- **Source location** §§2–4, Table 2, §4.6, Appendix A, evidence/verify.py
- **Next check** Keep a read-only verdict channel open after the stop and score independent declarations on the same layouts.

### [Talk2Switch](https://arxiv.org/html/2612.37610v1#S3.T1) · A · L3

Changing instructions without resetting creates training states that a fresh start cannot supply. The evaluator checks what must be preserved or undone.

- **Evidence** Across 1,540 LIBERO-Goal-Switch trials SHINE reached the revised target in 81.43% and satisfied the full instruction in 1,133 trials (73.57%). Direct retargeting with the original policy passed 150. On the physical text test the two methods passed 72 and 29 of 120.
- **Compare** LiveRUA (2612.34811)
- **Limits** SHINE also received switch demonstrations. State preservation accounts for 915 trials and ordered composition for 60. The effect of the collector alone is unknown.
- **Source location** §§3–4, Tables 1–5 and published Goal-Switch rows
- **Next check** Match the data budget and compare frozen collectors on unseen switch points, reporting each constraint separately.

### [DeployBench (Factory)](https://robotdeploybench.org/protocol.html#scoring) · A · L3

Order success, retained output and productivity answer different questions. The monitor probe shows that regaining lost credit does not restart the progress timer.

- **Evidence** Of 165 trials across 11 systems, five orders and three seeds, none finished an order. Nine retained some units and 142 stopped without new progress. Best mean completion was 9.26%. The authors report 0.914% of expert throughput.
- **Compare** RUABench (2612.25287)
- **Limits** Inference pauses physics. Failures pay the full deadline. Public development seeds and different adapters limit comparisons. The replay table omits complete expert receipts.
- **Source location** YAM-5 /9 · Setup, Time limits, Scoring, Scope · 165 replay rows · protocol.py 21–124 · audit/deploybench-results.txt
- **Next check** Freeze the rules and interface. Test new arrival sequences under both clocks and track gains, reversals, recoveries and interventions.

### [RoboDeploy-0](https://www.midcentury.xyz/blog/robodeploy-0#comparing-llm-agents-across-environments) · A · L3

Matching hardware to paused and running simulations exposes how aggregate fit, cell errors and deployment rankings differ.

- **Evidence** Across eight LLM agents and five tasks, switching to asynchronous physics reduced mean signed bias from +7.00 to +3.25 points and mean absolute error from 22.50 to 20.25. Four cells improved, 34 tied and two worsened.
- **Compare** Demo2Eval (2612.33436)
- **Limits** The 3,000 trials across 20 systems were planned. Cell denominators are missing. The report counts ungraded hardware results as zero. Mean agreement does not guarantee accuracy at a given station.
- **Source location** How we tested · Results · Comparing LLM Agents across environments · Comparing the two simulation clocks · audit/robodeploy-results.txt
- **Next check** Publish trial counts and missing outcomes. Validate model choices for each workstation on hardware.

### [TensorAxiom](https://research.tensorworld.com/blog/tensoraxiom?lang=en#applications-industry-level-precision) · A · L3

A shared model predicts physical fields after task-specific tuning. The released scores let us separate accuracy on a field from the utility of a learned robot simulator.

- **Evidence** Recomputing 30 rows gives the lowest relative L2 error to TensorAxiom on every task. The median reduction from scratch is 39.3% across tasks. PET-Grasp measures stress in a bottle, RoboCFD-4D measures fluid velocity.
- **Compare** Metamorphysics (2612.29337)
- **Limits** These are published task summaries. TensorWorld names a connection to TensorOrbit without specifying the interface or isolating its effect on control.
- **Source location** §§3.2–3.3, 4.2–4.3, 5.2–5.3, 6.2 · benchmarks JSON
- **Next check** Hold the controller fixed and track how field errors change predictions of grip, slip and release on hardware.

## This update

Counts include added and revised nodes. A paper and its attached resources share one grade.

### Papers · 99

- Added · A · L3 · [DeployBench (Factory)](https://robotdeploybench.org/)
- Added · A · L3 · [RoboDeploy-0](https://www.midcentury.xyz/blog/robodeploy-0)
- Added · B · L3 · [Novares packing trial](https://bleu-robotics.com/blog/novares-packing-1-hour-trial)
- Added · A · L2 · [RoboClock](https://arxiv.org/abs/2611.32233v1)
- Added · A · L2 · [LIBERO-Industry](https://arxiv.org/abs/2610.16782v2)
- Added · B · L2 · [LIBERO-Belt](https://arxiv.org/abs/2612.25945v1)
- Added · B · L2 · [PhAIL · Time to success](https://arxiv.org/abs/2605.29710v1)
- Added · B · L2 · [SWEEP-Bench](https://arxiv.org/abs/2611.30637v1)
- Added · B · L3 · [RoboBuilder](https://arxiv.org/abs/2611.41336v2)
- Added · A · L3 · [RoboRAS](https://arxiv.org/abs/2612.12589v2)
- Added · A · L3 · [RF-DROPO](https://arxiv.org/abs/2612.34831v1)
- Added · B · L2 · [Neural Fidelity Calibration](https://arxiv.org/abs/2611.28274v1)
- Added · B · L2 · [ASBI](https://arxiv.org/abs/2510.15331v1)
- Added · B · L3 · [Swim2Real](https://arxiv.org/abs/2603.20827v2)
- Added · A · L3 · [Genie Sim Benchmark](https://arxiv.org/abs/2611.15020v1)
- Added · A · L2 · [Apple Picking · Sys-ID DR](https://arxiv.org/abs/2612.03552v1)
- Added · B · L3 · [RebarSim](https://arxiv.org/abs/2609.20477v1)
- Added · A · L2 · [X2Real](https://arxiv.org/abs/2609.27449v3)
- Added · S · L3 · [RUA-RSI](https://rua-rsi.github.io/)
- Added · S · L3 · [Raiden](https://arxiv.org/abs/2612.36361v1)
- Added · A · L3 · [World-model RL](https://arxiv.org/abs/2612.35592v1)
- Added · A · L2 · [VSAP](https://arxiv.org/abs/2612.36946v1)
- Added · A · L2 · [HiPhys-RSI](https://arxiv.org/abs/2612.35965v1)
- Added · A · L2 · [AgenDexGrasp](https://arxiv.org/abs/2612.37328v1)
- Added · A · L3 · [LongRua-Mech](https://arxiv.org/abs/2612.36158v1)
- Added · A · L2 · [ForceDuplex](https://arxiv.org/abs/2612.36391v1)
- Added · A · L2 · [Visual reward audit](https://arxiv.org/abs/2612.36350v1)
- Added · A · L2 · [Demonstration repair](https://arxiv.org/abs/2612.36489v1)
- Added · B · L2 · [CoMeBench](https://arxiv.org/abs/2612.36576v1)
- Added · B · L3 · [TempoPlan](https://arxiv.org/abs/2612.36513v1)
- Added · B · L2 · [HomeBody](https://arxiv.org/abs/2612.36163v1)
- Added · B · L2 · [Ultrasound phantom](https://arxiv.org/abs/2612.37225v1)
- Added · B · L3 · [FlashRobo](https://arxiv.org/abs/2612.36461v1)
- Added · B · L3 · [Robota-PD](https://robota-ai.github.io/robota-pd/)
- Revised · A · L2 · [StreamingRUA](https://arxiv.org/abs/2612.37232v1)
- Revised · B · L2 · [RPG](https://arxiv.org/abs/2610.02204v2)
- Revised · B · L2 · [H2E](https://arxiv.org/abs/2611.16246v5)
- Revised · S · L3 · [Smoke Before Fire](https://arxiv.org/abs/2612.24820v3)
- Revised · A · L2 · [COHERE](https://arxiv.org/abs/2612.27471v2)
- Revised · B · L2 · [Etak](https://arxiv.org/abs/2612.30218v2)
- Revised · A · L2 · [LOGIC](https://arxiv.org/abs/2612.30258v2)
- Revised · S · L2 · [TSAF](https://arxiv.org/abs/2612.32909v2)
- Added · A · L2 · [INVAR](https://arxiv.org/abs/2612.23888v1)
- Added · A · L2 · [CORES](https://arxiv.org/abs/2612.31577v1)
- Added · A · L3 · [OmniAct](https://arxiv.org/abs/2611.33158v2)
- Added · B · L2 · [EmbodiX](https://arxiv.org/abs/2612.07456v2)
- Added · B · L3 · [SynREACH](https://arxiv.org/abs/2612.24500v1)
- Added · A · L2 · [RoboRender](https://arxiv.org/abs/2610.09254v1)
- Added · B · L2 · [BIFROST](https://arxiv.org/abs/2607.01410v1)
- Added · B · L2 · [Sim–real co-training](https://arxiv.org/abs/2604.13645v1)
- Added · B · L3 · [ABC-Sim](https://arxiv.org/abs/2606.27375v1)
- Added · B · L2 · [VLK](https://arxiv.org/abs/2606.30645v1)
- Added · B · L2 · [MolmoB0T](https://arxiv.org/abs/2603.16861v3)
- Added · B · L3 · [FlashCUA](https://cmu-l3.github.io/blog/2026/flashcua/)
- Added · B · L2 · [CUA-Speedrun](https://arxiv.org/abs/2609.40284v1)
- Added · A · L3 · [LiveWorldBench](https://arxiv.org/abs/2612.08593v1)
- Added · B · L3 · [MiniSkydive](https://arxiv.org/abs/2612.35593v1)
- Added · B · L2 · [Skydive-Neo](https://arxiv.org/abs/2612.36607v1)
- Added · B · L3 · [DuplexCUA-Bench](https://arxiv.org/abs/2612.32416v1)
- Added · B · L2 · [ChronotopeGym](https://arxiv.org/abs/2611.31522v1)
- Added · B · L3 · [NightWatch](https://arxiv.org/abs/2611.28947v1)
- Added · B · L2 · [Realtime-Bench](https://arxiv.org/abs/2610.22155v5)
- Added · A · L2 · [AsyncRoboSim](https://siddancha.github.io/asyncrobosim/paper.pdf)
- Added · A · L3 · [LAGEN](https://arxiv.org/abs/2612.08038v1)
- Added · A · L2 · [ARP-Agent](https://arxiv.org/abs/2611.05155v2)
- Added · B · L2 · [SocialVLA](https://arxiv.org/abs/2610.02360v1)
- Added · A · L2 · [Counterfactual recoverability](https://arxiv.org/abs/2612.32650v1)
- Added · B · L2 · [ReflexBench](https://arxiv.org/abs/2608.14379v1)
- Added · B · L2 · [FoosBench](https://arxiv.org/abs/2612.15836v1)
- Added · B · L2 · [PipeKV](https://arxiv.org/abs/2612.37657v1)
- Added · B · L2 · [Premover](https://arxiv.org/abs/2605.12160v2)
- Added · B · L3 · [EngineTailor](https://arxiv.org/abs/2611.37129v1)
- Revised · S · L3 · [RUA-Arena](https://arxiv.org/abs/2612.37516v1)
- Added · S · L3 · [TouchICL](https://arxiv.org/abs/2612.37035v1)
- Added · S · L2 · [USDCraft v2](https://arxiv.org/abs/2612.03411v1)
- Added · A · L2 · [USDCraft](https://arxiv.org/abs/2610.11322v1)
- Added · A · L2 · [STRING](https://arxiv.org/abs/2611.39251v2)
- Added · A · L2 · [MXI SimWorld](https://arxiv.org/abs/2612.04911v3)
- Added · A · L2 · [BoTBench](https://arxiv.org/abs/2612.37604v1)
- Added · A · L3 · [Talk2Switch](https://arxiv.org/abs/2612.37610v1)
- Added · A · L2 · [LoopEngine](https://arxiv.org/abs/2612.06147v1)
- Added · A · L3 · [RobotArena∞ 360](https://arxiv.org/abs/2612.15479v1)
- Added · A · L2 · [SimNet++](https://arxiv.org/abs/2612.13621v1)
- Added · B · L2 · [LLScenes](https://arxiv.org/abs/2612.34577v1)
- Added · B · L2 · [Think SteerACT Verify](https://arxiv.org/abs/2612.24688v2)
- Added · B · L2 · [PhysSelf](https://arxiv.org/abs/2612.14455v4)
- Added · B · L3 · [Belief-grounded reasoning](https://arxiv.org/abs/2612.37187v1)
- Added · B · L2 · [R2S-Eval](https://arxiv.org/abs/2609.03276v1)
- Added · B · L2 · [Soft-body Real2Sim-Eval](https://arxiv.org/abs/2511.04665v2)
- Added · S · L3 · [TensorOrbit](https://research.tensorworld.com/blog/tensororbit?lang=en)
- Added · A · L3 · [TensorAxiom](https://research.tensorworld.com/blog/tensoraxiom?lang=en)
- Added · A · L2 · [RoboAuto](https://arxiv.org/abs/2610.36533v1)
- Added · A · L2 · [Code-as-Policy retry study](https://arxiv.org/abs/2611.06863v1)
- Added · A · L2 · [TwinTrial](https://arxiv.org/abs/2612.26425v1)
- Added · B · L2 · [ProWorld](https://arxiv.org/abs/2610.15294v1)
- Added · A · L2 · [Rehearsal · Saros](https://arxiv.org/abs/2612.34257v1)
- Added · B · L2 · [SlotWorld](https://arxiv.org/abs/2612.32619v1)
- Added · B · L2 · [CLASH](https://arxiv.org/abs/2602.18707v2)
- Added · B · L2 · [PneuTac](https://arxiv.org/abs/2609.38418v1)

### Other resources · 56

- Added · Attached to DeployBench (Factory) · [DeployBench · Scoring](https://github.com/robotdeploybench/deploybench/tree/ec655214f80273fed32f7e6d9e24009c2787bba3)
- Added · Attached to DeployBench (Factory) · [DeployBench · Expert Dataset v1](https://huggingface.co/collections/murobotics/deploybench-expert-dataset-v1-6b22dada06fe4207fd9f5344)
- Added · Attached to RoboRAS · [RoboRAS · SAEP sampler](https://github.com/Roboparty/RoboRAS/tree/af4e386d1d536855fa72247562b06811b9031a9d)
- Added · Attached to RebarSim · [FrankaTwin · Sys-ID](https://github.com/tsrobcvai/frankatwin/tree/acf16009c09c99c9a2bb86050b57eb248982ba9f)
- Added · Attached to RUA-RSI · [RUA-RSI · Practice worlds](https://github.com/RUA-RSI/RUA-RSI/blob/07e5c33ca566e1078cfd23cf9a808532e1c3799f/rua_rsi/continual.py)
- Added · Attached to Raiden · [Raiden-Sim](https://github.com/TRI-ML/raiden-sim/blob/07f9be16cc6e1dc1b325002f7eb8b5718d6049f9/raiden_sim/policy/episode.py)
- Added · Attached to LongRua-Mech · [LongRua-Mech · Runtime](https://github.com/LongShine-AI-Research/LongRua-Mech/blob/c08eb533495f5f38e37a67e9681c08d052bcfe67/src/longmech/evidence/verify.py)
- Added · Attached to FlashRobo · [FlashRobo · Length reward](https://github.com/xiyuanyang45/FlashRobo/blob/a49d1bcf43bcba869a949ce69043b6bf63616cfa/1_post_training/flashrobo_rl/trainer/length_reward.py)
- Added · Attached to TempoPlan · [TempoPlan · Frozen batches](https://github.com/hbhuiyou/TempoPlan/blob/93acc6ab760ff86e171918fdfe0d9f353b5e9b7f/docs/TEST_BATCHES.md)
- Added · Attached to PRIME · [PRIME · Evaluation](https://github.com/UMass-Embodied-AGI/PRIME/blob/3fe253a9ec890403ad6899efe1576d9e7d6c6a03/configs/eval/libero.json)
- Added · Attached to AuroRUA · [AuroRUA · Evaluation](https://github.com/ruili3/auro-rua/blob/9f91346d978fab1568737229beede8115c517b1b/aurorua/eval/episode.py)
- Added · Attached to RDUA · [RDUA · Co-design](https://github.com/MobileLLM/RDUA/tree/061b3b8390da5efa3c354ec17f7ac6ac4e052c03)
- Added · Attached to Self-demonstration · [Self-Shot · Grasp interval](https://github.com/ai-nuts/self-shot-code/blob/b6e0a8f79ca3e0b8d12678d16d76c4d30435f608/src/selfshot/recording.py)
- Added · Attached to Datum · [Datum · LIBERO](https://huggingface.co/datasets/benni23/Datum-LIBERO/blob/0953836e71e361956720cdca9ffda728e8286209/README.md)
- Added · Attached to PEAR · [OAR · PEAR LIBERO](https://huggingface.co/datasets/open-agentic-robotics/OpenAgenticRobotics/tree/8559eee98ad5e8ae9ed1176d8c3af5e5a017bdd0/sources/pear-libero)
- Added · Attached to Fast-RUA · [OAR · FastRUA](https://huggingface.co/datasets/open-agentic-robotics/OpenAgenticRobotics/tree/8559eee98ad5e8ae9ed1176d8c3af5e5a017bdd0/sources/ora)
- Revised · Impact checked · [Duplex C2](https://huggingface.co/datasets/robot-duplex-agent/robot-duplex-agent-c2-data/blob/336e8baf33fa90594e83c8677e4bfc72b10d05b1/20261222T1351Z-dataset/dataset/rda/libero-events/episodes.json)
- Added · Attached to Duplex C2 · [Duplex C2 · Attempts](https://huggingface.co/datasets/robot-duplex-agent/robot-duplex-agent-c2-episodes/tree/a736e40cda3b600fb07556d51576bec67c1cf1bf)
- Revised · Impact checked · [World-RUA-4B](https://huggingface.co/TuWaveGod/World-RUA-4B/tree/bb22ceaef3c10172b9ca3c75ae0edb3dd0655f10/models/formal-v1/World-RUA-4B/checkpoint-1816)
- Revised · Impact checked · [RoboAide](https://github.com/changxuanfan/RoboAide/tree/68ad307133a84bb83980bc9fb0348bcd8ef88a2a)
- Revised · Impact checked · [SkyRUA](https://github.com/HexaFuture/SkyRUA/tree/4d86621b3f9a926e8e60eb4e565ba274573aae50)
- Added · Attached to CORES · [CORES · Parameter distributions](https://github.com/BoAi01/embodiment-scaling/blob/b46cb8546f7034bcd651fa00f577280f320f4788/media/v7/dist.json)
- Added · Attached to OmniAct · [OmniAct · Arm generator](https://github.com/worldio/omniact-molmospaces/blob/8503ffe82c2825e423f6692ef63338eb2340e626/scripts/embodiments/generate_embodiment_dataset.py#L427-L505)
- Added · Attached to OmniAct · [OmniAct · Action encoding](https://github.com/worldio/omniact/blob/52f73b0c8538d6f9fcfd80de761ddd1759232a8a/src/omniact/dataset.py#L364-L375)
- Added · Attached to OmniAct · [OmniAct · Release index](https://huggingface.co/datasets/xiangfan00/omniact-bench/blob/28f00929c798624c7eca3ddd755af636cfc7c2a9/library/ids.txt)
- Added · Attached to EmbodiX · [EmbodiVerse-110K](https://huggingface.co/datasets/embodix-project/EmbodiVerse-110k/blob/5508ad925f0a79a8e2125bf163ab2f02c5137520/README.md)
- Added · Attached to SynREACH · [SynREACH · Contact data](https://huggingface.co/datasets/ntnu-arl/synreach/tree/d5311f5078b6e509e560eb6ba9d2415b4ac441ea)
- Added · Attached to ABC-Sim · [ABC-Sim · Replay renderer](https://github.com/amazon-far/abc/blob/365761dea4834f081b1a5362751855738c606133/abc_sim/rendering/replay/renderer.py#L134-L147)
- Added · Attached to ABC-Sim · [ABC-Sim · sim_224 manifest](https://abc-data.timehorizons.org/dataset/sim_224/manifest.json)
- Added · Attached to FlashCUA · [FlashCUA · Live](https://github.com/Pranjal2041/FlashCUA/blob/98aa3f468634443458114c77ca95f7e33ae1edc1/live/session.py#L521-L554)
- Added · Attached to CUA-Speedrun · [CUA-Speedrun · OSWorld-50](https://cuaspeedrun.com/)
- Added · Attached to LiveWorldBench · [LiveWorldBench · Results](https://agentfrontierlab.org/LiveWorldBench/assets/data.js)
- Added · Attached to MiniSkydive · [MiniSkydive · Conveyor](https://github.com/MiG-NJU/MiniSkydive/blob/1d828838ad9a9900a343149898f28bd771608701/skydive-arena/robot/simulation.js#L302-L366)
- Added · Attached to DuplexCUA-Bench · [DuplexCUA · Stop rule](https://github.com/cybopal/full-duplex-cua-bench/blob/ed0290b673383629ce8f3861b922881f68a6c6a0/duplexcua/scoring/rules/stop.py#L120-L167)
- Added · Attached to NightWatch · [NightWatch · Dispatch check](https://github.com/SuJQ0722/NightWatch/blob/60e47da9f00d6e4186fd9d6fb8348cd449d3c2dc/src/nightwatch/loop.py#L820-L857)
- Added · Attached to Realtime-Bench · [Realtime-Bench · 1.5](https://github.com/RealtimeAgents/Realtime-Bench/blob/9426e26780687e436397e548488518951aef822e/realtime_tasks/sets/public.yaml#L1-L33)
- Added · Attached to LAGEN · [LAGEN · GPU calibration](https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/blob/50d8f0aef64749a849760fc580ce3efb3c5c5e76/experiments/sim2real-calibration/report/run_returns.csv)
- Added · Attached to LAGEN · [LAGEN · Burst model](https://github.com/mll-lab-nu/latency-aware-agents/blob/2420829e3dc07036d58054565ece08aee35aaff4/latency_bench/latency/burst_profile.py#L319-L380)
- Added · Attached to EngineTailor · [EngineTailor · Orin timing](https://github.com/qhy991/EngineTailor/blob/a8bfdb7c42573eee6fd30c8d25c6e1ff12eab831/docs/cases/PI05-ORIN.md#L13-L35)
- Added · Attached to TouchICL · [TouchICL · Paired outcomes](https://github.com/Jeffry-wen/TouchICL-Project-Page/blob/2bcb7e2b7f6e37ecf1bdd6e3d892d09e208de4ba/media/paper/results.csv)
- Added · Attached to USDCraft v2 · [USDCraft · Physical checks](https://github.com/NVlabs/USDCraft/blob/8522224eb333df7752bd7b8fe291720e3e54e467/usdcraft/simulation/eval/rules.py#L28-L54)
- Added · Attached to USDCraft v2 · [USDCraft · Daily-10K](https://huggingface.co/datasets/nvidia/USDCraft-Daily-10K/blob/f798edbf3bbb97f9befe4c0d9fa5fccc799809bf/manifest.csv)
- Added · Attached to Talk2Switch · [Talk2Switch · Revision scores](https://github.com/geyi-fan/Talk2Switch/blob/6fa8dd37f66a44623c57cfe31e9d707f0fb66b0f/results/results-main.js#L16-L42)
- Added · Attached to RobotArena∞ 360 · [RobotArena 360 · State scorer](https://github.com/pcseanlo/RobotArena360/blob/2b1a6e586a524fd1ce83480b08f5ac28de4b5777/robotarena360/scoring/spec.py#L227-L295)
- Added · Attached to Belief-grounded reasoning · [Belief update · Pushing results](https://github.com/Soil-L/Physical-intelligence-through-interaction-and-unified-belief-grounded-reasoning/blob/470f2faec1c2c0da834aa48994c4fee55ad3aecd/data/Figure%203/Figure%203g/group_summary.csv)
- Added · Attached to Fast-RUA · [RUA-Scope · RoboDojo](https://huggingface.co/datasets/EricsXt/RUA-Scope-RoboDojo/blob/30401d6a88f28a31e4dae7279ec78554efd7653c/README.md#motion-recovery)
- Revised · Attached to Online distillation · [Loop-RUA](https://huggingface.co/datasets/Zephyr271828/loop-rua-robodojo-rollouts/blob/4d1e77535e62cc377cccd1b7239306238eba64bb/rollout-n0of2-gen-20261218-161531/validation/summary.json)
- Revised · Attached to RoboAgentLab · [RoboAgentLab · Platform](https://github.com/RoboAgentLab/RoboAgentLab/blob/f12f20246b253b3387a23e4c75d9433acb9632be/packages/embodied/src/infra/gate.ts#L588-L610)
- Revised · Attached to PyRUA-Lean · [PyRUA-Lean · GitHub](https://github.com/DAGroup-PKU/PyRUA-Lean/blob/924b4157f7e78f4c54ef61d6fa8e018e58d0052d/src/pyrualean/arms.py#L266-L287)
- Added · Attached to RUA-Arena · [RUA-Arena · Custom harness](https://github.com/xwzhang221/RUA-Arena/blob/584890f13ae267666bf3018e0b3cd89fa7b4870e/rua_arena/harness/harness_api.py#L45-L79)
- Added · Attached to Robota-PD · [Robota-PD · PEAR replication](https://github.com/robota-ai/robota-pd/blob/e7aba556728a79a6d2b3c063b8c1cb9a0b149552/index.html#L309-L324)
- Added · Attached to PRIORA · [PRIORA · Final action](https://github.com/EchO-NN/PRIORA/blob/569ecdae667296238d2df0dbd94f9b3af722b078/priora/robocoliseum/finish.py#L1-L25)
- Added · Attached to TensorOrbit · [TensorOrbit · program revisions](https://tensorworld-blog.cdn.bcebos.com/blog/_files/content/orbit/v1.0/3417cf210e1897f9cbb8f95e88b29367123e9326/assets/development-v27/zipper/console.json?v=183ddaf5f808)
- Added · Attached to TensorOrbit · [TensorOrbit · action trajectories](https://research.tensorworld.com/blog/tensororbit?lang=en#fine-grained-action-control)
- Added · Attached to TensorAxiom · [TensorAxiom · field errors](https://research.tensorworld.com/blog/tensoraxiom?lang=en#errorTitle)
- Added · Attached to SlotWorld · [SlotWorld · air hockey referee](https://github.com/slotworld/slotworld/blob/0311a0876fe51c34de1fd17048e0b75d2fc2c6d4/slotworld/airhockey/env.py#L211-L268)
