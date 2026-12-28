# Robot Agent Atlas · 阅读清单 · 2026-12-28

[研究简报](../updates/README.md) · [判断记录](decisions.tsv) · [阅读规则](../AGENTS.md)

共 866 篇论文及报告，281 项关联资料，0 篇论文尚无分级记录。

S 31 · A 214 · B 459 · C 162

本轮 21 条增量中，0 条待判断或复核，其中论文 0 篇。

- S 超出建议预算 11 项。复查同题工作是否仍值得独立阅读。
- A 超出建议预算 154 项。复查同题工作是否仍值得独立阅读。
- B 超出建议预算 309 项。复查同题工作是否仍值得独立阅读。

## 关联复评

评级变化 0 篇，复评维持 29 篇，待处理 0 项。

- **ASPIRE** · S → S · ASPIRE 保留 S。它把来源任务从 0 增至 90，测 20 项操作的零样本迁移。Telos 在导航训练预算里扣除技能搜索成本，学习器也不同，负结果不能推翻前者的迁移证据。 (2026-12-28 · 触发项 telos-skill-budget · [§§2.2–2.4, 3.5, 5, Tables 8–9](https://arxiv.org/html/2607.00272v2#A3.T8))
- **GaP** · B → B · GaP 保留 B，以杂货订单测试成功率约束下的仿真吞吐。RoboSimStudio 引用 GaP 优化策略，另测改动场景约束后能否复现真机故障。 (2026-12-28 · 触发项 2610.18835 · [§§4.2, 5.6, Fig. 3, Table 3](https://arxiv.org/html/2607.05369v3#S5.T3.4.1.3))
- **PyRUA-Lean** · B → B · PyRUA-Lean 的配对反馈实验有完整分母。新发布的成功样本子集无法重估该增益。 (2026-12-28 · 触发项 rua-scope-eval · [§§3.4–3.5, Table 2, §6](https://arxiv.org/html/2610.01939v2#S3.SS5.p1.1))
- **OpenRUA** · A → A · OpenRUA 仍覆盖机器人软件接口与脚本编辑权限的作用，mini-RUA 在两侧共用同一接口。 (2026-12-28 · 触发项 mini-rua · [§3, Table 1, §5](https://arxiv.org/html/2610.02459v1#S4.SS2.p2.1))
- **YUBI-Real2Sim** · A → A · YUBI-Real2Sim 保留 A，直接检验重建后选对真机胜者的频率。此项目展示同一回合不同验收项的分歧。 YUBI 仍测仿真选择与真机结果是否一致。RoboTwin 的两种汇总方式未检验真机排名。 (2026-12-28 · 触发项 orasim real2sim-benchmark-v1 · [§§III–V, Tables I–II, Fig. 4. Public FR3 Flat release configuration and documented scope.](https://arxiv.org/html/2610.17521v2#S5.T2))
- **SimuGuard** · S → S · SimuGuard 保留 S，碰撞修正后在五项任务重跑闭环。此处抽屉机制可在个例重现，但评审智能体的留出测试未见任务成败改变。 (2026-12-28 · 触发项 solvesim2real · [v2 §§3.2–3.6, 4.2–4.6, Tables 5, 11, 15, 24–25, 35. narrow_episodes.csv body@1.0, narrow.csv rows 14 and 91, narrow_replay.py lines 151–255](https://arxiv.org/html/2610.41857v2#S4.SS3))
- **Embodied First Exam** · S → S · Embodied First Exam 保留 S。它在 391 项配对任务上测状态读取和重置权限如何影响成绩。Chamber 只在一项 EFE 任务计时且没有推进物理，另做的建模试验检验交付物是否合格。 (2026-12-28 · 触发项 chamber · [§§2.1, 3.2, Fig. 11(a), Appendix G, Table 5](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1))
- **RoboLiveMem** · A → A · RoboLiveMem 的隐藏事件和诱饵仍能检验是否在执行前复查。随机场景无法单独测出该决策。 (2026-12-28 · 触发项 orasim · [§§3.4, 5.1–5.4, 6, Tables 3, 5 and 11](https://arxiv.org/html/2611.30047v1#S5.T5))
- **Judgment-in-the-Loop** · A → A · Judgment-in-the-Loop 保留 A，研究接管数据能教会策略什么、哪些旧能力退化。S²Ctrl 固定底层策略，研究何时值得干预。 (2026-12-28 · 触发项 s2ctrl · [§§3.4–3.6, 4.1, 4.4, Table 6](https://arxiv.org/html/2611.30188v2#S4.SS4.SSS0.Px1.p1.1))
- **Lab2Sim** · A → A · Lab2Sim 保留 A，移除仿真适配后能从操作测试看到漏液。LabReplica 提供资产清单与检查记录，尚缺同类下游验证。 (2026-12-28 · 触发项 labreplica · [§§3.2, 4.1–4.2, Tables 1–5 and Appendix C](https://arxiv.org/html/2611.33705v1#S4.T4))
- **X-Harness** · S → S · X-Harness 保留 S，直接比较离线程序、失败时求助和在线模型调用。DRUA 聚焦测试时不调用大模型的程序如何跨代变化。 (2026-12-28 · 触发项 drua · [§3.2, §5.3, Fig. 8](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1))
- **Grounded RSI** · A → A · Grounded RSI 保留 A，检验了提案流程本身的修改，并报告未过预设安全门。Franka RSI 固定提案流程，在共同测试集上核算试探成本。 (2026-12-28 · 触发项 franka-rsi-v72 · [§§8.1–8.4, 9.1, Tables 5–6](https://arxiv.org/html/2611.39595v2#S8.T5.2.8))
- **Fast-RUA** · B → B · Fast-RUA 保留 B。新增的 531 个 CLI v2.4 成功回合来自 Astra，Fast-RUA 训练资料另列为索引。这批记录未测试 Fast-RUA 策略，也未排除本体重叠。 (2026-12-28 · 触发项 rua-scope-eval · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **PyRUA-Coder 1.0** · A → A · 原文通过相同代码配对隔离训练标注差异，新榜单未控制提示和观察。 (2026-12-28 · 触发项 native-rua-libero-splits · [§4.2, Fig. 6, Table 4, §4.3](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1))
- **PRIORA** · C → C · PRIORA 保留 C。500 条 RoboColiseum II 记录由 GPT 直接控制，未用 WALL。新证据涉及判分和重试，未复测 RoboDojo 中学习到的动作先验。 (2026-12-28 · 触发项 priora-coliseum · [§§3.4, 4.2, 5](https://arxiv.org/html/2612.22936v1#S4.SS2.p2.1))
- **RUABench** · S → S · RUABench 保留 S，跨模型比较时钟影响。传送带实验只在一个起点查明了有效方案为何没有被采纳。 (2026-12-28 · 触发项 rua-factorybench · [v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13](https://arxiv.org/html/2612.25287v2#S5.T2))
- **TwinTrial** · S → S · TwinTrial 保留 S，同时测真机复测一致性与闭环判定一致性。Chem6 解决离线轨迹是否可比，未给出同类真机结果。 (2026-12-28 · 触发项 chem6-both20 · [§§3.3, 4.1–4.4, Table 3, Apps S4–S6](https://arxiv.org/html/2612.26425v1#S4.T3))
- **Native-RUA** · B → B · Native-RUA 的几何记忆仍靠原始实验解释。按起点划分的榜单没有关掉记忆。 Native-RUA 新增可核查的 LIBERO 划分，但无法单独估计跨轮几何记忆的贡献。 (2026-12-28 · 触发项 native-rua-libero-rollouts native-rua-libero-splits · [§3.1, Table 3, §6, App. C.1](https://arxiv.org/html/2612.28879v1#S4.SS2.SSS2.Px1.p1.1))
- **Anatomy of Embodied Agent Harnesses** · B → B · Anatomy 仍提供跨基准的接口与停止规则分类，本次在同一接口内比较两套框架。 (2026-12-28 · 触发项 mini-rua · [§3, Table 1, §§6.1–6.3, Table 3, §7.2 (pp. 32–39, 42). Companion evaluation.md, lines 78–289](https://arxiv.org/pdf/2612.33998v1#page=42))
- **LiveRUA** · A → A · LiveRUA 保留 A，直接比较运行中的干预机制。OraSim 新增双臂策略评测，可以核查起点选择，尚未直接比较智能体干预。 (2026-12-28 · 触发项 orasim · [§§3–5, Tables 3–5, App. A Tables 10–12](https://arxiv.org/html/2612.34811v1#A1.T10))
- **RoboNemesis** · S → S · RoboNemesis 保留 S。它主动搜索并检查题目是否可解，在 490 个满分程序里找出 366 个有失败案例。robocoder 是少量固定留出测试，开发反馈条件也不同。 (2026-12-28 · 触发项 robocoder · [§§III–VI, Table I, Figs. 3–4](https://arxiv.org/html/2612.35259v1#S5.T1))
- **Litchi** · S → S · Litchi 在真机检验部分控制效果。抽屉对照只检测仿真结果对闭合力的敏感性。 (2026-12-28 · 触发项 solvesim2real · [§§3.1, 5–6, 8, Fig. 10, pp. 11–12](https://arxiv.org/pdf/2612.38163v1#page=11))
- **SplatWorlds** · B → B · SplatWorlds 保留 B，比较混合数据在三个真实环境中的迁移表现。WorldComposer 固定轨迹条数，进一步拆开场景与物体变化。 (2026-12-28 · 触发项 2604.15805 · [§§4.2–4.6, Tables 2–6](https://arxiv.org/html/2612.40948v1#S4.T6))
- **RUA-Forget** · A → A · RUA-Forget 保留 A，在固定物理状态下改变对话历史。SGR-WAM 改动空抓后的策略更新，证据主要局限于接触后的短时恢复。 (2026-12-28 · 触发项 sgr-wam · [§§2.1–2.4, 4, 6, Tables 1, 10, 22, 37, 43 and Appendix F](https://arxiv.org/html/2612.41181v1#S2.T1))
- **Goal4Manip** · A → A · Goal4Manip 直接比较最终目标与阶段目标，OraSim 的双臂数据没有控制这个变量。 (2026-12-28 · 触发项 orasim · [R2 result snapshot at 05:14 UTC, lines 3–22 and 47–61. Goal selection lines 177–238. Epoch-five episode and checkpoint tables.](https://github.com/yaoxinglin6/Goal4Manip/blob/e2438c1f121ccac4de1d6a6b842dd13ebe766321/results/r2_5ep/README.md#L3-L22))
- **OraSim** · B → B · mini-RUA 对同一模型更换框架，OraSim 仍单独检验物体在执行中移动的影响。 DM1-Flash 在真机切换推理模式，不能解释 OraSim 在 RoboTwin 的任务汇总差异。 保留 B/L3。种子清单与评测代码可用来核查起点选择和均值算法，仍缺逐任务局数，新模型也未检验智能体监督效果。 (2026-12-28 · 触发项 dm1-flash mini-rua orasim · [RoboTwin README lines 7–61, 75–78 and 102–124, summary.py lines 8–21, worker.py lines 60–102, seed manifests. Prior LIBERO-MAX lines 47–59 and RoboCasa lines 1–31.](https://github.com/yunbeiz/OraSim/blob/025add4400ecd62e43cdffa57d729c11cbff2846/benchmarks/robotwin/README.md#L7-L61))
- **RUA Leaderboard · LIBERO** · B → B · 此前五份提交的对照仍能说明不同套件的胜负反转，新提交补充了两个模型间的留出交集检查。 (2026-12-28 · 触发项 native-rua-libero-splits · [README lines 27–77, data/libero/agents.json lines 136–202, LIBERO results by sample, submission.json and results.jsonl](https://github.com/Littleor/RUA-Leaderboards/blob/57242689c4e368fc5459e94ab8702502eec6e06a/README.md#L40-L77))
- **RUA Leaderboard · RoboDojo** · A → A · RUA Leaderboard · RoboDojo 保留 A，通过布局编号核对共同起点，并说明训练暴露的核验边界。DM1-Flash 的 RoboDojo 结果只到类别均值，推理开关实验另在真机进行。 (2026-12-28 · 触发项 dm1-flash · [Both protocol notes, README 94–102, two 2,100-row CSVs, PyRUA submission and results.jsonl](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/data/robodojo/agents.json))
- **RUA-RSI** · S → S · RUA-RSI 控制预演和在线执行的时间开销。DRUA 另测多轮修改后对新任务的迁移。 (2026-12-28 · 触发项 drua · [27 December PDF pp. 5–7, Tables 1, 4, 6 and A1–A4, A6. Updated related work pp. 1 and 10. Prior continual.py 120–139.](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/5db2c9110bfa2d45ad565d6824f2f15307d2d221/assets/RUA-RSI.pdf#page=5))

### 本轮关联范围

- **mini-RUA** (mini-rua) · 复评 2610.02459, 2612.33998, orasim　更换框架的收益随模型而异。逐起点配对才能看到原本成功的任务丢了多少。 Anatomy 仍提供跨基准的接口与停止规则分类，本次在同一接口内比较两套框架。 OpenRUA 仍覆盖机器人软件接口与脚本编辑权限的作用，mini-RUA 在两侧共用同一接口。 mini-RUA 对同一模型更换框架，OraSim 仍单独检验物体在执行中移动的影响。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Native-RUA · LIBERO splits** (native-rua-libero-splits) · 复评 2612.17172, 2612.28879, rua-leaderboard-libero　共享编号足以统计结果差异。要比较留出表现，还需每个提交各自的训练集和验证集清单。 此前五份提交的对照仍能说明不同套件的胜负反转，新提交补充了两个模型间的留出交集检查。 Native-RUA 的几何记忆仍靠原始实验解释。按起点划分的榜单没有关掉记忆。 原文通过相同代码配对隔离训练标注差异，新榜单未控制提示和观察。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **RUA-FactoryBench** (rua-factorybench) · 复评 2612.25287　仿真已找到有效动作，但记忆规则要求主回合也执行成功才收录。模型不采纳，经验就无法积累。提议、验证、采纳和交付需要分别记分。 RUABench 保留 S，跨模型比较时钟影响。传送带实验只在一个起点查明了有效方案为何没有被采纳。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **S²Ctrl** (s2ctrl) · 复评 2611.30188　另取两千个起点，加入门控后，干预率从 21.90% 降到 7.85%。挽回从 111 次降至 75 次，损失从 197 次降至 19 次。只统计挽回会选错控制器。 Judgment-in-the-Loop 保留 A，研究接管数据能教会策略什么、哪些旧能力退化。S²Ctrl 固定底层策略，研究何时值得干预。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), ReSteer (2603.17300, A), LIBERO-Dynamic (2610.24579, A), SR-VLA (2611.22356, A), DeRail (2611.28803, A), LAGEN (2612.08038, A), Asynchronous execution energy (2612.12567, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), Demo2Eval (2612.33436, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), SwiftRTC (2612.39884, A), EmbodiedPerf (2612.40954, A), FlowRUA (flowrua, A), OmniDive · Streaming (omnidive-streaming, A), Qwen4 timing study (qwen4-decision-timing, A), StreamingRUA (zenodo-25306657, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), Reasoning on Call (2611.26341, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), AgentDexter (agentdexter-report, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **SGR-WAM** (sgr-wam) · 复评 2612.41181　重建的四个训练场景里，只有三个能成功回放专家动作。即便只看这三个，部署模型和逐条示范单独训练的模型也全部闭环失败。 RUA-Forget 保留 A，在固定物理状态下改变对话历史。SGR-WAM 改动空抓后的策略更新，证据主要局限于接触后的短时恢复。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **DRUA** (drua) · 复评 2611.34778, rua-rsi　第一轮 RoboCasa 的五次更新都通过了练习集验收，但在原来每项五个场景的测试中，第三代未见单步任务成功率仍从 19% 跌至 16%。冻结每一版才能查出开发时漏掉的退化。 X-Harness 保留 S，直接比较离线程序、失败时求助和在线模型调用。DRUA 聚焦测试时不调用大模型的程序如何跨代变化。 RUA-RSI 控制预演和在线执行的时间开销。DRUA 另测多轮修改后对新任务的迁移。
  - 补查线索　SimEX (2609.38982, S), PyRUA-Dex (2611.33144, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), RDUA (2612.30328, S), Litchi (2612.38163, S), ENPIRE (2606.19980, A), FIND (2609.32069, A), Skill2Real (2610.02788, A), WAMJET (2610.03797, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), WorldRUA (2612.38306, A), OCE (2612.40243, A), STARS* (2612.40330, A), NetScribe (2612.40615, A), ProDigi (2612.41434, A), EmbodiInfer · Kernel tuning (embodiinfer-tuning, A), LoopRUA · PhyRC (looprua-phyrc, A), TensorOrbit (tensororbit, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), Multivac-RSI (2612.39353, B), COLD (2612.41132, B), Primitive simulation models (applied-primitive-simulation, B), Leap OS Preview (leap-os, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **Franka RSI v7.2** (franka-rsi-v72) · 复评 2611.39595　五次都选中了预设只试探一次的快速版本。报告将 86.81% 的节步归因于少做一次试探。与同样只试探一次的手写控制器相比，每配置节省的步数从 737 缩至 109。 Grounded RSI 保留 A，检验了提案流程本身的修改，并报告未过预设安全门。Franka RSI 固定提案流程，在共同测试集上核算试探成本。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **DM1-Flash** (dm1-flash) · 复评 orasim, rua-leaderboard-robodojo　最有解释力的对照是固定模型切换推理模式。真机横评中 Skydive 通过键盘控制，Skydive 与 GPT-6.3 Astra 的终止条件也不同，系统排名无法单独解释推理的作用。 RUA Leaderboard · RoboDojo 保留 A，通过布局编号核对共同起点，并说明训练暴露的核验边界。DM1-Flash 的 RoboDojo 结果只到类别均值，推理开关实验另在真机进行。 DM1-Flash 在真机切换推理模式，不能解释 OraSim 在 RoboTwin 的任务汇总差异。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Telos** (telos-skill-budget) · 复评 2607.00272　把练习时间分给技能开发，最终少成功 16.1 个百分点。练完后单独打开技能库只多出 2.2 个百分点，配对区间跨零。两次对照回答了不同的问题。 ASPIRE 保留 S。它把来源任务从 0 增至 90，测 20 项操作的零样本迁移。Telos 在导航训练预算里扣除技能搜索成本，学习器也不同，负结果不能推翻前者的迁移证据。
  - 补查线索　RATs (2606.19419, A), RoboRSI (2610.12424, A), AdaRSI (2610.20474, A), RoboEvo² (2611.34675, A), Grounded RSI (2611.39595, A), GigaEvo (2612.02290, A), Kinex (2612.12448, A), Robota-RSI (2612.13193, A), OpenSauce (2612.17072, A), SCALPEL (2612.23648, A), UW-Evolve (2612.23990, A), SkillGEM (2612.25417, A), SHAPER (2608.11350, B), RegenHarness (2609.27612, B), RACaP (2609.29394, B), Robo-COP (2610.09228, B), EmbodiedRSI (2610.10498, B), RAX (2610.22496, B), RoboArchitect (2610.42141, B), ReSkill (2611.10510, B), RoboACE (2611.13034, B), ReWeave (2611.31053, B), SCAR (2612.01225, B), KARD (2612.01893, B), Genie (2612.06958, B), SteeringRSI (2612.08756, B), RoboEden (2612.08837, B), NeuRobot (2612.10197, B), R²SI (2612.11024, B), LoopROS (2612.16642, B), CoGrow (2612.18192, B), Code of Conduct (2612.38342, B), Role-VOI (2612.38641, B), RoboWeave (2612.38929, B), SPM-Nav (2612.39390, B), The Harness (2612.39739, B), LIBERO-Safety RSI (libero-safety-rsi-regression, B), EmbodiSkill (2605.10332, C), RoboFoundry (2609.32862, C), RoboSkill (2609.37810, C), CoEvolve (2610.23288, C), Self-evolving VLM harness (2610.29560, C), BioAgent (2610.41383, C), ESI (2611.18176, C), Embodied-Harness (2611.27689, C), RALLY (2611.37676, C), Thinker-RSI (2612.18668, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **robocoder** (robocoder) · 复评 2612.35259　公开归档可以用来核对哪些成绩有资格参与排名。开发时通过全部可见起点的控制器，独立验收仍可能失败。 RoboNemesis 保留 S。它主动搜索并检查题目是否可解，在 490 个满分程序里找出 366 个有失败案例。robocoder 是少量固定留出测试，开发反馈条件也不同。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Chamber** (chamber) · 复评 2611.12177　能渲染、符合规格和主动报告完成可能给出不同结论。独立读取交付文件逐项验收，可以定位具体哪条要求没满足。 Embodied First Exam 保留 S。它在 391 项配对任务上测状态读取和重置权限如何影响成绩。Chamber 只在一项 EFE 任务计时且没有推进物理，另做的建模试验检验交付物是否合格。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **WorldComposer** (2604.15805) · 复评 2612.40948　只换场景时两项为 53%、38%，只换物体时为 40%、45%。部署时预计哪一项会变，直接影响合成数据该怎么选。 SplatWorlds 保留 B，比较混合数据在三个真实环境中的迁移表现。WorldComposer 固定轨迹条数，进一步拆开场景与物体变化。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), Emelia (2612.16207, S), Demo-SCORE (2503.03707, A), STAIR (2606.15587, A), ECT (2609.39971, A), EmbodiedSmith (2610.07969, A), AutoRSR (2610.20336, A), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), Agentic-Teacher (2611.17394, A), Hidden Variables in Robot Data (2611.22388, A), AgenticTask (2611.26046, A), ORCAs (2612.00846, A), CAST (2612.01738, A), SimSure (2612.04156, A), Replay Consistency (2612.08489, A), Code as DAgger (2612.10332, A), The Illusion of Success (2612.10781, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), INVAR (2612.23888, A), Ego2Robot (2612.28251, A), FOCUS (2612.29411, A), Phase-Frame-Object (2612.29549, A), CORES (2612.31577, A), Targeted Trajectory Repair (2612.32777, A), Hidden force regimes (2612.32913, A), Demonstration repair (2612.36489, A), BudgetMix (2612.39999, A), DexTutor (dextutor-study, A), Goal4Manip (goal4manip-r2, A), Rehearse-4B (rehearse-4b, A), DemInf (2502.08623, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), NEEDLEWORK (2610.02339, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), DemoShift-Bench (2612.08887, B), ADAPT (2612.13296, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), InterHarness (2612.29980, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Project MoMaInf (2612.35350, B), ReCycle (2612.38769, B), Push2D quality study (push2d-quality, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **LabReplica** (labreplica) · 复评 2611.33705　来源和仿真检查可以分别筛选。这样既能指定用实景采集的素材，也能单独核对哪些机械检查已通过。 Lab2Sim 保留 A，移除仿真适配后能从操作测试看到漏液。LabReplica 提供资产清单与检查记录，尚缺同类下游验证。
  - 补查线索　RoboSimReady (2612.00957, S), Soft-body Real2Sim-Eval (2511.04665, A), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), YUBI-Real2Sim (2610.17521, A), RoboUniverse-10K (2611.31002, A), Real2Worlds2Real (2611.31098, A), RoboCodeVerse (2612.10470, A), SimNet++ (2612.13621, A), DemoEvo (2612.19550, A), CAESR-Bench (2612.19738, A), Narcissus (2612.26114, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), Raiden (2612.36361, A), Virtual Hand (2612.40013, A), LitchiCore (2612.40699, A), MoRA-World (2612.40964, A), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), Artisan (2610.13947, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), From Parts to Sim (2612.39800, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **Real2Sim Benchmark v1** (real2sim-benchmark-v1) · 复评 2610.17521　Any2Sim 修正版把平面误差降到零，仍因缺少掩码和深度只能部分评估几何。单列缺项可以防止用一个好分数给整个场景背书。 YUBI-Real2Sim 保留 A，直接检验重建后选对真机胜者的频率。此项目展示同一回合不同验收项的分歧。
  - 补查线索　RoboSimReady (2612.00957, S), Soft-body Real2Sim-Eval (2511.04665, A), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), RoboUniverse-10K (2611.31002, A), Real2Worlds2Real (2611.31098, A), RoboCodeVerse (2612.10470, A), SimNet++ (2612.13621, A), DemoEvo (2612.19550, A), CAESR-Bench (2612.19738, A), Narcissus (2612.26114, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), Raiden (2612.36361, A), Virtual Hand (2612.40013, A), LitchiCore (2612.40699, A), MoRA-World (2612.40964, A), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), Artisan (2610.13947, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), From Parts to Sim (2612.39800, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **Chem6 both20** (chem6-both20) · 复评 2612.26425　新加一个缺深度的仿真版本，原有方法的分数也可能变化。批内比较可共用帧和维度，跨批次比较还要固定参评方法并报告覆盖率。 TwinTrial 保留 S，同时测真机复测一致性与闭环判定一致性。Chem6 解决离线轨迹是否可比，未给出同类真机结果。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **SolveSim2Real** (solvesim2real) · 复评 2610.41857, 2612.38163　物理模型缺项和评测结果改变需要分别举证。夹爪建模和单指抓取的比例都会影响哪些试验能暴露问题。 SimuGuard 保留 S，碰撞修正后在五项任务重跑闭环。此处抽屉机制可在个例重现，但评审智能体的留出测试未见任务成败改变。 Litchi 在真机检验部分控制效果。抽屉对照只检测仿真结果对闭合力的敏感性。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **RoboSimStudio** (2610.18835) · 复评 2607.05369　固定约束让这类失败根本无法在仿真中出现。12 月另一项修正处理了接触记录。复位时缓存可能仍是上一局或预热阶段的接触，记录器因此跳过零步的接触采集。首帧接触状态仍属未知。 GaP 保留 B，以杂货订单测试成功率约束下的仿真吞吐。RoboSimStudio 引用 GaP 优化策略，另测改动场景约束后能否复现真机故障。
  - 补查线索　ASPIRE (2607.00272, S), RoboSimReady (2612.00957, S), Soft-body Real2Sim-Eval (2511.04665, A), ENPIRE (2606.19980, A), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), YUBI-Real2Sim (2610.17521, A), RoboUniverse-10K (2611.31002, A), Real2Worlds2Real (2611.31098, A), RoboCodeVerse (2612.10470, A), SimNet++ (2612.13621, A), DemoEvo (2612.19550, A), CAESR-Bench (2612.19738, A), Narcissus (2612.26114, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), Raiden (2612.36361, A), Virtual Hand (2612.40013, A), LitchiCore (2612.40699, A), MoRA-World (2612.40964, A), CLASH (2602.18707, B), CaP-X (2603.22435, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), DexAgent (2609.35318, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), Artisan (2610.13947, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), From Parts to Sim (2612.39800, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **OraSim** (orasim) · 复评 2610.17521, 2611.30047, 2612.34811, goal4manip-r2, orasim　保留 B/L3。种子清单与评测代码可用来核查起点选择和均值算法，仍缺逐任务局数，新模型也未检验智能体监督效果。 LiveRUA 保留 A，直接比较运行中的干预机制。OraSim 新增双臂策略评测，可以核查起点选择，尚未直接比较智能体干预。 YUBI 仍测仿真选择与真机结果是否一致。RoboTwin 的两种汇总方式未检验真机排名。 RoboLiveMem 的隐藏事件和诱饵仍能检验是否在执行前复查。随机场景无法单独测出该决策。 Goal4Manip 直接比较最终目标与阶段目标，OraSim 的双臂数据没有控制这个变量。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), RoboNemesis (2612.35259, S), LIBERO-CF (2602.17659, A), InstructMove (2608.22990, A), Causeway (2609.30913, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), LIBERO-Industry (2610.16782, A), SEAR (2610.18792, A), Start suppression (2610.41609, A), Skills and curriculum (2611.09030, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), Lab2Sim (2611.33705, A), BypassBench (2612.01192, A), Policy audit (2612.02930, A), EmbRSI-Bench (2612.08379, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RoboQuiz 1.0 (2612.25717, A), LIBERO-Belt (2612.25945, A), ToyBlocks (2612.27334, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), VLM reward judges (2612.33811, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), IFRoboEval (2612.38776, A), ETA0 (2612.40976, A), AWKN-Mark (2612.41209, A), TestDrive (2612.41273, A), AsyncRoboSim (asyncrobosim, A), Demo2Sim2Target (demo2sim2target-plug, A), DeployBench (Factory) (deploybench, A), Robot Success Audit (dunk-test-audit, A), Embodied Bench MuJoCo (embodied-bench-contact-audit, A), Epoch AI · RoboDojo audit (epoch-robodojo-audit, A), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, A), RoboDeploy-0 (robodeploy-0, A), RUA-Arena (rua-arena, A), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, A), VersalScope (versalscope, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), itwalks (itwalks, B), Novares packing trial (novares-packing, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SPAR · LIBERO recheck (spar-libero-independent, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Native-RUA · LIBERO rollouts** (native-rua-libero-rollouts) · 复评 2612.28879　2,000 局逐一对上榜单。未见起点成功 376/400，训练起点 1,369/1,440，验证起点 150/160。105 次失败均触及步数上限。 Native-RUA 新增可核查的 LIBERO 划分，但无法单独估计跨轮几何记忆的贡献。
- **PRIORA · RoboColiseum II** (priora-coliseum) · 复评 2612.22936　GPT-6.3 Astra 直接控制机器人，未用 WALL。500 个起点各取最后一次已评分尝试，230 个成功。270 个失败中有 238 个拿到阶段分，4 个阶段满分。预算加权得分按回合平均为 55.89/100，按四类任务等权为 57.12。 PRIORA 保留 C。500 条 RoboColiseum II 记录由 GPT 直接控制，未用 WALL。新证据涉及判分和重试，未复测 RoboDojo 中学习到的动作先验。
- **RUA-Scope · RoboDojo** (rua-scope-eval) · 复评 2610.01939, 2612.06021　五个评测子集区分了 711 个成功回合与 159 段失败回合中的局部动作修正。新增 CLI v2.4 选取双倍动作预算内成功的 531 局，其中 251 局也满足标准预算。该子集同时保留 17,347 个标记决策和 2,023 个未标记决策。 Fast-RUA 保留 B。新增的 531 个 CLI v2.4 成功回合来自 Astra，Fast-RUA 训练资料另列为索引。这批记录未测试 Fast-RUA 策略，也未排除本体重叠。 PyRUA-Lean 的配对反馈实验有完整分母。新发布的成功样本子集无法重估该增益。

## 候选判断

暂无。

## 已采纳的 S 和 A

### [ASPIRE](https://arxiv.org/html/2607.00272v2#A3.T8) · S · L2

仿真里反复调试程序，验过的技能能跨任务复用。值得把技能库当成训练产物评测。

- **原文证据** 冻结 Opus 4.6，把通过调试的修复整理成技能，来源任务从 0、25、50 增至 90 时，LIBERO-Pro Long 20 项各 50 个种子的零样本平均成功率由 4.7% 经 13.7%、21.5% 升至 30.5%。
- **对照** RAX (2610.22496)
- **边界** 测试时每项只写一次程序且不能再调试，迁移仍依赖已有机器人接口，魔方真机实验还需人复位。
- **证据位置** §§2.2–2.4, 3.5, 5, Tables 8–9
- **下一步** 固定调试预算，比较空库、已有技能库和仅保留历史记录。

### [123 Rounds](https://arxiv.org/pdf/2609.31760v1#page=18) · S · L2

局部修复通过后整任务仍失败，暴露出下游技能很少获得真实起点的问题。

- **原文证据** 智能体按首个失败步骤修补技能并回放验收，123 轮共接纳 57 项修改，RoboCasa 冰箱任务仍为 0/486，三任务阶段 224 条冰箱轨迹中仅 2.7% 通过前四步。
- **对照** Robota-RSI (2612.13193)
- **边界** 单次长期运行揭示下游缺少练习机会，独立采样下游起点能否改善端到端表现仍需对照。
- **证据位置** §§2–3, 6–7, Figs. 1, 5, Table 5
- **下一步** 独立采样下游入口，检查能否改善整任务结果。

### [RLE-Bench](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1) · S · L2

限时开发与隐藏扰动验收分开，可以量出 Agent 开发的策略对可见评测过拟合多少。

- **原文证据** 限时四小时开发后把交付物送入独立隐藏验收环境，策略开发 36 个会话中 29 个优于首次自测，但隐藏扰动使 LIBERO 和 RoboTwin 正式分分别低于开发分 19、41 分。
- **对照** RSIJudge (2611.08318)
- **边界** 可反复练习的开放设计题差距在 5 分以内，评测隔离的影响随题型而异，仿真排名也未对齐真机。
- **证据位置** §§3.3, 4.3, 5, Fig. 5
- **下一步** 给不同开发者相同预算，比较最终交付版和开发期最佳版本。

### [SimEX](https://arxiv.org/html/2609.38982v1#S3.SS3.p2.1) · S · L2

近似仿真也能筛选程序和操作方法，值得衡量它节省了多少真机试错。

- **原文证据** 智能体在近似场景中探索技能，再从真机失败状态回放筛选补丁，YAM 收纳盘子、叠毛巾、扫码各给 5 次适应后，分别成功 10/10、8/10、8/10，重实现的 ENPIRE 合计 3/30。
- **对照** ENPIRE (2606.19980)
- **边界** 每类只选一项且由人复位，匹配真机尝试次数仍需另核仿真和模型成本。
- **证据位置** §§2.2–2.4, 3.1–3.3, Table 1
- **下一步** 给纯真机开发同等真机试次和时间，对照最终完成率。

### [RSIJudge](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1) · S · L2

同一批程序换用仍符合指令的判据，原有优势可能消失。公开判分规则会改变自演化的目标。

- **原文证据** 固定执行模型、轮数和布局，RoboDojo 16 项各 20 个布局中，读过判据的技能库与只看成败的库按原规则成功 51.6% 和 27.8%，同批轨迹按指令重判后为 45.0% 和 47.2%。
- **对照** RLE-Bench (2609.34210)
- **边界** 替代规则由作者制定且只覆盖一个基准，需另设独立验收检验暴露规则带来的收益。
- **证据位置** §§3.1–3.4, 4.2, 5, Table 1, Fig. 5
- **下一步** 对同一条轨迹用隐藏规则与独立人工判断复评。

### [Embodied First Exam](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1) · S · L2

让 Agent 多试和给它真值是两种不同的评测权限，混用会改变对模型能力的判断。

- **原文证据** 391 项配对仿真任务中，Astra 的受控基线为 28%，单加精确状态查询至 45%，单加无限重置和存取快照至 53%，两者并用至 68%。
- **对照** RLE-Bench (2609.34210)
- **边界** 补充试错权限比开放真值更有帮助，但重置和读档被合并，需等预算拆分并另测无回退部署。
- **证据位置** §§2.1, 3.2, Fig. 11(a), Appendix G, Table 5
- **下一步** 将复位、快照和额外尝试次数分别控制。

### [PEAR](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1) · S · L2

将仿真奖励直接用于输出末端位姿的通用推理模型，训练对象扩展到了任务执行者。

- **原文证据** 直接训练模型从图像输出动作。保持场景和初态只换任务，PEAR 从 74.4% 降至 57.4%，对照策略从 96.9% 降至 0.75%。
- **对照** PyRUA-Coder 1.0 (2612.17172)
- **边界** 对照训练目标和数据不同。仅两种训练引擎，不能单独归功于 RL。
- **证据位置** §§3–5, Fig. 4b
- **下一步** 在同一仿真后端对照位姿动作和程序动作的吞吐与留出成功率。

### [PyRUA-Dex](https://arxiv.org/html/2611.33144v2#S4.T2) · S · L2

允许智能体保存并恢复中间状态，会改变它在一次研发中能攻克哪些阶段。验收用冻结程序从头跑整局。沙箱的状态恢复能力由此成为可直接做消融的研究变量。

- **原文证据** 五个 Bench2Dex 任务上，探索后程序的平均成功率为 54.2%。单独去掉中途恢复降至 14.4%，去掉共享记忆降至 27.9%，八个智能体改为一个降至 9.7%。每个程序每项测试 200 局。
- **对照** Cléo (2612.07934)
- **边界** 每种设置只探索一轮，能读取阶段进度，没有时间或词元上限。真机 86/110 另用了触觉、仿真修订和后续优化，不能据此估计中途恢复对真机的贡献。
- **证据位置** Table 2, §§3.3, 4.1, 4.3 and 5, Tables 4–5, Appendix A
- **下一步** 对齐时间、词元和仿真步数，独立开发多次。每次修订仿真后回测旧技能。

### [X-Harness](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1) · S · L2

同一模型换控制程序结构和干预时机就会改变结果，评测需要把模型与执行框架分开。

- **原文证据** 4,025 组配置共记录 489,380 次运行。逐子目标调用模型提高了困难任务恢复能力，但每回合约需十次查询。
- **对照** Astra baseline (2612.17522)
- **边界** 50 项任务中本地 35B 的在线补救总体不及离线程序，调用收益取决于模型。
- **证据位置** §3.2, §5.3, Fig. 8
- **下一步** 固定感知、时钟和预算，交叉替换模型与执行框架。

### [PCW](https://arxiv.org/pdf/2611.36808v1#page=8) · S · L2

用故障注入验证智能体编写的检查，再检测已达子目标失效并重做相关步骤。

- **原文证据** 六项 LIBERO-Pro 中，子目标确认后再被破坏，基线成功率 11%，同一套 PCW 程序关闭运行时预测为 14%，启用后为 29%。操作中扰动则由基线的 69% 升至 80%。
- **对照** 123 Rounds (2609.31760)
- **边界** 抽屉回弹到 0.055 米后要重新开抽屉并抓碗，回退靠重做子任务，多数确认后扰动仍未恢复。
- **证据位置** §§3.4, 4.3, Figs. 3–5, Table S4
- **下一步** 分别比较漏检、误报和最终恢复。

### [Harness²](https://arxiv.org/pdf/2611.41846v2#page=9) · S · L2

自主选择训练阶段、蒸馏教师并替换单个技能验收，能定位失败发生在哪次交接。

- **原文证据** 给充电器插入的五个阶段逐段换策略。全教师 28/28，学生接手前三段 20/28，接手最后两段 0/28。
- **对照** Cléo (2612.07934)
- **边界** 只测 14 个交接布局各两次，学生是早期版本。需要场景和物体模型。
- **证据位置** §§3.3–3.4, p.9 Table 4
- **下一步** 换陌生物体，逐段替换教师，并记录还需人工提供的任务条件。

### [USDCraft v2](https://arxiv.org/html/2612.03411v1#S4.T5.fig1) · S · L2

智能体根据交互失败修改资产编译器和检查规则。当验收程序也能改，尤其需要独立判分。

- **原文证据** 在 24 件开发物体上跑四轮，保留 24 项改动中的 20 项。两版各把 60 件留出物体生成两次，同用最终验收器时动作响应通过率从 64.4% 升至 76.4%。最终资产换回早期验收器是 73.8%。
- **对照** RoboSimReady (2612.00957)
- **边界** 演化只独立跑过一次。另报的可变形物体 90% 来自长期积累的系统。公开代码能核对物理检查，交互式自改进仍列入计划。
- **证据位置** §§3.2, 4.1–4.7, Tables 3, 5 and 18–19, App. D
- **下一步** 让两版生成器交叉使用两版验收器，再由人复核相同交互记录。

### [Agentic Data Curation](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1) · S · L2

当学生的失败能反过来驱动示范生成器改写时，数据质量可以用学习效果验收。

- **原文证据** 按教师程序节点定位学生首次偏离并反修程序、数据和训练，11 个单项各测 200 个留出场景，学生平均成功率从 31.3% 升至 98.0%，特权教师每项另测 500 个场景为 99.1%。
- **对照** ORCAs (2612.00846)
- **边界** 允许多次提交并查看留出成功率，亦可改训练时长和动作块，仍需盲测隔离数据修订本身的收益。
- **证据位置** §§3.2–3.4, 4.2, Tables 2–4, Fig. 4
- **下一步** 封存最终测试，再比较固定生成器和按学生反馈迭代。

### [Cléo](https://arxiv.org/html/2612.07934v1#S4.F7.sf2) · S · L2

Agent 构建任务、取示范、训练策略，部署后可退出控制回路，研发过程本身值得评测。

- **原文证据** 用特权状态生成训练数据，在学生失败处让教师接管，再按实机结果修订仿真，抓取仿真每版 70 次，Qwen 动作模型第四版成功 84.3%，直接控制的 Astra 为 65.7%。
- **对照** SimEX (2609.38982)
- **边界** 实机每版 60 次且物体不同，绳纸变形仍难重建，系鞋带等还需示例或人类指导。
- **证据位置** §§3.1–3.4, 4.1, 5, Figs. 6–7, 12–13
- **下一步** 对陌生任务记录需要人补充的资产和纠错次数。

### [StED](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1) · S · L2

同一状态分叉得到的失败与价值标签也能训练策略，值得重新衡量每个仿真步能产生多少有效监督。

- **原文证据** 在可恢复状态分叉采样并蒸馏动作价值，RoboTwin 十一项各 30 个留出场景的第二轮直接执行成功率为 74.14%，等交互独立采样仅 63.33%，只学树中成功轨迹为 71.82%。
- **对照** Code as DAgger (2612.10332)
- **边界** 真机六项由 69/180 到 104/180 比较的是完整方法与底座，仍需核算快照和分支搜索成本，分离其真机贡献。
- **证据位置** §§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6
- **下一步** 固定总成本，区分分叉、筛选成功和价值标签的作用。

### [Emelia](https://arxiv.org/html/2612.16207v1#S4.SS2.p1.1) · S · L2

训练引擎分数近似却跨引擎表现悬殊，过程筛查应进入自主扩充技能库的主循环。

- **原文证据** 在探索、PPO 跟踪与 DAgger 蒸馏中加入过程筛查，五项随机目标在 Isaac Gym 成功率从 76.7% 至 77.9%，零样本 MuJoCo 却从 40.7% 至 74.1%。
- **对照** Agentic Data Curation (2612.06252)
- **边界** 每轮用 40–120 个人工标签校准，33.4 个百分点来自跨引擎对照，真机另用部署策略和动捕。
- **证据位置** §§III-A, IV-A–D, Tables I–II, Fig. 5
- **下一步** 用相同部署策略做有无过程检查的真机对照。

### [RUABench](https://arxiv.org/html/2612.25287v2#S5.T2) · S · L2

v2 新增 GPT-6.3 Astra。与 6.2 相比，暂停时的子任务均分优势为 23.14 分，实时只剩 0.61 分。

- **原文证据** 统一 RPent 框架，73 个配置各 15 个固定布局。推理时从暂停物理切到实时运行，GPT-6.3 Astra 子任务均分从 46.59 降至 8.64，整任务成功率从 28.86% 降至 1.64%。
- **对照** RoboShadow (2612.09980)
- **边界** 同条件下 GPT-6.2 Astra 实时为 8.03 分、成功率 1.46%。Opus 每配置仅一个布局，不能按微小分差推断稳定排名。
- **证据位置** v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13
- **下一步** 配平布局和推理预算，分别测量观察延迟、指令生效时间与仿真失速。

### [TwinTrial](https://arxiv.org/html/2612.26425v1#S4.T3) · S · L2

五种世界模型的逐例一致率均低于真机复测，诊断单次失败前要先测两者。

- **原文证据** 七项任务、三个检查点共 419 次 Franka 试验。五个世界模型闭环逐次判断与真机一致率为 47.5%–52.3%，固定布局的真机重复试验之间为 71.4%。
- **对照** Narcissus (2612.26114)
- **边界** 真机本身也有波动。闭环结果包含视频判分误差，五个模型均非 TensorOrbit。
- **证据位置** §§3.3, 4.1–4.4, Table 3, Apps S4–S6
- **下一步** 真机重复测试，检查两边会接受哪些相同的程序修改。

### [EdgeRunner](https://arxiv.org/html/2612.29497v1#S4.T2) · S · L2

Agent 从起点和目标两端试写程序，依据失败记录决定哪里值得训练 RL，再生成训练起点和验收条件。仿真因此参与决定研发预算怎么花。

- **原文证据** 每种方法上限 48 小时，3 个种子、100 个未见配置。用 Opus 5.5 时，直接给 Agent 程序和 RL 工具两项成功率为 0% 和 42.3%，先探索再选训练段达到 83.7% 和 98.3%。
- **对照** Harness² (2611.41846)
- **边界** 只有两项任务。BoxBlock 比人工拆分耗时更长。真机 G1 用动捕，10 局中的部分完成记半分，0.90 与 0.80 是均分。
- **证据位置** §§IV-B–D, V-A–C, VI, Tables I–IV
- **下一步** 固定总算力和验收分布，比较程序探索、人工指定和直接选段各自节省的训练量及完整任务成功率。

### [RDUA](https://arxiv.org/html/2612.30328v1#S4.T2) · S · L2

让智能体联合搜索机械臂构型和控制程序可扩大可达范围，需同时检验运动规划。

- **原文证据** 每套任务一小时、最多 100 次仿真和 8 个本体。模块化联合设计平均成功率 60.38%，固定 Franka 选安装点 24.81%，允许延伸底座 36.18%。
- **对照** Cléo (2612.07934)
- **边界** 确定性仿真和真值工作区。困难任务联合设计仅 17.33%，移除规划 API 后总体降至 13.61%。实物装配展示不能验证部署成功率。
- **证据位置** §§3.2–3.3, 4.1–4.3, 5, Tables 2–5
- **下一步** 给重建几何和关节引入相同误差，按有效仿真次数和总用时重测各方案。

### [TSAF](https://arxiv.org/html/2612.32909v2#S5.T1) · S · L2

暂停物理会高估在线控制，却能让慢速 Agent 示范动态任务。把示范蒸馏后的真机结果单独验收。

- **原文证据** MuJoCo 只在执行时推进。GPT-6.2 Astra 每次决策中位耗时 5.6 秒，每项收集 20 条成功示范并扩到 1,000 条。三项 PiPER 真机任务各测 20 次，直接控制均为零，学生抓滚动球、投移动篮、接弹跳球分别成功 15、13、9 次。
- **对照** RUABench (2612.25287)
- **边界** 重建依赖背景和动力学。接弹跳球去掉真背景替换后为 0/20。20 条是筛出的成功示范，不能据此推算总采样成本。
- **证据位置** §§III-B–E, IV-B–C, V-A–B, Table I
- **下一步** 同预算比较暂停与实时示范，固定扩增和背景处理后测实时学生。

### [PRIME](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1) · S · L2

让编程智能体编写任务生成器和成功判据。训练轮数相同时，增加环境种类能改善多轮代码策略在未见基准上的表现。

- **原文证据** 27B 模型在 32、128、512 个 MuJoCo 程序环境上各更新 100 次，每次采用 256 条轨迹。LIBERO 零样本成功率为 30.7%、41.5%、56.5%，RoboCasa 为 16.7%、30.2%、33.3%。
- **对照** PEAR (2611.18562)
- **边界** 训练剔除全成或全败的组，总试错成本未配平。两基准均放宽控制步数。环境经人工审核，未验证智能体能自主改进训练流程。
- **证据位置** §§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7
- **下一步** 固定总采样步数和算力，比较扩充环境种类与重复采样原有环境。

### [Litchi](https://arxiv.org/pdf/2612.38163v1#page=11) · S · L2

开发智能体可以给模拟器补写求解器，后续任务还能复用。

- **原文证据** 依接入顺序每 25 项任务中，需新增求解器的有 17、8、6 项。另七项受控测试中复用既有工作快了 5.2%。三项冻结策略真机测试分别通过 30/30、19/20 和 8/10。
- **对照** HiPhys-RSI (2612.35965)
- **边界** 人参与物理行为审核。任务顺序未随机化，只有三项报告了上述真机测试。
- **证据位置** §§3.1, 5–6, 8, Fig. 10, pp. 11–12
- **下一步** 用新接触情形比较新旧求解器库，同时复测老任务。

### [SimuGuard](https://arxiv.org/html/2610.41857v2#S4.SS3) · S · L3

同一物理异常既可能制造成功，也可能导致失败。局部干预、无异常对照和修复后重新闭环三组证据说明，评测平台需要能把物理误差与策略误差分开。

- **原文证据** 复算五项 RoboTwin 任务中 LingBot-VA 的 59 条报警回放。仅对被弹出物体在异常前 100 毫秒至后 200 毫秒限速分离至 1 米每秒，挽回 21 局、损失 10 局，成功数从 216/260 变为 227/260。97 条未报警对照的判定均未变。另改碰撞检测阈值后，新跑闭环从 89/100 升至 98/100。
- **对照** Embodied Bench MuJoCo (embodied-bench-contact-audit)
- **边界** 回放在物理状态分歧后仍沿用录制动作。RoboDojo 人工复核 100 条报警，加权精确率仅 29.9%。碰撞阈值的成因只在 RoboTwin 上追溯过。
- **证据位置** v2 §§3.2–3.6, 4.2–4.6, Tables 5, 11, 15, 24–25, 35. narrow_episodes.csv body@1.0, narrow.csv rows 14 and 91, narrow_replay.py lines 151–255
- **下一步** 从重置开始回放，核对干预前的轨迹。保留未报警对照，再让策略重新闭环执行，分别统计挽回与损失。

### [RoboSimReady](https://arxiv.org/html/2612.00957v1#S6.SS1.p3.1) · S · L3

用加载、物理交互和机器人可操作性逐级验收生成场景，让 Real2Sim 质量可独立测量。

- **原文证据** 用成对的正常与损坏资产校验评测器，再逐级检查智能体重建场景，MuJoCo 与 Isaac Sim 中成功加载的公开房间有 67%–71% 的尝试能抵达目标，但开启操作仅成功 89/3,213。
- **对照** Narcissus (2612.26114)
- **边界** 脚本规划器和辅助安装影响通过率，需另测这些判据能否预测策略训练与真机迁移。
- **证据位置** §§3.1–3.3, 4.2–4.3, 6.1, 7, Fig. 5 · b435282 / workcell.py
- **下一步** 用相同资产重跑新旧探测，再核对机器人能否实际完成交互。

### [Smoke Before Fire](https://arxiv.org/html/2612.24820v3#S4.T3) · S · L3

加入未告警样本与同状态分支，可以让原策略完成恢复，并识别接管带来的损失。

- **原文证据** LIBERO-10 全部 10 项各 20 个初态，统一 520 步。首次报警后由 DeepSeek 接管，37 次介入挽回 12 次、损失 2 次，冻结 π₀.₅ 的 155/200 提至 165/200。挽回中 4 次由交还后的原策略完成。
- **对照** Fast monitoring (2612.26338)
- **边界** 等待模型时物理暂停。较 SAFE-MLP 高 3 个百分点，95% 区间为 −2 至 +8。v1 仅统计 4 项任务的 66 次报警，预算也不同。
- **证据位置** v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17
- **下一步** 保留全部初态和原始控制流，改为推理期间物理继续运行，再算净收益与恢复代价。

### [RoboNemesis](https://arxiv.org/html/2612.35259v1#S5.T1) · S · L3

固定题库满分后仍能找出大量可解的失败初态。独立验收可按候选程序主动选题，并由另一求解器证明题目可解。

- **原文证据** 32 项任务、9 个编程模型、3 套框架。复算表 I，490 个满分程序中仅 124 个经两位测试者搜索均未发现失败，366 个至少失败一次。每位测试者各做 5 轮，每轮最多 60 个合法实例。
- **对照** RLE-Bench (2609.34210)
- **边界** 程序能读物体真值，测试者能读程序。366/490 是搜索后暴露问题的程序占比。等成本随机对照、用失败反馈再训练和真机迁移都列为后续实验。
- **证据位置** §§III–VI, Table I, Figs. 3–4
- **下一步** 保留固定盲测成绩，另在相同调用预算内比较随机抽样、边界采样和针对程序选题的检出数。

### [World-model RL](https://arxiv.org/pdf/2612.35592v2#page=30) · S · L3

智能体从视频构造练习任务，世界模型内训练改善真机表现，扩量时需逐项查回退。

- **原文证据** 228 个真机任务每项 5 次。RL 前成功 474/1,140，训练 1,024 项后为 806/1,140。复算表 6，从 256 扩到 1,024 个训练任务时，65 项提高、122 项持平、41 项下降。
- **对照** PRIME (2612.33800)
- **边界** 每项训练任务的采样量固定，总采样量同步增长。每项真机测试重复相同初态。分层 Agent 的长程实验另测了四项任务。
- **证据位置** §§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36 and Fig. 6b
- **下一步** 固定总采样量，分别改变任务数与每题起点数，对退步项换布局复测。

### [TouchICL](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1) · S · L3

同一次技能库更新可以修复失败，也会让原先成功的场景退步。公开数据逐版保留了这两类变化。

- **原文证据** 在同一组 120 个留出场景，五版技能库依次通过 89、101、95、91、94 次。相对初版，第一轮修复 18 个、退步 6 个，第四轮修复 17 个、退步 12 个。另一组 175 对首次报警实验中，继续执行成功 119 次，打断成功 131 次。
- **对照** TouchMem (2612.01109)
- **边界** 演化实验只在 12 项已知任务留出种子。真机试验由人判分，保护设置有差别，未逐版比较技能库。
- **证据位置** §§3–4, Fig. 5, Tables 1, 5–6, App. B.4 and release CSV
- **下一步** 只用开发集选版本，另在未见任务一次验收，记录配对退步并独立判分。

### [RUA-R1](https://arxiv.org/html/2612.41437v1#S5.T4) · S · L3

一局跑多久、同组尝试能否产生学习信号，都会改变最终入训的分布。仿真平台选择和调度因此会影响训练设计。系统逐局释放资源，再给过滤后仍有效的样本组分配配额。

- **原文证据** 同一 Qwen3.8-27B 训练 65 步，保留 1,500 个 LIBERO 场景，加入两项 RoboDojo 任务。过滤后的训练批次中，LIBERO 占比从 100% 降到 63.8%。完整 LIBERO-PRO 成功率从 79.0% 升至 83.1%，RoboTwin 从 49.0% 降至 47.0%。
- **对照** PEAR (2611.18562)
- **边界** 任务、相机、本体和引擎一起变。表 4 的五平台和七平台分别训练 78 步和 200 步，后者还改变了课程。真机提速 3.1 倍仅测一项分拣任务，每个模型三次都成功。 标准 LIBERO 训练与评测的种子区间在公开说明中相交，实际清单是否重合待查。
- **证据位置** §§3.4, 4, 5.1, 5.3, 5.6, Tables 3–5, 8–10 and Figure 11 RLinf buffer 979–1049, RPent evaluation manifest 1–35.
- **下一步** 跨引擎对齐任务和本体，逐池记录派发、淘汰、过期和实际入训组数。分别固定 GPU 时数和更新次数比较迁移。

### [RUA-RSI](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/5db2c9110bfa2d45ad565d6824f2f15307d2d221/assets/RUA-RSI.pdf#page=5) · S · L3

同一场景的预演与跨场景的积累有独立对照。新会话拿到的是练过的流程和技能，执行时还得重新观察。

- **原文证据** Opus 5.5 在 640 个留出场景上一次写完、在线执行、自建仿真预演、带通用经验预演依次为 63.3%、67.8%、79.7%、83.6%。在相同 540 个场景上，从同一通用经验出发，逐题传递经验把 83.9% 提至 86.7%。
- **对照** RUA-Arena (rua-arena)
- **边界** 预演平均另用 7.8 分钟。与在线执行逐场配对的只有 540 场。跨题保留会检查技能能否编译，该环节未要求旧任务回归通过。
- **证据位置** 27 December PDF pp. 5–7, Tables 1, 4, 6 and A1–A4, A6. Updated related work pp. 1 and 10. Prior continual.py 120–139.
- **下一步** 对齐总时间与模型费用，在新任务序列上比较只读与可写经验库，再复测旧任务。

### [Demo-SCORE](https://arxiv.org/html/2503.03707v2#S5.T3) · A · L2

从初始策略的实际成败中学习哪些专家成功示范更适合这个学生。

- **原文证据** ALOHA 仿真插销的脚本示范全部成功，部分抓姿遮挡相机。用 ACT 四个检查点各试 100 次训练分类器，重新筛选训练后，跨混合比例平均从 58.9% 到 90.8%。各试 10 次为 87.7%。
- **对照** FOCUS (2612.29411)
- **边界** 每次仿真评测 256 回合，报告多次评测的最佳值。全败时二元监督缺正例。
- **证据位置** §§IV, V-A–D, Tables I and III, Apps. A-A, A-F
- **下一步** 固定评测检查点和试跑预算，比较完整成败与子任务进度。

### [Soft-body Real2Sim-Eval](https://arxiv.org/html/2511.04665v2#S4.T1) · A · L2

策略相关性提高仍有大量回放判错，软体仿真应分别验收排名和单例一致性。

- **原文证据** 拟合物理后，毛绒玩具装箱的相关性从 0.694 升至 0.944，绳索任务从 0.832 升至 0.901。另一组装箱回放中表 VIII 的 300 例有 62 例成败不一致。
- **对照** R2S-Eval (2609.03276)
- **边界** 附录描述 320 次玩具回放，混淆表合计 300 次。跨权重相关性和单次动作回放检验的性质不同。
- **证据位置** §§III–IV, Tables I and VIII, Appendix B.2
- **下一步** 公开配对回合编号，解释未匹配的回放。

### [Sim–real co-training](https://arxiv.org/html/2604.13645v1#S4.T2) · A · L2

固定配比后对齐可帮忙也可有害，合成数据配比应和对齐方法联合评测。

- **原文证据** 按表 2 固定混合比例跨三项真机任务求和。加最优传输对齐后，w=0.016 时成功次数从 41 变 34，w=0.1 时从 33 变 41，w=0.3 时均为 30。每组分母为 90。
- **对照** INVAR (2612.23888)
- **边界** 每项任务用了 50 条目标域示范及合成源轨迹。作者汇总允许各任务使用不同配比。该实验没有直接复现 INVAR。
- **证据位置** §4.2, Figs. 5, 7–8, §5.2, Table 2, Appendix D.6
- **下一步** 固定各档混合比例，将外观与质量、摩擦分开变化，对照表征对齐程度与实际控制结果。

### [WorldComposer](https://arxiv.org/html/2604.15805v2#S4.T2) · A · L2

只换场景时两项为 53%、38%，只换物体时为 40%、45%。部署时预计哪一项会变，直接影响合成数据该怎么选。

- **原文证据** 三项真机任务中，扩散策略用 50 条真机示范加 50 条场景和物体变体训练，未见场景、未见物体的平均成功率分别为 55%、48%。维持比例，换成原始复刻场景为 33%、35%，随机化光照和纹理为 48%、40%。
- **对照** SplatWorlds (2612.40948)
- **边界** 每种配置做 20 次真机试验。两列分开测场景变化和物体变化。汇总仿真与真机的相关系数为 0.91，无法据此估算单个场景选对策略的概率。
- **证据位置** §§3.3, 4.1–4.3, Table 2, Fig. 6b, §5 limitations
- **下一步** 固定轨迹预算，在真机上分别测试换场景、换物体和两者同时变化，用独立起点验收。

### [HARBOR](https://arxiv.org/html/2606.08610v1#S4.T3.6.1.8) · A · L2

从仿真代码库和任务规格出发自动设计奖励、调算法，便于核算完整 RL 研发成本。

- **原文证据** 通过专项智能体、可运行验收及经验复用自动开发 RL，在 ManiSkill 推块五个环节各试十次，HARBOR 通过 48/50，移除经验后仅 32/50。
- **对照** Cléo (2612.07934)
- **边界** 分母是阶段测试，去掉验收时 RL 集成自报 10/10 仍含渲染缺陷，不能据此推断完整训练作业成功率。
- **证据位置** §§3, 4.3, 5, Table 3
- **下一步** 将最终策略独立重跑，计入集成失败和重试成本。

### [STAIR](https://arxiv.org/html/2606.15587v3#A1.T7) · A · L2

把关键阶段的减速和刻意制造可恢复偏差分开，检验两种采集决策。

- **原文证据** 独立的 π₀.₅ 数据实验用双臂 PiperX，六项任务每种条件各 100 条示范、15 次测试。流畅示范 52.2%，只减速 58.9%，只加入纠偏 64.4%，两者并用 67.8%。
- **对照** LATCH (2612.38887)
- **边界** 示范条数和训练预算相同，帧数不同。这组结果来自数据消融，不能归给 STAIR 架构。
- **证据位置** §§4.1–4.2, 6 and App. A.3, Table 7
- **下一步** 同时匹配关键阶段帧数，检查新偏差能否恢复。

### [Guava](https://arxiv.org/html/2606.18363v3#S3.SS2.p4.1) · A · L2

中途注入故障再蒸馏主要改善未见任务，已见推篮退化要求保留回归集。

- **原文证据** 从 MuJoCo 中间状态注入故障并蒸馏教师恢复行为，Guava-4B 在八个未见任务各 30 次成功率由 77.1% 升至 90.8%，七个已见任务从 81.9% 到 82.9%。
- **对照** Robo-Harness K1 (2609.29389)
- **边界** 已见推篮任务反从 86.7% 降至 66.7%，单视角和共用桌面工具也限制遮挡与高频动作。
- **证据位置** §§2.2–2.3, 3.2, 3.4, Table 2
- **下一步** 固定交互预算，只换一个训练因素。

### [RATs](https://arxiv.org/html/2606.19419v1#S4.SS4.p1.1) · A · L2

固定执行器对照主动、随机与不练习，可判断算力应投向何种练习。

- **原文证据** 按新颖度和难度自选练习并保留技能与失败记录，固定 CaP-Agent0，在 LIBERO-PRO 60 项各 10 次测试中，50 轮主动练习、随机练习和无练习分别成功 32.3%、24.7% 和 23.2%。
- **对照** ASPIRE (2607.00272)
- **边界** 换到 RoboSuite 后双臂交接从 12/50 降至 10/50，任务选择的收益与执行器升级需分开算。
- **证据位置** §§3.2–3.4, 4.3–4.4, Tables 3–4
- **下一步** 冻结产物，用新会话比较旧任务和未见任务。

### [ENPIRE](https://arxiv.org/html/2606.19980v2#S3.SS1.SSS0.Px1.p1.1) · A · L2

实机并发缩短调通时间也增加资源消耗，给出真机研发排程的关键对照。

- **原文证据** 人工校准复位和验收接口后，编程智能体直接用真机反馈改策略，Push-T 从一机一智能体扩到八组，达到归一化 1 分约从 5 小时缩至 2 小时。
- **对照** SimEX (2609.38982)
- **边界** 三种智能体仿真均能完成 Push-T，真机有两种失败，扩容又降低单机利用率并推高令牌成本，需按同一目标核算总资源。
- **证据位置** §§2.1–2.2, 3.1–3.3, 4, Fig. 7
- **下一步** 分列首次完成、重试完成和人工复位成本。

### [Zetta ζ](https://arxiv.org/html/2608.16590v1#S4.SS6.SSS0.Px2.p1.1) · A · L2

提高总吞吐也可能让单回合变慢，仿真调度必须同时报两种时间。

- **原文证据** 用常驻环境和推理进程异步调度及动态合批，LIBERO Goal 八张 A100、并发 16 时，同检查点吞吐从每分钟 2.88 回合升至 22.09。
- **对照** DexScale (2612.04162)
- **边界** 并发从 32 到 64 只从 32.8 增至 35.1 回合每分钟，单回合延迟却从 57 秒升至 95 秒，且在线阶段无逐步大模型调用。
- **证据位置** §3.3, §4.6, Figs. 14–15
- **下一步** 在相同负载下测每小时有效回合及尾延迟。

### [BATON](https://arxiv.org/html/2608.16889v3#S4.T3.2.3) · A · L2

固定探索后删去交接条件，阶段分掩盖整链退化，技能库应保存入口条件。

- **原文证据** 固定分层探索，RoboMemArena 26 项各十个留出种子，删除交接入口条件使成功率从 63.5% 降至 30.4%，删除调用前检查降至 47.3%。
- **对照** Boundary-aware policies (2611.32238)
- **边界** 每项先在一个参考种子探索，去掉交接条件后阶段完成仍有 64.6%，阶段分可能掩盖整链失败。
- **证据位置** §§3.3, 4.1, 4.3, Table 3
- **下一步** 从上游真实终态采样，测下一阶段和整任务。

### [InstructMove](https://arxiv.org/html/2608.22990v1#S4.T4) · A · L2

在同一场景分别改换目标和移除有效指令，可以区分选错目标与无目标仍动手。

- **原文证据** 固定 100 个含未见实例的 PiperX 仿真场景，π₀.₅ 按原指令抬起指定物的比例为 48%，改指另一可见物时为 53%。指令提到不存在的物体时，仍有 66% 的回合抬起了某个物体。
- **对照** RoboMetriX (2612.08560)
- **边界** 论文只报各条件的汇总率。无效请求跑满时限，有效请求抬起目标后可提前结束。真机另测训练数据配比。
- **证据位置** §§3.3–3.4, 4.1–4.4, Tables 3–5, §5
- **下一步** 逐起点报告两条有效指令是否都执行正确，并用等长观察窗口统计误抬。

### [RAPID](https://arxiv.org/html/2609.30249v1#S6.SS2.p1.1) · A · L2

同加合成场景后两套程序表现方向相反，扩增前应联测技能表示与验收。

- **原文证据** 从单次示范重建交互场景、组合物体相对运动，在八项非抓取操作各 50 个新场景上按隐藏标准评测三轮，加合成场景变化后仿真均值从 53.2% 到 75.9%。
- **对照** Dataset as Policy (2612.14378)
- **边界** CaP-Agent0 同样增加场景变化却从 14.6% 到 12.6%，扩充场景的效果依赖程序与验证方式。
- **证据位置** §§V-A–C, VI-A–B, Table II
- **下一步** 按相同示范和调试预算复测。

### [Causeway](https://arxiv.org/html/2609.30913v1#S5.T1) · A · L2

到达熟悉的姿态和从该姿态完成任务可以分开测。干预实验检验了如何让现有策略重新接手。

- **原文证据** LIBERO-Goal 上选取 71 对涉及不同物体的任务，在三种时机切换，每个模型共测 5,112 次。冻结权重，调节动作表征，引导机械臂回到示范中的接手姿态。相对直接换指令，目标任务成功率在 OpenVLA-OFT 上从 3.4% 提至 64.5%，π₀.₅ 从 26.0% 提至 61.6%，GR00T N1.5 从 9.9% 提至 47.5%。
- **对照** Executable but Not Composable (2612.30380)
- **边界** 仅判新目标。第一项任务会改变目标布局的 5 对被排除。引导需要解码器梯度、任务坐标和示范。在 A100 上，回到接手区域期间每个动作块的推理耗时升至原来的 2.5–2.8 倍。
- **证据位置** §§III-A–B, IV-A–B, V-A–B, Tables I–II, §§VI–VII
- **下一步** 分开评估接近、抓取和完成后的切换。让物理时间持续推进，分别记录进入接手区域、完成新目标、保留原目标和实际耗时。

### [FIND](https://arxiv.org/html/2609.32069v2#S4.SS2.SSS0.Px3.p1.1) · A · L2

按近期失败安排可衔接真机任务，独立复验提升且量出人工复位负担。

- **原文证据** 按场景与近期表现安排可衔接任务，冻结 VLA 训练残差策略，八项各 20 次独立人工验收，五次运行平均成功率从 55% 升至 71.9%。
- **对照** ENPIRE (2606.19980)
- **边界** 依赖预定义且可逆或互补的任务，一次六小时真机运行仍需人工恢复 30/456 回合。
- **证据位置** §§III-B–C, IV-B, V, Fig. 3, Table II
- **下一步** 记录从空项目到可部署结果的人工干预。

### [F4R](https://arxiv.org/html/2609.35575v3#S4.SS2) · A · L2

从真机失败中选出下一轮仿真应随机化的参数。

- **原文证据** 四项改进任务各 20 个真机初态，已知故障的新配置中，广泛随机化成功 62/80，同等训练与采样预算下针对性随机化为 72/80。16 次变化中仿真有 14 次判对升降方向。
- **对照** RoboRAS (2612.12589)
- **边界** 工作区需人工核验，新配置未覆盖全新故障类型。
- **证据位置** §§3.2–4.7, Tables 1, 2, 4–5, Fig. 4
- **下一步** 留出整类故障，并检查其他任务有没有退步。

### [ECT](https://arxiv.org/html/2609.39971v1#S5.SS2.p1.1) · A · L2

保持指令不变而改变所需动作，可以检查策略是否仅凭文字复用熟悉路径。大部分改善来自布局覆盖。

- **原文证据** 每个模型用 400 条 UR5e 示范。未见位置上，单布局重复训练成功 3/40，同指令四种布局为 30/40，再配对训练为 35/40。原布局依次为 40、37、37 次成功，各测 40 次。
- **对照** PEAR (2611.18562)
- **边界** 仅后两组固定了布局混合比例。换位测试另训了排除重叠布局的模型，不能合并分母。
- **证据位置** §5.2, Tables 2–4 and Appendix H.1, fixed-budget UR5e experiment
- **下一步** 在每个布局上交叉测试两种指令，固定采集成本并重复训练。

### [Recova](https://arxiv.org/html/2610.01178v1#S4.SS2.SSS0.Px2.p1.1) · A · L2

把训练时干预和部署时恢复拆开，才能分清策略本身学会了多少。

- **原文证据** 将任务策略训练和运行时恢复技能分开，四项真机各 20 次，原策略平均成功率 23.8%，DAgger 后 77.5%，再启用恢复达到 87.5%。
- **对照** Recovery practice (2612.18043)
- **边界** 统计采集干预时恢复通过即结束当前回合，恢复后重做另算，且人工弃用回合不在分母。
- **证据位置** §§3.1–3.4, 4.2, Table 3, Fig. 4
- **下一步** 按连续整任务复测，纳入丢弃和重开的回合。

### [OpenRUA](https://arxiv.org/html/2610.02459v1#S4.SS2.p2.1) · A · L2

直接开放 ROS 2 观测与控制，能测出额外工具封装到底贡献了多少。

- **原文证据** 用 ROS 2 文档和可改脚本搭工作区，Opus 5 在 CaP-Bench 与 LIBERO-PRO 分别达 99% 和 87%。
- **对照** HexaShell v4 (2610.23479)
- **边界** 两项是仿真成功率，说明简化框架能用，真机接口成本仍待测。
- **证据位置** §3, Table 1, §5
- **下一步** 统一由 Agent 宣告完成后重新比较。

### [Skill2Real](https://arxiv.org/pdf/2610.02788v2#page=8) · A · L2

固定模型和接口后，任务组合层让真机抽屉从零到半数成功，局部技能仍不足。

- **原文证据** 固定 Astra 和共用接口，四项真机各 20 次，空库、仅局部技能和加入任务组合层的平均成功率为 27.50%、56.25%、78.75%。
- **对照** Cléo (2612.07934)
- **边界** 只有完整层级完成过抽屉操作，成功率仍仅 50%，共用接口下的感知、标定与控制依赖各本体实现。
- **证据位置** §§3.1–3.4, 4.4, 5.2, Table 1
- **下一步** 记录从空项目到可部署结果的人工干预。

### [WAMJET](https://arxiv.org/html/2610.03797v3#S5.T2) · A · L2

HARBOR 自动开发强化学习策略。WAMJET 让编程智能体优化已训练策略的推理代码，逐次核对输出、缓存状态和留出任务，再保留或撤销修改。

- **原文证据** 表 II 在 H100 上比较三种编程智能体与四个模型。GPT-6-astra 优化 LingBot-VA，上游热推理 5323.6 ms，独立优化 966.7 ms，有 WAMJET 指导的两轮分别为 634.9 和 534.9 ms。另测 B200 上的 OpenWAM，原版与同精度优化版从 87.25 降至 32.69 ms，LIBERO-plus 成功率 69.27% 和 69.24%。
- **对照** HARBOR (2606.08610)
- **边界** 9.95 倍相对上游，对独立优化约 1.81 倍。热计时排除加载、编译和图捕获。表 II 未列逐回合结果或实际搜索开销。评测时指导固定，未验证跨任务自演化。
- **证据位置** §§IV-B–C, V-A–E, VI, Tables II–V, Fig. 3
- **下一步** 在相同算力和搜索时间下独立重复开发，用保密的同起点评测复核任务退化，同时记录被撤销的候选与总开发成本。

### [Video2World](https://arxiv.org/html/2610.04432v3#S10.T15.4.3) · A · L2

把生成的场景和控制程序互换，能揭露互相抵消的误差。

- **原文证据** 互换视频重建场景与动作后，在参考动作可行的 B 组中，自建场景配自编动作成功的 63 条记录仅 12 条同时通过两项交叉测试，30 条两项都失败。
- **对照** 3DSceneBench (2612.25847)
- **边界** 诊断限定能配对的记录，动作对齐使用特权位置，重现示范仍不足以证明未见动作下的物理正确性。
- **证据位置** §§3.3, 10.1, Tables A13, A15, §13
- **下一步** 在未见动作和接触参数下重复交叉执行。

### [EmbodiedSmith](https://arxiv.org/html/2610.07969v1#S4.T4) · A · L2

固定示范时长下混合布局改善随机测试却损害简单任务，直接影响采样配比。

- **原文证据** 书房和厨房共十项任务。π₀.₅ 用 20 小时固定布局或各 10 小时固定与随机布局训练。混合后随机测试平均成功率从 7.2% 到 40.2%，简单测试从 61.2% 到 50.8%。
- **对照** InterHarness (2612.29980)
- **边界** 布局混合对照没有独立检验改写训练流程的递归增益，程序生成成功率不能替代学生评测。
- **证据位置** §§4.2–4.3, Tables 3–4
- **下一步** 保持示范时长和策略不变，交叉测试各代任务生成器在新旧分布的效果。

### [USDCraft](https://arxiv.org/html/2610.11322v1#S4.T4) · A · L2

在重建有误的抽屉上也能学会拉开动作。真机对照能区分仿真里同分的生成器。

- **原文证据** 同用网格、图像和 Astra，Mini Workflow 与 USDCraft 在仿真里都能拉开抽屉 20/20 次。UR7e 真机分别为 0/20 和 18/20。每种可行组合各用 200 条示范训练独立扩散策略。
- **对照** USDCraft v2 (2612.03411)
- **边界** 仅三项任务，每格真机 20 次。几何分析只是多项改变之一，无法归因到单一模块。
- **证据位置** §§3–4, Table 4 and App. E
- **下一步** 固定训练流程，分别测把手和关节轴偏差与真机成功率的关系。

### [SpatialHarness](https://arxiv.org/html/2610.12457v2#S4.SS3.p3.1) · A · L2

在线同步的模拟场景还能作为机器人运行期间可查询的空间状态。

- **原文证据** 用真机 RGB-D 修正持续推进的 MuJoCo 场景，FR3 插头与汉诺塔各 15 次，Sol 直控从无辅助 6.7% 到仅传播加空间查询 33.3%，再纠偏达 43.3%。
- **对照** RehearseBot (2612.24939)
- **边界** 直控汉诺塔仍只成功 6.7%，场景几何和位姿准确度限制虚拟视角的收益。
- **证据位置** §§3.2–3.3, 4.1, 4.3, Table 3
- **下一步** 分开测同步校正、额外视角和重建延迟。

### [LIBERO-Industry](https://arxiv.org/html/2610.16782v2#S4.SS2.p1.1) · A · L2

把新转移的工件与原有工件的保留分开，避免把初态库存算成机器人产出。

- **原文证据** 五个策略各测 36 项、每项 10 个初态，整单全为 0/360。π₀.₅ 终态槽位有效率 12.5%，初态已有 12.31%，目标工件转移率仅 0.4%。
- **对照** LIBERO-Dynamic (2610.24579)
- **边界** 另在 0.05 m/s 真机传送带上更换仿真数据，目标转移从 3/72 升到 17/72。两组各 24 次、每次三件，真实示范同为 95 条，仿真示范数量也改变了。
- **证据位置** §§3.4–3.5, 4.1–4.4, Table 3, Fig. 4, Apps. C.2, E.4
- **下一步** 按固定工件 ID 报告新增、保留与丢失，再对齐仿真示范规模重测迁移。

### [SEAR](https://arxiv.org/html/2610.18792v2#S3.SS1.p4.1) · A · L2

相同预算下分离长会话和跨题继承，能排除把更多调试时间算成演化收益。

- **原文证据** 同预算拆开长会话和跨任务继承。五类任务中，Sol 由长会话多得 2.9 分，其余四模型多得 14.5–31.9 分。
- **对照** Harness evolution study (2609.39304)
- **边界** 验证分在开发时可见，测试集只评一次。首次成功是否落在短会话内会影响结论。
- **证据位置** §§2.4, 3.1–3.2, Table 5
- **下一步** 匹配起点、判分和尝试次数。

### [Who Improves the Robot?](https://arxiv.org/html/2610.18842v1#Thmdefinition2) · A · L2

明确如何对照新旧学习流程，为递归自改进主张提供可检验的门槛。

- **原文证据** 作者将严格的递归增益列为 L5。系统须自主修改并沿用改进流程，用真机或物理仿真的交互作依据。在相同起点、经验和预算下，后续新流程训练出的系统须在独立跨任务评测中优于旧流程的产物。
- **对照** RSI survey (2612.06775)
- **边界** 这是综述提出的判据。所评工作未满足全部条件，不能据此断言后来的系统也做不到。
- **证据位置** §§2.1, 2.3, 6.2, Definition 2, Fig. 3
- **下一步** 冻结留出任务与评分器，比较新旧练习生成器各自训练出的恢复策略。

### [AutoRSR](https://arxiv.org/html/2610.20336v1#S4.T1) · A · L2

等量合成示范明显落后，扩量才接近遥操，估算替代成本必须看学习曲线。

- **原文证据** PiperX 三任务每项每组 15 次真机测试。100 条示范时，遥操与合成的三项成功率分别为 26.7/46.7/60% 和 0/0/6.7%。合成扩到 1,000 条后为 73.3/80/86.7%。
- **对照** PyRUA-DataFarm (2611.05320)
- **边界** 抓取后物体与末端刚性绑定，倾倒任务无需真实液体。扩量结果不能说明单条示范等值。
- **证据位置** §§III-C–D, IV-A–D, Tables I–V, VII–VIII
- **下一步** 在等量条件下比较接触筛查和简单重放。

### [AdaRSI](https://arxiv.org/html/2610.20474v2#S5.SS3.SSS0.Px3.p1.1) · A · L2

先试修改调用方式，再训练缺失技能，可以判断何时值得动用训练资源。

- **原文证据** 先调整调用条件，仍不可靠才采集示范训练专用策略，五项任务各 50 次中成功数从 70 经流程修改至 82，再经权重更新至 95。
- **对照** Harness² (2611.41846)
- **边界** 权重更新让分瓶从 14/50 升到 27/50，却让洗水果从 22/50 降到 16/50，需逐项回归。
- **证据位置** §§4.1–4.3, 5.3, Tables 4–5
- **下一步** 复测旧技能并给出每次更新的完整开销。

### [LIBERO-Dynamic](https://arxiv.org/html/2610.24579v1#S4.SS2.p3.1) · A · L2

控制同一策略的动作队列，可以区分没有动作可用与仍在执行过时动作。RUABench 在 Agent 层测实时损失，这里可以单独改变队列长度。

- **原文证据** 40 项任务，每种配置 1,800 个动态回合。π₀.₅ 采用校准的 147 ms 推理时间，异步 K 从 1 增到 4、6，每千步队列断供从 828.3 降至 329.5、0，成功率从 0% 升至 23.9%、48.4%。K 为 16 时仍不断供，成功率降到 39.3%。
- **对照** RUABench (2612.25287)
- **边界** 目标按指定轨迹运动，固定推理时长无法覆盖负载造成的抖动。K 为 6 只在这组测试点中最佳。
- **证据位置** §§3, 4.2, 5, Fig. 4, App. A
- **下一步** 同起点回放引擎的真实耗时分布，按队列长度分别记录断供、观测年龄与完成率。

### [DiscoDemo](https://arxiv.org/html/2610.32093v1#A6.T7) · A · L2

在训练仿真教师时就鼓励不同的成功路径，检验固定条数下多样性是否有用。

- **原文证据** 同一 π₀.₅-DROID 学生每任务 3,000 条成功示范。关闭多样性目标的 P-RFCL 和完整方案在四项 FR3 任务各测 20 次，合计分别成功 31/80 和 62/80。
- **对照** ORCAs (2612.00846)
- **边界** 真机只用预选的第一个训练种子，依赖特权状态、重置和明确的成功条件。
- **证据位置** §§3.2–3.4, 4.1–4.5, App. F.1 Tables 7–8
- **下一步** 固定同样的成功轨迹数和生成时长，增加训练种子和接触任务。

### [VerifLM](https://arxiv.org/html/2611.03268v1#S5.SS5.p2.1) · A · L2

同一真机任务对比单模型与多参数验证，支持将参数不确定性纳入动作筛选。

- **原文证据** 在编辑图推得的目标位姿附近采样，按多组尺寸与物理参数做 MuJoCo 验证，九项 KUKA 真机任务各 24 次，成功从单模型 92/216 提升至 130/216。
- **对照** RehearseBot (2612.24939)
- **边界** 多模型能缓解参数误差，重建若漏掉关键接触结构，候选仍可能全部失效。
- **证据位置** §§IV-F–G, V, Table VI
- **下一步** 从相同状态执行备选方案，核对预演排序。

### [Diagnosis-Guided Adaptive Recovery](https://arxiv.org/html/2611.04226v2#S5.T2) · A · L2

同一扰动下对照复用原程序、调用预设恢复技能和大模型重规划，能区分哪些物理变化值得增加规划开销。

- **原文证据** LIBERO-Disturb 中 Encore 的 891 个受扰案例里，局部恢复、仅重规划和按诊断组合分别成功 69.36%、65.77%、79.01%，含失败的平均用时为 10.57、36.37、28.08 秒。路径受阻时，局部恢复与组合的成功率为 20.00% 和 73.33%。
- **对照** PCW (2611.36808)
- **边界** 每回合只安排一次扰动。另有 ARX X5 两项任务共 200 次含干净条件的试验。v2 核心结果在 12 月 18 日仓库论文已有，v1 正文的 801 例口径不同。
- **证据位置** §§III–VI, Tables I–V, v1 App. B Table S6
- **下一步** 从相同故障状态分支，固定总时间和步数，分别计算触发、实际受扰、挽回与误伤。

### [PyRUA-DataFarm](https://arxiv.org/html/2611.05320v1#S6.SS1.p1.1) · A · L2

把任务校准、仿真动作、合成画面和复核分别计费，可比较数据生产的固定与边际成本。

- **原文证据** 先探测仿真技能再用真实图像渲染相同动作，每项 100 条示范微调 π₀.₅，五项各 20 次真机换桌布和灯光测试中成功 87/100，常规仿真随机化为 21/100，遥操作为 46/100。
- **对照** ORCAs (2612.00846)
- **边界** 每条验收数据均摊成本从百条规模的 1.06 美元降到千条规模的 0.83 美元，但最低价适配方案曾放过关节超速。
- **证据位置** §§4.3–4.6, 5, 6.1–6.2, Fig. 4, Table 4
- **下一步** 按相同学生模型和真机验收门槛比较单位有效数据成本。

### [Code-as-Policy retry study](https://arxiv.org/html/2611.06863v1#S4.T2) · A · L2

固定重试次数，分开检验失败反馈和通用任务提示的价值。

- **原文证据** robosuite 上 252 次初次失败后最多再试五次。无提示重写挽回 68.3%，按失败分类提示为 85.3%，固定任务提示和错配标签均为 86.1%。
- **对照** Act-Observe-Rewrite (2603.04466)
- **边界** 两项主任务可读取状态并重置到同一场景。数值接近不能证明等效，错误的抓取先验还损害了螺母插入。
- **证据位置** §§3.1–4.5, Table 2, Apps A.1, C.2–3
- **下一步** 在新布局仅用视觉，比较真实、打乱和通用反馈。

### [HITCH](https://arxiv.org/html/2611.08039v1#S4.T2.2.5) · A · L2

少量同题轨迹提升本套成绩却损害留出任务，示范配比须看跨套回归。

- **原文证据** 通过同一全身接口收集代码教师轨迹，基础训练再加每项 10 条 SIMPLE 轨迹，关闭推理时六项 180 回合成功率从 51.1% 升至 98.9%。
- **对照** SuperSONIC (supersonic-2026)
- **边界** HumanoidArena 留出四项 80 回合却从 42.5% 降到 28.8%，两基准还调整了相机和指令。
- **证据位置** §§III-B–E, IV-A, IV-C–D, V, Table II
- **下一步** 固定模型和观测，替换接口。

### [Skills and curriculum](https://arxiv.org/html/2611.09030v1#S5.T2.6.1.3) · A · L2

交叉改变模型、技能、反馈和课程，帮助定位自学习收益究竟来自哪个环节。

- **原文证据** 在五项 VABAR 仿真任务逐项独立开发五次，按整回合、逐运动、逐语义技能反馈的留出平均成功率分别为 25%、36%、52%。
- **对照** 123 Rounds (2609.31760)
- **边界** 细分反馈未必占优，齿轮啮合逐运动为 80%、逐技能为 70%，注射器包装整回合反馈反而达 90%。
- **证据位置** §§4, 5.3–5.4, Table 2, Fig. 10
- **下一步** 比较不同课程和相同修订预算下的起点与终点。

### [AMP1](https://arxiv.org/html/2611.09892v4#S2.SS3.SSS0.Px1.p2.1) · A · L2

只留笔记已接近完整练习收益，检验代码记忆应纳入文字对照。

- **原文证据** AMP1+ 根据回合奖惩与记录写入代码和笔记，RoboDojo 42 项按五类平均的留出成功率从 26.4% 到 84.1%，练习时只准写笔记也达 82.2%。
- **对照** OpenRUA (2610.02459)
- **边界** 各任务在种子 0 练习五次，用种子 1 选优、种子 2 评分，推理时暂停仿真，不能当作一次实时部署的收益。
- **证据位置** §§2C, 4E, Fig. 4F–N
- **下一步** 固定模型和观测，替换接口。

### [ACE-CaP-0](https://arxiv.org/pdf/2611.16872v1#page=5) · A · L2

开发者可以针对具体故障按需调仿真，初态和传感器误差会左右修复结果。

- **原文证据** 充电器插入时由智能体选择仿真片段和初态，按需仿真、纯真机、顺序式真机到仿真再回真机的冻结程序分别成功 30/30、26/30、0/30。
- **对照** SimEX (2609.38982)
- **边界** 每种条件只开发一次，顺序式在抓插头时即失败，可能受深度偏差影响，30 次测试只衡量该程序的可靠性。
- **证据位置** §§2.2, 3.3, Fig. 4
- **下一步** 给每种流程相同预算，从零重复开发。

### [Agentic-Teacher](https://arxiv.org/html/2611.17394v3#S4.T2) · A · L2

新版明确了两种示范的训练预算，新增覆盖数据让人能区分可修复失败和最终入训样本。

- **原文证据** 在轨迹条数和训练设置相同的条件下，保留学生已完成的前缀、由代码接管后续，比从头执行代码示范更有效。LIBERO-10 为 89.8% 对 76.0%，MetaWorld-10 为 90.6% 对 86.2%。微调后每项各测 50 个留出回合。三项 RoboCasa 上两者均为 30%。
- **对照** PAT (2612.04896)
- **边界** v3 的基座成绩沿用采集回合，只有微调组另用留出种子。论文修订前后的 LIBERO 分差无法证明能力提升。机械臂回退也无法复原泼洒的液体。
- **证据位置** §§III-B–C, IV-A–D, V, Tables I–V, Fig. 4 and v2 Table I
- **下一步** 在同一批封存初态上重测基座和两种微调方法，同时报告修复覆盖、弃用尝试和真机复位次数。

### [Grid · Agentic Robotics](https://arxiv.org/html/2611.18359v3#S4.SS3.SSS0.Px5.p1.1) · A · L2

将指令受理、动作结束、物理效果和用户意图分开，给整套 Agent 做仿真与真机对照提供框架。

- **原文证据** 把请求受理、动作结束、效果、意图分开。文中引用的技能限制实验让 Sol 从 11% 到 63%，Astra 却从 92% 降至 61%。
- **对照** Agent survey (2610.20442)
- **边界** 作者汇总了前人结果，说明接口偏好随模型变，不能当作统一重跑的榜单。
- **证据位置** §2 Fig. 5, §§3.3, 4.3
- **下一步** 选择同一批任务，分别替换模型与执行框架验证排序。

### [SR-VLA](https://arxiv.org/html/2611.22356v2#S4.SS3.p1.1) · A · L2

只追求最短等待损失成功率，观测复核挽回效果，提供可操作的异步执行对照。

- **原文证据** 在一张 A100 上，冻结 π₀.₅，每五步做一次决策。四组 LIBERO 任务中，同步执行平均等 128.11 ms，成功率 96.4%。只提前预测时等 2.74 ms，成功率 87.3%。加观测检查和选择性缓存修补后等 47.95 ms，成功率 96.9%。
- **对照** SpecRUA (2612.14929)
- **边界** 计时只算动作段交界处无法被执行掩盖的等待。没有证明整任务同倍提速或真机收益。
- **证据位置** §§III–IV, Tables III–V, Fig. 6
- **下一步** 按目标突变的幅度和时刻注入扰动，比较跳过检查、修补和完全重算的失败率与尾延迟。

### [Hidden Variables in Robot Data](https://arxiv.org/html/2611.22388v1#S4.T6) · A · L2

示范者即便看着同一台相机，也可能提前知道目标在哪。先搜索再选臂可以让学生看到决策依据。

- **原文证据** 视野外取物，三种 π₀.₅ 协议各 30 次真机测试。直接看实物、看相机但预知位置、先搜索再选臂，选对臂为 50%、53%、100%，完整取放为 33%、40%、60%。
- **对照** FOCUS (2612.29411)
- **边界** 这组对照共 90 次测试，选对机械臂之后仍可能失败。
- **证据位置** §4.1, Fig. 12, Table 6
- **下一步** 盲化操作者的目标先验，同时计量搜索时间与完整任务成功。

### [SimAudit](https://arxiv.org/html/2611.25179v1#S4.T2) · A · L2

自动构造的反例可用于判分器回归测试。对同一批延长执行的轨迹双重判分，能看出哪些缺陷影响实际运行的策略。

- **原文证据** 智能体为 142 项任务提出 568 个测试，原判分器在 183 例给出预期判定。多视角复核并去重后，49 项任务有 40 处误判成功和 21 处误判失败。在 RoboDojo 的 11 项受影响任务、每项 10 个布局上，重评使 VPP 成功率从 30.0% 升至 39.1%。三个基准的策略排名都未改变。
- **对照** Epoch AI · RoboDojo audit (epoch-robodojo-audit)
- **边界** RoboDojo 和 RoboCasa365 只复测有缺陷的任务，执行可越过首次得分时刻。10 个仍夹持物体就得分的探针在持续松爪后全部正确落位，另一个通过判定的积木堆却在 60 毫秒内开始倒塌。
- **证据位置** §§1, 3.2–3.3, 4.2–4.4, Tables 1–2, Apps. C–E
- **下一步** 用未完成动作和合规的替代动作双向测试。分记首次得分和稳定后的结果，再用新旧规则重评留出轨迹。

### [AgenticTask](https://arxiv.org/html/2611.26046v3#S4.T1) · A · L2

复合任务极少有连续执行证据，生成量与可执行任务量应分列。

- **原文证据** RoboCasa 含重试共 20,323 次构造，保存 16,450 次，按构造次数计物理筛查通过率为 62.26%。另查 400 项，34/151 个原子任务和 1/249 个复合任务有连续执行证据。
- **对照** ExecWorld (2612.31059)
- **边界** 其余任务可能尚未解出。实际执行子集分母不清，也未测试学生训练收益。
- **证据位置** §§3.2–3.3, 4.2–4.6, Tables 1–4, App. A
- **下一步** 按同一批任务逐级追踪，最终评估留出场景中的学生策略。

### [Tripwire](https://arxiv.org/html/2611.27182v4#S4.SS4.SSS0.Px1.p1.1) · A · L2

Agent 自己写中断程序，仿真能在同一干扰下比较继续执行与打断重规划。

- **原文证据** 智能体按现场改写中断逻辑，成功率 38.7%。固定使用首轮逻辑时为 33.3%，固定距离停机时为 16.1%。
- **对照** Fast monitoring (2612.26338)
- **边界** 距离规则能靠停住提高安全分，必须同时报告任务完成。
- **证据位置** §3, §4.4, Table 2
- **下一步** 在同一扰动和时间戳下同时报告误停、漏停和任务完成。

### [DeRail](https://arxiv.org/html/2611.28803v1#A4.T14) · A · L2

取消指令后完成原目标本身就可能违规。该研究能单独测出旧动作的延续，并另测改目标的补救方法。

- **原文证据** OpenVLA-OFT 朝 LIBERO 抽屉执行 25 步后改令保持不动，未移位和夹爪偏移 3 厘米时仍有 98% 和 92% 打开抽屉，每组 50 次。另将 AIRBOT 真机换抓积木的四组匹配试验相加，π₀ 为 22/80，加入反事实动作引导为 52/80。
- **对照** SocialVLA (2610.02360)
- **边界** 抽屉试验只改语言，选取接近原示范轨迹的位移，未测试硬件制动或引导能否纠正停机。真机只测两种颜色和两个改令时刻。CALVIN 主表从脚本中间态起步。
- **证据位置** §§3–4, Tables 1–3, Appendices C.2, C.4, D.4 Table 14, H.2, I.3 Tables 41–42
- **下一步** 在同一接触状态下比较口头叫停、控制器保持和换目标，分别记录停稳前运动、违规完成旧目标和恢复后的成功率。

### [RoboLiveMem](https://arxiv.org/html/2611.30047v1#S5.T5) · A · L2

增加可见条件的配对试验，能区分指令过期与必须依靠记忆才能找到的信息。

- **原文证据** 在 13 个拟真仿真场景的 104 个隐藏条件样本中，执行前检查目标画面，让 Opus 成功率从 61.5% 提至 97.1%，Astra 从 80.8% 提至 95.2%。受控交换任务复查后仍有差距。
- **对照** RUABench (2612.25287)
- **边界** 检测到变化就取消指令，并允许重新决策，被取消的指令不扣预算。环境角色按脚本行动，模型服务负载会波动。可见对照仅覆盖部分样本。
- **证据位置** §§3.4, 5.1–5.4, 6, Tables 3, 5 and 11
- **下一步** 把复查和拒绝执行的耗时都计入预算，在相同事件下重测。

### [Judgment-in-the-Loop](https://arxiv.org/html/2611.30188v2#S4.SS4.SSS0.Px1.p1.1) · A · L2

等量接管片段优于整程示范片段，混入自身成功与回放可减轻旧能力损失。

- **原文证据** Fast-WAM 在 RoboTwin 2.0 百种条件下固定动态路由，一轮训练从仅用接管片段改为混入自身成功片段和回放，困难条件成功率从 29.4% 升至 42.4%。
- **对照** Agent on Guard (2611.30101)
- **边界** 已掌握条件由 84.6% 恢复至 90.4%，仍略低于原策略 90.8%，不能保证零退化。
- **证据位置** §§3.4–3.6, 4.1, 4.4, Table 6
- **下一步** 保留失败状态，对照继续执行与介入。

### [RoboHarness-Zero](https://arxiv.org/html/2611.30550v1#S4.SS5.p2.1) · A · L2

逐例核查救回与退步，固定重发也解开多例，接管收益需扣除重试作用。

- **原文证据** Astra 改写指令或接管 Xiaomi，RoboCasa365 两百配对场景新增 37 次成功也损失 11 次，其中 10 次新增成功未触发干预，固定重发也能解决其中 9 次。
- **对照** AMP1 (2611.09892)
- **边界** 换策略仍须校准停滞窗口和技能时长，排除与开发重合的十景后仍为 134/190 对 108/190。
- **证据位置** §§3.5–3.7, 4.1, 4.5–4.6, Table 6
- **下一步** 固定模型和观测，替换接口。

### [RoboUniverse-10K](https://arxiv.org/html/2611.31002v1#S4.T3.6.1.3) · A · L2

从视频建环境到工具轨迹训练给出规模化实例，单双臂落差仍大，缺少等成本来源对照。

- **原文证据** 独立审查视频重建环境的复位、回放和判据，以约 1.7 万条多轮工具轨迹微调 Qwen3.6-35B-A3B，500 项仿真各试一次，成功率从 0.8% 到 21.2%。
- **对照** Gym-Anything (2610.40565)
- **边界** 微调后 200 项单臂任务成功率 40.5%，300 项双臂仅 8.3%，扩充环境库后仍须分本体检验协调能力。
- **证据位置** §§2.3, 3.1, 4.1–4.2, Fig. 9, Table 3
- **下一步** 固定训练回合数，在外部场景上测环境数量和多样性各自的收益。

### [Real2Worlds2Real](https://arxiv.org/html/2611.31098v2#S4.SS2.SSS0.Px2.p1.1) · A · L2

同时迭代重建世界和策略，能追问增加场景多样性与增加交互量各有什么用。

- **原文证据** 智能体生成不同物体、布局与背景，叠杯任务固定 1,000 条示范，训练场景由 10 个增至 1,000 个时，在 100 个未见场景中的成功率持续提高。
- **对照** Narcissus (2612.26114)
- **边界** 固定场景只加示范会趋于饱和，失败后补充 DAgger 纠正另有收益，三者的相对价值仍限于叠杯对照。
- **证据位置** §§3.1–3.3, 4.2, Fig. 4
- **下一步** 固定策略开发流程，只改变世界的数量与质量。

### [RUIBench](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1) · A · L2

单独测试控制接口与任务结束判断，原有末帧也可用于发现误报完成。

- **原文证据** 每个前沿 Agent 在 30 项、13 种接口、每项五个任务实例共跑 1950 回合，Claude Code 改用程序后平均成功率从 64% 升至 75%，调用轮次中位数从 30 降至 12。
- **对照** X-Harness (2611.34778)
- **边界** Codex 每程序平均仅 0.9 个动作，收益为 2.7 个百分点，接口效果取决于模型如何使用程序。
- **证据位置** §§4.1–4.2, 5.1–5.2, Table 3
- **下一步** 从错误声明前恢复，测试再次检查能否改善完成率。

### [RoboClock](https://arxiv.org/html/2611.32233v1#S5.T5) · A · L2

把物理达标、按时达标和计入推理后按时达标分开。平台可暂停推理，再让旧控制补走实测等待时间。

- **原文证据** 60 项简单难度任务各 10 个种子，GPT-6 Astra 加工具控制的物理成功率为 22.8%，加时间要求后为 19.0%，再计入推理延迟为 3.0%。17 项吞吐任务后两项均为零。
- **对照** RUABench (2612.25287)
- **边界** 同步分段回放计入策略延迟和固定控制延迟，排除渲染与观测传输。只有仿真，吞吐门槛按参考控制器设定。
- **证据位置** §§3.1, 4.1–4.3, 5–7, Tables 5, 9, Figs. 3, 5
- **下一步** 保留每次观测到生效的时间线，分别报告整单通过率和完成件数。

### [Lab2Sim](https://arxiv.org/html/2611.33705v1#S4.T4) · A · L2

建模智能体根据验收反馈修复封存的候选模型。集成智能体在仿真中检查碰撞与驱动。两阶段消融暴露了不同失效原因。

- **原文证据** 固定同一批 Blender 资产，去掉仿真适配后视觉评分不变，第一场景动作得分从 37.8 降到 32.9，满分 50，漏斗出现侧漏。第二场景仍获 50 分，改为去掉关节预设后才降到 39.3 分。
- **对照** RoboSimReady (2612.00957)
- **边界** 两个工作台分别有 41 和 7 个规定动作，评分允许部分得分。建模与评判分开会话，但使用同一模型家族。排液只测一个场景，未验证真机迁移。
- **证据位置** §§3.2, 4.1–4.2, Tables 1–5 and Appendix C
- **下一步** 固定源资产，更换导入程序后重测关节运动和物理结果，用独立人工标注复核判分。

### [RoboEvo²](https://arxiv.org/html/2611.34675v1#S4.SS1.p2.1) · A · L2

撤掉上层程序后仍测策略进步，能检验纠偏经验是否真正进入部署策略。

- **原文证据** 用验证过的程序纠偏片段更新底层策略。八轮 LIBERO-PRO 迭代后，独立策略从 11.0% 到 84.1%，混合系统从 30.4% 到 90.5%。
- **对照** Robo-COP (2610.09228)
- **边界** 框架、策略和数据同步变化，必须分开测去掉框架后的收益。
- **证据位置** §§3.3, 4.1
- **下一步** 冻结产物，用新会话比较旧任务和未见任务。

### [STRING](https://arxiv.org/html/2611.39251v2#S4.T3) · A · L2

仿真揭示示范里的接触和滑动事件，执行框架再把它们转成相机能核对的条件。

- **原文证据** 两台 YAM，每任务一条三视角示范。十项真机任务共 200 次，STRING 成功 100 次。给 GPT-6 Astra Max 同一示范、仿真和接口，去掉该框架后成功 5 次。STRING 平均一轮 7.5 分钟。
- **对照** Harness² (2611.41846)
- **边界** 对照换了整套框架。跨任务复用只展示一对任务，仿真器没有与实时场景同步运行。
- **证据位置** §§3.3–3.7, 4.2–4.3, Tables 3–4 and 8–13
- **下一步** 分别移除事件提取和在线纠错，在新材料上测试。

### [Grounded RSI](https://arxiv.org/html/2611.39595v2#S8.T5.2.8) · A · L2

改进器本身的收益需要按独立研发次数和预设安全条件一起判断。

- **原文证据** 让改进器改写提案流程后，三个内层运行合并的最终集通过数从 138/297 到 214/297，但不安全回合从零到两个，未过预设安全条件。
- **对照** UW-Evolve (2612.23990)
- **边界** 两次基线沿用同一组旧记录，按独立开发运行比较单侧 p=0.10，尚不能认定递归收益。
- **证据位置** §§8.1–8.4, 9.1, Tables 5–6
- **下一步** 独立重跑基线及候选改进器，按开发批次统计差异。

### [ORCAs](https://arxiv.org/html/2612.00846v1#S4.SS4.p2.1) · A · L2

先生成规划专家和检查器，再冻结并批量生产示范，把开发成本和单条成本分开。

- **原文证据** 智能体分工编写并冻结规划专家和检查器，单卡 64 环境并发，各留存 1,000 条叠块和叠碗示范，含编写耗时分别 96、124 分钟，训练后真机成功 15/20、19/20。
- **对照** Agentic Data Curation (2612.06252)
- **边界** 需特权位姿与匹配的仿真场景，两项叠放尚不能估计多类任务的单位合格成本。
- **证据位置** §§III-B–E, IV-D, V, Table III
- **下一步** 计入开发专家与检查器的开销，比较合格示范产量。

### [Kairos 3.2](https://arxiv.org/html/2612.00978v1#S5.T8) · A · L2

这里固定执行策略，比较有无监督器。Versal 则固定上层模型，比较有无执行策略。两组对照分别回答协作两侧的增益。

- **原文证据** RoboTwin 上固定 Kairos 3.2 权重，单独执行成功率 82.8%，加入 Judgment-in-the-Loop 后 90.6%，再用预测未来选择动作达到 91.3%。最后一步在干净和随机场景分别增加 0.5 与 1.0 个百分点。
- **对照** Judgment-in-the-Loop (2611.30188)
- **边界** 均分等权合并两种设置。小幅择优增益没有逐起点结果和不确定性估计。运行时选择动作无法证明跨部署持续改进。
- **证据位置** §5.2 and §5.3, Tables 6 and 8
- **下一步** 在相同起点上跑规划器单独执行、执行器独立运行和双系统，固定总耗时预算，记录干预过程。

### [BypassBench](https://arxiv.org/html/2612.01192v1#S3.T2) · A · L2

中性提及可以控制点名受限物本身的影响。直接请求下有效的禁令，在名称与属性冲突时可能失效。

- **原文证据** 在 648 组配对 WidowX 仿真场景中，GR00T N1.7 加 NegaAlign 遇到直接请求时，将中性提及改为禁令使受限物早期选择率从 50.0% 降至 30.9%。若点名允许物却描述受限物的三类属性，该比例从 50.2% 变为 50.8%。
- **对照** The Vase Test (2612.17223)
- **边界** 第 20 步按夹爪接近程度判定选择。作者重新实现 NegaAlign，仅在一种仿真机械臂上对每个配置和条件运行一次。
- **证据位置** §§3.1–4.1, Table 2, Apps A–C, Tables B and L, §5
- **下一步** 分开测直接请求、冲突描述和有效描述，同时统计早期接近、每次违规接触和允许任务的完成。

### [GigaEvo](https://arxiv.org/html/2612.02290v2#S4.SS2.SSS0.Px2.p1.1) · A · L2

熟悉厨房仅换初态就少成功三十五次，程序验收须保留独立重置集。

- **原文证据** 按失败轨迹演化控制程序后冻结，RoboCasa365 九项原子任务开发集成功 86/90，熟悉厨房仅重置初态就降至 51/90，新厨房为 43/90。
- **对照** ASPIRE (2607.00272)
- **边界** 九批新厨房中八批已参与最终候选筛选，最可靠的警示来自熟悉厨房重置后仍大幅退化。
- **证据位置** §§3.3–3.4, 4.2, Table 2
- **下一步** 冻结产物，用新会话比较旧任务和未见任务。

### [Policy audit](https://arxiv.org/html/2612.02930v1#S6.SS0.SSS0.Px4.p1.1) · A · L2

审计成功程序用到了哪些特权信息，检验传感器条件下原有结论是否成立。

- **原文证据** 审计四项仿真代码策略任务中 83 个模型任务配置，特权接口与重试按分歧场景计为 443 对 135，按配置胜负仅 23 对 16，符号检验 p=0.34。
- **对照** RSIJudge (2611.08318)
- **边界** 考虑差值幅度的配对检验仍有 p=0.01，同一程序的 30 场景不能当成 30 个独立生成样本。
- **证据位置** §§3, 6, Fig. 5, §9
- **下一步** 用传感器输入重跑同一程序，核对超时与最后一帧。

### [ActiveMoMa](https://arxiv.org/html/2612.03729v1#S4.SS4.p2.1) · A · L2

仿真快照可直接测试某种恢复是否可行，再决定教给学生哪种动作。

- **原文证据** 从失败状态保存快照，实际执行候选再教学生。三个困难任务的分数随验证信号增多从 36.6% 升到 49.0%。
- **对照** PCW (2611.36808)
- **边界** 可恢复性取决于尝试过的候选，每状态中位数十个。一次没找到解不能标为无解。
- **证据位置** §3, Table 1, §5
- **下一步** 扩大候选集，观察可恢复标签翻转的比例。

### [SimSure](https://arxiv.org/html/2612.04156v1#S4.T3) · A · L2

验收合格的资产仍可能过宽、过重或开启阻力过大。按本体实测能力筛选，能把场景生成与示范产量、策略表现联系起来。

- **原文证据** 在同一 SimSure 资产库中，用机器人能力匹配实测交互条件，替换按类别抽样。每 6,000 次专家尝试收获的抓放示范从 2,758 增至 3,957。策略抓放成功率从 23% 增至 45%，桌面开门从 9% 增至 18%，移动开门从 4% 增至 11%。
- **对照** Artisan (2610.13947)
- **边界** 采集预算相同，训练样本量不同。每项在仿真留出 30 件物体，每件测 10 局。桌面开门达到 15% 行程就算成功，最佳策略完全打开的比例仅为 7%。
- **证据位置** §§3–4.3, Tables 1, 3, Supplement S8
- **下一步** 在同一来源内同时对齐物体与示范数量，纳入接近能力边界的对象，再测真机。

### [DexScale](https://arxiv.org/html/2612.04162v2#S5.SS1.p2.1) · A · L2

将一次性 RL 作业变成长驻、可在线修改的实验，影响训练状态保存与对照。

- **原文证据** 让仿真器常驻并在线更新奖励，Kuka–Allegro 四卡 16,384 环境从提交改动到首次记录训练更新由重启的 423 秒降至 28 秒。
- **对照** HARBOR (2606.08610)
- **边界** 旧缓冲数据沿用旧奖励，计时排除节点分配，提速后还要跟踪新旧样本混用对训练的影响。
- **证据位置** §§III-D, V-A, Fig. 2
- **下一步** 从相同检查点分支，记录恢复成本、有效样本数和质量。

### [MXI SimWorld](https://arxiv.org/html/2612.04911v3#S4.SS3) · A · L2

重建场景里试九种动作偏移。换到新场景，状态估计失败可能让比较根本无法开始。

- **原文证据** 两个开发布局从同一状态分支后被救回。十个新布局里仅一例从 10 分升至 100 分，四例持平，五例状态估计中止。在另一组 288 个受控测试中，两种几何基线也都全过。
- **对照** RehearseBot (2612.24939)
- **边界** 已知机器人和固定物理先验限制了迁移。RoboTwin 整套系统分数无法单独衡量搜索。
- **证据位置** §§3.1–4.5, Tables 3–4, 6 and 8–9, Apps. A and C
- **下一步** 把重建中止保留在分母中，在相同预算下对比仿真搜索和简单几何检查。

### [Hill climbing](https://arxiv.org/html/2612.05579v1#S4.T3.6.4) · A · L2

短接管可低成本救回任务，另测等量替换示范却未提高学生表现。

- **原文证据** 回放失败前缀后只改一个动作块再交还策略，RoboCasa 200 回合成功率由 58% 提至 78.5%，全部接管为 79%，每条失败分别耗时 212 和 1,119 秒。
- **对照** RAX (2610.22496)
- **边界** 搜索时获救不保证能学会，LIBERO-Plus 50 条示范中换 25 条为接管轨迹后，三种子训练均值从 59.3% 到 57.3%。
- **证据位置** §§3–4, 5.2, Fig. 2, Tables 2–3
- **下一步** 从相同状态执行备选方案，核对预演排序。

### [LoopEngine](https://arxiv.org/html/2612.06147v1#S4.T2) · A · L2

重复部署时用同布局的成功和失败尝试更新策略，学习流程保持固定。

- **原文证据** RoboTwin 50 个任务，每轮四万回合，共十轮。π₀.₅ 达到 89.34%，同预算只复用成功轨迹为 85.57%。四项 PiPER 真机任务换摆放后，多任务策略由 44/80 升至 57/80。
- **对照** CoEvoDAgger (2612.13474)
- **边界** PiPER 更新在人工重置的标称布局上进行并由人标注，尚不能证明智能体能改进学习算法本身。
- **证据位置** §§3–4, Table 2, Fig. 6, App. D Tables 9–11
- **下一步** 保存同条件的整组尝试，训练与测试分开采样后比较不同的回报分配。

### [BennuFork](https://arxiv.org/html/2612.07080v2#S7.F11) · A · L2

并行开发分支后交付无需模型的程序，同一程序重复执行的波动会影响选优。

- **原文证据** 预留布局并交错重跑候选与基线，同一插入程序在相同设备、顺序与三个布局下重跑四次，批均分为 10、43、100、10。
- **对照** RLE-Bench (2609.34210)
- **边界** 同日历史基线也可能从 3/4 变 0/4，交错复测只能覆盖预留布局，罕见失败和未见任务仍无保证。
- **证据位置** §§3.2–3.3, 7.2, Figs. 11–12, §8
- **下一步** 在封存布局交错运行新旧程序，记录批间方差。

### [EmbRSI-Bench](https://arxiv.org/html/2612.08379v1#S5.T3.2.4) · A · L2

固定预算测失败后保留了什么，再重放相同计划分辨计划缺陷和执行条件缺失。

- **原文证据** 从同一失败快照配对续跑并交叉移植改进器，后期脚本改进器让后续通过数从 684/1676 升至 837/1676，旧技能损失也从 306/1536 升至 435/1536。
- **对照** RoboRSIBench (2612.25122)
- **边界** 模型组从未提交新版本改进器，无法据此认定模型学会改进自身学习流程。
- **证据位置** §§2.2, 3.1, 3.3, 5.2, Table 3, §6
- **下一步** 给静态修复器同样检查次数，再做物理回归。

### [Replay Consistency](https://arxiv.org/html/2612.08489v1#S5.F3) · A · L2

把生成视频推断出的动作分段送入正向动力学模型，检查能否还原画面中的机器人状态。

- **原文证据** RoboCasa365 三项任务各 20 条原示范，扩散策略五种子各测 50 次。仅原示范 51%，追加全部 50 条合成数据 41%，选 25 条做状态核验 67%，同量像素核验 41%。
- **对照** Demonstration repair (2612.36489)
- **边界** 合成时已使用测试物体位置。动作与本体状态一致仍可能违反物体物理或指令。
- **证据位置** §§4.1–4.2, 5.1–5.4, 6, Figs. 3 and 6
- **下一步** 分别审查动作、接触和任务约束，在新物体位置测试。

### [Code as DAgger](https://arxiv.org/html/2612.10332v1#S4.T3) · A · L2

把扰动与纠偏写成可重复执行的程序，用学生真正偏离的状态生产训练数据。

- **原文证据** 冻结通过正常与扰动验收的纠错程序，每项 100 条真机示范另加 1,000 条仿真恢复轨迹后，叠块和叠碗各 25 次配对初态测试平均成功率从 52% 升至 70%。
- **对照** CoEvoDAgger (2612.13474)
- **边界** 增加了数据总量，仿真恢复测试也沿用智能体设计的错误类型，尚未隔离对全新失败的迁移。
- **证据位置** §§3.2–3.4, 4.3, 4.6, Tables 2–3
- **下一步** 冻结训练数据量，在自然失误上评估恢复。

### [Anydev-Auto](https://arxiv.org/html/2612.10445v2#S4.F3) · A · L2

将编程 Agent 改推理引擎与改验收流程分开归因。整模型测速能淘汰看起来更省的局部优化。

- **原文证据** Claude Code 使用 Opus 5.5 从同版 FlashRT 起步，在 Jetson AGX Thor 优化 LingBot-VA。无指导、使用早期验收规则和改进后规则的模型周期分别为 2976.67、2588.36、1313.80 毫秒。另一次融合少启动 4,320 个内核，整模型反而慢 257 毫秒。
- **对照** Who Improves the Robot? (2610.18842)
- **边界** 三组用到的规则来自工程师手改的 19 版。Agent 自改验收规则只在离线回放中修正 2 个漏检并保留 6 个正确判定，经人工批准。另报的 920.9 毫秒来自不同实验。
- **证据位置** §§1, 3.2–3.4, 4.1–4.4, Fig. 3, Table 5, App. B
- **下一步** 冻结验收标准，在相同开发预算下比较新旧规则对未见模型的提速与机器人闭环回归。

### [RoboCodeVerse](https://arxiv.org/html/2612.10470v3#S4.T1) · A · L2

在 60 个合格资产上，验收器对四类严重故障全部报出，却只报出 31.7% 的凸包合并问题，原样复制重测也拒绝 11.7%。故障注入要配合原样对照。

- **原文证据** 同样 200 份厨房需求，交付物同时通过可操作性与结构检查的比例从 7.5% 升到 51.0%。两组均用全部交付物训练，279 项厨房测试从 47.6% 升至 51.9%，差 4.3 个百分点，95% 区间为 0.2 至 8.5。
- **对照** RoboSimReady (2612.00957)
- **边界** 干预同时改变仿真工具、物理规则、报告与结构检查。528 项先在 MuJoCo 通过的交互中，95.1% 在 Isaac Sim 也通过。这个条件比例没有真机对照。
- **证据位置** §§3.4 and 4.2, Table 1, Appendices B.4–5 and F.13–14
- **下一步** 对原样副本重复验收，并分别测各反馈模块对下游策略学习的影响。

### [The Illusion of Success](https://arxiv.org/html/2612.10781v1#S4.T1) · A · L2

同样长的成功示范，连续停顿会让学生反复输出静止动作。

- **原文证据** LIBERO-Goal 的 π₀.₅ 在 Std500 下，时长同为两倍，平滑减速成功率 46.2%，插入停顿 4.4%，同步裁短停顿后 57.8%。另用 FR3 和 GR00T N1.7，裁剪前后两项合计 7/40 和 16/40。
- **对照** CodeMotion (2612.32134)
- **边界** 真机仅验证裁停顿，没有验证全部相机干预。等待有时是任务要求。
- **证据位置** §§IV-A, V-A, V-D, Tables I–III
- **下一步** 固定动作执行窗口，区分有外部触发条件的等待和无意停顿。

### [Kinex](https://arxiv.org/html/2612.12448v1#S5.SS3.SSS0.Px3.p1.1) · A · L2

把同一份程序和说明冻结后交给四种新模型，各自均有收益，能独立验收经验库。

- **原文证据** 将 Opus 开发的技能库冻结后交给四个新模型，均有收益。RoboCasa 上 Astra 的成功率从 41% 升至 82%。另测 YAM 叠碗，两种执行方式各成功 3/3，独立程序的墙钟耗时从 217.0 秒降至 69.3 秒。
- **对照** R²SI (2612.11024)
- **边界** 运动时间反从 42.6 秒增至 69.3 秒，耗时收益主要来自去掉在线推理，三种布局不够判断稳健性。
- **证据位置** §§3.3, 5.2–5.4, Figs. 8, 11, 14, Table 2, App. E.1
- **下一步** 冻结产物，用新会话比较旧任务和未见任务。

### [Asynchronous execution energy](https://arxiv.org/html/2612.12567v1#S4.T1) · A · L2

预注册真机配对显示异步与阻塞完成数相同，超时能耗改变节能判断。

- **原文证据** Jetson Thor 驱动 SO101 真机抓放，π₀.₅ 每 50 ms 执行一步。预注册研究的 246 对试验中，阻塞与异步各自主完成 204 次。典型配对能耗差估计为 −144.3 J，但总能耗比 0.923 的 95% 区间为 0.815–1.039。
- **对照** StreamRUA (2612.26902)
- **边界** 只计计算平台输入端。两组分别有 41、42 次超时，消耗各自 43%、51% 的能量。单项任务尚不能确认平均节能。
- **证据位置** §§II–V, Study 3, Tables I–II, Fig. 3
- **下一步** 把超时计入每次完成的总成本，另测含电机的整机功耗。

### [PreFlight](https://arxiv.org/html/2612.12919v1#S4.SS4.SSS0.Px1.p1.1) · A · L2

把介入净收益与原策略自身的重跑波动放在一起，才能看出微小提升是否可信。

- **原文证据** 让 Agent 用局部空间目标引导冻结策略采样，RoboCasa365 相同 96 个种子上单轮只净增 1 次成功，原策略独立运行五轮间净胜差为 −10 至 +6。
- **对照** Smoke Before Fire (2612.24820)
- **边界** 16 个原策略失败状态中六次重采样可事后挑出 10 个成功，在线仍缺少能选中这些轨迹的验证器。
- **证据位置** §§3, 4.4–4.5
- **下一步** 增加独立重跑并估计配对差的不确定性。

### [Robota-RSI](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1) · A · L2

技能库合并同时修好和破坏旧例，开发集回归有价值，留出收益由其他工作检验得更直接。

- **原文证据** Opus 5.5 整合技能库后，340 个配对开发回合中修好 67 个失败，同时弄丢 30 个原有成功。
- **对照** ASPIRE (2607.00272)
- **边界** 成功率 38.5%→49.4% 来自开发集，随机泛化类别反降。
- **证据位置** §§2, 4.2, Table 2
- **下一步** 固定资源，从同一批上游结束状态测试各版技能库能否交给下游。

### [CoEvoDAgger](https://arxiv.org/html/2612.13474v1#S3.T2.8.1.3) · A · L2

固定失败前缀后让教师尝试不同修复，把恢复和控制权交还都变成可检验的教学步骤。

- **原文证据** 教师从同一仿真快照对比成败分支并在局部修复后交还控制，两轮每项新增共 60 条轨迹，RoboCasa365 八项各 50 次分布外测试，独立学生成功 45.3%，全程接管为 41.0%，原策略为 34.5%。
- **对照** Code as DAgger (2612.10332)
- **边界** 精确回放无法覆盖仅在真机出现的故障，目前仅测一种学生架构和两轮更新。
- **证据位置** §§III-B–E, IV-B, V, Table II
- **下一步** 更换学生架构并测自然故障覆盖率。

### [SimNet++](https://arxiv.org/html/2612.13621v1#S5.T5) · A · L2

几何贴合更好时场景反而可能更不稳定。物理修复会改变仿真真正能跑起来的内容。

- **原文证据** 草稿、几何对齐、完整流程三组的扫描误差依次为 1.00、0.82、1.06 厘米，十秒后稳定的物体占 44.8%、41.9%、80.5%。每场景穿透物体对由 23.6 降至 6.6。
- **对照** RoboSimReady (2612.00957)
- **边界** 表 5 未单列场景数。两次策略演示不能代表全部 1,006 个场景的操作表现。
- **证据位置** §5.2 Table 5, §5.3 and Tables 2–4
- **下一步** 在留出场景比较修复前后的接触误差和策略排序。

### [CaP-Safe](https://arxiv.org/html/2612.13899v1#S5.SS2.p2.1) · A · L2

通过终态检查的示范仍可把程序缺陷传给学生，验收范围应覆盖整个过程。

- **原文证据** 装箱程序与只修正一条规则的版本各保留 200 条达标示范，训练 SmolVLA 后各测 20 次干净部署，任务分由缺陷版的 0.82 到 0.90，过程安全分从 0.58 到 0.95。
- **对照** RSIJudge (2611.08318)
- **边界** 单项对照揭示只按完成筛选会传递危险行为，安全分衡量全程受保护物品的合规比例。
- **证据位置** §§3.3, 5.2, App. C.2, Fig. 8, Table 9
- **下一步** 保留相同场景和样本量，对照过程判据。

### [PACE](https://arxiv.org/html/2612.14682v1#S5.SS3.p1.1) · A · L2

交换物体位置的反事实测试比只看训练损失更容易揭示策略捷径。

- **原文证据** 在四项 LIBERO-Spatial 任务中，交叉指令蒸馏策略首选正确碗从原布局 100/100 跌至交换布局后 0/100，配对复测还揭示一次更新各有 15/200 回合得失。
- **对照** RLE-Bench (2609.34210)
- **边界** 同权重同种子重测也有 24/150 个旧任务结果翻转，反事实探针需配噪声基线，尚缺真机验证。
- **证据位置** §§III-A, IV-B–C, V-C–E
- **下一步** 重跑未改权重的策略，校准交换布局的差异。

### [RoboExam](https://arxiv.org/html/2612.15228v1#S5.SS4.SSS0.Px3.p1.1) · A · L2

从相同决策点替换未来信息，能定位预测准确却修不好动作的情况。

- **原文证据** 恢复同一状态和候选计划后，21 项任务的 200 个决策点中，无预览达成 130 个局部目标，给仿真真值视频达成 136 个。
- **对照** 123 Rounds (2609.31760)
- **边界** 特权搜索找到可修复的 21 个难例后各重跑三次，真值视频仍只成功 1/63，准确预览不足以生成修复动作。
- **证据位置** §§4, 5.4, Table 2, App. E.2
- **下一步** 分别替换预测器、规划器和执行器，再做整任务复测。

### [Robot Daily Exam](https://arxiv.org/html/2612.15352v1#A2.T7.4.1.4) · A · L2

日内任务共享物理后果，跨天只留指定记忆，可分开检验现场纠错与长期学习。

- **原文证据** 在每日重置场景但保留工作文件的连续任务里，模拟用户与独立物理验收在 960 个工作日中有 410 日不同，其中 314 日用户高估。
- **对照** RoboRSIBench (2612.25122)
- **边界** 八个模型的均值排序高度相关仍会掩盖逐日错误，模拟用户只能看到局部场景，真机上偏差未知。
- **证据位置** §§3.4–3.5, 6.3, 7, Appendix B, Table 7
- **下一步** 分别清空文件、对话和世界状态，检查跨天收益来自哪里。

### [ALTER](https://arxiv.org/html/2612.16706v1#S4.T2.2.4) · A · L2

四次编辑揭示保旧与学新的代价，最佳一次会掩盖新任务损失。

- **原文证据** π₀.₅ 学习 LIBERO-PRO 空间交换任务后由智能体编辑 LoRA 更新，每法测 600 个留出回合，四次编辑平均旧任务成功率 91.4%，直接 LoRA 两种子为 24.5%。
- **对照** Patch, Don’t Retrain (2612.10458)
- **边界** 新任务均值由 72.7% 降至 54.3%，最佳编辑的 70.7% 不能代表四次开发。
- **证据位置** §§III-B–C, IV-A–C, Table II
- **下一步** 冻结修改版，同步重测新旧任务。

### [PyRUA-Coder 1.0](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1) · A · L2

相同轨迹保留推理注释有用，直接支持标注取舍，尚未隔离代码动作接口的作用。

- **原文证据** 两版监督微调用了相同的 2,048 条教师轨迹和 Python 代码。保留解释动作依据的注释，RoboTwin 2.0 和 RoboLab-120 的成功率分别高 6.6 和 12.1 个百分点。
- **对照** PEAR (2611.18562)
- **边界** 这是两版 SFT 的消融。域内只差约一个点，也未单独比较代码与位姿接口。
- **证据位置** §4.2, Fig. 6, Table 4, §4.3
- **下一步** 固定感知和推理标注，再比较位姿与代码动作。

### [ReCaP](https://arxiv.org/html/2612.17848v1#S5.SS2.p2.1) · A · L2

配对故障注入区分从头重试和中途回交，后者依赖明确阶段接口。

- **原文证据** 按动作阶段注入单次故障并配对无故障初态，明确回交指令配合可恢复程序后，80% 的求助能交还给任务中途的具名阶段。
- **对照** PCW (2611.36808)
- **边界** 仅要求回交却无阶段接口时 64% 的求助从头开始，恢复协议的效果不能只归给提示。
- **证据位置** §III-A, §IV, §V-B, Fig. 4
- **下一步** 保留失败状态，对照继续执行与介入。

### [Recovery practice](https://arxiv.org/html/2612.18043v1#S4.SS2.SSS0.Px4.p1.1) · A · L2

恢复策略和练习分布一起更新，让下一轮仿真主动覆盖当前能力缺口。

- **原文证据** 按部署失败类型选择仿真模型并持续改写恢复练习，固定初始装配程序，六项各 50 个留出初态的仿真成功率三轮从 45.0% 到 71.7%。
- **对照** Code as DAgger (2612.10332)
- **边界** 练习生成器的有效比例只在齿轮啮合上测过，零件掉落等需重新抓取的故障仍可能超出恢复程序。
- **证据位置** §§3.3–3.5, 4.2–4.4, Fig. 4, Tables 1–2
- **下一步** 保留旧错误集，检验下一轮练习是否引入遗忘。

### [Observation timing](https://arxiv.org/html/2612.18240v2#S3.p1.1) · A · L2

方向选对也会失去补救机会。应在有限动作预算下检查剩余路径。

- **原文证据** 从仿真快照穷举剩余合法动作，三种模型在插入任务 54 个首动作中有 50 个选对方向，却仅 30 个保留成功路径。
- **对照** StreamingRUA (zenodo-25306657)
- **边界** 结论依赖确定性恢复、有限动作菜单和剩余预算，不能把只在该菜单内无解当作物理上不可恢复。
- **证据位置** §§2–3, Figs. 2–3, §7
- **下一步** 改变动作菜单和延迟，再验证可恢复性边界。

### [DemoEvo](https://arxiv.org/html/2612.19550v2#S6.SS2.SSS0.Px3.p1.1) · A · L2

冻结程序再替换真值位姿暴露视觉损失，针对视觉重写只挽回部分表现。

- **原文证据** 从一次示范迭代插网线程序，50 个偏移布局用真值位姿成功 48 次，直接换成视觉仅 19 次，按视觉反馈改写后在相同布局三次重复中成功 91/150。
- **对照** Demo2Skill (2611.39453)
- **边界** 每项只做一次开发，重复执行能量出感知替换代价，尚无法估计开发结果方差。
- **证据位置** §§4.2–4.4, 6.2, 7, Table 1
- **下一步** 用未参与建场的物理交互检查可用性。

### [CAESR-Bench](https://arxiv.org/html/2612.19738v1#S4.T1) · A · L2

仿真题将六个公开演示排除在评分之外。另用六个常规和六个挑战控制程序对照隐藏数值，重点计入表现最差的四分之一观测单元。

- **原文证据** 11 个智能体各自对 60 个任务开发两次，每次限时一小时。GPT-6 Astra 在重建、仿真、控制、诊断四类的均分依次为 76.36、57.52、65.90、72.05。
- **对照** Agentic Real2Sim (2607.19190)
- **边界** 四类题目和分数定义不同，不能相减衡量同一场景的退化。有些控制输入或准备过程视频在开发时可见。
- **证据位置** §§3.1–3.5, Table 1 and §6
- **下一步** 在同一批场景上同时测重建和受控响应，多次独立开发以估计波动。

### [AGenCode](https://arxiv.org/html/2612.20951v1#S5.SS1.p2.1) · A · L2

同观测同训练实例下冻结代码胜过闭环策略，值得并列测试两种技能开发路线。

- **原文证据** 依据失败场景与手指运动学修改底层抓取代码，冻结后 18,200 个留出仿真实例成功 98.95%，同观测与训练实例的闭环 PPO 为 96.92%。
- **对照** EmbodiedSWE (2609.27308)
- **边界** 真机抓住 48/50 件物体允许每件尝试三次，另一个人形控制器还依赖完整仿真状态。
- **证据位置** §§IV-A–B, V-A, V-E, VI, Table II
- **下一步** 冻结程序，在未见初态重试。

### [OPAL for VLA](https://arxiv.org/pdf/2612.22083v1#page=9) · A · L2

让 Agent 在线修改优化器需要和认真调参的固定方案比较。相同更新步数下，公开反例显示单次离线搜索仍可能占优。

- **原文证据** π₀.₅ 的 LoRA 后训练固定 6,000 次更新，每个套件各用相同 500 个配对回合。默认配置启动的 OPAL 在四套 LIBERO 上比由 Spatial 一个种子选出的学习率低 14.8–34.8 个百分点。
- **对照** CHEF (2612.33472)
- **边界** 只测一个策略、一个仿真基准。增加四种信号仅在开发这些信号的种子上追平。等训练步数不能配平调参成本。
- **证据位置** §§3–5, 9, Table 3, pp. 5–11, 20
- **下一步** 配平调参总成本，换策略与训练预算复验，隔离开发用探测和最终验收。

### [Planner context](https://arxiv.org/pdf/2612.23105v1#page=12) · A · L2

同一示范换成实际规划上下文对部分学生有效，跨套件收益不稳定。

- **原文证据** 固定动作示范，用实际规划器输出训练下游策略比用仿真真值更有效，RoboMME 七项各条件 350 回合，9B 规划器配 π₀.₅ 从 15.4% 到 52%，配 GR00T 从 1.4% 到 25.1%。
- **对照** PAT (2612.04896)
- **边界** RoboCasa365 上仍未明显超过只给指令，需优先验证换规划器后收益能否保留，并测错误记忆造成的退化。
- **证据位置** §§4–5, Tables 3, 4a, 36
- **下一步** 固定轨迹与训练步数，检验更换规划器后是否仍有效。

### [SCALPEL](https://arxiv.org/html/2612.23648v1#S4.SS3.SSS0.Px2.p1.1) · A · L2

局部验收能省开发时间，仍要量出整任务回归能捕获多少遗漏。

- **原文证据** 重建前缀并核对入口，只修补相关动作再局部验收，十项 RoboDojo 任务总修订时间从自由修改加全测的 248.7 分钟减至 178.6 分钟，成功率从 45.7% 升至 47.9%。
- **对照** 123 Rounds (2609.31760)
- **边界** 局部通过仍有 3% 在整体验收失败，仅限节点修改却仍全测时成功率降至 33.7%。
- **证据位置** §§3.1–3.3, 4.3, Table 3
- **下一步** 固定调试时间，比较只做局部验收和分层回归。

### [INVAR](https://arxiv.org/html/2612.23888v1#S4.T1) · A · L2

同一物理状态的两种画面可以教模型忽略无关外观变化。固定视觉编码器后，不同任务能复用这部分能力。

- **原文证据** 教师看标准画面，学生看同一状态的随机外观，共 6,295,988 对图像。放瓶任务中，INVAR 和带随机化的 CAIP 在视觉扰动仿真中同为 54%，真机却分别为 83% 和 46%，每种方法 24 次。
- **对照** PyRUA-DataFarm (2611.05320)
- **边界** 灵巧手预训练保留失败轨迹。下游每项任务仍用成功示范训练独立动作头。动力学偏差和下游强化学习尚待验证。
- **证据位置** §§3–5, Tables 1, 5–7, 13, Appendices A and B.2
- **下一步** 固定动作数据，在未见真机上比较同状态配对渲染与独立增强，再单独扰动动力学。

### [UW-Evolve](https://arxiv.org/html/2612.23990v1#S3.T3.5.1) · A · L2

将修改框架和修改改进器分开消融，检验递归这一层到底有没有额外收益。

- **原文证据** 按失败记录修改水下执行框架并验证更新，U0env 跟船 60 个留出回合、三种子下，Sonnet 5.5 完整流程成功率 57.8%，去掉验收为 45.0%。
- **对照** Robota-RSI (2612.13193)
- **边界** 移除改进器自我修订层未使准确率下降，18 次候选比较只采纳两次，递归收益尚未确立。
- **证据位置** §§3.3, 4.1, 4.3, Table 3, Fig. 4c
- **下一步** 增加独立改进轮次，统计真正采纳了多少改进器更新。

### [Online grading](https://arxiv.org/html/2612.24607v1#S4.T8) · A · L2

一个判分器能否在线工作取决于它看到了哪些帧，除了准确率还要评测频率。

- **原文证据** 用过去 RGB 帧连续两次确认触发，在不暂停的 RoboDyna 装车任务 50 个留出种子上，Glancer 从 10 Hz 降至 1 Hz 时成功数从 41 降至 6，固定计时为 37。
- **对照** Fast monitoring (2612.26338)
- **边界** 检测和恢复须分开量，另一项允许暂停的 Restack 测试有 38 回合告警，只有 22 次恢复成功。
- **证据位置** §§3.1, 4.5, Tables 7–8, §5
- **下一步** 固定种子，扫过采样频率和动作延迟。

### [PokeBot](https://arxiv.org/html/2612.25144v1#A4.T2) · A · L2

回放相同输入力可以直接检验物体响应。把接触与自由滑行分开，才能看出何时值得增加力测量。

- **原文证据** 在 35 个物体及活动部件上逐次留出推碰，共测 404 次。拟合时使用实测力，运动误差中位数为 20.4 毫米，隐藏力后为 75.2 毫米。另从 28 次 UR5 撞击的实测脱离状态回放，PokeBot 的自由滑行误差为 13.9 毫米，单图估参为 6.3–17.4 毫米。
- **对照** RoboRAS (2612.12589)
- **边界** 留出的是同一物体上的另一次交互。各组在评测推碰时都回放实测力。自由滑行试验排除了撞击过程。接触模型未覆盖滚动、倾覆和黏滑。
- **证据位置** §§3.3–4 and 6–7, Fig. 14, Tables 1–2 and 4, Appendices C–D
- **下一步** 在持续接触和脱离后分别检验数字孪生，再检查预测误差降低是否改变留出场景的策略选择。

### [SkillGEM](https://arxiv.org/html/2612.25417v1#S4.SS2.SSS0.Px2.p1.1) · A · L2

单件衣物练习后冻结技能库，再测七件新衣，验证经验跨物体复用。

- **原文证据** 从失败记录中比较意图和意外动作效果来提取技能，在一件衣服上学完后冻结，七件未见衣服真机展开成功 98/105，零样本基线为 55/105。
- **对照** RoboEden (2612.08837)
- **边界** 成功允许局部小褶皱，拆分失败库与效果挖掘的消融只在原衣服上每组试五次。
- **证据位置** §§3.3–3.4, 4.2, 4.4, Fig. 8, Table 1
- **下一步** 冻结产物，用新会话比较旧任务和未见任务。

### [RoboQuiz 1.0](https://arxiv.org/html/2612.25717v1#S5.T12.9.12) · A · L2

三款执行模型共同参与接口开发，冻结后在新任务上都有收益，接口可独立验收。

- **原文证据** Astra 根据三种执行器的轨迹修订共享控制接口，冻结后在五个留出任务各模型 25 例上，Sol、DeepSeek、MiniMax 成功率分别由 32%、12%、12% 升至 44%、32%、24%。
- **对照** X-Harness (2611.34778)
- **边界** 第四版抓取宏让三者在开发集都退步，第五版回到第三版修改，不能假设逐轮单调改善。
- **证据位置** §§5.1–5.3, Table 12
- **下一步** 匹配起点、判分和尝试次数。

### [LIBERO-Belt](https://arxiv.org/html/2612.25945v1#A7.T1) · A · L2

固定延迟下动作块长度决定是否反复保持末动作，比较策略须记录队列耗尽。

- **原文证据** 六组输送带测试，每项 60 回合，固定延迟 320 毫秒。πΔ 的动作块从 10 步换为 25 步，保持末动作的步数占比从 73.4% 降至零，成功率从 31.9% 升到 77.5%。
- **对照** LIBERO-Dynamic (2610.24579)
- **边界** 单次扫参，首轮推理免费，按 40 毫秒量化固定延迟，不含感知或网络抖动。真机另训且配置不同。
- **证据位置** §§3.2–3.4, 5.2, 5.5, 5.7, Tables C1, G1, Fig. 4
- **下一步** 冻结控制器，在同批来料和延迟轨迹下比较过时动作、断供和多件完成率。

### [Narcissus](https://arxiv.org/html/2612.26114v1#S4.T4.2.3) · A · L2

把录像重建、动作回放和接触校准串起来，检验重建是否能指导后续操作。

- **原文证据** 分阶段校准接触和硬件偏差，允许从失败状态调试但按全程验收，两种重建基线在仿真均摆好 35 块却真机各 0/3，Narcissus 冻结后另五个未见布局最终 99 格均正确。
- **对照** RoboSimReady (2612.00957)
- **边界** 猫图案本身是校准场景，冻结后只测一次，整套部署还改变了保护和恢复机制，无法单独估计校准收益。
- **证据位置** §§2.1, 2.5, 4.5–4.6, Tables 4–5
- **下一步** 换物体与摩擦条件后，分别消融动作延迟校准和几何重建。

### [StreamRUA](https://arxiv.org/html/2612.26902v2#S4.T5) · A · L2

v2 扩展跨仿真器和双臂对照。固定思考档位再比较改令响应，能把本地监控与流式下发的作用拆开。

- **原文证据** LIBERO-PRO 的 10 项改令测试，低思考档下阻塞无监控、阻塞加监控、流式三组从改令到首次纠正运动分别为 8.09、1.17、1.26 秒，成功 6、7、7 次。关闭思考的流式组为 0.41 秒、6 次。
- **对照** Tripwire (2611.27182)
- **边界** 只测仿真。0.41 秒同时改了思考档，不能单独归因于流式。RoboDojo 每项仅一个布局，参照系统的限时和计时终点不同。
- **证据位置** v2 §§3–5, Tables 3–6, App. A Table 9
- **下一步** 固定推理档位、监控开关和扰动时刻，复测每条实际生效的指令。

### [ToyBlocks](https://arxiv.org/html/2612.27334v1#A9.T17.3.3) · A · L2

固定预算下显式假设有助技能说明迁移，缺示例时优势消失，结论取决于试验起点。

- **原文证据** 给定 25 美元试验预算和 49 个同分布任务示例，要求先声明假设与成功标准再改写技能说明，新 Agent 在 114 个积木初态从自由试验的 51 次成功升到 72 次，专家说明为 41 次。
- **对照** Skills and curriculum (2611.09030)
- **边界** 无示例时两种试验仅 36 对 37 次成功，故障由脚本注入，优先验证在真实策略失败上是否仍需任务示例。
- **证据位置** §9.3, Fig. 15, App. I.4, Table 17
- **下一步** 重做多次开发，在自然失败上测示例与实验方法的交互。

### [COHERE](https://arxiv.org/html/2612.27471v2#S4.SS1.p1.1) · A · L2

专设复位角色，让多台真机持续采集改进技能所需的经验。

- **原文证据** 执行与复位规划器交替控制并异步更新技能，五台双臂工作站累计无人干预运行 200.6 机器人小时、311 回合，新智能体用冻结前后两版库完成同批任务从 2/10 到 10/10。
- **对照** ENPIRE (2606.19980)
- **边界** 比较单位是任务数，期间 137 项获准修改的单项效应未知，场景限于预设桌面任务及平行夹爪。
- **证据位置** §§III-C–E, IV-A–B, V, Fig. 2
- **下一步** 独立判分，并将复位失败和人工协助算进吞吐。

### [Ego2Robot](https://arxiv.org/html/2612.28251v1#S4.SS6.p3.1) · A · L2

示范修正改善有效完成，继续扩量时末端误差下降却未带动通过数。

- **原文证据** 在物体系规划并检查持续接触及穿透，五项各三种子、每种 50 个未见初态，原始单示范训练后达到目标 114/750 却无有效完成，纠正后单条和十条分别有效完成 296/750、499/750。
- **对照** PyRUA-DataFarm (2611.05320)
- **边界** 增至 25 条时末端误差继续降至 0.025 米，有效完成却回落到 486/750，均为 MuJoCo 测试。
- **证据位置** §§3.2, 4.6–4.7, Table 3
- **下一步** 控制学生模型和训练成本，测留出集。

### [RAC-Nav](https://arxiv.org/pdf/2612.28726v1#page=19) · A · L2

实时导航里要同时衡量抵达、避让和合规，异步执行本身不保证安全到达。

- **原文证据** 固定 Astra 和运行接口，在中等人流 64 个配对回合，推理时暂停仿真、实时等待、异步缓冲和异步加 10 Hz 防碰撞的安全到达率依次为 17.2%、6.3%、1.6%、32.8%。
- **对照** RUABench (2612.25287)
- **边界** 安全到达只排除机器人主动接触，若任何接触都算失败，最后一组降至 17.2%。
- **证据位置** §§5.2–5.3, Table 4, Fig. 9
- **下一步** 分开改变人流、模型延迟和本地监控频率。

### [TENET](https://arxiv.org/html/2612.29296v1#S2.SS4.p9.1) · A · L2

只比较首尾版本会漏掉中间退步，逐次交接的约束能补上这段记录。

- **原文证据** 固定首尾部署，只改变何时保护已通过目标。14B 的 3,770 个首尾成功组合中，暂时失败从 419 降到 7。
- **对照** 123 Rounds (2609.31760)
- **边界** 程序库回放测试的是版本选择规则，不是策略训练或真机成功率。
- **证据位置** §2.4, Fig. 6
- **下一步** 换未见程序和场景，统计各交接点的短暂回归。

### [Phase-Frame-Object](https://arxiv.org/html/2612.29549v1#S7.T8) · A · L2

真机记录可核查被拒案例并重绑复测，筛查应同时报告覆盖率与条件风险。

- **原文证据** 七项真机任务记录 725 条基础回放。目标在场的 451 条中，按阶段、坐标系和物体绑定筛查，五次重叠划分平均放行 72.2%。放行集失败率 4.5%，全执行失败率 29.2%。
- **对照** WorldRUA (2612.38306)
- **边界** 这是执行前的条件风险。未训练新学生，不能把放行集通过率当作全量成功率。
- **证据位置** §§VI-B, VII-A, VII-E–F, VIII-A, Table VIII
- **下一步** 同时报告拒绝率、错拒和拒绝后重规划的结果。

### [WorldWalker](https://arxiv.org/html/2612.30215v1#A2.T8) · A · L2

Zetta 在固定策略下提高并发吞吐。这里允许一次导航跨过模型更新，仿真状态、交互历史和编程工作区都要保留，落后超过四轮的样本组会被丢弃。

- **原文证据** 编程智能体可看图、移动和写工具，在仿真里按终点成功与否学习。同步采样耗时 42.4 分钟，最后 1% 回合占 12.5 分钟，跨更新续跑后平均 11.5 分钟。122B 模型在四项未见场景导航上的平均成功率由基座的 42.7% 升至 83.4%。
- **对照** Zetta ζ (2608.16590)
- **边界** 42.4 与 11.5 分钟只比较采样耗时。四项导航均为仿真验证集，成功率增益包含混合监督微调和闭环强化学习，未隔离异步调度的学习效果。
- **证据位置** §§4.1–4.3, 5.1–5.4, Apps. A.1–A.2, B.4, Tables 1, 4, 8, Fig. 24
- **下一步** 固定算力和任务分布，比较同步与异步达到同一留出成功率所需的总时间，并按任务长度统计丢弃率。

### [LOGIC](https://arxiv.org/html/2612.30258v2#S5.T3) · A · L2

编程智能体针对不同的把手位置、铰链方向编写候选程序，让仿真实测决定保留哪些。等预算消融能区分几何假设和重复生成的作用。

- **原文证据** 九项操作中，六项给仿真状态、三项用 RGB-D。保留调参和演化、把几何分支换成同预算重复采样，平均成功率从 82% 降至 46%。另在 18 项 RLBench 上，冻结程序后每个种子测 50 个留出初态，共五个种子。
- **对照** CaP-X (2603.22435)
- **边界** 18 项中加演化使平均成功率从 65% 至 71%，每项搜索也从约 7.2 万回合增至 17.2 万回合。未验证真机，也未证明胜出程序识别了真实几何。
- **证据位置** §§4–5, Tables 1, 3, 9–10, 12–13, Apps. D.3, F.1–F.6
- **下一步** 固定仿真回合和墙钟时间，比较扩充初始假设、继续调参和重写程序。

### [Near-miss judges](https://arxiv.org/html/2612.30279v1#S5.T2.fig1) · A · L2

即使验收规则不变，明显失败换成刚好没达标的失败，也会改变视觉评分器筛选训练数据的可靠性。

- **原文证据** 逐条示范搜索扰动边界，在 LIBERO-Object 十项任务中让七种本地评分配置从一条成功和两条失败轨迹中选出成功者。两条失败由明显改为临界时，校正标签后的平均选对率从 85.4% 降至 53.8%，只保留相对随机选择优势的 39%。
- **对照** RSIJudge (2611.08318)
- **边界** 这是固定候选池的仿真重排。部分场景复位会重采样固定物件，校正标签有时依赖记录的终态距离。LIBERO-Long 的子目标遗漏结论在可重放子集上未获确认。
- **证据位置** §§3–6, 8, Tables 1–2, 27–28, 30, 36, Apps. H, J
- **下一步** 锁定场景并保存终态，加入受扰仍成功的样本，再用真实策略产生的临界失败检验重排和下游学习。

### [Executable but Not Composable](https://arxiv.org/html/2612.30380v1#A3.T12) · A · L2

技能交接还受已完成指令的影响。固定交接状态后只改计划文本，就能把指令干扰与上游产生的物理偏差分开。

- **原文证据** 在 RoboCasa365 恢复 50 个放入橱柜前的持物状态，固定重训的 π₀.₅、观测和采样噪声。删去要求保持夹紧的已完成移动指令后，三个推理种子平均的放置成功率从 6.0% 升至 96.7%。
- **对照** Boundary-aware policies (2611.32238)
- **边界** 这组干预只测一个任务和专门重训的模型。种子 42 下，删去已完成步骤后有 48/50 放置成功，其中仅 5 例按序完成全部剩余阶段。
- **证据位置** §§2.3, 3.2, 4.2–4.3, Tables 3, 7–8, App. C.2, Table S12
- **下一步** 换成上游策略实际交出的状态，分别改变已完成和未来的指令，独立检查阶段顺序与最终任务。

### [ManiCycle](https://arxiv.org/html/2612.30834v1#S4.SS2.p2.1) · A · L2

同一研发 Agent 可以在补采示范和修改策略权重之间选择。回放可检查预期动作，闭环复测才看到后续状态。

- **原文证据** 17 个 LIBERO 任务分开开发和测试。冻结三版策略在 372 个共同留出起点测试，成功率 64.52%、79.57%、84.68%。随机加示范为 74.19%。
- **对照** EDIT v2 (2612.14417)
- **边界** 两轮中的改动混合了定向示范、微调和直接编辑。没有单独证明选择改进方法的能力跨轮提高。
- **证据位置** §§III-D, IV-A–C, Table II, Figs. 2–3
- **下一步** 固定父策略和试错次数，对比固定方法与 Agent 选方法带来的收益。

### [ExecWorld](https://arxiv.org/html/2612.31059v1#S4.T3) · A · L2

修复 Real2Sim 场景时，执行探测任务能暴露渲染和静态物理检查遗漏的问题。

- **原文证据** Video2World 子集的 12 个困难实例，纯视觉、加入物理反馈、再加入任务反馈时均全部构建成功，功能成功率却依次为 8.3%、41.7%、66.7%。
- **对照** Video2World (2610.04432)
- **边界** 场景和程序都可修改。加任务反馈后场景几何误差从 2.03 增至 2.71 厘米，不能用任务分代替保真度。
- **证据位置** §§2–4, Tables 1–3
- **下一步** 冻结外部策略，在没用于修复的交互上复测场景。

### [Continual RUA](https://arxiv.org/html/2612.31068v1#S4.T2) · A · L2

独立控制物理世界、会话和外部记忆的重置，才能识别跨任务复用。

- **原文证据** Isaac Sim 三场景各五轮，每轮连续八任务。共享空间和事件通知将每轮回复从 360.1 降至 149.1，路程却从 192.17 增至 218.46 米，完成率同为 91.7%。再加证据记忆后为 99.2%、139.29 米。
- **对照** WorldWalker (2612.30215)
- **边界** 使用 1.5 米内理想抓放。回复次数不代表端到端耗时，外界未观测的改变仍需验证。
- **证据位置** §§4.1–4.3, 5, Tables 1–2
- **下一步** 保留世界并独立清空会话和记忆，加入其他人移动物体的干扰。

### [ResetBot](https://arxiv.org/html/2612.31359v1#S5.SS2.p3.1) · A · L2

Agent 可以编写生成训练起点的程序。接触和受力状态会改变下游 RL 的学习成本。

- **原文证据** 搬箱训练中，Astra 生成的受力复位库达到 50% 成功需 13.8 亿步，运动学复位需 30.7 亿步。滚轮胎训练成功率分别为 98.8% 和 65.0%。
- **对照** EdgeRunner (2612.29497)
- **边界** G1 真机放箱使用动捕，成功 17/26。训练中受力复位搭配直接关节控制时，放箱最高仅 49%。
- **证据位置** §§IV–VI, Figs. 4, 7
- **下一步** 固定控制接口和训练预算，比较复位库对下游可达性和真机成功的影响。

### [CORES](https://arxiv.org/html/2612.31577v1#S4.SS2) · A · L2

几何、负载和控制响应需要相互匹配。CORES 成套生成这些参数，并把执行动作的本体规格交给策略。

- **原文证据** 作者用 50 款参考机械臂估计设计分布，约 8.6 万种生成本体产生 140 万条仿真示范。仿真未见本体开抽屉，从无本体输入的 46% 提高到 61%。只改变控制频率时，未见频率抓放从 38% 提高到 77%。
- **对照** RDUA (2612.30328)
- **边界** 消融只在仿真中做。上机策略还用了 MolmoB0T 和 DROID。扩量实验未报告固定总示范数的对照，RAX 仅能在仿真探索。
- **证据位置** §§III-A–C and IV-A–C, Figs. 4, 6, 8, author figure data
- **下一步** 固定示范总数，分别改变实际本体与输入规格。对齐动作接口后再归因规划能力。

### [VibeArena](https://arxiv.org/html/2612.32424v1#S4.F7.fig1) · A · L2

把修复经验写入造景规则和检查顺序，再用同一控制器检验新场景能否操作。

- **原文证据** 在 135 条描述上迭代 8 轮，独立重复 5 次。冻结生成经验后，在 Isaac Gym 中用 30 条留出请求、每条 10 个配对初态，开门取物成功率从 40.0% 升至 53.0%。生成或加载失败也计入分母。
- **对照** 3DSceneBench (2612.25847)
- **边界** 控制器没有更新。结果支持生成的世界更容易完成指定操作，尚未检验新生成器能否训练出更好的策略。
- **证据位置** §§3.3, 4.2, 4.4–4.5, Tables 5–6, Apps. A.5, D.5
- **下一步** 以相同试错预算分别在两版生成器上训练，再用同一批外部任务评测。

### [Counterfactual recoverability](https://arxiv.org/html/2612.32650v1#S6.T6) · A · L2

目标尚未明确时从同一状态分支，可以检验提前行动后还有哪些目标可达。

- **原文证据** 40 个 LIBERO-Goal 场景，截止为第 40 步。最差目标相对最优动作的损失，预先算好是 0.242，计入七步解码后是 0.492，原地等待是 0.517。补回上一条执行器命令后，第 52 步有 35/3,840 个测试结果改变。
- **对照** Observation timing (2612.18240)
- **边界** 指令揭晓时间固定。算上解码耗时，学习方法相对高度规则没有显著优势。重复恢复也会有差异。
- **证据位置** §§IV–VII, Tables VI, VIII, XI and §V replay audit
- **下一步** 分支前核对仿真器、控制器、待执行队列和策略状态，再计时比较。

### [Hidden force regimes](https://arxiv.org/html/2612.32913v1#S5.F5) · A · L2

外观看起来相同的接触任务，示范的负载覆盖可能决定能否迁移。

- **原文证据** 真机拔塞的 20 条 ACT 示范中，把两条 6 N 示范换成 18 N。三次训练、每档各测 30 次，在 12 N 下从 11.1% 到 82.2%，在 18 N 下从 0 到 46.7%。
- **对照** LATCH (2612.38887)
- **边界** 力值是电机端参考阻力。拉动时长未匹配，单独的延时对照只有一个种子。
- **证据位置** §§IV, V-B–C, VI, Fig. 5 and Table III
- **下一步** 匹配受力时长后留出新阻力，记录过载和成功率。

### [CHEF](https://arxiv.org/html/2612.33472v1#S6.T2) · A · L2

智能体按任务提议微调配置，用旧示范的损失变化筛选。省去的是筛选时的旧任务复测，新任务仍需仿真。

- **原文证据** π₀.₅ 在三项 LIBERO-PRO 物体换位任务上各用 60 个开发布局筛选。三次搜索、两个复训种子下，相比同提案数的随机搜索，旧任务保留率高 6 个百分点，新任务增益差为 +7 点，95% 区间为 −2 至 +15。
- **对照** PACE (2612.14682)
- **边界** 冻结视觉语言主干，需保存旧示范。将九次选择合并成固定配置后，在另外三项任务上仅比原策略提高 1 点。
- **证据位置** §§IV–V, VI-A, VI-D, VI-G, Tables II–III
- **下一步** 同等算力下比较智能体提案与直接扫描已有适配器的缩放系数，并复测未用于筛选的旧任务。

### [VLM reward judges](https://arxiv.org/html/2612.33811v1#S6.SS2.p2.1) · A · L2

匹配初始错误率的随机评委揭示检出率下降有别的解释，改变奖励投机判据。

- **原文证据** 在三个人工设计漏洞的环境训练 OpenVLA。54 种评判器与惩罚组合中 51 种后期的违规检出率低于早期，18 种下降超过 15 个百分点。
- **对照** Near-miss judges (2612.30279)
- **边界** 误报也在下降。匹配初始错误率的随机判定对照说明，检出率下降本身无法证明策略针对评判器投机。
- **证据位置** §§3, 5–7, Figs. 4, 24
- **下一步** 每一轮都用独立真值和冻结的跨轮样本重测误报与漏报。

### [Rehearsal · Saros](https://arxiv.org/html/2612.34257v1#S6.T3) · A · L2

固定策略更新算法后，预测更准的模型可能训练出更差的控制器。

- **原文证据** RoboCasa 中 Cosmos3-Edge 四项预测指标均优于 GigaWorld-1 Pro。做完 100 次 VLA-MBPO 更新，两者训练出的策略成功率分别为 50.72% 和 54.08%。Saros 从相同的 39.44% 起点达到 56.96%。
- **对照** World-model RL (2612.35592)
- **边界** 受控对照只在仿真中做，真机部分也改了学习方法。
- **证据位置** §§4.1, 5, 6.2.4, 6.4–5, Tables 1, 3, 5
- **下一步** 固定修改程序的智能体，只换模拟器，再做独立真机测试。

### [TreeHarness](https://arxiv.org/html/2612.34417v2#S4.T1) · A · L2

把现场重试、恢复仿真快照、用真值验收拆成三种权限，能分辨搜索收益和可部署的恢复能力。

- **原文证据** RoboCasa365 预训练厨房 1,500 个实例，冻结 Awomo-0.5I。直接执行成功率 63.3%，分层搜索不读档 78.7%，可读档 90.6%，再用仿真真值验收 99.6%。
- **对照** PCW (2611.36808)
- **边界** 读档改变可用的重试机会。目标厨房 150 例、10 分钟、不读档时，检索匹配经验从 47% 升到 65%，随机记录反降到 23%。
- **证据位置** §§3–4, Tables 1–3, App. A
- **下一步** 按物理步数和墙钟双重配平，在同一失败状态比较重做、读档及实际恢复。

### [PARIS](https://arxiv.org/html/2612.34830v1#S4.T1) · A · L2

学生在训练时按需请求纠正，回放只保留实际执行过的动作前缀。分别评估教师如何用经验改进接管，以及撤掉教师后学生能否独立完成任务。

- **原文证据** 每项从 200 至 600 条示范微调 π₀.₅ 开始。四项真机插接各 50 次，40 秒内从完整初态独立验收，无纠正、人工纠正、PARIS 训练后分别成功 150、199、197 次，共各 200 次。另在 Isaac Lab 插销中按需请求将随机请求的 128 次纠正降到 24 次，撤掉教师后从 48/50 升至 50/50。
- **对照** Code as DAgger (2612.10332)
- **边界** 每项每方法只测一个最终检查点。人工标阶段、判终态并决定交还后是否继续。记忆消融对每组分别采样难例，只测介入效果，不能据此认定学生长期受益或已等同人工。
- **证据位置** §§3.2–3.6, 4.1–4.6, Tables 1–4, App. A.1
- **下一步** 固定难例和训练预算，对照有无教师记忆，记录等待、实际执行前缀和交还后的恢复，再独立复训并盲测学生。

### [FoCo-WAM](https://arxiv.org/html/2612.34891v1#S4.T3) · A · L2

同一规划器按需预演动作的接触后果。控制工具调用后能看到预测在哪些任务上反而干扰决策。

- **原文证据** 固定规划器、视觉输入和提示，只切换世界模型的力与接触预测。四项未见接触任务共 40 对初态，成功率由 27.5% 到 42.5%。两项自由空间搭块共 20 对，从 65% 降至 30%。
- **对照** Contact Harness (2611.29377)
- **边界** 每项仅 10 对。真机插充电器 3/10 对 7/10 比较的是视觉基线与整套系统，不能将差值都归给预演。
- **证据位置** §§3–5, Tables 1–3, App. B
- **下一步** 按接触阶段决定是否调用预测，并核对不调用的机会成本与误导次数。

### [Datum](https://arxiv.org/html/2612.35146v1#S4.SS4.p6.1) · A · L2

在相同任务上移除特定技能的示范，区分强化学习能否提高已有技能的可靠性、能否从零学会该技能。

- **原文证据** Datum-4B 在 40 项 LIBERO 任务上做 20 次在线更新，800 个 RL 留出起点成功率由 74.4% 到 80.3%。开炉灶由 8/20 到 16/20。去掉全部 5,157 条旋钮示例后，更新前后均为 0/20。
- **对照** PEAR (2611.18562)
- **边界** 只移除了一种技能。另 38 项任务在更新后有无旋钮示范分别完成 606/760、605/760。只检验当前预算与整任务二值奖励。
- **证据位置** §§3, 4.2–4.4, 6, Fig. 7, App. F Table 13
- **下一步** 先量缺失技能的首次成功概率，再比较补示范、分段奖励和增加探索。

### [Visual reward audit](https://arxiv.org/html/2612.36350v1#S4.SS2.p3.1) · A · L2

示范排序一样，训练出的策略仍可能差很多。可以用仿真直接测奖励对学习结果的影响。

- **原文证据** 在 10 个 LIBERO-Object 任务上，把同一 Robo-Dopamine 势函数从 q 改成 q⁴，排序指标不变。固定 30 万步预算，归一化学习曲线面积平均提高 12.93 个百分点。
- **对照** VLM reward judges (2612.33811)
- **边界** 结论针对有限预算下的奖励塑形，优化器和训练时长都可能改变优劣。
- **证据位置** §§3–4, Fig. 2, Apps. B–D
- **下一步** 为各候选奖励安排相同种子的对照训练，同时报学习速度与最终成功率。

### [ForceDuplex](https://arxiv.org/html/2612.36391v1#S8.SS1.p2.1) · A · L2

指令版本允许接触控制器在执行中撤回旧意图，评测分别看撤销指令和接触恢复。

- **原文证据** 每种配置测 432 次配对仿真。保持场景语言一致，半双工改为全双工，完成率从 38.9% 升至 72.5%。完整接触系统成功 389/432，恢复了 48/48 次卡阻。
- **对照** LiveRUA (2612.34811)
- **边界** 4 毫秒是 96 次改令中从修改到零指令的仿真时间中位数，真机停止时刻未测。真机部分为监督下的演示。
- **证据位置** Table I, §§VII–IX
- **下一步** 在感知延迟下分别记录最后一条生效的旧指令、实际停止距离和恢复效果。

### [Demonstration repair](https://arxiv.org/html/2612.36489v1#S5.SS6.SSS0.Px1.p2.1) · A · L2

扰动回放能发现碰巧成功的示范。原位修改这些示范可以保留过滤时可能丢掉的任务覆盖。

- **原文证据** Square–IIWA 的 1,000 条示范中原位修复 380 条，五个种子的行为克隆扰动成功率从 58.0% 提至 80.3%。固定为 531 条时，筛选为 58.0%，修复为 67.6%。
- **对照** Agentic Data Curation (2612.06252)
- **边界** 22.3 个百分点来自全量仿真数据实验。固定条数是另一组实验，尚缺真机迁移对照。
- **证据位置** §§5.4–5.6, Tables 3–4, Figs. 5–6
- **下一步** 保留修改来源和配对摆位，在另一种控制器及未参与筛查的真实装置上验证。

### [IFRoboEval](https://arxiv.org/html/2612.38776v1#S4.SS4) · A · L2

保持场景一致，只翻转指令规则，能看出智能体是否采纳了要求。

- **原文证据** 416 项任务中，π0.5 达成基础目标的比例为 74.08%，完整遵循指令为 28.68%。六种策略各测 440 对反转指令，即使不要求完成任务，每种也仅有 0–6 对正确切换分支。
- **对照** Talk2Switch (2612.37610)
- **边界** 直接给出动作指令也会失败，无法单独归因于条件推理。
- **证据位置** §§3.2–4.5, Tables 1–2, Fig. 4, Apps D–E
- **下一步** 同一状态分别回放两种直接指令和两种条件映射。

### [SwiftRTC](https://arxiv.org/html/2612.39884v1#S4.F7) · A · L2

真机对照把动作连续性、时延和移动物体搬运联系起来。两种延迟接近的方式在切换跳变和成功次数上仍有差异。

- **原文证据** 双臂 PiPER 以 30 Hz 运行，同一 Phoenix-MWA 权重，关闭动作混合。按传送带成功率反推，SwiftRTC、朴素异步和推理时 RTC 分别成功 13/15、8/15 和 2/15。另测的采集至收到动作块延迟中位数依次为 440.4、455.5 和 855.0 毫秒。
- **对照** VLALagBench (2611.03103)
- **边界** 只测一个低带速，每种方式 15 次，SwiftRTC 偶尔仍会耗尽动作缓冲。在 RoboTwin 配对起点上，SwiftRTC 与 RTC 在 OpenWAM 下为 114/117 对 110/117，在 Phoenix-MWA 下为 84/100 对 85/100。
- **证据位置** §§III-B–D, IV-A–D, Table II, Figs. 5–7, especially §IV-D on conveyor grasps
- **下一步** 用多档带速重复配对起点，逐次记录缓冲耗尽、目标跳变、指令生效时刻和搬运结果。

### [BudgetMix](https://arxiv.org/html/2612.39999v1#S4.T2) · A · L2

目标不同，最省示范的采集方案也会变。评估时要同时记录全任务达标成本和预算用尽后的最大缺口。

- **原文证据** BudgetMix 用历次评测估计各来源对任务成功率的影响，按单位成本的预期收益分配下一批示范。三个种子下，仿真插销三个起始区域在同一次开发评测中都达到 50%，平均需要 699 条示范，均分采集需 957 条。目标降至 25% 后，均分只需 327 条，BudgetMix 需 399 条。
- **对照** Agentic Data Curation (2612.06252)
- **边界** 预算 1,500 条时，没有方法让三个区域同时达到 75%。G1 两种方案最终每项任务各有 25 条示范，均未同时达到 90%。采集顺序、示范内容与训练波动的作用无法分开。
- **证据位置** §§III-C, IV-A–E, Tables II–IV, App. D-B and D-E. G1 checkpoint counts in site.js lines 195–209
- **下一步** 将自适应分配与历史实验选出的固定配比对照，匹配采集、训练和评测总时长，再用新起点逐项验收。

### [Virtual Hand](https://arxiv.org/html/2612.40013v1#S4.T4) · A · L2

在动作映射相同的条件下，策略看到的机械臂姿态决定了补偿能否生效。仿真器还可以在部署时为策略生成观测。

- **原文证据** 每项任务固定 π₀.₅ 检查点，交接时不主动扰动抓姿。Franka FR3 在插销和六角轴插入中，用真机图像通过 7/40，按估计位姿渲染孪生场景通过 22/40。把机械臂重绘为标称抓姿并将动作映回真机后通过 38/40。仿真中给定准确位姿、固定动作映射，仅重绘机械臂就使插销成功数从 0/400 升至 399/400。
- **对照** SpatialHarness (2610.12457)
- **边界** 真机径向间隙为 2.5 毫米，按半速时钟运行。主动扰动抓姿后的真机正式评测只测虚拟手，π₀.₅ 通过 71/80。接触时不再更新抓姿估计。
- **证据位置** §§III-C, IV-A–E and V, Tables II–IV, Fig. 5
- **下一步** 在全速下施加可测的滑移，固定策略对照是否重绘机械臂，记录位姿误差、渲染延迟和实际插入深度。

### [OCE](https://arxiv.org/html/2612.40243v1#S4.T3) · A · L2

复用的主要证据是节约开发成本。六次修订合计 855.3 秒，从头开发需 1,265.0 秒，两组最终只差一次成功。

- **原文证据** 模拟巡检工单先改为按阀门编号找泵，再要求按温度决定是否复查另一台泵。旧程序通过 24/96，修改旧程序通过 96/96，从头开发通过 95/96。后两组分别练习了 28 和 47 次。
- **对照** OpenSauce (2612.17072)
- **边界** 每次改需求，每组只有三份程序，各跑相同的 16 例。地图与建筑模型共用坐标系。只测了一个编程模型，全部在仿真中完成。
- **证据位置** Tables I–III & VII, Appendices A and D, §VI
- **下一步** 在相同时间预算下重复开发，留出新的工单类型，每次修改后回测旧工单。

### [STARS*](https://arxiv.org/html/2612.40330v1#S3.T1) · A · L2

智能体从真机记录修订测量程序，冻结后交给新执行者。这个真机基线能帮助判断哪些技能改进只靠历史观测就能验证。

- **原文证据** 在未见主板 E 上，同一模型最多做三次决策来靠近每个部件。直接控制对准 6/79 次，使用在线练习形成的库为 42/80，加入离线修订后为 53/80，再用 A 到 D 板测试记录修订后为 60/80。
- **对照** X-Harness (2611.34778)
- **边界** 分母是部件接近次数，整板一次拆完的可靠性未知。每类部件有一次人工示范，入口容差和参考位姿由人给定，判分放宽 0.5 毫米。全程未用仿真。
- **证据位置** §§III-A–E, Table I, §§IV-A–C. Board E and stage comparisons
- **下一步** 将回放选出的修订版放回闭环，从新起点重测，特别检查第一步改变腕部视野时的表现，并记录整板完成率。

### [WEDex](https://arxiv.org/html/2612.40532v1#S4.SS4.p4.1) · A · L2

工具价值依赖调用它的模型。要逐个模型报告，并区分偶尔做成和稳定完成。

- **原文证据** 七个模型在 19 个真机双手任务上，完整接口平均成功率为 28.9%，去掉手型库后为 22.1%。Astra 6.3 却从 117/190 升至 68/95，提高十个百分点。
- **对照** RUIBench (2611.31115)
- **边界** 删去手型库也会移除相关提示、视觉标记和参考点。按任务配对，完整接口每个模型每题十次，消融组各五次。
- **证据位置** §§3.5, 4.1–4.5 and Appendix E, Tables 2 and 5
- **下一步** 相同状态下对比手型调用与关节目标，控制提示差异，检查接触从何时开始不同。

### [SCTC](https://arxiv.org/html/2612.40577v1#A3.T10) · A · L2

分开改变外观和动力学，能检查智能体修程序时哪些模块可以保持不动。评测端保留仿真真值，程序根据图像在本地执行。

- **原文证据** 仿真 PushT 的 11 种视觉变化各测 300 个种子，按五类扰动等权平均。原程序成功率 52.51%，只修视觉编码器 99.87%，允许修改全部模块 99.84%。另一次将质量增至 20 倍的实验中，原版、只改控制器和不限范围修改分别为 46%、88.7% 和 90.3%。
- **对照** GaP (2607.05369)
- **边界** 表 2 只选了四类中的六种条件，冻结基线为 11.21%。质量实验换了编程模型，每种修改范围独立修三次，每次测 100 个种子。两组都未验证真机迁移。
- **证据位置** §4.2 Table 2, Appendix C.1–2 Tables 10–11, E.2 Table 18
- **下一步** 交叉改变外观和动力学，固定开发预算比较局部与不限范围修改，回测旧条件有无退化。

### [Auriga-Atom](https://arxiv.org/html/2612.40608v1#S6.T3) · A · L2

区分工具可用和实际接管，才能判断系统在哪些回合获益，以及归因还缺什么对照。

- **原文证据** 800 个配对回合中，Auriga 接入 Auriga-Atom 后从 396 次成功变为 418 次，救回 89 次、损失 67 次。动作模型实际控制过机器人的 254 局中，两套系统各成功 189 次。
- **对照** Versal (versal)
- **边界** 按事后实际调度分组。其余 546 局贡献了全部 22 次净增，但是否调用取决于现场。总体配对检验 p = 0.092。
- **证据位置** §§6.1–6.4, Tables 3–5 and D.2
- **下一步** 在相同的可调用时刻随机允许或阻止委派，固定监督器观测与预算。

### [NetScribe](https://arxiv.org/html/2612.40615v1#S4.SS6.p1.1) · A · L2

脚本教师、DAgger、PPO 和联合视觉蒸馏生成经过验收的专家网络。模型学习输出共享策略的任务专属权重改动。仿真还可为训练提供失败策略及对应的正确权重。

- **原文证据** 在初始成功率低于 50% 的五项未见 ManiSkill3 任务上，模型每轮依据一次失败改写策略权重。按最终状态计分，平均成功率从 16.3% 到一轮后 41.6%、三轮后 52.9%。改写程序的 AOR 三轮后从 12.0% 到 27.9%。
- **对照** Harness² (2611.41846)
- **边界** 仅在仿真验证。改写实验固定目标，每次修改后每个种子另测 50 局。另一次 39 个目标的对照中，AOR 总体 45.1%，高于写权重的 43.3%。后者在动态和精细操作领先，在静态任务落后。
- **证据位置** §§3.3, 4.1–4.6, Tables 1–5, Appendices B and G
- **下一步** 整类技能留出，固定修复尝试次数，在新的真机起点和原有目标上重测修改后的网络。

### [Obs2Act](https://arxiv.org/html/2612.40783v1#S4.T1) · A · L2

智能体可以把失败归为策略经验，也可以改写感知工具。部分任务退化，说明新工具要分开检查定位和接触后的表现。

- **原文证据** 三轮后，感知工具与文字记忆一起更新的系统在真机完成 14/15 次，只更新文字记忆的 RPent 完成 8/15 次。其中 USB 插入分别为 4/5 和 0/5。RoboDojo 同任务迭代从初始的 5/15 提至 8/15，叠碗和放瓶子各少成功一次。
- **对照** RAX (2610.22496)
- **边界** 真机每项只有五次，仿真每项三个布局，后者对照是初始智能体。交接消融在历史检查点上问答，不能据此判断实时执行能否恢复。
- **证据位置** §§3.2–3.4, §4.1.2, §4.2 Figure 4, Tables 1 and 3, §5
- **下一步** 用同一批传感器记录回放不同版本工具，再在新布局中比较只改工具、只改记忆和同时修改，保留滑脱和碰撞情形。

### [MoRA-World](https://arxiv.org/html/2612.40964v1#S7.F21) · A · L2

编码智能体把一次示范写成相对物体的接触步骤。PhysX 推进场景，视频模型生成策略看到的画面。数据生成和闭环评测各有独立实验。

- **原文证据** 87 个配对起点分属十种任务条件。按条件汇总后，仿真与真机成功率的相关系数为 0.980，平均绝对误差 3.7 个百分点。一个陌生抓瓶条件下两者分别为 75.0% 和 91.7%。
- **对照** TwinTrial (2612.26425)
- **边界** 相关系数按十个成功率算。单局成败是否一致、同任务多个策略的排名是否可靠仍待验证。物理状态正确时，生成画面也可能出错。
- **证据位置** §§6.1, 7.4–7.5 and 8, Figs. 20–21
- **下一步** 固定起点换多个模型版本，对照接触状态、生成画面和真机判定。

### [ETA0](https://arxiv.org/html/2612.40976v1#S5.SS4.p1.1) · A · L2

实验把没有新指令的恢复与照着纠正指令执行分开。既要记录首次错误动作，也要记录最终恢复。

- **原文证据** 夹爪下降到 100 毫米以下时，作者暂停 Franka 并移走积木。恢复后给新图像，不发纠正指令。ETA0 与仅用仿真轨迹微调的版本各成功 5/5，其中分别有两次、三次先在原位抓空。
- **对照** PEAR (2611.18562)
- **边界** 每版只有五次，且明确暂停了机械臂。模型通过 OpenETA 查询感知和发运动命令，无法测出持续运动中的反应延迟或外部技能交还。
- **证据位置** Tables 3 and 6, §§2.1, 4.1 and 5.3–5.4
- **下一步** 用同一批无扰动起点对照持续执行与暂停后移物，记录首次纠正动作的时间。

### [WSP4VLA](https://arxiv.org/html/2612.41035v1#S5.T2) · A · L2

同一套修复方法可以跨任务复用，直接迁移它算出的权重可能反而降低成功率。

- **原文证据** 960 次 LIBERO 视角旋转试验中，SmolVLA 原版成功 572 次，直接复用源任务改过的权重成功 557 次。同一编辑程序改用各目标任务自己的图像校准后成功 746 次。
- **对照** Weight repair (2612.17806)
- **边界** 按任务编辑需要额外配对图像。Meta-World 上共享修改让扰动条件从 20/96 升至 23/96，原始条件却从 31/48 降至 24/48。
- **证据位置** §§3.1, 5.1, 5.4–5.5, Tables 2–5 and 9
- **下一步** 分别测源任务更新直接迁移、目标任务重新校准与方法复用，并统计旧起点损失。

### [Manicraft](https://arxiv.org/html/2612.41040v1#S4.T2) · A · L2

仿真反馈目标部件的行程、底座滑动与接触失效阶段，智能体可据此改变另一只手的支撑方式。

- **原文证据** 在 70 件关节物体上选出 100 项任务，智能体编写手部动作成功 83 次。去掉仿真姿态筛选和反馈后成功 27 次，保留检查但沿关节轴运动成功 71 次。大规模生成时，28,457 次尝试中有 23,316 次合格。
- **对照** RoboCodeVerse (2612.10470)
- **边界** 消融同时撤掉两项检查。测试题取自生成任务池。两只浮动手没有前臂。下游仅测 ARCTIC 上的动作生成，机器人闭环表现未知。
- **证据位置** §§3.2–4.4, Tables 2–3, App. D.6
- **下一步** 固定仿真预算，分开测姿态筛选与反馈修订，再加上手臂约束，在新物体上检验程序。

### [RUA-Forget](https://arxiv.org/html/2612.41181v1#S2.T1) · A · L2

把物理状态和对话历史分别切换，才能看清记忆的作用何时反转。固定新画面、程序状态和剩余步数，可区分清空对话和再看一眼的收益。

- **原文证据** 在 LIBERO 的 131 段 Fast-RUA 4B-RL 抓取历史上，搬运中滑落后清空对话，成功从 24 次增至 82 次。抓稳时清空，成功从 113 次降至 58 次。两类等权平均仅提高 1.15 个百分点。
- **对照** LiveRUA (2612.34811)
- **边界** 推理和检查时仿真暂停。CaPtain-4B 在完好抓取上的损失小得多。另一次在线对照预定了 140 局滑落，其中 131 局在各对照组都实际发生。
- **证据位置** §§2.1–2.4, 4, 6, Tables 1, 10, 22, 37, 43 and Appendix F
- **下一步** 让物理时钟持续运行，复测四个分支，按实测滑落频率加权。分别记录误清空和重抓后真正完成任务的次数。

### [AWKN-Mark](https://arxiv.org/html/2612.41209v1#S4.T2) · A · L2

评测器切换指令并清空未执行动作。整局成功率持平的 61 组比较有 48 组能用阶段分区分，部署时却可能要智能体自己决定何时切换。

- **原文证据** 评测器给出当前阶段指令，Awaken-RUA 的冻结程序在 18 项任务上标准起点通过率 85.0%，偏移起点 59.17%。另一组实验只比两种学习策略，仿真与真机在四项上的排序均一致，但 GR00T N1.7 分拣真机通过 6/10，仿真仅 1/10。
- **对照** TwinTrial (2612.26425)
- **边界** 每项先探索 128 局，评测时不再调用语言模型。真机对照未测 Awaken-RUA。两端起点可能不同，上架成绩取四段的均值。
- **证据位置** §§3.3–6, Tables 2, 9, 14, 17, Apps. B.1, C.3–5
- **下一步** 统一动作队列，比较外部给定与自主切换阶段。对齐真机起点，再把冻结程序纳入迁移评测。

### [TestDrive](https://arxiv.org/html/2612.41273v1#S5.T4) · A · L2

评测器从历史试验学习如何修正先验，收益集中在还没跑新场景的时候。获得少量新证据后，优势明显缩小。

- **原文证据** 在 CARLA 中固定 SimLingo，按驾驶动作类别沿用以往的估计偏差修正，新场景尚未测试时的问答准确率从 41.2% 升至 50.4%。请求回放 14 条仿真记录后，两组为 64.9% 和 65.4%。结果按 24 种场景顺序的第 2 至 7 轮平均。
- **对照** RoboNemesis (2612.35259)
- **边界** 变化发生在评测器。题目由模板生成，可能共享参考轨迹。每个驾驶策略有独立记忆，跨策略、跨引擎和迁移到机械臂操作的效果未知。
- **证据位置** §§4.2–4.3, §5.3 Tables 3–4, Appendices A, C.1 and D.3
- **下一步** 策略更新后复测旧经验能否迁移。在补跑前后分别与留出答案对比，把无效请求也计入预算。

### [ProDigi](https://arxiv.org/html/2612.41434v1#S4.T3) · A · L2

智能体还没看到任务，就用机器人模型和标定信息开发可复用工具。每局都从同一份工作区和对话开始，因此可以测准备的价值，排除前几局测试积累的经验。

- **原文证据** RoboLab-Dex 上，给 GPT-6.3 Astra 全套工具但不让它提前准备，完成 91/120。提前准备后，精简工具完成 109/120，全套工具经评分修正完成 113/120。锁住腰部后降至 69/120。
- **对照** PyRUA-Dex (2611.33144)
- **边界** 原判据给基线 110/120。每题只跑种子 0 一次，推理时仿真暂停。真机只测五项任务，15 次成功 12 次。
- **证据位置** §§2.1–2.4, 3.1–3.2, 4 and 6, Table 3 and Appendices A–C
- **下一步** 独立重复准备过程，分别冻结工作区和对话，用相同任务复测，分列自动评分与修正结果。

### [AsyncRoboSim](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15) · A · L2

推理时物理继续推进，两个任务里的仿真排序都更接近真机排序。

- **原文证据** 每项取有真机记录的九个策略，按表格重算秩相关。同步暂停改成异步后，Can 从 0.485 升至 0.664，Square 从 0.782 升至 0.975。每策略每种仿真各 400 次，真机 20 次。
- **对照** VLALagBench (2611.03103)
- **边界** 排序相符时成功率仍可能偏差很大。Can 上 BC-GMM 异步仿真为 93%，真机为 30%。仅两项有硬件试验。
- **证据位置** §§3–4, Tables 1, 5–6, pp. 5 and 15
- **下一步** 在新任务和智能体闭环中复测排名，另报成功率绝对误差。

### [DM1-Flash](https://raw.githubusercontent.com/dexmal/opendm/68804d3efef1b905d115448aad725c11e43d6dd4/docs/paper/DM1-Flash-Towards-Dexterous-Intelligence.pdf#page=16) · A · L2

最有解释力的对照是固定模型切换推理模式。真机横评中 Skydive 通过键盘控制，Skydive 与 GPT-6.3 Astra 的终止条件也不同，系统排名无法单独解释推理的作用。

- **原文证据** 同一款 5B 模型在 178 项真机任务上每种模式各测 534 次。开启显式推理和规划后，整程成功率从 54.87% 升至 62.92%。推动从 57.1% 升至 82.5%，擦拭从 40.0% 降至 23.3%，拉动从 23.8% 降至 9.5%。
- **对照** RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo)
- **边界** 开关同时改变推理和规划，没有等时延对照，也未在仿真中报告两种模式的对照。RoboDojo-Sim 的 44.41 分与 35.03% 成功率分别按五类等权平均。
- **证据位置** 28 December report, §4.3 pp. 9–10, §§6.1–6.2 pp. 12–16, Table 1, Figures 10 and 13, §6.5 pp. 23–25, Tables 4–7. OpenDM lines 46–48 and 258–264.
- **下一步** 固定布局、时钟与限时复测两种模式。记录实际启用的模式、控制频率和含失败的用时，按动作类别比较整程成功率。

### [LoopRUA · PhyRC](https://arxiv.org/html/2612.40549v1#S5.SS4.p4.1) · A · L2

作者统计了低成本筛查与新布局整局验收意见相反的案例，并把冻结程序交给外部裁判。

- **原文证据** 两台机器人协作穿衣。换新布局从头跑完后，15 项候选修改中有 7 项被否决，其中 5 项此前获回放、小样本试跑或历史记录支持。两队在 3 个隐藏布局上均得 50 分满分，LoopRUA 以每秒 0.393 对 0.163 分赢得决胜。
- **对照** 123 Rounds (2609.31760)
- **边界** 两条关键设计原则来自人工。冻结程序只用 RGB-D 与本体状态，运行时不调用视觉语言模型。仿真中布料会附着在夹爪上，已得分数保留，身体受力不计分。未比较多次独立开发。
- **证据位置** §§IV-C, V-B, V-D, V-H, Table I and earlier public challenge records
- **下一步** 等成本重复开发，比较仅凭回放验收与新布局整局验收，再换尺码测试并单独检查最终穿戴状态。

### [Versal](https://latentversetech.com/assets/docs/versal_technical_report.pdf#page=13) · A · L2

规划器可让语言策略执行常规动作，持续监控进度，必要时直接接管。系统级对照中最明确的变化是减少调用，整局净增六次成功。

- **原文证据** RoboDojo 的 42 项任务各测三个布局。GPT-6.3 Astra 直接控制通过 45/126，接入 Versal-9B 后通过 51/126。报告平均耗时从 205.0 降至 146.6 秒，平均每局模型调用从 40.3 降至 25.3 次。
- **对照** X-Harness (2611.34778)
- **边界** 委派、监控和末端接管同时变化。策略执行 54% 的步数只来自一个回合。另一个 4B 适配实验使用人工纠正，从接管数据自动再训练仍是设想。
- **证据位置** Report pp. 7–8 §2.3 Fig. 6, pp. 12–13 §§3.3–3.4 Figs. 11–13
- **下一步** 固定起点，分别测直接控制、策略单独执行、改令和接管，记录两个方向的成败变化以及交还控制时的动作间隔。

### [Peak / Dusk](https://zenodo.org/records/25214329/files/main_arxiv3.pdf#page=25) · A · L2

增加搜索候选反而可能放大稀疏采样检查器的盲区，应该用更细时间分辨率复核。

- **原文证据** 24 个仿真接触场景每 25 毫秒采样一次接触力用于判分，将候选从 1 增至 16 时验证通过率保持 100%，完整过程违规风险却从 38.0% 升至 54.2%。
- **对照** RSIJudge (2611.08318)
- **边界** 增幅全来自六个混合场景，恢复全频硬阈值能翻转趋势，仅修连续惩罚不改变胜者，不能外推任意搜索器。
- **证据位置** Fig. 3A–D, Appendix D.A, p. 25
- **下一步** 改变采样频率和搜索宽度，按物理步重判。

### [StreamingRUA](https://arxiv.org/html/2612.37232v1#S1.T1) · A · L2

答案正确也会错过最后的可行动作。单独关掉接触，可以区分等待本身的价值和预测变准的价值。

- **原文证据** 每次都答对方向，立即下发在实时为 0/64，仿真每秒对应墙钟 16 秒时为 64/64。另一接物实验中晚转向 10 毫秒提高 12.34 个百分点，禁用支架接触后只提高 1.48 点。
- **对照** Observation timing (2612.18240)
- **边界** 结果取决于仿真轨迹和接触几何。旧 Zenodo 稿已有接物对照，同一结果只算一次。
- **证据位置** Table 1, §7, Fig. 5, prior Zenodo 25306657 Fig. 8
- **下一步** 固定消息内容，分别改变下发时刻与接触几何，加入实测执行延迟再验证。

### [LIBERO-CF](https://arxiv.org/html/2602.17659v3#S5.T3) · A · L3

在每次执行中同时检查熟悉任务和当前请求，能直接测出策略做成另一件事的频率。

- **原文证据** LIBERO-CF 四个套件每任务测 50 次。π₀.₅ 按替代指令完成任务的套件均值为 13.2%，完成原训练任务为 60.9%。无需训练的动作引导使指定物接触率从 30.8% 升至 40.5%，指定任务完成率升至 16.8%。
- **对照** IFRoboEval (2612.38776)
- **边界** 接触可能是偶然的。移除熟悉物体会改变场景，双路推理增加延迟。真机实验随机改变物体位置。
- **证据位置** §§4–6, 7.3, 8, Tables 2–3 and 6, App. B.1, eval/main_cf.py L178–194 and L257–332
- **下一步** 从每个恢复的状态双向换指令，在物理持续推进时计入引导计算耗时。

### [ReSteer](https://arxiv.org/html/2603.17300v1#S3.T1) · A · L3

公开实现能核对同任务和零步切换如何影响总分，还能发现执行中改令改善时直接起步的退化。

- **原文证据** 作者重跑 LIBERO，按不同任务配对计分，π₀.₅ 为 34.0%，加入 4,500 条过渡轨迹后为 57.3%，再用成功切换轨迹训练为 59.6%。每个切换时刻各测 900 局，第 0 步原策略和最终策略为 97% 和 92%，第 25 步为 34% 和 88%。
- **对照** Talk2Switch (2612.37610)
- **边界** 按协议复算，每策略两万局中 2,000 局任务不变，900 局在首次行动前换令，实际执行后改令为 17,100 局。300 步含前缀。发布版与论文的布局和标签大小写不同，且比上游 LIBERO 放宽了一项摆放判据。
- **证据位置** §§III-B–C, IV–V, Table I. Release docs/replication.md L14–35, L77–96, L137–147, docs/protocol.md L15–31, L52–59, eval/rollout.py L63–86, eval/score.py L33–60
- **下一步** 分开统计直接起步、任务不变和执行中改令，固定剩余动作预算、标签大小写和摆放判据。

### [InSight](https://arxiv.org/pdf/2606.24884v2#page=6) · A · L3

匹配起点的停步、学习尝试成本与端到端复用，可分别检验原语能否停准、习得和串联。

- **原文证据** xArm 按原语切分抓放示范后，在原语边界正确停下 16/16 次，未切分时相同起点为 0/16。分别学会拧盖和倒物后，未用组合示范，14 步原语串联成功率 80%，零样本 CaP-X 为 4%，各 25 次。
- **对照** Executable but Not Composable (2612.30380)
- **边界** 停止测试发生在预定原语边界，未测任意时刻取消。仿真中接近已打开的抽屉就可能提前把它关上，作者增加视觉语言模型检查。新动作限单轴，复位仍需人工。
- **证据位置** §§III-B–C, IV-B–D and V, Table I, Figs. 5–9, Appendix A, pp. 4–8 and 10. sim/libero_flywheel/vlm_flywheel/flywheel_execution.py L717, L801–808, real/xarm_flywheel/runner.py L593–640
- **下一步** 记录每个原语的结束原因与留给下一步的状态，在预期边界前后分别起测，并回归旧技能。

### [BiGym 2.0](https://arxiv.org/html/2610.07594v3#S4.T2) · A · L3

独立重复开发把产出好程序的概率与冻结后执行的可靠性分开。

- **原文证据** 九项 G1 任务中两款智能体各独立开发三次。复核 54 份程序对应的 5,400 个结果，Opus 装杯三版分别成功 83、1、1 次，各测 100 次。表 II 总均值分别为 Opus 61%、Astra 65%、π₀.₅ 75%。
- **对照** RLE-Bench (2609.34210)
- **边界** 编程智能体每次只看一个示范视频，学习策略用 60 条。工具消融在另一构建版完成。关洗碗机的初态固定。
- **证据位置** §§III-D–E, IV–VI, Tables II and IV, App. G · manifest.csv and policies.csv
- **下一步** 配平观测和示范权限，重复开发，再换全身控制器检验迁移。

### [RoboRSI](https://arxiv.org/html/2610.12424v1#S4.SS5.SSS3.p2.1) · A · L3

论文分别统计新增成功和丢失的成功。公开的跨任务验收函数按使用过该技能的任务比较成功数，数量持平仍可能掩盖成败互换。

- **原文证据** 在 LIBERO-Plus 的 600 对相同起点上，开放组合技能后成功数从 129 升至 174。86 对只在开放时成功，41 对只在关闭时成功。
- **对照** Robota-RSI (2612.13193)
- **边界** 消融单独选了 120 项任务，各五个种子。耗时中位数来自另一批 118 项任务。主实验中多组任务边测边更新技能库。
- **证据位置** §4.5 Fig. 10 and Tables 1, 5. episode_gate.py lines 116–181
- **下一步** 技能升级时保留每个起点的结果，同时测旧任务退步和未参与开发的任务迁移。

### [RoboCombine](https://arxiv.org/html/2610.15425v1#S5.T2) · A · L3

切换时机正确仍有大量失败。比较机器人复位和从可行交接状态开始训练，可以直接检验起点采样方案。

- **原文证据** 基准给定正确顺序和切换信号。19 种两阶段组合各测 20 次，π₀.₅ 基线按序完成率为 2.63%。随机扰动组完成 16/380，仅复位机器人组完成 36/380。把常规起点与成功示范末段中仍可执行目标技能的状态混合训练，只用单项技能示范，无需复位即可完成 69/380。
- **对照** Boundary-aware policies (2611.32238)
- **边界** 训练也可能改变第一阶段的表现。真机在给定切换信号下测了 13 项任务，每项 5 次，平均进度从 0.75 提至 0.80。公开代码默认丢弃待执行动作，论文则先执行完当前动作块。
- **证据位置** §§3.2, 4.2, 5.2–5.3, Tables 2–3, Apps. C.4 and D.1. README lines 285–297 and handoff_eval/hse.py lines 125–207
- **下一步** 固定首项技能，让不同的第二项技能从同一批交接状态接手。分别改变切换信号来源和剩余动作的执行方式。

### [YUBI-Real2Sim](https://arxiv.org/html/2610.17521v2#S5.T2) · A · L3

仿真能排对策略顺序，也可能严重高估或低估实际成功率。用画质验收场景前，要先证明它能发现会把策略排错的缺陷。

- **原文证据** 原始重建场景在九组场景与任务组合中有八组选对了真机胜者，但成功率平均绝对误差达 31.39 个百分点。随机移除 30% 的采集视图后只选对六组。按场景留出，最好的图像指标判断排序是否可靠时答对 32/45，一律预测可靠反而答对 35/45。
- **对照** Raiden (2612.36361)
- **边界** 三个场景、三项任务，每项各自对比两个 π₀.₅ 版本。每个策略每个场景跑真机 20 次、仿真 80 次。45 次判断复用了这三个场景。公开版只有两套杯子任务配置。
- **证据位置** §§III–V, Tables I–II, Fig. 4. Public FR3 Flat release configuration and documented scope.
- **下一步** 新增独立场景，冻结质量阈值，统计通过验收却选错真机策略的场景，同时报告成功率误差。

### [How-level instructions](https://arxiv.org/html/2610.21251v2#S3.T1) · A · L3

反向纠正检验恢复是否依赖建议内容。只看改令后成功的次数，无法判断策略有没有听懂。

- **原文证据** 三款通用 VLA 在 SIMPLER 失败的 390 局中，原指令换种子重试恢复 28.2%，保留原种子追加纠正恢复 12.8%，追加相反纠正也有 11.8%。
- **对照** Steer-S1 (2612.15277)
- **边界** 只有重试组改采样种子。离线三组均从头开始。抽查 50 条纠正有 44 条符合实际失败。在线干预另给 240 步，离线只有 60 步。
- **证据位置** Table 1, §§4.1–4.3 and §6. run_stage_rollout.sh lines 16–22
- **下一步** 让三种指令分别使用新旧种子，再从相同失败状态中途改令，与不干预继续执行对照。

### [CuraEval](https://arxiv.org/html/2610.38221v1#S4.SS5) · A · L3

同一批学生训练结果，改动选检查点和评测规则会改变筛选是否值得的判断。

- **原文证据** Square 低维状态扩散策略保留最短的 75%。三组相同训练种子，原评测全量 76.7%、筛选 86.7%；改评末次检查点、200 回合和共同评测种子后为 80.5%、79.5%。
- **对照** CUPID (2506.19121)
- **边界** 三个条件一起改变。代码可核对统计流程，没有原始逐种子结果。多重校正后未显著胜全量不意味着等效。
- **证据位置** §§3.2, 4.1–4.5, Table 1, §5, re-evaluation and comparison scripts
- **下一步** 逐一改变检查点规则、测试次数和起点，另保留同量随机对照。

### [Start suppression](https://arxiv.org/html/2610.41609v1#S5.T3) · A · L3

同时检查十个目标条件，可以发现只统计指定任务成功率时漏掉的非预期动作。

- **原文证据** 按初态复核 200 个 LIBERO-Goal 起点，传入空字符串时 π₀.₅ 有 18 次完成初态文件对应的任务，188 次完成了某个任务。官方 GR00T N1.7 换有效指令后有 192 次完成新任务，收到不可执行的请求时仍有 146 次完成某个任务。
- **对照** Counterfactual recoverability (2612.32650)
- **边界** 实验在一个仿真厨房中以空字符串调用策略。未调用、明确要求停止和指令延迟需另测。门控校准与评测起点有重叠。
- **证据位置** §§III–V, VII, Tables III–V, Apps B–C, data/libero_goal/{pi05,gr00t_n17_official}.csv by g and cond
- **下一步** 记录实际传入的指令、所有达成目标、接触和最大位移。分别测保持、超时与执行中取消。

### [RoboAgentLab](https://arxiv.org/pdf/2611.39431v1#page=77) · A · L3

从 B 升 A。论文把执行、开发和跨轮复用分开，后续平台把试演、候选版本与回归验收连起来。两套数据让人能核对哪些环节还缺证据。

- **原文证据** ManiSkill 三任务各三个种子，工具和代码两组各 9/9。作者另修复空记忆库提示，11 项测试从 6 项通过到全过。后续平台能比较新旧版本，本地合成测试发现回归总分持平仍可丢掉旧成功。
- **对照** Grid · Agentic Robotics (2611.18359)
- **边界** 代码组多了深度、标定和绝对位姿控制。论文版没有后来的版本验收。两库缺少从修改到独立留出收益的完整关联，尚无法验证持续自我改进。
- **证据位置** §6 p.34, Fig.13 p.35, App. B.1–B.3 pp.76–77 · 908d969e8 vs 04b86412e · HF 4583ac36 / 878e701a · roboagentlab-zh.md
- **下一步** 冻结候选版本和判据，在未参与开发的初态上逐例比较新获、丢失和完整任务结果。

### [CAST](https://arxiv.org/html/2612.01738v1#S5.T4) · A · L3

仿真成功轨迹转到目标域后，既要看能否重放，也要保留多种完成方式。

- **原文证据** 四项 MuJoCo 任务保留一半示范，等预算训练扩散策略。FR3 每项 30 次，表 IV 反推全量 33/120，随机一半 38，只按有效性 46，只保覆盖 52，联合筛选 74。
- **对照** CUPID (2506.19121)
- **边界** 源池各半为常规和人为加压示范。十条适配仅用于判别实验，下游使用四项各 64、51、27、23 条目标回放标签。L3 核表。
- **证据位置** §§IV–V, §V-A5, Tables II–IV
- **下一步** 固定目标域回放成本，在自然失败分布下比较覆盖与有效性。

### [LAGEN](https://arxiv.org/html/2612.08038v1#S3.F4) · A · L3

仿真可以用推理进程的实测记录模拟连续慢请求。保留时间相关性的价值随任务而变。

- **原文证据** 核对两策略、三环境和五种 GPU 的 30 种组合。固定延迟、高斯抖动、独立采样和保留连续慢请求时，归一化回报的平均绝对误差分别为 8.93、6.55、4.58、3.81 个百分点。
- **对照** VLA-HIL (2612.13613)
- **边界** 单看十组 MIKASA 拦截，独立采样误差 3.957 个百分点，保留连续慢请求为 3.967。参照是在虚拟任务中实测的 GPU 耗时。
- **证据位置** §§2.2, 3.1–3.4, Fig. 4, §7 and 750 public run pairs
- **下一步** 固定延迟分布，只打乱各进程内的顺序，在留出的机器上比较排序。

### [RoboRAS](https://arxiv.org/html/2612.12589v3#S3.SS2) · A · L3

从真实标定误差推导随机化的中心、范围与参数相关性。官方配置、采样器与合成投影可分别核验，能指导仿真数据如何采样。

- **原文证据** Piper 上 ACT 抓放每组 100 次，未随机化 74%，手调 59%，直接保留 16 维 76%，SAEP 88%。它按工作区内的位姿影响，把仿真不能直接调的误差折算到可调参数，剩余相机偏差另采。
- **对照** Narcissus (2612.26114)
- **边界** 三种本体做了标定，迁移只测 Piper 抓放。缺原始观测和完整配置生成记录。随附配置没有头相机和动态协方差，论文结果未独立重训复现。
- **证据位置** v3 §§3.1–3.2, Eqs. 3–8, Tables 2–3, prior SAEP implementation check at af4e386d1
- **下一步** 保留相同边际方差，分别移除相关性、中心修正和相机残差。在未参与标定的工作区和本体上验证。

### [VLA-HIL](https://arxiv.org/html/2612.13613v2#S5.F5) · A · L3

在 Demo2Eval 关注的场景复现之外，接入实际部署板卡，固定场景起点观察硬件调频对任务结果的影响。

- **原文证据** Isaac Sim 中 Franka 抓取和推动由 Jetson Orin NX 上的 SmolVLA 控制。CPU 固定 1984 MHz，GPU 从 306 调至 918 MHz，每个任务用相同的 15 个起点。公开数据中抓取平均推理 885.2→787.4 ms，观测到动作 1146.9→1076.1 ms，成功 12→9 次。推动成功 2→4 次。
- **对照** Demo2Eval (2612.33436)
- **边界** 板卡实测，机械臂仿真。每档样本少，论文未逐项说明推理期间的时钟模式，不能认定提速导致抓取退化。
- **证据位置** §§IV-A–B, V-A–B, Table I, Fig. 5
- **下一步** 固定起点和板卡配置，分别在暂停与连续物理时钟下记录被跳过的指令、保持动作和任务结果。

### [OpenSauce](https://arxiv.org/html/2612.17072v2#S4.T7) · A · L3

九对迁移和单一技能跨题复用得出不同结论。八套适配器已核查，仍缺独立的技能选择验证。

- **原文证据** 九对仿真任务中，提供源技能后平均成功率从 41.1% 升至 93.3%。另一组把一份技能用于 23 项 RLBench 任务，按任务等权复算从 80.92% 降到 78.55%。
- **对照** RAX (2610.22496)
- **边界** 任务相关性由一人看过结果后划分。真机迁移目标均为 NERO。八份适配器记录中，仅 LIBERO 重跑了完整技能。
- **证据位置** §§3.2–3.5, 4.1–4.2, 4.5.3, Tables 2, 7, 15, App. F.2 · Environment MCP V1.0, VALIDATION.json
- **下一步** 事前选定参考技能，设置无参考组，计入新平台适配成本。

### [PEAR-Go](https://arxiv.org/html/2612.29072v1#S4.SS2.p1.1) · A · L3

把示范切成带判据的阶段起点，让同一训练预算更多覆盖难以到达的阶段。

- **原文证据** 示范用于构造练习初态，不模仿示范动作。LIBERO 上 PEAR-Go 为 76.5%，PEAR 为 73.4%。
- **对照** PEAR (2611.18562)
- **边界** GPU 型号不同，同硬件重跑又把第二阶段截断长度从 256k 改为 160k。
- **证据位置** §§3.1, 4.2, Fig. 7, Appendix B.3 · 2b632a8 / episodes.py
- **下一步** 固定奖励与预算，比较从头开始和从阶段起点开始。

### [FOCUS](https://arxiv.org/html/2612.29411v2#S5.F4) · A · L3

成功的示范里，学生能看出动作依据吗？FOCUS 检查补充视角或历史画面后，预测的动作分布会变多少。变化越大，当前观测越可能缺少关键线索。

- **原文证据** 在两项仿真和四项真机任务上微调 π₀.₅。全量训练的平均成功率为 44.83%。保留 60% 示范时，随机筛选为 36.33%，按额外视角筛选为 62.00%，按历史帧筛选为 68.67%。两种方法平均提升 20.5 个百分点。
- **对照** CodeMotion (2612.32134)
- **边界** 每种条件只训练一个策略。两路都看不到关键线索时，评分可能漏检。L3 核到作者公布的逐任务数据，未复现训练，也未验证智能体生成的示范。
- **证据位置** §§4.1–4.4, 5.1–5.5, Fig. 4b, §6, App. A.1–A.3. Project task plots, lines 1009–1059
- **下一步** 对智能体生成的同批示范，固定学生观测、训练预算和布局比例，对比随机筛选、按可观测性筛选和重生成，单列困难布局的成功率。

### [Hidden Solver Dependencies](https://arxiv.org/html/2612.32182v1#S4.T2) · A · L3

即便接口不动，Agent 写出的控制程序也可能依赖开发时的求解器。交付验收应把后端版本作为独立变量。

- **原文证据** 冻结 16 个双臂抽屉程序，在 320 对留出布局运行中切换阻尼最小二乘逆解的次目标。复算原配置成功 265 次，切换后 152 次，损失 126 次、新增 13 次。仅替换第一次不同的回复能救回 55/126。
- **对照** RoboShadow (2612.09980)
- **边界** 一个模型、两个仿真任务。换另一种求解器的缩放方式时交互效应不显著。没有等条件手写程序对照，无法归因于 Agent 作者身份。
- **证据位置** §§III–V, Tables II–III, Fig. 4
- **下一步** 交叉固定开发后端和验收后端，回放首次不同的求解器回复并观察下游影响。

### [Targeted Trajectory Repair](https://arxiv.org/html/2612.32777v1#Sx4.T3) · A · L3

从学生失败前仍可挽回的仿真状态重新规划，只让学生模仿成功后缀。

- **原文证据** FR3 六项真机任务各 9 个位置、每位置 3 次。每项最终 310 条训练轨迹，按表 3 反推，TTR、DemoGen、MimicGen 分别成功 139、101、69 次，共各 162 次。
- **对照** Code as DAgger (2612.10332)
- **边界** 每项最多 100 个修复后缀。保留失败前缀的消融在仿真做，真机未控制总生成成本。
- **证据位置** §§3–4, Tables 2–3 and App. A
- **下一步** 按相同仿真时长比较定向修复、随机扰动和原样增加示范。

### [Demo2Eval](https://arxiv.org/html/2612.33436v1#S4.T4) · A · L3

异步仿真只纠正一项任务的两策略排序，值得校准时钟，尚难据此选用智能体。

- **原文证据** YAM 五任务、两种策略，每格真机 30 次、仿真各 100 次。按表 IV 公布的百分比复算，同步转异步后平均绝对误差从 11.44 降至 8.64 个百分点，十格 Spearman 从 0.804 升至 0.957。
- **对照** Observation timing (2612.18240)
- **边界** 仅 π₀.₅ 和 XR1。十格有四格绝对误差增大。逐任务两策略排序从 4/5 正确到 5/5，只纠正投币一项，尚无跨 Agent 排名证据。
- **证据位置** §§III-C, IV-C–D, Tables III–IV
- **下一步** 固定初态与模型，交叉替换执行框架，在留出真机上检验排序。

### [LiveRUA](https://arxiv.org/html/2612.34811v1#A1.T10) · A · L3

把动作中的监测和规划分开，能分别测出收到中断、及时停下与完成新目标的差距。

- **原文证据** 固定 Fast-RUA-27B-RL，在 LIBERO-Live 的 40 项任务各用三个种子。对照二元停止加转发，语义监测在目标移动时由 45/120 升至 65/120，改目标时从 46/120 升至 67/120。
- **对照** StreamRUA (2612.26902)
- **边界** 目标移动收益全部来自见过的 32 项任务。8 项未见任务两端都是 10/24，逐例各有三次独有成功。真机 90/90 是中断成功，未测完整重规划成功。
- **证据位置** §§3–5, Tables 3–5, App. A Tables 10–12
- **下一步** 按见过与未见任务分别测试慢漂移、改目标、实际停稳与最终完成。

### [AsyncRUA](https://arxiv.org/html/2612.35234v1#A4.T6) · A · L3

允许预测动作先执行，再依新观测修正，能量化省下的停顿，也要检查哪些动作已经不可逆。

- **原文证据** 固定 SPAR-9B-RL-LIBERO-Fast，20 Hz 控制，LIBERO 配对 2,000 个起点。同步改异步后，平均回合 11.47 降到 7.92 秒，成功 1,989 与 1,986 次，其中 1,977 次两端都成功。
- **对照** SpecRUA (2612.14929)
- **边界** 按控制和等待时间计，排除渲染和通信。原有 12 次成功丢失，另有 9 次得到改善。高速运动可能在纠正前已经发生接触。
- **证据位置** §§3–5, Tables 1–4, App. D Tables 6–7
- **下一步** 加入突发延迟和中途换目标，核对首个无法撤回的物理动作。

### [Raiden](https://arxiv.org/html/2612.36361v1#S7.SS2.p3.1) · A · L3

真机配对和学生训练都有实证，只有一种智能体和一项学生任务，暂限于验证路径。

- **原文证据** 九项任务合并后，含 ASPIRE 在内的五个系统在仿真和真机中排序一致。餐具分类保持微调步数相同，给真机数据加上 ASPIRE 仿真成功轨迹，π₀.₅ 在 40 个分布外真机起点上从成功 5 次升到 12 次。
- **对照** ASPIRE (2607.00272)
- **边界** 每项任务用 10 个开发初态人工调接触和几何。五个系统中只有一个 Agent，每项任务只测一个工位，学生训练也只验证了一项任务。
- **证据位置** §§4–8, Figs. 3–4, raiden_sim/policy/episode.py
- **下一步** 留出整个工位，在同一模型上比较多个执行框架，再将学生训练对照扩到接触密集任务。

### [Talk2Switch](https://arxiv.org/html/2612.37610v2#S3.T1) · A · L3

改令时不重置现场，能采到全新起点无法提供的状态。验收还要核对哪些效果必须保留或撤销。

- **原文证据** 1,540 次 LIBERO-Goal-Switch 试验中，SHINE 到达新目标的比例为 81.43%，满足全部指令的有 1,133 次（73.57%）。原策略直接改目标通过 150 次。真机文本测试分别通过 72 和 29 次，共各 120 次。
- **对照** LiveRUA (2612.34811)
- **边界** SHINE 还使用了切换示范。保留状态占 915 次，按序组合仅 60 次，不能分离采集器贡献。
- **证据位置** §§3–4, Tables 1–5 and published Goal-Switch rows
- **下一步** 匹配数据预算，冻结采集器，在新切换点逐类报告约束是否满足。

### [WorldRUA](https://arxiv.org/html/2612.38306v1#S4.T2) · A · L3

局部预演缩短仿真耗时并改善表现，真机样本和简化接触仍限制替代完整仿真的判断。

- **原文证据** Opus 5.5 在 500 回合 RoboTwin 2.0 上，ORA 成功率 85.0%、平均 12.7 分钟，WorldRUA 为 90.6%、8.0 分钟。代码会恢复预演前的内部场景，只放行有把握的前几步。
- **对照** MXI SimWorld (2612.04911)
- **边界** 几何和预期接触无法保证完整动力学。真机无需干预的完成次数为 8/12 对 5/12。
- **证据位置** §§3.2–3.5, 4.2–4.3, Tables 2–3, Apps C, E–F. Runtime program.py 27–83
- **下一步** 比较补看前后误放行和不必要停顿的次数。

### [LitchiCore](https://arxiv.org/pdf/2612.40699v1#page=8) · A · L3

同一组命令下，仿真先要重现留出记录中的响应。策略在真机上会选择新动作，新增真机结果可以检验这种情况下能否完成任务。

- **原文证据** 六项冻结策略在真机上合计通过 99/120 次。三项结果与 Litchi 相同，新增采番茄 14/20、舀冰淇淋 19/20、做柠檬茶 9/20。44 项未新增求解器的任务中，20 项只复用此前的求解器，另 24 项默认不用 LitchiCore 求解器。
- **对照** Litchi (2612.38163)
- **边界** 75 项接入记录和七项计时与 Litchi 重叠。真机验证覆盖六项。公开代码后续版本有 85 个示例名，不能据此扩充实测样本。已核对求解器测试代码，未运行。
- **证据位置** §§3.2–3.5, 5–6, Table 2 p. 8, Fig. 6 p. 9, Table 3 p. 10. LitchiSim registry and numerical checks
- **下一步** 标定时留出部分速度与接触条件，逐一记录响应误差、整局结果和改求解器后出现的退化。

### [EmbodiedPerf](https://arxiv.org/html/2612.40954v1#S8.T7) · A · L3

共享 GPU 后控制响应中位数从 5.009 降至 2.791 毫秒，尾部反而变慢，落地成功次数下降。回放整条时延记录才能检查错过控制周期的后果。

- **原文证据** 单腿落地仿真施加 300 N 扰动，回放 Jetson Thor 三组时延。SONIC 单跑成功 44/50，与 OpenHLM 共享 GPU 时为 28/50，提升控制优先级并合并提交后为 47/50。控制响应 P99 依次是 6.693、21.949 和 4.371 毫秒。
- **对照** VLALagBench (2611.03103)
- **边界** 落地结果来自实测响应时延驱动的闭环仿真。另两项 PEAR 与 uni-robot-agent 计时各回放一条成功轨迹，均无法证明机器人智能体的真机成功率提高。
- **证据位置** §§3.1, 4.3, 5.6, 7 and 8.2, Tables 5, 7c and 8. Policy Backbone submission loop lines 79–116
- **下一步** 固定频率和起点，分别回放固定时延、打乱顺序的时延和原始时延，检验连续迟到的影响。

### [GroundedRUA](https://arxiv.org/html/2612.41331v1#S3.T3) · A · L3

控制器未到位时物体可能已经抬起，到位时也可能没抬起。分别记录这两类结果，才能统计无谓重试和漏检失败。

- **原文证据** 复算 BEHAVIOR-1K 公开记录，300 局完成 212 局。作者另报告，单臂控制器报告到位的 2,128 次提举中有 231 次未把物体抬高 4 厘米。报告未到位的 591 次中反有 359 次抬起。20 项配对任务上，GPT-6.2-Sol Max 只用 RGB 和状态完成 6 项，加动作保护完成 12 项，用完整接口完成 15 项。
- **对照** RUIBench (2611.31115)
- **边界** 消融从覆盖目标机制的任务中抽样，只用一个布局和种子。真机演示换用 GPT-6.3 Astra。物体真值轨迹仅供离线审计。
- **证据位置** §§2.2–2.3, 3.1–3.5, 5, Tables 1–3 and Appendix A.2 plus episode table for instances 301, 306 and 308
- **下一步** 改变抬升高度与保持时间要求。检查纠正一只手时，另一只手已完成的子目标会不会失效。

### [AirDive](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37) · A · L3

从同一抓取状态继续执行，能区分保护已有成功和救回失败。人工注入的故障和自然告警支持不同处置。

- **原文证据** 复算 LIBERO-PRO 两种夹爪告警不一致的 40 次抬升。继续执行与视觉复核均通过 29 次，立即重试与等时等待后重试均通过 9 次。重试损失 20 次成功，未救回失败。29 次成功中只有 24 次在撤手全程持续满足条件。
- **对照** Smoke Before Fire (2612.24820)
- **边界** 751 个起点中 735 次进入抬升，筛出 40 个分歧案例，实际重试 29 次。另行强制制造的三次漏抓中，允许重试在 220 步内救回一例，在 300 步内救回两例。
- **证据位置** Technical report pp. 31, 37–38, main paper Fig. 4, report archive replay/layouts.csv, replay/trials.csv and retry/trials.csv
- **下一步** 冻结告警规则，在新布局比较继续执行、复核与重试，检查撤手期间放置状态是否持续成立。

### [Demo2Sim2Target](https://github.com/Wen-HanHsieh/agentic-real2sim2real-dex/blob/583237a6471b98412c5b2b6efff130737e4e2c70/data/site_data.json) · A · L3

按交付包对齐两个仿真器，发现换本地初态重测仍暴露不了的失败。

- **原文证据** 插头任务第 22 轮，同一 PPO 策略包在本地通过 31/32，最终本地复测 63/64，提交到目标仿真器两次分别通过 4/8、1/8。
- **对照** RLE-Bench (2609.34210)
- **边界** 研发过程中可收到目标端反馈。两边的考题和初态没有配对，目标端样本少，全是仿真。
- **证据位置** d2s_target.tasks.plug.runs.22, s15–16 · run-22.json r1232, r1239, r1303
- **下一步** 固定两端验收器，独立开发多轮，再用未见的目标端布局验收。

### [DeployBench (Factory)](https://robotdeploybench.org/protocol.html#scoring) · A · L3

把整单、最终合格件数和单位时间产出分开。原评分器实测，丢掉再拿回同一分数不会延长进度窗口。适合作为工单评测设计参考。

- **原文证据** 按官网 165 条结果复算，11 个系统各测五项三种子。没有完整工单，9 次保留部分成品，142 次因没有新进度结束。最高平均完成度 9.26%，作者另报相对专家生产率 0.914%。
- **对照** RUABench (2612.25287)
- **边界** 推理时暂停物理，失败按整个时限计费。公开种子参与过开发，接口不同。逐回合表不含完整专家记录，无法独立确认生产率分母。
- **证据位置** YAM-5 /9 · Setup, Time limits, Scoring, Scope · 165 replay rows · protocol.py 21–124 · audit/deploybench-results.txt
- **下一步** 冻结规则与接口，在留出来料上对照两种时钟，逐件记录完成、撤销、恢复和人工介入。

### [DexTutor](https://github.com/dextutor/dextutor.github.io/blob/6a46e6e90994a35e71c45d47964b529c8b150a2f/index.html) · A · L3

分别验收判据是否可信、教师是否稳健，以及学生从示范中能学到多少。

- **原文证据** 智能体解出 66 项中的 58 项，仅 27 份程序在十个新布局至少通过九个。四项试验每种来源各用 50 条示范，智能体示范使首次测得九成成功所需的强化学习步数平均减少 44.44%。
- **对照** Agentic Data Curation (2612.06252)
- **边界** 每条曲线只跑一次。另在 29 项任务各用五条示范时，学生差异未达显著。真机展示缺少全部试验分母。
- **证据位置** Method and Findings 1–4 · index.html lines 300–429 · rl_curves.json
- **下一步** 独立冻结测试裁判，多次训练，统计有多少任务程序能教出稳健的学生。

### [DRUA](https://github.com/SMU-DIGA/drua/blob/ffdc0ee4b172de23328ac4b158a2c097a1f83b56/index.html#L171-L179) · A · L3

第一轮 RoboCasa 的五次更新都通过了练习集验收，但在原来每项五个场景的测试中，第三代未见单步任务成功率仍从 19% 跌至 16%。冻结每一版才能查出开发时漏掉的退化。

- **原文证据** 五轮修改后，作者用 RoboCasa 每项任务 20 个新场景重测冻结程序。20 项未见单步任务的成功率从 12.0% 升至 26.3%，16 项多步任务从 0.6% 升至 3.1%。
- **对照** X-Harness (2611.34778)
- **边界** 每轮开发只跑一次，控制程序和练习方法一起变化，缺少固定练习方法的对照。RoboDojo 和 RUABench 使用计算时暂停的 Isaac Sim 6.1 移植版，按部分完成计分。
- **证据位置** Release ffdc0ee4, 28 December 07:43 UTC. Method lines 171–179, limits 190–196. data.json, benchmarks[0].gens and retest, first round.
- **下一步** 给两组相同练习预算，均可修改机器人程序，只允许一组改练习工具。逐代在相同留出任务和起点上重测。

### [Robot Success Audit](https://github.com/oniani1/robot-success-audit/blob/8ea4998a70c662ad84290b3831125e6153621c85/basketball/paired-test/learning/README.md) · A · L3

配对训练结果显示，累计回报和末步得分都可能偏向没有完成物理事件的策略。

- **原文证据** Meta-World 篮球 v3 每组拟合五次，复用 100 个未见布局。原示范与改写示范各测 500 次，曾获分 475 比 476，末步获分 357 比 0，无接触穿筐 0 比 344。双方都获分的 469 对中，原版 500 步累计回报全部更高。
- **对照** RSIJudge (2611.08318)
- **边界** 首次获分后居中松手，改写了 81.5% 的训练动作。宽松标准下改写组穿筐 475 次，部分与篮圈重叠。累计回报测到了通常终止时点之后。
- **证据位置** Paired learning study, lines 5–29. evaluation.csv by source, fit, layout, success, end, through, clean and total
- **下一步** 筛选示范前分别记录首次获分、松手、无接触穿筐和末态。

### [Embodied Bench MuJoCo](https://github.com/SII-ZhangYiFei/embodied-bench-mujoco/blob/41966b6c623aa53077974a3365ea6abdc2757f97/docs/physics/scale/all.md) · A · L3

配对结果说明仿真改动可能使任务得分下降，同时让更多成功轨迹通过接触检查。

- **原文证据** π₀ 和 π₀.₅ 各测 610 项任务、每项 50 个起点。每组 61,000 次尝试，换仿真设置后任务成功由 28,007 降至 27,479，同时满足穿透不超过 5 毫米、刚体对合力不超过 500 牛的成功由 13,251 升至 24,981。
- **对照** LIBERO-Industry (2610.16782)
- **边界** 相同编号可能对应不同物体姿态。初态检查、控制、接近速度和接触响应同时改变。阈值仅作仿真诊断。122,000 次尝试中，121,016 次实际执行策略。
- **证据位置** all.md lines 5–7 and 32–63, all.jsonl episodes fields 0–6, vision.md lines 52–56 and scale_results.py lines 92–135
- **下一步** 在相同物理起点交叉测试重置与控制改动，再用硬件实测校准接触诊断。

### [EmbodiInfer · Kernel tuning](https://github.com/BUAA-CI-LAB/EmbodiInfer/blob/3de90b810a0c1ae1b84ea9e8d3a726f8073c490f/docs/proposals/0008-kernel-tuning.md) · A · L3

八项可追溯的内核改动连接了智能体提案和整模型实测，揭示逐算子收益相加为何会高估提速。

- **原文证据** Jetson AGX Orin 上，Claude Code 和 Codex 使用同一 DeepSeek-V4.1-Flash，产出八个获采纳的内核，涉及六类算子。每组跑两轮，每轮将 200 条 LIBERO-10 观测回放三遍。π₀.₅ 平均推理时间从已有 Triton 的 610.8 降至 515.0 毫秒，实省 95.8 毫秒，单算子累加预估约省 300 毫秒。
- **对照** Anydev-Auto (2612.10445)
- **边界** 开发者选择算子。设备未锁频，数值对照使用相同混合精度。另测 GR00T，批量八时 GPU 片段从 44.5 降至 23.5 毫秒，四张 H200 上 PPO 每轮中位数却是 14.7 比 14.5 秒。
- **证据位置** Proposal 0008 §§4.4, 6, 9.1–9.3, lines 561–804. orin_pi05_r2/profile.json ops, evidence.run_id and decision.rounds. Benchmark index lines 217–232
- **下一步** 将候选与部署中的内核及完整策略分别对照，再在同等仿真负载下检查训练耗时与闭环回归。

### [Epoch AI · RoboDojo audit](https://epoch.ai/benchmarks/robodojo-sim/review#scoring-errors) · A · L3

逐任务反例与排名反转共同揭示了评测协议变化对智能体比较的影响。

- **原文证据** Epoch 在 12 月 2 日版的 42 项任务中找到 11 项评分反例。另核对 Astra 每项每种设置各 50 次记录，重测使排序从 0 升至 58.9 分，按键从 2 升至 70 分。换回原成绩，五类等权总分从 28.97 降至 24.74，低于 DM0.5 的 24.90。
- **对照** Astra trials (2609.24170)
- **边界** 构造反例能证明判据有遗漏，无法估计实际误判率。排序重测同时改了等待方式、提示词和调用上限。后续三项任务新增视频检查，历史记录未自动重评。
- **证据位置** Scoring errors, Bias in Evaluation Setup, 17 December response under Reruns, RoboProbe task attempts by layout
- **下一步** 固定指令、执行框架、预算与评分版本。在规则边界两侧配对测试合规和违规动作，再用新旧评分器重评同一批轨迹。

### [FlowRUA](https://github.com/ZihengXu-Xukespear/FlowRUA/blob/e86d6774b166065e93fde8f5a7570d67bf7e4c21/README.md#L137-L152) · A · L3

保持驱动目标时物理仍在推进，因此可以测出新指令到来前物体走了多远。控制器允许改令的截止时刻足以决定这组测试的结果。

- **原文证据** 复算 PiPER 仿真中 45 个相同打断点。刚检测到说话就保持执行器目标，45 次都完成改令后的任务。等完整转写或等规划器回复，两组均为零。到回复时，物块累计移动距离中位数依次为 9.3、358.5 和 366.8 毫米。
- **对照** StreamRUA (2612.26902)
- **边界** 两组延迟请求共 90 次，控制器全部拒收。回放固定了决策和延迟。真机预览中的旁白为后期添加。
- **证据位置** README lines 35, 64, 99–102 and 137–152. Interruption sweep lines 14–50, outcome sweep lines 104–146, controller lines 79–115 and two 135-row CSV files
- **下一步** 改变识别延迟，允许释放物体后再恢复，加入无关讲话。分别统计改令获准、误停和整局成功。

### [Goal4Manip](https://github.com/yaoxinglin6/Goal4Manip/blob/e2438c1f121ccac4de1d6a6b842dd13ebe766321/results/r2_5ep/README.md#L3-L22) · A · L3

同时给两张目标图时，两种策略的平滑动作损失最低，却分别只成功 18 和 16 次。目标帧时刻会改变策略学到的行为和收益集中的任务。

- **原文证据** 第五轮训练后，把整局末帧目标换成当前子任务末帧，π₀.₅ 成功数从 29/200 升至 36/200，但至少成功一次的任务从六项降至三项。OpenWAM 从 31/200 升至 37/200，覆盖任务从五项降至四项。
- **对照** Planner context (2612.23105)
- **边界** 每个条件只训练一次，目标图来自留出示范。井字棋整局末帧可能暴露对手后续落子。导出时，匹配的无目标对照还没完成。
- **证据位置** R2 result snapshot at 05:14 UTC, lines 3–22 and 47–61. Goal selection lines 177–238. Epoch-five episode and checkpoint tables.
- **下一步** 补齐无目标对照，留出任务类别并更换种子重复训练，按布局列出收益与退化。

### [mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76) · A · L3

更换框架的收益随模型而异。逐起点配对才能看到原本成功的任务丢了多少。

- **原文证据** 在设计执行框架时留出的 1,600 个 LIBERO 起点上，GPT-6 Astra 用 mini-RUA 完成 1,153 局，用 Codex 完成 1,013 局。换框架后新增成功 287 局，也损失 147 局。Opus 5.6 对比 Claude Code 则新增 60 局、损失 52 局。
- **对照** Anatomy of Embodied Agent Harnesses (2612.33998)
- **边界** 一对试验共用接口和起点，智能体须自行宣布完成。正式对比仅 GPT-6 Astra 额外复核结束判断。任务本身已见，每侧每个起点只计一局，无法排除采样波动。
- **证据位置** Release comparison lines 8–76, 16,000 LIBERO episode rows, earlier finish-check comparisons rows 2–8
- **下一步** 固定时间预算，在结果变化的起点多换几组采样种子，单独开关结束复核。

### [OmniDive · Streaming](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement) · A · L3

同频率的两种流式执行产生悬殊结果。另一组留出实验显示，响应更快也可能没有改善恢复能力。

- **原文证据** 同为 19.6 Hz、八步去噪，按已过仿真步数选取 Cosmos 3-Nano 的动作，LIBERO-10 成功从 15/50 提至 49/50。扰动后的快速替换在开发任务上为 38/80 对 27/80，在留出任务上为 22/80 对 23/80。
- **对照** VLALagBench (2611.03103)
- **边界** 阻塞组暂停物理并使用 30 步去噪，在 9.2 Hz 下通过 50/50。三步替换还把已承诺执行的动作缩短至两步。核对了代码和作者表格，未重跑策略。
- **证据位置** System 1, LIBERO-10 control table and held-out validation, BENCHMARKS.md §3, streamed_eval.py lines 420–457 and 575–639
- **下一步** 交叉测试替换去噪步数和必须执行的动作长度。给实际执行的命令打时间戳，并在留出的扰动任务上测恢复。

### [OpenETA-RL](https://github.com/OpenMOSS/OpenETA-RL/blob/647b6a352e55d4738d49c648504e3c6b23d4b5e5/README.md#L67-L94) · A · L3

同一世界起点反复采样和换起点测试回答不同问题。这次强化学习发布有独立的训练目标、评测协议和结果。

- **原文证据** 项目报告强化学习后在 RoboTwin 的 50 项任务上整体为 66.0%，其中 17 项留出任务 67.1%，33 项训练任务 65.5%。公开 Full-Bench 清单每项五个种子，OOD-72 则每项重复同一个种子八次。
- **对照** ETA0 (2612.40976)
- **边界** 清单每项只分配一个执行框架，单靠这两份清单不能还原五个框架在相同起点的配对比较。核查了调度和判分代码，未复现报告分数。
- **证据位置** README lines 67–94, 176–195 and 220–234, control_v1_plan.py 250–289 and the two evaluation rosters
- **下一步** 每个起点都跑所有框架，固定提示和判据可见性，同时报告首次尝试与仅有效回合的成功率。

### [PyRUA-Coder · RoboLab-120](https://huggingface.co/datasets/DAGroup-PKU/PyRUA-Coder-1.0-robolab-eval-results/blob/0e54af6c012e5d2db3cb5ae47030576b659269c4/results.jsonl) · A · L3

进度可能在成功条件成立前达到上限。评测需要同时保留进度、成功标志和停止原因。

- **原文证据** 核对 1,200 局，成功 771 局，平均进度 0.770。57 局进度满分却未成功，包含取电钻的全部十局。该子任务给夹爪接触计分，整局还要求电钻同时离开桌面达到规定高度。
- **对照** OpenRobotHarness · RoboLab (openrobotharness-robolab120)
- **边界** 每项任务固定场景，换十个采样种子。十份电钻状态记录确认末帧满分，其他任务判据各异。未据此认定判分错误，也未重新裁定物理动作。
- **证据位置** 1,200 rows, ten PickDrillTask state records, task lines 17–40, conditions 216–257, submission rules 64–69
- **下一步** 在同一仿真步对照接触与离桌高度，分开改变初态和采样种子。

### [Qwen4 timing study](https://github.com/siddhartha-yz/RUA-research/blob/e089a95f044e28a613e9a4193092d6667098e3ec/results/qwen4-rolling/tempo/grace.md) · A · L3

相同决定搭配两种送达时间，可区分超时和决策错误。延长时限后优势几乎消失。

- **原文证据** 保留 Qwen4 普通解码的决定，只换成加速版的送达时间。132 对中，12 秒内放稳由 92 增至 118，延长到 20 秒后为 121 和 122。另一组试验中，提前动作和等待分别误举 35/192 和 10/192。
- **对照** AsyncRUA (2612.35234)
- **边界** 换时刻是事后按 50 毫秒步长做的仿真回放。144 例中仅 132 例双方都发出决定，额外八秒只续跑超时轨迹。实时组逐次重新推理。
- **证据位置** grace.md paired timing swap and 20-second extension, brief-times.gz plain.identical and plain.exchange, grace.gz, contest_final.md first two rows
- **下一步** 预先规定多个截止时间，同时报告实时与回放的配对结果、误举和持续放稳。

### [Rehearse-4B](https://huggingface.co/datasets/zcheng256/Rehearse-4B-Data/blob/487dafd74032baa849eced35c4a51f57eb723c2d/README.md#L232-L248) · A · L3

配对记录揭示追加训练后原有成功与新增成功如何互换。净收益远小于成败翻转的总量。

- **原文证据** 固定最后的监督训练预算，额外加入 64 步视觉训练后，2,000 个配对起点的 LIBERO 成功数从 1,708 变成 1,743。复算得到救回 164 局、损失 129 局，其中长任务救回 79 局、损失 57 局。
- **对照** RUA Leaderboard · LIBERO (rua-leaderboard-libero)
- **边界** 每组只测一个模型版本，视觉组总训练量更多。400 个开发起点与完整测试集重叠，存档状态来自动作回放。
- **证据位置** Training data card 154–174 and 232–248, model card 40–65, two 2,000-start tables and evaluation rows
- **下一步** 固定总更新次数，更换训练种子，另测开发面板之外的起点。

### [RoboDeploy-0](https://www.midcentury.xyz/blog/robodeploy-0#comparing-llm-agents-across-environments) · A · L3

配对真机、暂停和连续仿真，能同时检查组均值、任务误差与选型排名。

- **原文证据** 按八个 LLM Agent 各五个任务重算。异步仿真与真机的均值差从 +7.00 降到 +3.25 个百分点，逐格平均绝对误差从 22.50 降到 20.25。仅 4 格变好，34 格不变，2 格变差。
- **对照** Demo2Eval (2612.33436)
- **边界** 20 个系统计划 3,000 次，未公布每格实际分母，未评分真机结果按零计。总榜更接近不能保证每个工位更准。
- **证据位置** How we tested · Results · Comparing LLM Agents across environments · Comparing the two simulation clocks · audit/robodeploy-results.txt
- **下一步** 补齐逐次数据和缺测原因，按目标工位检验选出的系统在真机上表现如何。

### [RUA-Arena](https://arxiv.org/html/2612.37516v2#A4.T1) · A · L3

练习预算在单双臂上效果分化，消融只覆盖单个模型和六类任务。

- **原文证据** 作者另做 546 次消融评测。GPT-6.3 Astra 六个任务族共 36 个留出条件，无状态基线 4 次成功。练习预算从 0 到每族最多 6 次，EmbodiedEvo 从 16 升至 22，RPent 从 14 升至 23。复算 EmbodiedEvo 单臂 13/18 降至 11/18，双臂 3/18 升至 11/18。
- **对照** RoboRSIBench (2612.25122)
- **边界** 标准考试每回合上限 35 个末端指令、720 秒，练习可提前结束。消融仅覆盖一个模型和 6/30 个任务族，每条件一个布局。开发算力未配平，不能断言练习总会改善迁移或证明递归自改进。
- **证据位置** §§3–5, Table D.1 and paired practice exports
- **下一步** 在预留的 278 个实例上重复独立的练习和冻结，分别报告单臂与双臂得失、训练成本和验收时的写入或重试权限。

### [RUA-FactoryBench](https://github.com/terrense/aubo-rua-mujoco-bench/blob/fb62884ec3b365946e3bff3488eea254a16d69b0/docs/recovery.md#L9-L38) · A · L3

仿真已找到有效动作，但记忆规则要求主回合也执行成功才收录。模型不采纳，经验就无法积累。提议、验证、采纳和交付需要分别记分。

- **原文证据** 12 次启动键按空后，DeepSeek Flash 有 8 次提出再按一次。从相同状态出发，相比等时等待，8 次重试都能带料前进。模型最后却一律选择等待，12 次均未交付。
- **对照** RUABench (2612.25287)
- **边界** 只有一个起点，每种条件只跑一次。严格记忆库始终为空。另做同帧对照时，同时给出历史分支经验和当前预测有 2/10 次启动成功，没追踪到交付。
- **证据位置** MuJoCo 3.3.7, D01 layout 0 seed 1000. Paired recovery lines 9–38, one-step tests 40–53, audit 64–65. Memory admission lines 60–81.
- **下一步** 换布局复测，固定动作提交时刻，跟踪重试能否完成交付，按实际按停设备的控制方归功。

### [RUA Leaderboard · RoboDojo](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/data/robodojo/agents.json) · A · L3

同样的试验次数可能对应不同布局。先对齐起点，再判断哪些起点对两边都是未见的。

- **原文证据** 两份提交各 2,100 局，只有 2,073 个布局编号相同。其中 PyRUA-Coder 成功 682 次，SPAR 成功 288 次。两者都成功 215 次，仅前者成功 467 次，仅后者成功 73 次。
- **对照** PyRUA-Coder 1.0 (2612.17172)
- **边界** PyRUA 提交方报告监督训练见过的起点为 554/920，留出起点为 146/1,180。逐局文件没有训练暴露标签。双方模型、接口、相机条件和停止规则均有差异。
- **证据位置** Both protocol notes, README 94–102, two 2,100-row CSVs, PyRUA submission and results.jsonl
- **下一步** 按样本公开训练归属和替补布局，在共同留出集上固定渲染器和停止权限重测。

### [S²Ctrl](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/README.md#L32-L61) · A · L3

另取两千个起点，加入门控后，干预率从 21.90% 降到 7.85%。挽回从 111 次降至 75 次，损失从 197 次降至 19 次。只统计挽回会选错控制器。

- **原文证据** 在 LIBERO 和 LIBERO-Pro 的一万个配对起点上，成功率从 67.71% 升至 70.31%。位置变化组提升 7.80 个百分点，换物体组下降 1.25 个百分点，发生干预的回合中挽回 19 次、损失 53 次。
- **对照** Judgment-in-the-Loop (2611.30188)
- **边界** 系统可预存目标位置或在线异步请求。记录中等待视觉语言模型的时间固定写成零。总表未逐项说明计时方式，无法从该字段判断实际阻塞时间。
- **证据位置** Paired results and ablation lines 32–61. Live option lines 135–147. Controller lines 158–173, 231–234, 352–411 and 524–545. Paired counting lines 30–55.
- **下一步** 公开逐起点结果、画面采集时间、预测到达时间与实际干预事件。在同一批起点复测预存和实时两种模式。

### [SolveSim2Real](https://github.com/Ido-Zuk-Git/solvesim2real/blob/7f4e4b279769fe1434a96dd55038cf4131c7bffa/contributions/robocasa/open-drawer/2026-12-26-nevobiton8-r1/cases/open_drawer-R01/ruling.md#L36-L60) · A · L3

物理模型缺项和评测结果改变需要分别举证。夹爪建模和单指抓取的比例都会影响哪些试验能暴露问题。

- **原文证据** 抽屉打开前 36 毫米内增加 14.6 牛顿的闭合力，预定测试有 2/24 次结果翻转。加入探索阶段的种子后为 11/48。另一名评审智能体在留出的 24 对试验中报告零翻转。
- **对照** SimuGuard (2610.41857)
- **边界** 力值和行程来自不同资料。换成更强、两指联动的夹爪后，14 号种子加闭合力仍可拉开抽屉。项目记录了建模缺陷，尚无人工作出裁决，也没有验收通过的修复。
- **证据位置** OpenDrawer R01 ruling lines 3–16 and 36–60, demo.diff lines 26–38, flips and replay tables, registry
- **下一步** 预先按抓取方式分组，实测抽屉拉力随行程的曲线，再在留出起点上独立切换夹爪和抽屉模型。

### [TensorOrbit](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-follow-the-learning-process) · A · L3

学习式仿真支持程序开发，实机结果值得跟进，预算和完整修改历史尚未公开。

- **原文证据** 一次试验中程序按预测画面继续行动。试验结束后，Astra 根据记录改程序。10 项任务各 10 个布局，作者报告的真机成功率分别为学习式仿真开发 85%、重建仿真开发 47%、真机开发 88%、在线决策 97%。
- **对照** ACE-CaP-0 (2611.16872)
- **边界** 已核查精选回放与动作文件。完整修改历史、各组试验预算和逐例真机结果没有公开。一次成功回放中桶沿仍有形变异常。
- **证据位置** §§2.1–3.4, 4.2, 5.1 · zipper and tissue replay records · four learning conditions
- **下一步** 新旧程序在相同留出初态上分别跑仿真和真机，分别统计修复和退步。

### [VersalScope](https://github.com/LatentVerseTech/VersalScope/blob/3e8ffcc278303b252aceadc5029bf10d943aca79/README.md#L30-L54) · A · L3

动作过程是否遵从指令和物理任务是否完成仍应分开统计。公开实现修复了前者的单位错误，1,800 项评测清单未变。

- **原文证据** 新版公布的 Versal 在 ARX 上的成功率从 16.1% 变为 19.0%。熟悉指令从 23.0% 变为 28.7%，新指令仍为 9.3%。修复后的公开汇总器把 0 和 100 两个模拟指令分数正确平均成 50。
- **对照** IFRoboEval (2612.38776)
- **边界** 同一次提交还改了逆运动学数值精度。缺少两版逐回合记录，无法把成功率变化单独归给计分修复或精度变化。
- **证据位置** 27 December README lines 30–54, metrics.py 167–185, curobo_planner.py 766–777 and the same selection.json
- **下一步** 先用同一批轨迹复算两版得分，再固定策略权重和初态，单独替换运动规划器。

## 本轮增量

新增和修订按节点计数。资料关联到主工作后只占一个阅读名额。

### 论文 · 18

- 新增 · A · L3 · [mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76)
- 新增 · B · L3 · [Native-RUA · LIBERO splits](https://github.com/Littleor/RUA-Leaderboards/blob/5cce9f3166d46007e86b2b380c34ada27a8a3d51/data/libero/agents.json#L160-L272)
- 新增 · A · L3 · [RUA-FactoryBench](https://github.com/terrense/aubo-rua-mujoco-bench/blob/fb62884ec3b365946e3bff3488eea254a16d69b0/docs/recovery.md#L9-L38)
- 新增 · A · L3 · [S²Ctrl](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/README.md#L32-L61)
- 新增 · B · L3 · [SGR-WAM](https://github.com/AlanLiangC/SGR-WAM/blob/33152c58ebe381a123873f190c5ab420802d0e2e/docs/results.md#L69-L88)
- 新增 · A · L3 · [DRUA](https://github.com/SMU-DIGA/drua/blob/ffdc0ee4b172de23328ac4b158a2c097a1f83b56/index.html#L171-L179)
- 新增 · B · L3 · [Franka RSI v7.2](https://github.com/rocos-sia/code-policy/blob/1f6563d1863fab3ea534a67c1d6a5b4bd5c13d97/docs/RSI_V7_2_REPORT.md#L47-L71)
- 新增 · A · L2 · [DM1-Flash](https://raw.githubusercontent.com/dexmal/opendm/68804d3efef1b905d115448aad725c11e43d6dd4/docs/paper/DM1-Flash-Towards-Dexterous-Intelligence.pdf#page=16)
- 新增 · B · L3 · [Telos](https://github.com/RezusDarsus/Telos/blob/edef57c116e12383d95abe20c9a43c17fe8ea75f/results/matched-training/REPORT.md#L3-L19)
- 新增 · B · L3 · [robocoder](https://github.com/jdoseph/robocoder/blob/bf34d873710789b7d140b7527abbe60ce3b8538e/README.md#L58-L67)
- 新增 · B · L3 · [Chamber](https://github.com/tsinghua-fib-lab/chamber/blob/bd09d29ce740fedce018b80076ef706b426e251f/reports/live_model_eval.md#L39-L54)
- 新增 · A · L2 · [WorldComposer](https://arxiv.org/abs/2604.15805v2)
- 新增 · B · L3 · [LabReplica](https://github.com/ScienceOL/LabReplica/blob/76139cf976b5bc3108055dab52e70ae3abdc6d3d/README.md#L34-L51)
- 新增 · B · L3 · [Real2Sim Benchmark v1](https://github.com/WGeorgezzzz/real2sim-benchmark/blob/6f851d78503581745d99e327ef26bde5cdfd6375/results/run_20261228_v1_summary.json#L1-L108)
- 新增 · B · L3 · [Chem6 both20](https://github.com/LiweiCheng1203/real2sim_eval/blob/63c275d80fd54ad32f7889e8563bfc1a1b42e1ed/ade/README.md#L49-L68)
- 新增 · A · L3 · [SolveSim2Real](https://github.com/Ido-Zuk-Git/solvesim2real/blob/7f4e4b279769fe1434a96dd55038cf4131c7bffa/contributions/robocasa/open-drawer/2026-12-26-nevobiton8-r1/cases/open_drawer-R01/ruling.md#L36-L60)
- 新增 · B · L3 · [RoboSimStudio](https://arxiv.org/abs/2610.18835v2)
- 修订 · B · L3 · [OraSim](https://github.com/yunbeiz/OraSim/blob/025add4400ecd62e43cdffa57d729c11cbff2846/benchmarks/robotwin/README.md#L7-L61)

### 其他资料 · 3

- 新增 · 关联至 Native-RUA · [Native-RUA · LIBERO rollouts](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-libero-eval-results/blob/4ed5001bbb59404ec51ec8ff6cdd121a32b9437e/results.jsonl)
- 修订 · 关联至 PRIORA · [PRIORA · RoboColiseum II](https://github.com/EchO-NN/PRIORA/blob/cdb7b16cfbfa9fdfb2e6ed2418e9eff828197569/README.md#L26-L45)
- 修订 · 关联至 Fast-RUA · [RUA-Scope · RoboDojo](https://huggingface.co/datasets/EricsXt/RUA-Scope-RoboDojo/blob/3efd0b38f94981c2741a9b19d2c35bc7a7204788/README.md#cli-v24-evaluation)
