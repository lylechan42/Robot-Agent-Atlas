# Robot Agent Atlas · 阅读清单 · 2026-12-31

[研究简报](../updates/README.md) · [判断记录](decisions.tsv) · [阅读规则](../AGENTS.md)

共 1063 篇论文及报告，302 项关联资料，0 篇论文尚无分级记录。

S 19 · A 61 · B 819 · C 164

本轮 37 条增量中，0 条待判断或复核，其中论文 0 篇。

精选按研究问题比较。B、C 级仍可在全库搜索。


## 关联复评

评级变化 1 篇，复评维持 98 篇，待处理 0 项。

- **Hidden Solver Dependencies · Withdrawn** · A → C · 作者因评测实验缺陷撤回论文。原数值只作历史记录，移出 A，调为 C。 从 A 降至 C。作者因评测实验缺陷撤回该文，旧数字停止作为证据。保留历史版本。物理干预的独立对照先读 SimuGuard，后者没有复现逆解实验。 (2026-12-31 · 触发项 2612.32182 @shortlist · [30 December 2026 withdrawal notice, Comments and Submission history. Version 1 retained only for provenance.](https://arxiv.org/abs/2612.32182v2))
- **Soft-body Real2Sim-Eval** · B → B · 软体回放关注逐例误判。补充评测次数没有改变时间对照。 (2026-12-31 · 触发项 2612.33436 · [§§III–IV, Tables I and VIII, Appendix B.2](https://arxiv.org/html/2511.04665v2#S4.T1))
- **PhysCodeBench** · B → B · PhysCodeBench 对照跨引擎专家断言，有独立原文可查。旧对照论文已撤回，不用其成功率支持判断。 (2026-12-31 · 触发项 2612.32182 · [§§4–5, 6.1–2, 6.5, Tables 1, 4, App. B.3–4, Table 10, App. F](https://arxiv.org/html/2604.23580v2#Pt0.A2.SS4))
- **ENPIRE** · B → B · ENPIRE 先人工校准复位和判分，再扩大真机并行规模。COHERE 由智能体执行复位，再测试冻结库能传递哪些能力。 (2026-12-31 · 触发项 2612.27471 · [§§2.1–2.2, 3.1–3.3, 4, Fig. 7](https://arxiv.org/html/2606.19980v2#S3.SS1.SSS0.Px1.p1.1))
- **ASPIRE** · S → S · ASPIRE 的冻结后新任务协议保留 S。COHERE 的 12/50 是本工作站条件下的对照，不能替代原实验。 (2026-12-31 · 触发项 2612.27471 @shortlist · [§§2.2–2.4, 3.5, 5, Tables 8–9](https://arxiv.org/html/2607.00272v2#A3.T8))
- **GaP** · B → B · GaP 在全新实例上验证修改。SCTC 改变输入或动力学后限制能修改的程序模块。 (2026-12-31 · 触发项 2612.40577 · [§§4.2, 5.6, Fig. 3, Table 3](https://arxiv.org/html/2607.05369v3#S5.T3.4.1.3))
- **CFNBC** · B → B · 覆盖明显漂移与覆盖隐藏阻力是两种不同的采样依据。 (2026-12-31 · 触发项 2612.32913 · [§§III–V, Tables II and IV](https://arxiv.org/html/2607.27261v1#A4.T4))
- **AGM** · B → B · AGM 先验证进度再写入。Retrieve-then-Steer 进一步检验一段通过验收的记录应保留到哪一帧。 (2026-12-31 · 触发项 2605.10094 · [§§3.3–3.4, 4.4, Table 3](https://arxiv.org/html/2608.29537v2#S4.T3))
- **R2S-Eval** · B → B · 回放验收最多重试八次，不能按独立部署次数比较。 (2026-12-31 · 触发项 2612.33436 · [§§III–IV, Tables I–IV and Algorithm 1](https://arxiv.org/html/2609.03276v1#S4.T2))
- **X2Real** · B → B · 关节驱动器标定仍需独立于同步与异步差异检验。 (2026-12-31 · 触发项 2612.33436 · [§§3.2.3, 4.1.1–4.1.2, Eqs. 12–14, Figs. 18–21](https://arxiv.org/html/2609.27449v3#S4.SS1.SSS2))
- **123 Rounds** · A → A · 123 轮实验统计长任务能否进入后续阶段。LoopRUA 追踪初筛看好却在全新布局整局失败的修改。 (2026-12-31 · 触发项 looprua-phyrc · [§§2–3, 6–7, Figs. 1, 5, Table 5](https://arxiv.org/pdf/2609.31760v1#page=18))
- **NEEDLEWORK** · B → B · 固定合成连接数和固定替换摆位解决两种预算混淆。 (2026-12-31 · 触发项 2612.36489 · [§§3.2–3.4, 4.1–4.6, Figs. 4, 7, 12, App. A.2](https://arxiv.org/html/2610.02339v2#S4.F12))
- **Video2World** · A → A · Video2World 双向交换动作和场景，保留 A。ActMirror 展示挑选几何与路径的正例，前者另有交叉失败率。 (2026-12-31 · 触发项 2612.48047 · [§§3.3, 10.1, Tables A13, A15, §13](https://arxiv.org/html/2610.04432v3#S10.T15.4.3))
- **USDCraft** · B → B · 固定网格的美术处理对照不涉及异步运行。 (2026-12-31 · 触发项 2612.33436 · [§§3–4, Table 4 and App. E](https://arxiv.org/html/2610.11322v1#S4.T4))
- **RoboRSI** · A → A · RoboRSI 仍有 600 对起点的组合技能证据，队伍总数更正与它无关。 (2026-12-31 · 触发项 looprua-phyrc · [§4.5 Fig. 10 and Tables 1, 5. episode_gate.py lines 116–181](https://arxiv.org/html/2610.12424v1#S4.SS5.SSS3.p2.1))
- **BT-Agent** · B → B · BT-Agent 用文字筛选候选。LARGE-TRE 用状态机评分选出计划，回训生成器。 (2026-12-31 · 触发项 2612.45266 · [§3.2, §5.3, Fig. 4](https://arxiv.org/html/2610.13862v1#S5.SS3.SSS1.p2.1))
- **YUBI-Real2Sim** · A → A · YUBI 检验仿真能否选出真机优胜者，保留 A。TOWER 切换评测域时也换了训练数据和检查点。 (2026-12-31 · 触发项 2612.47800 · [§§III–V, Tables I–II, Fig. 4. Public FR3 Flat release configuration and documented scope.](https://arxiv.org/html/2610.17521v2#S5.T2))
- **HexaShell v4** · B → B · 作者列表修订不改变中断并重观测与更换模型的区别。 (2026-12-31 · 触发项 2612.26417 · [§3, §4.8, Tables 6–8](https://arxiv.org/html/2610.23479v4#S4.SS8.p5.1))
- **DiscoDemo** · A → A · 保留 A。多样性目标有等量真机对照，换阻力仍是小样本补充。 (2026-12-31 · 触发项 2612.32913 · [§§3.2–3.4, 4.1–4.5, App. F.1 Tables 7–8](https://arxiv.org/html/2610.32093v1#A6.T7))
- **SimuGuard** · S → S · SimuGuard 用物理干预和无异常回放作对照，保留 S。其证据独立于已撤回的逆解实验。 (2026-12-31 · 触发项 2612.32182 @shortlist · [v2 §§3.2–3.6, 4.2–4.6, Tables 5, 11, 15, 24–25, 35. narrow_episodes.csv body@1.0, narrow.csv rows 14 and 91, narrow_replay.py lines 151–255](https://arxiv.org/html/2610.41857v2#S4.SS3))
- **Genie Sim Benchmark** · B → B · 跨本体标定前后对照不受 YAM 的次数说明影响。 (2026-12-31 · 触发项 2612.33436 · [§§II-C–E, IV-B, Tables B1–B2, D3 and D9, Fig. 7](https://arxiv.org/html/2611.15020v1#A2.p2.1))
- **SimAudit** · A → A · SimAudit 用同次执行检查判据。RoboMurphy 更换障碍，另查修复场景和判据后哪些成功消失。 (2026-12-31 · 触发项 2612.47970 · [§§1, 3.2–3.3, 4.2–4.4, Tables 1–2, Apps. C–E](https://arxiv.org/html/2611.25179v1#S4.T2))
- **Judgment-in-the-Loop** · A → A · Judgment-in-the-Loop 固定路由比较再训练数据。Reflex-RUA 固定慢模型，逐项移除执行组件。 (2026-12-31 · 触发项 2612.47935 · [§§3.4–3.6, 4.1, 4.4, Table 6](https://arxiv.org/html/2611.30188v2#S4.SS4.SSS0.Px1.p1.1))
- **RoboClock** · A → A · RoboClock 检验物理目标的时限。ThinkTime-Bench 固定脚本执行器，改变推理耗时，比较决策方式。 RoboClock 按任务截止时间评测，保留 A。Rocade 补充了延迟随负载变化的测量。 (2026-12-31 · 触发项 2612.47940 2612.48092 · [§§3.1, 4.1–4.3, 5–7, Tables 5, 9, Figs. 3, 5](https://arxiv.org/html/2611.32233v1#S5.T5))
- **PyRUA-Dex** · A → A · 探索后去掉组件的消融不依赖 PhyRC 参赛队数。 (2026-12-31 · 触发项 looprua-phyrc · [Table 2, §§3.3, 4.1, 4.3 and 5, Tables 4–5, Appendix A](https://arxiv.org/html/2611.33144v2#S4.T2))
- **X-Harness** · S → S · 保留 S。大规模接口组合评测仍有别于五项留出任务的修订。 (2026-12-31 · 触发项 2612.25717 · [§3.2, §5.3, Fig. 8](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1))
- **TwinScaler** · A → A · TwinScaler 有真机策略消融，保留 A。ActMirror 补充场景与运动分开复用的证据。 (2026-12-31 · 触发项 2612.48047 · [§§3.2–3.4, 4.2–4.4, Tables 3–4, Figs. 5–6. Project page lines 50–54 marks code and dataset as forthcoming.](https://arxiv.org/html/2611.41005v1#S4.T4))
- **Harness²** · A → A · Harness² 逐段替换技能检验交接。AgenDexGrasp 更换手和机械臂，并分开报告适配试验。 (2026-12-31 · 触发项 2612.37328 · [§§3.3–3.4, p.9 Table 4](https://arxiv.org/pdf/2611.41846v2#page=9))
- **RoboSimReady** · S → S · RoboSimReady 对受损资产核查验收器，保留 S。AVeG 在场景层补上门、通路和接近区域检查。 Contrapt 给出机器和结果，判定器未做独立故障敏感性验证。保留 RoboSimReady 的 S。 (2026-12-31 · 触发项 2612.48312 contrapt · [§§3.1–3.3, 4.2–4.3, 6.1, 7, Fig. 5 · b435282 / workcell.py](https://arxiv.org/html/2612.00957v1#S6.SS1.p3.1))
- **Fast-RUA** · B → B · 保留 Fast-RUA 的同框架硬件基座对照。SPARTA 报告五项真机任务但不含这种消融。 原 Fast-RUA 含真机任务。配对复查限定在一套仿真协议中。 (2026-12-31 · 触发项 fast-rua-27b-pairs sparta-magenta · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **Agentic Data Curation** · S → S · 保留 S。数据筛选工作控制生产策略，Second Nature 检验吸收成功记录后早期错误是否增多。 Agentic Data Curation 同时改变教师程序、数据和训练。新版对照单独检验了筛选替代示范的步骤。 (2026-12-31 · 触发项 2612.36489 2612.47702 · [§§3.2–3.4, 4.2, Tables 2–4, Fig. 4](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1))
- **Genie** · B → B · Genie 独立验证完成检测器。冻结技能库的成功率无法测出误判频率。 (2026-12-31 · 触发项 2612.27471 · [§§3.3, 4.5, 5, Appendix F, Table F1](https://arxiv.org/html/2612.06958v1#A6.p3.1))
- **BennuFork** · B → B · 插入程序交错复验和穿衣程序全程复验互补。 (2026-12-31 · 触发项 looprua-phyrc · [§§3.2–3.3, 7.2, Figs. 11–12, §8](https://arxiv.org/html/2612.07080v2#S7.F11))
- **Replay Consistency** · B → B · 回放一致性仍需在扰动后检验。新对照只测一种任务。 (2026-12-31 · 触发项 2612.36489 · [§§4.1–4.2, 5.1–5.4, 6, Figs. 3 and 6](https://arxiv.org/html/2612.08489v1#S5.F3))
- **LiveWorldBench** · B → B · 保留多任务时钟对照，单独接物测试不代表跨任务结论。 (2026-12-31 · 触发项 zenodo-25306657 · [§§3.2–3.3, 5–6, Figs. 7–8 and public chart arrays rows and tempo.pooled](https://arxiv.org/html/2612.08593v1#S6.F8))
- **RoboShadow** · B → B · RoboShadow 的按时间配对证据不依赖撤回的求解器对照，维持 B。 (2026-12-31 · 触发项 2612.32182 · [§§3.4, 5.4, Fig. 10b](https://arxiv.org/html/2612.09980v1#S5.SS4.SSS0.Px2.p1.1))
- **The Illusion of Success** · B → B · 延长验收时间可能改变成功标签。选择替代轨迹没有检验期限敏感性。 (2026-12-31 · 触发项 2612.36489 · [§§IV-A, V-A, V-D, Tables I–III](https://arxiv.org/html/2612.10781v1#S4.T1))
- **VLA-HIL** · B → B · 硬件在环改变控制频率并配对起点。YAM 汇总的是独立试验。 (2026-12-31 · 触发项 2612.33436 · [§§IV-A–B, V-A–B, Table I, Fig. 5](https://arxiv.org/html/2612.13613v2#S5.F5))
- **Phycoder** · B → B · Phycoder 使用当前画面和回执。SPARTA 保留 Python 会话并按成功分布调度。 (2026-12-31 · 触发项 sparta-magenta · [§3, §4.2, Table 1, Fig. 4](https://arxiv.org/html/2612.15470v1#S4.SS2.p2.1))
- **RobotArena∞ 360** · B → B · 多场景评测补充两种策略下的时钟对照。 (2026-12-31 · 触发项 2612.33436 · [§§3–4, Tables 6, 9–10, App. D, scoring/spec.py 227–295](https://arxiv.org/html/2612.15479v1#A4.T10))
- **ALTER** · A → A · ALTER 在新布局改写适配器。SOLVER 检查从哪一步惩罚失败，并保留相对初始模型的退步。 (2026-12-31 · 触发项 2612.46774 @shortlist · [§§III-B–C, IV-A–C, Table II](https://arxiv.org/html/2612.16706v1#S4.T2.2.4))
- **Observation timing** · B → B · 穷举快照中的可选动作与整局异步评测分别保留。 快照穷举仍能检验可行动作。命令过晚是另一个失效点。 (2026-12-31 · 触发项 2612.33436 zenodo-25306657 · [§§2–3, Figs. 2–3, §7](https://arxiv.org/html/2612.18240v2#S3.p1.1))
- **Planner context** · B → B · 规划器误差驱动训练和运行时选上下文是不同干预。 (2026-12-31 · 触发项 2612.39037 · [§§4–5, Tables 3, 4a, 36](https://arxiv.org/pdf/2612.23105v1#page=12))
- **INVAR** · A → A · INVAR 以配对预训练和真机对照保留 A。HY-VLA-Geo 补充连续修改后的仿真配对检验。 (2026-12-31 · 触发项 2612.47340 · [§§3.1–3.2, 4.1–4.5, Tables 1 and 3–6, Figure 4 and Appendices A–C, Tables 7–11, 13 and 17–18. Same paper, new comparison. Main transfer scores and matched ablations checked separately.](https://arxiv.org/html/2612.23888v1#S4.T5))
- **Smoke Before Fire** · S → S · Smoke Before Fire 直接对照报警后是否换控制器。加入物理障碍是另一个干预，保留 S。 Smoke Before Fire 对比接管和继续原策略。Second Nature 检验下一版策略学过补救后会重复哪些错误。 (2026-12-31 · 触发项 2612.47702 2612.47970 @shortlist · [v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17](https://arxiv.org/html/2612.24820v3#S4.T3))
- **RUABench** · S → S · ThinkTime 使用计费延迟和给定技能，RUABench 在物理持续推进时测完整任务，保留 S。 RUABench 保留 S。单项复位修复需按版本重放，现有证据不足以改判整个时钟对照。 (2026-12-31 · 触发项 2612.48092 github-rlinf-ruabench · [v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13](https://arxiv.org/html/2612.25287v2#S5.T2))
- **RoboQuiz 1.0** · B → B · 新版本保留三种执行器和未见任务对照，尚无更大规模复验。 (2026-12-31 · 触发项 2612.25717 · [§§5.1–5.3, Table 12](https://arxiv.org/html/2612.25717v2#S5.T12.9.12))
- **XR-Harness** · C → C · 新版作者列表有变动，模型更换时的接口对照不变。 (2026-12-31 · 触发项 2612.26417 · [v3 §4.1, Tables 4–5](https://arxiv.org/html/2612.26417v3#S4.T4))
- **TwinTrial** · S → S · TwinTrial 与真机逐局对照，保留 S。本项在仿真中分开检验固定动作与策略重新决策。 TwinTrial 逐局核对判定，保留 S。MixWorld 更换训练数据配比后比较策略总分。 (2026-12-31 · 触发项 2612.47093 2612.47436 · [v2 §§3.3, 4.1–4.2, Table 3, Code and Data Availability. Franka419 metadata and five closed-loop verdict files](https://arxiv.org/html/2612.26425v2#S4.T3))
- **Cardea** · B → B · Cardea 固定初态和模型噪声后筛选门控训练池。SPARTA 的动态分配作用于代码推理训练。 (2026-12-31 · 触发项 sparta-magenta · [§§4.1–4.4 and 5, Tables 2, 4, 6 and 8. Scene vetting lines 524–586 and 2166–2217](https://arxiv.org/html/2612.27229v1#S4.SS3.SSS0.Px3.p1.2))
- **COHERE** · A → A · 共享库迁移有独立的真机验收。成功记录中的早期错误还要另查。 COHERE 在真机任务之间复位。HATSUNE 重练仿真片段，同时暴露了反复失败导致学不到成功经验的情况。 新版增加冻结技能库后另开会话的真机复测，保留 A，原有按任务计数不能作逐局基线。 保留 A。COHERE 增加了每种方案 50 次真机测试，区分共享库和高层规划。ASPIRE 仍优先用于比较技能库规模。 (2026-12-31 · 触发项 2612.27471 2612.34118 2612.47702 @shortlist · [§§IV-A–F and V, Table I, Fig. 7, Appendix C. v2 §IV-B used a different control.](https://arxiv.org/html/2612.27471v3#S4.T1))
- **FOCUS** · S → S · FOCUS 保留 S，直接比较数据的可学习性且覆盖真机。新修复对照限于仿真。 (2026-12-31 · 触发项 2612.36489 · [§§4.1–4.4, 5.1–5.5, Fig. 4b, §6, App. A.1–A.3. Project task plots, lines 1009–1059](https://arxiv.org/html/2612.29411v2#S5.F4))
- **RDUA** · B → B · RDUA 按给定预算对比模块化机械臂和固定机械臂。Contrapt 扩展到混合机构与驱动程序，单次尝试没有分离反复修改设计的贡献。 (2026-12-31 · 触发项 contrapt · [§§3.2–3.3, 4.1–4.3, 5, Tables 2–5](https://arxiv.org/html/2612.30328v1#S4.T2))
- **ExecWorld** · B → B · 执行反馈改场景，Demo2Eval 改时间模型，两者分开验收。 (2026-12-31 · 触发项 2612.33436 · [§§2–4, Tables 1–3](https://arxiv.org/html/2612.31059v1#S4.T3))
- **CORES** · B → B · CORES 从机械臂分布采样，和换手换臂的实测协议不同。 (2026-12-31 · 触发项 2612.37328 · [§§III-A–C and IV-A–C, Figs. 4, 6, 8, author figure data](https://arxiv.org/html/2612.31577v1#S4.SS2))
- **VibeArena** · A → A · VibeArena 固定控制器验收迭代后的生成规则，保留 A。AVeG 单测目标绑定和检查器灵敏度。 (2026-12-31 · 触发项 2612.48312 · [§§3.3, 4.2, 4.4–4.5, Tables 5–6, Apps. A.5, D.5](https://arxiv.org/html/2612.32424v1#S4.F7.fig1))
- **SlotWorld** · B → B · 同等训练步数的气垫球对局补充跨任务真机汇总。 (2026-12-31 · 触发项 2612.35592 · [§§4.2–4.3, Table 2, Apps G, K](https://arxiv.org/html/2612.32619v1#S4.T2))
- **Targeted Trajectory Repair** · A → A · 保留 A。六项真机等量训练对照仍独立于单一摆位修复任务。 (2026-12-31 · 触发项 2612.36489 · [§§3–4, Tables 2–3 and App. A](https://arxiv.org/html/2612.32777v1#Sx4.T3))
- **TSAF** · A → A · 保留 A。训练时暂停采示范与部署评测时暂停的作用不同。 (2026-12-31 · 触发项 2612.33436 · [§§III-B–E, IV-B–C, V-A–B, Table I](https://arxiv.org/html/2612.32909v2#S5.T1))
- **Hidden force regimes** · B → B · 提取的正文与表格一致。两条示范的干预仍只覆盖拔塞，保留 B。 (2026-12-31 · 触发项 2612.32913 · [§§IV, V-B–C, VI, Fig. 5 and Table III](https://arxiv.org/html/2612.32913v2#S5.F5))
- **Demo2Eval** · B → B · 保留 YAM 的独立策略测试。TOWER 还要区分计划操作数和完成比例。 ActMirror 从人类录像迁移物体路径。Demo2Eval 用真机试验核对策略。 补充每组实测与仿真的次数和 ManiMux，原有异步评测对照不变。 (2026-12-31 · 触发项 2612.33436 2612.47800 2612.48047 · [§§III-C, IV-C–D, Tables III–IV](https://arxiv.org/html/2612.33436v2#S4.T4))
- **PRIME** · S → S · 保留 PRIME 的 S。它固定训练步数比较仿真环境数量，SPARTA 未单独消融自适应采样。 PRIME 单独改变训练环境数量，保留 S。新版致谢不影响该对照。 (2026-12-31 · 触发项 2612.35592 @shortlist sparta-magenta · [§§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1))
- **Anatomy of Embodied Agent Harnesses** · B → B · 框架综述区分动作接口。RoGeTA 在一个重建的房间级任务中比较导航交接方式。 (2026-12-31 · 触发项 2612.47917 · [§3, Table 1, §§6.1–6.3, Table 3, §7.2 (pp. 32–39, 42). Companion evaluation.md, lines 78–289](https://arxiv.org/pdf/2612.33998v1#page=42))
- **CoSiT** · B → B · CoSiT 核对真机动作段，SKIM 的开销比较限定在共同成功样本。 (2026-12-31 · 触发项 2612.39037 · [§§4.3, 5.3, Table 2, Apps A and F. Public real_robot.csv and results README](https://arxiv.org/html/2612.34071v1#S5.T2))
- **Rehearsal · Saros** · B → B · Saros 仍是视频分数和训练效果排序不同的反例。 (2026-12-31 · 触发项 2612.35592 · [§§4.1, 5, 6.2.4, 6.4–5, Tables 1, 3, 5](https://arxiv.org/html/2612.34257v1#S6.T3))
- **RoboNemesis** · A → A · 保留 A。RoboNemesis 的独立测试者证据不依赖已撤回的逆解结论。 (2026-12-31 · 触发项 2612.32182 · [§§III–VI, Table I, Figs. 3–4](https://arxiv.org/html/2612.35259v1#S5.T1))
- **World-model RL** · S → S · 世界模型训练仍有 228 项真机测试。新证据质疑视觉验收能否批准单条动作，不能抹去训练收益。 新版本只补充致谢和日期。表 6 的硬件任务面板未变，保留 S。 保留 S。PRIME 控制训练步数。该工作给出 228 个任务的真机面板，更新仅涉及日期和致谢。世界模型的逐次判定可信度另测。 (2026-12-31 · 触发项 2612.35592 2612.47436 @shortlist · [§§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36 and Fig. 6b](https://arxiv.org/pdf/2612.35592v3#page=30))
- **Visual reward audit** · A → A · 保留 A。视觉奖励审查改变同一奖励的刻度，新研究固定视觉判定后重放动作，问题不同。 (2026-12-31 · 触发项 2612.47436 · [§§3–4, Fig. 2, Apps. B–D](https://arxiv.org/html/2612.36350v1#S4.SS2.p3.1))
- **Raiden** · B → B · Raiden 核验不同系统的选型，和放大训练规模的干预互补。 (2026-12-31 · 触发项 2612.35592 · [Raiden 2.0 results, ood and analyses JSON. Paper §§5–8, Table 11. See tri.txt and coverage.txt for separate release checks.](https://raiden.tri.global/data/results.json))
- **Demonstration repair** · B → B · 复验替代轨迹与检查成功补救前的错误是两项筛选条件。 SOLVER 修改失败后的梯度，复验修复更换训练记录，比较条件不同。 配平初态可以定位训练改动，仍需另测替换轨迹的选择。 新增十种子对照隔离同摆位的替代轨迹选择，保留 B，仍限单个仿真任务。 (2026-12-31 · 触发项 2612.36489 2612.46774 2612.47340 2612.47702 · [§§4–6, Tables 3–4, Fig. 6. Separate full and fixed-budget comparisons.](https://arxiv.org/html/2612.36489v2#S5.T3))
- **AgenDexGrasp** · B → B · 作者排序变化，构型留出对照未变，保留 B。 (2026-12-31 · 触发项 2612.37328 · [§§III-B, IV-C–E, Tables III–IV. Author order updated.](https://arxiv.org/html/2612.37328v3#S4.SS3.SSS0.Px1.p2.1))
- **LATCH** · B → B · 连接器恢复数据有独立的故障分组。复验替代轨迹未按该分组拆分。 连接器恢复和拔塞阻力分别影响不同阶段，均维持 B。 (2026-12-31 · 触发项 2612.32913 2612.36489 · [§§III-C3, IV-B2, IV-C2, V, Fig. 7, Table III](https://arxiv.org/html/2612.38887v1#S4.F7))
- **SKIM** · B → B · 题名与正文改用 Robot-Use 表述，两个套件上的方向差异不变。 (2026-12-31 · 触发项 2612.39037 · [§§III–IV, Tables I, IV, VI–VII](https://arxiv.org/html/2612.39037v2#S2.T1))
- **DreamTamer** · B → B · 两个研究检验动作条件。回放失败还需用同一起点的新闭环分开解释。 DreamTamer 在同一动作下更换采样种子。本项在同一起点改变影响结果的动作维度。 (2026-12-31 · 触发项 2612.47408 2612.47436 · [§§3.2, 4.3, Table 5, App. A.1 and v1 Table 5](https://arxiv.org/html/2612.39173v2#S4.T5))
- **OCE** · B → B · OCE 处理工单条件变化，LoopRUA 处理新布局，更新不改变这一区别。 (2026-12-31 · 触发项 looprua-phyrc · [Tables I–III & VII, Appendices A and D, §VI](https://arxiv.org/html/2612.40243v1#S4.T3))
- **SCTC** · A → A · 新版正文与表格对照未变。仍优先读限定修改范围的对照，保留 A。 保留 A。SCTC 在相同视觉扰动下比较修改范围。ALTER 改写适配器，新版 SCTC 实验没有实质变化。 (2026-12-31 · 触发项 2612.40577 @shortlist · [§4.2 Table 2, Appendix C.1–2 Tables 10–11, E.2 Table 18.](https://arxiv.org/html/2612.40577v2#A3.T10))
- **Obs2Act** · B → B · Obs2Act 同时更新感知和记忆，SCTC 的模块干预仍独立。 (2026-12-31 · 触发项 2612.40577 · [§§3.2–3.4, §4.1.2, §4.2 Figure 4, Tables 1 and 3, §5](https://arxiv.org/html/2612.40783v1#S4.T1))
- **WSP4VLA** · B → B · 相机旋转的专项对照独立于模块修改范围。 (2026-12-31 · 触发项 2612.40577 · [§§3.1, 5.1, 5.4–5.5, Tables 2–5 and 9](https://arxiv.org/html/2612.41035v1#S5.T2))
- **RUA-Forget** · A → A · RUA-Forget 给已有历史删片段。Second Nature 修改下一版快速策略。保留两种不同的检验。 (2026-12-31 · 触发项 2612.47702 · [§§2.1–2.4, 4, 6, Tables 1, 10, 22, 37, 43 and Appendix F](https://arxiv.org/html/2612.41181v1#S2.T1))
- **Masonry Dojo** · B → B · 砌墙位置容差的实测独立保留。停止使用撤回论文的差值作对照。 (2026-12-31 · 触发项 2612.32182 · [Tables 2–4, 20 main scenes, 80 additional scenes and placement tolerances](https://arxiv.org/html/2612.42551v1#S4.T3))
- **Agent2Body** · B → B · 换观测输入和开关显式思考需要分开测。 (2026-12-31 · 触发项 dm1-flash · [LocoManiLab, protocol in §4 and Tables 1–3](https://arxiv.org/html/2612.43096v1#S5.T2))
- **SAGE-PhyRUA** · B → B · SAGE 保留松手后的真实读数，技能库任务总分没有这项量测。 (2026-12-31 · 触发项 2612.27471 · [§§3.2–3.4, 4.3, 5.1–5.4, Figs. 5–9 and §§6–7.](https://arxiv.org/html/2612.43622v1#S5.SS3.SSS0.Px4.p1.1))
- **AsyncRoboSim** · A → A · 保留 A。AsyncRoboSim 把异步时钟下的排名与真机对照。新工作隔离思考成本。 Demo2Eval 明确了每组独立抽样次数。AsyncRoboSim 仍优先用于比较同任务多个策略的真机排序。 (2026-12-31 · 触发项 2612.33436 2612.48092 · [§§3–4, Tables 1, 5–6, pp. 5 and 15](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15))
- **Crobotia HAS** · B → B · Crobotia 仍限短窗录像对照，保留 B。ActMirror 重用物体轨迹训练仿真策略，未测试实测材质。 (2026-12-31 · 触发项 2612.48047 · [16 December introduction. 30 December film at 0:38–0:54, 1:15–1:30, 2:10–2:35. Mean errors at 2:25. Overview and film only.](https://x.com/crobotia_ai/status/2138276205103358017))
- **DeployBench (Factory)** · A → A · DeployBench 验收工单与留存产出。CellRUA 在仿真里拆开测量工单发布后排程和感知决策的影响。 (2026-12-31 · 触发项 2612.47752 · [YAM-5 /9 · time limits, scoring, Scope and Opus 5.6. Viewer trials, 180 endpoints. protocol.py 21–124. See orders.txt.](https://robotdeploybench.org/protocol.html#opus-56))
- **DM1-Flash** · B → B · 提取的正文与表格一致，统一任务面板和接口限制未变。 (2026-12-31 · 触发项 dm1-flash · [§6 thinking comparison and Tables 1 and 7. Same 178-task panel as the technical report.](https://arxiv.org/html/2612.44337v2#S6.SS2.SSS1.p2.1))
- **DM1-Flash · RoboLab audit** · B → B · 保留 1,200 局公开记录复核。它与原文 178 项真机任务互不替代。 (2026-12-31 · 触发项 dm1-flash · [ZIP member output/episode_results.jsonl, 1,200 records. Digest covers the extracted member.](https://huggingface.co/datasets/TalentBoy/robolab-results-dm1-flash/blob/bb1251898fe92bdfdca871ad39844dd34c7ee7aa/robolab-results-dm1-flash.zip))
- **Fast-RUA · 9B retraining** · B → B · 9B 记录测重训复现，27B 配对测相同起点结果。两个规模和协议各自保留。 (2026-12-31 · 触发项 fast-rua-27b-pairs · [README_EN.md lines 123–155 and 172–189, README.md lines 275–279. Three result CSVs, tools/exam.py lines 20–26, behave.py lines 23–27 and rl_grpo.py lines 246–261, 305–310.](https://github.com/xxtentionTT/fast-rua-sft-rl/blob/e48e147abc7af567eab4ad7334ffc07ea37e6c68/README_EN.md#L123-L155))
- **LoopRUA · PhyRC** · B → B · 新版补充项目来源并删去参赛队数。冻结后重跑的结论不变，保留 B。 (2026-12-31 · 触发项 looprua-phyrc · [§§IV-C, V-B, V-D, V-H and Table I. v2 removes the field size and adds the project page.](https://arxiv.org/html/2612.40549v2#S5.SS4.p4.1))
- **OraSim** · B → B · RoboTwin 场景变化没有复验显式推理的真机差异。 (2026-12-31 · 触发项 dm1-flash · [RoboTwin README lines 7–61, 75–78 and 102–124, summary.py lines 8–21, worker.py lines 60–102, seed manifests. Prior LIBERO-MAX lines 47–59 and RoboCasa lines 1–31.](https://github.com/yunbeiz/OraSim/blob/025add4400ecd62e43cdffa57d729c11cbff2846/benchmarks/robotwin/README.md#L7-L61))
- **Push2D quality study** · B → B · Push2D 直接改变示范质量。新增对照改的是轨迹选择。 (2026-12-31 · 触发项 2612.36489 · [Technical report v2.2.0, §§2–5, Tables 1 and 3 and results.csv](https://github.com/imjbassi/demo-quality-robustness/blob/56b60669833433a036cc016f2e2515777878fcb4/paper.tex#L254-L379))
- **RoboDeploy-0** · B → B · 智能体任务的异步复测仍独立于 YAM 的策略对照。 (2026-12-31 · 触发项 2612.33436 · [How we tested · Results · Comparing LLM Agents across environments · Comparing the two simulation clocks · audit/robodeploy-results.txt](https://www.midcentury.xyz/blog/robodeploy-0#comparing-llm-agents-across-environments))
- **RUA-FactoryBench** · B → B · FactoryBench 检查卡住后智能体实际做了什么。CrossBench 追踪局部恢复何时有资格写入供后续检索。 (2026-12-31 · 触发项 rua-crossbench · [D01 pilot report, 36 cells, stop actor and deadline compliance](https://github.com/terrense/aubo-rua-mujoco-bench/blob/bf92ee495e1fc8ef8c648b1c599b1abe1a0e1c67/docs/pilot.md#L7-L40))
- **RUA Leaderboard · LIBERO** · B → B · 既有榜单复算保留。新增对照核对同一系列两个检查点的样本编号和训练配置。 (2026-12-31 · 触发项 fast-rua-27b-pairs · [README lines 27–77, data/libero/agents.json lines 136–202, LIBERO results by sample, submission.json and results.jsonl](https://github.com/Littleor/RUA-Leaderboards/blob/57242689c4e368fc5459e94ab8702502eec6e06a/README.md#L40-L77))
- **RUA Leaderboard · RoboDojo** · B → B · 两份提交起点不完全相同的发现仍成立。 (2026-12-31 · 触发项 dm1-flash · [Both protocol notes, README 94–102, two 2,100-row CSVs, PyRUA submission and results.jsonl](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/data/robodojo/agents.json))
- **S²Ctrl** · A → A · 保留 A。冻结控制器后改变预览时机，和开启推理是不同干预。 (2026-12-31 · 触发项 dm1-flash · [Tables 2, 3, B.2 and §4.5, controlled deliveries versus live serving](https://arxiv.org/html/2612.45130v1#A2.T2))
- **Steel** · B → B · Steel 的版本对照和检查逻辑仍可核查。撤回的论文不能量化迁移风险。 (2026-12-31 · 触发项 2612.32182 · [Render audit, grade and grade_changes lines 26–115. Agent workflows for solver validation and visual review. Synthetic checks.](https://github.com/skild-ai/steel/blob/6386f2a0fb0006b2998a05e890b7140f75b079de/examples/scripts/render_audit/collect.py#L26-L115))
- **Versal** · B → B · Versal 检验调用策略的价值。DM1 的对照保持同一模型。 (2026-12-31 · 触发项 dm1-flash · [Figure 13 and §3.4, cross-checked against the earlier archived technical report, page 13](https://arxiv.org/html/2612.44211v1#S3.SS4.SSS0.Px2.p1.1))
- **StreamingRUA** · B → B · 预知方向仍会错过接物时机。新基准对照决策方式，两种时间干预分别保留。 正文与实验表一致，保留多轮时延和任务效果的对照。 (2026-12-31 · 触发项 2612.48092 zenodo-25306657 · [Table 1, §7, Fig. 5, prior Zenodo 25306657 Fig. 8](https://arxiv.org/html/2612.37232v2#S1.T1))

### 本轮关联范围

- **ThinkTime-Bench** (2612.48092) · 复评 2611.32233, 2612.25287, asyncrobosim, zenodo-25306657　按固定开销、未缓存输入和输出生成时间延迟交付，能在同一模型上检验不同算力假设。 RoboClock 检验物理目标的时限。ThinkTime-Bench 固定脚本执行器，改变推理耗时，比较决策方式。 ThinkTime 使用计费延迟和给定技能，RUABench 在物理持续推进时测完整任务，保留 S。 保留 A。AsyncRoboSim 把异步时钟下的排名与真机对照。新工作隔离思考成本。 预知方向仍会错过接物时机。新基准对照决策方式，两种时间干预分别保留。
  - 补查线索　ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), Hi Robot (2502.19417, B), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), Prefetch-ReGround (2612.41960, B), LazyRUA (2612.42814, B), Dive2Sky (2612.42826, B), ChunkResume (2612.46317, B), DuoRUA (2612.46803, B), ActAhead (actahead, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), Galbot-RUA (galbot-rua, B), GlideRUA (gliderua-study, B), LiveRUA · Drift tracking (liverua-drift-a100, B), JevStream-RUA (mosi-spoken-corrections, B), Native-RUA · RoboDojo clocks (native-rua-robodojo-clock, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RoboDive v4 (robodive-v4, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **RoboMurphy** (2612.47970) · 复评 2611.25179, 2612.24820　用正常场景对照，能区分去掉障碍仍会失败的任务。另改结束时的等待窗口，能查出哪些失败源自判定时机。 SimAudit 用同次执行检查判据。RoboMurphy 更换障碍，另查修复场景和判据后哪些成功消失。 Smoke Before Fire 直接对照报警后是否换控制器。加入物理障碍是另一个干预，保留 S。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies · Withdrawn (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboLab (2604.09860, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), Factory packaging (2605.27461, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), REVERSAL-BENCH (2609.17745, B), HALTER (2609.19413, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), Bundled Contact Gradients (2609.30951, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LABIT (2610.16398, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), WAM search audit (2610.41970, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Look Ahead (2611.10769, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), AP-SysID (2612.07122, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), World Before Pixels (2612.37228, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), BAAI REAL (2612.46224, B), RoSTA-0.1 (2612.46256, B), DriveSys² (2612.46665, B), Selection Regret (2612.47170, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Atlas at HMGMA (boston-atlas-hmgma, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DexRetargetBench (dexretargetbench, B), DM1-Flash (dm1-flash, B), DM1-Flash · RoboLab audit (dm1-robolab-verdict, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), LetThereBeSims (let-there-be-sims, B), Moonlake 3D Agent (moonlake-3d-agent, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Reflex-RUA** (2612.47935) · 复评 2611.30188　切换动作接口也改变了失败后的可选动作。应将这项收益与节约验证调用的收益分别测量。 Judgment-in-the-Loop 固定路由比较再训练数据。Reflex-RUA 固定慢模型，逐项移除执行组件。
  - 补查线索　ASPIRE (2607.00272, S), X-Harness (2611.34778, S), InSight (2606.24884, A), RoboRSI (2610.12424, A), AMP1 (2611.09892, A), PEAR (2611.18562, A), RUIBench (2611.31115, A), GroundedRUA (2612.41331, A), Hi Robot (2502.19417, B), FAEA (2601.20334, B), CaP-X (2603.22435, B), FineVLA (2605.27284, B), ENPIRE (2606.19980, B), ABC-Sim (2606.27375, B), RoboDojo (2607.04434, B), Contract-grounded BTs (2607.12220, B), ETA (2608.03924, B), Thea (2608.11246, B), Astra trials (2609.24170, B), HarnessPAI (2609.29166, B), Astra transfer (2609.38537, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), Who Improves the Robot? (2610.18842, B), EmbodiedEvo (2610.18867, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), Grid · Agentic Robotics (2611.18359, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), KARD (2612.01893, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), HWM-0 (2612.24933, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), PreAct (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Agent2Body (2612.43096, B), ORA (2612.45193, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), Hypa (hy4-hypa, B), Pi-RUA (pi-rua, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), RoboWild · Prompt audit (robowild-prompts, B), SkydivetoLab · Paired trials (skydivetolab-report, B), VegaRUA (vegarua, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VLA orchestration study (2606.10267, C), Harness VLA (2607.08448, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), Embodied Skill Bench (2610.16238, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), FastHarness (2610.31427, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **CellRUA** (2612.47752) · 复评 deploybench　时限、可选感知和验收共用队列。另一组报告检查挡下了 540 份原本会放行、但与当前工序身份不符的报告。 DeployBench 验收工单与留存产出。CellRUA 在仿真里拆开测量工单发布后排程和感知决策的影响。
  - 补查线索　X-Harness (2611.34778, S), RUABench (2612.25287, S), ReSteer (2603.17300, A), AMP1 (2611.09892, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), PyRUA-Lean (2610.01939, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), ReSkill (2611.10510, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Kinex (2612.12448, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), PLAMI (2612.19034, B), Bayesian-RUA (2612.22791, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), WorldRUA (2612.38306, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), Prefetch-ReGround (2612.41960, B), LazyRUA (2612.42814, B), Dive2Sky (2612.42826, B), ChunkResume (2612.46317, B), DuoRUA (2612.46803, B), ActAhead (actahead, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), Galbot-RUA (galbot-rua, B), GlideRUA (gliderua-study, B), LiveRUA · Drift tracking (liverua-drift-a100, B), JevStream-RUA (mosi-spoken-corrections, B), Native-RUA · RoboDojo clocks (native-rua-robodojo-clock, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RoboDive v4 (robodive-v4, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), GAVEL (2609.19315, C), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **Second Nature** (2612.47702) · 复评 2612.06252, 2612.24820, 2612.27471, 2612.36489, 2612.41181　学会补救后，最初的错误可能更常发生。回放完整轨迹，分别检查首次违规与最终完成。 Smoke Before Fire 对比接管和继续原策略。Second Nature 检验下一版策略学过补救后会重复哪些错误。 保留 S。数据筛选工作控制生产策略，Second Nature 检验吸收成功记录后早期错误是否增多。 RUA-Forget 给已有历史删片段。Second Nature 修改下一版快速策略。保留两种不同的检验。 共享库迁移有独立的真机验收。成功记录中的早期错误还要另查。 复验替代轨迹与检查成功补救前的错误是两项筛选条件。
  - 补查线索　PEAR (2611.18562, A), Hi Robot (2502.19417, B), RoboDojo (2607.04434, B), DIME (2608.04933, B), AGM (2608.29537, B), 2AM (2609.11308, B), Harness distillation (2609.33378, B), OpenRUA (2610.02459, B), EmbodiedEvo (2610.18867, B), CarryOn (2610.21453, B), CaPtain (2610.40799, B), SimplEvo (2611.11509, B), World In-Context Learning (2611.12885, B), EvoTER (2611.27797, B), RoboLiveMem (2611.30047, B), RegHarness (2611.33739, B), SEEK (2611.33915, B), TouchMem (2612.01109, B), EmbodiEvo (2612.03276, B), CARE-VLA (2612.05148, B), SnowBall (2612.05284, B), Fast-RUA (2612.06021, B), Robota-RSI (2612.13193, B), Safety memory (2612.16165, B), Unified-RUA (2612.16356, B), Self-demonstration (2612.20074, B), Memory evaluation (2612.21549, B), Sustained tasks (2612.21816, B), Mind the Cache (2612.24836, B), MOSAIC (2612.27226, B), Lessons, Not Gradients (2612.27860, B), Continual RUA (2612.31068, B), NeSyKC (2612.32773, B), EmbodiMind (2612.33875, B), SIMON (2612.35514, B), Obs2Act (2612.40783, B), Seasoned Place (2612.41439, B), Uni-MemRSI (2612.41662, B), SchemaRUA (2612.45878, B), Fast-RUA memory (fast-rua-memory, B), Instant-RUA (instant-rua, B), STACK · RoArm (stack-roarm, B), Uni-MemRSI (uni-memrsi, B), Uzumaki (uzumaki, B), RoboHarness · frozen VLA (2603.24060, C), SpaceMind (2604.14399, C), HoloAgent-0 (2606.23565, C), Harness VLA (2607.08448, C), ABot-AgentOS (2607.10350, C), PRACTICE (2608.30760, C), World state (2609.23841, C), RoboHarn-Evo (2609.37583, C), Plan First, Act Later (2610.29329, C), JustRUA (2611.16009, C), Neso (2612.02557, C), DrillMem (2612.06747, C), Social Harness (2612.08766, C), Emerge-ICL (2612.22199, C), Astra×RoboMME (2612.26742, C), Act to See (2612.27082, C), RUA Sim Cockpit · Grasping (cockpit-fragile-grasp, C), Qwen · Robot history (qwen-robot-history-sweep, C)
- **AVeG** (2612.48312) · 复评 2612.00957, 2612.32424　物体换了，场景仍能加载，任务却可能指向旧目标。每次改场景后要复验目标绑定。 VibeArena 固定控制器验收迭代后的生成规则，保留 A。AVeG 单测目标绑定和检查器灵敏度。 RoboSimReady 对受损资产核查验收器，保留 S。AVeG 在场景层补上门、通路和接近区域检查。
  - 补查线索　Video2World (2610.04432, A), YUBI-Real2Sim (2610.17521, A), TwinScaler (2611.41005, A), RoboCodeVerse (2612.10470, A), PhysTwin (2503.17973, B), PhysWorld (2510.21447, B), Soft-body Real2Sim-Eval (2511.04665, B), RGBench (2511.06434, B), SIMPACT (2512.05955, B), Active Real2Sim BT (2601.08454, B), EMPM (2601.17251, B), SceneSmith (2602.09153, B), CLASH (2602.18707, B), Vid2Sid (2602.19359, B), MonoPhysics (2605.30320, B), RigPI (2606.25212, B), ABC-Sim (2606.27375, B), SimFoundry · NVIDIA (2606.28276, B), BIFROST (2607.01410, B), SILO (2607.04616, B), EmbodiedGen V2 (2607.07459, B), Agentic Real2Sim (2607.19190, B), GS-Agent (2607.21522, B), Video2DoorTraversal (2608.20251, B), Track, Articulate, Act (2609.19119, B), ForceTwin (2609.21751, B), DiagGen (2609.23103, B), Touch2Robot (2609.24660, B), H2RBench (2609.24778, B), VPTwin (2609.33104, B), Simify (2609.33982, B), F4R (2609.35575, B), CoDimRecon (2609.36024, B), PneuTac (2609.38418, B), YAM reconstruction study (2610.00731, B), LiteReality-Agent (2610.01863, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), Same Action, Different Outcome (2610.10801, B), USDCraft (2610.11322, B), Artisan (2610.13947, B), Code2Worlds-2 (2610.17651, B), EgoMatrix (2610.18822, B), RoboSimStudio (2610.18835, B), SceneRig (2610.28585, B), WorldMirror (2610.31834, B), AuRA (2610.34452, B), PhysVLMM (2610.40539, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), TouchTwin (2611.17619, B), TelePhysica (2611.18078, B), Ego2Sim2Humanoid (2611.19196, B), HermiteTwin (2611.27282, B), RoboUniverse-10K (2611.31002, B), Real2Worlds2Real (2611.31098, B), RESET (2611.31894, B), CodeHOI (2611.31976, B), Real2SimLab (2611.34849, B), PhysReader (2611.34894, B), BioAgent-World (2611.38930, B), Code2RSI (2611.40749, B), PhysMap (2612.01495, B), AP-SysID (2612.07122, B), Harness4D (2612.08678, B), EMBODY (2612.10702, B), SimNet++ (2612.13621, B), DemoEvo (2612.19550, B), CAESR-Bench (2612.19738, B), LatteSim (2612.20274, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Narcissus (2612.26114, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), Memento (2612.29875, B), ExecWorld (2612.31059, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), Raiden (2612.36361, B), From Parts to Sim (2612.39800, B), Virtual Hand (2612.40013, B), LitchiCore (2612.40699, B), MoRA-World (2612.40964, B), 3DProgramWorld (2612.41623, B), WareVerse (2612.41737, B), TACER (2612.42928, B), FARVLA (2612.43532, B), ABot-Sim 0 (2612.45318, B), SO-101 twin audit (2612.45470, B), Sim2SimBench (2612.45572, B), Failure-Driven Flywheel (2612.46009, B), Crobotia HAS (crobotia-has, B), RS2R · Human2Sim (human2sim-persim, B), LabReplica (labreplica, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Moonlake · Policy scaling (moonlake-scaling, B), Real2Sim Benchmark v1 (real2sim-benchmark-v1, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), BoxTwin (2607.17132, C), LLScenes (2612.34577, C)
- **RoGeTA** (2612.47917) · 复评 2612.33998　要测局部技能接手时的状态，也要计入到达该状态的代价。 框架综述区分动作接口。RoGeTA 在一个重建的房间级任务中比较导航交接方式。
  - 补查线索　X-Harness (2611.34778, S), EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Real2Gym (2609.37089, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), SceneAgent (2610.34745, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), Alloy (2611.16312, B), ACE-CaP-0 (2611.16872, B), RoboBuilder · Hardware loop (2611.23855, B), Real2Worlds2Real (2611.31098, B), EngineTailor (2611.37129, B), ∇PO (2611.39503, B), HardwareRSI (2611.39816, B), Pixel Code Policy (2611.40331, B), Mixture of Policies · BEHAVIOR (2612.00939, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), NablaEngine (2612.14423, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), LAW (2612.45610, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), GRID · Auto Engineering (grid-auto-engineering, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), Steel (steel, B), TensorOrbit (tensororbit, B), USD Content Agents (usd-content-agents, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C), Eric Li · Pantheon (pantheon-simulation-demos, C)
- **World model action replay** (2612.47436) · 复评 2612.26425, 2612.35592, 2612.36350, 2612.39173　把候选指令和起点一起保存。验示范时原样回放动作，验策略时让它读取新观测重新决策。 TwinTrial 与真机逐局对照，保留 S。本项在仿真中分开检验固定动作与策略重新决策。 世界模型训练仍有 228 项真机测试。新证据质疑视觉验收能否批准单条动作，不能抹去训练收益。 保留 A。视觉奖励审查改变同一奖励的刻度，新研究固定视觉判定后重放动作，问题不同。 两个研究检验动作条件。回放失败还需用同一起点的新闭环分开解释。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies · Withdrawn (2612.32182, A), RoboNemesis (2612.35259, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboLab (2604.09860, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), Factory packaging (2605.27461, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), REVERSAL-BENCH (2609.17745, B), HALTER (2609.19413, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), Bundled Contact Gradients (2609.30951, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LABIT (2610.16398, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), WAM search audit (2610.41970, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Look Ahead (2611.10769, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), World Before Pixels (2612.37228, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), BAAI REAL (2612.46224, B), RoSTA-0.1 (2612.46256, B), DriveSys² (2612.46665, B), Selection Regret (2612.47170, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Atlas at HMGMA (boston-atlas-hmgma, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DexRetargetBench (dexretargetbench, B), DM1-Flash (dm1-flash, B), DM1-Flash · RoboLab audit (dm1-robolab-verdict, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), LetThereBeSims (let-there-be-sims, B), Moonlake 3D Agent (moonlake-3d-agent, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Outcome grounding** (2612.47408) · 复评 2612.39173　交换预测后，整体画面分布仍可能相近，动作与后果的对应关系却会反转。 DreamTamer 在同一动作下更换采样种子。本项在同一起点改变影响结果的动作维度。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies · Withdrawn (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboLab (2604.09860, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), Factory packaging (2605.27461, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), REVERSAL-BENCH (2609.17745, B), HALTER (2609.19413, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), Bundled Contact Gradients (2609.30951, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LABIT (2610.16398, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), WAM search audit (2610.41970, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Look Ahead (2611.10769, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), World Before Pixels (2612.37228, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), BAAI REAL (2612.46224, B), RoSTA-0.1 (2612.46256, B), DriveSys² (2612.46665, B), Selection Regret (2612.47170, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Atlas at HMGMA (boston-atlas-hmgma, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DexRetargetBench (dexretargetbench, B), DM1-Flash (dm1-flash, B), DM1-Flash · RoboLab audit (dm1-robolab-verdict, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), LetThereBeSims (let-there-be-sims, B), Moonlake 3D Agent (moonlake-3d-agent, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **TOWER** (2612.47800) · 复评 2610.17521, 2612.33436　任务长度影响跨域相关性。除操作数外，还要报告完成比例和对其他物体的干扰。 YUBI 检验仿真能否选出真机优胜者，保留 A。TOWER 切换评测域时也换了训练数据和检查点。 保留 YAM 的独立策略测试。TOWER 还要区分计划操作数和完成比例。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies · Withdrawn (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), Soft-body Real2Sim-Eval (2511.04665, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboLab (2604.09860, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), Factory packaging (2605.27461, B), PhAIL · Time to success (2605.29710, B), SimFoundry · NVIDIA (2606.28276, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), REVERSAL-BENCH (2609.17745, B), HALTER (2609.19413, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), Bundled Contact Gradients (2609.30951, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LABIT (2610.16398, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), WAM search audit (2610.41970, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Look Ahead (2611.10769, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), World Before Pixels (2612.37228, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), BAAI REAL (2612.46224, B), RoSTA-0.1 (2612.46256, B), DriveSys² (2612.46665, B), Selection Regret (2612.47170, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Atlas at HMGMA (boston-atlas-hmgma, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DexRetargetBench (dexretargetbench, B), DM1-Flash (dm1-flash, B), DM1-Flash · RoboLab audit (dm1-robolab-verdict, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), LetThereBeSims (let-there-be-sims, B), Moonlake 3D Agent (moonlake-3d-agent, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **HATSUNE** (2612.34118) · 复评 2612.27471　重试可以省下复位，也会耗尽进入后续阶段的机会。应同时记录尝试次数和到达的最远阶段。 COHERE 在真机任务之间复位。HATSUNE 重练仿真片段，同时暴露了反复失败导致学不到成功经验的情况。
  - 补查线索　EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), RoboClaw (2603.11558, B), RoboLab (2604.09860, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Real2Gym (2609.37089, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), SceneAgent (2610.34745, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), Alloy (2611.16312, B), ACE-CaP-0 (2611.16872, B), RoboBuilder · Hardware loop (2611.23855, B), EngineTailor (2611.37129, B), ∇PO (2611.39503, B), HardwareRSI (2611.39816, B), Pixel Code Policy (2611.40331, B), Mixture of Policies · BEHAVIOR (2612.00939, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), NablaEngine (2612.14423, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), LAW (2612.45610, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), GRID · Auto Engineering (grid-auto-engineering, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), Steel (steel, B), TensorOrbit (tensororbit, B), USD Content Agents (usd-content-agents, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C), Eric Li · Pantheon (pantheon-simulation-demos, C)
- **Retrieve-then-Steer** (2605.10094) · 复评 2608.29537　检索出的动作引导采样。成功轨迹的尾段也可能干扰后续执行。 AGM 先验证进度再写入。Retrieve-then-Steer 进一步检验一段通过验收的记录应保留到哪一帧。
  - 补查线索　RUA-Forget (2612.41181, A), DIME (2608.04933, B), 2AM (2609.11308, B), Harness distillation (2609.33378, B), EmbodiedEvo (2610.18867, B), CarryOn (2610.21453, B), SimplEvo (2611.11509, B), EvoTER (2611.27797, B), RoboLiveMem (2611.30047, B), RegHarness (2611.33739, B), SEEK (2611.33915, B), TouchMem (2612.01109, B), EmbodiEvo (2612.03276, B), CARE-VLA (2612.05148, B), SnowBall (2612.05284, B), Safety memory (2612.16165, B), Self-demonstration (2612.20074, B), Memory evaluation (2612.21549, B), Sustained tasks (2612.21816, B), Mind the Cache (2612.24836, B), MOSAIC (2612.27226, B), Lessons, Not Gradients (2612.27860, B), Continual RUA (2612.31068, B), NeSyKC (2612.32773, B), EmbodiMind (2612.33875, B), SIMON (2612.35514, B), Obs2Act (2612.40783, B), Seasoned Place (2612.41439, B), Uni-MemRSI (2612.41662, B), SchemaRUA (2612.45878, B), Fast-RUA memory (fast-rua-memory, B), Instant-RUA (instant-rua, B), STACK · RoArm (stack-roarm, B), Uni-MemRSI (uni-memrsi, B), Uzumaki (uzumaki, B), RoboHarness · frozen VLA (2603.24060, C), SpaceMind (2604.14399, C), HoloAgent-0 (2606.23565, C), ABot-AgentOS (2607.10350, C), PRACTICE (2608.30760, C), World state (2609.23841, C), RoboHarn-Evo (2609.37583, C), Plan First, Act Later (2610.29329, C), DrillMem (2612.06747, C), Social Harness (2612.08766, C), Emerge-ICL (2612.22199, C), Astra×RoboMME (2612.26742, C), Act to See (2612.27082, C), RUA Sim Cockpit · Grasping (cockpit-fragile-grasp, C), Qwen · Robot history (qwen-robot-history-sweep, C)
- **LARGE-TRE** (2612.45266) · 复评 2610.13862　快速模拟能先生成监督信号，还需单独统计有多少计划通过物理执行。 BT-Agent 用文字筛选候选。LARGE-TRE 用状态机评分选出计划，回训生成器。
  - 补查线索　EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), Active Real2Sim BT (2601.08454, B), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Real2Gym (2609.37089, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), Compile Once, Run Cheap (2610.25114, B), SceneAgent (2610.34745, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), Alloy (2611.16312, B), ACE-CaP-0 (2611.16872, B), RoboBuilder · Hardware loop (2611.23855, B), EngineTailor (2611.37129, B), ∇PO (2611.39503, B), HardwareRSI (2611.39816, B), Pixel Code Policy (2611.40331, B), Mixture of Policies · BEHAVIOR (2612.00939, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), NablaEngine (2612.14423, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), LAW (2612.45610, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), GRID · Auto Engineering (grid-auto-engineering, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), Steel (steel, B), TensorOrbit (tensororbit, B), USD Content Agents (usd-content-agents, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C), Eric Li · Pantheon (pantheon-simulation-demos, C)
- **ActMirror** (2612.48047) · 复评 2610.04432, 2611.41005, 2612.33436, crobotia-has　把手部姿态与物体运动分开保存，不同机器人可以沿用同一段物体轨迹，分别设计抓法。 TwinScaler 有真机策略消融，保留 A。ActMirror 补充场景与运动分开复用的证据。 Crobotia 仍限短窗录像对照，保留 B。ActMirror 重用物体轨迹训练仿真策略，未测试实测材质。 Video2World 双向交换动作和场景，保留 A。ActMirror 展示挑选几何与路径的正例，前者另有交叉失败率。 ActMirror 从人类录像迁移物体路径。Demo2Eval 用真机试验核对策略。
  - 补查线索　RoboSimReady (2612.00957, S), YUBI-Real2Sim (2610.17521, A), RoboCodeVerse (2612.10470, A), VibeArena (2612.32424, A), PhysTwin (2503.17973, B), PhysWorld (2510.21447, B), Soft-body Real2Sim-Eval (2511.04665, B), RGBench (2511.06434, B), SIMPACT (2512.05955, B), Active Real2Sim BT (2601.08454, B), EMPM (2601.17251, B), SceneSmith (2602.09153, B), CLASH (2602.18707, B), Vid2Sid (2602.19359, B), MonoPhysics (2605.30320, B), RigPI (2606.25212, B), ABC-Sim (2606.27375, B), SimFoundry · NVIDIA (2606.28276, B), BIFROST (2607.01410, B), SILO (2607.04616, B), Agentic Real2Sim (2607.19190, B), GS-Agent (2607.21522, B), Video2DoorTraversal (2608.20251, B), Track, Articulate, Act (2609.19119, B), ForceTwin (2609.21751, B), DiagGen (2609.23103, B), Touch2Robot (2609.24660, B), H2RBench (2609.24778, B), VPTwin (2609.33104, B), Simify (2609.33982, B), F4R (2609.35575, B), CoDimRecon (2609.36024, B), PneuTac (2609.38418, B), YAM reconstruction study (2610.00731, B), LiteReality-Agent (2610.01863, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), Same Action, Different Outcome (2610.10801, B), USDCraft (2610.11322, B), Artisan (2610.13947, B), Code2Worlds-2 (2610.17651, B), EgoMatrix (2610.18822, B), RoboSimStudio (2610.18835, B), SceneRig (2610.28585, B), WorldMirror (2610.31834, B), AuRA (2610.34452, B), PhysVLMM (2610.40539, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), TouchTwin (2611.17619, B), TelePhysica (2611.18078, B), Ego2Sim2Humanoid (2611.19196, B), HermiteTwin (2611.27282, B), RoboUniverse-10K (2611.31002, B), Real2Worlds2Real (2611.31098, B), RESET (2611.31894, B), CodeHOI (2611.31976, B), Real2SimLab (2611.34849, B), PhysReader (2611.34894, B), BioAgent-World (2611.38930, B), Code2RSI (2611.40749, B), PhysMap (2612.01495, B), AP-SysID (2612.07122, B), Harness4D (2612.08678, B), EMBODY (2612.10702, B), SimNet++ (2612.13621, B), DemoEvo (2612.19550, B), CAESR-Bench (2612.19738, B), LatteSim (2612.20274, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Narcissus (2612.26114, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), Memento (2612.29875, B), ExecWorld (2612.31059, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), Raiden (2612.36361, B), From Parts to Sim (2612.39800, B), Virtual Hand (2612.40013, B), LitchiCore (2612.40699, B), MoRA-World (2612.40964, B), 3DProgramWorld (2612.41623, B), WareVerse (2612.41737, B), TACER (2612.42928, B), FARVLA (2612.43532, B), ABot-Sim 0 (2612.45318, B), SO-101 twin audit (2612.45470, B), Sim2SimBench (2612.45572, B), Failure-Driven Flywheel (2612.46009, B), RS2R · Human2Sim (human2sim-persim, B), LabReplica (labreplica, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Moonlake · Policy scaling (moonlake-scaling, B), Real2Sim Benchmark v1 (real2sim-benchmark-v1, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), BoxTwin (2607.17132, C), LLScenes (2612.34577, C)
- **MixWorld** (2612.47093) · 复评 2612.26425　评价混合数据时，也要检查用预测结果选择策略是否可靠。 TwinTrial 逐局核对判定，保留 S。MixWorld 更换训练数据配比后比较策略总分。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), INVAR (2612.23888, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Invariance Co-training (2512.05230, B), AnyTask (2512.17853, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), SimDist (2603.15759, B), ExpertGen (2603.15956, B), MolmoB0T (2603.16861, B), Scaling VLA RL (2603.18532, B), Sim–real co-training (2604.13645, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), PAIR-VLA (2605.13105, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), CAIP (2606.17256, B), VLK (2606.30645, B), SIEVE (2607.06442, B), EmbodiedGen V2 (2607.07459, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ReShoot (2609.19661, B), AnyViewDex (2609.20107, B), SynthDemo-RL (2609.21650, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), Skill-Space Shooting (2609.38178, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), DexForge (2610.06331, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), TILDE · AutoDAgger (2610.25376, B), CTR (2610.26507, B), ∇Mimic (2610.41654, B), GUILD (2611.05368, B), UniLatent (2611.10061, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), RoboCoEvo (2611.19081, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), Drift (2611.31588, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), SimScale (2611.41502, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Toccata (2612.06199, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Twin-DAgger (2612.33920, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), ManyWorlds (2612.43752, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), Gripper cut audit (2612.46019, B), CGPL (2612.46251, B), WoRV-0 (2612.47164, B), DexTutor (dextutor-study, B), EVA-RUA (eva-rua, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SimDAgger (simdagger, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **SOLVER** (2612.46774) · 复评 2612.16706, 2612.36489　改变合并经验时的任务组合，失败信号的作用也可能变化。 ALTER 在新布局改写适配器。SOLVER 检查从哪一步惩罚失败，并保留相对初始模型的退步。 SOLVER 修改失败后的梯度，复验修复更换训练记录，比较条件不同。
  - 补查线索　PRIME (2612.33800, S), World-model RL (2612.35592, S), PEAR (2611.18562, A), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), RUA-R1 (2612.41437, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), GoodRUA (2612.44628, B), RoboX (2612.46910, B), Fast-RUA · 9B retraining (fast-rua-9b-exam, B), Stable grasp curriculum (grasp-recovery-curriculum, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Sim-RUA (sim-rua, B), Simple-RUA (simple-rua-rupo, B), He Zhu · 4B RUA (zhu-rua-4b, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **HY-VLA-Geo** (2612.47340) · 复评 2612.23888, 2612.36489　把相机对齐和策略改动拆开比较，避免把整套增益归给最后一个模块。 INVAR 以配对预训练和真机对照保留 A。HY-VLA-Geo 补充连续修改后的仿真配对检验。 配平初态可以定位训练改动，仍需另测替换轨迹的选择。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Invariance Co-training (2512.05230, B), AnyTask (2512.17853, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), SimDist (2603.15759, B), ExpertGen (2603.15956, B), MolmoB0T (2603.16861, B), Scaling VLA RL (2603.18532, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), PAIR-VLA (2605.13105, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), CAIP (2606.17256, B), VLK (2606.30645, B), SIEVE (2607.06442, B), EmbodiedGen V2 (2607.07459, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ReShoot (2609.19661, B), AnyViewDex (2609.20107, B), SynthDemo-RL (2609.21650, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), Skill-Space Shooting (2609.38178, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), DexForge (2610.06331, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), TILDE · AutoDAgger (2610.25376, B), CTR (2610.26507, B), ∇Mimic (2610.41654, B), GUILD (2611.05368, B), UniLatent (2611.10061, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), RoboCoEvo (2611.19081, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), Drift (2611.31588, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), SimScale (2611.41502, B), ORCAs (2612.00846, B), Kairos 3.2 (2612.00978, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Toccata (2612.06199, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Twin-DAgger (2612.33920, B), Project MoMaInf (2612.35350, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), ManyWorlds (2612.43752, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), Gripper cut audit (2612.46019, B), CGPL (2612.46251, B), WoRV-0 (2612.47164, B), DexTutor (dextutor-study, B), EVA-RUA (eva-rua, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SimDAgger (simdagger, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Visual Thought (2612.19032, C), Offline observability diagnostics (2612.19325, C)
- **Rocade** (2612.47940) · 复评 2611.32233　推理服务满足时限后，还要看指令生效时场景是否已改变。 RoboClock 按任务截止时间评测，保留 A。Rocade 补充了延迟随负载变化的测量。
  - 补查线索　RUABench (2612.25287, S), ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), Prefetch-ReGround (2612.41960, B), LazyRUA (2612.42814, B), Dive2Sky (2612.42826, B), ChunkResume (2612.46317, B), DuoRUA (2612.46803, B), ActAhead (actahead, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), Galbot-RUA (galbot-rua, B), GlideRUA (gliderua-study, B), LiveRUA · Drift tracking (liverua-drift-a100, B), JevStream-RUA (mosi-spoken-corrections, B), Native-RUA · RoboDojo clocks (native-rua-robodojo-clock, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RoboDive v4 (robodive-v4, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **SPARTA** (sparta-magenta) · 复评 2612.06021, 2612.15470, 2612.27229, 2612.33800　可重复的交互也是调度单位。当前全败的任务，可以在其他任务训练后再探测。 Phycoder 使用当前画面和回执。SPARTA 保留 Python 会话并按成功分布调度。 保留 PRIME 的 S。它固定训练步数比较仿真环境数量，SPARTA 未单独消融自适应采样。 Cardea 固定初态和模型噪声后筛选门控训练池。SPARTA 的动态分配作用于代码推理训练。 保留 Fast-RUA 的同框架硬件基座对照。SPARTA 报告五项真机任务但不含这种消融。
  - 补查线索　World-model RL (2612.35592, S), PEAR (2611.18562, A), Cléo (2612.07934, A), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), RUA-R1 (2612.41437, A), CaP-X (2603.22435, B), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), RATs (2606.19419, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), GoodRUA (2612.44628, B), RoboX (2612.46910, B), Fast-RUA · 9B retraining (fast-rua-9b-exam, B), Stable grasp curriculum (grasp-recovery-curriculum, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Sim-RUA (sim-rua, B), Simple-RUA (simple-rua-rupo, B), He Zhu · 4B RUA (zhu-rua-4b, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **Contrapt** (contrapt) · 复评 2612.00957, 2612.30328　产线题要求六件工件各自通过冲压后才能验收最终分拣。绘图题要求断开电机后无法达标。验收既能检查结果，也能核对结果是否由所设计的机构驱动。 RDUA 按给定预算对比模块化机械臂和固定机械臂。Contrapt 扩展到混合机构与驱动程序，单次尝试没有分离反复修改设计的贡献。 Contrapt 给出机器和结果，判定器未做独立故障敏感性验证。保留 RoboSimReady 的 S。
  - 补查线索　EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Real2Gym (2609.37089, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), SceneAgent (2610.34745, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), Alloy (2611.16312, B), ACE-CaP-0 (2611.16872, B), RoboBuilder · Hardware loop (2611.23855, B), EngineTailor (2611.37129, B), ∇PO (2611.39503, B), HardwareRSI (2611.39816, B), Pixel Code Policy (2611.40331, B), Mixture of Policies · BEHAVIOR (2612.00939, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), NablaEngine (2612.14423, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), LAW (2612.45610, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), GRID · Auto Engineering (grid-auto-engineering, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), Steel (steel, B), TensorOrbit (tensororbit, B), USD Content Agents (usd-content-agents, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C), Eric Li · Pantheon (pantheon-simulation-demos, C)
- **RUA CrossBench** (rua-crossbench) · 复评 rua-factorybench　先看新功能有没有改变实际动作。另一次 Qwen3-1.7B 的 Spatial 复测中，九个新增抓点有七个进入比较，实际执行零个。两版都只通过十项中的任务 0。 FactoryBench 检查卡住后智能体实际做了什么。CrossBench 追踪局部恢复何时有资格写入供后续检索。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies · Withdrawn (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboLab (2604.09860, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), Factory packaging (2605.27461, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), REVERSAL-BENCH (2609.17745, B), HALTER (2609.19413, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), Bundled Contact Gradients (2609.30951, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LABIT (2610.16398, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), WAM search audit (2610.41970, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Look Ahead (2611.10769, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), World Before Pixels (2612.37228, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), BAAI REAL (2612.46224, B), RoSTA-0.1 (2612.46256, B), DriveSys² (2612.46665, B), Selection Regret (2612.47170, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Atlas at HMGMA (boston-atlas-hmgma, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DexRetargetBench (dexretargetbench, B), DM1-Flash (dm1-flash, B), DM1-Flash · RoboLab audit (dm1-robolab-verdict, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), LetThereBeSims (let-there-be-sims, B), Moonlake 3D Agent (moonlake-3d-agent, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Fast-RUA · Paired LIBERO** (fast-rua-27b-pairs) · 复评 2612.06021, fast-rua-9b-exam, rua-leaderboard-libero　按编号配对能同时看出得失，还应另查起点有无参与训练。 原 Fast-RUA 含真机任务。配对复查限定在一套仿真协议中。 既有榜单复算保留。新增对照核对同一系列两个检查点的样本编号和训练配置。 9B 记录测重训复现，27B 配对测相同起点结果。两个规模和协议各自保留。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies · Withdrawn (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboLab (2604.09860, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), Factory packaging (2605.27461, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), REVERSAL-BENCH (2609.17745, B), HALTER (2609.19413, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), Bundled Contact Gradients (2609.30951, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LABIT (2610.16398, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), WAM search audit (2610.41970, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Look Ahead (2611.10769, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), World Before Pixels (2612.37228, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), BAAI REAL (2612.46224, B), RoSTA-0.1 (2612.46256, B), DriveSys² (2612.46665, B), Selection Regret (2612.47170, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Atlas at HMGMA (boston-atlas-hmgma, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DexRetargetBench (dexretargetbench, B), DM1-Flash (dm1-flash, B), DM1-Flash · RoboLab audit (dm1-robolab-verdict, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), LetThereBeSims (let-there-be-sims, B), Moonlake 3D Agent (moonlake-3d-agent, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **COHERE** (2612.27471) · 复评 2606.19980, 2607.00272, 2612.06958, 2612.27471, 2612.43622　练习结束后用新会话复测，可以检验跨会话传递的能力。移除高层规划器后多出的 13 次失败中有 10 次来自长程任务。 ENPIRE 先人工校准复位和判分，再扩大真机并行规模。COHERE 由智能体执行复位，再测试冻结库能传递哪些能力。 新版增加冻结技能库后另开会话的真机复测，保留 A，原有按任务计数不能作逐局基线。 ASPIRE 的冻结后新任务协议保留 S。COHERE 的 12/50 是本工作站条件下的对照，不能替代原实验。 Genie 独立验证完成检测器。冻结技能库的成功率无法测出误判频率。 SAGE 保留松手后的真实读数，技能库任务总分没有这项量测。
  - 补查线索　EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Real2Gym (2609.37089, B), OpenRUA (2610.02459, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), EmbodiedEvo (2610.18867, B), RAX (2610.22496, B), Compile Once, Run Cheap (2610.25114, B), SceneAgent (2610.34745, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), Alloy (2611.16312, B), ACE-CaP-0 (2611.16872, B), RoboBuilder · Hardware loop (2611.23855, B), EngineTailor (2611.37129, B), ∇PO (2611.39503, B), HardwareRSI (2611.39816, B), Pixel Code Policy (2611.40331, B), Mixture of Policies · BEHAVIOR (2612.00939, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), NablaEngine (2612.14423, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), LabWM (2612.43759, B), LAW (2612.45610, B), SchemaRUA (2612.45878, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), GRID · Auto Engineering (grid-auto-engineering, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), Steel (steel, B), TensorOrbit (tensororbit, B), USD Content Agents (usd-content-agents, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C), Eric Li · Pantheon (pantheon-simulation-demos, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **Demonstration repair** (2612.36489) · 复评 2610.02339, 2612.06252, 2612.08489, 2612.10781, 2612.29411, 2612.32777, 2612.36489, 2612.38887, push2d-quality　固定标记摆位和来源规则，才能区分改换示范和复验候选各自带来的收益。 Agentic Data Curation 同时改变教师程序、数据和训练。新版对照单独检验了筛选替代示范的步骤。 新增十种子对照隔离同摆位的替代轨迹选择，保留 B，仍限单个仿真任务。 固定合成连接数和固定替换摆位解决两种预算混淆。 回放一致性仍需在扰动后检验。新对照只测一种任务。 延长验收时间可能改变成功标签。选择替代轨迹没有检验期限敏感性。 FOCUS 保留 S，直接比较数据的可学习性且覆盖真机。新修复对照限于仿真。 保留 A。六项真机等量训练对照仍独立于单一摆位修复任务。 连接器恢复数据有独立的故障分组。复验替代轨迹未按该分组拆分。 Push2D 直接改变示范质量。新增对照改的是轨迹选择。
  - 补查线索　StED (2612.12927, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), INVAR (2612.23888, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Invariance Co-training (2512.05230, B), AnyTask (2512.17853, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), SimDist (2603.15759, B), ExpertGen (2603.15956, B), MolmoB0T (2603.16861, B), Scaling VLA RL (2603.18532, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), PAIR-VLA (2605.13105, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), CAIP (2606.17256, B), VLK (2606.30645, B), SIEVE (2607.06442, B), EmbodiedGen V2 (2607.07459, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ReShoot (2609.19661, B), AnyViewDex (2609.20107, B), SynthDemo-RL (2609.21650, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), Skill-Space Shooting (2609.38178, B), ECT (2609.39971, B), DexForge (2610.06331, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), TILDE · AutoDAgger (2610.25376, B), CTR (2610.26507, B), ∇Mimic (2610.41654, B), GUILD (2611.05368, B), UniLatent (2611.10061, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), RoboCoEvo (2611.19081, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), Drift (2611.31588, B), RESET (2611.31894, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), SimScale (2611.41502, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Toccata (2612.06199, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Twin-DAgger (2612.33920, B), Project MoMaInf (2612.35350, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), ManyWorlds (2612.43752, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), Gripper cut audit (2612.46019, B), CGPL (2612.46251, B), WoRV-0 (2612.47164, B), DexTutor (dextutor-study, B), EVA-RUA (eva-rua, B), Goal4Manip (goal4manip-r2, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SimDAgger (simdagger, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **LoopRUA · PhyRC** (looprua-phyrc) · 复评 2609.31760, 2610.12424, 2611.33144, 2612.07080, 2612.40243, looprua-phyrc　回放可低成本筛查程序修改。另用全新布局复位，才能从头检查整局结果。 123 轮实验统计长任务能否进入后续阶段。LoopRUA 追踪初筛看好却在全新布局整局失败的修改。 新版补充项目来源并删去参赛队数。冻结后重跑的结论不变，保留 B。 RoboRSI 仍有 600 对起点的组合技能证据，队伍总数更正与它无关。 探索后去掉组件的消融不依赖 PhyRC 参赛队数。 插入程序交错复验和穿衣程序全程复验互补。 OCE 处理工单条件变化，LoopRUA 处理新布局，更新不改变这一区别。
  - 补查线索　RUABench (2612.25287, S), EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), AMP1 (2611.09892, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), PyRUA-Coder 1.0 (2612.17172, A), COHERE (2612.27471, A), LOGIC (2612.30258, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), EmbodiedSWE (2609.27308, B), FIND (2609.32069, B), Real2Gym (2609.37089, B), OpenRUA (2610.02459, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), RAX (2610.22496, B), Compile Once, Run Cheap (2610.25114, B), SceneAgent (2610.34745, B), RoboAuto (2610.36533, B), CaPtain (2610.40799, B), SketchMate (2610.41844, B), Code-as-Policy retry study (2611.06863, B), Alloy (2611.16312, B), ACE-CaP-0 (2611.16872, B), RoboBuilder · Hardware loop (2611.23855, B), EngineTailor (2611.37129, B), ∇PO (2611.39503, B), HardwareRSI (2611.39816, B), Pixel Code Policy (2611.40331, B), Mixture of Policies · BEHAVIOR (2612.00939, B), GigaEvo (2612.02290, B), Anydev-Auto (2612.10445, B), Robota-RSI (2612.13193, B), NablaEngine (2612.14423, B), SpecRUA (2612.14929, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), GrimoDex (2612.28344, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), LAW (2612.45610, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), GRID · Auto Engineering (grid-auto-engineering, B), Leap OS Preview (leap-os, B), RUA-Arena (rua-arena, B), Steel (steel, B), TensorOrbit (tensororbit, B), USD Content Agents (usd-content-agents, B), RHO (2606.16458, C), COAP (2610.12369, C), Self-Building Labs (2610.23826, C), Uni-Robot-Agent (2611.01560, C), Physical-world testing (2611.22291, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C), Eric Li · Pantheon (pantheon-simulation-demos, C)
- **AgenDexGrasp** (2612.37328) · 复评 2611.41846, 2612.31577, 2612.37328　抓取程序跨手臂迁移要单列额外适配试验，其他操作仍依赖各自程序。 Harness² 逐段替换技能检验交接。AgenDexGrasp 更换手和机械臂，并分开报告适配试验。 作者排序变化，构型留出对照未变，保留 B。 CORES 从机械臂分布采样，和换手换臂的实测协议不同。
  - 补查线索　EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), AGenCode (2612.20951, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Real2Gym (2609.37089, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), SceneAgent (2610.34745, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), Skills and curriculum (2611.09030, B), Alloy (2611.16312, B), ACE-CaP-0 (2611.16872, B), RoboBuilder · Hardware loop (2611.23855, B), EngineTailor (2611.37129, B), ∇PO (2611.39503, B), HardwareRSI (2611.39816, B), Pixel Code Policy (2611.40331, B), Mixture of Policies · BEHAVIOR (2612.00939, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), DexRUA-Zero (2612.10606, B), NablaEngine (2612.14423, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), GrimoDex (2612.28344, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), LAW (2612.45610, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), GRID · Auto Engineering (grid-auto-engineering, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), Steel (steel, B), TensorOrbit (tensororbit, B), USD Content Agents (usd-content-agents, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C), Eric Li · Pantheon (pantheon-simulation-demos, C)
- **SCTC** (2612.40577) · 复评 2607.05369, 2612.40577, 2612.40783, 2612.41035　分开改变外观和动力学，能检查智能体修程序时哪些模块可以保持不动。评测端保留仿真真值，程序根据图像在本地执行。 GaP 在全新实例上验证修改。SCTC 改变输入或动力学后限制能修改的程序模块。 新版正文与表格对照未变。仍优先读限定修改范围的对照，保留 A。 Obs2Act 同时更新感知和记忆，SCTC 的模块干预仍独立。 相机旋转的专项对照独立于模块修改范围。
  - 补查线索　AGenCode (2612.20951, A), LOGIC (2612.30258, A), Robotic Programmer (2501.04268, B), CaP-X (2603.22435, B), RACaP (2609.29394, B), Coding agents for TAMP (2609.30233, B), EvoMisty (2611.31341, B), Auto-Insert (2612.22108, B), PokeBot (2612.25144, B), LLM²RBTP (2612.26157, B), Native-RUA (2612.28879, B), TempoPlan (2612.36513, B), Manicraft (2612.41040, B), PLanAR (2602.01662, C), Act-Observe-Rewrite (2603.04466, C), RHO (2606.16458, C), VLCP (2608.16978, C), COAP (2610.12369, C), Flip Anything (2611.11941, C), CaAP (2611.40563, C), Prompt2Fly (2612.15907, C), Bimanual costs (2612.18632, C), Deployed code (2612.26639, C)
- **World-model RL** (2612.35592) · 复评 2612.32619, 2612.33800, 2612.34257, 2612.35592, 2612.36361　智能体从视频构造练习任务，世界模型内训练改善真机表现，扩量时需逐项查回退。 新版本只补充致谢和日期。表 6 的硬件任务面板未变，保留 S。 同等训练步数的气垫球对局补充跨任务真机汇总。 PRIME 单独改变训练环境数量，保留 S。新版致谢不影响该对照。 Saros 仍是视频分数和训练效果排序不同的反例。 Raiden 核验不同系统的选型，和放大训练规模的干预互补。
  - 补查线索　PEAR (2611.18562, A), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), RUA-R1 (2612.41437, A), Hi Robot (2502.19417, B), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), Astra trials (2609.24170, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), GoodRUA (2612.44628, B), RoboX (2612.46910, B), Fast-RUA · 9B retraining (fast-rua-9b-exam, B), Stable grasp curriculum (grasp-recovery-curriculum, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Sim-RUA (sim-rua, B), Simple-RUA (simple-rua-rupo, B), He Zhu · 4B RUA (zhu-rua-4b, B), JustRUA (2611.16009, C), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **Demo2Eval** (2612.33436) · 复评 2511.04665, 2609.03276, 2609.27449, 2610.11322, 2611.15020, 2612.13613, 2612.15479, 2612.18240, 2612.31059, 2612.32909, 2612.33436, asyncrobosim, robodeploy-0　异步仿真只纠正一项任务的两策略排序，值得校准时钟，尚难据此选用智能体。 补充每组实测与仿真的次数和 ManiMux，原有异步评测对照不变。 Demo2Eval 明确了每组独立抽样次数。AsyncRoboSim 仍优先用于比较同任务多个策略的真机排序。 软体回放关注逐例误判。补充评测次数没有改变时间对照。 回放验收最多重试八次，不能按独立部署次数比较。 关节驱动器标定仍需独立于同步与异步差异检验。 固定网格的美术处理对照不涉及异步运行。 跨本体标定前后对照不受 YAM 的次数说明影响。 硬件在环改变控制频率并配对起点。YAM 汇总的是独立试验。 多场景评测补充两种策略下的时钟对照。 穷举快照中的可选动作与整局异步评测分别保留。 执行反馈改场景，Demo2Eval 改时间模型，两者分开验收。 保留 A。训练时暂停采示范与部署评测时暂停的作用不同。 智能体任务的异步复测仍独立于 YAM 的策略对照。
  - 补查线索　RUABench (2612.25287, S), ReSteer (2603.17300, A), RoboClock (2611.32233, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), SimFoundry · NVIDIA (2606.28276, B), Embodied.cpp (2607.02501, B), RoboDojo (2607.04434, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), Agentic Real2Sim (2607.19190, B), ReflexBench (2608.14379, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), Agentic RSR (2610.10479, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), WorldMirror (2610.31834, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), Prefetch-ReGround (2612.41960, B), LazyRUA (2612.42814, B), Dive2Sky (2612.42826, B), ChunkResume (2612.46317, B), DuoRUA (2612.46803, B), ActAhead (actahead, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), Galbot-RUA (galbot-rua, B), GlideRUA (gliderua-study, B), LiveRUA · Drift tracking (liverua-drift-a100, B), JevStream-RUA (mosi-spoken-corrections, B), Native-RUA · RoboDojo clocks (native-rua-robodojo-clock, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RoboDive v4 (robodive-v4, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **DM1-Flash** (dm1-flash) · 复评 2612.43096, dm1-flash, dm1-robolab-verdict, orasim, rua-leaderboard-robodojo, s2ctrl, versal　最有解释力的对照是固定模型切换推理模式。真机横评中 Skydive 通过键盘控制，Skydive 与 GPT-6.3 Astra 的终止条件也不同，系统排名无法单独解释推理的作用。 提取的正文与表格一致，统一任务面板和接口限制未变。 换观测输入和开关显式思考需要分开测。 保留 1,200 局公开记录复核。它与原文 178 项真机任务互不替代。 RoboTwin 场景变化没有复验显式推理的真机差异。 两份提交起点不完全相同的发现仍成立。 保留 A。冻结控制器后改变预览时机，和开启推理是不同干预。 Versal 检验调用策略的价值。DM1 的对照保持同一模型。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies · Withdrawn (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboLab (2604.09860, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), Factory packaging (2605.27461, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), REVERSAL-BENCH (2609.17745, B), HALTER (2609.19413, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), Bundled Contact Gradients (2609.30951, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LABIT (2610.16398, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), WAM search audit (2610.41970, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Look Ahead (2611.10769, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), World Before Pixels (2612.37228, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), BAAI REAL (2612.46224, B), RoSTA-0.1 (2612.46256, B), DriveSys² (2612.46665, B), Selection Regret (2612.47170, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Atlas at HMGMA (boston-atlas-hmgma, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DexRetargetBench (dexretargetbench, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), LetThereBeSims (let-there-be-sims, B), Moonlake 3D Agent (moonlake-3d-agent, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Hidden force regimes** (2612.32913) · 复评 2607.27261, 2610.32093, 2612.32913, 2612.38887　外观看起来相同的接触任务，示范的负载覆盖可能决定能否迁移。 提取的正文与表格一致。两条示范的干预仍只覆盖拔塞，保留 B。 覆盖明显漂移与覆盖隐藏阻力是两种不同的采样依据。 保留 A。多样性目标有等量真机对照，换阻力仍是小样本补充。 连接器恢复和拔塞阻力分别影响不同阶段，均维持 B。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), INVAR (2612.23888, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Invariance Co-training (2512.05230, B), AnyTask (2512.17853, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), SimDist (2603.15759, B), ExpertGen (2603.15956, B), MolmoB0T (2603.16861, B), Scaling VLA RL (2603.18532, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), PAIR-VLA (2605.13105, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), CAIP (2606.17256, B), VLK (2606.30645, B), SIEVE (2607.06442, B), EmbodiedGen V2 (2607.07459, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ReShoot (2609.19661, B), AnyViewDex (2609.20107, B), SynthDemo-RL (2609.21650, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), Skill-Space Shooting (2609.38178, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), DexForge (2610.06331, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), TILDE · AutoDAgger (2610.25376, B), CTR (2610.26507, B), ∇Mimic (2610.41654, B), GUILD (2611.05368, B), UniLatent (2611.10061, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), RoboCoEvo (2611.19081, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), Drift (2611.31588, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), SimScale (2611.41502, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Toccata (2612.06199, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Twin-DAgger (2612.33920, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), ManyWorlds (2612.43752, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), Gripper cut audit (2612.46019, B), CGPL (2612.46251, B), WoRV-0 (2612.47164, B), DexTutor (dextutor-study, B), EVA-RUA (eva-rua, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SimDAgger (simdagger, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **RoboQuiz 1.0** (2612.25717) · 复评 2611.34778, 2612.25717　三款执行模型共同参与接口开发，冻结后在新任务上都有收益，接口可独立验收。 新版本保留三种执行器和未见任务对照，尚无更大规模复验。 保留 S。大规模接口组合评测仍有别于五项留出任务的修订。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies · Withdrawn (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboLab (2604.09860, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), Factory packaging (2605.27461, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), REVERSAL-BENCH (2609.17745, B), HALTER (2609.19413, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), Bundled Contact Gradients (2609.30951, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), PyRUA-Lean (2610.01939, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LABIT (2610.16398, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), WAM search audit (2610.41970, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Look Ahead (2611.10769, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), World Before Pixels (2612.37228, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), BAAI REAL (2612.46224, B), RoSTA-0.1 (2612.46256, B), DriveSys² (2612.46665, B), Selection Regret (2612.47170, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Atlas at HMGMA (boston-atlas-hmgma, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DexRetargetBench (dexretargetbench, B), DM1-Flash (dm1-flash, B), DM1-Flash · RoboLab audit (dm1-robolab-verdict, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), LetThereBeSims (let-there-be-sims, B), Moonlake 3D Agent (moonlake-3d-agent, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **SKIM** (2612.39037) · 复评 2612.23105, 2612.34071, 2612.39037　跨套件成功数变化相反，只统计共同成功回合会漏掉高成本失败。 题名与正文改用 Robot-Use 表述，两个套件上的方向差异不变。 规划器误差驱动训练和运行时选上下文是不同干预。 CoSiT 核对真机动作段，SKIM 的开销比较限定在共同成功样本。
  - 补查线索　ASPIRE (2607.00272, S), RUABench (2612.25287, S), Hi Robot (2502.19417, B), Agentic Robot (2505.23450, B), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), Astra transfer (2609.38537, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), Who Improves the Robot? (2610.18842, B), The Bitter Lesson (2610.25287, B), Grid · Agentic Robotics (2611.18359, B), RoboAgentLab (2611.39431, B), LoEI (2612.05701, B), Agentic Policies (2612.06301, B), Think SteerACT Verify (2612.24688, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), MiniSkydive (2612.35593, B), Robo-Pi (2612.38661, B), RoboLumine · Robustness (robolumine-robustness, B), Robot autonomy review (2508.05294, C), ALRM (2601.19510, C), Agentic robot control (2602.13081, C), Embodied robot cognition (2603.03148, C), Robot middleware (2606.09416, C), VLA orchestration study (2606.10267, C), Harness VLA (2607.08448, C), Agent as Policy (2609.12541, C), Agent survey (2610.20442, C), PAPAV (2610.30108, C), Physical-world testing (2611.22291, C), Agent functions (2611.39572, C), EVA (2611.39809, C), Agentic embodiment survey (2611.40518, C), Long-horizon agent study (2612.01746, C), RSI survey (2612.06775, C)
- **XR-Harness** (2612.26417) · 复评 2610.23479, 2612.26417　v2 使用同一动作原语、标定 RGB、本体状态和指令回执，更换推理模型后有新的公开布局对照。 新版作者列表有变动，模型更换时的接口对照不变。 作者列表修订不改变中断并重观测与更换模型的区别。
  - 补查线索　X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), RUIBench (2611.31115, A), GroundedRUA (2612.41331, A), Hi Robot (2502.19417, B), FAEA (2601.20334, B), FineVLA (2605.27284, B), RoboDojo (2607.04434, B), Contract-grounded BTs (2607.12220, B), RoboHarness memory (2607.18060, B), ETA (2608.03924, B), Thea (2608.11246, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), RegenHarness (2609.27612, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), LEAP (2611.36564, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), HWM-0 (2612.24933, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), PreAct (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Agent2Body (2612.43096, B), ORA (2612.45193, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), Hypa (hy4-hypa, B), Pi-RUA (pi-rua, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), RoboWild · Prompt audit (robowild-prompts, B), SkydivetoLab · Paired trials (skydivetolab-report, B), VegaRUA (vegarua, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VLA orchestration study (2606.10267, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **StreamingRUA** (zenodo-25306657) · 复评 2612.08593, 2612.18240, zenodo-25306657　答案正确也会错过最后的可行动作。单独关掉接触，可以区分等待本身的价值和预测变准的价值。 正文与实验表一致，保留多轮时延和任务效果的对照。 保留多任务时钟对照，单独接物测试不代表跨任务结论。 快照穷举仍能检验可行动作。命令过晚是另一个失效点。
  - 补查线索　RUABench (2612.25287, S), ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), Prefetch-ReGround (2612.41960, B), LazyRUA (2612.42814, B), Dive2Sky (2612.42826, B), ChunkResume (2612.46317, B), DuoRUA (2612.46803, B), ActAhead (actahead, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), Galbot-RUA (galbot-rua, B), GlideRUA (gliderua-study, B), LiveRUA · Drift tracking (liverua-drift-a100, B), JevStream-RUA (mosi-spoken-corrections, B), Native-RUA · RoboDojo clocks (native-rua-robodojo-clock, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RoboDive v4 (robodive-v4, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **Hidden Solver Dependencies · Withdrawn** (2612.32182) · 复评 2604.23580, 2610.41857, 2612.09980, 2612.32182, 2612.35259, 2612.42551, steel　求解器敏感性仍需经过更正的独立实验检验。 作者因评测实验缺陷撤回论文。原数值只作历史记录，移出 A，调为 C。 PhysCodeBench 对照跨引擎专家断言，有独立原文可查。旧对照论文已撤回，不用其成功率支持判断。 RoboShadow 的按时间配对证据不依赖撤回的求解器对照，维持 B。 SimuGuard 用物理干预和无异常回放作对照，保留 S。其证据独立于已撤回的逆解实验。 保留 A。RoboNemesis 的独立测试者证据不依赖已撤回的逆解结论。 砌墙位置容差的实测独立保留。停止使用撤回论文的差值作对照。 Steel 的版本对照和检查逻辑仍可核查。撤回的论文不能量化迁移风险。
  - 补查线索　RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), AGenCode (2612.20951, A), ToyBlocks (2612.27334, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboLab (2604.09860, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), Factory packaging (2605.27461, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), REVERSAL-BENCH (2609.17745, B), HALTER (2609.19413, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), RAPID (2609.30249, B), Causeway (2609.30913, B), Bundled Contact Gradients (2609.30951, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), OpenRUA (2610.02459, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LABIT (2610.16398, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), WAM search audit (2610.41970, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Look Ahead (2611.10769, B), Genie Sim Benchmark (2611.15020, B), ACE-CaP-0 (2611.16872, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), RESET (2611.31894, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), Demo2Skill (2611.39453, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), BennuFork (2612.07080, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), World Before Pixels (2612.37228, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), BAAI REAL (2612.46224, B), RoSTA-0.1 (2612.46256, B), DriveSys² (2612.46665, B), Selection Regret (2612.47170, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Atlas at HMGMA (boston-atlas-hmgma, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DexRetargetBench (dexretargetbench, B), DM1-Flash (dm1-flash, B), DM1-Flash · RoboLab audit (dm1-robolab-verdict, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), LetThereBeSims (let-there-be-sims, B), Moonlake 3D Agent (moonlake-3d-agent, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), Deployed code (2612.26639, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **RUABench · GitHub** (github-rlinf-ruabench) · 复评 2612.25287　布局编号应与任务版本和碰撞配置一同保存。 RUABench 保留 S。单项复位修复需按版本重放，现有证据不足以改判整个时钟对照。
- **优先阅读复评** (@shortlist) · 复评 9 项研究　对照接管后学习、评测撤回对原结论的影响、冻结技能库和更新范围。Second Nature 进入 A，撤回的逆解实验降至 C。

## 候选判断

暂无。

## 已采纳的 S 和 A

### [ASPIRE](https://arxiv.org/html/2607.00272v2#A3.T8) · S · L2

仿真里反复调试程序，验过的技能能跨任务复用。值得把技能库当成训练产物评测。

- **练习经验何时能迁移到新任务或真机？** 冻结模型，测试时禁止调试，扩充技能库后成功率从 4.7% 升至 30.5%。这让跨任务积累本身成为可检验的研究目标，OpenSauce 则检验单项技能的迁移边界。 (对照 · OpenSauce)
- **原文证据** 冻结 Opus 4.6，把通过调试的修复整理成技能，来源任务从 0、25、50 增至 90 时，LIBERO-Pro Long 20 项各 50 个种子的零样本平均成功率由 4.7% 经 13.7%、21.5% 升至 30.5%。
- **对照** RAX (2610.22496)
- **边界** 测试时每项只写一次程序且不能再调试，迁移仍依赖已有机器人接口，魔方真机实验还需人复位。
- **证据位置** §§2.2–2.4, 3.5, 5, Tables 8–9
- **下一步** 固定调试预算，比较空库、已有技能库和仅保留历史记录。

### [RLE-Bench](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1) · S · L2

限时开发与隐藏扰动验收分开，可以量出 Agent 开发的策略对可见评测过拟合多少。

- **独立验收后哪些结果依然成立？** 开发限时四小时，两套基准的隐藏鲁棒性得分分别落后开发分 19 和 41 个百分点。评测对象应扩展到完整开发过程，并在提交后独立盲测。 (对照 · RoboNemesis)
- **原文证据** 限时四小时开发后把交付物送入独立隐藏验收环境，策略开发 36 个会话中 29 个优于首次自测，但隐藏扰动使 LIBERO 和 RoboTwin 正式分分别低于开发分 19、41 分。
- **对照** RSIJudge (2611.08318)
- **边界** 可反复练习的开放设计题差距在 5 分以内，评测隔离的影响随题型而异，仿真排名也未对齐真机。
- **证据位置** §§3.3, 4.3, 5, Fig. 5
- **下一步** 给不同开发者相同预算，比较最终交付版和开发期最佳版本。

### [RSIJudge](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1) · S · L2

同一批程序换用仍符合指令的判据，原有优势可能消失。公开判分规则会改变自演化的目标。

- **分数能反映任务是否真正完成吗？** 公开验收条件后，成功率看似从 27.8% 升至 51.6%。按指令本意重判同一批轨迹，排名却反转了。开发时公开哪套规则，会左右最终的方法选择。 (对照 · SimAudit)
- **原文证据** 固定执行模型、轮数和布局，RoboDojo 16 项各 20 个布局中，读过判据的技能库与只看成败的库按原规则成功 51.6% 和 27.8%，同批轨迹按指令重判后为 45.0% 和 47.2%。
- **对照** RLE-Bench (2609.34210)
- **边界** 替代规则由作者制定且只覆盖一个基准，需另设独立验收检验暴露规则带来的收益。
- **证据位置** §§3.1–3.4, 4.2, 5, Table 1, Fig. 5
- **下一步** 对同一条轨迹用隐藏规则与独立人工判断复评。

### [Embodied First Exam](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1) · S · L2

让 Agent 多试和给它真值是两种不同的评测权限，混用会改变对模型能力的判断。

- **哪些决策应由智能体自己做？** 391 项配对任务中，开放精确状态查询让得分从 28% 升至 45%，开放重置与快照则达到 53%。比较执行框架前，应先明确仿真器允许哪些重试操作。 (对照 · mini-RUA)
- **原文证据** 391 项配对仿真任务中，Astra 的受控基线为 28%，单加精确状态查询至 45%，单加无限重置和存取快照至 53%，两者并用至 68%。
- **对照** RLE-Bench (2609.34210)
- **边界** 补充试错权限比开放真值更有帮助，但重置和读档被合并，需等预算拆分并另测无回退部署。
- **证据位置** §§2.1, 3.2, Fig. 11(a), Appendix G, Table 5
- **下一步** 将复位、快照和额外尝试次数分别控制。

### [X-Harness](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1) · S · L2

同一模型换控制程序结构和干预时机就会改变结果，评测需要把模型与执行框架分开。

- **智能体该用什么接口？** 4,025 种配置中，频繁调用模型有助于难题，本地救援模型总体却落后于离线程序。比较机器人智能体时，模型和控制程序都应单独设为实验变量。 (对照 · RUIBench)
- **原文证据** 4,025 组配置共记录 489,380 次运行。逐子目标调用模型提高了困难任务恢复能力，但每回合约需十次查询。
- **对照** Astra baseline (2612.17522)
- **边界** 50 项任务中本地 35B 的在线补救总体不及离线程序，调用收益取决于模型。
- **证据位置** §3.2, §5.3, Fig. 8
- **下一步** 固定感知、时钟和预算，交叉替换模型与执行框架。

### [PCW](https://arxiv.org/pdf/2611.36808v1#page=8) · S · L2

用故障注入验证智能体编写的检查，再检测已达子目标失效并重做相关步骤。

- **智能体何时应该介入？** 在六项任务中破坏已确认的子目标，开启运行时预测让成功率从 14% 升到 29%。这说明评测智能体自编检查逻辑时，还应看它能否持续验证已完成的步骤。 (对照 · Smoke Before Fire)
- **原文证据** 六项 LIBERO-Pro 中，子目标确认后再被破坏，基线成功率 11%，同一套 PCW 程序关闭运行时预测为 14%，启用后为 29%。操作中扰动则由基线的 69% 升至 80%。
- **对照** 123 Rounds (2609.31760)
- **边界** 抽屉回弹到 0.055 米后要重新开抽屉并抓碗，回退靠重做子任务，多数确认后扰动仍未恢复。
- **证据位置** §§3.4, 4.3, Figs. 3–5, Table S4
- **下一步** 分别比较漏检、误报和最终恢复。

### [Agentic Data Curation](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1) · S · L2

当学生的失败能反过来驱动示范生成器改写时，数据质量可以用学习效果验收。

- **怎样用失败改进训练数据？** 在 11 项任务上，智能体把学生失败追溯到教师代码，反过来修改数据生成过程。与分支采样相比，它让学生的学习效果直接决定如何改生成器。训练也同步修改，无法单独归因。 (对照 · StED)
- **原文证据** 按教师程序节点定位学生首次偏离并反修程序、数据和训练，11 个单项各测 200 个留出场景，学生平均成功率从 31.3% 升至 98.0%，特权教师每项另测 500 个场景为 99.1%。
- **对照** ORCAs (2612.00846)
- **边界** 允许多次提交并查看留出成功率，亦可改训练时长和动作块，仍需盲测隔离数据修订本身的收益。
- **证据位置** §§3.2–3.4, 4.2, Tables 2–4, Fig. 4
- **下一步** 封存最终测试，再比较固定生成器和按学生反馈迭代。

### [StED](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1) · S · L2

同一状态分叉得到的失败与价值标签也能训练策略，值得重新衡量每个仿真步能产生多少有效监督。

- **怎样用失败改进训练数据？** 交互次数相同，独立采样得 63.33%，仅用成功分支得 71.82%，再加价值监督得 74.14%。保存仿真状态改变了同一交互预算下可以获得的训练信号。 (对照 · Agentic Data Curation)
- **原文证据** 在可恢复状态分叉采样并蒸馏动作价值，RoboTwin 十一项各 30 个留出场景的第二轮直接执行成功率为 74.14%，等交互独立采样仅 63.33%，只学树中成功轨迹为 71.82%。
- **对照** Code as DAgger (2612.10332)
- **边界** 真机六项由 69/180 到 104/180 比较的是完整方法与底座，仍需核算快照和分支搜索成本，分离其真机贡献。
- **证据位置** §§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6
- **下一步** 固定总成本，区分分叉、筛选成功和价值标签的作用。

### [RUABench](https://arxiv.org/html/2612.25287v2#S5.T2) · S · L2

v2 新增 GPT-6.3 Astra。与 6.2 相比，暂停时的子任务均分优势为 23.14 分，实时只剩 0.61 分。

- **仿真该复现哪个环节的时序？** 在 73 种配置中，推理时让物理继续推进，整程成功率从 28.86% 降至 1.64%。这个时钟选择会改变对整张智能体榜单的解读，影响超出单个策略。 (对照 · AsyncRoboSim)
- **原文证据** 统一 RPent 框架，73 个配置各 15 个固定布局。推理时从暂停物理切到实时运行，GPT-6.3 Astra 子任务均分从 46.59 降至 8.64，整任务成功率从 28.86% 降至 1.64%。
- **对照** RoboShadow (2612.09980)
- **边界** 同条件下 GPT-6.2 Astra 实时为 8.03 分、成功率 1.46%。Opus 每配置仅一个布局，不能按微小分差推断稳定排名。
- **证据位置** v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13
- **下一步** 配平布局和推理预算，分别测量观察延迟、指令生效时间与仿真失速。

### [EdgeRunner](https://arxiv.org/html/2612.29497v1#S4.T2) · S · L2

Agent 从起点和目标两端试写程序，依据失败记录决定哪里值得训练 RL，再生成训练起点和验收条件。仿真因此参与决定研发预算怎么花。

- **技能开发的哪些步骤值得交给智能体？** 同样限定 48 小时，三个种子下先探索再选择哪些阶段需要强化学习，改变了未见配置上的成绩。Harness² 进一步诊断训练后的交接。 (对照 · Harness²)
- **原文证据** 每种方法上限 48 小时，3 个种子、100 个未见配置。用 Opus 5.5 时，直接给 Agent 程序和 RL 工具两项成功率为 0% 和 42.3%，先探索再选训练段达到 83.7% 和 98.3%。
- **对照** Harness² (2611.41846)
- **边界** 只有两项任务。BoxBlock 比人工拆分耗时更长。真机 G1 用动捕，10 局中的部分完成记半分，0.90 与 0.80 是均分。
- **证据位置** §§IV-B–D, V-A–C, VI, Tables I–IV
- **下一步** 固定总算力和验收分布，比较程序探索、人工指定和直接选段各自节省的训练量及完整任务成功率。

### [PRIME](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1) · S · L2

让编程智能体编写任务生成器和成功判据。训练轮数相同时，增加环境种类能改善多轮代码策略在未见基准上的表现。

- **仿真如何影响模型学到的能力？** 固定更新轮数和每轮轨迹数，把程序环境从 32 种增到 512 种，两个基准的迁移都改善。环境设计由此成为训练决策。RUA-R1 解释了为何实际试错成本仍会不同。 (对照 · RUA-R1)
- **原文证据** 27B 模型在 32、128、512 个 MuJoCo 程序环境上各更新 100 次，每次采用 256 条轨迹。LIBERO 零样本成功率为 30.7%、41.5%、56.5%，RoboCasa 为 16.7%、30.2%、33.3%。
- **对照** PEAR (2611.18562)
- **边界** 训练剔除全成或全败的组，总试错成本未配平。两基准均放宽控制步数。环境经人工审核，未验证智能体能自主改进训练流程。
- **证据位置** §§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7
- **下一步** 固定总采样步数和算力，比较扩充环境种类与重复采样原有环境。

### [Litchi](https://arxiv.org/pdf/2612.38163v2#page=11) · S · L2

智能体可以扩充后续任务可用的物理模型。要求人工和模型共同确认渲染出的交互行为，改变了开发何时可以结束。

- **如何验证智能体生成的环境能支持下一项机器人实验？** 保留 S。Litchi 单独检验开放求解器扩展权限。Alloy 展示智能体调用现有引擎制作任务，Pantheon 尚未披露求解器编写分工。 (对照 · RoboSimReady)
- **原文证据** 每 25 项任务分一组，依次有 17、8、6 项引入新求解器。修订后的六任务比较中，仿真通过验收所需时间缩短 23.1%。三个冻结策略真机仍为柠檬 30/30、黄瓜 19/20、药盒 8/10。
- **对照** RoboSimReady (2612.00957)
- **边界** 任务按接入顺序排列。新计时实验取代原七任务节时 5.2% 的结果，任务选择和验收都变了。LitchiCore 报告的是同一次实验。
- **证据位置** v2 §6, Fig. 10, pp. 11–12. LitchiCore v2 §6.3 Table 3
- **下一步** 固定任务和仿真版本，改变开发者能否看到验收条件，再测试未见接触条件。

### [SimuGuard](https://arxiv.org/html/2610.41857v2#S4.SS3) · S · L3

同一物理异常既可能制造成功，也可能导致失败。局部干预、无异常对照和修复后重新闭环三组证据说明，评测平台需要能把物理误差与策略误差分开。

- **哪些仿真误差会改变判断？** 只改一处接触响应，回放中挽回了 21 次失败，也丢掉了 10 次成功。另一项修复让新闭环试验从 89/100 提高至 98/100。这套方法能把可疑结果追溯到仿真物理。 (对照 · TwinTrial)
- **原文证据** 复算五项 RoboTwin 任务中 LingBot-VA 的 59 条报警回放。仅对被弹出物体在异常前 100 毫秒至后 200 毫秒限速分离至 1 米每秒，挽回 21 局、损失 10 局，成功数从 216/260 变为 227/260。97 条未报警对照的判定均未变。另改碰撞检测阈值后，新跑闭环从 89/100 升至 98/100。
- **对照** Embodied Bench MuJoCo (embodied-bench-contact-audit)
- **边界** 回放在物理状态分歧后仍沿用录制动作。RoboDojo 人工复核 100 条报警，加权精确率仅 29.9%。碰撞阈值的成因只在 RoboTwin 上追溯过。
- **证据位置** v2 §§3.2–3.6, 4.2–4.6, Tables 5, 11, 15, 24–25, 35. narrow_episodes.csv body@1.0, narrow.csv rows 14 and 91, narrow_replay.py lines 151–255
- **下一步** 从重置开始回放，核对干预前的轨迹。保留未报警对照，再让策略重新闭环执行，分别统计挽回与损失。

### [RoboSimReady](https://arxiv.org/html/2612.00957v1#S6.SS1.p3.1) · S · L3

用加载、物理交互和机器人可操作性逐级验收生成场景，让 Real2Sim 质量可独立测量。

- **如何验证智能体生成的环境能支持下一项机器人实验？** 保留 S。RoboSimReady 先刻意破坏资产检验验收器，再测交互。SceneRig 补充逐次成败对照，不能单独说明检验器会漏掉什么。 (对照 · Litchi)
- **原文证据** 用成对的正常与损坏资产校验评测器，再逐级检查智能体重建场景，MuJoCo 与 Isaac Sim 中成功加载的公开房间有 67%–71% 的尝试能抵达目标，但开启操作仅成功 89/3,213。
- **对照** Narcissus (2612.26114)
- **边界** 脚本规划器和辅助安装影响通过率，需另测这些判据能否预测策略训练与真机迁移。
- **证据位置** §§3.1–3.3, 4.2–4.3, 6.1, 7, Fig. 5 · b435282 / workcell.py
- **下一步** 用相同资产重跑新旧探测，再核对机器人能否实际完成交互。

### [Smoke Before Fire](https://arxiv.org/html/2612.24820v3#S4.T3) · S · L3

加入未告警样本与同状态分支，可以让原策略完成恢复，并识别接管带来的损失。

- **智能体何时应该介入？** 在同一预算下统计全部 200 个起点，接管救回 12 局、损失 2 局，其中 4 局交还控制权后才完成。评判接管应看整批任务最终净增多少成功。 (对照 · AirDive)
- **原文证据** LIBERO-10 全部 10 项各 20 个初态，统一 520 步。首次报警后由 DeepSeek 接管，37 次介入挽回 12 次、损失 2 次，冻结 π₀.₅ 的 155/200 提至 165/200。挽回中 4 次由交还后的原策略完成。
- **对照** Fast monitoring (2612.26338)
- **边界** 等待模型时物理暂停。较 SAFE-MLP 高 3 个百分点，95% 区间为 −2 至 +8。v1 仅统计 4 项任务的 66 次报警，预算也不同。
- **证据位置** v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17
- **下一步** 保留全部初态和原始控制流，改为推理期间物理继续运行，再算净收益与恢复代价。

### [TwinTrial](https://arxiv.org/html/2612.26425v2#S4.T3) · S · L3

即使策略平均排名正确，仿真器如果拒绝多数真机成功动作，仍会误导调试。

- **哪些仿真误差会改变判断？** TwinTrial 在 419 个真机回合逐个检验判定，揭示大量漏判成功。AsyncRoboSim 主测策略排名，不能给出这种错误分解。 (对照 · AsyncRoboSim)
- **原文证据** Franka 七项任务、三种策略共 419 局，五个闭环评测器各与真机一致 199 至 219 局。Ego-100k 一致 219 局，漏掉 247 次成功中的 175 次，误收 172 次失败中的 25 次。真机同布局重复结果有 90/126 对一致。
- **对照** Narcissus (2612.26114)
- **边界** 真机重复比较来自 84 局，配对共享样本。世界模型和视频裁判共同影响结果。30 秒内成功 247 局，全程曾成功 278 局。
- **证据位置** v2 §§3.3, 4.1–4.2, Table 3, Code and Data Availability. Franka419 metadata and five closed-loop verdict files
- **下一步** 两边使用同一截止时间，比较各评测器会保留哪些控制修改，再用新真机起点验证。

### [FOCUS](https://arxiv.org/html/2612.29411v2#S5.F4) · S · L3

成功的示范里，学生能看出动作依据吗？FOCUS 检查补充视角或历史画面后，预测的动作分布会变多少。变化越大，当前观测越可能缺少关键线索。

- **学生能从哪些成功示范中学到东西？** 教师能成功，学生却可能看不到决策依据。六项任务同样保留 60%，历史帧筛选达到 68.67%，随机筛选仅 36.33%。数据验收因此需要从动作质量扩展到学生能否看见关键线索。 (对照 · Emelia)
- **原文证据** 在两项仿真和四项真机任务上微调 π₀.₅。全量训练的平均成功率为 44.83%。保留 60% 示范时，随机筛选为 36.33%，按额外视角筛选为 62.00%，按历史帧筛选为 68.67%。两种方法平均提升 20.5 个百分点。
- **对照** CodeMotion (2612.32134)
- **边界** 每种条件只训练一个策略。两路都看不到关键线索时，评分可能漏检。L3 核到作者公布的逐任务数据，未复现训练，也未验证智能体生成的示范。
- **证据位置** §§4.1–4.4, 5.1–5.5, Fig. 4b, §6, App. A.1–A.3. Project task plots, lines 1009–1059
- **下一步** 对智能体生成的同批示范，固定学生观测、训练预算和布局比例，对比随机筛选、按可观测性筛选和重生成，单列困难布局的成功率。

### [World-model RL](https://arxiv.org/pdf/2612.35592v3#page=30) · S · L3

智能体从视频构造练习任务，世界模型内训练改善真机表现，扩量时需逐项查回退。

- **增加训练环境后，真机表现如何？** 保留 S。PRIME 控制训练步数。该工作给出 228 个任务的真机面板，更新仅涉及日期和致谢。世界模型的逐次判定可信度另测。 (对照 · PRIME)
- **原文证据** 228 个真机任务每项 5 次。RL 前成功 474/1,140，训练 1,024 项后为 806/1,140。复算表 6，从 256 扩到 1,024 个训练任务时，65 项提高、122 项持平、41 项下降。
- **对照** PRIME (2612.33800)
- **边界** 每项训练任务的采样量固定，总采样量同步增长。每项真机测试重复相同初态。分层 Agent 的长程实验另测了四项任务。
- **证据位置** §§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36 and Fig. 6b
- **下一步** 固定总采样量，分别改变任务数与每题起点数，对退步项换布局复测。

### [RUA-RSI](https://arxiv.org/html/2612.43061v1#A7.T6) · S · L3

平衡任务数量后，可以把现场占用与准备成本分开。LIBERO 序列另测哪些代码能留到下次使用。

- **练习经验何时能迁移到新任务或真机？** ASPIRE 测修复库扩张后的迁移。RUA-RSI 还能比较 420 个双臂布局预演前后的成败及现场耗时，另用 540 个布局检验跨场景复用。 (对照 · ASPIRE)
- **原文证据** 420 对 RoboDojo 布局中，Opus 5.5 在线完成 111 局，预演后完成 147 局，新增 63 局、丢失 27 局。现场时间从 8.4 降至 6.3 分钟。另测 540 个 LIBERO 布局，从同一初始框架出发，跨任务传递可执行计划和建模方法使成功率从 83.9% 升至 86.7%。
- **对照** RUA-Arena (rua-arena)
- **边界** 双方现场时限均为 40 分钟。预演组在自建 MuJoCo 场景中另有最多 60 分钟。每项取双方都跑完的前十个布局。表 5 用的是较早的 285 局。
- **证据位置** Appendix G, first ten jointly completed layouts per task, Tables 4, 5, A2, A4 and A6
- **下一步** 分别对齐总时长和现场时长。调度前固定起点并计入未跑完的布局。

### [Zetta ζ](https://arxiv.org/html/2608.16590v1#S4.SS6.SSS0.Px2.p1.1) · A · L2

提高总吞吐也可能让单回合变慢，仿真调度必须同时报两种时间。

- **仿真该复现哪个环节的时序？** 固定模型后，并发从 32 翻倍到 64，吞吐只增约 7%，延迟却从 57 秒升到 95 秒。它分开衡量了训练容量与单局响应速度。 (对照 · OmniDive · Streaming)
- **原文证据** 用常驻环境和推理进程异步调度及动态合批，LIBERO Goal 八张 A100、并发 16 时，同检查点吞吐从每分钟 2.88 回合升至 22.09。
- **对照** DexScale (2612.04162)
- **边界** 并发从 32 到 64 只从 32.8 增至 35.1 回合每分钟，单回合延迟却从 57 秒升至 95 秒，且在线阶段无逐步大模型调用。
- **证据位置** §3.3, §4.6, Figs. 14–15
- **下一步** 在相同负载下测每小时有效回合及尾延迟。

### [123 Rounds](https://arxiv.org/pdf/2609.31760v1#page=18) · A · L2

局部修复通过后整任务仍失败，暴露出下游技能很少获得真实起点的问题。

- **哪些改进能保留到下一版？** 接受 57 次修改后，冰箱任务仍为 0/486。长期追踪发现后段技能很少获得可执行的练习起点。单独采样这些起点能否扭转结果，仍缺对照。 (对照 · TouchICL)
- **原文证据** 智能体按首个失败步骤修补技能并回放验收，123 轮共接纳 57 项修改，RoboCasa 冰箱任务仍为 0/486，三任务阶段 224 条冰箱轨迹中仅 2.7% 通过前四步。
- **对照** Robota-RSI (2612.13193)
- **边界** 单次长期运行揭示下游缺少练习机会，独立采样下游起点能否改善端到端表现仍需对照。
- **证据位置** §§2–3, 6–7, Figs. 1, 5, Table 5
- **下一步** 独立采样下游入口，检查能否改善整任务结果。

### [SimEX](https://arxiv.org/html/2609.38982v1#S3.SS3.p2.1) · A · L2

近似仿真也能筛选程序和操作方法，值得衡量它节省了多少真机试错。

- **练习经验何时能迁移到新任务或真机？** 用近似仿真回放真机失败来筛选补丁，在限次真机试错下检验三个任务，补上从预演到部署的证据，复位仍靠人工。 (对照 · RUA-RSI)
- **原文证据** 智能体在近似场景中探索技能，再从真机失败状态回放筛选补丁，YAM 收纳盘子、叠毛巾、扫码各给 5 次适应后，分别成功 10/10、8/10、8/10，重实现的 ENPIRE 合计 3/30。
- **对照** ENPIRE (2606.19980)
- **边界** 每类只选一项且由人复位，匹配真机尝试次数仍需另核仿真和模型成本。
- **证据位置** §§2.2–2.4, 3.1–3.3, Table 1
- **下一步** 给纯真机开发同等真机试次和时间，对照最终完成率。

### [Video2World](https://arxiv.org/html/2610.04432v3#S10.T15.4.3) · A · L2

把生成的场景和控制程序互换，能揭露互相抵消的误差。

- **实采数据能否校准一个对新动作有用的仿真环境？** 保留 A。Video2World 互换动作和场景，能筛出互相补偿的错误。TwinScaler 用留出动作测回放，未做双向互换。 (对照 · TwinScaler)
- **原文证据** 互换视频重建场景与动作后，在参考动作可行的 B 组中，自建场景配自编动作成功的 63 条记录仅 12 条同时通过两项交叉测试，30 条两项都失败。
- **对照** 3DSceneBench (2612.25847)
- **边界** 诊断限定能配对的记录，动作对齐使用特权位置，重现示范仍不足以证明未见动作下的物理正确性。
- **证据位置** §§3.3, 10.1, Tables A13, A15, §13
- **下一步** 在未见动作和接触参数下重复交叉执行。

### [DiscoDemo](https://arxiv.org/html/2610.32093v1#A6.T7) · A · L2

在训练仿真教师时就鼓励不同的成功路径，检验固定条数下多样性是否有用。

- **示范预算固定时，应该改变什么？** 每项任务固定 3,000 条成功示范和相同学生训练方案，鼓励专家探索不同解法后真机成功从 31/80 增至 62/80。它单独检验教师动作的多样性，补充了渲染对照。 (对照 · PyRUA-DataFarm)
- **原文证据** 同一 π₀.₅-DROID 学生每任务 3,000 条成功示范。关闭多样性目标的 P-RFCL 和完整方案在四项 FR3 任务各测 20 次，合计分别成功 31/80 和 62/80。
- **对照** ORCAs (2612.00846)
- **边界** 真机只用预选的第一个训练种子，依赖特权状态、重置和明确的成功条件。
- **证据位置** §§3.2–3.4, 4.1–4.5, App. F.1 Tables 7–8
- **下一步** 固定同样的成功轨迹数和生成时长，增加训练种子和接触任务。

### [VerifLM](https://arxiv.org/html/2611.03268v1#S5.SS5.p2.1) · A · L2

同一真机任务对比单模型与多参数验证，支持将参数不确定性纳入动作筛选。

- **仿真筛出的候选能否通过真机验收？** 保留 VerifLM 的 A。九项真机操作检验物理参数变化下的候选。Simify 的复验消融共用搜索网格，SIMPACT 分离筛选和修订，但未做同样的参数检验。 (对照 · YUBI-Real2Sim)
- **原文证据** 在编辑图推得的目标位姿附近采样，按多组尺寸与物理参数做 MuJoCo 验证，九项 KUKA 真机任务各 24 次，成功从单模型 92/216 提升至 130/216。
- **对照** RehearseBot (2612.24939)
- **边界** 多模型能缓解参数误差，重建若漏掉关键接触结构，候选仍可能全部失效。
- **证据位置** §§IV-F–G, V, Table VI
- **下一步** 从相同状态执行备选方案，核对预演排序。

### [PyRUA-DataFarm](https://arxiv.org/html/2611.05320v1#S6.SS1.p1.1) · A · L2

把任务校准、仿真动作、合成画面和复核分别计费，可比较数据生产的固定与边际成本。

- **视觉变化应该在什么环节处理，才能让已有的仿真数据服务更多任务？** 保留 A。PyRUA-DataFarm 固定动作，直接比较给策略训练提供什么画面，并核算成本。INVAR 研究如何训练共享编码器，未给出相同的任务级成本对照。 (对照 · INVAR)
- **原文证据** 先探测仿真技能再用真实图像渲染相同动作，每项 100 条示范微调 π₀.₅，五项各 20 次真机换桌布和灯光测试中成功 87/100，常规仿真随机化为 21/100，遥操作为 46/100。
- **对照** ORCAs (2612.00846)
- **边界** 每条验收数据均摊成本从百条规模的 1.06 美元降到千条规模的 0.83 美元，但最低价适配方案曾放过关节超速。
- **证据位置** §§4.3–4.6, 5, 6.1–6.2, Fig. 4, Table 4
- **下一步** 按相同学生模型和真机验收门槛比较单位有效数据成本。

### [AMP1](https://arxiv.org/html/2611.09892v4#S2.SS3.SSS0.Px1.p2.1) · A · L2

只留笔记已接近完整练习收益，检验代码记忆应纳入文字对照。

- **智能体该留下哪些经验？** 在涵盖 42 项任务的五类测试中，练习时只保留笔记达到 82.2%，同时保留代码和笔记为 84.1%。要辨别复用程序贡献多大，应加入纯文本记忆对照。 (对照 · RUA-Forget)
- **原文证据** AMP1+ 根据回合奖惩与记录写入代码和笔记，RoboDojo 42 项按五类平均的留出成功率从 26.4% 到 84.1%，练习时只准写笔记也达 82.2%。
- **对照** OpenRUA (2610.02459)
- **边界** 各任务在种子 0 练习五次，用种子 1 选优、种子 2 评分，推理时暂停仿真，不能当作一次实时部署的收益。
- **证据位置** §§2C, 4E, Fig. 4F–N
- **下一步** 固定模型和观测，替换接口。

### [PEAR](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1) · A · L2

将仿真奖励直接用于输出末端位姿的通用推理模型，训练对象扩展到了任务执行者。

- **仿真如何影响模型学到的能力？** 固定场景只换任务，测动作模型是否遵循意图，补足 PRIME 改变环境种类的实验。训练条件同时改变，不能把收益全算给强化学习。 (对照 · PRIME)
- **原文证据** 直接训练模型从图像输出动作。保持场景和初态只换任务，PEAR 从 74.4% 降至 57.4%，对照策略从 96.9% 降至 0.75%。
- **对照** PyRUA-Coder 1.0 (2612.17172)
- **边界** 对照训练目标和数据不同。仅两种训练引擎，不能单独归功于 RL。
- **证据位置** §§3–5, Fig. 4b
- **下一步** 在同一仿真后端对照位姿动作和程序动作的吞吐与留出成功率。

### [SimAudit](https://arxiv.org/html/2611.25179v1#S4.T2) · A · L2

自动构造的反例可用于判分器回归测试。对同一批延长执行的轨迹双重判分，能看出哪些缺陷影响实际运行的策略。

- **分数能反映任务是否真正完成吗？** 构造反例在 49 项任务中发现 40 处错误给分、21 处错误拒绝。重判改变了部分成绩，三套基准的排名却都保持不变。发现规则缺陷后仍要检查它是否影响选型。 (对照 · RSIJudge)
- **原文证据** 智能体为 142 项任务提出 568 个测试，原判分器在 183 例给出预期判定。多视角复核并去重后，49 项任务有 40 处误判成功和 21 处误判失败。在 RoboDojo 的 11 项受影响任务、每项 10 个布局上，重评使 VPP 成功率从 30.0% 升至 39.1%。三个基准的策略排名都未改变。
- **对照** Epoch AI · RoboDojo audit (epoch-robodojo-audit)
- **边界** RoboDojo 和 RoboCasa365 只复测有缺陷的任务，执行可越过首次得分时刻。10 个仍夹持物体就得分的探针在持续松爪后全部正确落位，另一个通过判定的积木堆却在 60 毫秒内开始倒塌。
- **证据位置** §§1, 3.2–3.3, 4.2–4.4, Tables 1–2, Apps. C–E
- **下一步** 用未完成动作和合规的替代动作双向测试。分记首次得分和稳定后的结果，再用新旧规则重评留出轨迹。

### [Judgment-in-the-Loop](https://arxiv.org/html/2611.30188v2#S4.SS4.SSS0.Px1.p1.1) · A · L2

等量接管片段优于整程示范片段，混入自身成功与回放可减轻旧能力损失。

- **哪些干预能帮助学生策略学会任务？** 在接管片段上加入回放和学生成功轨迹，困难条件成功率从 29.4% 升至 42.4%。同时复测原本掌握的条件，发现回放后仍有少量回退。 (对照 · Hill climbing)
- **原文证据** Fast-WAM 在 RoboTwin 2.0 百种条件下固定动态路由，一轮训练从仅用接管片段改为混入自身成功片段和回放，困难条件成功率从 29.4% 升至 42.4%。
- **对照** Agent on Guard (2611.30101)
- **边界** 已掌握条件由 84.6% 恢复至 90.4%，仍略低于原策略 90.8%，不能保证零退化。
- **证据位置** §§3.4–3.6, 4.1, 4.4, Table 6
- **下一步** 保留失败状态，对照继续执行与介入。

### [RUIBench](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1) · A · L2

单独测试控制接口与任务结束判断，原有末帧也可用于发现误报完成。

- **智能体该用什么接口？** 对比 13 种接口，开放程序调用让 Claude Code 成功率提升 11 个百分点，Codex 只提升 2.7 点。统计每段程序实际执行的动作数，有助于解释收益差异。 (对照 · X-Harness)
- **原文证据** 每个前沿 Agent 在 30 项、13 种接口、每项五个任务实例共跑 1950 回合，Claude Code 改用程序后平均成功率从 64% 升至 75%，调用轮次中位数从 30 降至 12。
- **对照** X-Harness (2611.34778)
- **边界** Codex 每程序平均仅 0.9 个动作，收益为 2.7 个百分点，接口效果取决于模型如何使用程序。
- **证据位置** §§4.1–4.2, 5.1–5.2, Table 3
- **下一步** 从错误声明前恢复，测试再次检查能否改善完成率。

### [RoboClock](https://arxiv.org/html/2611.32233v1#S5.T5) · A · L2

把物理达标、按时达标和计入推理后按时达标分开。平台可暂停推理，再让旧控制补走实测等待时间。

- **怎样衡量机器人实际交付的工单产出？** 保留 RoboClock 的 A。新增的无效指令会浪费部署时间，DeployBench 在推理时暂停，无法测量真实等待成本。 (对照 · DeployBench (Factory))
- **原文证据** 60 项简单难度任务各 10 个种子，GPT-6 Astra 加工具控制的物理成功率为 22.8%，加时间要求后为 19.0%，再计入推理延迟为 3.0%。17 项吞吐任务后两项均为零。
- **对照** RUABench (2612.25287)
- **边界** 同步分段回放计入策略延迟和固定控制延迟，排除渲染与观测传输。只有仿真，吞吐门槛按参考控制器设定。
- **证据位置** §§3.1, 4.1–4.3, 5–7, Tables 5, 9, Figs. 3, 5
- **下一步** 保留每次观测到生效的时间线，分别报告整单通过率和完成件数。

### [PyRUA-Dex](https://arxiv.org/html/2611.33144v2#S4.T2) · A · L2

允许智能体保存并恢复中间状态，会改变它在一次研发中能攻克哪些阶段。验收用冻结程序从头跑整局。沙箱的状态恢复能力由此成为可直接做消融的研究变量。

- **技能开发的哪些步骤值得交给智能体？** 五项任务去掉中途恢复后成功率从 54.2% 降至 14.4%。它直接测出开发时保存状态的价值，每组只搜一次且不限预算，难分离算力影响。 (对照 · EdgeRunner)
- **原文证据** 五个 Bench2Dex 任务上，探索后程序的平均成功率为 54.2%。单独去掉中途恢复降至 14.4%，去掉共享记忆降至 27.9%，八个智能体改为一个降至 9.7%。每个程序每项测试 200 局。
- **对照** Cléo (2612.07934)
- **边界** 每种设置只探索一轮，能读取阶段进度，没有时间或词元上限。真机 86/110 另用了触觉、仿真修订和后续优化，不能据此估计中途恢复对真机的贡献。
- **证据位置** Table 2, §§3.3, 4.1, 4.3 and 5, Tables 4–5, Appendix A
- **下一步** 对齐时间、词元和仿真步数，独立开发多次。每次修订仿真后回测旧技能。

### [Grounded RSI](https://arxiv.org/html/2611.39595v2#S8.T5.2.8) · A · L2

改进器本身的收益需要按独立研发次数和预设安全条件一起判断。

- **改进学习流程本身有用吗？** 改提案流程后汇总通过数升至 214/297，却违反预设安全条件，按独立开发次数看证据也变弱。它把检验推进到改进方法本身。 (对照 · RUA-RSI)
- **原文证据** 让改进器改写提案流程后，三个内层运行合并的最终集通过数从 138/297 到 214/297，但不安全回合从零到两个，未过预设安全条件。
- **对照** UW-Evolve (2612.23990)
- **边界** 两次基线沿用同一组旧记录，按独立开发运行比较单侧 p=0.10，尚不能认定递归收益。
- **证据位置** §§8.1–8.4, 9.1, Tables 5–6
- **下一步** 独立重跑基线及候选改进器，按开发批次统计差异。

### [TwinScaler](https://arxiv.org/html/2611.41005v1#S4.T4) · A · L2

先校准控制器并固定物体几何，再拟合质量、摩擦等参数。新动作能否回放和合成数据能否改善策略需要分别验收。

- **实采数据能否校准一个对新动作有用的仿真环境？** 优先读 TwinScaler。固定几何，每项生成 300 条训练数据，用回放辨识物性替换视觉先验，八任务真机均值从 68.13% 到 77.19%。另测冻结后的 80 条新轨迹。Narcissus 同时改了保护和恢复，难以单估物性的贡献。 (对照 · Narcissus)
- **原文证据** 固定几何后，用多次示范拟合物性，替换视觉模型给的初值，回放成功由 126/160 升至 151/160。每项都用 300 条合成轨迹训练时，真机成功率由 68.13% 升至 77.19%。冻结后另有 75/80 条新示范回放成功。
- **对照** RoboRAS (2612.12589)
- **边界** 新增 80 条示范沿用原来 16 项任务，未报告先验组在这批示范上的成绩。真机策略测试覆盖八项任务、四种条件，每格十次，每个方案只训练一次。
- **证据位置** §§3.2–3.4, 4.2–4.4, Tables 3–4, Figs. 5–6. Project page lines 50–54 marks code and dataset as forthcoming.
- **下一步** 两种方案都回放这 80 条留出示范，再分别改变动作速度与接触位置，保留失败记录。

### [Harness²](https://arxiv.org/pdf/2611.41846v2#page=9) · A · L2

自主选择训练阶段、蒸馏教师并替换单个技能验收，能定位失败发生在哪次交接。

- **技能开发的哪些步骤值得交给智能体？** 全教师 28/28，最后两段换成早期学生策略后 0/28。它补足选段之后的交接诊断，证据限于 14 种布局。 (对照 · EdgeRunner)
- **原文证据** 给充电器插入的五个阶段逐段换策略。全教师 28/28，学生接手前三段 20/28，接手最后两段 0/28。
- **对照** Cléo (2612.07934)
- **边界** 只测 14 个交接布局各两次，学生是早期版本。需要场景和物体模型。
- **证据位置** §§3.3–3.4, p.9 Table 4
- **下一步** 换陌生物体，逐段替换教师，并记录还需人工提供的任务条件。

### [USDCraft v2](https://arxiv.org/html/2612.03411v1#S4.T5.fig1) · A · L2

智能体根据交互失败修改资产编译器和检查规则。当验收程序也能改，尤其需要独立判分。

- **智能体怎样扩展仿真器并检验改动？** 用同一最终验收器重测两版编译器，部分分离了资产改进与判据变化。求解器研究之外，这项直接检验了智能体也能修改验收器时的归因问题。 (对照 · Litchi)
- **原文证据** 在 24 件开发物体上跑四轮，保留 24 项改动中的 20 项。两版各把 60 件留出物体生成两次，同用最终验收器时动作响应通过率从 64.4% 升至 76.4%。最终资产换回早期验收器是 73.8%。
- **对照** RoboSimReady (2612.00957)
- **边界** 演化只独立跑过一次。另报的可变形物体 90% 来自长期积累的系统。公开代码能核对物理检查，交互式自改进仍列入计划。
- **证据位置** §§3.2, 4.1–4.7, Tables 3, 5 and 18–19, App. D
- **下一步** 让两版生成器交叉使用两版验收器，再由人复核相同交互记录。

### [Hill climbing](https://arxiv.org/html/2612.05579v1#S4.T3.6.4) · A · L2

短接管可低成本救回任务，另测等量替换示范却未提高学生表现。

- **哪些干预能帮助学生策略学会任务？** 只改一个动作块，用约五分之一的时间取得接近全程接管的效果。另一次等量替换示范却未改善学习，直接区分了救回任务和训练学生的价值。 (对照 · Judgment-in-the-Loop)
- **原文证据** 回放失败前缀后只改一个动作块再交还策略，RoboCasa 200 回合成功率由 58% 提至 78.5%，全部接管为 79%，每条失败分别耗时 212 和 1,119 秒。
- **对照** RAX (2610.22496)
- **边界** 搜索时获救不保证能学会，LIBERO-Plus 50 条示范中换 25 条为接管轨迹后，三种子训练均值从 59.3% 到 57.3%。
- **证据位置** §§3–4, 5.2, Fig. 2, Tables 2–3
- **下一步** 从相同状态执行备选方案，核对预演排序。

### [Cléo](https://arxiv.org/html/2612.07934v1#S4.F7.sf2) · A · L2

Agent 构建任务、取示范、训练策略，部署后可退出控制回路，研发过程本身值得评测。

- **机器人策略修复后，怎样检验改动是否有效？** 保留 Cléo。真机试验暴露仿真缺口后再开发，检验从仿真到部署的循环。ALTER 检验保旧，ManiCycle 的几何筛查未单独测试改进仿真能否修复真机表现。 (对照 · ALTER)
- **原文证据** 用特权状态生成训练数据，在学生失败处让教师接管，再按实机结果修订仿真，抓取仿真每版 70 次，Qwen 动作模型第四版成功 84.3%，直接控制的 Astra 为 65.7%。
- **对照** SimEX (2609.38982)
- **边界** 实机每版 60 次且物体不同，绳纸变形仍难重建，系鞋带等还需示例或人类指导。
- **证据位置** §§3.1–3.4, 4.1, 5, Figs. 6–7, 12–13
- **下一步** 对陌生任务记录需要人补充的资产和纠错次数。

### [RoboCodeVerse](https://arxiv.org/html/2612.10470v3#S4.T1) · A · L2

在 60 个合格资产上，验收器对四类严重故障全部报出，却只报出 31.7% 的凸包合并问题，原样复制重测也拒绝 11.7%。故障注入要配合原样对照。

- **怎样验证生成的场景确实可以操作？** 验收器拒绝了 11.7% 的原样副本。相同的 200 条厨房需求在两种条件下生成资产并用于策略训练，进一步检验整套验收流程能否产出更有用的资产。 (对照 · RoboSimReady)
- **原文证据** 同样 200 份厨房需求，交付物同时通过可操作性与结构检查的比例从 7.5% 升到 51.0%。两组均用全部交付物训练，279 项厨房测试从 47.6% 升至 51.9%，差 4.3 个百分点，95% 区间为 0.2 至 8.5。
- **对照** RoboSimReady (2612.00957)
- **边界** 干预同时改变仿真工具、物理规则、报告与结构检查。528 项先在 MuJoCo 通过的交互中，95.1% 在 Isaac Sim 也通过。这个条件比例没有真机对照。
- **证据位置** §§3.4 and 4.2, Table 1, Appendices B.4–5 and F.13–14
- **下一步** 对原样副本重复验收，并分别测各反馈模块对下游策略学习的影响。

### [RoboExam](https://arxiv.org/html/2612.15228v1#S5.SS4.SSS0.Px3.p1.1) · A · L2

从相同决策点替换未来信息，能定位预测准确却修不好动作的情况。

- **哪些决策应由智能体自己做？** 在固定的 200 个决策点，提供准确的未来视频仅让局部成功数从 130 增至 136。21 个有解难例共尝试 63 次，只成功一次。预见失败与选择修复动作需要分别测量。 (对照 · Embodied First Exam)
- **原文证据** 恢复同一状态和候选计划后，21 项任务的 200 个决策点中，无预览达成 130 个局部目标，给仿真真值视频达成 136 个。
- **对照** 123 Rounds (2609.31760)
- **边界** 特权搜索找到可修复的 21 个难例后各重跑三次，真值视频仍只成功 1/63，准确预览不足以生成修复动作。
- **证据位置** §§4, 5.4, Table 2, App. E.2
- **下一步** 分别替换预测器、规划器和执行器，再做整任务复测。

### [Emelia](https://arxiv.org/html/2612.16207v1#S4.SS2.p1.1) · A · L2

训练引擎分数近似却跨引擎表现悬殊，过程筛查应进入自主扩充技能库的主循环。

- **学生能从哪些成功示范中学到东西？** 筛查动作质量对训练引擎成绩影响很小，跨到 MuJoCo 却从 40.7% 升至 74.1%。过程验收补足了观测筛查，真机换过部署策略，增益只适用于跨引擎对照。 (对照 · FOCUS)
- **原文证据** 在探索、PPO 跟踪与 DAgger 蒸馏中加入过程筛查，五项随机目标在 Isaac Gym 成功率从 76.7% 至 77.9%，零样本 MuJoCo 却从 40.7% 至 74.1%。
- **对照** Agentic Data Curation (2612.06252)
- **边界** 每轮用 40–120 个人工标签校准，33.4 个百分点来自跨引擎对照，真机另用部署策略和动捕。
- **证据位置** §§III-A, IV-A–D, Tables I–II, Fig. 5
- **下一步** 用相同部署策略做有无过程检查的真机对照。

### [ALTER](https://arxiv.org/html/2612.16706v1#S4.T2.2.4) · A · L2

四次编辑揭示保旧与学新的代价，最佳一次会掩盖新任务损失。

- **机器人策略修复后，怎样检验改动是否有效？** 保留 ALTER。比较四次独立编辑的保旧和学新，能看到挑最佳版本的偏差。Cléo 更适合检验真机反馈，ManiCycle 的单条开发链给不出跨次差异。 (对照 · Cléo)
- **原文证据** π₀.₅ 学习 LIBERO-PRO 空间交换任务后由智能体编辑 LoRA 更新，每法测 600 个留出回合，四次编辑平均旧任务成功率 91.4%，直接 LoRA 两种子为 24.5%。
- **对照** Patch, Don’t Retrain (2612.10458)
- **边界** 新任务均值由 72.7% 降至 54.3%，最佳编辑的 70.7% 不能代表四次开发。
- **证据位置** §§III-B–C, IV-A–C, Table II
- **下一步** 冻结修改版，同步重测新旧任务。

### [PyRUA-Coder 1.0](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1) · A · L2

相同轨迹保留推理注释有用，直接支持标注取舍，尚未隔离代码动作接口的作用。

- **仿真如何影响模型学到的能力？** 固定 Python 代码和 2,048 条教师轨迹，在两个目标基准隔离推理注释的作用，直接回答训练动作模型时该保留哪些标注。 (对照 · PEAR)
- **原文证据** 两版监督微调用了相同的 2,048 条教师轨迹和 Python 代码。保留解释动作依据的注释，RoboTwin 2.0 和 RoboLab-120 的成功率分别高 6.6 和 12.1 个百分点。
- **对照** PEAR (2611.18562)
- **边界** 这是两版 SFT 的消融。域内只差约一个点，也未单独比较代码与位姿接口。
- **证据位置** §4.2, Fig. 6, Table 4, §4.3
- **下一步** 固定感知和推理标注，再比较位姿与代码动作。

### [AGenCode](https://arxiv.org/html/2612.20951v1#S5.SS1.p2.1) · A · L2

同观测同训练实例下冻结代码胜过闭环策略，值得并列测试两种技能开发路线。

- **智能体应该改写控制程序的哪些部分？** 在相同观测和训练实例下，18,200 个留出仿真实例中冻结抓取代码达到 98.95%，PPO 为 96.92%。它在局部改写之外，直接比较写程序和训练控制器两种开发路线。 (对照 · SCTC)
- **原文证据** 依据失败场景与手指运动学修改底层抓取代码，冻结后 18,200 个留出仿真实例成功 98.95%，同观测与训练实例的闭环 PPO 为 96.92%。
- **对照** EmbodiedSWE (2609.27308)
- **边界** 真机抓住 48/50 件物体允许每件尝试三次，另一个人形控制器还依赖完整仿真状态。
- **证据位置** §§IV-A–B, V-A, V-E, VI, Table II
- **下一步** 冻结程序，在未见初态重试。

### [SCALPEL](https://arxiv.org/html/2612.23648v1#S4.SS3.SSS0.Px2.p1.1) · A · L2

局部验收能省开发时间，仍要量出整任务回归能捕获多少遗漏。

- **低成本验收能发现哪些回退？** 局部检查让修订少用 70.1 分钟，局部通过后仍有 3% 整体失败。它在逐例回退计数之外量化少做完整回归的代价。 (对照 · RoboRSI)
- **原文证据** 重建前缀并核对入口，只修补相关动作再局部验收，十项 RoboDojo 任务总修订时间从自由修改加全测的 248.7 分钟减至 178.6 分钟，成功率从 45.7% 升至 47.9%。
- **对照** 123 Rounds (2609.31760)
- **边界** 局部通过仍有 3% 在整体验收失败，仅限节点修改却仍全测时成功率降至 33.7%。
- **证据位置** §§3.1–3.3, 4.3, Table 3
- **下一步** 固定调试时间，比较只做局部验收和分层回归。

### [INVAR](https://arxiv.org/html/2612.23888v1#S4.T5) · A · L2

升至 A。直接检验预训练可复用编码器时，同一物理状态应配哪些画面。6,295,988 对图像包含多机位和多种光照，研究没有单独测量保留抓取失败片段的收益。

- **视觉变化应该在什么环节处理，才能让已有的仿真数据服务更多任务？** 升至 A。固定预训练预算、改变同状态的画面配对，在三项真机消融中得分由 0.42 到 0.84。教师也随机化时仍有大部分增益。相较逐零件配置的 Virtual Hand，这个对照更直接指导多任务共用的渲染与表征预训练。 (对照 · Virtual Hand)
- **原文证据** 三项真机任务中，固定预训练预算，师生共享一张随机图再分别裁剪时得分为 0.42。改为同一状态下教师看标准图、学生看随机图，得分升至 0.84。标称仿真仅从 0.94 升至 0.95。
- **对照** PyRUA-DataFarm (2611.05320)
- **边界** 表 6 另用同一状态下两张独立随机图作对照。改用标准图教师后，三项真机得分分别提高 2、8、12 个百分点。各任务仍要用成功示范单独训练动作头，迁移的是视觉表征。
- **证据位置** §§3.1–3.2, 4.1–4.5, Tables 1 and 3–6, Figure 4 and Appendices A–C, Tables 7–11, 13 and 17–18. Same paper, new comparison. Main transfer scores and matched ablations checked separately.
- **下一步** 配平不同物理状态的数量，在相同真机初态比较教师画面的选择，单独测保留失败片段的影响。

### [ToyBlocks](https://arxiv.org/html/2612.27334v1#A9.T17.3.3) · A · L2

固定预算下显式假设有助技能说明迁移，缺示例时优势消失，结论取决于试验起点。

- **哪些改进能保留到下一版？** 实验预算固定为 25 美元，有示例时，先提出假设和成功判据让新智能体在 114 个起点的成功数从 51 升至 72。没有示例只多成功一次。这揭示了改进技能说明产生迁移收益的条件。 (对照 · TouchICL)
- **原文证据** 给定 25 美元试验预算和 49 个同分布任务示例，要求先声明假设与成功标准再改写技能说明，新 Agent 在 114 个积木初态从自由试验的 51 次成功升到 72 次，专家说明为 41 次。
- **对照** Skills and curriculum (2611.09030)
- **边界** 无示例时两种试验仅 36 对 37 次成功，故障由脚本注入，优先验证在真实策略失败上是否仍需任务示例。
- **证据位置** §9.3, Fig. 15, App. I.4, Table 17
- **下一步** 重做多次开发，在自然失败上测示例与实验方法的交互。

### [COHERE](https://arxiv.org/html/2612.27471v3#S4.T1) · A · L2

练习结束后用新会话复测，可以检验跨会话传递的能力。移除高层规划器后多出的 13 次失败中有 10 次来自长程任务。

- **冻结技能库后能否独立完成任务？** 保留 A。COHERE 增加了每种方案 50 次真机测试，区分共享库和高层规划。ASPIRE 仍优先用于比较技能库规模。 (对照 · ASPIRE)
- **原文证据** 五台工作站在 200.6 个无人干预机器人小时中练习 311 回合。冻结库、重开会话后，真机测试完整 COHERE 成功 41/50，无库 23/50，无高层规划器 28/50，ASPIRE 12/50。三项未练过的任务中只有完整系统取得成功，共 8/15 次。
- **对照** ENPIRE (2606.19980)
- **边界** 十项任务各试五次，每次限 90 分钟，超时算失败。旧版的 2/10 与 10/10 按初始库与演化库完成的任务数统计。新版无库组连初始工具也移除。搭桥提供参考视频，开锁仍为 0/5。
- **证据位置** §§IV-A–F and V, Table I, Fig. 7, Appendix C. v2 §IV-B used a different control.
- **下一步** 按每项任务相同的五个起点对照初始库和演化库。独立重复整个开发过程，单列复位失败。

### [LOGIC](https://arxiv.org/html/2612.30258v2#S5.T3) · A · L2

编程智能体针对不同的把手位置、铰链方向编写候选程序，让仿真实测决定保留哪些。等预算消融能区分几何假设和重复生成的作用。

- **智能体应该改写控制程序的哪些部分？** 搜索预算相同，比较不同几何假设得 82%，重复采样得 46%。明确可修改的模块之后，这项研究进一步检验程序内部应探索哪些替代假设。 (对照 · SCTC)
- **原文证据** 九项操作中，六项给仿真状态、三项用 RGB-D。保留调参和演化、把几何分支换成同预算重复采样，平均成功率从 82% 降至 46%。另在 18 项 RLBench 上，冻结程序后每个种子测 50 个留出初态，共五个种子。
- **对照** CaP-X (2603.22435)
- **边界** 18 项中加演化使平均成功率从 65% 至 71%，每项搜索也从约 7.2 万回合增至 17.2 万回合。未验证真机，也未证明胜出程序识别了真实几何。
- **证据位置** §§4–5, Tables 1, 3, 9–10, 12–13, Apps. D.3, F.1–F.6
- **下一步** 固定仿真回合和墙钟时间，比较扩充初始假设、继续调参和重写程序。

### [VibeArena](https://arxiv.org/html/2612.32424v1#S4.F7.fig1) · A · L2

把修复经验写入造景规则和检查顺序，再用同一控制器检验新场景能否操作。

- **怎样验证生成的场景确实可以操作？** 五次独立运行固定控制器，用它测试持续修改的造景规则。把生成和加载失败都计入后，留出开柜取物从 40% 升到 53%。重复开发补足了单次演化中更换验收器的对照。 (对照 · USDCraft v2)
- **原文证据** 在 135 条描述上迭代 8 轮，独立重复 5 次。冻结生成经验后，在 Isaac Gym 中用 30 条留出请求、每条 10 个配对初态，开门取物成功率从 40.0% 升至 53.0%。生成或加载失败也计入分母。
- **对照** 3DSceneBench (2612.25847)
- **边界** 控制器没有更新。结果支持生成的世界更容易完成指定操作，尚未检验新生成器能否训练出更好的策略。
- **证据位置** §§3.3, 4.2, 4.4–4.5, Tables 5–6, Apps. A.5, D.5
- **下一步** 以相同试错预算分别在两版生成器上训练，再用同一批外部任务评测。

### [TSAF](https://arxiv.org/html/2612.32909v2#S5.T1) · A · L2

暂停物理会高估在线控制，却能让慢速 Agent 示范动态任务。把示范蒸馏后的真机结果单独验收。

- **哪些干预能帮助学生策略学会任务？** 慢速教师直接上机全部失败，教出的学生却能在真机上接住运动目标。每项任务只取 20 条成功示范，获得它们的成本仍未知。 (对照 · RUABench)
- **原文证据** MuJoCo 只在执行时推进。GPT-6.2 Astra 每次决策中位耗时 5.6 秒，每项收集 20 条成功示范并扩到 1,000 条。三项 PiPER 真机任务各测 20 次，直接控制均为零，学生抓滚动球、投移动篮、接弹跳球分别成功 15、13、9 次。
- **对照** RUABench (2612.25287)
- **边界** 重建依赖背景和动力学。接弹跳球去掉真背景替换后为 0/20。20 条是筛出的成功示范，不能据此推算总采样成本。
- **证据位置** §§III-B–E, IV-B–C, V-A–B, Table I
- **下一步** 同预算比较暂停与实时示范，固定扩增和背景处理后测实时学生。

### [PARIS](https://arxiv.org/html/2612.34830v1#S4.T1) · A · L2

学生在训练时按需请求纠正，回放只保留实际执行过的动作前缀。分别评估教师如何用经验改进接管，以及撤掉教师后学生能否独立完成任务。

- **撤掉教师或修改权重后，哪些能力能保留？** 移除教师后真机插接完成 197/200，无纠正组为 150/200。在仿真中定位交接问题之外，进一步验收学生独立部署。 (对照 · Harness²)
- **原文证据** 每项从 200 至 600 条示范微调 π₀.₅ 开始。四项真机插接各 50 次，40 秒内从完整初态独立验收，无纠正、人工纠正、PARIS 训练后分别成功 150、199、197 次，共各 200 次。另在 Isaac Lab 插销中按需请求将随机请求的 128 次纠正降到 24 次，撤掉教师后从 48/50 升至 50/50。
- **对照** Code as DAgger (2612.10332)
- **边界** 每项每方法只测一个最终检查点。人工标阶段、判终态并决定交还后是否继续。记忆消融对每组分别采样难例，只测介入效果，不能据此认定学生长期受益或已等同人工。
- **证据位置** §§3.2–3.6, 4.1–4.6, Tables 1–4, App. A.1
- **下一步** 固定难例和训练预算，对照有无教师记忆，记录等待、实际执行前缀和交还后的恢复，再独立复训并盲测学生。

### [Visual reward audit](https://arxiv.org/html/2612.36350v1#S4.SS2.p3.1) · A · L2

示范排序一样，训练出的策略仍可能差很多。可以用仿真直接测奖励对学习结果的影响。

- **分数能反映任务是否真正完成吗？** 把奖励势函数取四次方，示范排序不变，30 万步内的归一化学习曲线面积却提高 12.93 个百分点。选择奖励时还应按实际预算检验训练收益。 (对照 · RSIJudge)
- **原文证据** 在 10 个 LIBERO-Object 任务上，把同一 Robo-Dopamine 势函数从 q 改成 q⁴，排序指标不变。固定 30 万步预算，归一化学习曲线面积平均提高 12.93 个百分点。
- **对照** VLM reward judges (2612.33811)
- **边界** 结论针对有限预算下的奖励塑形，优化器和训练时长都可能改变优劣。
- **证据位置** §§3–4, Fig. 2, Apps. B–D
- **下一步** 为各候选奖励安排相同种子的对照训练，同时报学习速度与最终成功率。

### [SCTC](https://arxiv.org/html/2612.40577v2#A3.T10) · A · L2

分开改变外观和动力学，能检查智能体修程序时哪些模块可以保持不动。评测端保留仿真真值，程序根据图像在本地执行。

- **哪些模块值得修改？** 保留 A。SCTC 在相同视觉扰动下比较修改范围。ALTER 改写适配器，新版 SCTC 实验没有实质变化。 (对照 · ALTER)
- **原文证据** 仿真 PushT 的 11 种视觉变化各测 300 个种子，按五类扰动等权平均。原程序成功率 52.51%，只修视觉编码器 99.87%，允许修改全部模块 99.84%。另一次将质量增至 20 倍的实验中，原版、只改控制器和不限范围修改分别为 46%、88.7% 和 90.3%。
- **对照** GaP (2607.05369)
- **边界** 表 2 只选了四类中的六种条件，冻结基线为 11.21%。质量实验换了编程模型，每种修改范围独立修三次，每次测 100 个种子。两组都未验证真机迁移。
- **证据位置** §4.2 Table 2, Appendix C.1–2 Tables 10–11, E.2 Table 18.
- **下一步** 交叉改变外观和动力学，固定开发预算比较局部与不限范围修改，回测旧条件有无退化。

### [RUA-Forget](https://arxiv.org/html/2612.41181v1#S2.T1) · A · L2

把物理状态和对话历史分别切换，才能看清记忆的作用何时反转。固定新画面、程序状态和剩余步数，可区分清空对话和再看一眼的收益。

- **智能体该留下哪些经验？** 滑落后清空对话多完成 58 局，抓握完好时同样操作却少完成 55 局。同时改变物理状态和对话状态，揭示了平均分掩盖的反向效应。 (对照 · AMP1)
- **原文证据** 在 LIBERO 的 131 段 Fast-RUA 4B-RL 抓取历史上，搬运中滑落后清空对话，成功从 24 次增至 82 次。抓稳时清空，成功从 113 次降至 58 次。两类等权平均仅提高 1.15 个百分点。
- **对照** LiveRUA (2612.34811)
- **边界** 推理和检查时仿真暂停。CaPtain-4B 在完好抓取上的损失小得多。另一次在线对照预定了 140 局滑落，其中 131 局在各对照组都实际发生。
- **证据位置** §§2.1–2.4, 4, 6, Tables 1, 10, 22, 37, 43 and Appendix F
- **下一步** 让物理时钟持续运行，复测四个分支，按实测滑落频率加权。分别记录误清空和重抓后真正完成任务的次数。

### [Second Nature](https://arxiv.org/html/2612.47702v1#A8.T19) · A · L2

学会补救后，最初的错误可能更常发生。回放完整轨迹，分别检查首次违规与最终完成。

- **成功的补救能教会下一版策略什么？** 新入 A。Smoke Before Fire 给出当次接管的得失。Second Nature 进一步表明，学过成功补救后，最终成功增加，早期错误也可能增加。两项改目标的模拟对照直接影响训练数据验收，真实迁移仍待核验。 (对照 · Smoke Before Fire)
- **原文证据** 两项新目标要求把物体放到炉前。快速策略原本成功 1.7%，再学习成功部署的完整记录后为 15.8%，只学首次接管之后的动作则为 20.0%。但过程中一度错放到炉上的比例也从 40.8% 增至 64.2% 和 75.8%。
- **对照** Smoke Before Fire (2612.24820)
- **边界** 这里只看 CF-Goals 中的两项目标，每种快速策略跑三轮，每轮各 20 局。出现错放的回合里，有 86% 在错放后监测器才触发。另四项真机任务测的是初始习惯，未检验这次再训练。
- **证据位置** §§3.3–3.5, 4.1, 4.4–4.6, Tables 4–5, Appendix H Tables 16–19, exact replay.
- **下一步** 让监测器更早核对目标，并用相同的熟悉任务起点检查回退。

### [AsyncRoboSim](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15) · A · L2

推理时物理继续推进，两个任务里的仿真排序都更接近真机排序。

- **哪些仿真误差会改变判断？** 两项任务中，让物理持续运行都改善了策略排名与真机的一致性。但一项策略在仿真成功 93%，真机仅 30%。时钟对选型的价值和成功率的误差可以分别检验。 (对照 · TwinTrial)
- **原文证据** 每项取有真机记录的九个策略，按表格重算秩相关。同步暂停改成异步后，Can 从 0.485 升至 0.664，Square 从 0.782 升至 0.975。每策略每种仿真各 400 次，真机 20 次。
- **对照** VLALagBench (2611.03103)
- **边界** 排序相符时成功率仍可能偏差很大。Can 上 BC-GMM 异步仿真为 93%，真机为 30%。仅两项有硬件试验。
- **证据位置** §§3–4, Tables 1, 5–6, pp. 5 and 15
- **下一步** 在新任务和智能体闭环中复测排名，另报成功率绝对误差。

### [ReSteer](https://arxiv.org/html/2603.17300v1#S3.T1) · A · L3

公开实现能核对同任务和零步切换如何影响总分，还能发现执行中改令改善时直接起步的退化。

- **机器人能在任务中途改令吗？** 公开记录区分了 17,100 次动作开始后的改令、未改目标和起步前改令。训练使第 25 步改令成功率从 34% 升至 88%，直接起步却从 97% 降至 92%。 (对照 · LiveRUA)
- **原文证据** 作者重跑 LIBERO，按不同任务配对计分，π₀.₅ 为 34.0%，加入 4,500 条过渡轨迹后为 57.3%，再用成功切换轨迹训练为 59.6%。每个切换时刻各测 900 局，第 0 步原策略和最终策略为 97% 和 92%，第 25 步为 34% 和 88%。
- **对照** Talk2Switch (2612.37610)
- **边界** 按协议复算，每策略两万局中 2,000 局任务不变，900 局在首次行动前换令，实际执行后改令为 17,100 局。300 步含前缀。发布版与论文的布局和标签大小写不同，且比上游 LIBERO 放宽了一项摆放判据。
- **证据位置** §§III-B–C, IV–V, Table I. Release docs/replication.md L14–35, L77–96, L137–147, docs/protocol.md L15–31, L52–59, eval/rollout.py L63–86, eval/score.py L33–60
- **下一步** 分开统计直接起步、任务不变和执行中改令，固定剩余动作预算、标签大小写和摆放判据。

### [InSight](https://arxiv.org/pdf/2606.24884v2#page=6) · A · L3

匹配起点的停步、学习尝试成本与端到端复用，可分别检验原语能否停准、习得和串联。

- **机器人能在任务中途改令吗？** 分段训练把真机在预定边界的正确停止从 0/16 提至 16/16。另测 14 步串联，补上了技能组合的实机证据，尚未覆盖任意时刻取消。 (对照 · ReSteer)
- **原文证据** xArm 按原语切分抓放示范后，在原语边界正确停下 16/16 次，未切分时相同起点为 0/16。分别学会拧盖和倒物后，未用组合示范，14 步原语串联成功率 80%，零样本 CaP-X 为 4%，各 25 次。
- **对照** Executable but Not Composable (2612.30380)
- **边界** 停止测试发生在预定原语边界，未测任意时刻取消。仿真中接近已打开的抽屉就可能提前把它关上，作者增加视觉语言模型检查。新动作限单轴，复位仍需人工。
- **证据位置** §§III-B–C, IV-B–D and V, Table I, Figs. 5–9, Appendix A, pp. 4–8 and 10. sim/libero_flywheel/vlm_flywheel/flywheel_execution.py L717, L801–808, real/xarm_flywheel/runner.py L593–640
- **下一步** 记录每个原语的结束原因与留给下一步的状态，在预期边界前后分别起测，并回归旧技能。

### [BiGym 2.0](https://arxiv.org/html/2610.07594v3#S4.T2) · A · L3

独立重复开发把产出好程序的概率与冻结后执行的可靠性分开。

- **独立验收后哪些结果依然成立？** Opus 独立开发三次，装杯控制器各测百次，分别成功 83、1、1 次。重复整个开发过程能测出只反复测试一份冻结程序时遗漏的波动。 (对照 · RLE-Bench)
- **原文证据** 九项 G1 任务中两款智能体各独立开发三次。复核 54 份程序对应的 5,400 个结果，Opus 装杯三版分别成功 83、1、1 次，各测 100 次。表 II 总均值分别为 Opus 61%、Astra 65%、π₀.₅ 75%。
- **对照** RLE-Bench (2609.34210)
- **边界** 编程智能体每次只看一个示范视频，学习策略用 60 条。工具消融在另一构建版完成。关洗碗机的初态固定。
- **证据位置** §§III-D–E, IV–VI, Tables II and IV, App. G · manifest.csv and policies.csv
- **下一步** 配平观测和示范权限，重复开发，再换全身控制器检验迁移。

### [RoboRSI](https://arxiv.org/html/2610.12424v1#S4.SS5.SSS3.p2.1) · A · L3

论文分别统计新增成功和丢失的成功。公开的跨任务验收函数按使用过该技能的任务比较成功数，数量持平仍可能掩盖成败互换。

- **低成本验收能发现哪些回退？** 开放组合技能后，配对起点新增成功 86 局、损失 41 局，总数会掩盖回退。OpenSauce 则检验换任务时选哪项技能。 (对照 · OpenSauce)
- **原文证据** 在 LIBERO-Plus 的 600 对相同起点上，开放组合技能后成功数从 129 升至 174。86 对只在开放时成功，41 对只在关闭时成功。
- **对照** Robota-RSI (2612.13193)
- **边界** 消融单独选了 120 项任务，各五个种子。耗时中位数来自另一批 118 项任务。主实验中多组任务边测边更新技能库。
- **证据位置** §4.5 Fig. 10 and Tables 1, 5. episode_gate.py lines 116–181
- **下一步** 技能升级时保留每个起点的结果，同时测旧任务退步和未参与开发的任务迁移。

### [RoboCombine](https://arxiv.org/html/2610.15425v1#S5.T2) · A · L3

切换时机正确仍有大量失败。比较机器人复位和从可行交接状态开始训练，可以直接检验起点采样方案。

- **策略能接住下一条指令吗？** 提供正确切换信号后，每组 380 局，从可行交接状态训练带来 69 次按序完成，随机扰动只有 16 次。即使阶段选择完全正确，交接状态也值得优先采集。 (对照 · Talk2Switch)
- **原文证据** 基准给定正确顺序和切换信号。19 种两阶段组合各测 20 次，π₀.₅ 基线按序完成率为 2.63%。随机扰动组完成 16/380，仅复位机器人组完成 36/380。把常规起点与成功示范末段中仍可执行目标技能的状态混合训练，只用单项技能示范，无需复位即可完成 69/380。
- **对照** Boundary-aware policies (2611.32238)
- **边界** 训练也可能改变第一阶段的表现。真机在给定切换信号下测了 13 项任务，每项 5 次，平均进度从 0.75 提至 0.80。公开代码默认丢弃待执行动作，论文则先执行完当前动作块。
- **证据位置** §§3.2, 4.2, 5.2–5.3, Tables 2–3, Apps. C.4 and D.1. README lines 285–297 and handoff_eval/hse.py lines 125–207
- **下一步** 固定首项技能，让不同的第二项技能从同一批交接状态接手。分别改变切换信号来源和剩余动作的执行方式。

### [YUBI-Real2Sim](https://arxiv.org/html/2610.17521v2#S5.T2) · A · L3

仿真能排对策略顺序，也可能严重高估或低估实际成功率。用画质验收场景前，要先证明它能发现会把策略排错的缺陷。

- **仿真筛出的候选能否通过真机验收？** 保留 YUBI 的 A。Raiden 分任务能看出选错的例子，YUBI 还通过改变重建输入检验选错的条件。VerifLM 检验动作候选，两者回答不同的选择问题。 (对照 · VerifLM)
- **原文证据** 原始重建场景在九组场景与任务组合中有八组选对了真机胜者，但成功率平均绝对误差达 31.39 个百分点。随机移除 30% 的采集视图后只选对六组。按场景留出，最好的图像指标判断排序是否可靠时答对 32/45，一律预测可靠反而答对 35/45。
- **对照** Raiden (2612.36361)
- **边界** 三个场景、三项任务，每项各自对比两个 π₀.₅ 版本。每个策略每个场景跑真机 20 次、仿真 80 次。45 次判断复用了这三个场景。公开版只有两套杯子任务配置。
- **证据位置** §§III–V, Tables I–II, Fig. 4. Public FR3 Flat release configuration and documented scope.
- **下一步** 新增独立场景，冻结质量阈值，统计通过验收却选错真机策略的场景，同时报告成功率误差。

### [CuraEval](https://arxiv.org/html/2610.38221v1#S4.SS5) · A · L3

同一批学生训练结果，改动选检查点和评测规则会改变筛选是否值得的判断。

- **学生能从哪些成功示范中学到东西？** 同三组训练种子换评测规则后，筛选优势从领先 10 个百分点变成落后 1 个百分点。即使入选示范不变，评测方式也可能左右结论，这给筛选方法提供了独立检验。 (对照 · FOCUS)
- **原文证据** Square 低维状态扩散策略保留最短的 75%。三组相同训练种子，原评测全量 76.7%、筛选 86.7%；改评末次检查点、200 回合和共同评测种子后为 80.5%、79.5%。
- **对照** CUPID (2506.19121)
- **边界** 三个条件一起改变。代码可核对统计流程，没有原始逐种子结果。多重校正后未显著胜全量不意味着等效。
- **证据位置** §§3.2, 4.1–4.5, Table 1, §5, re-evaluation and comparison scripts
- **下一步** 逐一改变检查点规则、测试次数和起点，另保留同量随机对照。

### [Start suppression](https://arxiv.org/html/2610.41609v1#S5.T3) · A · L3

同时检查十个目标条件，可以发现只统计指定任务成功率时漏掉的非预期动作。

- **策略能接住下一条指令吗？** 200 个起点中，GR00T 有 192 次按有效改令完成新目标，但在 146 次不可执行的请求下仍完成了某项任务。检查全部目标可以发现常规改令成绩遗漏的非预期执行。 (对照 · Talk2Switch)
- **原文证据** 按初态复核 200 个 LIBERO-Goal 起点，传入空字符串时 π₀.₅ 有 18 次完成初态文件对应的任务，188 次完成了某个任务。官方 GR00T N1.7 换有效指令后有 192 次完成新任务，收到不可执行的请求时仍有 146 次完成某个任务。
- **对照** Counterfactual recoverability (2612.32650)
- **边界** 实验在一个仿真厨房中以空字符串调用策略。未调用、明确要求停止和指令延迟需另测。门控校准与评测起点有重叠。
- **证据位置** §§III–V, VII, Tables III–V, Apps B–C, data/libero_goal/{pi05,gr00t_n17_official}.csv by g and cond
- **下一步** 记录实际传入的指令、所有达成目标、接触和最大位移。分别测保持、超时与执行中取消。

### [RoboRAS](https://arxiv.org/html/2612.12589v3#S3.SS2) · A · L3

从真实标定误差推导随机化的中心、范围与参数相关性。官方配置、采样器与合成投影可分别核验，能指导仿真数据如何采样。

- **实采数据能否校准一个对新动作有用的仿真环境？** 保留 A。RoboRAS 从本体标定误差推导可采样分布。TwinScaler 拟合跨示范共享的物性，未单测如何采样本体偏差。 (对照 · TwinScaler)
- **原文证据** Piper 上 ACT 抓放每组 100 次，未随机化 74%，手调 59%，直接保留 16 维 76%，SAEP 88%。它按工作区内的位姿影响，把仿真不能直接调的误差折算到可调参数，剩余相机偏差另采。
- **对照** Narcissus (2612.26114)
- **边界** 三种本体做了标定，迁移只测 Piper 抓放。缺原始观测和完整配置生成记录。随附配置没有头相机和动态协方差，论文结果未独立重训复现。
- **证据位置** v3 §§3.1–3.2, Eqs. 3–8, Tables 2–3, prior SAEP implementation check at af4e386d1
- **下一步** 保留相同边际方差，分别移除相关性、中心修正和相机残差。在未参与标定的工作区和本体上验证。

### [OpenSauce](https://arxiv.org/html/2612.17072v2#S4.T7) · A · L3

九对迁移和单一技能跨题复用得出不同结论。八套适配器已核查，仍缺独立的技能选择验证。

- **练习经验何时能迁移到新任务或真机？** 九对迁移收益很大，同一技能用到 23 项任务上均值却下降。这个反例说明扩库和选对技能要分开验收。 (对照 · ASPIRE)
- **原文证据** 九对仿真任务中，提供源技能后平均成功率从 41.1% 升至 93.3%。另一组把一份技能用于 23 项 RLBench 任务，按任务等权复算从 80.92% 降到 78.55%。
- **对照** RAX (2610.22496)
- **边界** 任务相关性由一人看过结果后划分。真机迁移目标均为 NERO。八份适配器记录中，仅 LIBERO 重跑了完整技能。
- **证据位置** §§3.2–3.5, 4.1–4.2, 4.5.3, Tables 2, 7, 15, App. F.2 · Environment MCP V1.0, VALIDATION.json
- **下一步** 事前选定参考技能，设置无参考组，计入新平台适配成本。

### [Targeted Trajectory Repair](https://arxiv.org/html/2612.32777v1#Sx4.T3) · A · L3

从学生失败前仍可挽回的仿真状态重新规划，只让学生模仿成功后缀。

- **怎样用失败改进训练数据？** 六项 FR3 任务各固定 310 条最终轨迹。用重新规划的后缀训练，按表反推真机成功 139/162。它进一步检验从失败状态分叉后，哪一段才值得模仿。 (对照 · StED)
- **原文证据** FR3 六项真机任务各 9 个位置、每位置 3 次。每项最终 310 条训练轨迹，按表 3 反推，TTR、DemoGen、MimicGen 分别成功 139、101、69 次，共各 162 次。
- **对照** Code as DAgger (2612.10332)
- **边界** 每项最多 100 个修复后缀。保留失败前缀的消融在仿真做，真机未控制总生成成本。
- **证据位置** §§3–4, Tables 2–3 and App. A
- **下一步** 按相同仿真时长比较定向修复、随机扰动和原样增加示范。

### [LiveRUA](https://arxiv.org/html/2612.34811v1#A1.T10) · A · L3

把动作中的监测和规划分开，能分别测出收到中断、及时停下与完成新目标的差距。

- **机器人能在任务中途改令吗？** 语义监控使目标移位成功数从 45/120 升至 65/120，净增全部来自熟悉任务。独立列出真机中断测试，可避免把停下来算作完成新目标。 (对照 · ReSteer)
- **原文证据** 固定 Fast-RUA-27B-RL，在 LIBERO-Live 的 40 项任务各用三个种子。对照二元停止加转发，语义监测在目标移动时由 45/120 升至 65/120，改目标时从 46/120 升至 67/120。
- **对照** StreamRUA (2612.26902)
- **边界** 目标移动收益全部来自见过的 32 项任务。8 项未见任务两端都是 10/24，逐例各有三次独有成功。真机 90/90 是中断成功，未测完整重规划成功。
- **证据位置** §§3–5, Tables 3–5, App. A Tables 10–12
- **下一步** 按见过与未见任务分别测试慢漂移、改目标、实际停稳与最终完成。

### [RoboNemesis](https://arxiv.org/html/2612.35259v1#S5.T1) · A · L3

固定题库满分后仍能找出大量可解的失败初态。独立验收可按候选程序主动选题，并由另一求解器证明题目可解。

- **独立验收后哪些结果依然成立？** 490 个满分程序中，独立测试者为 366 个找到了有效反例。逐个确认反例可解，补足固定留出集的盲区。相对等成本随机搜索的优势仍未验证。 (对照 · RLE-Bench)
- **原文证据** 32 项任务、9 个编程模型、3 套框架。复算表 I，490 个满分程序中仅 124 个经两位测试者搜索均未发现失败，366 个至少失败一次。每位测试者各做 5 轮，每轮最多 60 个合法实例。
- **对照** RLE-Bench (2609.34210)
- **边界** 程序能读物体真值，测试者能读程序。366/490 是搜索后暴露问题的程序占比。等成本随机对照、用失败反馈再训练和真机迁移都列为后续实验。
- **证据位置** §§III–VI, Table I, Figs. 3–4
- **下一步** 保留固定盲测成绩，另在相同调用预算内比较随机抽样、边界采样和针对程序选题的检出数。

### [TouchICL](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1) · A · L3

同一次技能库更新可以修复失败，也会让原先成功的场景退步。公开数据逐版保留了这两类变化。

- **哪些改进能保留到下一版？** 以初版技能库为参照，第四次更新在同一批 120 个起点上挽回 17 次失败，也失去 12 次成功。配对记录直接揭示了回退，能否迁移到新任务仍待检验。 (对照 · 123 Rounds)
- **原文证据** 在同一组 120 个留出场景，五版技能库依次通过 89、101、95、91、94 次。相对初版，第一轮修复 18 个、退步 6 个，第四轮修复 17 个、退步 12 个。另一组 175 对首次报警实验中，继续执行成功 119 次，打断成功 131 次。
- **对照** TouchMem (2612.01109)
- **边界** 演化实验只在 12 项已知任务留出种子。真机试验由人判分，保护设置有差别，未逐版比较技能库。
- **证据位置** §§3–4, Fig. 5, Tables 1, 5–6, App. B.4 and release CSV
- **下一步** 只用开发集选版本，另在未见任务一次验收，记录配对退步并独立判分。

### [Talk2Switch](https://arxiv.org/html/2612.37610v2#S3.T1) · A · L3

改令时不重置现场，能采到全新起点无法提供的状态。验收还要核对哪些效果必须保留或撤销。

- **策略能接住下一条指令吗？** 1,540 次改令中，81.43% 达到新目标，只有 73.57% 满足全部约束。检查哪些结果要保留、哪些要撤销，能把验收从识别新目标扩展到完整指令。 (对照 · Start suppression)
- **原文证据** 1,540 次 LIBERO-Goal-Switch 试验中，SHINE 到达新目标的比例为 81.43%，满足全部指令的有 1,133 次（73.57%）。原策略直接改目标通过 150 次。真机文本测试分别通过 72 和 29 次，共各 120 次。
- **对照** LiveRUA (2612.34811)
- **边界** SHINE 还使用了切换示范。保留状态占 915 次，按序组合仅 60 次，不能分离采集器贡献。
- **证据位置** §§3–4, Tables 1–5 and published Goal-Switch rows
- **下一步** 匹配数据预算，冻结采集器，在新切换点逐类报告约束是否满足。

### [GroundedRUA](https://arxiv.org/html/2612.41331v1#S3.T3) · A · L3

控制器未到位时物体可能已经抬起，到位时也可能没抬起。分别记录这两类结果，才能统计无谓重试和漏检失败。

- **智能体该用什么接口？** 2,128 次提示到位的提举中有 231 次未达到高度，另有 359 次提示未完成却已举起。这个双向核查直接检验智能体收到的反馈是否可靠。 (对照 · RUIBench)
- **原文证据** 复算 BEHAVIOR-1K 公开记录，300 局完成 212 局。作者另报告，单臂控制器报告到位的 2,128 次提举中有 231 次未把物体抬高 4 厘米。报告未到位的 591 次中反有 359 次抬起。20 项配对任务上，GPT-6.2-Sol Max 只用 RGB 和状态完成 6 项，加动作保护完成 12 项，用完整接口完成 15 项。
- **对照** RUIBench (2611.31115)
- **边界** 消融从覆盖目标机制的任务中抽样，只用一个布局和种子。真机演示换用 GPT-6.3 Astra。物体真值轨迹仅供离线审计。
- **证据位置** §§2.2–2.3, 3.1–3.5, 5, Tables 1–3 and Appendix A.2 plus episode table for instances 301, 306 and 308
- **下一步** 改变抬升高度与保持时间要求。检查纠正一只手时，另一只手已完成的子目标会不会失效。

### [RUA-R1](https://arxiv.org/html/2612.41437v2#S5.T4) · A · L3

相同步数下，更多环境会占用训练批次，迁移表现未必同步提高。需要公开筛选后真正进入训练的样本组成。

- **仿真如何影响模型学到的能力？** 新版补齐 65 步三组训练，环境变多时留存样本比例和泛化成绩不单调。PRIME 固定预算改变程序环境规模，未直接测异构批次筛选。 (对照 · PRIME)
- **原文证据** 一、二、五个仿真环境均训练 65 步后，实际进入训练的 LIBERO 占比分别为 100%、63.8%、36.9%。780 局 LIBERO-PRO 成功率分别为 74.4%、75.8%、73.2%。五环境训练到 130 步达 78.8%。
- **对照** PEAR (2611.18562)
- **边界** 第二版更新了分项表。表 4 的 PRO 只有三套共有任务，共 590 局。完整四套看表 13。环境数变化时，本体、任务与采样也变了。
- **证据位置** v2 Tables 3, 4 and 13, same-step comparisons and separate three- and four-suite totals
- **下一步** 新增仿真环境时同时固定更新次数与目标域样本量。

### [AirDive](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37) · A · L3

从同一抓取状态继续执行，能区分保护已有成功和救回失败。人工注入的故障和自然告警支持不同处置。

- **智能体何时应该介入？** 在两种抓取报警器意见相左的 40 局中，即使对齐延迟，重试仍损失 20 局、没有救回一局。这个对照直接挑战了报警分歧时自动重试的做法。 (对照 · Smoke Before Fire)
- **原文证据** 复算 LIBERO-PRO 两种夹爪告警不一致的 40 次抬升。继续执行与视觉复核均通过 29 次，立即重试与等时等待后重试均通过 9 次。重试损失 20 次成功，未救回失败。29 次成功中只有 24 次在撤手全程持续满足条件。
- **对照** Smoke Before Fire (2612.24820)
- **边界** 751 个起点中 735 次进入抬升，筛出 40 个分歧案例，实际重试 29 次。另行强制制造的三次漏抓中，允许重试在 220 步内救回一例，在 300 步内救回两例。
- **证据位置** Technical report pp. 31, 37–38, main paper Fig. 4, report archive replay/layouts.csv, replay/trials.csv and retry/trials.csv
- **下一步** 冻结告警规则，在新布局比较继续执行、复核与重试，检查撤手期间放置状态是否持续成立。

### [DeployBench (Factory)](https://robotdeploybench.org/protocol.html#opus-56) · A · L3

保留 A。旧 165 局终值全部吻合，新增 15 局暴露零完成度掩盖的指令失败。工单验收需要分别记录指令、留存产出和生产率。

- **怎样衡量机器人实际交付的工单产出？** 保留 DeployBench 的 A。没有一局完成整单，仍能逐件复算保留与损失。RoboClock 单独检验延迟，HALTER 度量复位工时，两者都不替代逐件验收。 (对照 · RoboClock)
- **原文证据** 12 套系统各测五种工单、三个起点。180 局无一完成整单，9 局保留合格产出，149 局因没有新进度结束。Gemini 4 Neon 平均完成度最高，为 9.26%。作者报告相对专家生产率为 0.914%。
- **对照** RUABench (2612.25287)
- **边界** 推理时物理暂停，未完成工单按整个时限计费。Opus 5.6 在另一台机器测试，1,047 次决策中 677 次用满 512 token 仍无有效指令。逐局表缺少完整专家记录。
- **证据位置** YAM-5 /9 · time limits, scoring, Scope and Opus 5.6. Viewer trials, 180 endpoints. protocol.py 21–124. See orders.txt.
- **下一步** 固定接口和输出预算，在隐藏起点分别采取暂停和实时两种时钟，保留专家逐局计时。

### [mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76) · A · L3

更换框架的收益随模型而异。逐起点配对才能看到原本成功的任务丢了多少。

- **哪些决策应由智能体自己做？** 保持接口相同，在 1,600 个设计框架时未用的起点更换框架，GPT-6 Astra 新增 287 次成功，也失去 147 次。逐局配对能揭示均值上升时被掩盖的回退。 (对照 · Embodied First Exam)
- **原文证据** 在设计执行框架时留出的 1,600 个 LIBERO 起点上，GPT-6 Astra 用 mini-RUA 完成 1,153 局，用 Codex 完成 1,013 局。换框架后新增成功 287 局，也损失 147 局。Opus 5.6 对比 Claude Code 则新增 60 局、损失 52 局。
- **对照** Anatomy of Embodied Agent Harnesses (2612.33998)
- **边界** 一对试验共用接口和起点，智能体须自行宣布完成。正式对比仅 GPT-6 Astra 额外复核结束判断。任务本身已见，每侧每个起点只计一局，无法排除采样波动。
- **证据位置** Release comparison lines 8–76, 16,000 LIBERO episode rows, earlier finish-check comparisons rows 2–8
- **下一步** 固定时间预算，在结果变化的起点多换几组采样种子，单独开关结束复核。

### [OmniDive · Streaming](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement) · A · L3

同频率的两种流式执行产生悬殊结果。另一组留出实验显示，响应更快也可能没有改善恢复能力。

- **计算耗时如何改变执行结果？** 同为 19.6 Hz，按实际经过的步数取动作让成功数从 15/50 升至 49/50。加快替换在开发扰动上有效，留出恢复却无改善。 (对照 · RUABench)
- **原文证据** 同为 19.6 Hz、八步去噪，按已过仿真步数选取 Cosmos 3-Nano 的动作，LIBERO-10 成功从 15/50 提至 49/50。扰动后的快速替换在开发任务上为 38/80 对 27/80，在留出任务上为 22/80 对 23/80。
- **对照** VLALagBench (2611.03103)
- **边界** 阻塞组暂停物理并使用 30 步去噪，在 9.2 Hz 下通过 50/50。三步替换还把已承诺执行的动作缩短至两步。核对了代码和作者表格，未重跑策略。
- **证据位置** System 1, LIBERO-10 control table and held-out validation, BENCHMARKS.md §3, streamed_eval.py lines 420–457 and 575–639
- **下一步** 交叉测试替换去噪步数和必须执行的动作长度。给实际执行的命令打时间戳，并在留出的扰动任务上测恢复。

### [S²Ctrl](https://arxiv.org/html/2612.45130v1#A2.T2) · A · L3

控制器继续运行时，建议仍可能过时。需记录建议何时到达、哪些阶段还用得上。

- **智能体何时应该介入？** Smoke Before Fire 直接统计接管的收益与损失。S²Ctrl 同时提供固定锚点的送达时刻扫描和独立在线试验，可追查机会在哪一步消失。 (对照 · Smoke Before Fire)
- **原文证据** 240 个位置和任务扰动起点中，冻结控制器完成 113 局。第 15 步释放预存 27B 锚点完成 133 局，在线 27B 和 9B 分别完成 120 和 127 局。156 次符合条件的调用中，两者在第 30 步内送达的比例分别为 7.69% 和 100%。
- **对照** Judgment-in-the-Loop (2611.30188)
- **边界** 一万对主测固定送达时刻。在线比较同时改变模型和时延。另在 800 对试验固定锚点，仅把送达从第 15 步延至第 100 步，成功率从 52.63% 降至 49.25%。
- **证据位置** Tables 2, 3, B.2 and §4.5, controlled deliveries versus live serving
- **下一步** 把同一批回答按实测时延分布回放，再与在线重复调用比较。

## 本轮增量

新增和修订按节点计数。资料关联到主工作后只占一个阅读名额。

### 论文 · 36

- 新增 · B · L3 · [ThinkTime-Bench](https://arxiv.org/abs/2612.48092v1)
- 新增 · B · L2 · [RoboMurphy](https://arxiv.org/abs/2612.47970v1)
- 新增 · B · L2 · [Reflex-RUA](https://arxiv.org/abs/2612.47935v1)
- 新增 · B · L2 · [CellRUA](https://arxiv.org/abs/2612.47752v1)
- 新增 · A · L2 · [Second Nature](https://arxiv.org/abs/2612.47702v1)
- 新增 · B · L2 · [AVeG](https://arxiv.org/abs/2612.48312v1)
- 新增 · B · L2 · [RoGeTA](https://arxiv.org/abs/2612.47917v1)
- 新增 · B · L2 · [World model action replay](https://arxiv.org/abs/2612.47436v1)
- 新增 · B · L2 · [Outcome grounding](https://arxiv.org/abs/2612.47408v1)
- 新增 · B · L3 · [TOWER](https://arxiv.org/abs/2612.47800v1)
- 新增 · B · L2 · [HATSUNE](https://arxiv.org/abs/2612.34118v1)
- 新增 · B · L2 · [Retrieve-then-Steer](https://arxiv.org/abs/2605.10094v3)
- 新增 · B · L2 · [LARGE-TRE](https://arxiv.org/abs/2612.45266v1)
- 新增 · B · L3 · [ActMirror](https://arxiv.org/abs/2612.48047v1)
- 新增 · B · L2 · [MixWorld](https://arxiv.org/abs/2612.47093v1)
- 新增 · B · L2 · [SOLVER](https://arxiv.org/abs/2612.46774v1)
- 新增 · B · L2 · [HY-VLA-Geo](https://arxiv.org/abs/2612.47340v1)
- 新增 · B · L2 · [Rocade](https://arxiv.org/abs/2612.47940v1)
- 新增 · B · L3 · [SPARTA](https://sparta.blog/#scaling-deployment-1)
- 新增 · B · L3 · [Contrapt](https://contrapt.io/bench)
- 新增 · B · L3 · [RUA CrossBench](https://github.com/terrense/rua-crossbench/blob/118ff65fa8f239e4bfbd589d5aedea7a358d6988/docs/ablate32-full/README.md#L1-L69)
- 新增 · B · L3 · [Fast-RUA · Paired LIBERO](https://huggingface.co/datasets/0o0yrl/fast-rua-27b-rl-libero-eval-results/resolve/6db1fe8dd1b93bc5cbf43fe3e45534672413abed/results.jsonl)
- 修订 · A · L2 · [COHERE](https://arxiv.org/abs/2612.27471v3)
- 修订 · B · L2 · [Demonstration repair](https://arxiv.org/abs/2612.36489v2)
- 修订 · B · L2 · [LoopRUA · PhyRC](https://arxiv.org/abs/2612.40549v2)
- 修订 · B · L2 · [AgenDexGrasp](https://arxiv.org/abs/2612.37328v3)
- 修订 · A · L2 · [SCTC](https://arxiv.org/abs/2612.40577v2)
- 修订 · S · L3 · [World-model RL](https://arxiv.org/abs/2612.35592v3)
- 修订 · B · L3 · [Demo2Eval](https://arxiv.org/abs/2612.33436v2)
- 修订 · B · L2 · [DM1-Flash](https://arxiv.org/abs/2612.44337v2)
- 修订 · B · L2 · [Hidden force regimes](https://arxiv.org/abs/2612.32913v2)
- 修订 · B · L2 · [RoboQuiz 1.0](https://arxiv.org/abs/2612.25717v2)
- 修订 · B · L2 · [SKIM](https://arxiv.org/abs/2612.39037v2)
- 修订 · C · L2 · [XR-Harness](https://arxiv.org/abs/2612.26417v3)
- 修订 · B · L2 · [StreamingRUA](https://arxiv.org/abs/2612.37232v2)
- 修订 · C · L1 · [Hidden Solver Dependencies · Withdrawn](https://arxiv.org/abs/2612.32182v2)

### 其他资料 · 1

- 修订 · 关联至 RUABench · [RUABench · GitHub](https://github.com/RLinf/RUABench/blob/6ba72c993056dfe43eaab9995c4ac8523303a6df/ruabench/task/config/motion_prediction/fetch_tool_from_box_dual/task.yaml#L116-L133)
