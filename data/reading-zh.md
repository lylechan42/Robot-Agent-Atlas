# Robot Agent Atlas · 阅读清单 · 2026-12-28

[研究简报](../updates/README.md) · [判断记录](decisions.tsv) · [阅读规则](../AGENTS.md)

共 866 篇论文及报告，282 项关联资料，0 篇论文尚无分级记录。

S 19 · A 61 · B 624 · C 162

本轮 22 条增量中，0 条待判断或复核，其中论文 0 篇。

精选按研究问题比较。B、C 级仍可在全库搜索。


## 关联复评

评级变化 178 篇，复评维持 79 篇，待处理 0 项。

- **Demo-SCORE** · A → B · 阅读优先级 · FOCUS — 插入任务用学生成败识别遮挡，但报告的是多次评测中的最佳值。优先看六项任务中固定保留比例、比较两种补充视觉线索方式的研究。 (2026-12-28 · 触发项 @shortlist · [§§IV, V-A–D, Tables I and III, Apps. A-A, A-F](https://arxiv.org/html/2503.03707v2#S5.T3))
- **Soft-body Real2Sim-Eval** · A → B · 阅读优先级 · YUBI-Real2Sim — 拟合物理参数改善了软体任务的策略相关性，但表中 300 次回放有 62 次判定不一致。附录另报 320 次，差额未解释，适合作为策略选型试验的补充警示。 (2026-12-28 · 触发项 @shortlist · [§§III–IV, Tables I and VIII, Appendix B.2](https://arxiv.org/html/2511.04665v2#S4.T1))
- **LIBERO-CF** · A → B · 阅读优先级 · Start suppression — π₀.₅ 完成熟悉任务的比例为 60.9%，完成新指令的比例只有 13.2%。给出不可执行的请求并检查所有目标，还能检验本该静止时策略会做什么。 (2026-12-28 · 触发项 @shortlist · [§§4–6, 7.3, 8, Tables 2–3 and 6, App. B.1, eval/main_cf.py L178–194 and L257–332](https://arxiv.org/html/2602.17659v3#S5.T3))
- **Sim–real co-training** · A → B · 阅读优先级 · World-model RL — 对齐在不同混合比例下有利有弊，三项真机任务适合查配比。World-model RL 进一步在 228 项真机任务中检验扩量回退。 (2026-12-28 · 触发项 @shortlist · [§4.2, Figs. 5, 7–8, §5.2, Table 2, Appendix D.6](https://arxiv.org/html/2604.13645v1#S4.T2))
- **WorldComposer** · A → B · 阅读优先级 · PyRUA-DataFarm — 50 条真机配 50 条合成示范，场景与物体变体在三项真机任务上有益。适合查应改变哪些因素，比较视觉生成方法时优先看固定动作的试验。 (2026-12-28 · 触发项 @shortlist · [§§3.3, 4.1–4.3, Table 2, Fig. 6b, §5 limitations](https://arxiv.org/html/2604.15805v2#S4.T2))
- **HARBOR** · A → B · 阅读优先级 · Harness² — 复用经验后阶段测试通过 48/50，仍有渲染缺陷漏过自报。Harness² 进一步定位阶段失效怎样影响整程完成。 (2026-12-28 · 触发项 @shortlist · [§§3, 4.3, 5, Table 3](https://arxiv.org/html/2606.08610v1#S4.T3.6.1.8))
- **STAIR** · A → B · 阅读优先级 · DiscoDemo — 六项真机任务分别试验减速与刻意纠偏，帧数仍有差别。适合在已经决定增加动作多样性后，查阅如何记录恢复过程。 (2026-12-28 · 触发项 @shortlist · [§§4.1–4.2, 6 and App. A.3, Table 7](https://arxiv.org/html/2606.15587v3#A1.T7))
- **Guava** · A → B · 阅读优先级 · PARIS — 仿真故障恢复蒸馏改善未见任务，却损害熟悉的推篮任务。PARIS 进一步在撤掉教师后独立测试真机完成情况。 (2026-12-28 · 触发项 @shortlist · [§§2.2–2.3, 3.2, 3.4, Table 2](https://arxiv.org/html/2606.18363v3#S3.SS2.p4.1))
- **RATs** · A → B · 阅读优先级 · ASPIRE — 主动练习在 LIBERO-PRO 胜过随机练习，RoboSuite 双臂交接却退化。ASPIRE 禁止测试时改程序，覆盖更完整的扩库对照。RATs 维持 B，固定执行器对照主动练习、随机练习和不练习。它提供了可用基线，尚不能由选题变化推出规则本身在进步。 (2026-12-28 · 触发项 @shortlist momainf-preview · [§§3.2–3.4, 4.3–4.4, Tables 3–4](https://arxiv.org/html/2606.19419v1#S4.SS4.p1.1))
- **ENPIRE** · A → B · 阅读优先级 · SimEX — 八组真机更快达到 Push-T 目标，也消耗更多词元。排程可查本篇，SimEX 更直接检验限次真机条件下仿真补充了什么。 (2026-12-28 · 触发项 @shortlist · [§§2.1–2.2, 3.1–3.3, 4, Fig. 7](https://arxiv.org/html/2606.19980v2#S3.SS1.SSS0.Px1.p1.1))
- **BATON** · A → B · 阅读优先级 · RoboCombine — 每个任务只用一个探索种子，去掉交接条件后整程成功率从 63.5% 降至 30.4%。这有助于设计记忆，交接状态训练对照则更直接地回答该采哪些数据。 (2026-12-28 · 触发项 @shortlist · [§§3.3, 4.1, 4.3, Table 3](https://arxiv.org/html/2608.16889v3#S4.T3.2.3))
- **InstructMove** · A → B · 阅读优先级 · Start suppression — 目标缺失时仍有 66% 的场景出现举物。两侧停止窗口不同且只报各自比例，配对审查能在相同起点同时检查预期和非预期完成情况。 (2026-12-28 · 触发项 @shortlist · [§§3.3–3.4, 4.1–4.4, Tables 3–5, §5](https://arxiv.org/html/2608.22990v1#S4.T4))
- **RAPID** · A → B · 阅读优先级 · LOGIC — 增加场景变体改善了 RAPID，CaP-Agent0 却略有下降。它提示效果依赖程序表示，等搜索预算的几何分支试验更直接地检验如何构造替代方案。 (2026-12-28 · 触发项 @shortlist · [§§V-A–C, VI-A–B, Table II](https://arxiv.org/html/2609.30249v1#S6.SS2.p1.1))
- **Causeway** · A → B · 阅读优先级 · Talk2Switch — 引导 OpenVLA-OFT 回到熟悉姿态，让新目标成功率从 3.4% 升至 64.5%。这解释了一种恢复机制，更完整的切换试验还会检查哪些先前成果必须保留。 (2026-12-28 · 触发项 @shortlist · [§§III-A–B, IV-A–B, V-A–B, Tables I–II, §§VI–VII](https://arxiv.org/html/2609.30913v1#S5.T1))
- **123 Rounds** · S → A · 阅读优先级 · TouchICL — 接受 57 次修改后，冰箱任务仍为 0/486。长期追踪发现后段技能很少获得可执行的练习起点。单独采样这些起点能否扭转结果，仍缺对照。 (2026-12-28 · 触发项 @shortlist · [§§2–3, 6–7, Figs. 1, 5, Table 5](https://arxiv.org/pdf/2609.31760v1#page=18))
- **FIND** · A → B · 阅读优先级 · COHERE — 456 局仍需 30 次人工恢复，量出了可逆课程剩余的人力成本。COHERE 还检验多台真机采集结束后新智能体能复用什么。 (2026-12-28 · 触发项 @shortlist · [§§III-B–C, IV-B, V, Fig. 3, Table II](https://arxiv.org/html/2609.32069v2#S4.SS2.SSS0.Px3.p1.1))
- **F4R** · A → B · 阅读优先级 · RoboRAS — 对已知故障换新配置，针对性随机化成功 72/80，宽范围随机化为 62/80。它适合局部修正，初始参数分布如何确定则优先看从标定推导的方法。 (2026-12-28 · 触发项 @shortlist · [§§3.2–4.7, Tables 1, 2, 4–5, Fig. 4](https://arxiv.org/html/2609.35575v3#S4.SS2))
- **SimEX** · S → A · 阅读优先级 · RUA-RSI — 用近似仿真回放真机失败来筛选补丁，在限次真机试错下检验三个任务，补上从预演到部署的证据，复位仍靠人工。 (2026-12-28 · 触发项 @shortlist · [§§2.2–2.4, 3.1–3.3, Table 1](https://arxiv.org/html/2609.38982v1#S3.SS3.p2.1))
- **ECT** · A → B · 阅读优先级 · DiscoDemo — 四种布局让新位置成功数从 3/40 升至 30/40，再加配对损失才到 35/40。它把多样性问题细化到语言捷径，覆盖的布局有限。 (2026-12-28 · 触发项 @shortlist · [§5.2, Tables 2–4 and Appendix H.1, fixed-budget UR5e experiment](https://arxiv.org/html/2609.39971v1#S5.SS2.p1.1))
- **Recova** · A → B · 阅读优先级 · Judgment-in-the-Loop — 四项真机任务中，加入恢复后，成功率从 DAgger 训练后的 77.5% 升至 87.5%。采集时的干预率排除了人工丢弃的回合，完整成本难以比较。 (2026-12-28 · 触发项 @shortlist · [§§3.1–3.4, 4.2, Table 3, Fig. 4](https://arxiv.org/html/2610.01178v1#S4.SS2.SSS0.Px2.p1.1))
- **OpenRUA** · A → B · 此前证据复核 · OpenRUA 仍覆盖机器人软件接口与脚本编辑权限的作用，mini-RUA 在两侧共用同一接口。 阅读优先级 · RUIBench — 可编辑的 ROS 2 脚本在 CaP-Bench 和 LIBERO-PRO 分别达到 99% 和 87%。这些仿真基线便于复用，单项接口设计的贡献仍难区分。 (2026-12-28 · 触发项 @shortlist mini-rua · [§3, Table 1, §5](https://arxiv.org/html/2610.02459v1#S4.SS2.p2.1))
- **Skill2Real** · A → B · 阅读优先级 · COHERE — 固定接口下增加组合层改善四项真机任务。COHERE 还检验长时间自主采集后，新智能体拿到库能否复用。 (2026-12-28 · 触发项 @shortlist · [§§3.1–3.4, 4.4, 5.2, Table 1](https://arxiv.org/pdf/2610.02788v2#page=8))
- **WAMJET** · A → B · 阅读优先级 · OmniDive · Streaming — 指导式优化比独立优化的热推理更快，缺搜索成本和逐局结果。OmniDive 直接检验加快动作替换的局限。 (2026-12-28 · 触发项 @shortlist · [§§IV-B–C, V-A–E, VI, Tables II–V, Fig. 3](https://arxiv.org/html/2610.03797v3#S5.T2))
- **EmbodiedSmith** · A → B · 阅读优先级 · DiscoDemo — 20 小时内混合布局改善了随机场景，却损害了简单场景，适合查旧任务回退。比较教师行为多样性时，固定成功示范数的试验更直接。 (2026-12-28 · 触发项 @shortlist · [§§4.2–4.3, Tables 3–4](https://arxiv.org/html/2610.07969v1#S4.T4))
- **USDCraft** · A → B · 阅读优先级 · Narcissus — 抽屉仿真两组都是 20/20，真机却是 0/20 和 18/20。这是迁移失效的鲜明例证，分阶段接触调试还追踪了从失败到标定及跨布局复测的过程。 (2026-12-28 · 触发项 @shortlist · [§§3–4, Table 4 and App. E](https://arxiv.org/html/2610.11322v1#S4.T4))
- **SpatialHarness** · A → B · 阅读优先级 · VerifLM — 对推演场景做校正，两项任务的真机直接控制平均成功率从 33.3% 提到 43.3%。汉诺塔仍是 6.7%，跨任务收益证据有限。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.3, 4.1, 4.3, Table 3](https://arxiv.org/html/2610.12457v2#S4.SS3.p3.1))
- **LIBERO-Industry** · A → B · 阅读优先级 · DeployBench (Factory) — 初始库存已获 12.31% 的槽位得分，π₀.₅ 终局得分仅 12.5%。这个例子揭示了库存偏差，追踪产出留存与停滞更能反映整单交付。 (2026-12-28 · 触发项 @shortlist · [§§3.4–3.5, 4.1–4.4, Table 3, Fig. 4, Apps. C.2, E.4](https://arxiv.org/html/2610.16782v2#S4.SS2.p1.1))
- **SEAR** · A → B · 阅读优先级 · ToyBlocks — 加长会话让 Sol 提高 2.9 分，另外四个模型提高 14.5–31.9 分。这项时间预算对照很重要，用全新智能体验收修订后的文档则更能定位传递了什么。 (2026-12-28 · 触发项 @shortlist · [§§2.4, 3.1–3.2, Table 5](https://arxiv.org/html/2610.18792v2#S3.SS1.p4.1))
- **Who Improves the Robot?** · A → B · 阅读优先级 · Grounded RSI — 综述给出递归改进的配对判据。Grounded RSI 实际改写提案流程，说明汇总成功数为何会夸大证据。 (2026-12-28 · 触发项 @shortlist · [§§2.1, 2.3, 6.2, Definition 2, Fig. 3](https://arxiv.org/html/2610.18842v1#Thmdefinition2))
- **AutoRSR** · A → B · 阅读优先级 · PyRUA-DataFarm — 简化接触的设置中，100 条合成示范落后于 100 条遥操示范，增至 1,000 条才反超。要改进现有轨迹，五项任务固定条数的渲染对照更直接。 (2026-12-28 · 触发项 @shortlist · [§§III-C–D, IV-A–D, Tables I–V, VII–VIII](https://arxiv.org/html/2610.20336v1#S4.T1))
- **AdaRSI** · A → B · 阅读优先级 · EdgeRunner — 先改调用再更新权重，暴露了洗水果退化。两类改动前后叠加，EdgeRunner 直接比较固定时间内如何分配训练。 (2026-12-28 · 触发项 @shortlist · [§§4.1–4.3, 5.3, Tables 4–5](https://arxiv.org/html/2610.20474v2#S5.SS3.SSS0.Px3.p1.1))
- **How-level instructions** · A → B · 阅读优先级 · ReSteer — 纠正建议与反向建议分别救回 12.8% 和 11.8% 的失败试验。每次都从头开始，无法判断动作已经展开后策略能否听从纠正。 (2026-12-28 · 触发项 @shortlist · [Table 1, §§4.1–4.3 and §6. run_stage_rollout.sh lines 16–22](https://arxiv.org/html/2610.21251v2#S3.T1))
- **LIBERO-Dynamic** · A → B · 阅读优先级 · OmniDive · Streaming — 队列深度从 6 增至 16 都没有耗空，成功率却从 48.4% 降至 39.3%。实验只设 147 毫秒固定延迟，主要适合研究队列长度。 (2026-12-28 · 触发项 @shortlist · [§§3, 4.2, 5, Fig. 4, App. A](https://arxiv.org/html/2610.24579v1#S4.SS2.p3.1))
- **Diagnosis-Guided Adaptive Recovery** · A → B · 阅读优先级 · PCW — 局部修复结合重规划，在 891 个受扰样例中成功 79.01%。重点是比较应对预设扰动的方案，未单独检验已完成的子目标失效后能否察觉。 (2026-12-28 · 触发项 @shortlist · [§§III–VI, Tables I–V, v1 App. B Table S6](https://arxiv.org/html/2611.04226v2#S5.T2))
- **Code-as-Policy retry study** · A → B · 阅读优先级 · SCALPEL — 两项主任务中，错配标签与固定提示挽回比例相同。它适合研究重试提示，SCALPEL 还测了局部检查节省的时间与漏掉的失败。 (2026-12-28 · 触发项 @shortlist · [§§3.1–4.5, Table 2, Apps A.1, C.2–3](https://arxiv.org/html/2611.06863v1#S4.T2))
- **HITCH** · A → B · 阅读优先级 · TSAF — 每项加十条教师轨迹，在熟悉套件上达到 98.9%，留出成功率却降至 28.8%。相机和指令经过修改，跨套件的迁移结论受限。 (2026-12-28 · 触发项 @shortlist · [§§III-B–E, IV-A, IV-C–D, V, Table II](https://arxiv.org/html/2611.08039v1#S4.T2.2.5))
- **Skills and curriculum** · A → B · 阅读优先级 · ToyBlocks — 按技能反馈平均成功率为 52%，按整局反馈为 25%，但一项包装任务偏偏整局反馈更好。该研究帮助设计反馈，文档实验还单独控制了示例供给和实验预算。 (2026-12-28 · 触发项 @shortlist · [§§4, 5.3–5.4, Table 2, Fig. 10](https://arxiv.org/html/2611.09030v1#S5.T2.6.1.3))
- **ACE-CaP-0** · A → B · 阅读优先级 · SimEX — 按需仿真在插充电器上占优，但各流程只开发一次。30 次重复测的是该份程序的可靠性。SimEX 在三项真机任务上检验了失败回放。 (2026-12-28 · 触发项 @shortlist · [§§2.2, 3.3, Fig. 4](https://arxiv.org/pdf/2611.16872v1#page=5))
- **Agentic-Teacher** · A → B · 阅读优先级 · Targeted Trajectory Repair — 保留学生前缀的做法在 LIBERO-10 优于整条示范，在三项 RoboCasa 任务上两者均为 30%。它补充了修复的适用边界，优先看另有六项真机检验的后缀修复。 (2026-12-28 · 触发项 @shortlist · [§§III-B–C, IV-A–D, V, Tables I–V, Fig. 4 and v2 Table I](https://arxiv.org/html/2611.17394v3#S4.T2))
- **Grid · Agentic Robotics** · A → B · 阅读优先级 · Embodied First Exam — Grid 区分指令受理、运动结束和物理效果，适合查概念。Embodied First Exam 用配对试验量化开放不同接口的价值。 (2026-12-28 · 触发项 @shortlist · [§2 Fig. 5, §§3.3, 4.3](https://arxiv.org/html/2611.18359v3#S4.SS3.SSS0.Px5.p1.1))
- **PEAR** · S → A · 阅读优先级 · PRIME — 固定场景只换任务，测动作模型是否遵循意图，补足 PRIME 改变环境种类的实验。训练条件同时改变，不能把收益全算给强化学习。 (2026-12-28 · 触发项 @shortlist · [§§3–5, Fig. 4b](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1))
- **SR-VLA** · A → B · 阅读优先级 · OmniDive · Streaming — 选择性缓存修复使成功率从 87.3% 恢复到 96.9%，同时增加了等待。这里只测动作块之间的空等，整程耗时和真机收益仍待验证。 (2026-12-28 · 触发项 @shortlist · [§§III–IV, Tables III–V, Fig. 6](https://arxiv.org/html/2611.22356v2#S4.SS3.p1.1))
- **Hidden Variables in Robot Data** · A → B · 阅读优先级 · FOCUS — 先搜索再选臂使选臂正确率达到 100%，整程只完成 60%。它揭示示范者预知目标这一种信息差，通用筛查则优先看跨任务的补充视角试验。 (2026-12-28 · 触发项 @shortlist · [§4.1, Fig. 12, Table 6](https://arxiv.org/html/2611.22388v1#S4.T6))
- **AgenticTask** · A → B · 阅读优先级 · RoboSimReady — 249 项复合任务仅一项具有连续执行证据，暴露了生成清单的记录缺口。受控的开合试验还能直接测量交互失败。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.3, 4.2–4.6, Tables 1–4, App. A](https://arxiv.org/html/2611.26046v3#S4.T1))
- **Tripwire** · A → B · 阅读优先级 · PCW — 允许修改中断条件后，完成率从固定触发条件下的 33.3% 提至 38.7%。原地不动也能提高安全分，误停代价仍未厘清。 (2026-12-28 · 触发项 @shortlist · [§3, §4.4, Table 2](https://arxiv.org/html/2611.27182v4#S4.SS4.SSS0.Px1.p1.1))
- **DeRail** · A → B · 阅读优先级 · ReSteer — 夹爪未施加额外偏移时，收到静止指令后仍有 98% 的试验打开抽屉。该试验揭示语言叫停的局限，改令补救方案则在别的任务上测试。 (2026-12-28 · 触发项 @shortlist · [§§3–4, Tables 1–3, Appendices C.2, C.4, D.4 Table 14, H.2, I.3 Tables 41–42](https://arxiv.org/html/2611.28803v1#A4.T14))
- **RoboLiveMem** · A → B · 此前证据复核 · RoboLiveMem 的隐藏事件和诱饵仍能检验是否在执行前复查。随机场景无法单独测出该决策。 阅读优先级 · RUA-Forget — 重看目标让 Opus 成功率从 61.5% 升至 97.1%。取消动作后还有一次不计入原预算的决策机会，难以单独归因于记忆。 (2026-12-28 · 触发项 @shortlist orasim · [§§3.4, 5.1–5.4, 6, Tables 3, 5 and 11](https://arxiv.org/html/2611.30047v1#S5.T5))
- **RoboHarness-Zero** · A → B · 阅读优先级 · Smoke Before Fire — 200 个配对场景中新增成功 37 局，其中 10 局未干预，固定重发就能复现其中 9 局。该对照有助于解释特定监督器的收益，跨策略迁移还需重调停滞判据。 (2026-12-28 · 触发项 @shortlist · [§§3.5–3.7, 4.1, 4.5–4.6, Table 6](https://arxiv.org/html/2611.30550v1#S4.SS5.p2.1))
- **RoboUniverse-10K** · A → B · 阅读优先级 · PRIME — 约 1.7 万条工具调用轨迹使 500 项任务成功率从 0.8% 升至 21.2%，说明训练可行。要判断更多环境的独立贡献，优先看固定更新次数的对照。 (2026-12-28 · 触发项 @shortlist · [§§2.3, 3.1, 4.1–4.2, Fig. 9, Table 3](https://arxiv.org/html/2611.31002v1#S4.T3.6.1.3))
- **Real2Worlds2Real** · A → B · 阅读优先级 · PRIME — 固定 1,000 条示范再增加场景数，有助于理解叠杯训练。优先看固定更新次数、在两个外部套件上检验环境扩充收益的研究。 (2026-12-28 · 触发项 @shortlist · [§§3.1–3.3, 4.2, Fig. 4](https://arxiv.org/html/2611.31098v2#S4.SS2.SSS0.Px2.p1.1))
- **PyRUA-Dex** · S → A · 阅读优先级 · EdgeRunner — 五项任务去掉中途恢复后成功率从 54.2% 降至 14.4%。它直接测出开发时保存状态的价值，每组只搜一次且不限预算，难分离算力影响。 (2026-12-28 · 触发项 @shortlist · [Table 2, §§3.3, 4.1, 4.3 and 5, Tables 4–5, Appendix A](https://arxiv.org/html/2611.33144v2#S4.T2))
- **Lab2Sim** · A → B · 此前证据复核 · Lab2Sim 保留 A，移除仿真适配后能从操作测试看到漏液。LabReplica 提供资产清单与检查记录，尚缺同类下游验证。 阅读优先级 · SimuGuard — 去掉仿真适配后视觉评分不变，一个工作区的漏斗却从侧面漏液。这能诊断导入问题。配合无异常对照的接触回放更能说明物理变化怎样影响策略成败。 (2026-12-28 · 触发项 @shortlist labreplica · [§§3.2, 4.1–4.2, Tables 1–5 and Appendix C](https://arxiv.org/html/2611.33705v1#S4.T4))
- **RoboEvo²** · A → B · 阅读优先级 · PARIS — 独立策略经八轮训练明显改善，数据和框架也同时变化。PARIS 在真机上直接对照人工纠正和无纠正两组。 (2026-12-28 · 触发项 @shortlist · [§§3.3, 4.1](https://arxiv.org/html/2611.34675v1#S4.SS1.p2.1))
- **STRING** · A → B · 阅读优先级 · mini-RUA — 两台 YAM 机械臂上，完整框架成功 100/200，撤去后仅 5/200。事件提取和在线纠错同时变化，跨模型配对更适合检验框架优势能否迁移。 (2026-12-28 · 触发项 @shortlist · [§§3.3–3.7, 4.2–4.3, Tables 3–4 and 8–13](https://arxiv.org/html/2611.39251v2#S4.T3))
- **RoboAgentLab** · A → B · 阅读优先级 · RoboRSI — RoboAgentLab 串起试演和候选版本，但两种接口都是 9/9，后续验收缺独立迁移标签。RoboRSI 给出实际技能变化后的配对回退。RoboAgentLab 保持 B，适合查阅候选版本追踪。两套平台记录的练习方案都需要在新任务上验收。 (2026-12-28 · 触发项 @shortlist momainf-preview · [§6 p.34, Fig.13 p.35, App. B.1–B.3 pp.76–77 · 908d969e8 vs 04b86412e · HF 4583ac36 / 878e701a · roboagentlab-zh.md](https://arxiv.org/pdf/2611.39431v1#page=77))
- **Harness²** · S → A · 阅读优先级 · EdgeRunner — 全教师 28/28，最后两段换成早期学生策略后 0/28。它补足选段之后的交接诊断，证据限于 14 种布局。 (2026-12-28 · 触发项 @shortlist · [§§3.3–3.4, p.9 Table 4](https://arxiv.org/pdf/2611.41846v2#page=9))
- **ORCAs** · A → B · 阅读优先级 · Agentic Data Curation — 两项堆叠任务把编写专家的耗时计入每项采集 1,000 条示范的成本。适合估算冻结生成器的开销，学生错误如何推动改写则优先看覆盖更多任务的研究。 (2026-12-28 · 触发项 @shortlist · [§§III-B–E, IV-D, V, Table III](https://arxiv.org/html/2612.00846v1#S4.SS4.p2.1))
- **Kairos 3.2** · A → B · 阅读优先级 · Judgment-in-the-Loop — 固定执行器，加监督提升 7.8 个百分点，再用预测筛选只多 0.7 点。后者缺少配对不确定性估计，也没有验证下次部署能保留什么。 (2026-12-28 · 触发项 @shortlist · [§5.2 and §5.3, Tables 6 and 8](https://arxiv.org/html/2612.00978v1#S5.T8))
- **BypassBench** · A → B · 阅读优先级 · Start suppression — 描述冲突时，增加禁令仅使早期选择率从 50.2% 变为 50.8%。第 20 步的夹爪距离只诊断早期接近，统计全部已达成目标能覆盖更多非预期行为。 (2026-12-28 · 触发项 @shortlist · [§§3.1–4.1, Table 2, Apps A–C, Tables B and L, §5](https://arxiv.org/html/2612.01192v1#S3.T2))
- **CAST** · A → B · 阅读优先级 · DiscoDemo — 同时筛查回放有效性与行为覆盖，按表反推真机通过 74/120。样本池有一半刻意加入压力条件，适合研究目标域回放，多样性主线优先看生成端的对照。 (2026-12-28 · 触发项 @shortlist · [§§IV–V, §V-A5, Tables II–IV](https://arxiv.org/html/2612.01738v1#S5.T4))
- **GigaEvo** · A → B · 阅读优先级 · SCALPEL — 熟悉厨房仅换初态就从 86/90 降至 51/90，八批新厨房又参与了选版。SCALPEL 直接将局部验收与完整运行核对。 (2026-12-28 · 触发项 @shortlist · [§§3.3–3.4, 4.2, Table 2](https://arxiv.org/html/2612.02290v2#S4.SS2.SSS0.Px2.p1.1))
- **Policy audit** · A → B · 阅读优先级 · Embodied First Exam — 特权感知与重试在分歧场景上胜负为 443 比 135，按配置合并后缩至 23 比 16。这提醒人们同一程序的多次测试并不独立。更广的配对任务更适合判断权限的作用。 (2026-12-28 · 触发项 @shortlist · [§§3, 6, Fig. 5, §9](https://arxiv.org/html/2612.02930v1#S6.SS0.SSS0.Px4.p1.1))
- **USDCraft v2** · S → A · 阅读优先级 · Litchi — 用同一最终验收器重测两版编译器，部分分离了资产改进与判据变化。求解器研究之外，这项直接检验了智能体也能修改验收器时的归因问题。USDCraft v2 保留 A，关键是用同一最终检查器重测两版编译器。选题规则的设计尚不能代替这个对照。 (2026-12-28 · 触发项 @shortlist momainf-preview · [§§3.2, 4.1–4.7, Tables 3, 5 and 18–19, App. D](https://arxiv.org/html/2612.03411v1#S4.T5.fig1))
- **ActiveMoMa** · A → B · 阅读优先级 · PCW — 增加经过验证的恢复标签能改善三项难题的成绩。每个快照只试有限种方案，中位数为十种，搜索失败仍难证明任务无法恢复。 (2026-12-28 · 触发项 @shortlist · [§3, Table 1, §5](https://arxiv.org/html/2612.03729v1#S4.SS4.p2.1))
- **SimSure** · A → B · 阅读优先级 · RoboCodeVerse — 按夹爪能力挑选资产让抓放成功率从 23% 升至 45%。两组示范产量不同，开合判据仅需 15% 行程，更适合在资产验收之后查本体适配筛选。 (2026-12-28 · 触发项 @shortlist · [§§3–4.3, Tables 1, 3, Supplement S8](https://arxiv.org/html/2612.04156v1#S4.T3))
- **DexScale** · A → B · 阅读优先级 · RUA-R1 — 常驻仿真让首次更新从 423 秒缩至 28 秒，缓冲区仍有旧奖励。RUA-R1 把调度的影响追到最终训练分布。 (2026-12-28 · 触发项 @shortlist · [§§III-D, V-A, Fig. 2](https://arxiv.org/html/2612.04162v2#S5.SS1.p2.1))
- **MXI SimWorld** · A → B · 阅读优先级 · VerifLM — 偏移搜索在十个新布局里改善一个，五个中止。受控测试里两种几何基线全过，仍难确认部署时额外仿真搜索的收益。 (2026-12-28 · 触发项 @shortlist · [§§3.1–4.5, Tables 3–4, 6 and 8–9, Apps. A and C](https://arxiv.org/html/2612.04911v3#S4.SS3))
- **LoopEngine** · A → B · 阅读优先级 · PARIS — 同预算下复用失败尝试胜过只复用成功轨迹，真机仍需人复位和标注。PARIS 另测撤掉协助后的学生表现。 (2026-12-28 · 触发项 @shortlist · [§§3–4, Table 2, Fig. 6, App. D Tables 9–11](https://arxiv.org/html/2612.06147v1#S4.T2))
- **BennuFork** · A → B · 阅读优先级 · TwinTrial — 同一插入程序重跑批次均分从 10 到 100 不等，支持在三种布局上交错复测。更广的真机可重复性对照优先看 TwinTrial。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.3, 7.2, Figs. 11–12, §8](https://arxiv.org/html/2612.07080v2#S7.F11))
- **Cléo** · S → A · 阅读优先级 · EdgeRunner — Cléo 串起教师接管、学生训练和部署。各版真机使用的物体不同，难以归因。决定在哪一段投训练预算，EdgeRunner 的对照更直接。 (2026-12-28 · 触发项 @shortlist · [§§3.1–3.4, 4.1, 5, Figs. 6–7, 12–13](https://arxiv.org/html/2612.07934v1#S4.F7.sf2))
- **LAGEN** · A → B · 阅读优先级 · RUABench — 回报平均误差从独立采样延迟时的 4.58 个百分点降到模拟成串延迟时的 3.81 点。但拦截任务没有优势，复杂时序模型的适用性取决于任务。 (2026-12-28 · 触发项 @shortlist · [§§2.2, 3.1–3.4, Fig. 4, §7 and 750 public run pairs](https://arxiv.org/html/2612.08038v1#S3.F4))
- **EmbRSI-Bench** · A → B · 阅读优先级 · TouchICL — 移植脚本化改进器使后续通过数从 684 升至 837，旧技能损失也从 306 升至 435。模型未提交新改进器，判断实际技能修改的收益优先看冻结技能库的逐版对照。 (2026-12-28 · 触发项 @shortlist · [§§2.2, 3.1, 3.3, 5.2, Table 3, §6](https://arxiv.org/html/2612.08379v1#S5.T3.2.4))
- **Replay Consistency** · A → B · 阅读优先级 · Emelia — 用状态回放选 25 条补充示范，成功率为 67%，像素检查为 41%。生成过程复用了测试位置，跨场景外推依据弱于独立引擎验证。 (2026-12-28 · 触发项 @shortlist · [§§4.1–4.2, 5.1–5.4, 6, Figs. 3 and 6](https://arxiv.org/html/2612.08489v1#S5.F3))
- **Code as DAgger** · A → B · 阅读优先级 · Targeted Trajectory Repair — 堆叠成功率从 52% 升至 70% 时，每项任务多了 1,000 条仿真纠正数据。比较如何修复时，优先看最终轨迹数一致的对照。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.4, 4.3, 4.6, Tables 2–3](https://arxiv.org/html/2612.10332v1#S4.T3))
- **Anydev-Auto** · A → B · 阅读优先级 · OmniDive · Streaming — 一次融合少启动 4,320 个内核却拖慢整模型。OmniDive 进一步检验更快替换动作能否改善新扰动下的恢复。 (2026-12-28 · 触发项 @shortlist · [§§1, 3.2–3.4, 4.1–4.4, Fig. 3, Table 5, App. B](https://arxiv.org/html/2612.10445v2#S4.F3))
- **The Illusion of Success** · A → B · 阅读优先级 · Emelia — 相同时长下，插入停顿得 4.4%，均匀减速得 46.2%。这是过程质量中的一个具体时序问题，真机只测了剪除停顿，尚未区分必要等待。 (2026-12-28 · 触发项 @shortlist · [§§IV-A, V-A, V-D, Tables I–III](https://arxiv.org/html/2612.10781v1#S4.T1))
- **Kinex** · A → B · 阅读优先级 · ASPIRE — 一份冻结库让四个新模型受益，适合研究更换执行器。ASPIRE 固定模型改变库覆盖范围，并禁止测试时继续调试。 (2026-12-28 · 触发项 @shortlist · [§§3.3, 5.2–5.4, Figs. 8, 11, 14, Table 2, App. E.1](https://arxiv.org/html/2612.12448v1#S5.SS3.SSS0.Px3.p1.1))
- **Asynchronous execution energy** · A → B · 阅读优先级 · OmniDive · Streaming — 两种调度方式在 246 次真机尝试中都完成 204 次。能耗比区间跨过 1，且只测计算部分，更适合用来研究单项任务成本。 (2026-12-28 · 触发项 @shortlist · [§§II–V, Study 3, Tables I–II, Fig. 3](https://arxiv.org/html/2612.12567v1#S4.T1))
- **PreFlight** · A → B · 阅读优先级 · BiGym 2.0 — 多成功 1 局仍在普通重跑的 −10 至 +6 局波动内。这个结果提示要考虑采样误差，重复独立开发还能测出所生成控制器本身的差异。 (2026-12-28 · 触发项 @shortlist · [§§3, 4.4–4.5](https://arxiv.org/html/2612.12919v1#S4.SS4.SSS0.Px1.p1.1))
- **Robota-RSI** · A → B · 阅读优先级 · RoboRSI — 技能库合并后在开发集挽回 67 例、丢失 30 例。RoboRSI 另有 600 对起点的消融和可核对的验收规则。 (2026-12-28 · 触发项 @shortlist · [§§2, 4.2, Table 2](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1))
- **CoEvoDAgger** · A → B · 阅读优先级 · StED — 局部修复后交还控制权得 45.3%，全程接管得 41.0%。它把分支采样细化到何时交还控制权，只测了一种学生架构和两轮迭代。 (2026-12-28 · 触发项 @shortlist · [§§III-B–E, IV-B, V, Table II](https://arxiv.org/html/2612.13474v1#S3.T2.8.1.3))
- **VLA-HIL** · A → B · 阅读优先级 · AsyncRoboSim — 提高板端频率缩短了延迟，抓取与推动成绩却一降一升。每项只有 15 个起点，时钟模式也未明确，尚不足以判断真机迁移效果。 (2026-12-28 · 触发项 @shortlist · [§§IV-A–B, V-A–B, Table I, Fig. 5](https://arxiv.org/html/2612.13613v2#S5.F5))
- **SimNet++** · A → B · 阅读优先级 · RoboSimReady — 几何对齐减小了扫描误差，稳定比例却从 44.8% 降至 41.9%。这揭示了造景取舍，仅两次策略展示仍不足以估计整批场景的交互成功率。 (2026-12-28 · 触发项 @shortlist · [§5.2 Table 5, §5.3 and Tables 2–4](https://arxiv.org/html/2612.13621v1#S5.T5))
- **CaP-Safe** · A → B · 阅读优先级 · Judgment-in-the-Loop — 修复一条包装规则后，学生策略安全分从 0.58 升至 0.95。每版部署 20 次，揭示了只按完成筛选示范的风险，尚未跨任务验证。 (2026-12-28 · 触发项 @shortlist · [§§3.3, 5.2, App. C.2, Fig. 8, Table 9](https://arxiv.org/html/2612.13899v1#S5.SS2.p2.1))
- **PACE** · A → B · 阅读优先级 · ALTER — 交换碗的位置使正确率跌到零，权重不变重测也有 24/150 次翻转。它为 ALTER 的多次编辑对照补充噪声检查。 (2026-12-28 · 触发项 @shortlist · [§§III-A, IV-B–C, V-C–E](https://arxiv.org/html/2612.14682v1#S5.SS3.p1.1))
- **Robot Daily Exam** · A → B · 阅读优先级 · SimAudit — 960 个工作日中，模拟用户和物理判据有 410 天意见不同。观测不全可能造成偏差。在留存轨迹上验证反例，能更具体地指导验收器修复。 (2026-12-28 · 触发项 @shortlist · [§§3.4–3.5, 6.3, 7, Appendix B, Table 7](https://arxiv.org/html/2612.15352v1#A2.T7.4.1.4))
- **Emelia** · S → A · 阅读优先级 · FOCUS — 筛查动作质量对训练引擎成绩影响很小，跨到 MuJoCo 却从 40.7% 升至 74.1%。过程验收补足了观测筛查，真机换过部署策略，增益只适用于跨引擎对照。 (2026-12-28 · 触发项 @shortlist · [§§III-A, IV-A–D, Tables I–II, Fig. 5](https://arxiv.org/html/2612.16207v1#S4.SS2.p1.1))
- **ReCaP** · A → B · 阅读优先级 · Smoke Before Fire — 可续跑程序让 80% 的调用回到指定阶段。这个指标衡量交还控制权的过程，最终任务救回和损失多少仍需另测。 (2026-12-28 · 触发项 @shortlist · [§III-A, §IV, §V-B, Fig. 4](https://arxiv.org/html/2612.17848v1#S5.SS2.p2.1))
- **Recovery practice** · A → B · 阅读优先级 · Judgment-in-the-Loop — 三轮装配练习把留出仿真成功率从 45.0% 提到 71.7%。只有齿轮啮合单独检验练习生成器，难以推广到其他任务的训练样本选择。 (2026-12-28 · 触发项 @shortlist · [§§3.3–3.5, 4.2–4.4, Fig. 4, Tables 1–2](https://arxiv.org/html/2612.18043v1#S4.SS2.SSS0.Px4.p1.1))
- **Observation timing** · A → B · 阅读优先级 · RUABench — 54 条指令有 50 条选对方向，只有 30 条仍留有成功路径。穷举依赖确定性恢复、有限动作集和固定时域，适合诊断受限场景。 (2026-12-28 · 触发项 @shortlist · [§§2–3, Figs. 2–3, §7](https://arxiv.org/html/2612.18240v2#S3.p1.1))
- **DemoEvo** · A → B · 阅读优先级 · SCTC — 网线插入从真值位姿换成视觉后由 48/50 降至 19/50。它揭示部署失效，分别限制编码器和控制器修改范围的试验更系统地回答该改哪里。 (2026-12-28 · 触发项 @shortlist · [§§4.2–4.4, 6.2, 7, Table 1](https://arxiv.org/html/2612.19550v2#S6.SS2.SSS0.Px3.p1.1))
- **CAESR-Bench** · A → B · 阅读优先级 · Video2World — 11 个智能体各对 60 项任务做两次限时一小时的尝试。各类别题目和量尺不同，难以追踪同一副本从重建到控制的效果。配对世界互换程序能直接检验这一环。 (2026-12-28 · 触发项 @shortlist · [§§3.1–3.5, Table 1 and §6](https://arxiv.org/html/2612.19738v1#S4.T1))
- **OPAL for VLA** · A → B · 阅读优先级 · Grounded RSI — 调好学习率的固定方案在四套任务上胜过在线改优化器。信号改动只在一个开发种子试过，Grounded RSI 还按独立运行检验提案流程。 (2026-12-28 · 触发项 @shortlist · [§§3–5, 9, Table 3, pp. 5–11, 20](https://arxiv.org/pdf/2612.22083v1#page=9))
- **Planner context** · A → B · 阅读优先级 · RoboCombine — 用规划器文本训练让 π₀.₅ 在 RoboMME 上从 15.4% 升到 52%，但在 RoboCasa365 上相对单用指令没有明显优势。判断技能组合效果优先看按序完成的测试。 (2026-12-28 · 触发项 @shortlist · [§§4–5, Tables 3, 4a, 36](https://arxiv.org/pdf/2612.23105v1#page=12))
- **INVAR** · A → B · 阅读优先级 · PyRUA-DataFarm — 成对渲染训练出可复用编码器。放瓶任务两种方法仿真均为 54%，真机分别为 83% 和 46%。评估渲染本身时，五项任务固定动作的对照更直接。 (2026-12-28 · 触发项 @shortlist · [§§3–5, Tables 1, 5–7, 13, Appendices A and B.2](https://arxiv.org/html/2612.23888v1#S4.T1))
- **UW-Evolve** · A → B · 阅读优先级 · Grounded RSI — 去掉自改进层未降低准确率，18 次提案只采纳两次。Grounded RSI 还检查安全条件，并将独立开发运行作为统计单位。 (2026-12-28 · 触发项 @shortlist · [§§3.3, 4.1, 4.3, Table 3, Fig. 4c](https://arxiv.org/html/2612.23990v1#S3.T3.5.1))
- **Online grading** · A → B · 阅读优先级 · Smoke Before Fire — 同一在线评判器的采样频率从 10 Hz 降至 1 Hz，成功数从 41 降到 6。另测恢复时允许暂停，实时干预的净收益仍不清楚。 (2026-12-28 · 触发项 @shortlist · [§§3.1, 4.5, Tables 7–8, §5](https://arxiv.org/html/2612.24607v1#S4.T8))
- **PokeBot** · A → B · 阅读优先级 · RoboRAS — 拟合时加入实测力，运动误差中位数从 75.2 降至 20.4 毫米。测试对已拟合的物体回放实测力，还未检验按这些参数训练出的策略。 (2026-12-28 · 触发项 @shortlist · [§§3.3–4 and 6–7, Fig. 14, Tables 1–2 and 4, Appendices C–D](https://arxiv.org/html/2612.25144v1#A4.T2))
- **SkillGEM** · A → B · 阅读优先级 · ASPIRE — 冻结技能迁移到七件新衣，机制消融只在一件衣服上各试五次。ASPIRE 更清楚地区分复用覆盖面与测试时继续练习。 (2026-12-28 · 触发项 @shortlist · [§§3.3–3.4, 4.2, 4.4, Fig. 8, Table 1](https://arxiv.org/html/2612.25417v1#S4.SS2.SSS0.Px2.p1.1))
- **RoboQuiz 1.0** · A → B · 阅读优先级 · mini-RUA — 共享接口修改后，三个执行器各在 25 个留出用例上提高，但一个中间版本曾令三者在开发集全部退步。更大规模的逐起点配对能更清楚地定位更换框架后的损失。 (2026-12-28 · 触发项 @shortlist · [§§5.1–5.3, Table 12](https://arxiv.org/html/2612.25717v1#S5.T12.9.12))
- **LIBERO-Belt** · A → B · 阅读优先级 · RoboClock — 固定延迟 320 毫秒时，延长动作块消除了队列耗尽后的末动作重复，成功率从 31.9% 升至 77.5%。固定延迟且首次推理免费，另一项计时对照则按实测推理时间计费。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.4, 5.2, 5.5, 5.7, Tables C1, G1, Fig. 4](https://arxiv.org/html/2612.25945v1#A7.T1))
- **StreamRUA** · A → B · 阅读优先级 · LiveRUA — 带监控的阻塞执行和流式执行都完成十次改令中的七次。响应最快的设置还改变了推理强度，难以从这组小样本分离流式执行的收益。 (2026-12-28 · 触发项 @shortlist · [v2 §§3–5, Tables 3–6, App. A Table 9](https://arxiv.org/html/2612.26902v2#S4.T5))
- **Ego2Robot** · A → B · 阅读优先级 · Emelia — 一条原始示范在 750 局仿真中产生 114 次终点命中，有效完成却为零。这个案例揭示终点判分的盲点，过程筛查研究还检验了动作质量能否跨引擎迁移。 (2026-12-28 · 触发项 @shortlist · [§§3.2, 4.6–4.7, Table 3](https://arxiv.org/html/2612.28251v1#S4.SS6.p3.1))
- **RAC-Nav** · A → B · 阅读优先级 · RUABench — 64 局人群导航中，10 Hz 防护使安全抵达率达到 32.8%。若计入全部接触则只有 17.2%，结论对导航判分口径很敏感。 (2026-12-28 · 触发项 @shortlist · [§§5.2–5.3, Table 4, Fig. 9](https://arxiv.org/pdf/2612.28726v1#page=19))
- **PEAR-Go** · A → B · 阅读优先级 · PEAR — 示范用于构造阶段起点，LIBERO 从 73.4% 到 76.5%。硬件和截断长度差异削弱了增量归因，优先读原版换任务测试。 (2026-12-28 · 触发项 @shortlist · [§§3.1, 4.2, Fig. 7, Appendix B.3 · 2b632a8 / episodes.py](https://arxiv.org/html/2612.29072v1#S4.SS2.p1.1))
- **TENET** · A → B · 阅读优先级 · TouchICL — 程序库回放中，每次交接都检查保留情况，暂时退步从 419 次降至 7 次。这能指导版本选择，在相同机器人场景逐版测技能才能把退步与执行结果联系起来。 (2026-12-28 · 触发项 @shortlist · [§2.4, Fig. 6](https://arxiv.org/html/2612.29296v1#S2.SS4.p9.1))
- **FOCUS** · A → S · 阅读优先级 · Emelia — 教师能成功，学生却可能看不到决策依据。六项任务同样保留 60%，历史帧筛选达到 68.67%，随机筛选仅 36.33%。数据验收因此需要从动作质量扩展到学生能否看见关键线索。 (2026-12-28 · 触发项 @shortlist · [§§4.1–4.4, 5.1–5.5, Fig. 4b, §6, App. A.1–A.3. Project task plots, lines 1009–1059](https://arxiv.org/html/2612.29411v2#S5.F4))
- **Phase-Frame-Object** · A → B · 阅读优先级 · YUBI-Real2Sim — 筛查平均覆盖 72.2%，通过者的失败率为 4.5%。它估计的是拒绝部分案例后的条件风险，尚未比较允许重新规划时哪套策略整体更优。 (2026-12-28 · 触发项 @shortlist · [§§VI-B, VII-A, VII-E–F, VIII-A, Table VIII](https://arxiv.org/html/2612.29549v1#S7.T8))
- **WorldWalker** · A → B · 阅读优先级 · Zetta ζ — 跨更新续跑导航任务让采样从 42.4 分钟缩至 11.5 分钟。另测的准确率提升还包含监督训练和强化学习，调度的独立贡献尚不明确。 (2026-12-28 · 触发项 @shortlist · [§§4.1–4.3, 5.1–5.4, Apps. A.1–A.2, B.4, Tables 1, 4, 8, Fig. 24](https://arxiv.org/html/2612.30215v1#A2.T8))
- **Near-miss judges** · A → B · 阅读优先级 · Visual reward audit — 明显失败作对照时，评判器选对示范的比例为 85.4%，换成接近成功的失败后降至 53.8%。这衡量固定样本池中的选择能力，用奖励实际训练更能检验后果。 (2026-12-28 · 触发项 @shortlist · [§§3–6, 8, Tables 1–2, 27–28, 30, 36, Apps. H, J](https://arxiv.org/html/2612.30279v1#S5.T2.fig1))
- **RDUA** · S → B · 阅读优先级 · EdgeRunner — 联合设计本体与控制器拓展可达范围，但撤去规划接口后成功率仅 13.61%。通用训练决策优先读选段对照，研究构型时再看本篇。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.3, 4.1–4.3, 5, Tables 2–5](https://arxiv.org/html/2612.30328v1#S4.T2))
- **Executable but Not Composable** · A → B · 阅读优先级 · RoboCombine — 单个任务删去已完成指令后，放置成功率从 6.0% 升至 96.7%。一个种子下 48 次成功放置中仅 5 次全程顺序正确。多任务交接对照直接验收完整顺序。 (2026-12-28 · 触发项 @shortlist · [§§2.3, 3.2, 4.2–4.3, Tables 3, 7–8, App. C.2, Table S12](https://arxiv.org/html/2612.30380v1#A3.T12))
- **ManiCycle** · A → B · 阅读优先级 · ALTER — 三版在 372 个共同起点上逐步提高，定向补数据和改权重交织。ALTER 更直接检验编辑时的新旧任务取舍。 (2026-12-28 · 触发项 @shortlist · [§§III-D, IV-A–C, Table II, Figs. 2–3](https://arxiv.org/html/2612.30834v1#S4.SS2.p2.1))
- **ExecWorld** · A → B · 阅读优先级 · Video2World — 12 个困难案例中，任务反馈让功能成功率从 8.3% 升到 66.7%，但场景与程序同时可改。要查两者是否互相掩盖错误，优先看交叉迁移试验。 (2026-12-28 · 触发项 @shortlist · [§§2–4, Tables 1–3](https://arxiv.org/html/2612.31059v1#S4.T3))
- **Continual RUA** · A → B · 阅读优先级 · RUA-Forget — 三个场景中，共享状态减少回复却增加移动距离。1.5 米内理想化抓取，多种状态同时变化，难以单独判断记忆的作用。 (2026-12-28 · 触发项 @shortlist · [§§4.1–4.3, 5, Tables 1–2](https://arxiv.org/html/2612.31068v1#S4.T2))
- **ResetBot** · A → B · 阅读优先级 · PyRUA-Dex — 受力复位让搬箱达到 50% 成功率所需步数从 30.7 亿降到 13.8 亿，效果依赖控制方式。PyRUA-Dex 直接检验开发智能体搜索时的状态恢复。 (2026-12-28 · 触发项 @shortlist · [§§IV–VI, Figs. 4, 7](https://arxiv.org/html/2612.31359v1#S5.SS2.p3.1))
- **CORES** · A → B · 阅读优先级 · PyRUA-DataFarm — 明确本体规格改善了未见控制频率下的表现，真机训练却混入两个外部数据集。适合查本体变化的处理，固定动作的渲染对照更能分清数据生成环节的作用。 (2026-12-28 · 触发项 @shortlist · [§§III-A–C and IV-A–C, Figs. 4, 6, 8, author figure data](https://arxiv.org/html/2612.31577v1#S4.SS2))
- **Counterfactual recoverability** · A → B · 阅读优先级 · Talk2Switch — 总限时 40 步，计入 7 步解码耗时后，相对等待的优势几乎消失。这项实验预先给定目标揭示时刻，改令基准还会检查哪些先前成果必须保留。 (2026-12-28 · 触发项 @shortlist · [§§IV–VII, Tables VI, VIII, XI and §V replay audit](https://arxiv.org/html/2612.32650v1#S6.T6))
- **TSAF** · S → A · 阅读优先级 · RUABench — 慢速教师直接上机全部失败，教出的学生却能在真机上接住运动目标。每项任务只取 20 条成功示范，获得它们的成本仍未知。 (2026-12-28 · 触发项 @shortlist · [§§III-B–E, IV-B–C, V-A–B, Table I](https://arxiv.org/html/2612.32909v2#S5.T1))
- **Hidden force regimes** · A → B · 阅读优先级 · FOCUS — 只替换两条示范就明显改善了隐藏阻力下的抽取表现。它把观测缺口延伸到负载，但拉动时长也有变化，且仅测一项真机任务。 (2026-12-28 · 触发项 @shortlist · [§§IV, V-B–C, VI, Fig. 5 and Table III](https://arxiv.org/html/2612.32913v1#S5.F5))
- **Demo2Eval** · A → B · 阅读优先级 · AsyncRoboSim — 每项只比两个策略，五项任务中仅一次排序得到纠正，十个单项误差里有四个变大。要验证真机排名，每项对比九个策略更有说服力。 (2026-12-28 · 触发项 @shortlist · [§§III-C, IV-C–D, Tables III–IV](https://arxiv.org/html/2612.33436v1#S4.T4))
- **CHEF** · A → B · 阅读优先级 · ALTER — 相对随机搜索的保旧优势有参考价值，但新任务收益区间跨零。ALTER 用多次独立编辑更直接呈现保旧代价。 (2026-12-28 · 触发项 @shortlist · [§§IV–V, VI-A, VI-D, VI-G, Tables II–III](https://arxiv.org/html/2612.33472v1#S6.T2))
- **VLM reward judges** · A → B · 阅读优先级 · RSIJudge — 54 种训练配置中有 51 种检出率下降，但误报也减少了。随机评判器有助于分析漂移。要确认表面提升是否误导，独立重判相同轨迹的证据更直接。 (2026-12-28 · 触发项 @shortlist · [§§3, 5–7, Figs. 4, 24](https://arxiv.org/html/2612.33811v1#S6.SS2.p2.1))
- **Rehearsal · Saros** · A → B · 阅读优先级 · Visual reward audit — 四项预测指标更好的模型训练出的策略反而较弱，成功率 50.72% 对 54.08%。反转来自仿真对照。保持排序不变只变换同一奖励，更能隔离评分与学习效果的关系。 (2026-12-28 · 触发项 @shortlist · [§§4.1, 5, 6.2.4, 6.4–5, Tables 1, 3, 5](https://arxiv.org/html/2612.34257v1#S6.T3))
- **TreeHarness** · A → B · 阅读优先级 · RUA-Forget — 在新厨房禁用状态恢复后，匹配记录把成功率从 47% 提至 65%，随机记录却降到 23%。大规模测试的增益还混有状态恢复和特权判定。 (2026-12-28 · 触发项 @shortlist · [§§3–4, Tables 1–3, App. A](https://arxiv.org/html/2612.34417v2#S4.T1))
- **FoCo-WAM** · A → B · 阅读优先级 · VerifLM — 预演改善了 40 个接触起点的表现，却损害了 20 个自由空间起点的表现。真机对照更换了整套系统，难以单独确认接触预演的收益。FoCo-WAM 维持 B，接触预测的开关实验适合检验某一项低分背后的具体原因。 (2026-12-28 · 触发项 @shortlist momainf-preview · [§§3–5, Tables 1–3, App. B](https://arxiv.org/html/2612.34891v1#S4.T3))
- **Datum** · A → B · 阅读优先级 · PEAR — 删去全部旋钮示范后，开炉灶在强化学习后仍为 0/20。这是单技能边界，PEAR 用更广的任务切换检验对指令的依赖。 (2026-12-28 · 触发项 @shortlist · [§§3, 4.2–4.4, 6, Fig. 7, App. F Table 13](https://arxiv.org/html/2612.35146v1#S4.SS4.p6.1))
- **AsyncRUA** · A → B · 阅读优先级 · OmniDive · Streaming — 异步下发平均节省 3.55 秒，但未计通信和渲染。新增成功 9 局、损失 12 局，对意外扰动后的恢复作用仍难判断。 (2026-12-28 · 触发项 @shortlist · [§§3–5, Tables 1–4, App. D Tables 6–7](https://arxiv.org/html/2612.35234v1#A4.T6))
- **RoboNemesis** · S → A · 此前证据复核 · RoboNemesis 保留 S。它主动搜索并检查题目是否可解，在 490 个满分程序里找出 366 个有失败案例。robocoder 是少量固定留出测试，开发反馈条件也不同。 阅读优先级 · RLE-Bench — 490 个满分程序中，独立测试者为 366 个找到了有效反例。逐个确认反例可解，补足固定留出集的盲区。相对等成本随机搜索的优势仍未验证。RoboNemesis 保留 A，主动搜索成功程序的可解反例。MoMaInf 还未证明针对诊断出的弱项练习会让最终策略更好。 (2026-12-28 · 触发项 @shortlist momainf-preview robocoder · [§§III–VI, Table I, Figs. 3–4](https://arxiv.org/html/2612.35259v1#S5.T1))
- **Raiden** · A → B · 阅读优先级 · PyRUA-DataFarm — 加入智能体在仿真中的成功数据后，真机分拣从 5/40 升至 12/40，仅测一项任务。PyRUA-DataFarm 固定动作，在五项任务上隔离观测的贡献。 (2026-12-28 · 触发项 @shortlist · [§§4–8, Figs. 3–4, raiden_sim/policy/episode.py](https://arxiv.org/html/2612.36361v1#S7.SS2.p3.1))
- **ForceDuplex** · A → B · 阅读优先级 · LiveRUA — 仿真中卡滞的 48 局全部恢复。报告的 4 毫秒只计算到发出零指令，仍需测量真机停稳时间和自主完成情况。 (2026-12-28 · 触发项 @shortlist · [Table I, §§VII–IX](https://arxiv.org/html/2612.36391v1#S8.SS1.p2.1))
- **Demonstration repair** · A → B · 阅读优先级 · Targeted Trajectory Repair — 同为 531 条示范，修复和筛选分别达到 67.6% 和 58.0%。这是修复与丢弃之间的仿真对照，实际迁移优先看六项真机试验。 (2026-12-28 · 触发项 @shortlist · [§§5.4–5.6, Tables 3–4, Figs. 5–6](https://arxiv.org/html/2612.36489v1#S5.SS6.SSS0.Px1.p2.1))
- **TouchICL** · S → A · 阅读优先级 · 123 Rounds — 以初版技能库为参照，第四次更新在同一批 120 个起点上挽回 17 次失败，也失去 12 次成功。配对记录直接揭示了回退，能否迁移到新任务仍待检验。 (2026-12-28 · 触发项 @shortlist · [§§3–4, Fig. 5, Tables 1, 5–6, App. B.4 and release CSV](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1))
- **WorldRUA** · A → B · 阅读优先级 · RUA-RSI — 内部预演提高 RoboTwin 成绩并缩短运行时间，真机每组仅 12 次。RUA-RSI 另行控制保留经验的贡献。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.5, 4.2–4.3, Tables 2–3, Apps C, E–F. Runtime program.py 27–83](https://arxiv.org/html/2612.38306v1#S4.T2))
- **IFRoboEval** · A → B · 阅读优先级 · Start suppression — 六个策略各测 440 组规则反转，最多只有 6 组正确换分支。直接指令也会失败。把有效和不可执行的请求分开测，更容易区分正确换目标和非预期动作。 (2026-12-28 · 触发项 @shortlist · [§§3.2–4.5, Tables 1–2, Fig. 4, Apps D–E](https://arxiv.org/html/2612.38776v1#S4.SS4))
- **SwiftRTC** · A → B · 阅读优先级 · OmniDive · Streaming — 输送带转运成功 13/15，简单异步执行为 8/15。只测一种低带速，且不同模型的仿真结果有升有降，真机优势目前限于该配置。 (2026-12-28 · 触发项 @shortlist · [§§III-B–D, IV-A–D, Table II, Figs. 5–7, especially §IV-D on conveyor grasps](https://arxiv.org/html/2612.39884v1#S4.F7))
- **BudgetMix** · A → B · 阅读优先级 · DiscoDemo — 各区域都要达到 50% 时自适应采集更省，目标换成 25% 时反而落后，双方都未达到 75%。它提示如何设定目标，判断多样性的收益仍优先看等量真机对照。 (2026-12-28 · 触发项 @shortlist · [§§III-C, IV-A–E, Tables II–IV, App. D-B and D-E. G1 checkpoint counts in site.js lines 195–209](https://arxiv.org/html/2612.39999v1#S4.T2))
- **OCE** · A → B · 阅读优先级 · SCALPEL — 复用程序比重写少练 19 次，巡检只多通过一次。SCALPEL 把省下的开发时间与局部验收漏检率放在一起测。 (2026-12-28 · 触发项 @shortlist · [Tables I–III & VII, Appendices A and D, §VI](https://arxiv.org/html/2612.40243v1#S4.T3))
- **STARS*** · A → B · 阅读优先级 · COHERE — 修订程序改善未见主板的部件对准，整板拆解仍未知。COHERE 用新智能体在完整任务上检验冻结库。 (2026-12-28 · 触发项 @shortlist · [§§III-A–E, Table I, §§IV-A–C. Board E and stage comparisons](https://arxiv.org/html/2612.40330v1#S3.T1))
- **WEDex** · A → B · 阅读优先级 · RUIBench — 七款模型平均受益于姿态库，但 Astra 6.3 反降十个百分点。提示、视觉标记和试验次数同时变化，难以把差异归因于工具本身。 (2026-12-28 · 触发项 @shortlist · [§§3.5, 4.1–4.5 and Appendix E, Tables 2 and 5](https://arxiv.org/html/2612.40532v1#S4.SS4.p4.1))
- **Auriga-Atom** · A → B · 阅读优先级 · X-Harness — 新策略真正驱动机器人的 254 局里，成功数没有净增。全部 22 局净增来自其余回合，选择性调用使委派的独立贡献难以判断。 (2026-12-28 · 触发项 @shortlist · [§§6.1–6.4, Tables 3–5 and D.2](https://arxiv.org/html/2612.40608v1#S6.T3))
- **NetScribe** · A → B · 阅读优先级 · ALTER — 五项难题中改写权重有效，换成 39 个目标时写程序总体领先。ALTER 还用多次独立编辑检验旧任务损失。 (2026-12-28 · 触发项 @shortlist · [§§3.3, 4.1–4.6, Tables 1–5, Appendices B and G](https://arxiv.org/html/2612.40615v1#S4.SS6.p1.1))
- **LitchiCore** · A → B · 阅读优先级 · Litchi — 新增三项真机任务，但 75 项任务的开发历史与七项计时试验重合。先看原始求解器开发研究，再用这篇查复用统计和补充部署结果。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.5, 5–6, Table 2 p. 8, Fig. 6 p. 9, Table 3 p. 10. LitchiSim registry and numerical checks](https://arxiv.org/pdf/2612.40699v1#page=8))
- **Obs2Act** · A → B · 阅读优先级 · AMP1 — 更新感知工具与笔记后，真机成功 14/15。每项只有五次尝试，另有两项仿真任务回退，可执行工具在笔记之外的增益仍需扩大验证。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.4, §4.1.2, §4.2 Figure 4, Tables 1 and 3, §5](https://arxiv.org/html/2612.40783v1#S4.T1))
- **EmbodiedPerf** · A → B · 阅读优先级 · RUABench — 共享 GPU 使响应中位数改善，模拟着陆却从 44/50 降至 28/50。机器人智能体测试各仅回放一条成功轨迹，结论主要适用于控制调度。 (2026-12-28 · 触发项 @shortlist · [§§3.1, 4.3, 5.6, 7 and 8.2, Tables 5, 7c and 8. Policy Backbone submission loop lines 79–116](https://arxiv.org/html/2612.40954v1#S8.T7))
- **MoRA-World** · A → B · 阅读优先级 · YUBI-Real2Sim — 0.980 是把 87 个配对起点汇成十个任务条件后得到的相关性。它没有回答同一任务上两个策略该选谁，直接核对胜者更适合回答这一问题。 (2026-12-28 · 触发项 @shortlist · [§§6.1, 7.4–7.5 and 8, Figs. 20–21](https://arxiv.org/html/2612.40964v1#S7.F21))
- **ETA0** · A → B · 阅读优先级 · RoboClock — 暂停机械臂后移动方块，两种配置各五次都恢复成功，但分别有两次和三次先抓空。要判断连续运动中能否来得及纠错，还需计入推理耗时的实验。 (2026-12-28 · 触发项 @shortlist · [Tables 3 and 6, §§2.1, 4.1 and 5.3–5.4](https://arxiv.org/html/2612.40976v1#S5.SS4.p1.1))
- **WSP4VLA** · A → B · 阅读优先级 · ALTER — 旋转视角下沿用权重改动会退化，重新标定有效却需额外配对图像。ALTER 更直接测多次独立编辑的保旧能力。 (2026-12-28 · 触发项 @shortlist · [§§3.1, 5.1, 5.4–5.5, Tables 2–5 and 9](https://arxiv.org/html/2612.41035v1#S5.T2))
- **Manicraft** · A → B · 阅读优先级 · RoboCodeVerse — 100 项选定任务中手部动作成功 83 次，撤掉筛查和反馈后为 27 次。悬浮手绕过了手臂约束，另一项资产研究还追踪了验收后的机器人策略训练。 (2026-12-28 · 触发项 @shortlist · [§§3.2–4.4, Tables 2–3, App. D.6](https://arxiv.org/html/2612.41040v1#S4.T2))
- **AWKN-Mark** · A → B · 阅读优先级 · Embodied First Exam — 阶段分拆开了 61 个整局平局中的 48 个，但每一步的下一条指令都由评测器提供。要衡量环境替智能体做了多少事，权限配对实验更直接。 (2026-12-28 · 触发项 @shortlist · [§§3.3–6, Tables 2, 9, 14, 17, Apps. B.1, C.3–5](https://arxiv.org/html/2612.41209v1#S4.T2))
- **TestDrive** · A → B · 阅读优先级 · TouchICL — 保留修正让驾驶评测准确率在新测试前提高 9.2 个百分点，查询 14 次后仅提高 0.5 个百分点。这里学习的是评测器，配对技能试验直接测量机器人行为变化。 (2026-12-28 · 触发项 @shortlist · [§§4.2–4.3, §5.3 Tables 3–4, Appendices A, C.1 and D.3](https://arxiv.org/html/2612.41273v1#S5.T4))
- **ProDigi** · A → B · 阅读优先级 · ASPIRE — 提前备好工具改善 RoboLab-Dex，但每题只跑种子零且修正过判据。ASPIRE 每题用 50 个种子检查准备工作的复用。 (2026-12-28 · 触发项 @shortlist · [§§2.1–2.4, 3.1–3.2, 4 and 6, Table 3 and Appendices A–C](https://arxiv.org/html/2612.41434v1#S4.T3))
- **RUA-R1** · S → A · 阅读优先级 · PRIME — 加入两项任务后，过滤后的训练批次中 LIBERO 占比降至 63.8%。PRIME 检验环境多样性，本篇说明按场景名义数量调度为何可能错配。 (2026-12-28 · 触发项 @shortlist · [§§3.4, 4, 5.1, 5.3, 5.6, Tables 3–5, 8–10 and Figure 11 RLinf buffer 979–1049, RPent evaluation manifest 1–35.](https://arxiv.org/html/2612.41437v1#S5.T4))
- **Demo2Sim2Target** · A → B · 阅读优先级 · RLE-Bench — 一份插头控制器本地通过 63/64，目标仿真器一次复核仅 1/8。两侧样本少且未配对，目标端还在开发时反馈结果，判断泛化优先看独立盲测。 (2026-12-28 · 触发项 @shortlist · [d2s_target.tasks.plug.runs.22, s15–16 · run-22.json r1232, r1239, r1303](https://github.com/Wen-HanHsieh/agentic-real2sim2real-dex/blob/583237a6471b98412c5b2b6efff130737e4e2c70/data/site_data.json))
- **DexTutor** · A → B · 阅读优先级 · Agentic Data Curation — 虽然解出 58 项任务，只有 27 个程序在十个新布局中至少通过九个。适合核查教师稳健性，学生学习速度只有四项试验、每条曲线一次训练。 (2026-12-28 · 触发项 @shortlist · [Method and Findings 1–4 · index.html lines 300–429 · rl_curves.json](https://github.com/dextutor/dextutor.github.io/blob/6a46e6e90994a35e71c45d47964b529c8b150a2f/index.html))
- **DM1-Flash** · A → B · 阅读优先级 · mini-RUA — 真机同时开启推理和规划，完成率从 54.87% 升至 62.92%。延迟未配平，逐起点配对记录也未公开，难以查明同一批起点中哪些被挽回、哪些发生回退。 (2026-12-28 · 触发项 @shortlist · [28 December report, §4.3 pp. 9–10, §§6.1–6.2 pp. 12–16, Table 1, Figures 10 and 13, §6.5 pp. 23–25, Tables 4–7. OpenDM lines 46–48 and 258–264.](https://raw.githubusercontent.com/dexmal/opendm/68804d3efef1b905d115448aad725c11e43d6dd4/docs/paper/DM1-Flash-Towards-Dexterous-Intelligence.pdf#page=16))
- **DRUA** · A → B · 阅读优先级 · Grounded RSI — 五次采纳仍掩盖了第三轮未见单步任务退化。控制器和练习方法一起变，Grounded RSI 更直接测试改动提案流程的效果。 (2026-12-28 · 触发项 @shortlist · [Release ffdc0ee4, 28 December 07:43 UTC. Method lines 171–179, limits 190–196. data.json, benchmarks[0].gens and retest, first round.](https://github.com/SMU-DIGA/drua/blob/ffdc0ee4b172de23328ac4b158a2c097a1f83b56/index.html#L171-L179))
- **Robot Success Audit** · A → B · 阅读优先级 · SimAudit — 篮球任务每组 500 局，两个策略分别获判成功 475、476 次，干净穿框却为 0 次对 344 次。这个案例指出应检查的事件，跨基准审查能检验判据缺陷的影响范围。 (2026-12-28 · 触发项 @shortlist · [Paired learning study, lines 5–29. evaluation.csv by source, fit, layout, success, end, through, clean and total](https://github.com/oniani1/robot-success-audit/blob/8ea4998a70c662ad84290b3831125e6153621c85/basketball/paired-test/learning/README.md))
- **Embodied Bench MuJoCo** · A → B · 阅读优先级 · SimuGuard — 通过接触筛查的成功局从 13,251 增至 24,981，整体成功局却减少。复位、速度和接触处理同时变化。要定位具体物理原因，局部干预证据更强。 (2026-12-28 · 触发项 @shortlist · [all.md lines 5–7 and 32–63, all.jsonl episodes fields 0–6, vision.md lines 52–56 and scale_results.py lines 92–135](https://github.com/SII-ZhangYiFei/embodied-bench-mujoco/blob/41966b6c623aa53077974a3365ea6abdc2757f97/docs/physics/scale/all.md))
- **EmbodiInfer · Kernel tuning** · A → B · 阅读优先级 · OmniDive · Streaming — 八个内核合计预估节省约 300 毫秒，整模型实省 95.8 毫秒。OmniDive 还测了时序变化对闭环执行的影响。 (2026-12-28 · 触发项 @shortlist · [Proposal 0008 §§4.4, 6, 9.1–9.3, lines 561–804. orin_pi05_r2/profile.json ops, evidence.run_id and decision.rounds. Benchmark index lines 217–232](https://github.com/BUAA-CI-LAB/EmbodiInfer/blob/3de90b810a0c1ae1b84ea9e8d3a726f8073c490f/docs/proposals/0008-kernel-tuning.md))
- **Epoch AI · RoboDojo audit** · A → B · 阅读优先级 · SimAudit — 恢复两项任务的原始结果，Astra 从 28.97 降至 24.74，榜单顺序反转。重跑同时改变了多项规则，用同一批轨迹重判更能隔离验收器的影响。 (2026-12-28 · 触发项 @shortlist · [Scoring errors, Bias in Evaluation Setup, 17 December response under Reruns, RoboProbe task attempts by layout](https://epoch.ai/benchmarks/robodojo-sim/review#scoring-errors))
- **FlowRUA** · A → B · 阅读优先级 · LiveRUA — 语音开始时就保持动作目标，45 次改令都能完成。控制器拒绝了全部晚到请求，因此对照主要反映指令受理时限，难以评价重规划质量。 (2026-12-28 · 触发项 @shortlist · [README lines 35, 64, 99–102 and 137–152. Interruption sweep lines 14–50, outcome sweep lines 104–146, controller lines 79–115 and two 135-row CSV files](https://github.com/ZihengXu-Xukespear/FlowRUA/blob/e86d6774b166065e93fde8f5a7570d67bf7e4c21/README.md#L137-L152))
- **Goal4Manip** · A → B · 此前证据复核 · Goal4Manip 直接比较最终目标与阶段目标，OraSim 的双臂数据没有控制这个变量。 阅读优先级 · FOCUS — 更换目标帧时刻后，π₀.₅ 成功数从 29 增至 36，覆盖的任务数却减半。适合查目标条件的副作用，无目标对照不全，较难判断视觉线索本身的价值。 (2026-12-28 · 触发项 @shortlist orasim · [R2 result snapshot at 05:14 UTC, lines 3–22 and 47–61. Goal selection lines 177–238. Epoch-five episode and checkpoint tables.](https://github.com/yaoxinglin6/Goal4Manip/blob/e2438c1f121ccac4de1d6a6b842dd13ebe766321/results/r2_5ep/README.md#L3-L22))
- **LoopRUA · PhyRC** · A → B · 阅读优先级 · SCALPEL — 新布局整程测试否决 15 项穿衣改动中的 7 项，布料吸附与判分规则限制解释。SCALPEL 同时量出局部验收的遗漏和成本。 (2026-12-28 · 触发项 @shortlist · [§§IV-C, V-B, V-D, V-H, Table I and earlier public challenge records](https://arxiv.org/html/2612.40549v1#S5.SS4.p4.1))
- **OpenETA-RL** · A → B · 阅读优先级 · RUA-R1 — OOD-72 每个变体重复同一种子八次，清单无法还原五套框架的同起点对照。RUA-R1 还记录过滤后哪些样本实际进入训练。 (2026-12-28 · 触发项 @shortlist · [README lines 67–94, 176–195 and 220–234, control_v1_plan.py 250–289 and the two evaluation rosters](https://github.com/OpenMOSS/OpenETA-RL/blob/647b6a352e55d4738d49c648504e3c6b23d4b5e5/README.md#L67-L94))
- **PyRUA-Coder · RoboLab-120** · A → B · 阅读优先级 · SimAudit — 57 个失败回合仍拿到进度满分，包括取电钻的全部十局。接触与离桌高度有不同要求。判断验收器是否有缺陷，还需按任务本意测试有效替代动作和错误给分。 (2026-12-28 · 触发项 @shortlist · [1,200 rows, ten PickDrillTask state records, task lines 17–40, conditions 216–257, submission rules 64–69](https://huggingface.co/datasets/DAGroup-PKU/PyRUA-Coder-1.0-robolab-eval-results/blob/0e54af6c012e5d2db3cb5ae47030576b659269c4/results.jsonl))
- **Qwen4 timing study** · A → B · 阅读优先级 · RUABench — 截止时间从 12 秒放宽到 20 秒，提前送达指令的优势从多放好 26 件缩至 1 件。事后回放仅覆盖两侧都有决策的 132 例。 (2026-12-28 · 触发项 @shortlist · [grace.md paired timing swap and 20-second extension, brief-times.gz plain.identical and plain.exchange, grace.gz, contest_final.md first two rows](https://github.com/siddhartha-yz/RUA-research/blob/e089a95f044e28a613e9a4193092d6667098e3ec/results/qwen4-rolling/tempo/grace.md))
- **Rehearse-4B** · A → B · 阅读优先级 · CuraEval — 追加视觉训练带来 164 次新增成功和 129 次回退。配对结果说明净增益会掩盖波动，更新总数不同且每组只有一个检查点，难分辨训练本身的贡献。 (2026-12-28 · 触发项 @shortlist · [Training data card 154–174 and 232–248, model card 40–65, two 2,000-start tables and evaluation rows](https://huggingface.co/datasets/zcheng256/Rehearse-4B-Data/blob/487dafd74032baa849eced35c4a51f57eb723c2d/README.md#L232-L248))
- **RoboDeploy-0** · A → B · 阅读优先级 · AsyncRoboSim — 异步物理降低了平均误差，但 40 组真机对照中仅 4 组改善。各组局数缺失，未评分也算失败。另一项双任务计时研究给出了每个策略的测试预算。 (2026-12-28 · 触发项 @shortlist · [How we tested · Results · Comparing LLM Agents across environments · Comparing the two simulation clocks · audit/robodeploy-results.txt](https://www.midcentury.xyz/blog/robodeploy-0#comparing-llm-agents-across-environments))
- **RUA-Arena** · A → B · 阅读优先级 · TouchICL — 增加练习后，双臂通过数从 3 升至 11，单臂却从 13 降至 11。开发预算未配平且每种条件只有一个布局，逐版配对更适合追踪具体回退。 (2026-12-28 · 触发项 @shortlist · [§§3–5, Table D.1 and paired practice exports](https://arxiv.org/html/2612.37516v2#A4.T1))
- **RUA-FactoryBench** · A → B · 阅读优先级 · RoboExam — 智能体提出的八次重试都能在仿真中让传送带前进，它最后却始终选择等待。这个起点记录了建议与执行的落差，预演实验在 200 个决策点上检验了类似问题。 (2026-12-28 · 触发项 @shortlist · [MuJoCo 3.3.7, D01 layout 0 seed 1000. Paired recovery lines 9–38, one-step tests 40–53, audit 64–65. Memory admission lines 60–81.](https://github.com/terrense/aubo-rua-mujoco-bench/blob/fb62884ec3b365946e3bff3488eea254a16d69b0/docs/recovery.md#L9-L38))
- **RUA Leaderboard · RoboDojo** · A → B · 此前证据复核 · RUA Leaderboard · RoboDojo 保留 A，通过布局编号核对共同起点，并说明训练暴露的核验边界。DM1-Flash 的 RoboDojo 结果只到类别均值，推理开关实验另在真机进行。 阅读优先级 · RLE-Bench — 两份提交各有 2,100 个布局，仅 2,073 个编号相同。缺少训练集归属，无法找出双方都没见过的起点。独立盲测能直接检验隐藏条件下还剩多少收益。 (2026-12-28 · 触发项 @shortlist dm1-flash · [Both protocol notes, README 94–102, two 2,100-row CSVs, PyRUA submission and results.jsonl](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/data/robodojo/agents.json))
- **SolveSim2Real** · A → B · 阅读优先级 · SimuGuard — 给抽屉加闭合力后，预定测试有 2/24 次结果改变。另一位评审在新起点报告 0/24。这限制了对缺陷影响的推断，接触研究还在修复后重新进行了闭环测试。 (2026-12-28 · 触发项 @shortlist · [OpenDrawer R01 ruling lines 3–16 and 36–60, demo.diff lines 26–38, flips and replay tables, registry](https://github.com/Ido-Zuk-Git/solvesim2real/blob/7f4e4b279769fe1434a96dd55038cf4131c7bffa/contributions/robocasa/open-drawer/2026-12-26-nevobiton8-r1/cases/open_drawer-R01/ruling.md#L36-L60))
- **TensorOrbit** · A → B · 阅读优先级 · SimEX — 学习式仿真开发后真机报告 85%，缺开发预算和逐例记录。SimEX 明示真机适应次数，便于评估试错成本。 (2026-12-28 · 触发项 @shortlist · [§§2.1–3.4, 4.2, 5.1 · zipper and tissue replay records · four learning conditions](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-follow-the-learning-process))
- **Versal** · A → B · 阅读优先级 · X-Harness — 加入策略后，每局少调用 15 次，126 个起点中多完成 6 局。委派、监督和位姿控制同时改变，难以单独识别哪部分带来收益。 (2026-12-28 · 触发项 @shortlist · [Report pp. 7–8 §2.3 Fig. 6, pp. 12–13 §§3.3–3.4 Figs. 11–13](https://latentversetech.com/assets/docs/versal_technical_report.pdf#page=13))
- **VersalScope** · A → B · 阅读优先级 · SimAudit — 新版本的 ARX 成功率从 16.1% 升至 19.0%，新指令仍为 9.3%。求解精度与计分单位同时修改，固定轨迹重判能更直接地隔离计分影响。 (2026-12-28 · 触发项 @shortlist · [27 December README lines 30–54, metrics.py 167–185, curobo_planner.py 766–777 and the same selection.json](https://github.com/LatentVerseTech/VersalScope/blob/3e8ffcc278303b252aceadc5029bf10d943aca79/README.md#L30-L54))
- **Peak / Dusk** · A → B · 阅读优先级 · RSIJudge — 每 25 毫秒采样判分，扩大搜索使全程违规率从 38.0% 升至 54.2%，增幅集中在六个场景。对整套技能库重判更能说明围绕不完整判据优化的普遍风险。 (2026-12-28 · 触发项 @shortlist · [Fig. 3A–D, Appendix D.A, p. 25](https://zenodo.org/records/25214329/files/main_arxiv3.pdf#page=25))
- **StreamingRUA** · A → B · 阅读优先级 · RUABench — 尽管方向始终选对，仿真放慢 16 倍后任务成功数从 0/64 升至 64/64。另测的接触效应依赖特定物体轨迹，推广范围受限。 (2026-12-28 · 触发项 @shortlist · [Table 1, §7, Fig. 5, prior Zenodo 25306657 Fig. 8](https://arxiv.org/html/2612.37232v1#S1.T1))
- **ReSteer** · A → A · 阅读优先级 · LiveRUA — 公开记录区分了 17,100 次动作开始后的改令、未改目标和起步前改令。训练使第 25 步改令成功率从 34% 升至 88%，直接起步却从 97% 降至 92%。 (2026-12-28 · 触发项 @shortlist · [§§III-B–C, IV–V, Table I. Release docs/replication.md L14–35, L77–96, L137–147, docs/protocol.md L15–31, L52–59, eval/rollout.py L63–86, eval/score.py L33–60](https://arxiv.org/html/2603.17300v1#S3.T1))
- **InSight** · A → A · 阅读优先级 · ReSteer — 分段训练把真机在预定边界的正确停止从 0/16 提至 16/16。另测 14 步串联，补上了技能组合的实机证据，尚未覆盖任意时刻取消。 (2026-12-28 · 触发项 @shortlist · [§§III-B–C, IV-B–D and V, Table I, Figs. 5–9, Appendix A, pp. 4–8 and 10. sim/libero_flywheel/vlm_flywheel/flywheel_execution.py L717, L801–808, real/xarm_flywheel/runner.py L593–640](https://arxiv.org/pdf/2606.24884v2#page=6))
- **ASPIRE** · S → S · ASPIRE 保留 S。它把来源任务从 0 增至 90，测 20 项操作的零样本迁移。Telos 在导航训练预算里扣除技能搜索成本，学习器也不同，负结果不能推翻前者的迁移证据。 阅读优先级 · OpenSauce — 冻结模型，测试时禁止调试，扩充技能库后成功率从 4.7% 升至 30.5%。这让跨任务积累本身成为可检验的研究目标，OpenSauce 则检验单项技能的迁移边界。 (2026-12-28 · 触发项 @shortlist telos-skill-budget · [§§2.2–2.4, 3.5, 5, Tables 8–9](https://arxiv.org/html/2607.00272v2#A3.T8))
- **GaP** · B → B · GaP 保留 B，以杂货订单测试成功率约束下的仿真吞吐。RoboSimStudio 引用 GaP 优化策略，另测改动场景约束后能否复现真机故障。 (2026-12-28 · 触发项 2610.18835 · [§§4.2, 5.6, Fig. 3, Table 3](https://arxiv.org/html/2607.05369v3#S5.T3.4.1.3))
- **Zetta ζ** · A → A · 阅读优先级 · OmniDive · Streaming — 固定模型后，并发从 32 翻倍到 64，吞吐只增约 7%，延迟却从 57 秒升到 95 秒。它分开衡量了训练容量与单局响应速度。Zetta 保留 A，模型负载下测吞吐和延迟的取舍。MoMaInf 使用固定响应的扩容实验测的是平台开销。 (2026-12-28 · 触发项 @shortlist momainf-preview · [§3.3, §4.6, Figs. 14–15](https://arxiv.org/html/2608.16590v1#S4.SS6.SSS0.Px2.p1.1))
- **RLE-Bench** · S → S · 阅读优先级 · RoboNemesis — 开发限时四小时，两套基准的隐藏鲁棒性得分分别落后开发分 19 和 41 个百分点。评测对象应扩展到完整开发过程，并在提交后独立盲测。 (2026-12-28 · 触发项 @shortlist · [§§3.3, 4.3, 5, Fig. 5](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1))
- **PyRUA-Lean** · B → B · PyRUA-Lean 的配对反馈实验有完整分母。新发布的成功样本子集无法重估该增益。 (2026-12-28 · 触发项 rua-scope-eval · [§§3.4–3.5, Table 2, §6](https://arxiv.org/html/2610.01939v2#S3.SS5.p1.1))
- **Video2World** · A → A · 阅读优先级 · RoboSimReady — 63 组自行配对成功的场景和程序中，只有 12 组通过两种互换测试。即使机器人已能操作自己重建的物体，交换场景和行为仍能揭露互相抵消的错误。 (2026-12-28 · 触发项 @shortlist · [§§3.3, 10.1, Tables A13, A15, §13](https://arxiv.org/html/2610.04432v3#S10.T15.4.3))
- **BiGym 2.0** · A → A · 阅读优先级 · RLE-Bench — Opus 独立开发三次，装杯控制器各测百次，分别成功 83、1、1 次。重复整个开发过程能测出只反复测试一份冻结程序时遗漏的波动。 (2026-12-28 · 触发项 @shortlist · [§§III-D–E, IV–VI, Tables II and IV, App. G · manifest.csv and policies.csv](https://arxiv.org/html/2610.07594v3#S4.T2))
- **RoboRSI** · A → A · 阅读优先级 · OpenSauce — 开放组合技能后，配对起点新增成功 86 局、损失 41 局，总数会掩盖回退。OpenSauce 则检验换任务时选哪项技能。 (2026-12-28 · 触发项 @shortlist · [§4.5 Fig. 10 and Tables 1, 5. episode_gate.py lines 116–181](https://arxiv.org/html/2610.12424v1#S4.SS5.SSS3.p2.1))
- **RoboCombine** · A → A · 阅读优先级 · Talk2Switch — 提供正确切换信号后，每组 380 局，从可行交接状态训练带来 69 次按序完成，随机扰动只有 16 次。即使阶段选择完全正确，交接状态也值得优先采集。 (2026-12-28 · 触发项 @shortlist · [§§3.2, 4.2, 5.2–5.3, Tables 2–3, Apps. C.4 and D.1. README lines 285–297 and handoff_eval/hse.py lines 125–207](https://arxiv.org/html/2610.15425v1#S5.T2))
- **YUBI-Real2Sim** · A → A · YUBI-Real2Sim 保留 A，直接检验重建后选对真机胜者的频率。此项目展示同一回合不同验收项的分歧。 YUBI 仍测仿真选择与真机结果是否一致。RoboTwin 的两种汇总方式未检验真机排名。 阅读优先级 · AsyncRoboSim — 虽然成功率平均绝对误差达 31.39 个百分点，仿真仍在九组场景与任务组合中选对八次真机胜者。逐项核对能发现汇总排名可能掩盖的选型错误。 (2026-12-28 · 触发项 @shortlist orasim real2sim-benchmark-v1 · [§§III–V, Tables I–II, Fig. 4. Public FR3 Flat release configuration and documented scope.](https://arxiv.org/html/2610.17521v2#S5.T2))
- **DiscoDemo** · A → A · 阅读优先级 · PyRUA-DataFarm — 每项任务固定 3,000 条成功示范和相同学生训练方案，鼓励专家探索不同解法后真机成功从 31/80 增至 62/80。它单独检验教师动作的多样性，补充了渲染对照。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.4, 4.1–4.5, App. F.1 Tables 7–8](https://arxiv.org/html/2610.32093v1#A6.T7))
- **CuraEval** · A → A · 阅读优先级 · FOCUS — 同三组训练种子换评测规则后，筛选优势从领先 10 个百分点变成落后 1 个百分点。即使入选示范不变，评测方式也可能左右结论，这给筛选方法提供了独立检验。 (2026-12-28 · 触发项 @shortlist · [§§3.2, 4.1–4.5, Table 1, §5, re-evaluation and comparison scripts](https://arxiv.org/html/2610.38221v1#S4.SS5))
- **Start suppression** · A → A · 阅读优先级 · Talk2Switch — 200 个起点中，GR00T 有 192 次按有效改令完成新目标，但在 146 次不可执行的请求下仍完成了某项任务。检查全部目标可以发现常规改令成绩遗漏的非预期执行。 (2026-12-28 · 触发项 @shortlist · [§§III–V, VII, Tables III–V, Apps B–C, data/libero_goal/{pi05,gr00t_n17_official}.csv by g and cond](https://arxiv.org/html/2610.41609v1#S5.T3))
- **SimuGuard** · S → S · SimuGuard 保留 S，碰撞修正后在五项任务重跑闭环。此处抽屉机制可在个例重现，但评审智能体的留出测试未见任务成败改变。 阅读优先级 · TwinTrial — 只改一处接触响应，回放中挽回了 21 次失败，也丢掉了 10 次成功。另一项修复让新闭环试验从 89/100 提高至 98/100。这套方法能把可疑结果追溯到仿真物理。 (2026-12-28 · 触发项 @shortlist solvesim2real · [v2 §§3.2–3.6, 4.2–4.6, Tables 5, 11, 15, 24–25, 35. narrow_episodes.csv body@1.0, narrow.csv rows 14 and 91, narrow_replay.py lines 151–255](https://arxiv.org/html/2610.41857v2#S4.SS3))
- **VerifLM** · A → A · 阅读优先级 · GroundedRUA — 在九项任务上用多组物理参数验算候选动作，真机成功数从 92/216 升至 130/216。它直接检验了行动前考虑物理不确定性是否有用。 (2026-12-28 · 触发项 @shortlist · [§§IV-F–G, V, Table VI](https://arxiv.org/html/2611.03268v1#S5.SS5.p2.1))
- **PyRUA-DataFarm** · A → A · 阅读优先级 · DiscoDemo — 同一批动作从常规仿真随机化换成真图渲染，真机成功从 21/100 增至 87/100。另列标定和复核成本，可以比较重渲染与重新采集不同动作的代价。 (2026-12-28 · 触发项 @shortlist · [§§4.3–4.6, 5, 6.1–6.2, Fig. 4, Table 4](https://arxiv.org/html/2611.05320v1#S6.SS1.p1.1))
- **RSIJudge** · S → S · 阅读优先级 · SimAudit — 公开验收条件后，成功率看似从 27.8% 升至 51.6%。按指令本意重判同一批轨迹，排名却反转了。开发时公开哪套规则，会左右最终的方法选择。 (2026-12-28 · 触发项 @shortlist · [§§3.1–3.4, 4.2, 5, Table 1, Fig. 5](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1))
- **AMP1** · A → A · 阅读优先级 · RUA-Forget — 在涵盖 42 项任务的五类测试中，练习时只保留笔记达到 82.2%，同时保留代码和笔记为 84.1%。要辨别复用程序贡献多大，应加入纯文本记忆对照。 (2026-12-28 · 触发项 @shortlist · [§§2C, 4E, Fig. 4F–N](https://arxiv.org/html/2611.09892v4#S2.SS3.SSS0.Px1.p2.1))
- **Embodied First Exam** · S → S · Embodied First Exam 保留 S。它在 391 项配对任务上测状态读取和重置权限如何影响成绩。Chamber 只在一项 EFE 任务计时且没有推进物理，另做的建模试验检验交付物是否合格。 阅读优先级 · mini-RUA — 391 项配对任务中，开放精确状态查询让得分从 28% 升至 45%，开放重置与快照则达到 53%。比较执行框架前，应先明确仿真器允许哪些重试操作。 (2026-12-28 · 触发项 @shortlist chamber · [§§2.1, 3.2, Fig. 11(a), Appendix G, Table 5](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1))
- **SimAudit** · A → A · 阅读优先级 · RSIJudge — 构造反例在 49 项任务中发现 40 处错误给分、21 处错误拒绝。重判改变了部分成绩，三套基准的排名却都保持不变。发现规则缺陷后仍要检查它是否影响选型。 (2026-12-28 · 触发项 @shortlist · [§§1, 3.2–3.3, 4.2–4.4, Tables 1–2, Apps. C–E](https://arxiv.org/html/2611.25179v1#S4.T2))
- **Judgment-in-the-Loop** · A → A · Judgment-in-the-Loop 保留 A，研究接管数据能教会策略什么、哪些旧能力退化。S²Ctrl 固定底层策略，研究何时值得干预。 阅读优先级 · Hill climbing — 在接管片段上加入回放和学生成功轨迹，困难条件成功率从 29.4% 升至 42.4%。同时复测原本掌握的条件，发现回放后仍有少量回退。 (2026-12-28 · 触发项 @shortlist s2ctrl · [§§3.4–3.6, 4.1, 4.4, Table 6](https://arxiv.org/html/2611.30188v2#S4.SS4.SSS0.Px1.p1.1))
- **RUIBench** · A → A · 阅读优先级 · X-Harness — 对比 13 种接口，开放程序调用让 Claude Code 成功率提升 11 个百分点，Codex 只提升 2.7 点。统计每段程序实际执行的动作数，有助于解释收益差异。 (2026-12-28 · 触发项 @shortlist · [§§4.1–4.2, 5.1–5.2, Table 3](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1))
- **RoboClock** · A → A · 阅读优先级 · DeployBench (Factory) — 60 项任务中，物理成功率为 22.8%，要求按时完成后降至 19.0%，再计入推理后仅 3.0%。补跑旧控制能拆开两类损失，仍未计入渲染和观测传输。 (2026-12-28 · 触发项 @shortlist · [§§3.1, 4.1–4.3, 5–7, Tables 5, 9, Figs. 3, 5](https://arxiv.org/html/2611.32233v1#S5.T5))
- **X-Harness** · S → S · X-Harness 保留 S，直接比较离线程序、失败时求助和在线模型调用。DRUA 聚焦测试时不调用大模型的程序如何跨代变化。 阅读优先级 · RUIBench — 4,025 种配置中，频繁调用模型有助于难题，本地救援模型总体却落后于离线程序。比较机器人智能体时，模型和控制程序都应单独设为实验变量。 (2026-12-28 · 触发项 @shortlist drua · [§3.2, §5.3, Fig. 8](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1))
- **PCW** · S → S · 阅读优先级 · Smoke Before Fire — 在六项任务中破坏已确认的子目标，开启运行时预测让成功率从 14% 升到 29%。这说明评测智能体自编检查逻辑时，还应看它能否持续验证已完成的步骤。 (2026-12-28 · 触发项 @shortlist · [§§3.4, 4.3, Figs. 3–5, Table S4](https://arxiv.org/pdf/2611.36808v1#page=8))
- **Grounded RSI** · A → A · Grounded RSI 保留 A，检验了提案流程本身的修改，并报告未过预设安全门。Franka RSI 固定提案流程，在共同测试集上核算试探成本。 阅读优先级 · RUA-RSI — 改提案流程后汇总通过数升至 214/297，却违反预设安全条件，按独立开发次数看证据也变弱。它把检验推进到改进方法本身。 (2026-12-28 · 触发项 @shortlist franka-rsi-v72 · [§§8.1–8.4, 9.1, Tables 5–6](https://arxiv.org/html/2611.39595v2#S8.T5.2.8))
- **RoboSimReady** · S → S · 阅读优先级 · RoboCodeVerse — 先用正常和受损资产校验判据，再在两个引擎中驱动机器人。目标可达率有 67%–71%，3,213 次尝试却只打开 89 次。完整场景需要独立的交互验收，不能停在资产交付。 (2026-12-28 · 触发项 @shortlist · [§§3.1–3.3, 4.2–4.3, 6.1, 7, Fig. 5 · b435282 / workcell.py](https://arxiv.org/html/2612.00957v1#S6.SS1.p3.1))
- **Hill climbing** · A → A · 阅读优先级 · Judgment-in-the-Loop — 只改一个动作块，用约五分之一的时间取得接近全程接管的效果。另一次等量替换示范却未改善学习，直接区分了救回任务和训练学生的价值。 (2026-12-28 · 触发项 @shortlist · [§§3–4, 5.2, Fig. 2, Tables 2–3](https://arxiv.org/html/2612.05579v1#S4.T3.6.4))
- **Fast-RUA** · B → B · Fast-RUA 保留 B。新增的 531 个 CLI v2.4 成功回合来自 Astra，Fast-RUA 训练资料另列为索引。这批记录未测试 Fast-RUA 策略，也未排除本体重叠。 (2026-12-28 · 触发项 rua-scope-eval · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **Agentic Data Curation** · S → S · 阅读优先级 · StED — 在 11 项任务上，智能体把学生失败追溯到教师代码，反过来修改数据生成过程。与分支采样相比，它让学生的学习效果直接决定如何改生成器。训练也同步修改，无法单独归因。Agentic Data Curation 保留 S。它在 11 项任务中把学生失误追溯到教师程序并重新训练，各项改动贡献仍未完全分开。 (2026-12-28 · 触发项 @shortlist momainf-preview · [§§3.2–3.4, 4.2, Tables 2–4, Fig. 4](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1))
- **RoboCodeVerse** · A → A · 阅读优先级 · RoboSimReady — 验收器拒绝了 11.7% 的原样副本。相同的 200 条厨房需求在两种条件下生成资产并用于策略训练，进一步检验整套验收流程能否产出更有用的资产。 (2026-12-28 · 触发项 @shortlist · [§§3.4 and 4.2, Table 1, Appendices B.4–5 and F.13–14](https://arxiv.org/html/2612.10470v3#S4.T1))
- **RoboRAS** · A → A · 阅读优先级 · Narcissus — 从标定推导可实现的扰动分布，Piper 每种方案各测 100 次，成功率达 88%，手调为 59%。它在拟合单个副本之外，检验了实测变化范围的训练价值。 (2026-12-28 · 触发项 @shortlist · [v3 §§3.1–3.2, Eqs. 3–8, Tables 2–3, prior SAEP implementation check at af4e386d1](https://arxiv.org/html/2612.12589v3#S3.SS2))
- **StED** · S → S · 阅读优先级 · Agentic Data Curation — 交互次数相同，独立采样得 63.33%，仅用成功分支得 71.82%，再加价值监督得 74.14%。保存仿真状态改变了同一交互预算下可以获得的训练信号。 (2026-12-28 · 触发项 @shortlist · [§§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1))
- **RoboExam** · A → A · 阅读优先级 · Embodied First Exam — 在固定的 200 个决策点，提供准确的未来视频仅让局部成功数从 130 增至 136。21 个有解难例共尝试 63 次，只成功一次。预见失败与选择修复动作需要分别测量。 (2026-12-28 · 触发项 @shortlist · [§§4, 5.4, Table 2, App. E.2](https://arxiv.org/html/2612.15228v1#S5.SS4.SSS0.Px3.p1.1))
- **ALTER** · A → A · 阅读优先级 · PARIS — 编辑后旧任务平均成功率为 91.4%。新任务最佳一次达 70.7%，四次平均只有 54.3%。多次独立开发才能看到只报最佳部署结果会夸大多少收益。 (2026-12-28 · 触发项 @shortlist · [§§III-B–C, IV-A–C, Table II](https://arxiv.org/html/2612.16706v1#S4.T2.2.4))
- **OpenSauce** · A → A · 阅读优先级 · ASPIRE — 九对迁移收益很大，同一技能用到 23 项任务上均值却下降。这个反例说明扩库和选对技能要分开验收。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.5, 4.1–4.2, 4.5.3, Tables 2, 7, 15, App. F.2 · Environment MCP V1.0, VALIDATION.json](https://arxiv.org/html/2612.17072v2#S4.T7))
- **PyRUA-Coder 1.0** · A → A · 原文通过相同代码配对隔离训练标注差异，新榜单未控制提示和观察。 阅读优先级 · PEAR — 固定 Python 代码和 2,048 条教师轨迹，在两个目标基准隔离推理注释的作用，直接回答训练动作模型时该保留哪些标注。 (2026-12-28 · 触发项 @shortlist native-rua-libero-splits · [§4.2, Fig. 6, Table 4, §4.3](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1))
- **AGenCode** · A → A · 阅读优先级 · SCTC — 在相同观测和训练实例下，18,200 个留出仿真实例中冻结抓取代码达到 98.95%，PPO 为 96.92%。它在局部改写之外，直接比较写程序和训练控制器两种开发路线。 (2026-12-28 · 触发项 @shortlist · [§§IV-A–B, V-A, V-E, VI, Table II](https://arxiv.org/html/2612.20951v1#S5.SS1.p2.1))
- **PRIORA** · C → C · PRIORA 保留 C。500 条 RoboColiseum II 记录由 GPT 直接控制，未用 WALL。新证据涉及判分和重试，未复测 RoboDojo 中学习到的动作先验。 (2026-12-28 · 触发项 priora-coliseum · [§§3.4, 4.2, 5](https://arxiv.org/html/2612.22936v1#S4.SS2.p2.1))
- **SCALPEL** · A → A · 阅读优先级 · RoboRSI — 局部检查让修订少用 70.1 分钟，局部通过后仍有 3% 整体失败。它在逐例回退计数之外量化少做完整回归的代价。 (2026-12-28 · 触发项 @shortlist · [§§3.1–3.3, 4.3, Table 3](https://arxiv.org/html/2612.23648v1#S4.SS3.SSS0.Px2.p1.1))
- **Smoke Before Fire** · S → S · 阅读优先级 · AirDive — 在同一预算下统计全部 200 个起点，接管救回 12 局、损失 2 局，其中 4 局交还控制权后才完成。评判接管应看整批任务最终净增多少成功。 (2026-12-28 · 触发项 @shortlist · [v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17](https://arxiv.org/html/2612.24820v3#S4.T3))
- **RUABench** · S → S · RUABench 保留 S，跨模型比较时钟影响。传送带实验只在一个起点查明了有效方案为何没有被采纳。 阅读优先级 · AsyncRoboSim — 在 73 种配置中，推理时让物理继续推进，整程成功率从 28.86% 降至 1.64%。这个时钟选择会改变对整张智能体榜单的解读，影响超出单个策略。 (2026-12-28 · 触发项 @shortlist rua-factorybench · [v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13](https://arxiv.org/html/2612.25287v2#S5.T2))
- **Narcissus** · A → A · 阅读优先级 · RoboRAS — 两种替代副本都能在仿真放好 35 块砖，真机却各自三次全败。接触调试和五个新布局的冻结测试把标定问题延伸到整套程序的真机表现。 (2026-12-28 · 触发项 @shortlist · [§§2.1, 2.5, 4.5–4.6, Tables 4–5](https://arxiv.org/html/2612.26114v1#S4.T4.2.3))
- **TwinTrial** · S → S · TwinTrial 保留 S，同时测真机复测一致性与闭环判定一致性。Chem6 解决离线轨迹是否可比，未给出同类真机结果。 阅读优先级 · AsyncRoboSim — 419 次 Franka 试验中，五套学习型评测器与真机的逐局一致率仅 47.5%–52.3%，真机重测为 71.4%。即使策略排名一致，判断单次失败是否可信也要参考真机自身的重复性。 (2026-12-28 · 触发项 @shortlist chem6-both20 · [§§3.3, 4.1–4.4, Table 3, Apps S4–S6](https://arxiv.org/html/2612.26425v1#S4.T3))
- **ToyBlocks** · A → A · 阅读优先级 · TouchICL — 实验预算固定为 25 美元，有示例时，先提出假设和成功判据让新智能体在 114 个起点的成功数从 51 升至 72。没有示例只多成功一次。这揭示了改进技能说明产生迁移收益的条件。 (2026-12-28 · 触发项 @shortlist · [§9.3, Fig. 15, App. I.4, Table 17](https://arxiv.org/html/2612.27334v1#A9.T17.3.3))
- **COHERE** · A → A · 阅读优先级 · ASPIRE — 200.6 机器人小时运行前后冻结技能库，新智能体在同批任务上从 2/10 到 10/10。它补充了仿真扩库曲线看不到的真机复位和采集成本。 (2026-12-28 · 触发项 @shortlist · [§§III-C–E, IV-A–B, V, Fig. 2](https://arxiv.org/html/2612.27471v2#S4.SS1.p1.1))
- **Native-RUA** · B → B · Native-RUA 的几何记忆仍靠原始实验解释。按起点划分的榜单没有关掉记忆。 Native-RUA 新增可核查的 LIBERO 划分，但无法单独估计跨轮几何记忆的贡献。 (2026-12-28 · 触发项 native-rua-libero-rollouts native-rua-libero-splits · [§3.1, Table 3, §6, App. C.1](https://arxiv.org/html/2612.28879v1#S4.SS2.SSS2.Px1.p1.1))
- **EdgeRunner** · S → S · 阅读优先级 · Harness² — 同样限定 48 小时，三个种子下先探索再选择哪些阶段需要强化学习，改变了未见配置上的成绩。Harness² 进一步诊断训练后的交接。 (2026-12-28 · 触发项 @shortlist · [§§IV-B–D, V-A–C, VI, Tables I–IV](https://arxiv.org/html/2612.29497v1#S4.T2))
- **LOGIC** · A → A · 阅读优先级 · SCTC — 搜索预算相同，比较不同几何假设得 82%，重复采样得 46%。明确可修改的模块之后，这项研究进一步检验程序内部应探索哪些替代假设。 (2026-12-28 · 触发项 @shortlist · [§§4–5, Tables 1, 3, 9–10, 12–13, Apps. D.3, F.1–F.6](https://arxiv.org/html/2612.30258v2#S5.T3))
- **Hidden Solver Dependencies** · A → A · 阅读优先级 · RLE-Bench — 改变逆运动学求解器目标，失去 126 次成功，新增 13 次。仅替换首次不同的返回值就救回 55 次。即使接口不变，更换后端也能暴露程序的隐性依赖。 (2026-12-28 · 触发项 @shortlist · [§§III–V, Tables II–III, Fig. 4](https://arxiv.org/html/2612.32182v1#S4.T2))
- **VibeArena** · A → A · 阅读优先级 · USDCraft v2 — 五次独立运行固定控制器，用它测试持续修改的造景规则。把生成和加载失败都计入后，留出开柜取物从 40% 升到 53%。重复开发补足了单次演化中更换验收器的对照。VibeArena 保留 A。五次独立运行后用固定控制器在留出请求上测试，隔离造景改变。MoMaInf 提出的下游迁移对照仍待实测。 (2026-12-28 · 触发项 @shortlist momainf-preview · [§§3.3, 4.2, 4.4–4.5, Tables 5–6, Apps. A.5, D.5](https://arxiv.org/html/2612.32424v1#S4.F7.fig1))
- **Targeted Trajectory Repair** · A → A · 阅读优先级 · StED — 六项 FR3 任务各固定 310 条最终轨迹。用重新规划的后缀训练，按表反推真机成功 139/162。它进一步检验从失败状态分叉后，哪一段才值得模仿。 (2026-12-28 · 触发项 @shortlist · [§§3–4, Tables 2–3 and App. A](https://arxiv.org/html/2612.32777v1#Sx4.T3))
- **Embodied Studio** · B → B · Embodied Studio 维持 B，价值在同一任务内调整要求。这些变体没有检验课程规则修改后的迁移。 (2026-12-28 · 触发项 momainf-preview · [§§3.1–3.3, 4.1, 4.5, 6.2, 8.1, Table 4](https://arxiv.org/html/2612.33569v1#S4.T4))
- **PRIME** · S → S · 阅读优先级 · RUA-R1 — 固定更新轮数和每轮轨迹数，把程序环境从 32 种增到 512 种，两个基准的迁移都改善。环境设计由此成为训练决策。RUA-R1 解释了为何实际试错成本仍会不同。PRIME 保留 S，在固定更新次数下实测环境多样性与迁移的关系。MoMaInf 暂未在迁移实验中比较不同选题规则。 (2026-12-28 · 触发项 @shortlist momainf-preview · [§§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1))
- **Anatomy of Embodied Agent Harnesses** · B → B · Anatomy 仍提供跨基准的接口与停止规则分类，本次在同一接口内比较两套框架。 (2026-12-28 · 触发项 mini-rua · [§3, Table 1, §§6.1–6.3, Table 3, §7.2 (pp. 32–39, 42). Companion evaluation.md, lines 78–289](https://arxiv.org/pdf/2612.33998v1#page=42))
- **LiveRUA** · A → A · LiveRUA 保留 A，直接比较运行中的干预机制。OraSim 新增双臂策略评测，可以核查起点选择，尚未直接比较智能体干预。 阅读优先级 · ReSteer — 语义监控使目标移位成功数从 45/120 升至 65/120，净增全部来自熟悉任务。独立列出真机中断测试，可避免把停下来算作完成新目标。 (2026-12-28 · 触发项 @shortlist orasim · [§§3–5, Tables 3–5, App. A Tables 10–12](https://arxiv.org/html/2612.34811v1#A1.T10))
- **PARIS** · A → A · 阅读优先级 · Harness² — 移除教师后真机插接完成 197/200，无纠正组为 150/200。在仿真中定位交接问题之外，进一步验收学生独立部署。 (2026-12-28 · 触发项 @shortlist · [§§3.2–3.6, 4.1–4.6, Tables 1–4, App. A.1](https://arxiv.org/html/2612.34830v1#S4.T1))
- **Project MoMaInf** · B → B · MoMaInf 维持 B。十项任务对应五个维度，标签相互重叠。我们逐项剔除任务，有 7/11 个策略至少一次更换唯一最低分维度。VibeArena 已用留出请求重测修改后的造景规则。MoMaInf 提出了选定规则后验收学生迁移的更强对照，尚未报告这项结果。 (2026-12-28 · 触发项 momainf-preview · [§§3.2–4.3, Fig. D6 (p. 40), Fig. D4, Tables D2–D3 (pp. 39–42)](https://arxiv.org/html/2612.35350v1#A4.F6))
- **World-model RL** · S → S · 阅读优先级 · PRIME — 学习式世界中训练后，228 项真机任务共 1,140 次尝试从 474 次成功增至 806 次。继续扩量仍有单项退化，为程序环境之外的训练路线提供真机依据。 (2026-12-28 · 触发项 @shortlist · [§§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36 and Fig. 6b](https://arxiv.org/pdf/2612.35592v2#page=30))
- **Visual reward audit** · A → A · 阅读优先级 · RSIJudge — 把奖励势函数取四次方，示范排序不变，30 万步内的归一化学习曲线面积却提高 12.93 个百分点。选择奖励时还应按实际预算检验训练收益。 (2026-12-28 · 触发项 @shortlist · [§§3–4, Fig. 2, Apps. B–D](https://arxiv.org/html/2612.36350v1#S4.SS2.p3.1))
- **Talk2Switch** · A → A · 阅读优先级 · Start suppression — 1,540 次改令中，81.43% 达到新目标，只有 73.57% 满足全部约束。检查哪些结果要保留、哪些要撤销，能把验收从识别新目标扩展到完整指令。 (2026-12-28 · 触发项 @shortlist · [§§3–4, Tables 1–5 and published Goal-Switch rows](https://arxiv.org/html/2612.37610v2#S3.T1))
- **Litchi** · S → S · Litchi 在真机检验部分控制效果。抽屉对照只检测仿真结果对闭合力的敏感性。 阅读优先级 · USDCraft v2 — 智能体能写求解器扩展仿真器的物理能力，后续任务还能复用。仍需人工审核，仅三项真机检查。USDCraft v2 改动的是资产编译器。 (2026-12-28 · 触发项 @shortlist solvesim2real · [§§3.1, 5–6, 8, Fig. 10, pp. 11–12](https://arxiv.org/pdf/2612.38163v1#page=11))
- **Virtual Hand** · A → A · 阅读优先级 · Narcissus — 仿真中给定准确位姿并固定动作映射，仅重绘机械臂就把插销成功数从 0/400 提至 399/400。半速真机试验也在执行中使用副本，展示了部署前标定之外的实时观测用途。 (2026-12-28 · 触发项 @shortlist · [§§III-C, IV-A–E and V, Tables II–IV, Fig. 5](https://arxiv.org/html/2612.40013v1#S4.T4))
- **SCTC** · A → A · 阅读优先级 · LOGIC — 在 PushT 中，视觉变化下只改编码器达到 99.87%，另一次质量变化试验中改控制器达到 88.7%。限制修改权限能检验哪些模块可以冻结，补充了程序内部的搜索对照。 (2026-12-28 · 触发项 @shortlist · [§4.2 Table 2, Appendix C.1–2 Tables 10–11, E.2 Table 18](https://arxiv.org/html/2612.40577v1#A3.T10))
- **SplatWorlds** · B → B · SplatWorlds 保留 B，比较混合数据在三个真实环境中的迁移表现。WorldComposer 固定轨迹条数，进一步拆开场景与物体变化。 (2026-12-28 · 触发项 2604.15805 · [§§4.2–4.6, Tables 2–6](https://arxiv.org/html/2612.40948v1#S4.T6))
- **RUA-Forget** · A → A · RUA-Forget 保留 A，在固定物理状态下改变对话历史。SGR-WAM 改动空抓后的策略更新，证据主要局限于接触后的短时恢复。 阅读优先级 · AMP1 — 滑落后清空对话多完成 58 局，抓握完好时同样操作却少完成 55 局。同时改变物理状态和对话状态，揭示了平均分掩盖的反向效应。 (2026-12-28 · 触发项 @shortlist sgr-wam · [§§2.1–2.4, 4, 6, Tables 1, 10, 22, 37, 43 and Appendix F](https://arxiv.org/html/2612.41181v1#S2.T1))
- **GroundedRUA** · A → A · 阅读优先级 · RUIBench — 2,128 次提示到位的提举中有 231 次未达到高度，另有 359 次提示未完成却已举起。这个双向核查直接检验智能体收到的反馈是否可靠。 (2026-12-28 · 触发项 @shortlist · [§§2.2–2.3, 3.1–3.5, 5, Tables 1–3 and Appendix A.2 plus episode table for instances 301, 306 and 308](https://arxiv.org/html/2612.41331v1#S3.T3))
- **AirDive** · A → A · 阅读优先级 · Smoke Before Fire — 在两种抓取报警器意见相左的 40 局中，即使对齐延迟，重试仍损失 20 局、没有救回一局。这个对照直接挑战了报警分歧时自动重试的做法。 (2026-12-28 · 触发项 @shortlist · [Technical report pp. 31, 37–38, main paper Fig. 4, report archive replay/layouts.csv, replay/trials.csv and retry/trials.csv](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37))
- **AsyncRoboSim** · A → A · 阅读优先级 · TwinTrial — 两项任务中，让物理持续运行都改善了策略排名与真机的一致性。但一项策略在仿真成功 93%，真机仅 30%。时钟对选型的价值和成功率的误差可以分别检验。 (2026-12-28 · 触发项 @shortlist · [§§3–4, Tables 1, 5–6, pp. 5 and 15](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15))
- **DeployBench (Factory)** · A → A · 阅读优先级 · RoboClock — 165 局没有一局完成整张工单，仍有 9 局保住部分产出。它能追踪工单中的产出损失和进度停滞。推理时物理暂停，实时吞吐仍待测。 (2026-12-28 · 触发项 @shortlist · [YAM-5 /9 · Setup, Time limits, Scoring, Scope · 165 replay rows · protocol.py 21–124 · audit/deploybench-results.txt](https://robotdeploybench.org/protocol.html#scoring))
- **mini-RUA** · A → A · 阅读优先级 · Embodied First Exam — 保持接口相同，在 1,600 个设计框架时未用的起点更换框架，GPT-6 Astra 新增 287 次成功，也失去 147 次。逐局配对能揭示均值上升时被掩盖的回退。 (2026-12-28 · 触发项 @shortlist · [Release comparison lines 8–76, 16,000 LIBERO episode rows, earlier finish-check comparisons rows 2–8](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76))
- **OmniDive · Streaming** · A → A · 阅读优先级 · RUABench — 同为 19.6 Hz，按实际经过的步数取动作让成功数从 15/50 升至 49/50。加快替换在开发扰动上有效，留出恢复却无改善。 (2026-12-28 · 触发项 @shortlist · [System 1, LIBERO-10 control table and held-out validation, BENCHMARKS.md §3, streamed_eval.py lines 420–457 and 575–639](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement))
- **OraSim** · B → B · mini-RUA 对同一模型更换框架，OraSim 仍单独检验物体在执行中移动的影响。 DM1-Flash 在真机切换推理模式，不能解释 OraSim 在 RoboTwin 的任务汇总差异。 保留 B/L3。种子清单与评测代码可用来核查起点选择和均值算法，仍缺逐任务局数，新模型也未检验智能体监督效果。 (2026-12-28 · 触发项 dm1-flash mini-rua orasim · [RoboTwin README lines 7–61, 75–78 and 102–124, summary.py lines 8–21, worker.py lines 60–102, seed manifests. Prior LIBERO-MAX lines 47–59 and RoboCasa lines 1–31.](https://github.com/yunbeiz/OraSim/blob/025add4400ecd62e43cdffa57d729c11cbff2846/benchmarks/robotwin/README.md#L7-L61))
- **RUA Leaderboard · LIBERO** · B → B · 此前五份提交的对照仍能说明不同套件的胜负反转，新提交补充了两个模型间的留出交集检查。 (2026-12-28 · 触发项 native-rua-libero-splits · [README lines 27–77, data/libero/agents.json lines 136–202, LIBERO results by sample, submission.json and results.jsonl](https://github.com/Littleor/RUA-Leaderboards/blob/57242689c4e368fc5459e94ab8702502eec6e06a/README.md#L40-L77))
- **RUA-RSI** · S → S · RUA-RSI 控制预演和在线执行的时间开销。DRUA 另测多轮修改后对新任务的迁移。 阅读优先级 · ASPIRE — 同一批 540 个起点对比冻结经验与逐题传递经验。在技能库规模之外，还能区分跨题学习和当题多花时间预演的收益。 (2026-12-28 · 触发项 @shortlist drua · [27 December PDF pp. 5–7, Tables 1, 4, 6 and A1–A4, A6. Updated related work pp. 1 and 10. Prior continual.py 120–139.](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/5db2c9110bfa2d45ad565d6824f2f15307d2d221/assets/RUA-RSI.pdf#page=5))
- **S²Ctrl** · A → A · 阅读优先级 · Smoke Before Fire — 在 2,000 个配对起点上，门控让救回数从 111 降到 75，损失数却从 197 降到 19。只看救回数会选错控制器。日志把等待写死为零，实际耗时待验。 (2026-12-28 · 触发项 @shortlist · [Paired results and ablation lines 32–61. Live option lines 135–147. Controller lines 158–173, 231–234, 352–411 and 524–545. Paired counting lines 30–55.](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/README.md#L32-L61))
- **SkyGen latency sweep** · B → B · SkyGen 延迟扫描维持 B，单独检验固定负载下的时序敏感性。它与选择下一轮练习解决的问题不同。 (2026-12-28 · 触发项 momainf-preview · [README lines 77–89 and 100–105, bench_multilayout_v08.py lines 150–207, 308–324 and 467–486](https://github.com/lllllllama/SkyGen/blob/ca17838c1ad0d1625f6918654a3026a3c9868e90/README.md#L77-L89))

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
- **MoMaInf · Preview** (momainf-preview) · 复评 2606.19419, 2608.16590, 2611.39431, 2612.03411, 2612.06252, 2612.32424, 2612.33569, 2612.33800, 2612.34891, 2612.35259, 2612.35350, skygen-latency-sweep　重新审查配套报告与论文。将跨任务能力画像、单项策略训练和改造景规则分别对照。覆盖原先相连的工作、实际改变生成器的 S/A、固定规则选题及吞吐对照。
- **优先阅读复评** (@shortlist) · 复评 245 项研究　覆盖本轮开始时全部 245 项 S/A。按研究问题逐项对照可替代性、留出验证、负例和迁移。保留实验核查深度及历史贡献。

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

### [TwinTrial](https://arxiv.org/html/2612.26425v1#S4.T3) · S · L2

五种世界模型的逐例一致率均低于真机复测，诊断单次失败前要先测两者。

- **哪些仿真误差会改变判断？** 419 次 Franka 试验中，五套学习型评测器与真机的逐局一致率仅 47.5%–52.3%，真机重测为 71.4%。即使策略排名一致，判断单次失败是否可信也要参考真机自身的重复性。 (对照 · AsyncRoboSim)
- **原文证据** 七项任务、三个检查点共 419 次 Franka 试验。五个世界模型闭环逐次判断与真机一致率为 47.5%–52.3%，固定布局的真机重复试验之间为 71.4%。
- **对照** Narcissus (2612.26114)
- **边界** 真机本身也有波动。闭环结果包含视频判分误差，五个模型均非 TensorOrbit。
- **证据位置** §§3.3, 4.1–4.4, Table 3, Apps S4–S6
- **下一步** 真机重复测试，检查两边会接受哪些相同的程序修改。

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

### [Litchi](https://arxiv.org/pdf/2612.38163v1#page=11) · S · L2

开发智能体可以给模拟器补写求解器，后续任务还能复用。

- **智能体怎样扩展仿真器并检验改动？** 智能体能写求解器扩展仿真器的物理能力，后续任务还能复用。仍需人工审核，仅三项真机检查。USDCraft v2 改动的是资产编译器。 (对照 · USDCraft v2)
- **原文证据** 依接入顺序每 25 项任务中，需新增求解器的有 17、8、6 项。另七项受控测试中复用既有工作快了 5.2%。三项冻结策略真机测试分别通过 30/30、19/20 和 8/10。
- **对照** HiPhys-RSI (2612.35965)
- **边界** 人参与物理行为审核。任务顺序未随机化，只有三项报告了上述真机测试。
- **证据位置** §§3.1, 5–6, 8, Fig. 10, pp. 11–12
- **下一步** 用新接触情形比较新旧求解器库，同时复测老任务。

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

- **怎样验证生成的场景确实可以操作？** 先用正常和受损资产校验判据，再在两个引擎中驱动机器人。目标可达率有 67%–71%，3,213 次尝试却只打开 89 次。完整场景需要独立的交互验收，不能停在资产交付。 (对照 · RoboCodeVerse)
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

### [FOCUS](https://arxiv.org/html/2612.29411v2#S5.F4) · S · L3

成功的示范里，学生能看出动作依据吗？FOCUS 检查补充视角或历史画面后，预测的动作分布会变多少。变化越大，当前观测越可能缺少关键线索。

- **学生能从哪些成功示范中学到东西？** 教师能成功，学生却可能看不到决策依据。六项任务同样保留 60%，历史帧筛选达到 68.67%，随机筛选仅 36.33%。数据验收因此需要从动作质量扩展到学生能否看见关键线索。 (对照 · Emelia)
- **原文证据** 在两项仿真和四项真机任务上微调 π₀.₅。全量训练的平均成功率为 44.83%。保留 60% 示范时，随机筛选为 36.33%，按额外视角筛选为 62.00%，按历史帧筛选为 68.67%。两种方法平均提升 20.5 个百分点。
- **对照** CodeMotion (2612.32134)
- **边界** 每种条件只训练一个策略。两路都看不到关键线索时，评分可能漏检。L3 核到作者公布的逐任务数据，未复现训练，也未验证智能体生成的示范。
- **证据位置** §§4.1–4.4, 5.1–5.5, Fig. 4b, §6, App. A.1–A.3. Project task plots, lines 1009–1059
- **下一步** 对智能体生成的同批示范，固定学生观测、训练预算和布局比例，对比随机筛选、按可观测性筛选和重生成，单列困难布局的成功率。

### [World-model RL](https://arxiv.org/pdf/2612.35592v2#page=30) · S · L3

智能体从视频构造练习任务，世界模型内训练改善真机表现，扩量时需逐项查回退。

- **仿真如何影响模型学到的能力？** 学习式世界中训练后，228 项真机任务共 1,140 次尝试从 474 次成功增至 806 次。继续扩量仍有单项退化，为程序环境之外的训练路线提供真机依据。 (对照 · PRIME)
- **原文证据** 228 个真机任务每项 5 次。RL 前成功 474/1,140，训练 1,024 项后为 806/1,140。复算表 6，从 256 扩到 1,024 个训练任务时，65 项提高、122 项持平、41 项下降。
- **对照** PRIME (2612.33800)
- **边界** 每项训练任务的采样量固定，总采样量同步增长。每项真机测试重复相同初态。分层 Agent 的长程实验另测了四项任务。
- **证据位置** §§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36 and Fig. 6b
- **下一步** 固定总采样量，分别改变任务数与每题起点数，对退步项换布局复测。

### [RUA-RSI](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/5db2c9110bfa2d45ad565d6824f2f15307d2d221/assets/RUA-RSI.pdf#page=5) · S · L3

同一场景的预演与跨场景的积累有独立对照。新会话拿到的是练过的流程和技能，执行时还得重新观察。

- **练习经验何时能迁移到新任务或真机？** 同一批 540 个起点对比冻结经验与逐题传递经验。在技能库规模之外，还能区分跨题学习和当题多花时间预演的收益。 (对照 · ASPIRE)
- **原文证据** Opus 5.5 在 640 个留出场景上一次写完、在线执行、自建仿真预演、带通用经验预演依次为 63.3%、67.8%、79.7%、83.6%。在相同 540 个场景上，从同一通用经验出发，逐题传递经验把 83.9% 提至 86.7%。
- **对照** RUA-Arena (rua-arena)
- **边界** 预演平均另用 7.8 分钟。与在线执行逐场配对的只有 540 场。跨题保留会检查技能能否编译，该环节未要求旧任务回归通过。
- **证据位置** 27 December PDF pp. 5–7, Tables 1, 4, 6 and A1–A4, A6. Updated related work pp. 1 and 10. Prior continual.py 120–139.
- **下一步** 对齐总时间与模型费用，在新任务序列上比较只读与可写经验库，再复测旧任务。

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

- **怎样验证生成的场景确实可以操作？** 63 组自行配对成功的场景和程序中，只有 12 组通过两种互换测试。即使机器人已能操作自己重建的物体，交换场景和行为仍能揭露互相抵消的错误。 (对照 · RoboSimReady)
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

- **执行前仿真能验证什么？** 在九项任务上用多组物理参数验算候选动作，真机成功数从 92/216 升至 130/216。它直接检验了行动前考虑物理不确定性是否有用。 (对照 · GroundedRUA)
- **原文证据** 在编辑图推得的目标位姿附近采样，按多组尺寸与物理参数做 MuJoCo 验证，九项 KUKA 真机任务各 24 次，成功从单模型 92/216 提升至 130/216。
- **对照** RehearseBot (2612.24939)
- **边界** 多模型能缓解参数误差，重建若漏掉关键接触结构，候选仍可能全部失效。
- **证据位置** §§IV-F–G, V, Table VI
- **下一步** 从相同状态执行备选方案，核对预演排序。

### [PyRUA-DataFarm](https://arxiv.org/html/2611.05320v1#S6.SS1.p1.1) · A · L2

把任务校准、仿真动作、合成画面和复核分别计费，可比较数据生产的固定与边际成本。

- **示范预算固定时，应该改变什么？** 同一批动作从常规仿真随机化换成真图渲染，真机成功从 21/100 增至 87/100。另列标定和复核成本，可以比较重渲染与重新采集不同动作的代价。 (对照 · DiscoDemo)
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

- **智能体能按时交付吗？** 60 项任务中，物理成功率为 22.8%，要求按时完成后降至 19.0%，再计入推理后仅 3.0%。补跑旧控制能拆开两类损失，仍未计入渲染和观测传输。 (对照 · DeployBench (Factory))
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

- **技能开发的哪些步骤值得交给智能体？** Cléo 串起教师接管、学生训练和部署。各版真机使用的物体不同，难以归因。决定在哪一段投训练预算，EdgeRunner 的对照更直接。 (对照 · EdgeRunner)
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

- **撤掉教师或修改权重后，哪些能力能保留？** 编辑后旧任务平均成功率为 91.4%。新任务最佳一次达 70.7%，四次平均只有 54.3%。多次独立开发才能看到只报最佳部署结果会夸大多少收益。 (对照 · PARIS)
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

### [Narcissus](https://arxiv.org/html/2612.26114v1#S4.T4.2.3) · A · L2

把录像重建、动作回放和接触校准串起来，检验重建是否能指导后续操作。

- **真机测量应怎样改变仿真和部署？** 两种替代副本都能在仿真放好 35 块砖，真机却各自三次全败。接触调试和五个新布局的冻结测试把标定问题延伸到整套程序的真机表现。 (对照 · RoboRAS)
- **原文证据** 分阶段校准接触和硬件偏差，允许从失败状态调试但按全程验收，两种重建基线在仿真均摆好 35 块却真机各 0/3，Narcissus 冻结后另五个未见布局最终 99 格均正确。
- **对照** RoboSimReady (2612.00957)
- **边界** 猫图案本身是校准场景，冻结后只测一次，整套部署还改变了保护和恢复机制，无法单独估计校准收益。
- **证据位置** §§2.1, 2.5, 4.5–4.6, Tables 4–5
- **下一步** 换物体与摩擦条件后，分别消融动作延迟校准和几何重建。

### [ToyBlocks](https://arxiv.org/html/2612.27334v1#A9.T17.3.3) · A · L2

固定预算下显式假设有助技能说明迁移，缺示例时优势消失，结论取决于试验起点。

- **哪些改进能保留到下一版？** 实验预算固定为 25 美元，有示例时，先提出假设和成功判据让新智能体在 114 个起点的成功数从 51 升至 72。没有示例只多成功一次。这揭示了改进技能说明产生迁移收益的条件。 (对照 · TouchICL)
- **原文证据** 给定 25 美元试验预算和 49 个同分布任务示例，要求先声明假设与成功标准再改写技能说明，新 Agent 在 114 个积木初态从自由试验的 51 次成功升到 72 次，专家说明为 41 次。
- **对照** Skills and curriculum (2611.09030)
- **边界** 无示例时两种试验仅 36 对 37 次成功，故障由脚本注入，优先验证在真实策略失败上是否仍需任务示例。
- **证据位置** §9.3, Fig. 15, App. I.4, Table 17
- **下一步** 重做多次开发，在自然失败上测示例与实验方法的交互。

### [COHERE](https://arxiv.org/html/2612.27471v2#S4.SS1.p1.1) · A · L2

专设复位角色，让多台真机持续采集改进技能所需的经验。

- **练习经验何时能迁移到新任务或真机？** 200.6 机器人小时运行前后冻结技能库，新智能体在同批任务上从 2/10 到 10/10。它补充了仿真扩库曲线看不到的真机复位和采集成本。 (对照 · ASPIRE)
- **原文证据** 执行与复位规划器交替控制并异步更新技能，五台双臂工作站累计无人干预运行 200.6 机器人小时、311 回合，新智能体用冻结前后两版库完成同批任务从 2/10 到 10/10。
- **对照** ENPIRE (2606.19980)
- **边界** 比较单位是任务数，期间 137 项获准修改的单项效应未知，场景限于预设桌面任务及平行夹爪。
- **证据位置** §§III-C–E, IV-A–B, V, Fig. 2
- **下一步** 独立判分，并将复位失败和人工协助算进吞吐。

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

### [Virtual Hand](https://arxiv.org/html/2612.40013v1#S4.T4) · A · L2

在动作映射相同的条件下，策略看到的机械臂姿态决定了补偿能否生效。仿真器还可以在部署时为策略生成观测。

- **真机测量应怎样改变仿真和部署？** 仿真中给定准确位姿并固定动作映射，仅重绘机械臂就把插销成功数从 0/400 提至 399/400。半速真机试验也在执行中使用副本，展示了部署前标定之外的实时观测用途。 (对照 · Narcissus)
- **原文证据** 每项任务固定 π₀.₅ 检查点，交接时不主动扰动抓姿。Franka FR3 在插销和六角轴插入中，用真机图像通过 7/40，按估计位姿渲染孪生场景通过 22/40。把机械臂重绘为标称抓姿并将动作映回真机后通过 38/40。仿真中给定准确位姿、固定动作映射，仅重绘机械臂就使插销成功数从 0/400 升至 399/400。
- **对照** SpatialHarness (2610.12457)
- **边界** 真机径向间隙为 2.5 毫米，按半速时钟运行。主动扰动抓姿后的真机正式评测只测虚拟手，π₀.₅ 通过 71/80。接触时不再更新抓姿估计。
- **证据位置** §§III-C, IV-A–E and V, Tables II–IV, Fig. 5
- **下一步** 在全速下施加可测的滑移，固定策略对照是否重绘机械臂，记录位姿误差、渲染延迟和实际插入深度。

### [SCTC](https://arxiv.org/html/2612.40577v1#A3.T10) · A · L2

分开改变外观和动力学，能检查智能体修程序时哪些模块可以保持不动。评测端保留仿真真值，程序根据图像在本地执行。

- **智能体应该改写控制程序的哪些部分？** 在 PushT 中，视觉变化下只改编码器达到 99.87%，另一次质量变化试验中改控制器达到 88.7%。限制修改权限能检验哪些模块可以冻结，补充了程序内部的搜索对照。 (对照 · LOGIC)
- **原文证据** 仿真 PushT 的 11 种视觉变化各测 300 个种子，按五类扰动等权平均。原程序成功率 52.51%，只修视觉编码器 99.87%，允许修改全部模块 99.84%。另一次将质量增至 20 倍的实验中，原版、只改控制器和不限范围修改分别为 46%、88.7% 和 90.3%。
- **对照** GaP (2607.05369)
- **边界** 表 2 只选了四类中的六种条件，冻结基线为 11.21%。质量实验换了编程模型，每种修改范围独立修三次，每次测 100 个种子。两组都未验证真机迁移。
- **证据位置** §4.2 Table 2, Appendix C.1–2 Tables 10–11, E.2 Table 18
- **下一步** 交叉改变外观和动力学，固定开发预算比较局部与不限范围修改，回测旧条件有无退化。

### [RUA-Forget](https://arxiv.org/html/2612.41181v1#S2.T1) · A · L2

把物理状态和对话历史分别切换，才能看清记忆的作用何时反转。固定新画面、程序状态和剩余步数，可区分清空对话和再看一眼的收益。

- **智能体该留下哪些经验？** 滑落后清空对话多完成 58 局，抓握完好时同样操作却少完成 55 局。同时改变物理状态和对话状态，揭示了平均分掩盖的反向效应。 (对照 · AMP1)
- **原文证据** 在 LIBERO 的 131 段 Fast-RUA 4B-RL 抓取历史上，搬运中滑落后清空对话，成功从 24 次增至 82 次。抓稳时清空，成功从 113 次降至 58 次。两类等权平均仅提高 1.15 个百分点。
- **对照** LiveRUA (2612.34811)
- **边界** 推理和检查时仿真暂停。CaPtain-4B 在完好抓取上的损失小得多。另一次在线对照预定了 140 局滑落，其中 131 局在各对照组都实际发生。
- **证据位置** §§2.1–2.4, 4, 6, Tables 1, 10, 22, 37, 43 and Appendix F
- **下一步** 让物理时钟持续运行，复测四个分支，按实测滑落频率加权。分别记录误清空和重抓后真正完成任务的次数。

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

- **仿真能替真机选对策略吗？** 虽然成功率平均绝对误差达 31.39 个百分点，仿真仍在九组场景与任务组合中选对八次真机胜者。逐项核对能发现汇总排名可能掩盖的选型错误。 (对照 · AsyncRoboSim)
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

- **真机测量应怎样改变仿真和部署？** 从标定推导可实现的扰动分布，Piper 每种方案各测 100 次，成功率达 88%，手调为 59%。它在拟合单个副本之外，检验了实测变化范围的训练价值。 (对照 · Narcissus)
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

### [Hidden Solver Dependencies](https://arxiv.org/html/2612.32182v1#S4.T2) · A · L3

即便接口不动，Agent 写出的控制程序也可能依赖开发时的求解器。交付验收应把后端版本作为独立变量。

- **独立验收后哪些结果依然成立？** 改变逆运动学求解器目标，失去 126 次成功，新增 13 次。仅替换首次不同的返回值就救回 55 次。即使接口不变，更换后端也能暴露程序的隐性依赖。 (对照 · RLE-Bench)
- **原文证据** 冻结 16 个双臂抽屉程序，在 320 对留出布局运行中切换阻尼最小二乘逆解的次目标。复算原配置成功 265 次，切换后 152 次，损失 126 次、新增 13 次。仅替换第一次不同的回复能救回 55/126。
- **对照** RoboShadow (2612.09980)
- **边界** 一个模型、两个仿真任务。换另一种求解器的缩放方式时交互效应不显著。没有等条件手写程序对照，无法归因于 Agent 作者身份。
- **证据位置** §§III–V, Tables II–III, Fig. 4
- **下一步** 交叉固定开发后端和验收后端，回放首次不同的求解器回复并观察下游影响。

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

### [RUA-R1](https://arxiv.org/html/2612.41437v1#S5.T4) · A · L3

一局跑多久、同组尝试能否产生学习信号，都会改变最终入训的分布。仿真平台选择和调度因此会影响训练设计。系统逐局释放资源，再给过滤后仍有效的样本组分配配额。

- **仿真如何影响模型学到的能力？** 加入两项任务后，过滤后的训练批次中 LIBERO 占比降至 63.8%。PRIME 检验环境多样性，本篇说明按场景名义数量调度为何可能错配。 (对照 · PRIME)
- **原文证据** 同一 Qwen3.8-27B 训练 65 步，保留 1,500 个 LIBERO 场景，加入两项 RoboDojo 任务。过滤后的训练批次中，LIBERO 占比从 100% 降到 63.8%。完整 LIBERO-PRO 成功率从 79.0% 升至 83.1%，RoboTwin 从 49.0% 降至 47.0%。
- **对照** PEAR (2611.18562)
- **边界** 任务、相机、本体和引擎一起变。表 4 的五平台和七平台分别训练 78 步和 200 步，后者还改变了课程。真机提速 3.1 倍仅测一项分拣任务，每个模型三次都成功。 标准 LIBERO 训练与评测的种子区间在公开说明中相交，实际清单是否重合待查。
- **证据位置** §§3.4, 4, 5.1, 5.3, 5.6, Tables 3–5, 8–10 and Figure 11 RLinf buffer 979–1049, RPent evaluation manifest 1–35.
- **下一步** 跨引擎对齐任务和本体，逐池记录派发、淘汰、过期和实际入训组数。分别固定 GPU 时数和更新次数比较迁移。

### [AirDive](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37) · A · L3

从同一抓取状态继续执行，能区分保护已有成功和救回失败。人工注入的故障和自然告警支持不同处置。

- **智能体何时应该介入？** 在两种抓取报警器意见相左的 40 局中，即使对齐延迟，重试仍损失 20 局、没有救回一局。这个对照直接挑战了报警分歧时自动重试的做法。 (对照 · Smoke Before Fire)
- **原文证据** 复算 LIBERO-PRO 两种夹爪告警不一致的 40 次抬升。继续执行与视觉复核均通过 29 次，立即重试与等时等待后重试均通过 9 次。重试损失 20 次成功，未救回失败。29 次成功中只有 24 次在撤手全程持续满足条件。
- **对照** Smoke Before Fire (2612.24820)
- **边界** 751 个起点中 735 次进入抬升，筛出 40 个分歧案例，实际重试 29 次。另行强制制造的三次漏抓中，允许重试在 220 步内救回一例，在 300 步内救回两例。
- **证据位置** Technical report pp. 31, 37–38, main paper Fig. 4, report archive replay/layouts.csv, replay/trials.csv and retry/trials.csv
- **下一步** 冻结告警规则，在新布局比较继续执行、复核与重试，检查撤手期间放置状态是否持续成立。

### [DeployBench (Factory)](https://robotdeploybench.org/protocol.html#scoring) · A · L3

把整单、最终合格件数和单位时间产出分开。原评分器实测，丢掉再拿回同一分数不会延长进度窗口。适合作为工单评测设计参考。

- **智能体能按时交付吗？** 165 局没有一局完成整张工单，仍有 9 局保住部分产出。它能追踪工单中的产出损失和进度停滞。推理时物理暂停，实时吞吐仍待测。 (对照 · RoboClock)
- **原文证据** 按官网 165 条结果复算，11 个系统各测五项三种子。没有完整工单，9 次保留部分成品，142 次因没有新进度结束。最高平均完成度 9.26%，作者另报相对专家生产率 0.914%。
- **对照** RUABench (2612.25287)
- **边界** 推理时暂停物理，失败按整个时限计费。公开种子参与过开发，接口不同。逐回合表不含完整专家记录，无法独立确认生产率分母。
- **证据位置** YAM-5 /9 · Setup, Time limits, Scoring, Scope · 165 replay rows · protocol.py 21–124 · audit/deploybench-results.txt
- **下一步** 冻结规则与接口，在留出来料上对照两种时钟，逐件记录完成、撤销、恢复和人工介入。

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

### [S²Ctrl](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/README.md#L32-L61) · A · L3

另取两千个起点，加入门控后，干预率从 21.90% 降到 7.85%。挽回从 111 次降至 75 次，损失从 197 次降至 19 次。只统计挽回会选错控制器。

- **智能体何时应该介入？** 在 2,000 个配对起点上，门控让救回数从 111 降到 75，损失数却从 197 降到 19。只看救回数会选错控制器。日志把等待写死为零，实际耗时待验。 (对照 · Smoke Before Fire)
- **原文证据** 在 LIBERO 和 LIBERO-Pro 的一万个配对起点上，成功率从 67.71% 升至 70.31%。位置变化组提升 7.80 个百分点，换物体组下降 1.25 个百分点，发生干预的回合中挽回 19 次、损失 53 次。
- **对照** Judgment-in-the-Loop (2611.30188)
- **边界** 系统可预存目标位置或在线异步请求。记录中等待视觉语言模型的时间固定写成零。总表未逐项说明计时方式，无法从该字段判断实际阻塞时间。
- **证据位置** Paired results and ablation lines 32–61. Live option lines 135–147. Controller lines 158–173, 231–234, 352–411 and 524–545. Paired counting lines 30–55.
- **下一步** 公开逐起点结果、画面采集时间、预测到达时间与实际干预事件。在同一批起点复测预存和实时两种模式。

## 本轮增量

新增和修订按节点计数。资料关联到主工作后只占一个阅读名额。

### 论文 · 18

- 新增 · A · L3 · [mini-RUA](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76)
- 新增 · B · L3 · [Native-RUA · LIBERO splits](https://github.com/Littleor/RUA-Leaderboards/blob/5cce9f3166d46007e86b2b380c34ada27a8a3d51/data/libero/agents.json#L160-L272)
- 新增 · B · L3 · [RUA-FactoryBench](https://github.com/terrense/aubo-rua-mujoco-bench/blob/fb62884ec3b365946e3bff3488eea254a16d69b0/docs/recovery.md#L9-L38)
- 新增 · A · L3 · [S²Ctrl](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/README.md#L32-L61)
- 新增 · B · L3 · [SGR-WAM](https://github.com/AlanLiangC/SGR-WAM/blob/33152c58ebe381a123873f190c5ab420802d0e2e/docs/results.md#L69-L88)
- 新增 · B · L3 · [DRUA](https://github.com/SMU-DIGA/drua/blob/ffdc0ee4b172de23328ac4b158a2c097a1f83b56/index.html#L171-L179)
- 新增 · B · L3 · [Franka RSI v7.2](https://github.com/rocos-sia/code-policy/blob/1f6563d1863fab3ea534a67c1d6a5b4bd5c13d97/docs/RSI_V7_2_REPORT.md#L47-L71)
- 新增 · B · L2 · [DM1-Flash](https://raw.githubusercontent.com/dexmal/opendm/68804d3efef1b905d115448aad725c11e43d6dd4/docs/paper/DM1-Flash-Towards-Dexterous-Intelligence.pdf#page=16)
- 新增 · B · L3 · [Telos](https://github.com/RezusDarsus/Telos/blob/edef57c116e12383d95abe20c9a43c17fe8ea75f/results/matched-training/REPORT.md#L3-L19)
- 新增 · B · L3 · [robocoder](https://github.com/jdoseph/robocoder/blob/bf34d873710789b7d140b7527abbe60ce3b8538e/README.md#L58-L67)
- 新增 · B · L3 · [Chamber](https://github.com/tsinghua-fib-lab/chamber/blob/bd09d29ce740fedce018b80076ef706b426e251f/reports/live_model_eval.md#L39-L54)
- 新增 · B · L2 · [WorldComposer](https://arxiv.org/abs/2604.15805v2)
- 新增 · B · L3 · [LabReplica](https://github.com/ScienceOL/LabReplica/blob/76139cf976b5bc3108055dab52e70ae3abdc6d3d/README.md#L34-L51)
- 新增 · B · L3 · [Real2Sim Benchmark v1](https://github.com/WGeorgezzzz/real2sim-benchmark/blob/6f851d78503581745d99e327ef26bde5cdfd6375/results/run_20261228_v1_summary.json#L1-L108)
- 新增 · B · L3 · [Chem6 both20](https://github.com/LiweiCheng1203/real2sim_eval/blob/63c275d80fd54ad32f7889e8563bfc1a1b42e1ed/ade/README.md#L49-L68)
- 新增 · B · L3 · [SolveSim2Real](https://github.com/Ido-Zuk-Git/solvesim2real/blob/7f4e4b279769fe1434a96dd55038cf4131c7bffa/contributions/robocasa/open-drawer/2026-12-26-nevobiton8-r1/cases/open_drawer-R01/ruling.md#L36-L60)
- 新增 · B · L3 · [RoboSimStudio](https://arxiv.org/abs/2610.18835v2)
- 修订 · B · L3 · [OraSim](https://github.com/yunbeiz/OraSim/blob/025add4400ecd62e43cdffa57d729c11cbff2846/benchmarks/robotwin/README.md#L7-L61)

### 其他资料 · 4

- 新增 · 关联至 Native-RUA · [Native-RUA · LIBERO rollouts](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-libero-eval-results/blob/4ed5001bbb59404ec51ec8ff6cdd121a32b9437e/results.jsonl)
- 修订 · 关联至 PRIORA · [PRIORA · RoboColiseum II](https://github.com/EchO-NN/PRIORA/blob/cdb7b16cfbfa9fdfb2e6ed2418e9eff828197569/README.md#L26-L45)
- 修订 · 关联至 Fast-RUA · [RUA-Scope · RoboDojo](https://huggingface.co/datasets/EricsXt/RUA-Scope-RoboDojo/blob/3efd0b38f94981c2741a9b19d2c35bc7a7204788/README.md#cli-v24-evaluation)
- 新增 · 关联至 Project MoMaInf · [MoMaInf · Preview](https://acondaway.github.io/momainf-homepage/)
