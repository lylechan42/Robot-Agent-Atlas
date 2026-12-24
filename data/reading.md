# Robot Agent Atlas · Reading list · 2026-12-24

[Research notes](../updates/README.md) · [Decisions](decisions.tsv) · [Review guide](../AGENTS.md)

662 papers and reports · 260 related resources · 0 unrated papers

S 34 · A 151 · B 249 · C 228

56 updates · 0 awaiting review (0 papers)

- S exceeds the suggested reading budget by 14. Check for overlapping work.
- A exceeds the suggested reading budget by 91. Check for overlapping work.
- B exceeds the suggested reading budget by 99. Check for overlapping work.

## Reassessments

3 changed, 85 unchanged, 0 unresolved.

- **KARD** · C → A · Promote C to A. Version two adds a 24-case comparison of reviewed skills and raw notes, plus an audit of premature stops. (2026-12-24 · Triggered by 2612.01893 2612.34071 2612.39739 · [§§2, 5, 6.2–6.3, Table 8, App. A Fig. 10](https://arxiv.org/html/2612.01893v2#S6.T8))
- **R²SI** · C → B · Promote C to B. Checking all three paired removals in version two makes this a useful counterexample to relying on an unchanged mean. (2026-12-24 · Triggered by 2612.11024 · [§§4.1–4.5, Table 3 and transfer results](https://arxiv.org/html/2612.11024v2#S4.T3))
- **Anatomy of Embodied Agent Harnesses** · B → A · Promote B to A. The earlier review focused on action levels. Section 7.2 separates verifier accuracy on labeled histories from the effect of swapping it into a fixed decision loop. We checked 26 matrix rows. The proposed intervention remains untested here. (2026-12-24 · Triggered by 2612.33998 harness-audit-matrix · [§3, Table 1, §§6.1–6.3, Table 3, §7.2 (pp. 32–39, 42). Companion evaluation.md, lines 78–289](https://arxiv.org/pdf/2612.33998v1#page=42))
- **ENPIRE** · S → S · Automatic hardware practice depends on reliable resets. Litchi adds a separate human review of new physics. (2026-12-24 · Triggered by 2612.38163 · [§§2.1–2.2, 3.1–3.3, 4, Fig. 7](https://arxiv.org/html/2606.19980v2#S3.SS1.SSS0.Px1.p1.1))
- **SHAPER** · C → C · Its text-then-code sequence is useful context. Four custom groups leave component effects unresolved. (2026-12-24 · Triggered by 2612.11024 · [§§3.2–3.3, 4.1–4.2, Tables 1–2, §4.4](https://arxiv.org/html/2608.11350v2#S4.SS2.SSS0.Px1.p1.1))
- **123 Rounds** · S → S · Neither solver reuse nor supervised bench iteration resolves the gap between passing a stage and finishing a task. (2026-12-24 · Triggered by 2610.13376 2612.38163 · [§§2–3, 6–7, Figs. 1, 5, Table 5](https://arxiv.org/pdf/2609.31760v1#page=18))
- **RLE-Bench** · S → S · Variance in repeated baselines makes a separate hidden exam after timed development especially valuable. (2026-12-24 · Triggered by 2612.07080 · [§§3.3, 4.3, 5, Fig. 5](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1))
- **Harness evolution study** · A → A · BennuFork measures rerun variance. This study isolates losses from accepting edits without a gate. (2026-12-24 · Triggered by 2612.07080 · [§§3.2, 4.3, Fig. 3](https://arxiv.org/html/2609.39304v4#S4.SS3.SSS0.Px1.p1.1))
- **SocialVLA** · B → B · The speech-stop benchmark leaves this small physical interruption study and its participant limit intact. (2026-12-24 · Triggered by 2612.32416 · [§§III-G–H, IV, V-B, Table II and VII](https://arxiv.org/html/2610.02360v1#S5.T2))
- **RoboQuest** · B → B · Hidden counts and concealed lock dependencies require different probes. The occlusion control remains useful. (2026-12-24 · Triggered by 2612.26252 · [§§3.1, 5, Table 5](https://arxiv.org/html/2610.10388v2#S5.SS2.SSS0.Px4.p1.1))
- **SuperNav** · C → C · Oracle perception locates a bottleneck but leaves on-demand skill loading untested. (2026-12-24 · Triggered by 2612.27944 · [§§3.3, 4.4–4.5, 5, Tables 5–6](https://arxiv.org/html/2610.12126v2#S4.SS4.SSS3.p1.1))
- **ProWorld** · B → B · Repeated trajectory judgments complement its policy-level correlations and predicted proprioception. (2026-12-24 · Triggered by 2612.39173 · [§§3.4, 4.1–4.2, Fig. 6, App. A.5](https://arxiv.org/html/2610.15294v1#S4.F6))
- **HexaShell v4** · A → A · Local results are auditable. Different models and aggregation prevent a claim about removing skills. (2026-12-24 · Triggered by hexa-local · [§3, §4.8, Tables 6–8](https://arxiv.org/html/2610.23479v4#S4.SS8.p5.1))
- **Compile Once, Run Cheap** · B → B · Hidden-layout compilation cost remains informative without a matched estimate of variability over repeated deployments. (2026-12-24 · Triggered by 2612.07080 · [§§3.2–3.3, 7.4, Tables 6–7, §9](https://arxiv.org/html/2610.25114v1#S7.SS4.p3.1))
- **RoboAuto** · A → A · Diagnostic code spends trials. Restoring state changes the number of opportunities in a separate way. (2026-12-24 · Triggered by 2612.34417 · [§3.3, §4.2, Apps A.2, A.4, Tables 2, 9, 12, Fig. 14](https://arxiv.org/html/2610.36533v1#A2.T9))
- **RSIJudge** · S → S · Separate test access is helpful. Holding executor and rounds fixed still isolates the developer better. Rescoring reveals sensitivity to the rubric. Swapping a verifier during execution can also change subsequent decisions. The two tests answer different questions. (2026-12-24 · Triggered by 2612.33998 2612.39353 harness-validation · [§§3.1–3.4, 4.2, 5, Table 1, Fig. 5](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1))
- **AMP1** · B → B · KARD varies note review. Reward-driven updates to code and notes remain a distinct comparison. (2026-12-24 · Triggered by 2612.01893 · [§§2C, 4E, Fig. 4F–N](https://arxiv.org/html/2611.09892v4#S2.SS3.SSS0.Px1.p2.1))
- **Embodied First Exam** · S → S · The 391 paired tasks directly test observation and retry permissions. Reset and snapshot access remain bundled, so the separate effects are unresolved. (2026-12-24 · Triggered by 2612.33998 · [§§2.1, 3.2, Fig. 11(a), Appendix G, Table 5](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1))
- **JustRUA** · B → B · Its configuration comparisons remain useful, but selection and reporting on the same evaluation set leave the gain on independent tasks unknown. (2026-12-24 · Triggered by 2612.33998 · [§§2.4, 3.4, 8](https://arxiv.org/html/2611.16009v1#S3.SS4.p2.1))
- **ACE-CaP-0** · A → A · CoSiT varies the record. The charger test varies when to call simulation, with just one development run per condition. (2026-12-24 · Triggered by 2612.34071 cosit-trials · [§§2.2, 3.3, Fig. 4](https://arxiv.org/pdf/2611.16872v1#page=5))
- **Grid · Agentic Robotics** · A → A · Grid distinguishes acceptance, termination, physical effect and intent. These distinctions specify what a verifier should judge before the proposed comparison can begin. (2026-12-24 · Triggered by 2612.33998 · [§2 Fig. 5, §§3.3, 4.3](https://arxiv.org/html/2611.18359v3#S4.SS3.SSS0.Px5.p1.1))
- **NavRSI** · B → B · Keeping simulation diagnostics with the designer and away from the navigator remains a useful control. (2026-12-24 · Triggered by 2612.11024 · [§§3.2–3.4, 4.3, Tables 7–9](https://arxiv.org/html/2611.27499v1#S4.SS3.SSS0.Px1.p1.1))
- **Embodied-Harness** · C → C · The spatial and long-horizon gap remains descriptive without a separate memory removal test. (2026-12-24 · Triggered by 2612.11024 · [§§3.3, 4.1–4.2, Tables 2–3](https://arxiv.org/html/2611.27689v2#S4.SS2.p3.1))
- **RUIBench** · A → A · Model dependence in Robo-Pi makes the broader interface comparison valuable. (2026-12-24 · Triggered by 2612.38661 · [§§4.1–4.2, 5.1–5.2, Table 3](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1))
- **X-Harness** · S → S · New tools and offline programs leave the broader comparison of intervention timing distinct. (2026-12-24 · Triggered by 2612.38661 hexa-local leap-os robo-pi-replay · [§3.2, §5.3, Fig. 8](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1))
- **PCW** · A → A · Restoration raises scores. Fault injection still tests whether the program detects a broken earlier goal. (2026-12-24 · Triggered by 2612.34417 · [§§3.4, 4.3, Figs. 3–5, Table S4](https://arxiv.org/pdf/2611.36808v1#page=8))
- **RoboAgentLab** · A → A · Export and replay logic are clearer. An evidence chain from an edit to independent gains on new tasks is still missing. (2026-12-24 · Triggered by 2612.01893 2612.39353 multivac-robot ral-demo ral-export · [§6 p.34, Fig.13 p.35, App. B.1–B.3 pp.76–77 · 908d969e8 vs 04b86412e · HF 4583ac36 / 878e701a · roboagentlab-zh.md](https://arxiv.org/pdf/2611.39431v1#page=77))
- **Harness²** · S → S · Cross-hand grasp tests leave the stagewise teacher, student and localization swaps distinct. (2026-12-24 · Triggered by 2612.37328 · [§§3.3–3.4, p.9 Table 4](https://arxiv.org/pdf/2611.41846v2#page=9))
- **HarnessNav-0** · C → C · Multi-goal skill decomposition remains background to the oracle perception test. (2026-12-24 · Triggered by 2612.27944 · [§§III-C, IV-A–B, IV-D, Table II](https://arxiv.org/html/2612.01281v1#S4.T2.1.5))
- **USDCraft v2** · S → S · Extensions to physics and perception leave a separate need to rescore old assets with the final judge. (2026-12-24 · Triggered by 2611.32185 2612.38163 · [§§3.2, 4.1–4.7, Tables 3, 5 and 18–19, App. D](https://arxiv.org/html/2612.03411v1#S4.T5.fig1))
- **MXI SimWorld** · A → A · WorldRUA checks partial geometry. The earlier study isolates branching from one state and counts estimation aborts on fresh layouts. (2026-12-24 · Triggered by 2612.34417 2612.38306 · [§§3.1–4.5, Tables 3–4, 6 and 8–9, Apps. A and C](https://arxiv.org/html/2612.04911v3#S4.SS3))
- **HandoffSelect** · C → C · Predicting a handoff state differs from switching skills. Evidence of gains across scenes remains limited. (2026-12-24 · Triggered by 2612.38929 · [§§4–5, 7–8, Fig. 2, Table 1](https://arxiv.org/html/2612.05107v1#S7.F2))
- **World as Interface** · B → B · Virtual view selection adds a decision cost absent from an oracle perception comparison. (2026-12-24 · Triggered by 2612.27944 · [§§3.1–3.3, 4.3, Fig. 4, Table 6](https://arxiv.org/html/2612.05553v1#S4.SS3.p1.1))
- **Fast-RUA** · A → A · JevBot narrows the timing boundary. Reusing the same tools on hardware and in simulation remains distinct. (2026-12-24 · Triggered by 2612.38446 · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **LoopEngine** · A → A · Large repeated practice has different scale and supervision from offline diagnosis or command switching. (2026-12-24 · Triggered by 2612.37610 2612.38679 · [§§3–4, Table 2, Fig. 6, App. D Tables 9–11](https://arxiv.org/html/2612.06147v1#S4.T2))
- **Agentic Data Curation** · S → S · Filtering exported sessions does not replace generating data at the first student failure. (2026-12-24 · Triggered by 2612.39353 ral-export · [§§3.2–3.4, 4.2, Tables 2–4, Fig. 4](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1))
- **BennuFork** · A → A · Version two expands references. Interleaved tests still expose large fluctuations in the same insertion program. (2026-12-24 · Triggered by 2612.07080 leap-os leap-route · [§§3.2–3.3, 7.2, Figs. 11–12, §8](https://arxiv.org/html/2612.07080v2#S7.F11))
- **Code as DAgger** · A → A · Frozen correction code gives a control for proposal quality when comparing imitation with guided RL. (2026-12-24 · Triggered by 2612.38679 · [§§3.2–3.4, 4.3, 4.6, Tables 2–3](https://arxiv.org/html/2612.10332v1#S4.T3))
- **RoboDeliberator** · B → B · Static image tests cannot explain repeated actions during execution. The paired failure analysis still adds information. (2026-12-24 · Triggered by 2612.25045 · [§4.3, Fig. 5, Appendix E.4, Table S10](https://arxiv.org/html/2612.10561v1#S4.SS3.p2.1))
- **Kinex** · C → C · Standalone deployment measures execution cost. Three layouts leave cross-task library gains unclear. (2026-12-24 · Triggered by 2612.11024 · [§§3.3, 5.4, Fig. 14, Table 2](https://arxiv.org/html/2612.12448v1#S5.SS4.SSS0.Px2.p1.1))
- **RoboRAS** · A → A · F4R selects variables from failure. RoboRAS derives distributions from calibration, a complementary control. (2026-12-24 · Triggered by 2609.35575 · [v2 §§3.1–3.2, Eqs. 3–8, Fig. 1d, Tables 2–3, §§4–6 · af4e386d1 · audit/roboras/saep-results.txt](https://arxiv.org/html/2612.12589v2#S3.SS2))
- **Robota-RSI** · S → S · R²SI shows cancellation across categories. Robota-RSI counts individual gains and losses. (2026-12-24 · Triggered by 2612.11024 · [§§2, 4.2, Table 2](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1))
- **RoboEscape test** · C → C · Replacing a planner or executor changes future states. One plan per scenario provides little evidence about the repeatability of each component’s contribution. (2026-12-24 · Triggered by 2612.33998 · [§§3.3, 5.2, Tables 3–4, Fig. 6](https://arxiv.org/html/2612.14646v1#S5.SS2.p2.1))
- **SAFARI** · C → C · The new project link leaves both functional-region search ablations unchanged. (2026-12-24 · Triggered by 2612.18237 2612.25045 · [§§3.2–3.4, 4.1, 4.3, Table 2](https://arxiv.org/html/2612.18237v2#S3.T3.fig1.1.5))
- **TERN** · C → C · Pixel targets reduce calls but reliance on a geometric executor limits attribution. (2026-12-24 · Triggered by 2612.27944 · [§§3.2–3.3, 4.4–4.5, 4.8, Table 3](https://arxiv.org/html/2612.18284v2#S4.SS4.p5.1))
- **Visual Thought** · C → C · The reward table still leaves three tasks unsolved in version two, a useful boundary for visual rewards. (2026-12-24 · Triggered by 2612.19032 · [§§IV-A, V-I, Table VII](https://arxiv.org/html/2612.19032v2#S5.T7.4.1))
- **Bri4Dge** · B → B · Editing 3D tracks changes plans directly. Video similarity supplies a different kind of feedback. (2026-12-24 · Triggered by 2612.19032 · [§§3.5, 4.1–4.2, Table 1](https://arxiv.org/html/2612.19475v1#S4.SS2.SSS0.Px1.p1.1))
- **Nav-RUA** · C → C · Within-episode revisits and asynchronous control leave cross-episode map reuse a separate comparison. (2026-12-24 · Triggered by 2612.27944 2612.38771 2612.39195 2612.39390 · [§§4.1–4.2, 5.5, Table 7](https://arxiv.org/html/2612.20497v1#S5.T7))
- **Planner context** · S → S · SKIM selects records. The earlier result tests whose plans should supply training context. (2026-12-24 · Triggered by 2612.39037 · [§§4–5, Tables 3, 4a, 36](https://arxiv.org/pdf/2612.23105v1#page=12))
- **Smoke Before Fire** · S → S · Alarm prediction and forecast choice lack the matched comparison of takeover versus continuing after the same alarm. (2026-12-24 · Triggered by 2612.38068 2612.38688 · [v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17](https://arxiv.org/html/2612.24820v3#S4.T3))
- **RehearseBot** · A → A · Process constraints, instruction following and geometric feasibility remain distinct outcomes. (2026-12-24 · Triggered by 2612.38303 2612.38306 2612.38776 worldrua-runtime · [§§3.3–3.4, 4.1, 4.5, Tables 2–3](https://arxiv.org/html/2612.24939v1#S4.SS5.p2.1))
- **NavMoments** · C → C · Acknowledgments changed. Static ranking agreement still cannot measure recovery during navigation. (2026-12-24 · Triggered by 2612.18237 2612.25045 · [§§3.1–3.3, 4.5, 5, App. S7.4](https://arxiv.org/html/2612.25045v2#S4.SS5.p1.1))
- **RoboRSIBench** · A → A · The scene inventory is inspectable. Practice budgets and prerequisite transfer still need their own paired controls. (2026-12-24 · Triggered by rua-arena · [§4.2, §§5.2, 5.5, Table 10](https://arxiv.org/html/2612.25122v1#S5.SS5.p3.1))
- **RUABench** · S → S · JevBot separates timers. The paused versus live comparison still directly tests consequences of latency. The survey calls for clock disclosure. RUABench measures the performance change when the clock changes within the same harness. (2026-12-24 · Triggered by 2612.33998 2612.38446 · [v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13](https://arxiv.org/html/2612.25287v2#S5.T2))
- **Narcissus** · A → A · Sampling around a failure complements calibration of contact, resets and complete execution. (2026-12-24 · Triggered by 2609.35575 · [§§2.1, 2.5, 4.5–4.6, Tables 4–5](https://arxiv.org/html/2612.26114v1#S4.T4.2.3))
- **RoboRookie** · C → C · The revised discussion still changes hidden counts and positions together, leaving attribution limited. (2026-12-24 · Triggered by 2612.26252 · [§§3.1, 4.2–4.4, 5.3, Table 4](https://arxiv.org/html/2612.26252v2#S5.SS3.SSS0.Px2.p1.1))
- **TwinTrial** · A → A · Four fixed replays add repeatability evidence. Closed-loop agreement still needs a repeated hardware reference. (2026-12-24 · Triggered by 2612.39173 dreamtamer-return · [§§3.3, 4.1–4.4, Table 3, Apps S4–S6](https://arxiv.org/html/2612.26425v1#S4.T3))
- **StreamRUA** · A → A · The switching data do not isolate monitoring while blocked. The execution-time control remains useful. (2026-12-24 · Triggered by 2612.37610 · [v2 §§3–5, Tables 3–6, App. A Table 9](https://arxiv.org/html/2612.26902v2#S4.T5))
- **ATHENA** · C → C · Oracle substitutions are unchanged and still locate bottlenecks in this environment only. (2026-12-24 · Triggered by 2612.27944 · [§§3.2–3.3, 4.1, 4.3, Table 5](https://arxiv.org/html/2612.27944v2#S4.T5.8.3))
- **HERON-WorldRUA** · B → B · A separate system from WorldRUA, with geometry reset each episode as a useful control. (2026-12-24 · Triggered by 2612.38306 · [§§4.1, 5.3, Table 3](https://arxiv.org/html/2612.29099v1#S5.SS1.p1.1))
- **Metamorphysics** · A → A · Offline articulation estimates do not test active viewpoint selection followed by registration. (2026-12-24 · Triggered by 2611.32185 · [§§VII-A, VIII, hypotheses H1–H2](https://arxiv.org/html/2612.29337v1#S7.SS1.p6.1))
- **AuroRUA** · A → A · Snapshot-based training data and online search benefit different parts of the pipeline. (2026-12-24 · Triggered by 2612.34417 · [§§III-C, IV-A, IV-D–E, Tables III–IV, VII–VIII, Fig. 3](https://arxiv.org/html/2612.31345v1#S3.T3))
- **CORES** · A → A · Hand transfer and the distribution of arm designs measure different kinds of hardware coverage. (2026-12-24 · Triggered by 2612.37328 · [§§III-A–C and IV-A–C, Figs. 4, 6, 8, author figure data](https://arxiv.org/html/2612.31577v1#S4.SS2))
- **DuplexCUA-Bench** · B → B · The 26 versus four stop result survives revision. Speech timing remains an indirect control for physical interruption. (2026-12-24 · Triggered by 2612.32416 2612.37610 · [§§4–5, Table 3 and Table 15, repository stop rule lines 120–167](https://arxiv.org/html/2612.32416v2#S4.SS2))
- **SlotWorld** · B → B · Revised world-model correlations leave the penalty for a disappearing puck a separate reference. (2026-12-24 · Triggered by 2612.35592 · [§§4.2–4.3, Table 2, Apps G, K](https://arxiv.org/html/2612.32619v1#S4.T2))
- **TSAF** · S → S · The fixed 300 ms deadline does not address teacher delays hidden by paused physics. (2026-12-24 · Triggered by 2612.38688 · [§§III-B–E, IV-B–C, V-A–B, Table I](https://arxiv.org/html/2612.32909v2#S5.T1))
- **EndoNav-RSI** · B → B · EndoForge studies development revisions. This work still measures handovers at individual decisions. (2026-12-24 · Triggered by 2610.13376 · [§§III-D, IV, Tables I–III](https://arxiv.org/html/2612.33033v1#S4.T1))
- **PRIME** · S → S · Scaling learned rollouts and scaling executable environments require different budget controls. (2026-12-24 · Triggered by 2612.35592 · [§§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1))
- **CoSiT** · A → A · Raise verification to L3 and retain A. The 24 rows still show about 38% savings on comparable timers, with one run per cell. (2026-12-24 · Triggered by 2609.35575 2612.01893 2612.34071 2612.38306 2612.38641 2612.39037 2612.39173 cosit-trials · [§§4.3, 5.3, Table 2, Apps A and F. Public real_robot.csv and results README](https://arxiv.org/html/2612.34071v1#S5.T2))
- **Rehearsal · Saros** · A → A · The corrected pooled correlation leaves the reversal under a fixed learning algorithm intact. (2026-12-24 · Triggered by 2612.35592 · [§§4.1, 5, 6.2.4, 6.4–5, Tables 1, 3, 5](https://arxiv.org/html/2612.34257v1#S6.T3))
- **TreeHarness** · A → A · The use notice changed. Restoration and privileged judgment still give distinct controls for offline debugging. (2026-12-24 · Triggered by 2612.34417 leap-os leap-results · [§§3–4, Tables 1–3, App. A](https://arxiv.org/html/2612.34417v2#S4.T1))
- **LiveRUA** · A → A · Speech interruptions and robot switches both require checking when the action changes after a request. (2026-12-24 · Triggered by 2612.32416 2612.37610 · [§§3–5, Tables 3–5, App. A Tables 10–12](https://arxiv.org/html/2612.34811v1#A1.T10))
- **Cross-Embodiment Agent** · B → B · Receipts distinguish delivery from physical effect. Unknown outcomes leave too many cases unlabeled to score verifier accuracy directly. (2026-12-24 · Triggered by 2612.33998 · [§§3–5, Tables 2–4, §5.5](https://arxiv.org/html/2612.35138v1#S5.SS3.p2.1))
- **RoboNemesis** · S → S · Resolving asset paths does not test whether injected defects are detected. The mutation study remains important. (2026-12-24 · Triggered by rua-arena · [§§III–VI, Table I, Figs. 3–4](https://arxiv.org/html/2612.35259v1#S5.T1))
- **World-model RL** · A → A · Figure 6b revises pooled skill-policy correlation from 0.76 to 0.69. The physical task table still supports the scaling comparison. (2026-12-24 · Triggered by 2612.35592 · [§§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36 and Fig. 6b](https://arxiv.org/pdf/2612.35592v2#page=30))
- **MiniSkydive** · B → B · Voice interruption leaves continuous game feedback untested. It remains a cross-domain timing reference. (2026-12-24 · Triggered by 2612.32416 · [§§3–5, Tables 4, 6 and 9, arena robot simulation.js lines 302–366](https://arxiv.org/html/2612.35593v1#A2.T9))
- **HiPhys-RSI** · A → A · Litchi extends the solver. Skill development in fixed training instances remains a separate control. (2026-12-24 · Triggered by 2612.38163 · [§§4.1–4.6, 6.1–6.6, Figs. 2–6](https://arxiv.org/html/2612.35965v1#S6.SS3.p1.1))
- **Raiden** · S → S · Revised model correlations strengthen the case for checking the direction of gains at matched physical starts. (2026-12-24 · Triggered by 2612.35592 · [§§4–8, Figs. 3–4, raiden_sim/policy/episode.py](https://arxiv.org/html/2612.36361v1#S7.SS2.p3.1))
- **ForceDuplex** · A → A · Web stop actions do not replace varying contact force while holding language fixed. (2026-12-24 · Triggered by 2612.32416 · [Table I, §§VII–IX](https://arxiv.org/html/2612.36391v1#S8.SS1.p2.1))
- **FlashRobo** · B → B · Waypoint drafting adds a speed technique. Matched inference budgets still test the quality trade-off. (2026-12-24 · Triggered by 2612.39169 · [Table 2, Fig. 6, §§3–5, trainer/length_reward.py](https://arxiv.org/html/2612.36461v1#S3.T2))
- **Demonstration repair** · A → A · Repairing existing demonstrations is a separate data choice from masking deliberately induced faults. (2026-12-24 · Triggered by 2612.38887 · [§§5.4–5.6, Tables 3–4, Figs. 5–6](https://arxiv.org/html/2612.36489v1#S5.SS6.SSS0.Px1.p2.1))
- **TouchICL** · S → S · The library and tactile studies leave separate value in counting rescues and losses by version on matched starts. (2026-12-24 · Triggered by 2612.01893 2612.11024 2612.37610 2612.38303 2612.38342 2612.38929 2612.39739 dexgauge-data dexgauge-judge rua-arena · [§§3–4, Fig. 5, Tables 1, 5–6, App. B.4 and release CSV](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1))
- **AgenDexGrasp** · A → A · The retitled paper clarifies cross-embodiment scope. Zero-shot and adapted results must remain separate. (2026-12-24 · Triggered by 2612.37328 · [§§III-B, IV-C–E, Tables III–IV](https://arxiv.org/html/2612.37328v2#S4.SS3.SSS0.Px1.p2.1))
- **Talk2Switch** · A → A · Full compliance still differs from reaching the new goal. Reversal tests add a check on instruction use. (2026-12-24 · Triggered by 2612.32416 2612.37610 2612.38776 · [§§3–4, Tables 1–5 and published Goal-Switch rows](https://arxiv.org/html/2612.37610v2#S3.T1))
- **PipeKV** · B → B · Median draft generation and cache tail latency have different boundaries and lack a common physical clock. (2026-12-24 · Triggered by 2612.39169 · [§§4.2–4.6, Fig. 3 and Tables 3–5](https://arxiv.org/html/2612.37657v1#S4.T5))
- **RUA-Arena** · S → S · Version two and 100 paths are inspectable. Independent testing and practice controls still matter beyond file coverage. (2026-12-24 · Triggered by arena-usd rua-arena · [§§3–5, Table D.1 and paired practice exports](https://arxiv.org/html/2612.37516v2#A4.T1))
- **RUA-RSI** · S → S · Weight updates and asset registration leave the cross-task transfer comparison and frozen evaluation distinct. (2026-12-24 · Triggered by 2612.39353 rua-arena · [§§3–4, Tables 1, 4, 6, A1–A4, A6, continual.py 120–139](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/0d30f568e84af1542268a4f5fbc9ab0508e8a00a/assets/RUA-RSI.pdf#page=5))
- **TensorOrbit** · S → S · Rehearsal, parameter sweeps and physics extensions leave open whether simulation and hardware select the same individual program edits. (2026-12-24 · Triggered by 2609.35575 2612.34071 2612.38163 2612.38306 leap-os · [§§2.1–3.4, 4.2, 5.1 · zipper and tissue replay records · four learning conditions](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-follow-the-learning-process))

### Review scope

[Selection rationales in Chinese](../updates/2026-12-24/impact.tsv) · Additional leads are candidates for comparison.

- **Litchi** (2612.38163) · Reviewed 2606.19980, 2609.31760, 2612.03411, 2612.35965, tensororbit
  - Additional leads · SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), RUA-RSI (rua-rsi, S), HARBOR (2606.08610, A), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), Real2Worlds2Real (2611.31098, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), ARSTAG (2609.24563, C), Skill2Real (2610.02788, C), Agent survey (2610.20442, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **WorldRUA** (2612.38306) · Reviewed 2612.04911, 2612.24939, 2612.29099, 2612.34071, tensororbit
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), RUA-RSI (rua-rsi, S), OpenRUA (2610.02459, A), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), HexaShell v4 (2610.23479, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), Agentic Real2Sim (2607.19190, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), AMP1 (2611.09892, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), ARC-AGI-3D (2612.28817, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), PerceptTwin (2606.04226, C), RHO (2606.16458, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), SafeHarness (2609.20822, C), Robo-Harness K1 (2609.29389, C), Skill2Real (2610.02788, C), Agentic RSR (2610.10479, C), Self-Building Labs (2610.23826, C), Uni-Robot-Agent (2611.01560, C), TAMPAgent (2611.03584, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **Leap OS Preview** (leap-os) · Reviewed 2611.34778, 2612.07080, 2612.34417, tensororbit
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), RUA-RSI (rua-rsi, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **RoboWeave** (2612.38929) · Reviewed 2612.05107, 2612.37035
  - Additional leads · ASPIRE (2607.00272, S), Robota-RSI (2612.13193, S), Zetta ζ (2608.16590, A), AdaRSI (2610.20474, A), RAX (2610.22496, A), HexaShell v4 (2610.23479, A), Grounded RSI (2611.39595, A), SCALPEL (2612.23648, A), UW-Evolve (2612.23990, A), RATs (2606.19419, B), RoboHarness memory (2607.18060, B), PyRUA-Lean (2610.01939, B), Robo-COP (2610.09228, B), RoboArchitect (2610.42141, B), ReSkill (2611.10510, B), RoboACE (2611.13034, B), RoboEvo² (2611.34675, B), SCAR (2612.01225, B), NeuRobot (2612.10197, B), OpenSauce (2612.17072, B), CoGrow (2612.18192, B), EmbodiSkill (2605.10332, C), GaP (2607.05369, C), Harness VLA (2607.08448, C), SHAPER (2608.11350, C), RegenHarness (2609.27612, C), RACaP (2609.29394, C), RoboFoundry (2609.32862, C), RoboSkill (2609.37810, C), EmbodiedRSI (2610.10498, C), CoEvolve (2610.23288, C), Self-evolving VLM harness (2610.29560, C), BioAgent (2610.41383, C), ESI (2611.18176, C), Embodied-Harness (2611.27689, C), ReWeave (2611.31053, C), RALLY (2611.37676, C), KARD (2612.01893, C), GigaEvo (2612.02290, C), Genie (2612.06958, C), SteeringRSI (2612.08756, C), RoboEden (2612.08837, C), R²SI (2612.11024, C), Kinex (2612.12448, C), LoopROS (2612.16642, C), Thinker-RSI (2612.18668, C), SkillGEM (2612.25417, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **The Harness** (2612.39739) · Reviewed 2612.01893, 2612.37035
  - Additional leads · ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), Robota-RSI (2612.13193, S), Zetta ζ (2608.16590, A), AdaRSI (2610.20474, A), RAX (2610.22496, A), Grounded RSI (2611.39595, A), SCALPEL (2612.23648, A), UW-Evolve (2612.23990, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), RATs (2606.19419, B), Astra trials (2609.24170, B), Robo-COP (2610.09228, B), EmbodiedEvo (2610.18867, B), RoboArchitect (2610.42141, B), ReSkill (2611.10510, B), RoboACE (2611.13034, B), RoboEvo² (2611.34675, B), SCAR (2612.01225, B), NeuRobot (2612.10197, B), OpenSauce (2612.17072, B), CoGrow (2612.18192, B), Hi Robot (2502.19417, C), EmbodiSkill (2605.10332, C), GaP (2607.05369, C), Harness VLA (2607.08448, C), Physical Agency (2607.21725, C), SHAPER (2608.11350, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RegenHarness (2609.27612, C), RACaP (2609.29394, C), RoboFoundry (2609.32862, C), RoboSkill (2609.37810, C), EmbodiedRSI (2610.10498, C), CoEvolve (2610.23288, C), Self-evolving VLM harness (2610.29560, C), BioAgent (2610.41383, C), ESI (2611.18176, C), Embodied-Harness (2611.27689, C), ReWeave (2611.31053, C), RALLY (2611.37676, C), GigaEvo (2612.02290, C), Genie (2612.06958, C), SteeringRSI (2612.08756, C), RoboEden (2612.08837, C), R²SI (2612.11024, C), Kinex (2612.12448, C), LoopROS (2612.16642, C), Thinker-RSI (2612.18668, C), SkillGEM (2612.25417, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **Robo-Pi** (2612.38661) · Reviewed 2611.31115, 2611.34778
  - Additional leads · Embodied First Exam (2611.12177, S), PyRUA-Coder 1.0 (2612.17172, S), HexaShell v4 (2610.23479, A), Grid · Agentic Robotics (2611.18359, A), RoboAgentLab (2611.39431, A), CaP-X (2603.22435, B), PyRUA-Lean (2610.01939, B), Who Improves the Robot? (2610.18842, B), Auriga (2611.01112, B), RSI survey (2612.06775, B), CARIO (2612.10357, B), PLAMI (2612.19034, B), Emerge-Harness (2612.22178, B), Think SteerACT Verify (2612.24688, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), MiniSkydive (2612.35593, B), Agentic Robot (2505.23450, C), Robot autonomy review (2508.05294, C), ALRM (2601.19510, C), Agentic robot control (2602.13081, C), Embodied robot cognition (2603.03148, C), Robot middleware (2606.09416, C), Thea (2608.11246, C), Agent survey (2610.20442, C), The Bitter Lesson (2610.25287, C), PAPAV (2610.30108, C), Physical-world testing (2611.22291, C), SOLVE (2611.34750, C), Agent functions (2611.39572, C), EmbodiedBrain (2611.39655, C), EVA (2611.39809, C), Agentic embodiment survey (2611.40518, C), Long-horizon agent study (2612.01746, C), LoEI (2612.05701, C), Agentic Policies (2612.06301, C)
- **SKIM** (2612.39037) · Reviewed 2612.23105, 2612.34071
  - Additional leads · ASPIRE (2607.00272, S), RUABench (2612.25287, S), OpenRUA (2610.02459, A), Grid · Agentic Robotics (2611.18359, A), RoboAgentLab (2611.39431, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), Astra transfer (2609.38537, B), PyRUA-Lean (2610.01939, B), Who Improves the Robot? (2610.18842, B), RSI survey (2612.06775, B), Think SteerACT Verify (2612.24688, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), MiniSkydive (2612.35593, B), Hi Robot (2502.19417, C), Agentic Robot (2505.23450, C), Robot autonomy review (2508.05294, C), ALRM (2601.19510, C), Agentic robot control (2602.13081, C), Embodied robot cognition (2603.03148, C), Robot middleware (2606.09416, C), VLA orchestration study (2606.10267, C), Harness VLA (2607.08448, C), Agent as Policy (2609.12541, C), RobotUse (2610.04929, C), Agent survey (2610.20442, C), The Bitter Lesson (2610.25287, C), PAPAV (2610.30108, C), Physical-world testing (2611.22291, C), Agent functions (2611.39572, C), EVA (2611.39809, C), Agentic embodiment survey (2611.40518, C), Long-horizon agent study (2612.01746, C), LoEI (2612.05701, C), Agentic Policies (2612.06301, C)
- **Agent-guided RL** (2612.38679) · Reviewed 2612.06147, 2612.10332
  - Additional leads · ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), Planner context (2612.23105, S), TouchICL (2612.37035, S), STRING (2611.39251, A), PreFlight (2612.12919, A), Executable but Not Composable (2612.30380, A), Rehearsal · Saros (2612.34257, A), CaP-X (2603.22435, B), Semantic handoff failures (2607.06256, B), Multi-robot manipulation (2607.06990, B), RoboHarness memory (2607.18060, B), BATON (2608.16889, B), Orchestra (2610.18352, B), InteractVLA (2611.22584, B), A²-VLA (2611.25656, B), Contact Harness (2611.29377, B), Boundary-aware policies (2611.32238, B), 3D Skill Envelopes (2611.32245, B), Stage by Stage (2611.35981, B), AgentHOI (2612.07435, B), Steer-S1 (2612.15277, B), Emerge-Harness (2612.22178, B), GrimoDex (2612.28344, B), EvoDex (2612.32395, B), SlotWorld (2612.32619, B), SuperSONIC (supersonic-2026, B), Hi Robot (2502.19417, C), VLA orchestration study (2606.10267, C), GaP (2607.05369, C), Cortex (2607.05377, C), Harness VLA (2607.08448, C), VIA (2607.11119, C), Physical Agency (2607.21725, C), EmbodiedSkills (2609.01281, C), OmniBrain-0 (2610.36013, C), SkillHarness (2611.32186, C), Next-Manip (2611.32533, C), Atomic Policy (2611.32813, C), Tactile oversight (2611.38632, C), HandoffSelect (2612.05107, C), SparseToBody (2612.09664, C), DexRUA-Zero (2612.10606, C), Geometry and VLA (2612.12633, C), BodyHarness (2612.16041, C), PRIORA (2612.22936, C), Mobile transfer (2612.24470, C), CHIMERA (2612.24612, C), Healthcare teams (2612.26796, C)
- **Multivac-RSI** (2612.39353) · Reviewed 2611.08318, 2611.39431, 2612.06252, rua-rsi
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), TensorOrbit (tensororbit, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **F4R** (2609.35575) · Reviewed 2612.12589, 2612.26114, 2612.34071, tensororbit
  - Additional leads · ASPIRE (2607.00272, S), RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Raiden (2612.36361, S), Video2World (2610.04432, A), USDCraft (2610.11322, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **IFRoboEval** (2612.38776) · Reviewed 2612.24939, 2612.37610
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **DexGauge** (2612.38303) · Reviewed 2612.24939, 2612.37035
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **LATCH** (2612.38887) · Reviewed 2612.36489
  - Additional leads · Planner context (2612.23105, S), TouchICL (2612.37035, S), STRING (2611.39251, A), PreFlight (2612.12919, A), Executable but Not Composable (2612.30380, A), Rehearsal · Saros (2612.34257, A), Semantic handoff failures (2607.06256, B), Multi-robot manipulation (2607.06990, B), RoboHarness memory (2607.18060, B), BATON (2608.16889, B), Orchestra (2610.18352, B), InteractVLA (2611.22584, B), A²-VLA (2611.25656, B), Contact Harness (2611.29377, B), Boundary-aware policies (2611.32238, B), 3D Skill Envelopes (2611.32245, B), Stage by Stage (2611.35981, B), AgentHOI (2612.07435, B), Steer-S1 (2612.15277, B), Emerge-Harness (2612.22178, B), GrimoDex (2612.28344, B), EvoDex (2612.32395, B), SlotWorld (2612.32619, B), SuperSONIC (supersonic-2026, B), Hi Robot (2502.19417, C), VLA orchestration study (2606.10267, C), Cortex (2607.05377, C), Harness VLA (2607.08448, C), Physical Agency (2607.21725, C), EmbodiedSkills (2609.01281, C), OmniBrain-0 (2610.36013, C), SkillHarness (2611.32186, C), Next-Manip (2611.32533, C), Atomic Policy (2611.32813, C), Tactile oversight (2611.38632, C), HandoffSelect (2612.05107, C), SparseToBody (2612.09664, C), DexRUA-Zero (2612.10606, C), Geometry and VLA (2612.12633, C), BodyHarness (2612.16041, C), PRIORA (2612.22936, C), Mobile transfer (2612.24470, C), CHIMERA (2612.24612, C), Healthcare teams (2612.26796, C)
- **DreamTamer** (2612.39173) · Reviewed 2610.15294, 2612.26425, 2612.34071
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **WAM-Guard** (2612.38068) · Reviewed 2612.24820
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), Judgment-in-the-Loop (2611.30188, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **MARPLE** (2612.39169) · Reviewed 2612.36461, 2612.37657
  - Additional leads · PEAR (2611.18562, S), RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), OpenRUA (2610.02459, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), ABC-Sim (2606.27375, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), RoboHarness-RL (2611.32016, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), Native-RUA (2612.28879, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **JevBot** (2612.38446) · Reviewed 2612.06021, 2612.25287
  - Additional leads · ASPIRE (2607.00272, S), PEAR (2611.18562, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), OpenRUA (2610.02459, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), PyRUA-Lean (2610.01939, B), ChunkAct (2610.18874, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), FlashCUA (flashcua, B), Harness VLA (2607.08448, C), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Code of Conduct** (2612.38342) · Reviewed 2612.37035
  - Additional leads · ASPIRE (2607.00272, S), Robota-RSI (2612.13193, S), AdaRSI (2610.20474, A), RAX (2610.22496, A), ACE-CaP-0 (2611.16872, A), Grounded RSI (2611.39595, A), SCALPEL (2612.23648, A), UW-Evolve (2612.23990, A), RATs (2606.19419, B), Robo-COP (2610.09228, B), RoboArchitect (2610.42141, B), ReSkill (2611.10510, B), RoboACE (2611.13034, B), RoboEvo² (2611.34675, B), SCAR (2612.01225, B), NeuRobot (2612.10197, B), OpenSauce (2612.17072, B), CoGrow (2612.18192, B), Act-Observe-Rewrite (2603.04466, C), EmbodiSkill (2605.10332, C), SHAPER (2608.11350, C), RegenHarness (2609.27612, C), RACaP (2609.29394, C), RoboFoundry (2609.32862, C), CodeActionBench (2609.33807, C), RoboSkill (2609.37810, C), EmbodiedRSI (2610.10498, C), COAP (2610.12369, C), CoEvolve (2610.23288, C), Self-evolving VLM harness (2610.29560, C), BioAgent (2610.41383, C), ESI (2611.18176, C), Embodied-Harness (2611.27689, C), ReWeave (2611.31053, C), RALLY (2611.37676, C), KARD (2612.01893, C), GigaEvo (2612.02290, C), Genie (2612.06958, C), SteeringRSI (2612.08756, C), RoboEden (2612.08837, C), R²SI (2612.11024, C), Kinex (2612.12448, C), LoopROS (2612.16642, C), Thinker-RSI (2612.18668, C), SkillGEM (2612.25417, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **Role-VOI** (2612.38641) · Reviewed 2612.34071
  - Additional leads · ASPIRE (2607.00272, S), Robota-RSI (2612.13193, S), AdaRSI (2610.20474, A), RAX (2610.22496, A), Grounded RSI (2611.39595, A), SCALPEL (2612.23648, A), UW-Evolve (2612.23990, A), RATs (2606.19419, B), Robo-COP (2610.09228, B), RoboArchitect (2610.42141, B), ReSkill (2611.10510, B), RoboACE (2611.13034, B), RoboEvo² (2611.34675, B), SCAR (2612.01225, B), NeuRobot (2612.10197, B), OpenSauce (2612.17072, B), CoGrow (2612.18192, B), EmbodiSkill (2605.10332, C), SHAPER (2608.11350, C), RegenHarness (2609.27612, C), RACaP (2609.29394, C), RoboFoundry (2609.32862, C), RoboSkill (2609.37810, C), EmbodiedRSI (2610.10498, C), CoEvolve (2610.23288, C), Self-evolving VLM harness (2610.29560, C), BioAgent (2610.41383, C), ESI (2611.18176, C), Embodied-Harness (2611.27689, C), ReWeave (2611.31053, C), RALLY (2611.37676, C), KARD (2612.01893, C), GigaEvo (2612.02290, C), Genie (2612.06958, C), SteeringRSI (2612.08756, C), RoboEden (2612.08837, C), R²SI (2612.11024, C), Kinex (2612.12448, C), LoopROS (2612.16642, C), Thinker-RSI (2612.18668, C), SkillGEM (2612.25417, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **OpenXNav** (2612.39195) · Reviewed 2612.20497
  - Additional leads · RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), FlashCUA (flashcua, B), ASENA (2609.39207, C), SuperNav (2610.12126, C), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), SuperNav-1.5 (2611.29912, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Fast-CogNav** (2612.38771) · Reviewed 2612.20497
  - Additional leads · RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **SPM-Nav** (2612.39390) · Reviewed 2612.20497
  - Additional leads · ASPIRE (2607.00272, S), Robota-RSI (2612.13193, S), AdaRSI (2610.20474, A), RAX (2610.22496, A), Grounded RSI (2611.39595, A), SCALPEL (2612.23648, A), UW-Evolve (2612.23990, A), RATs (2606.19419, B), Robo-COP (2610.09228, B), RoboArchitect (2610.42141, B), ReSkill (2611.10510, B), RoboACE (2611.13034, B), RoboEvo² (2611.34675, B), SCAR (2612.01225, B), NeuRobot (2612.10197, B), OpenSauce (2612.17072, B), CoGrow (2612.18192, B), EmbodiSkill (2605.10332, C), SHAPER (2608.11350, C), RegenHarness (2609.27612, C), RACaP (2609.29394, C), RoboFoundry (2609.32862, C), RoboSkill (2609.37810, C), EmbodiedRSI (2610.10498, C), CoEvolve (2610.23288, C), Self-evolving VLM harness (2610.29560, C), BioAgent (2610.41383, C), ESI (2611.18176, C), Embodied-Harness (2611.27689, C), ReWeave (2611.31053, C), RALLY (2611.37676, C), KARD (2612.01893, C), GigaEvo (2612.02290, C), Genie (2612.06958, C), SteeringRSI (2612.08756, C), RoboEden (2612.08837, C), R²SI (2612.11024, C), Kinex (2612.12448, C), LoopROS (2612.16642, C), Thinker-RSI (2612.18668, C), SkillGEM (2612.25417, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **Action-risk halting** (2612.38688) · Reviewed 2612.24820, 2612.32909
  - Additional leads · RUABench (2612.25287, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **EndoForge** (2610.13376) · Reviewed 2609.31760, 2612.33033
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), RUA-RSI (rua-rsi, S), TensorOrbit (tensororbit, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **OVOK** (2611.32185) · Reviewed 2612.03411, 2612.29337
  - Additional leads · ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), SimEX (2609.38982, S), Harness² (2611.41846, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), RUA-RSI (rua-rsi, S), TensorOrbit (tensororbit, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), Coding agents for TAMP (2609.30233, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Show-Harness (2609.10522, C), RegenHarness (2609.27612, C), Robo-Harness K1 (2609.29389, C), Skill2Real (2610.02788, C), COAP (2610.12369, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **KARD** (2612.01893) · Reviewed 2611.09892, 2611.39431, 2612.01893, 2612.34071, 2612.37035
  - Additional leads · ASPIRE (2607.00272, S), Robota-RSI (2612.13193, S), AdaRSI (2610.20474, A), RAX (2610.22496, A), HexaShell v4 (2610.23479, A), Grounded RSI (2611.39595, A), SCALPEL (2612.23648, A), UW-Evolve (2612.23990, A), LongRua-Mech (2612.36158, A), RATs (2606.19419, B), PyRUA-Lean (2610.01939, B), Robo-COP (2610.09228, B), EmbodiedEvo (2610.18867, B), RoboArchitect (2610.42141, B), Auriga (2611.01112, B), ReSkill (2611.10510, B), World In-Context Learning (2611.12885, B), RoboACE (2611.13034, B), RoboEvo² (2611.34675, B), SCAR (2612.01225, B), NeuRobot (2612.10197, B), OpenSauce (2612.17072, B), CoGrow (2612.18192, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), EmbodiSkill (2605.10332, C), VIA (2607.11119, C), SHAPER (2608.11350, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RegenHarness (2609.27612, C), Robo-Harness K1 (2609.29389, C), RACaP (2609.29394, C), World Action Agent (2609.29964, C), RoboFoundry (2609.32862, C), RoboSkill (2609.37810, C), Embodied Agent Arena (2610.00854, C), EmbodiedRSI (2610.10498, C), CoEvolve (2610.23288, C), Self-evolving VLM harness (2610.29560, C), BioAgent (2610.41383, C), Uni-Robot-Agent (2611.01560, C), ESI (2611.18176, C), Embodied-Harness (2611.27689, C), ReWeave (2611.31053, C), RALLY (2611.37676, C), GigaEvo (2612.02290, C), Genie (2612.06958, C), SteeringRSI (2612.08756, C), RoboEden (2612.08837, C), R²SI (2612.11024, C), Kinex (2612.12448, C), LoopROS (2612.16642, C), Thinker-RSI (2612.18668, C), SkillGEM (2612.25417, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **CoSiT** (2612.34071) · Reviewed 2611.16872, 2612.01893, 2612.34071, tensororbit
  - Additional leads · RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Raiden (2612.36361, S), Video2World (2610.04432, A), USDCraft (2610.11322, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), CaP-X (2603.22435, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **R²SI** (2612.11024) · Reviewed 2608.11350, 2611.27499, 2611.27689, 2612.11024, 2612.12448, 2612.13193, 2612.37035
  - Additional leads · ASPIRE (2607.00272, S), PEAR (2611.18562, S), AdaRSI (2610.20474, A), RAX (2610.22496, A), HexaShell v4 (2610.23479, A), Grounded RSI (2611.39595, A), SCALPEL (2612.23648, A), UW-Evolve (2612.23990, A), RoboRSIBench (2612.25122, A), RATs (2606.19419, B), Astra trials (2609.24170, B), PyRUA-Lean (2610.01939, B), Robo-COP (2610.09228, B), EmbodiedEvo (2610.18867, B), RoboArchitect (2610.42141, B), Auriga (2611.01112, B), ReSkill (2611.10510, B), RoboACE (2611.13034, B), JustRUA (2611.16009, B), RoboEvo² (2611.34675, B), SCAR (2612.01225, B), NeuRobot (2612.10197, B), Phycoder (2612.15470, B), OpenSauce (2612.17072, B), CoGrow (2612.18192, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), Uni-MemRSI (uni-memrsi, B), EmbodiSkill (2605.10332, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), RegenHarness (2609.27612, C), RACaP (2609.29394, C), RoboFoundry (2609.32862, C), RoboSkill (2609.37810, C), EmbodiedRSI (2610.10498, C), COAP (2610.12369, C), CoEvolve (2610.23288, C), Self-evolving VLM harness (2610.29560, C), OmniBrain-0 (2610.36013, C), BioAgent (2610.41383, C), Uni-Robot-Agent (2611.01560, C), SimplEvo (2611.11509, C), ESI (2611.18176, C), ReWeave (2611.31053, C), RALLY (2611.37676, C), KARD (2612.01893, C), GigaEvo (2612.02290, C), Genie (2612.06958, C), SteeringRSI (2612.08756, C), RoboEden (2612.08837, C), LoopROS (2612.16642, C), Thinker-RSI (2612.18668, C), SkillGEM (2612.25417, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **RUA-Arena** (rua-arena) · Reviewed 2612.25122, 2612.35259, 2612.37035, rua-arena, rua-rsi
  - Additional leads · ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), PEAR (2611.18562, S), PyRUA-Coder 1.0 (2612.17172, S), ToyBlocks (2612.27334, S), EmbodiedSWE (2609.27308, A), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), HexaShell v4 (2610.23479, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), Fast-RUA (2612.06021, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), PyRUA-Lean (2610.01939, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), EmbodiedEvo (2610.18867, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), SEEK (2611.33915, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), Harness VLA (2607.08448, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), Uni-Robot-Agent (2611.01560, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **AgenDexGrasp** (2612.37328) · Reviewed 2611.41846, 2612.31577, 2612.37328
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), RUA-RSI (rua-rsi, S), TensorOrbit (tensororbit, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), Skills and curriculum (2611.09030, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), BoTBench (2612.37604, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), GrimoDex (2612.28344, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), DexRUA-Zero (2612.10606, C), AGenCode (2612.20951, C), Control design (2612.22550, C)
- **BennuFork** (2612.07080) · Reviewed 2609.34210, 2609.39304, 2610.25114, 2612.07080
  - Additional leads · ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), RUA-RSI (rua-rsi, S), TensorOrbit (tensororbit, S), WAMJET (2610.03797, A), BT-Agent (2610.13862, A), RAX (2610.22496, A), HexaShell v4 (2610.23479, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), Hidden Solver Dependencies (2612.32182, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), EmbodiedEvo (2610.18867, B), ReSkill (2611.10510, B), RESET (2611.31894, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), Uni-MapX (2612.22483, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), Uni-MemRSI (uni-memrsi, B), RHO (2606.16458, C), RoboDawn (2609.22966, C), RoboHarn-Evo (2609.37583, C), Skill2Real (2610.02788, C), COAP (2610.12369, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **Talk2Switch** (2612.37610) · Reviewed 2612.06147, 2612.26902, 2612.32416, 2612.34811, 2612.37035, 2612.37610
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), RoboHarness memory (2607.18060, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), Hi Robot (2502.19417, C), RoboCerebra (2506.06677, C), Harness VLA (2607.08448, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **TreeHarness** (2612.34417) · Reviewed 2610.36533, 2611.36808, 2612.04911, 2612.31345, 2612.34417
  - Additional leads · Smoke Before Fire (2612.24820, S), Zetta ζ (2608.16590, A), Recova (2610.01178, A), HexaShell v4 (2610.23479, A), Diagnosis-Guided Adaptive Recovery (2611.04226, A), Tripwire (2611.27182, A), ActiveMoMa (2612.03729, A), Recovery practice (2612.18043, A), Online grading (2612.24607, A), BATON (2608.16889, B), PyRUA-Lean (2610.01939, B), Auriga (2611.01112, B), Judgment-in-the-Loop (2611.30188, B), Skeptic (2611.33560, B), Trajectory diagnosis (2612.05648, B), PhysSelf (2612.14455, B), ReCaP (2612.17848, B), PLAMI (2612.19034, B), Fast monitoring (2612.26338, B), EndoNav-RSI (2612.33033, B), AgentChord (2605.11951, C), Harness VLA (2607.08448, C), HexaAnything (2609.35432, C), Spotter (2609.36808, C), Cracking mobile control (2610.19600, C), Uni-Robot-Agent (2611.01560, C), Agent on Guard (2611.30101, C), Task recovery (2612.06597, C), SEER (2612.09158, C), LabFixer (2612.16223, C), ReScope-H (2612.23704, C)
- **World-model RL** (2612.35592) · Reviewed 2612.32619, 2612.33800, 2612.34257, 2612.35592, 2612.36361
  - Additional leads · PEAR (2611.18562, S), PyRUA-Coder 1.0 (2612.17172, S), HARBOR (2606.08610, A), DexScale (2612.04162, A), PACE (2612.14682, A), ReSoccer (2612.28589, A), PEAR-Go (2612.29072, A), AuroRUA (2612.31345, A), ResetBot (2612.31359, A), CHEF (2612.33472, A), PARIS (2612.34830, A), Datum (2612.35146, A), Sim–real co-training (2604.13645, B), Guava (2606.18363, B), Astra trials (2609.24170, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), JustRUA (2611.16009, B), UniCraft (2611.26376, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), InSync (2612.04415, B), CADRE (2612.05022, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), FlashRobo (2612.36461, B), Robota-PD (robota-pd, B), Hi Robot (2502.19417, C), TinyAstral (2610.41216, C), EmbodyAgent (2611.26196, C), Robo-MOPD (2611.30997, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C), GigaBrain-R0 (2612.26856, C)
- **DuplexCUA-Bench** (2612.32416) · Reviewed 2610.02360, 2612.32416, 2612.34811, 2612.35593, 2612.36391, 2612.37610
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ATHENA** (2612.27944) · Reviewed 2610.12126, 2612.01281, 2612.05553, 2612.18284, 2612.20497, 2612.27944
  - Additional leads · WorldWalker (2612.30215, A), Navigation beyond reach (2610.17089, B), NavRSI (2611.27499, B), Etak (2612.30218, B), AeroDive (2612.30655, B), RING-Nav (2612.34244, B), HomeBody (2612.36163, B), SERP (2603.02772, C), ASENA (2609.39207, C), NavHarness (2609.39915, C), EvoLife (2610.39446, C), SuperNav-1.5 (2611.29912, C), LoopVLN (2612.08956, C), PRUDENT-Nav (2612.14496, C), SAFARI (2612.18237, C), NavMoments (2612.25045, C), Spatial memory (2612.28129, C), Incomplete maps (2612.29172, C)
- **NavMoments** (2612.25045) · Reviewed 2612.10561, 2612.18237, 2612.25045
  - Additional leads · WorldWalker (2612.30215, A), Navigation beyond reach (2610.17089, B), NavRSI (2611.27499, B), World as Interface (2612.05553, B), Etak (2612.30218, B), AeroDive (2612.30655, B), RING-Nav (2612.34244, B), HomeBody (2612.36163, B), SERP (2603.02772, C), ASENA (2609.39207, C), NavHarness (2609.39915, C), SuperNav (2610.12126, C), EvoLife (2610.39446, C), SuperNav-1.5 (2611.29912, C), HarnessNav-0 (2612.01281, C), LoopVLN (2612.08956, C), PRUDENT-Nav (2612.14496, C), TERN (2612.18284, C), Nav-RUA (2612.20497, C), ATHENA (2612.27944, C), Spatial memory (2612.28129, C), Incomplete maps (2612.29172, C)
- **RoboRookie** (2612.26252) · Reviewed 2610.10388, 2612.26252
  - Additional leads · 123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), COOK-E (2612.27404, C)
- **SAFARI** (2612.18237) · Reviewed 2612.18237, 2612.25045
  - Additional leads · WorldWalker (2612.30215, A), Navigation beyond reach (2610.17089, B), NavRSI (2611.27499, B), World as Interface (2612.05553, B), Etak (2612.30218, B), AeroDive (2612.30655, B), RING-Nav (2612.34244, B), HomeBody (2612.36163, B), SERP (2603.02772, C), ASENA (2609.39207, C), NavHarness (2609.39915, C), SuperNav (2610.12126, C), EvoLife (2610.39446, C), SuperNav-1.5 (2611.29912, C), HarnessNav-0 (2612.01281, C), LoopVLN (2612.08956, C), PRUDENT-Nav (2612.14496, C), TERN (2612.18284, C), Nav-RUA (2612.20497, C), ATHENA (2612.27944, C), Spatial memory (2612.28129, C), Incomplete maps (2612.29172, C)
- **Visual Thought** (2612.19032) · Reviewed 2612.19032, 2612.19475
  - Additional leads · MXI SimWorld (2612.04911, A), RehearseBot (2612.24939, A), Astra trials (2609.24170, B), VerifLM (2611.03268, B), World In-Context Learning (2611.12885, B), Rehearsal (2612.04330, B), Hill climbing (2612.05579, B), Digital twin (2612.12095, B), Belief-grounded reasoning (2612.37187, B), Trial-and-error planning (2602.21198, C), VAP-TAMP (2604.26988, C), GAVEL (2609.19315, C), World Action Agent (2609.29964, C), Direct control (2610.28259, C), TAMPAgent (2611.03584, C), WASD (2612.02446, C), ReasonGrasp (2612.16436, C), ARISE (2612.24235, C)
- **CoSiT · physical trials** (cosit-trials) · Reviewed 2611.16872, 2612.34071
- **Leap OS · clearance rule** (leap-route) · Reviewed 2612.07080
- **Leap OS · frozen trials** (leap-results) · Reviewed 2612.34417
- **WorldRUA · rehearsal** (worldrua-runtime) · Reviewed 2612.24939
- **Robo-Pi · controller replay** (robo-pi-replay) · Reviewed 2611.34778
- **The Harness · revision checks** (harness-validation) · Reviewed 2611.08318
- **Multivac · robot test** (multivac-robot) · Reviewed 2611.39431
- **DexGauge · grip judge** (dexgauge-judge) · Reviewed 2612.37035
- **DreamTamer · return penalty** (dreamtamer-return) · Reviewed 2612.26425
- **RoboAgentLab · training export** (ral-export) · Reviewed 2611.39431, 2612.06252
- **RoboAgentLab · demonstration replay** (ral-demo) · Reviewed 2611.39431
- **RUA-Arena · scene registry** (arena-usd) · Reviewed rua-arena
- **HexaShell · local trials** (hexa-local) · Reviewed 2610.23479, 2611.34778
- **DexGauge · three hand models** (dexgauge-data) · Reviewed 2612.37035
- **Anatomy of Embodied Agent Harnesses** (2612.33998) · Reviewed 2611.08318, 2611.12177, 2611.16009, 2611.18359, 2612.14646, 2612.25287, 2612.33998, 2612.35138
  - Additional leads · ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), 123 Rounds (2609.31760, S), X-Harness (2611.34778, S), Cléo (2612.07934, S), Robota-RSI (2612.13193, S), PyRUA-Coder 1.0 (2612.17172, S), Smoke Before Fire (2612.24820, S), Zetta ζ (2608.16590, A), HexaShell v4 (2610.23479, A), VLALagBench (2611.03103, A), Tripwire (2611.27182, A), RoboAgentLab (2611.39431, A), Policy audit (2612.02930, A), ActiveMoMa (2612.03729, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), BennuFork (2612.07080, A), EmbRSI-Bench (2612.08379, A), RoboShadow (2612.09980, A), Code as DAgger (2612.10332, A), PreFlight (2612.12919, A), CoEvoDAgger (2612.13474, A), VLA-HIL (2612.13613, A), CaP-Safe (2612.13899, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), Recovery practice (2612.18043, A), Observation timing (2612.18240, A), SCALPEL (2612.23648, A), Online grading (2612.24607, A), RehearseBot (2612.24939, A), RoboRSIBench (2612.25122, A), CaP-X (2603.22435, B), Guava (2606.18363, B), RoboHarness memory (2607.18060, B), BATON (2608.16889, B), FlashVLA (2608.27384, B), Astra trials (2609.24170, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), Robo-COP (2610.09228, B), Who Improves the Robot? (2610.18842, B), Compile Once, Run Cheap (2610.25114, B), EmbodiedLab (2610.35385, B), LEASH (2611.14115, B), InteractVLA (2611.22584, B), Contact Harness (2611.29377, B), RA-RT (2611.40946, B), TouchMem (2612.01109, B), SCAR (2612.01225, B), RoboEscape tasks (2612.02012, B), Online distillation (2612.03077, B), InSync (2612.04415, B), ManipISA (2612.05002, B), SnowBall (2612.05284, B), Trajectory diagnosis (2612.05648, B), RSI survey (2612.06775, B), RoboMetriX (2612.08560, B), CARIO (2612.10357, B), e2RUA (2612.10501, B), ToaSt (2612.10533, B), RoboDeliberator (2612.10561, B), Digital twin (2612.12095, B), Asynchronous execution energy (2612.12567, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Unified-RUA (2612.16356, B), OpenSauce (2612.17072, B), ReCaP (2612.17848, B), CoGrow (2612.18192, B), Lento 1.0 (2612.18627, B), PLAMI (2612.19034, B), CurrentDojo (2612.19531, B), DemoEvo (2612.19550, B), Self-demonstration (2612.20074, B), RTGR (2612.20904, B), Memory evaluation (2612.21549, B), Emerge-Harness (2612.22178, B), Uni-MapX (2612.22483, B), Bayesian-RUA (2612.22791, B), FleetAlign (2612.23083, B), Think SteerACT Verify (2612.24688, B), MiniSkydive (2612.35593, B), EmbodiedBench (2502.09560, C), Agentic Robot (2505.23450, C), Robot autonomy review (2508.05294, C), ALRM (2601.19510, C), Agentic robot control (2602.13081, C), Embodied robot cognition (2603.03148, C), Robot middleware (2606.09416, C), GaP (2607.05369, C), Harness VLA (2607.08448, C), PhyAgentOS (2607.16636, C), SHAPER (2608.11350, C), RegenHarness (2609.27612, C), LIBERO-Agent (2609.39507, C), DynaHarness (2609.40306, C), Embodied Skill Bench (2610.16238, C), Agent survey (2610.20442, C), The Bitter Lesson (2610.25287, C), PAPAV (2610.30108, C), Uni-Robot-Agent (2611.01560, C), Reins · real arms (2611.16632, C), Physical-world testing (2611.22291, C), Agent functions (2611.39572, C), EVA (2611.39809, C), Agentic embodiment survey (2611.40518, C), HarnessNav-0 (2612.01281, C), Long-horizon agent study (2612.01746, C), KARD (2612.01893, C), GigaEvo (2612.02290, C), ReSOAR (2612.02952, C), ANCHOR (2612.02981, C), EmbodiEvo (2612.03276, C), HandoffSelect (2612.05107, C), CARE-VLA (2612.05148, C), LoEI (2612.05701, C), Agentic Policies (2612.06301, C), Task recovery (2612.06597, C), DrillMem (2612.06747, C), Genie (2612.06958, C), SteeringRSI (2612.08756, C), Social Harness (2612.08766, C), RoboEden (2612.08837, C), LoopVLN (2612.08956, C), DexRUA-Zero (2612.10606, C), R²SI (2612.11024, C), ELLSA-Bench (2612.11226, C), Kinex (2612.12448, C), Geometry and VLA (2612.12633, C), Progress estimates (2612.13848, C), MobileRUA (2612.14377, C), PRUDENT-Nav (2612.14496, C), BodyHarness (2612.16041, C), VENOM (2612.18131, C), Thinker-RSI (2612.18668, C), Nav-RUA (2612.20497, C), APXInf-RACE (2612.20788, C), Sustained tasks (2612.21816, C), Emerge-ICL (2612.22199, C), LinkAgent 1.0 (2612.22771, C), AtomHarness (2612.22959, C), CapabilityBench (2612.23203, C), ARISE (2612.24235, C), Mind the Cache (2612.24836, C)
- **Embodied Agent Harnesses · evaluation matrix** (harness-audit-matrix) · Reviewed 2612.33998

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

### [Litchi](https://arxiv.org/pdf/2612.38163v1#page=11) · S · L2

Tests whether a coding agent can extend a simulator and reuse the new physics on later tasks.

- **Evidence** In three successive groups of 25 tasks, 17, 8 and 6 needed new solvers. Access to earlier work saved 5.2% in a separate seven-task test. Three frozen policies passed 30/30 lemon, 19/20 cucumber and 8/10 box trials on hardware.
- **Compare** HiPhys-RSI (2612.35965)
- **Limits** People review solver behavior. Task order was not randomized. Only three tasks had the reported hardware tests.
- **Source location** §§3.1, 5–6, 8, Fig. 10, pp. 11–12
- **Next check** Compare old and extended libraries on unseen contacts and rerun earlier tasks.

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

### [WorldRUA](https://arxiv.org/html/2612.38306v1#S4.T2) · S · L3

Moves rehearsal into live execution. The robot can stop at a gap in its knowledge and request another view.

- **Evidence** Over 500 RoboTwin 2.0 episodes with Opus 5.5, ORA averaged 85.0% success and 12.7 minutes, WorldRUA 90.6% and 8.0 minutes. The code restores the local scene after rehearsal and limits execution to a verified prefix.
- **Compare** MXI SimWorld (2612.04911)
- **Limits** Partial geometry and intended contacts cannot certify full dynamics. Hardware completion without intervention was 8/12 versus 5/12.
- **Source location** §§3.2–3.5, 4.2–4.3, Tables 2–3, Apps C, E–F. Runtime program.py 27–83
- **Next check** Count wrong approvals and unnecessary stops before and after a fresh view.

### [RUA-Arena](https://arxiv.org/html/2612.37516v2#A4.T1) · S · L3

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

### [F4R](https://arxiv.org/html/2609.35575v3#S4.SS2) · A · L2

Uses a physical failure to select which parameters to vary in subsequent simulation.

- **Evidence** For four refined tasks with 20 hardware starts each, broad randomization passed 62/80 new configurations of known failures. Targeted randomization passed 72/80 under matched training and rollout budgets. Simulation got the direction right for 14 of 16 changes.
- **Compare** RoboRAS (2612.12589)
- **Limits** The workspace needs human verification. New configurations of observed failures do not establish transfer to new failure modes.
- **Source location** §§3.2–4.7, Tables 1, 2, 4–5, Fig. 4
- **Next check** Hold out a failure family and count performance losses on unaffected tasks.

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

### [EndoForge](https://arxiv.org/html/2610.13376v2#Sx2.T1) · A · L2

Traces how physical failures redirected an agent developing policies between generations.

- **Evidence** Across four versions the bench passed 2, 8, 14 and 17 of 21 trials. The last success-only comparison passed 3/21. The agent worked between evaluations.
- **Compare** EndoNav-RSI (2612.33033)
- **Limits** People approved tests and supplied results. Prompts and settings changed too. This is bench evidence.
- **Source location** Results, Table 1, Figs. 3–6, Discussion
- **Next check** Test the same settings with and without earlier failure records.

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

### [KARD](https://arxiv.org/html/2612.01893v2#S6.T8) · A · L2

Version two tests whether a robot should carry raw practice notes or a reviewed skill into a new layout.

- **Evidence** On the same 24 RoboDojo cases, full success was 22/24 with a reviewed skill and 17/24 with raw notes. Across the 16 contact cases the corresponding mean scores were 92.5 and 71.2. Review removes layout constants while keeping checks.
- **Compare** TouchICL (2612.37035)
- **Limits** The panel covers six tasks. Classification and sweeping scored 100 in every condition. The effect of each individual edit is unknown.
- **Source location** §§2, 5, 6.2–6.3, Table 8, App. A Fig. 10
- **Next check** Swap one retained rule at a time and rerun it on fresh layouts.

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

### [AgenDexGrasp](https://arxiv.org/html/2612.37328v2#S4.SS3.SSS0.Px1.p2.1) · A · L2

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

### [DexGauge](https://arxiv.org/pdf/2612.38303v1#page=15) · A · L2

Separates reaching every task stage from meeting process constraints.

- **Evidence** With the same heavy-can PPO controller on 20 matched starts, masking touch increased seven-stage completions from 13 to 15. Excessive initial grip rose from 5 to 20 and full passes fell from six to zero.
- **Compare** TouchICL (2612.37035)
- **Limits** The adjusted pass comparison gave p = 0.50. Sensor thresholds still need hardware calibration.
- **Source location** §§5–6.1.3, Table 6, pp. 7–10, 14–15, 20
- **Next check** Calibrate force measurements and repeat across objects.

### [JevBot](https://arxiv.org/html/2612.38446v1#S4.F5) · A · L2

Measures inference and whole-task time on a robot adapted with simulation data.

- **Evidence** After 6,240 simulated demonstrations for RM75, grasping succeeded in 166/200 simulated and 100/120 physical trials. Median A800 inference took 214 ms across 95 two-view requests. The 19 timed trials took a median 52.4 seconds.
- **Compare** Fast-RUA (2612.06021)
- **Limits** The 331 ms figure uses four views on RLBench. Four physical objects do not cover general tasks.
- **Source location** §§4.1–4.2, 4.5–4.6, Tables 1, 6–7, Fig. 5
- **Next check** Compare full completion time on new objects at matched camera rates.

### [Agent-guided RL](https://arxiv.org/html/2612.38679v1#S4.T2) · A · L2

An offline coding agent supplies possible corrections to a small refiner above a frozen policy.

- **Evidence** On ten difficult LIBERO tasks with 400 episodes each, normalized success throughput was 0.14 for RL, 0.71 for imitation of agent targets and 0.96 for guided RL. The agent reads camera, pose and command records.
- **Compare** Code as DAgger (2612.10332)
- **Limits** This measure excludes diagnostic model costs. No hardware test was reported.
- **Source location** §§3.1–4.2, Fig. 2, Tables 2, 7–8
- **Next check** Match total compute and check whether changes survive real contacts.

### [IFRoboEval](https://arxiv.org/html/2612.38776v1#S4.SS4) · A · L2

Switching only the requested rule reveals when an agent ignores the instruction.

- **Evidence** Across 416 curated tasks, π0.5 achieved 74.08% base success but 28.68% full compliance. Across six policies, only 0–6 of 440 paired reversals per model changed branch correctly, even before requiring task completion.
- **Compare** Talk2Switch (2612.37610)
- **Limits** Direct commands also fail, so this does not isolate conditional reasoning.
- **Source location** §§3.2–4.5, Tables 1–2, Fig. 4, Apps D–E
- **Next check** Compare both direct commands with both conditional mappings at the same saved state.

### [LATCH](https://arxiv.org/html/2612.38887v1#S4.F7) · A · L2

Retains observations of deliberate mistakes while withholding the commands that caused them from imitation.

- **Evidence** Across three induced connector faults with 128 starts each, adding 0, 163 or 3,236 recovery episodes raised simulated latching within 50 seconds from 4.4% to 37.5% to 89.8%. Hardware passed 1/15 versus 15/15 at the endpoints.
- **Compare** Demonstration repair (2612.36489)
- **Limits** The faults were prescribed. The comparison does not isolate the masking rule.
- **Source location** §§III-C3, IV-B2, IV-C2, V, Fig. 7, Table III
- **Next check** Keep recovery data fixed and change only the training mask.

### [RoboWeave](https://arxiv.org/html/2612.38929v1#S5.T1) · A · L2

Checks whether a retained change actually runs on new starts.

- **Evidence** Across 60 paired RoboCasa starts, selecting a skill at boundaries scored 66.7% against 58.3% for choosing once. Actual handoffs rescued three trials and lost three. A retained guard never fired on the held-out composite cases examined.
- **Compare** HandoffSelect (2612.05107)
- **Limits** The paired comparison gave p = 0.23. Changing world-model samples can change the result.
- **Source location** §§IV-C–D, V Q2–5, Tables I–III
- **Next check** Log branch activations alongside wins and losses under matched noise.

### [SKIM](https://arxiv.org/html/2612.39037v1#S2.T1) · A · L2

Selecting raw records can reduce cost while changing which tasks succeed.

- **Evidence** Code policies went from 31 to 39 successes out of 60 on LIBERO-10 and 30 to 28 out of 80 on RoboCasa365 Composite-seen. The latter token saving of 60.49% uses 15 shared successes.
- **Compare** CoSiT (2612.34071)
- **Limits** Shared successes exclude expensive failures. The direction varies by suite.
- **Source location** §§III–IV, Tables I, IV, VI–VII
- **Next check** Report total tokens per completed goal across all starts.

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

### [Anatomy of Embodied Agent Harnesses](https://arxiv.org/pdf/2612.33998v1#page=42) · A · L3

Does a more accurate verifier help the robot finish? The survey proposes scoring verifiers on identical labeled histories, then swapping only the verifier in a live loop with fixed rules for continuing, retrying and stopping.

- **Evidence** Code can invoke several levels of action. Comparisons depend on what the agent observes, which commands it can issue and whether physics advances during inference. Of 26 entries, 23 directly measure completion and four directly measure sustained execution or recovery.
- **Compare** Grid · Agentic Robotics (2611.18359)
- **Limits** The survey provides neither a matched test of all six action levels nor a new verifier swap experiment. L3 covers the published matrix rows only.
- **Source location** §3, Table 1, §§6.1–6.3, Table 3, §7.2 (pp. 32–39, 42). Companion evaluation.md, lines 78–289
- **Next check** Hold the model, interface, clock and retry budget fixed. Compare false completion claims, recovery after disruption and full-task success.

### [CoSiT](https://arxiv.org/html/2612.34071v1#S5.T2) · A · L3

Tests how rehearsing in different worlds changes the subsequent behavior of the same frozen agent.

- **Evidence** Across four tasks the CoSiT record cut physical action segments from 121 to 46. GigaWorld and Ctrl-World records took 198 and 262. Excluding the bottle task from both arms leaves 856.1 versus 531.0 active seconds for no record versus CoSiT.
- **Compare** ACE-CaP-0 (2611.16872)
- **Limits** The published 39.7% saving includes an arm-only bottle timer for CoSiT. Each task and condition has one run. Preparation and resets are excluded.
- **Source location** §§4.3, 5.3, Table 2, Apps A and F. Public real_robot.csv and results README
- **Next check** Repeat on paired starts with matched clocks, rehearsal budgets and irrelevant notes as a control.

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

### [World-model RL](https://arxiv.org/pdf/2612.35592v2#page=30) · A · L3

An agent builds tasks from video and filters them by rollout. The real test reveals which tasks lose as the training pool grows.

- **Evidence** Five physical trials per task on 228 tasks give 474/1,140 before RL and 806/1,140 after 1,024-task RL. Recounting Table 6 from 256 to 1,024 training tasks gives 65 improved, 122 tied and 41 worse test tasks.
- **Compare** PRIME (2612.33800)
- **Limits** The study holds rollouts per task fixed, so total rollouts grow. Repeats use the same initial scene per task. The separate hierarchical agent test covers four longer tasks.
- **Source location** §§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36 and Fig. 6b
- **Next check** At a fixed total rollout budget, vary the number of tasks and starts independently. Repeat apparent losses on fresh layouts.

### [LongRua-Mech](https://arxiv.org/html/2612.36158v1#S4.SS6.p1.1) · A · L3

An evaluator can end a run before the agent has a chance to declare success. That changes what a finish log measures.

- **Evidence** In the authors’ local RoboDojo Astra run, 1,482/1,700 episodes succeeded. The evaluator closed the action port on 1,471 of those successes. Only 11 of 109 explicit success claims coincided with success.
- **Compare** OpenRUA (2610.02459)
- **Limits** The 11/109 ratio conditions on being allowed to speak. It cannot estimate claim precision with the port left open. Leaderboard verification was pending in the paper.
- **Source location** §§2–4, Table 2, §4.6, Appendix A, evidence/verify.py
- **Next check** Keep a read-only verdict channel open after the stop and score independent declarations on the same layouts.

### [Talk2Switch](https://arxiv.org/html/2612.37610v2#S3.T1) · A · L3

Changing instructions without resetting creates training states that a fresh start cannot supply. The evaluator checks what must be preserved or undone.

- **Evidence** Across 1,540 LIBERO-Goal-Switch trials SHINE reached the revised target in 81.43% and satisfied the full instruction in 1,133 trials (73.57%). Direct retargeting with the original policy passed 150. On the physical text test the two methods passed 72 and 29 of 120.
- **Compare** LiveRUA (2612.34811)
- **Limits** SHINE also received switch demonstrations. State preservation accounts for 915 trials and ordered composition for 60. The effect of the collector alone is unknown.
- **Source location** §§3–4, Tables 1–5 and published Goal-Switch rows
- **Next check** Match the data budget and compare frozen collectors on unseen switch points, reporting each constraint separately.

### [Robo-Pi](https://arxiv.org/html/2612.38661v1#S4.T5) · A · L3

A persistent coding environment changes token cost, delay and the chance of taking any action.

- **Evidence** On 180 tasks at medium effort, GPT-6.3 Astra scored 66.7% success with native Codex and 68.3% with Robo-Pi. Mean input fell from 3.87M to 2.43M tokens while request delay rose from 11.9 to 13.2 minutes.
- **Compare** X-Harness (2611.34778)
- **Limits** Only 11 tasks were real time. Replaying a controller on logged inputs cannot measure downstream physical effects.
- **Source location** §§3–4, Tables 4–5, Fig. 8. replay.py 37–102
- **Next check** Charge for waiting, then compare how often the first action is issued.

### [Multivac-RSI](https://arxiv.org/html/2612.39353v1#S3.SS4.p1.fig1) · A · L3

A shared experiment service separates candidate changes from a reserved final test.

- **Evidence** In 12 rounds on a RoboCasa365 subset the system collected 406 demonstrations and changed SmolVLA weights with a fixed harness. The selected candidate reached 12.5% on development and 8.3% on the final test.
- **Compare** RoboAgentLab (2611.39431)
- **Limits** The published configuration separates validation and test. Actual trial counts and a budget-matched control remain unclear.
- **Source location** §§2.1–2.3, 3.4, Tables 7–8. RoboCasa VLA configuration 210–231
- **Next check** Compare a fixed search procedure with a revisable one on the same sealed tasks.

### [The Harness](https://arxiv.org/html/2612.39739v1#S4.T10) · A · L3

Tests the same idea from weak and strong starting systems.

- **Evidence** One note raised a weakened agent from 25.4 to 40.8 points on 20 unseen layouts. A separate library for the full agent moved 37.4 to 37.6 on 35 layouts, helping five and hurting seven.
- **Compare** TouchICL (2612.37035)
- **Limits** Different panels and starting agents. The repository uses a configurable acceptance rule. These are scores, not success rates.
- **Source location** §4.6, Table 10, App. O. self_improve.py 95–149, 228–249
- **Next check** Rerun both libraries from the strong baseline on the same held-out panel.

### [DeployBench (Factory)](https://robotdeploybench.org/protocol.html#scoring) · A · L3

Order success, retained output and productivity answer different questions. The monitor probe shows that regaining lost credit does not restart the progress timer.

- **Evidence** Of 165 trials across 11 systems, five orders and three seeds, none finished an order. Nine retained some units and 142 stopped without new progress. Best mean completion was 9.26%. The authors report 0.914% of expert throughput.
- **Compare** RUABench (2612.25287)
- **Limits** Inference pauses physics. Failures pay the full deadline. Public development seeds and different adapters limit comparisons. The replay table omits complete expert receipts.
- **Source location** YAM-5 /9 · Setup, Time limits, Scoring, Scope · 165 replay rows · protocol.py 21–124 · audit/deploybench-results.txt
- **Next check** Freeze the rules and interface. Test new arrival sequences under both clocks and track gains, reversals, recoveries and interventions.

### [Leap OS Preview](https://worldleap-ai.github.io/Leap-OS-Preview/#workflow) · A · L3

Replaying one saved lift isolates a routing decision. Whole trials then test everything needed to reach and use that state.

- **Evidence** Calibration notes report 95.7% cup hangs at a 60 mm detour threshold on saved lifts. Recounting the three seeds gives 64/75 complete standard episodes and 50/75 randomized episodes.
- **Compare** TensorOrbit (tensororbit)
- **Limits** The saved-lift sweep has a different denominator. Only the frozen program runs online. Hardware evidence is a demonstration.
- **Source location** Report §§2–5, limits. Hang Mugs route lines 12–31, 103–143. RoboDojo summary rows 35–36
- **Next check** Test on unseen racks and report failures before the lift separately.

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

### Papers · 41

- Added · S · L2 · [Litchi](https://arxiv.org/abs/2612.38163v1)
- Added · S · L3 · [WorldRUA](https://arxiv.org/abs/2612.38306v1)
- Added · A · L3 · [Leap OS Preview](https://worldleap-ai.github.io/Leap-OS-Preview/)
- Added · A · L2 · [RoboWeave](https://arxiv.org/abs/2612.38929v1)
- Added · A · L3 · [The Harness](https://arxiv.org/abs/2612.39739v1)
- Added · A · L3 · [Robo-Pi](https://arxiv.org/abs/2612.38661v1)
- Added · A · L2 · [SKIM](https://arxiv.org/abs/2612.39037v1)
- Added · A · L2 · [Agent-guided RL](https://arxiv.org/abs/2612.38679v1)
- Added · A · L3 · [Multivac-RSI](https://arxiv.org/abs/2612.39353v1)
- Added · A · L2 · [F4R](https://arxiv.org/abs/2609.35575v3)
- Added · A · L2 · [IFRoboEval](https://arxiv.org/abs/2612.38776v1)
- Added · A · L2 · [DexGauge](https://arxiv.org/abs/2612.38303v1)
- Added · A · L2 · [LATCH](https://arxiv.org/abs/2612.38887v1)
- Added · B · L2 · [DreamTamer](https://arxiv.org/abs/2612.39173v1)
- Added · B · L2 · [WAM-Guard](https://arxiv.org/abs/2612.38068v1)
- Added · B · L2 · [MARPLE](https://arxiv.org/abs/2612.39169v1)
- Added · A · L2 · [JevBot](https://arxiv.org/abs/2612.38446v1)
- Added · B · L2 · [Code of Conduct](https://arxiv.org/abs/2612.38342v1)
- Added · B · L2 · [Role-VOI](https://arxiv.org/abs/2612.38641v1)
- Added · B · L2 · [OpenXNav](https://arxiv.org/abs/2612.39195v1)
- Added · B · L2 · [Fast-CogNav](https://arxiv.org/abs/2612.38771v1)
- Added · B · L2 · [SPM-Nav](https://arxiv.org/abs/2612.39390v1)
- Added · B · L2 · [Action-risk halting](https://arxiv.org/abs/2612.38688v1)
- Added · A · L2 · [EndoForge](https://arxiv.org/abs/2610.13376v2)
- Added · B · L2 · [OVOK](https://arxiv.org/abs/2611.32185v3)
- Revised · A · L2 · [KARD](https://arxiv.org/abs/2612.01893v2)
- Revised · A · L3 · [CoSiT](https://arxiv.org/abs/2612.34071v1)
- Revised · B · L2 · [R²SI](https://arxiv.org/abs/2612.11024v2)
- Revised · S · L3 · [RUA-Arena](https://arxiv.org/abs/2612.37516v2)
- Revised · A · L2 · [AgenDexGrasp](https://arxiv.org/abs/2612.37328v2)
- Revised · A · L2 · [BennuFork](https://arxiv.org/abs/2612.07080v2)
- Revised · A · L3 · [Talk2Switch](https://arxiv.org/abs/2612.37610v2)
- Revised · A · L2 · [TreeHarness](https://arxiv.org/abs/2612.34417v2)
- Revised · A · L3 · [World-model RL](https://arxiv.org/abs/2612.35592v2)
- Revised · B · L3 · [DuplexCUA-Bench](https://arxiv.org/abs/2612.32416v2)
- Revised · C · L2 · [ATHENA](https://arxiv.org/abs/2612.27944v2)
- Revised · C · L2 · [NavMoments](https://arxiv.org/abs/2612.25045v2)
- Revised · C · L2 · [RoboRookie](https://arxiv.org/abs/2612.26252v2)
- Revised · C · L2 · [SAFARI](https://arxiv.org/abs/2612.18237v2)
- Revised · C · L2 · [Visual Thought](https://arxiv.org/abs/2612.19032v2)
- Revised · A · L3 · [Anatomy of Embodied Agent Harnesses](https://arxiv.org/abs/2612.33998v1)

### Other resources · 15

- Added · Attached to CoSiT · [CoSiT · physical trials](https://github.com/cyw-3d/CoSiT/blob/92f778913119375b76ea012ac83f6d817b5c6e1d/results/real_robot.csv)
- Added · Attached to Leap OS Preview · [Leap OS · clearance rule](https://github.com/worldleap-ai/Leap-OS-Preview/blob/3d3447b3f69a587eaf79cf39292a7933667f4272/code_policy/hang_mugs/V4R/rdskills/scripts/_hang_mugs_rl4.py#L12-L31)
- Added · Attached to Leap OS Preview · [Leap OS · frozen trials](https://github.com/worldleap-ai/Leap-OS-Preview/blob/3d3447b3f69a587eaf79cf39292a7933667f4272/eval_result/RoboDojo/_summary.md#L27-L50)
- Added · Attached to WorldRUA · [WorldRUA · rehearsal](https://github.com/WURO-AI/WorldRUA/blob/d22db312b518f69ca1be5a09ffdde1f2ad89faa3/rsr/runtime/program.py#L27-L83)
- Added · Attached to Robo-Pi · [Robo-Pi · controller replay](https://github.com/HenryLiu0405/robo-pi/blob/d719bcf0b2660d9ed0d82228364b7603cf4f8501/integrations/embodied/pi_embodied/replay.py#L37-L102)
- Added · Attached to The Harness · [The Harness · revision checks](https://github.com/EvolvingLMMs-Lab/the-harness/blob/b4484be613dc8fe1fd6bf2aec728181b28d4ac6f/packages/eval/harness_eval/self_improve.py#L95-L149)
- Added · Attached to Multivac-RSI · [Multivac · robot test](https://github.com/biuboomc/Multivac-RSI/blob/e6c585ab04a4c3321e4ddf6355fd445abcea2df0/examples/run_configs/spatialrt_robocasa_vla_configured.json#L210-L231)
- Added · Attached to DexGauge · [DexGauge · grip judge](https://github.com/linkerbot-org/DexGauge/blob/a0f79496272cc74291b73b1fc3d7a12893c4bbaa/src/vtla_bench/benchmark/scenes/judge.py#L148-L183)
- Added · Attached to DreamTamer · [DreamTamer · return penalty](https://github.com/robbyant-research/DreamTamer/blob/d32fdeaefe1016066c24186527c8a58e37a982ea/runner/rl/advantage.py#L16-L38)
- Added · Attached to RoboAgentLab · [RoboAgentLab · training export](https://github.com/RoboAgentLab/RoboAgentLab/blob/c98981e8a719a9a012c4275d8db0791fc66374f4/packages/embodied/src/modes/finetuned/sessions_to_sft.ts#L103-L128)
- Added · Attached to RoboAgentLab · [RoboAgentLab · demonstration replay](https://github.com/RoboAgentLab/RoboAgentLab/blob/e5e0fd3f2374f4de7165b43226904101828d2df0/packages/embodied/docs/modules-and-papers.md#L1355-L1368)
- Added · Attached to RUA-Arena · [RUA-Arena · scene registry](https://huggingface.co/datasets/XingwuZhang/RUA-Arena-Assets/blob/48bfb4e7bdfe9b0e7ed1a291c0e7e5b75d32ff9b/e0/all.tsv)
- Added · Attached to HexaShell v4 · [HexaShell · local trials](https://github.com/HexaFuture/HexaShell/blob/aa1475458998e7daaeb26b7675620429404c56f7/docs/robocoliseum_s2_gpt63_no_skills.csv)
- Added · Attached to DexGauge · [DexGauge · three hand models](https://huggingface.co/datasets/luban-arena/DexGaugeDataset/blob/1d4921a78ae6c11d276dd614585c7e056c91e504/manifest.json)
- Added · Attached to Anatomy of Embodied Agent Harnesses · [Embodied Agent Harnesses · evaluation matrix](https://github.com/xiarunyang/awesome-Rua-Harness/blob/2c7da233c823c838f24340b8ebd651eabe9789f4/evaluation.md#L78-L289)
