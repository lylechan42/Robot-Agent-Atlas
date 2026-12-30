# Robot Agent Atlas · Reading list · 2026-12-30

[Research notes](../updates/README.md) · [Decisions](decisions.tsv) · [Review guide](../AGENTS.md)

923 papers and reports · 289 related resources · 0 unrated papers

S 19 · A 61 · B 681 · C 162

16 updates · 0 awaiting review (0 papers)

The shortlist compares studies addressing the same question. B and C remain searchable in the full library.


## Reassessments

0 changed, 18 unchanged, 0 unresolved.

- **RoboCombine** · A → A · RoboCombine exposes control errors given correct switches. The 4B long-task failures leave switching and execution confounded. (2026-12-30 · Triggered by zhu-rua-4b · [§§3.2, 4.2, 5.2–5.3, Tables 2–3, Apps. C.4 and D.1. README lines 285–297 and handoff_eval/hse.py lines 125–207](https://arxiv.org/html/2610.15425v1#S5.T2))
- **DiscoDemo** · A → A · DiscoDemo retains A for varying the diversity objective at 3,000 successes per task. ExpertGen compares teachers trained by different methods and gives a useful contact-specific result without similarly explicit hardware denominators. (2026-12-30 · Triggered by 2603.15956 · [§§3.2–3.4, 4.1–4.5, App. F.1 Tables 7–8](https://arxiv.org/html/2610.32093v1#A6.T7))
- **ZAP** · B → B · ZAP searches from replayed prefixes while Sim-RUA starts with a program. The size difference between ZAP’s two mining pools remains unresolved. Mining changes the quantity and content of training data together. The article clarifies the protocol and reuses the existing study’s results. (2026-12-30 · Triggered by sim-rua zap-training-blog · [§3, §4.5, Table 4](https://arxiv.org/html/2610.35817v3#S4.SS5.p1.1))
- **CaPtain** · B → B · CaPtain removes credit with early stopping intact from a common checkpoint. Sim-RUA counts sign changes. Keep the former for its direct task comparison. (2026-12-30 · Triggered by sim-rua · [§3, §4.1, Fig. 2](https://arxiv.org/html/2610.40799v3#S4.SS1.p1.1))
- **PEAR** · A → A · PEAR changes instructions within a fixed scene and acts directly. Sim-RUA quotes two different PEAR checkpoints with a different interface. PEAR tests new instructions against fixed scene states and a competing policy. The independent 4B report adds a layout swap and a long-task failure at a different interface. Ten trials per task and a direct action interface differ from Sim-RUA. The article clarifies the protocol and reuses the existing study’s results. (2026-12-30 · Triggered by pear-training-blog sim-rua zhu-rua-4b · [§§3–5, Fig. 4b](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1))
- **SimAudit** · A → A · SimAudit retains A because it executes counterexamples and rescores the same rollouts. RoboLab supplies the generation procedure and a static alignment panel. Neither the rendered scenes nor the language judge directly tests false success under intervention. (2026-12-30 · Triggered by 2604.09860 · [§§1, 3.2–3.3, 4.2–4.4, Tables 1–2, Apps. C–E](https://arxiv.org/html/2611.25179v1#S4.T2))
- **RoboUniverse-10K** · B → B · Sim-RUA composes tasks on a subset of RoboUniverse scenes. The original reset, replay and checker audit remains necessary for the full collection. (2026-12-30 · Triggered by sim-rua · [§§2.3, 3.1, 4.1–4.2, Fig. 9, Table 3](https://arxiv.org/html/2611.31002v1#S4.T3.6.1.3))
- **Fast-RUA** · B → B · Keep Fast-RUA’s five hardware tasks and original 50.8%. Use the 52.7% rerun only for the comparison within Sim-RUA. Independent retraining covers eight practice tasks with different initialization and budgets. Its per-attempt changes motivate a diagnostic without revising the original results. Sim-RUA reports 52.7% in a separate rerun of the released checkpoint. The article clarifies the protocol and reuses the existing study’s results. (2026-12-30 · Triggered by fast-rua-9b-exam fast-rua-blog sim-rua · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **Agentic Data Curation** · S → S · Agentic Data Curation repairs the teacher at a student’s first deviation. Sim-RUA shares successful traces without testing such repairs. The original remains the stronger guide. Agentic Data Curation retains S for revising the generator after observing student failures. AnyTask tests a different signal, parallel feedback on the scripted teacher, and records a regression on drawers. Agentic Data Curation retains S for tracing simulated student failures back to teacher code. SimScale supplies a hardware counterexample at fixed trajectory count but changes timing and viewpoint together. It does not test the same student feedback loop. Agentic Data Curation retains S because it tracks student failures back to individual teacher code nodes and changes the generator. SynthDemo-RL tunes the teacher from its own execution failures. It measures coverage before PPO but leaves the benefit of allocating demonstrations by student coverage untested. The same study supplies the figure. The Coffee repair changes several choices at once. The article clarifies the protocol and reuses the existing study’s results. (2026-12-30 · Triggered by 2512.17853 2609.21650 2611.41502 bair-teacher-gap sim-rua · [§§3.2–3.4, 4.2, Tables 2–4, Fig. 4](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1))
- **Cléo** · A → A · Cléo retains A for repeated policy evaluations as its simulator changes. GRID documents why a state interface can fail at deployment but offers no comparable series of task outcomes. (2026-12-30 · Triggered by grid-auto-engineering · [§§3.1–3.4, 4.1, 5, Figs. 6–7, 12–13](https://arxiv.org/html/2612.07934v1#S4.F7.sf2))
- **StED** · S → S · StED branches at the same state with matched interactions. The offline value estimate in Sim-RUA leaves the alternative action untested. (2026-12-30 · Triggered by sim-rua · [§§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1))
- **PyRUA-Coder 1.0** · A → A · PyRUA-Coder fixes 2,048 trajectories and their code while changing annotations. It retains a cleaner comparison of what the student actually reads. PyRUA-Coder retains A for freezing executable code and testing the annotation change on unseen simulators. EVA-RUA isolates data mixtures on the original LIBERO tasks and leaves that transfer comparison open. (2026-12-30 · Triggered by eva-rua sim-rua · [§4.2, Fig. 6, Table 4, §4.3](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1))
- **PRIME** · S → S · PRIME fixes 100 updates with 256 accepted episodes each while varying the environment pool. Sim-RUA changes the task mix and leaves the total sampling cost per arm unclear. Retain PRIME for the scaling decision. (2026-12-30 · Triggered by sim-rua · [§§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1))
- **Datum** · B → B · Datum fills in explanations and commands from privileged state. Sim-RUA writes measured quantities. The interfaces and tasks differ, so retain both designs. (2026-12-30 · Triggered by sim-rua · [§§3, 4.2–4.4, 6, Fig. 7, App. F Table 13](https://arxiv.org/html/2612.35146v1#S4.SS4.p6.1))
- **RUA-Forget** · A → A · RUA-Forget retains A for testing the same 131 histories with an induced slip and an intact grasp. The curriculum changes the training mix and has only development results. (2026-12-30 · Triggered by grasp-recovery-curriculum · [§§2.1–2.4, 4, 6, Tables 1, 10, 22, 37, 43 and Appendix F](https://arxiv.org/html/2612.41181v1#S2.T1))
- **RUA-R1** · A → A · RUA-R1 measures how much of each training source survives filtering. Sim-RUA adds a transfer comparison without matching that evidence on the actual mix. (2026-12-30 · Triggered by sim-rua · [v2 Tables 3, 4 and 13, same-step comparisons and separate three- and four-suite totals](https://arxiv.org/html/2612.41437v2#S5.T4))
- **GoodRUA** · B → B · GoodRUA measures groups sampled and time. Sim-RUA’s early fraction with mixed outcomes comes from a different pool, leaving throughput comparisons open. (2026-12-30 · Triggered by sim-rua · [Tables 1–4, evaluation split, group budgets and step-190 exception](https://arxiv.org/html/2612.44628v1#S4.T3))
- **AirDive** · A → A · AirDive keeps A for forcing alternative responses on the same 40 alarm disagreements. The 9B study exposes a change after training, but each model generates its own set of misses. (2026-12-30 · Triggered by fast-rua-9b-exam · [Technical report pp. 31, 37–38, main paper Fig. 4, report archive replay/layouts.csv, replay/trials.csv and retry/trials.csv](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37))

### Review scope

[Selection rationales in Chinese](../updates/2026-12-30/impact.tsv) · Additional leads are candidates for comparison.

- **Sim-RUA** (sim-rua) · Reviewed 2610.35817, 2610.40799, 2611.18562, 2611.31002, 2612.06021, 2612.06252, 2612.12927, 2612.17172, 2612.33800, 2612.35146, 2612.41437, 2612.44628
  - Additional leads · World-model RL (2612.35592, S), PARIS (2612.34830, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), RoboDojo (2607.04434, B), AgenticRoboRL (2610.28589, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), FlashRobo (2612.36461, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Simple-RUA (simple-rua-rupo, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **He Zhu · 4B RUA** (zhu-rua-4b) · Reviewed 2610.15425, 2611.18562
  - Additional leads · PRIME (2612.33800, S), World-model RL (2612.35592, S), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), RUA-R1 (2612.41437, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), GoodRUA (2612.44628, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Simple-RUA (simple-rua-rupo, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **GRID · Auto Engineering** (grid-auto-engineering) · Reviewed 2612.07934
  - Additional leads · EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **AnyTask** (2512.17853) · Reviewed 2612.06252
  - Additional leads · StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **ExpertGen** (2603.15956) · Reviewed 2610.32093
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **SimScale** (2611.41502) · Reviewed 2612.06252
  - Additional leads · StED (2612.12927, S), FOCUS (2612.29411, S), SimEX (2609.38982, A), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), Sim–real co-training (2604.13645, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), Agentic Real2Sim (2607.19190, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **Fast-RUA · 9B retraining** (fast-rua-9b-exam) · Reviewed 2612.06021, airdive-look-again
  - Additional leads · PRIME (2612.33800, S), World-model RL (2612.35592, S), PEAR (2611.18562, A), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), RUA-R1 (2612.41437, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), GoodRUA (2612.44628, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Simple-RUA (simple-rua-rupo, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **Stable grasp curriculum** (grasp-recovery-curriculum) · Reviewed 2612.41181
  - Additional leads · PRIME (2612.33800, S), World-model RL (2612.35592, S), PEAR (2611.18562, A), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), RUA-R1 (2612.41437, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), GoodRUA (2612.44628, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Simple-RUA (simple-rua-rupo, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **EVA-RUA** (eva-rua) · Reviewed 2612.17172
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), AMP1 (2611.09892, A), PEAR (2611.18562, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), OpenRUA (2610.02459, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), RoboArchitect (2610.42141, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), ForceHarness (2611.21099, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), Reasoning on Call (2611.26341, B), AgentRoboCritic (2611.26613, B), PICKER (2611.30099, B), ACAP (2611.31205, B), RoboHarness-RL (2611.32016, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Fast-RUA (2612.06021, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), SpecRUA (2612.14929, B), Unified-RUA (2612.16356, B), Lento 1.0 (2612.18627, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), Native control (2612.22941, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), Uni-Robot-Agent (2611.01560, C), JustRUA (2611.16009, C), Next-Manip (2611.32533, C), Neso (2612.02557, C), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **SynthDemo-RL** (2609.21650) · Reviewed 2612.06252
  - Additional leads · StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), Physical Agency (2607.21725, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **RoboLab** (2604.09860) · Reviewed 2611.25179
  - Additional leads · RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), Soft-body Real2Sim-Eval (2511.04665, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **BAIR · Teacher gap** (bair-teacher-gap) · Reviewed 2612.06252
- **ZAP · Training** (zap-training-blog) · Reviewed 2610.35817
- **RAI · Simulation data** (rai-simulation-data) · Reviewed none
- **Fast-RUA · Transfer** (fast-rua-blog) · Reviewed 2612.06021
- **PEAR · Transfer** (pear-training-blog) · Reviewed 2611.18562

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

### [Litchi](https://arxiv.org/pdf/2612.38163v2#page=11) · S · L2

Agents can extend the physics available to later tasks. Requiring both human and model approval of the rendered interaction changes when development can stop.

- **How can agents extend a simulator and test their changes?** Litchi changes solver capability and measures time to acceptance across 18 pairs. USDCraft v2 edits asset generation. The solver reuse question merits its own place. (Compare · USDCraft v2)
- **Evidence** Across successive groups of 25 tasks, 17, 8 and 6 introduced a solver. The revised six-task study reports 23.1% less time to an accepted simulation. Frozen policies still passed 30/30 lemon, 19/20 cucumber and 8/10 box trials on hardware.
- **Compare** RoboSimReady (2612.00957)
- **Limits** Task order follows integration history. The new timing result replaces the seven-task 5.2% comparison. Both task selection and acceptance changed. LitchiCore reports the same experiment.
- **Source location** v2 §6, Fig. 10, pp. 11–12. LitchiCore v2 §6.3 Table 3
- **Next check** Keep the same tasks and simulator revisions, vary access to the acceptance checks and test the result on new contact conditions.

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

### [TwinTrial](https://arxiv.org/html/2612.26425v2#S4.T3) · S · L3

A simulator that rejects most successful actions can misdirect debugging even when it gets average policy rankings right.

- **Which simulation errors change decisions?** TwinTrial checks each of 419 hardware outcomes and exposes missed successes. AsyncRoboSim measures policy order, which can hide trial-level errors. (Compare · AsyncRoboSim)
- **Evidence** Across seven Franka tasks and three policies, all five closed-loop evaluators agreed with hardware on 199–219 of 419 trials. Ego-100k matched 219, missing 175 of 247 successes and accepting 25 of 172 failures. Repeated hardware verdicts agreed in 90/126 within-layout pairs.
- **Compare** Narcissus (2612.26114)
- **Limits** The repeat comparison uses 84 trials and overlapping pairs. Model and video judge act together. Only 247 trials succeeded by 30 seconds, compared with 278 at any time.
- **Source location** v2 §§3.3, 4.1–4.2, Table 3, Code and Data Availability. Franka419 metadata and five closed-loop verdict files
- **Next check** Use the same deadline for both verdicts and compare which proposed controller edits each evaluator would keep on fresh hardware starts.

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

### [RUA-RSI](https://arxiv.org/html/2612.43061v1#A7.T6) · S · L3

The balanced comparison measures live occupancy separately from preparation. The LIBERO sequence tests which code remains useful later.

- **When does practice transfer to new tasks or hardware?** ASPIRE tests a growing repair library. RUA-RSI adds 420 paired bimanual layouts with live times and a separate 540-layout test of executable reuse. (Compare · ASPIRE)
- **Evidence** Across 420 paired RoboDojo layouts, Opus 5.5 solved 111 online and 147 with rehearsal. Rehearsal gained 63 and lost 27. Mean live time fell from 8.4 to 6.3 minutes. On 540 separate LIBERO layouts, carrying runnable plans and world recipes from a fixed initial harness raised 83.9% to 86.7%.
- **Compare** RUA-Arena (rua-arena)
- **Limits** Both sides had 40 live minutes. Rehearsal added up to 60 minutes in a self-built MuJoCo scene. The balanced set uses the first ten layouts both methods finished on each task. Table 5 uses an earlier 285 runs.
- **Source location** Appendix G, first ten jointly completed layouts per task, Tables 4, 5, A2, A4 and A6
- **Next check** Compare equal total minutes and equal live minutes separately. Freeze initial states before scheduling and count unfinished layouts.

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

### [RUA-R1](https://arxiv.org/html/2612.41437v2#S5.T4) · A · L3

More simulator families can consume more of the effective batch without improving transfer at equal steps. Publish the sample mix after filtering.

- **How does simulation shape what the model learns?** RUA-R1 now compares three mixtures at 65 updates. Their filtered shares and transfer results separate. PRIME holds budget fixed while varying procedural diversity without testing this filter. (Compare · PRIME)
- **Evidence** After 65 updates using one, two or five simulators, the LIBERO share of retained batches was 100%, 63.8% and 36.9%. Success over the 780 LIBERO-PRO trials was 74.4%, 75.8% and 73.2% respectively. Five simulators reached 78.8% at step 130.
- **Compare** PEAR (2611.18562)
- **Limits** Version 2 replaces the earlier breakdown. Table 4 restricts PRO to the three shared suites, 590 trials. The full four-suite rates are in Table 13. Embodiment, tasks and sampling vary with the stack.
- **Source location** v2 Tables 3, 4 and 13, same-step comparisons and separate three- and four-suite totals
- **Next check** Hold both total updates and target-domain examples fixed before adding a new simulator.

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

### [S²Ctrl](https://arxiv.org/html/2612.45130v1#A2.T2) · A · L3

A nonblocking controller can consume stale advice. Record when the suggestion arrived and which phase could still use it.

- **When should the agent intervene?** Smoke Before Fire counts intervention gains and losses. S²Ctrl also varies arrival with fixed anchors and reports separate live calls to locate missed opportunities. (Compare · Smoke Before Fire)
- **Evidence** On 240 matched Position and Task starts the frozen controller solved 113. Releasing fixed 27B anchors at step 15 solved 133. Live 27B solved 120 and live 9B solved 127. Of 156 eligible calls, 7.69% and 100% arrived by step 30 respectively.
- **Compare** Judgment-in-the-Loop (2611.30188)
- **Limits** The larger 10,000-pair test fixes delivery. The live models differ as well as their latency. A controlled 800-pair sweep holds anchors fixed, dropping from 52.63% at step 15 to 49.25% at step 100.
- **Source location** Tables 2, 3, B.2 and §4.5, controlled deliveries versus live serving
- **Next check** Replay the same answers under the measured arrival distribution and compare with repeated live calls.

## This update

Counts include added and revised nodes. A paper and its attached resources share one grade.

### Papers · 11

- Added · B · L2 · [Sim-RUA](https://henrymaoye.github.io/sim-rua/#results)
- Added · B · L2 · [He Zhu · 4B RUA](https://zhuchichi56.github.io/blog/intro-to-rua-part-1/#case-shortcut)
- Added · B · L2 · [GRID · Auto Engineering](https://www.generalrobotics.company/post/introducing-auto-engineering-for-robotics)
- Added · B · L2 · [AnyTask](https://arxiv.org/abs/2512.17853v3)
- Added · B · L2 · [ExpertGen](https://arxiv.org/abs/2603.15956v4)
- Added · B · L2 · [SimScale](https://arxiv.org/abs/2611.41502v1)
- Added · B · L3 · [Fast-RUA · 9B retraining](https://github.com/xxtentionTT/fast-rua-sft-rl/blob/e48e147abc7af567eab4ad7334ffc07ea37e6c68/README_EN.md#L123-L155)
- Added · B · L3 · [Stable grasp curriculum](https://github.com/Znic11/robot-use-agent/blob/48b5200d160b0f43fa5735c267921e8a2cc6cd72/RESULTS.md#L57-L67)
- Added · B · L2 · [EVA-RUA](https://raw.githubusercontent.com/eva-rua/eva-rua.github.io/0acdf28dfb3b119c123ead52ff6a4772779731bd/paper.pdf#page=14)
- Added · B · L3 · [SynthDemo-RL](https://arxiv.org/abs/2609.21650v1)
- Added · B · L3 · [RoboLab](https://arxiv.org/abs/2604.09860v4)

### Other resources · 5

- Added · Attached to Agentic Data Curation · [BAIR · Teacher gap](https://bairblog.github.io/2026/12/06/agentic-data-curation/#the-gap-lies-in-the-data)
- Added · Attached to ZAP · [ZAP · Training](https://zero-real.github.io/#training)
- Added · Attached to AnyTask · [RAI · Simulation data](https://rai-inst.com/resources/blog/scaling-simulation-data-generation/)
- Added · Attached to Fast-RUA · [Fast-RUA · Transfer](https://roboterax.github.io/Fast-RUA/#robolab)
- Added · Attached to PEAR · [PEAR · Transfer](https://mit-han-lab.github.io/pear-blog/#tab-A4)
