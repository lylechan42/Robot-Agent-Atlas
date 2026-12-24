# Robot Agent Atlas · Reading list · 2026-12-25

[Research notes](../updates/README.md) · [Decisions](decisions.tsv) · [Review guide](../AGENTS.md)

705 papers and reports · 266 related resources · 0 unrated papers

S 34 · A 171 · B 271 · C 229

49 updates · 0 awaiting review (0 papers)

- S exceeds the suggested reading budget by 14. Check for overlapping work.
- A exceeds the suggested reading budget by 111. Check for overlapping work.
- B exceeds the suggested reading budget by 121. Check for overlapping work.

## Reassessments

0 changed, 25 unchanged, 0 unresolved.

- **RoboClaw** · B → B · Automatic resets expand collection. They leave the visibility of operator cues unresolved. (2026-12-25 · Triggered by 2611.22388 · [§§3.2, 4.2, 4.4, Tables 2–3](https://arxiv.org/html/2603.11558v3#S3.T3.2.2))
- **CaP-X** · B → B · CaP-X tests rewards for code policies. The diversity study changes expert generation without retesting that interface. (2026-12-25 · Triggered by 2610.32093 · [§§2.1, 5, Table 4](https://arxiv.org/html/2603.22435v2#S5.T4.6.1.4))
- **Astra trials** · B → B · The early RoboDojo baseline uses different tasks from the video ablations and remains a historical comparator. (2026-12-25 · Triggered by 2612.08887 · [§§3–4, Table 1, §7](https://arxiv.org/html/2609.24170v3#S7.p1.1))
- **DexAgent** · C → C · Human2Sim also retargets video. Single runs cannot resolve the contribution of the tool library across DexAgent tasks. (2026-12-25 · Triggered by human2sim-persim · [§§III-A, III-E, V-B, VI, Tables III–IV](https://arxiv.org/html/2609.35318v2#S4.T4.4.1.4))
- **PneuTac** · B → B · PneuTac compares tactile augmentation at matched counts. Larger bag-lift pools and altered loads do not isolate tactile rendering. (2026-12-25 · Triggered by 2609.19600 2612.32913 · [§§III-C, IV-C, V-B–C, Fig. 2, Table III](https://arxiv.org/html/2609.38418v1#S5.T3))
- **EmbodiedSmith** · B → B · Under a fixed demonstration budget, changing layout mix helps randomized layouts and hurts simple ones. FOCUS leaves the coverage of difficult layouts after filtering unresolved. CAST adds target labels to coverage. It cannot isolate the effect of the layout mix. (2026-12-25 · Triggered by 2506.19121 2603.11634 2607.06442 2610.38221 2611.05368 2612.01738 2612.29411 focus-task-results · [§§4.2–4.3, Tables 3–4](https://arxiv.org/html/2610.07969v1#S4.T4))
- **PyRUA-DataFarm** · A → A · Matched counts help isolate rendering. AutoRSR scales volume and CAST adds target replay costs. (2026-12-25 · Triggered by 2610.20336 2612.01738 · [§§4.3–4.6, 5, 6.1–6.2, Fig. 4, Table 4](https://arxiv.org/html/2611.05320v1#S6.SS1.p1.1))
- **RoboUniverse-10K** · S → S · Reset and scoring audits across a video-derived task bank retain value. Five sequential edits do not establish reliability across scenes. (2026-12-25 · Triggered by human2sim-persim · [§§2.3, 3.1, 4.1–4.2, Fig. 9, Table 3](https://arxiv.org/html/2611.31002v1#S4.T3.6.1.3))
- **Harness²** · S → S · Representation alignment, active observation and offline errors lack a common handoff test. The staged student replacements retain their value. (2026-12-25 · Triggered by 2611.12251 2612.19325 2612.19612 2612.31631 rail-align · [§§3.3–3.4, p.9 Table 4](https://arxiv.org/pdf/2611.41846v2#page=9))
- **ORCAs** · A → A · Frozen programs expose production costs. The diverse expert study fixes accepted counts but leaves generation time unmatched. (2026-12-25 · Triggered by 2607.06442 2610.20336 2610.32093 2611.26046 · [§§III-B–E, IV-D, V, Table III](https://arxiv.org/html/2612.00846v1#S4.SS4.p2.1))
- **Agentic Data Curation** · S → S · Student failures can guide edits to a demonstration generator. FOCUS selects from a fixed pool. It leaves open how much of the gain from generator edits comes from training changes or repeated access to held-out scores. New selectors and repairs leave program edits, compute and repeated holdout feedback intertwined. (2026-12-25 · Triggered by 2503.03707 2505.09603 2610.38221 2611.05368 2611.30099 2612.29411 2612.32777 curaeval-stats · [§§3.2–3.4, 4.2, Tables 2–4, Fig. 4](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1))
- **Code as DAgger** · A → A · Executable correction code and repaired suffixes teach recovery differently. The paired physical stacking evaluation remains informative. (2026-12-25 · Triggered by 2612.13296 2612.27871 2612.32777 · [§§3.2–3.4, 4.3, 4.6, Tables 2–3](https://arxiv.org/html/2612.10332v1#S4.T3))
- **StED** · S → S · FourSight counts expert calls. StED matches simulator interactions, preserving the comparison of supervision per interaction. (2026-12-25 · Triggered by 2612.13296 2612.25992 · [§§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1))
- **CoEvoDAgger** · A → A · Suffix repair and denoising targets leave the explicit handback to the student untested. (2026-12-25 · Triggered by 2610.02339 2612.25992 2612.27871 2612.32777 · [§§III-B–E, IV-B, V, Table II](https://arxiv.org/html/2612.13474v1#S3.T2.8.1.3))
- **Emelia** · A → A · Cross-engine differences test process screening beyond what pixel or state replay can establish. (2026-12-25 · Triggered by 2609.19600 2611.12251 2612.08489 2612.38769 · [§§III-A, IV-A–D, Tables I–II, Fig. 5](https://arxiv.org/html/2612.16207v1#S4.SS2.p1.1))
- **Bimanual costs** · C → C · Retiming tests coordination constraints. It does not settle the robustness of learned symbolic costs across budgets. (2026-12-25 · Triggered by 2610.26507 · [§§II-B, III-C–D, Figs. 2–3, Table IV](https://arxiv.org/html/2612.18632v1#S3.SS4.p1.1))
- **Thinker-RSI** · C → C · Thinker-RSI flags abrupt joint commands for review. A downstream test of observability filtering cannot establish the value of that separate motion check. Mixed failures narrow the interpretation of smoothness scores. The effect of the joint-motion gate alone remains unknown. (2026-12-25 · Triggered by 2604.23000 2606.05588 2606.10229 2610.17427 2611.35578 2612.29411 libero-filter-check smoothness-seeds · [v4 §§3.3.2, 4.2, Eqs. 5–7, Table 2](https://arxiv.org/html/2612.18668v4#S3.SS3.SSS2.Px1.p1.2))
- **Planner context** · S → S · Label repair and missing videos affect behavior. Training on actual planner requests still tests a separate distribution shift. (2026-12-25 · Triggered by 2608.07895 2612.08887 · [§§4–5, Tables 3, 4a, 36](https://arxiv.org/pdf/2612.23105v1#page=12))
- **INVAR** · A → A · Paired rendering supports both invariance and sensitive-window selection. Simulated window tests leave physical encoder transfer open. (2026-12-25 · Triggered by 2607.27261 2612.38769 · [§§3–5, Tables 1, 5–7, 13, Appendices A and B.2](https://arxiv.org/html/2612.23888v1#S4.T1))
- **ExecWorld** · A → A · The gap between saved and executed tasks reinforces functional checks. The matched feedback ablation still isolates what static inspection misses. (2026-12-25 · Triggered by 2611.26046 · [§§2–4, Tables 1–3](https://arxiv.org/html/2612.31059v1#S4.T3))
- **CodeMotion** · A → A · CodeMotion makes phase changes visible during generation. FOCUS screens existing trajectories and cannot isolate the effect of the concurrent contact changes in CodeMotion. Stall removal and arm retiming support checking phase transitions. Neither disentangles the original change in contact handling. (2026-12-25 · Triggered by 2502.08623 2503.03707 2604.23000 2606.15587 2610.26507 2611.22388 2612.10781 2612.19612 2612.29411 · [§§3.2–3.3, 4–5, Tables 1–2](https://arxiv.org/html/2612.32134v1#S5.SS2.p1.1))
- **Demo2Eval** · S → S · Demonstration pauses and time advancing during inference are distinct. Paired simulation and hardware timing retains its value. (2026-12-25 · Triggered by 2612.01738 2612.10781 · [§§III-C, IV-C–D, Tables III–IV](https://arxiv.org/html/2612.33436v1#S4.T4))
- **Demonstration repair** · A → A · The matched comparison of 531 demonstrations still tests repair against removal. Visibility of action cues cannot establish physical robustness to perturbations. State checks, relabeling and local rewriting address additional defects. Matched physical repair still tests the value of retaining hard states. (2026-12-25 · Triggered by 2506.19121 2603.09056 2606.10229 2610.02339 2610.38221 2612.08489 2612.10781 2612.29411 2612.32777 focus-task-results push2d-quality push2d-seeds · [§§5.4–5.6, Tables 3–4, Figs. 5–6](https://arxiv.org/html/2612.36489v1#S5.SS6.SSS0.Px1.p2.1))
- **WorldRUA** · S → S · PFO measures outcomes of rejected replays. WorldRUA studies when a running program should stop to look again. (2026-12-25 · Triggered by 2612.29549 · [§§3.2–3.5, 4.2–4.3, Tables 2–3, Apps C, E–F. Runtime program.py 27–83](https://arxiv.org/html/2612.38306v1#S4.T2))
- **LATCH** · A → A · Load coverage and slower demonstrations aid recovery but do not isolate masking failed actions while retaining their observations. (2026-12-25 · Triggered by 2606.15587 2612.32913 · [§§III-C3, IV-B2, IV-C2, V, Fig. 7, Table III](https://arxiv.org/html/2612.38887v1#S4.F7))

### Review scope

[Selection rationales in Chinese](../updates/2026-12-25/impact.tsv) · Additional leads are candidates for comparison.

- **FOCUS** (2612.29411) · Reviewed 2610.07969, 2612.06252, 2612.18668, 2612.32134, 2612.36489
  - Additional leads · StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **FOCUS · per-task success rates** (focus-task-results) · Reviewed 2610.07969, 2612.36489
- **Human2Sim · Persim Labs** (human2sim-persim) · Reviewed 2609.35318, 2611.31002
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **AgenticTask** (2611.26046) · Reviewed 2612.00846, 2612.31059
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **AutoRSR** (2610.20336) · Reviewed 2611.05320, 2612.00846
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), OmniAct (2611.33158, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **WorldContact** (2609.19600) · Reviewed 2609.38418, 2612.16207
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **MMPF** (2608.07895) · Reviewed 2612.23105
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **NEEDLEWORK** (2610.02339) · Reviewed 2612.13474, 2612.36489
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CTR** (2610.26507) · Reviewed 2612.18632, 2612.32134
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Robot epiplexity** (2612.31631) · Reviewed 2611.41846
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Targeted Trajectory Repair** (2612.32777) · Reviewed 2612.06252, 2612.10332, 2612.13474, 2612.36489
  - Additional leads · StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **STAIR** (2606.15587) · Reviewed 2612.32134, 2612.38887
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **PVD** (2612.27871) · Reviewed 2612.10332, 2612.13474
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Phase-Frame-Object** (2612.29549) · Reviewed 2612.38306
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **DemoShift-Bench** (2612.08887) · Reviewed 2609.24170, 2612.23105
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **ReCycle** (2612.38769) · Reviewed 2612.16207, 2612.23888
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **The Illusion of Success** (2612.10781) · Reviewed 2612.32134, 2612.33436, 2612.36489
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Hidden Variables in Robot Data** (2611.22388) · Reviewed 2603.11558, 2612.32134
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **RAIL** (2611.12251) · Reviewed 2611.41846, 2612.16207
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **POGD** (2612.19612) · Reviewed 2611.41846, 2612.32134
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CAST** (2612.01738) · Reviewed 2610.07969, 2611.05320, 2612.33436
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Replay Consistency** (2612.08489) · Reviewed 2612.16207, 2612.36489
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **DiscoDemo** (2610.32093) · Reviewed 2603.22435, 2612.00846
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CFNBC** (2607.27261) · Reviewed 2612.23888
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Hidden force regimes** (2612.32913) · Reviewed 2609.38418, 2612.38887
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **GUILD** (2611.05368) · Reviewed 2610.07969, 2612.06252
  - Additional leads · StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **FourSight** (2612.25992) · Reviewed 2612.12927, 2612.13474
  - Additional leads · Agentic Data Curation (2612.06252, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **ADAPT** (2612.13296) · Reviewed 2612.10332, 2612.12927
  - Additional leads · Agentic Data Curation (2612.06252, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **DemInf** (2502.08623) · Reviewed 2612.32134
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Demo-SCORE** (2503.03707) · Reviewed 2612.06252, 2612.32134
  - Additional leads · StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CUPID** (2506.19121) · Reviewed 2610.07969, 2612.36489
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **DataMIL** (2505.09603) · Reviewed 2612.06252
  - Additional leads · StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **PICKER** (2611.30099) · Reviewed 2612.06252
  - Additional leads · StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Quality over Quantity** (2603.09056) · Reviewed 2612.36489
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CuraEval** (2610.38221) · Reviewed 2610.07969, 2612.06252, 2612.36489
  - Additional leads · StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Structural defect audit** (2606.05588) · Reviewed 2612.18668
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Curation metric audit** (2606.10229) · Reviewed 2612.18668, 2612.36489
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **RINSE** (2604.23000) · Reviewed 2612.18668, 2612.32134
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Smoothness audit** (2610.17427) · Reviewed 2612.18668
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Push2D quality study** (push2d-quality) · Reviewed 2612.36489
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Beyond Success** (2611.35578) · Reviewed 2612.18668
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **SIEVE** (2607.06442) · Reviewed 2610.07969, 2612.00846
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Offline observability diagnostics** (2612.19325) · Reviewed 2611.41846
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **FAKTUAL** (2603.11634) · Reviewed 2610.07969
  - Additional leads · Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **LIBERO · filter and seed results** (libero-filter-check) · Reviewed 2612.18668
- **Smoothness audit · seed scores** (smoothness-seeds) · Reviewed 2612.18668
- **Push2D · controlled corruptions** (push2d-seeds) · Reviewed 2612.36489
- **CuraEval · comparison script** (curaeval-stats) · Reviewed 2612.06252
- **RAIL · encoder gradient control** (rail-align) · Reviewed 2611.41846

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

### [Demo-SCORE](https://arxiv.org/html/2503.03707v2#S5.T3) · A · L2

Learn which successful expert behaviors suit the student by scoring its own trial outcomes.

- **Evidence** All scripted ALOHA insertion examples succeed, but some grasps obscure the camera. With 100 rollouts at each of four ACT checkpoints to train the filter, the mean over mixtures rose from 58.9% to 90.8%. Ten per checkpoint yielded 87.7%.
- **Compare** FOCUS (2612.29411)
- **Limits** The simulator reports the best of repeated 256-episode evaluations. Complete failure gives the binary scorer no positives.
- **Source location** §§IV, V-A–D, Tables I and III, Apps. A-A, A-F
- **Next check** Freeze the checkpoint rule and compare binary and progress labels at equal rollout cost.

### [CUPID](https://arxiv.org/html/2506.19121v2#S6.SS2) · A · L2

Trial outcomes can reveal strategies that vary more yet handle hidden physical changes at deployment.

- **Evidence** TuckBox contains 80 pushes and 40 pick-then-push examples. Under a hidden center-of-mass shift, baseline success was zero and the two curation settings reached 84–88%. Influence estimation and final testing used 25 physical trials each.
- **Compare** DemInf (2502.08623)
- **Limits** Filtering and addition start from different subsets. The observed shift determines the scores and interactions between examples remain unresolved.
- **Source location** §5, §§6.1–6.3, Fig. 4b, §§7.2 and 9, App. B.3
- **Next check** Test selected grasps under another mass shift at equal counts.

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

### [NEEDLEWORK](https://arxiv.org/html/2610.02339v2#S4.F12) · A · L2

A short inverse-dynamics bridge with a reachability check can salvage useful parts of inefficient or failed episodes.

- **Evidence** At matched bridge counts per stage, Transport reached 53.2% with verification versus 20.4% without it. In separate physical tests of folding and dish racking, 50 trials each, the full method beat the strongest baseline by 24 and 18 points.
- **Compare** Demonstration repair (2612.36489)
- **Limits** Simulation uses best checkpoints on repeated starts. Hardware tests compare whole methods. Long contacts can exceed the short bridge horizon.
- **Source location** §§3.2–3.4, 4.1–4.6, Figs. 4, 7, 12, App. A.2
- **Next check** Use fresh test starts and score dropped grasps separately from pose errors.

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

### [CTR](https://arxiv.org/html/2610.26507v3#S5.T1) · A · L2

Vary the timing of independent arm motions while preserving the prerequisites for each coordinated step.

- **Evidence** Across six starting phases, π₀.₅ rose from 42.1% to 74.7% on simulated cabinet placement and from 77.8% to 92.3% on physical letter sorting. Without timing constraints, 41 of 50 generated demonstrations attempted insertion too early.
- **Compare** CodeMotion (2612.32134)
- **Limits** Humans specified task constraints and reviewed the agent's programs. Four of 363 original hardware recordings needed manual correction.
- **Source location** §§4.1–4.3, 5.2–5.5, Tables 1–5, Apps. F–G, Tables 13–14
- **Next check** Isolate automated segmentation, human constraints and image composition on new tasks.

### [DiscoDemo](https://arxiv.org/html/2610.32093v1#A6.T7) · A · L2

Encourage distinct successful solutions during expert training and test their value at fixed demonstration count.

- **Evidence** With 3,000 successes per task and the same π₀.₅-DROID student recipe, the P-RFCL control without the diversity objective scored 31/80 across four FR3 tasks versus 62/80 with it, 20 trials per task.
- **Compare** ORCAs (2612.00846)
- **Limits** Hardware uses the first preselected training seed. Expert generation needs privileged state, resets and explicit success checks.
- **Source location** §§3.2–3.4, 4.1–4.5, App. F.1 Tables 7–8
- **Next check** Match retained counts and generation time across seeds and contact tasks.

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

### [GUILD](https://arxiv.org/html/2611.05368v1#S5.F3) · A · L2

Use target demonstrations to estimate which related tasks merit the next collection budget.

- **Evidence** In the open physical setting, teleoperators collect the proposed data. Octo trains for 25k steps on equal target and auxiliary shares. At 20 fixed starts per task, Figure 3 implies 56/80 for GUILD and 37/80 for VLM-Uniform.
- **Compare** Agentic Data Curation (2612.06252)
- **Limits** Each task needs 15–50 target demonstrations. Scoring adds compute and physical collection still needs people.
- **Source location** §§4.1–4.2, 5.1, Fig. 3, Apps. B.2 and E
- **Next check** Include scoring time when comparing simulated generation and human collection.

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

### [Hidden Variables in Robot Data](https://arxiv.org/html/2611.22388v1#S4.T6) · A · L2

A demonstrator can share the camera feed yet know the target location in advance. Looking first exposes the cue for arm choice.

- **Evidence** In 30 hardware trials per π₀.₅ protocol, direct sight, a camera feed with prior knowledge and explicit search yielded correct arm choices of 50%, 53% and 100%. Full pick-and-place reached 33%, 40% and 60%.
- **Compare** FOCUS (2612.29411)
- **Limits** This comparison covers 90 trials. A correct arm choice still leaves execution failures.
- **Source location** §4.1, Fig. 12, Table 6
- **Next check** Blind the operator to target location and measure search time alongside completion.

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

### [Replay Consistency](https://arxiv.org/html/2612.08489v1#S5.F3) · A · L2

Replay inferred actions in short windows with learned forward dynamics. Check the predicted robot state against the video.

- **Evidence** Across three RoboCasa365 tasks with 20 demonstrations each and 50 tests per seed for five seeds, success averaged 51% with original data, 41% with all 50 synthetic additions, 67% with 25 selected by state replay and 41% with pixel checks.
- **Compare** Demonstration repair (2612.36489)
- **Limits** Generation uses the test object positions. Robot-state consistency can miss object physics and instruction errors.
- **Source location** §§4.1–4.2, 5.1–5.4, 6, Figs. 3 and 6
- **Next check** Audit actions, contacts and intent separately on new object positions.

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

### [The Illusion of Success](https://arxiv.org/html/2612.10781v1#S4.T1) · A · L2

A long stationary segment can teach a policy to keep waiting even when two demonstrations have equal duration.

- **Evidence** On LIBERO-Goal with π₀.₅ under Std500, uniformly slowing to twice the duration gave 46.2%, inserting stalls gave 4.4% and trimming them gave 57.8%. The separate FR3 test with GR00T N1.7 went from 7/40 to 16/40.
- **Compare** CodeMotion (2612.32134)
- **Limits** The hardware arm tests stall trimming only. Some tasks require intentional waiting.
- **Source location** §§IV-A, V-A, V-D, Tables I–III
- **Next check** Separate waits for external events from unintended stalls at a fixed execution horizon.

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

### [POGD](https://arxiv.org/html/2612.19612v1#S4.T3) · A · L2

A privileged teacher can train the student to move its wrist camera before manipulating an occluded object.

- **Evidence** Across four RoboTwin scenarios with 1,400 scripted and agent demonstrations, π₀.₅ scored 24.5%, a nonprivileged teacher 33% and POGD 42.25%. In 40 physical trials per task, deep-container and out-of-view success rose from 25/27.5% to 55/50%.
- **Compare** FOCUS (2612.29411)
- **Limits** Physical training uses manually marked observation times and privileged images. Deployment relies on wrist views.
- **Source location** §§3–4, Tables 1, 3–4, §7.5
- **Next check** Compare active viewing with dropping occluded examples at a fixed time budget.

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

### [FourSight](https://arxiv.org/html/2612.25992v1#S4.T3) · A · L2

Branch from student states to compare alternate policy seeds, inference noise and expert takeover.

- **Evidence** On 1,000 held-out PegInsertionSide starts, the loop reached 84.4% versus 72.6% for random states at 1,130 expert calls. The bias-only loop reached 88.9% with 1,120 calls.
- **Compare** CoEvoDAgger (2612.13474)
- **Limits** On 14 LIBERO tasks the same-budget gain of 1.5 points had an interval spanning zero. Expert counts omit branching compute.
- **Source location** §§2–4.4, Tables 1–3, App. D Table 5
- **Next check** Compare the full and bias-only loops at equal total rollout cost.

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

### [MMPF](https://arxiv.org/html/2608.07895v1#S4.T7) · A · L3

Correcting an instruction can preserve useful actions that a trajectory filter would discard.

- **Evidence** With 30% uniform label noise injected into 1,260 Table trajectories, multimodal neighbors and class prototypes flag mismatches. Across four physical primitives with 20 trials each, unfiltered, removed and relabeled data gave 59, 63 and 72 successes. Placement alone gave 10, 8 and 13.
- **Compare** Planner context (2612.23105)
- **Limits** These reconstructed totals pool primitives. They do not measure whole tasks or free-form errors in naturally occurring instructions.
- **Source location** §§III, IV-A–B, D–G, Tables III–IV and VII, §V
- **Next check** Compare removal and repair on natural errors and unseen phrasings.

### [SmolVLA deployment](https://arxiv.org/html/2609.14146v2#S3.T5) · A · L3

A fixed language width can truncate instructions. Tail latency and aggregate action similarity can miss task-specific regressions.

- **Evidence** On an RTX 2060 with SmolVLA and ONNX held fixed, raising language width from 16 to 24 lifted Spatial success from 41% to 75% and Object from 89% to 90% in 100 episodes per suite. A separate uniform ONNX bench measured p99 of 583.6 versus 587.7 ms.
- **Compare** Unisis (2612.34431)
- **Limits** One seed. A separate 300-pair comparison per suite on the same control loop gave 56.7% for PyTorch and 33% for width-16 ONNX on Spatial. Both nominal low-precision exports were identical FP32 graphs.
- **Source location** §§II–IV, Tables II–VI
- **Next check** Compare tokens, masks and truncation by task, then match reset state and noise across closed-loop runs.

### [Smoothness audit](https://arxiv.org/html/2610.17427v1#S5.T3) · A · L3

Ranking operator skill and detecting task completion require different evidence.

- **Evidence** Only 716 of 3,900 equal-length Can/mg trajectories succeeded. With 1,950 retained and best of eight evaluations per GMM-BC seed, ten-seed means from the release were 24% TED, 33.2% SAL and 36% and 38% for two random halves.
- **Compare** RINSE (2604.23000)
- **Limits** Failures are present and TED was reimplemented. RINSE assumes successes. The released nocuration column is another half sample.
- **Source location** §§4–5, Tables 3–5, train_results_all.csv
- **Next check** Toggle the success gate within one pool at a fixed checkpoint.

### [CuraEval](https://arxiv.org/html/2610.38221v1#S4.SS5) · A · L3

Checkpoint selection and evaluation rules can change whether the same training runs favor curation.

- **Evidence** On Square, a state-based diffusion policy kept the shortest 75%. Across the same three training seeds, full and selected scored 76.7% and 86.7%. Rechecking the final checkpoint over 200 episodes with shared evaluation seeds gave 80.5% and 79.5%.
- **Compare** CUPID (2506.19121)
- **Limits** Three settings change together. L3 covers the evaluation scripts, not raw seed results. A nonsignificant difference after correction does not establish equivalence.
- **Source location** §§3.2, 4.1–4.5, Table 1, §5, re-evaluation and comparison scripts
- **Next check** Vary one evaluation choice at a time and retain both random and full baselines.

### [VLALagBench](https://arxiv.org/html/2611.03103v2#S4.SS3.p4.1) · A · L3

Separates idle time from the age of the observation used for an action, extending RUABench’s real-time comparison.

- **Evidence** In 20 Hz LIBERO simulation with a plate moving at 0.125 m/s, frozen π₀.₅ succeeded in 51.5% of set-downs with zero delay and synchronous updates every five steps. Continuous asynchronous updates every step reached 70.0% despite 50 ms of delay. Each condition had 200 episodes.
- **Compare** RUABench (2612.25287)
- **Limits** Update frequency changed too. The success rates use injected latency with openpi JAX. Table 6 measures FlashRT timing separately.
- **Source location** §§3.5–3.6, 4.1–4.4, Fig. 8b, App. D Table 6
- **Next check** Hold the policy, target motion and starts fixed. Vary waiting time and observation age independently and score failures by phase.

### [RAIL](https://arxiv.org/html/2611.12251v1#S5.T2) · A · L3

Align teacher and student representations for the same state. Stop policy gradients from encoding privileged cues in the shared representation.

- **Evidence** In CollectHealth, five runs with 100 environment seeds each yielded 99% for the teacher, 98% for the student, 71% with end-to-end encoder updates and 84% for DAgger. Released code shows separate alignment and policy updates.
- **Compare** Harness² (2611.41846)
- **Limits** Four simulations. The checked release implements QuarterCheetah. It does not reproduce the CollectHealth numbers or physical manipulation.
- **Source location** §§3.4, 5.1–5.3, 6, App. D.3, Table 2 and released QuarterCheetah code
- **Next check** Report both policies on matched starts in an occluded manipulation task.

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

### Papers · 43

- Added · A · L3 · [FOCUS](https://arxiv.org/abs/2612.29411v2)
- Added · B · L2 · [Human2Sim · Persim Labs](https://persimlabs.ai/blog/announcement/)
- Added · B · L2 · [AgenticTask](https://arxiv.org/abs/2611.26046v3)
- Added · B · L2 · [AutoRSR](https://arxiv.org/abs/2610.20336v1)
- Added · B · L2 · [WorldContact](https://arxiv.org/abs/2609.19600v1)
- Added · A · L3 · [MMPF](https://arxiv.org/abs/2608.07895v1)
- Added · A · L2 · [NEEDLEWORK](https://arxiv.org/abs/2610.02339v2)
- Added · A · L2 · [CTR](https://arxiv.org/abs/2610.26507v3)
- Added · B · L2 · [Robot epiplexity](https://arxiv.org/abs/2612.31631v1)
- Added · A · L3 · [Targeted Trajectory Repair](https://arxiv.org/abs/2612.32777v1)
- Added · A · L2 · [STAIR](https://arxiv.org/abs/2606.15587v3)
- Added · B · L2 · [PVD](https://arxiv.org/abs/2612.27871v1)
- Added · B · L2 · [Phase-Frame-Object](https://arxiv.org/abs/2612.29549v1)
- Added · B · L2 · [DemoShift-Bench](https://arxiv.org/abs/2612.08887v1)
- Added · B · L2 · [ReCycle](https://arxiv.org/abs/2612.38769v1)
- Added · A · L2 · [The Illusion of Success](https://arxiv.org/abs/2612.10781v1)
- Added · A · L2 · [Hidden Variables in Robot Data](https://arxiv.org/abs/2611.22388v1)
- Added · A · L3 · [RAIL](https://arxiv.org/abs/2611.12251v1)
- Added · A · L2 · [POGD](https://arxiv.org/abs/2612.19612v1)
- Added · A · L3 · [CAST](https://arxiv.org/abs/2612.01738v1)
- Added · A · L2 · [Replay Consistency](https://arxiv.org/abs/2612.08489v1)
- Added · A · L2 · [DiscoDemo](https://arxiv.org/abs/2610.32093v1)
- Added · B · L2 · [CFNBC](https://arxiv.org/abs/2607.27261v1)
- Added · A · L2 · [Hidden force regimes](https://arxiv.org/abs/2612.32913v1)
- Added · A · L2 · [GUILD](https://arxiv.org/abs/2611.05368v1)
- Added · A · L2 · [FourSight](https://arxiv.org/abs/2612.25992v1)
- Added · B · L2 · [ADAPT](https://arxiv.org/abs/2612.13296v1)
- Added · B · L2 · [DemInf](https://arxiv.org/abs/2502.08623v3)
- Added · A · L2 · [Demo-SCORE](https://arxiv.org/abs/2503.03707v2)
- Added · A · L2 · [CUPID](https://arxiv.org/abs/2506.19121v2)
- Added · B · L3 · [DataMIL](https://arxiv.org/abs/2505.09603v2)
- Added · B · L2 · [PICKER](https://arxiv.org/abs/2611.30099v2)
- Added · B · L2 · [Quality over Quantity](https://arxiv.org/abs/2603.09056v1)
- Added · A · L3 · [CuraEval](https://arxiv.org/abs/2610.38221v1)
- Added · B · L2 · [Structural defect audit](https://arxiv.org/abs/2606.05588v1)
- Added · B · L3 · [Curation metric audit](https://arxiv.org/abs/2606.10229v1)
- Added · B · L2 · [RINSE](https://arxiv.org/abs/2604.23000v1)
- Added · A · L3 · [Smoothness audit](https://arxiv.org/abs/2610.17427v1)
- Added · B · L3 · [Push2D quality study](https://github.com/imjbassi/demo-quality-robustness/blob/56b60669833433a036cc016f2e2515777878fcb4/paper.pdf)
- Added · B · L2 · [Beyond Success](https://arxiv.org/abs/2611.35578v1)
- Added · B · L2 · [SIEVE](https://arxiv.org/abs/2607.06442v1)
- Added · C · L2 · [Offline observability diagnostics](https://arxiv.org/abs/2612.19325v1)
- Added · B · L2 · [FAKTUAL](https://arxiv.org/abs/2603.11634v2)

### Other resources · 6

- Added · Attached to FOCUS · [FOCUS · per-task success rates](https://github.com/focus-observability/focus-observability.github.io/blob/0e5d44389553a4fc2d29359bbcfea8f543b0f467/index.html#L1009-L1059)
- Added · Attached to Curation metric audit · [LIBERO · filter and seed results](https://github.com/aaravbedi/structural-defect-curation/blob/388279b61db923301f2e19c1c8a4141e45cc3744/results/libero_curation_results.json)
- Added · Attached to Smoothness audit · [Smoothness audit · seed scores](https://github.com/imjbassi/smoothness-metric-audit/blob/8216e00b463df2eeec703545d9e308c1f69b3184/results/train_results_all.csv)
- Added · Attached to Push2D quality study · [Push2D · controlled corruptions](https://github.com/imjbassi/demo-quality-robustness/blob/56b60669833433a036cc016f2e2515777878fcb4/results/results.csv)
- Added · Attached to CuraEval · [CuraEval · comparison script](https://github.com/jiuyixu25/CuraEval/blob/bd94bbbd435c1ef55edfe244894e5468f3a5df2b/scripts/compare.py#L55-L93)
- Added · Attached to RAIL · [RAIL · encoder gradient control](https://github.com/meraccos/RAIL/blob/d157cbaa5c8172d56082edab6014d8ea7b228ce4/rail/models.py#L151-L175)
