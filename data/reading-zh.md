# Robot Agent Atlas · 阅读清单 · 2026-12-29

[研究简报](../updates/README.md) · [判断记录](decisions.tsv) · [阅读规则](../AGENTS.md)

共 887 篇论文及报告，284 项关联资料，0 篇论文尚无分级记录。

S 19 · A 61 · B 645 · C 162

本轮 32 条增量中，0 条待判断或复核，其中论文 0 篇。

精选按研究问题比较。B、C 级仍可在全库搜索。


## 关联复评

评级变化 0 篇，复评维持 56 篇，待处理 0 项。

- **RINSE** · B → B · RINSE 保留 B，提供真机成功示范间筛选的证据。修订审计撤回了混合轨迹池中有害的说法，仍不能替代原来的 xArm 条件。 (2026-12-29 · 触发项 2610.17427 · [§§III–V, Tables II–IV, Appendix c](https://arxiv.org/html/2604.23000v1#S4.T3))
- **HINT** · B → B · 预取结果依赖规划耗时，HINT 的接触统计则取决于到达该阶段的次数，不能相互替代。 HINT 维持 B。第五版澄清接触失败的解读，表格数字未变，仍缺相同接触状态下隔离底层控制的对照。 (2026-12-29 · 触发项 2609.02653 2612.41960 · [v5 §IV-D–E, Figure 7, Tables V and S8. Matched all fourteen HTML tables against v4.](https://arxiv.org/html/2609.02653v5#S4.T8))
- **Show-Harness** · C → C · Show-Harness 的斜向合并只在少量摆盘任务节约步数。HINT 增补的分阶段分母没有扩大其覆盖。 (2026-12-29 · 触发项 2609.02653 · [§3.2, §5.3.1, §6](https://arxiv.org/html/2609.10522v1#S3.SS2.p1.1))
- **HarnessPAI** · B → B · HarnessPAI 测多起点程序演化。URAI 固定工具后改变运行期决策方式，保留两项专门对照。 (2026-12-29 · 触发项 2609.39018 · [§§5.1–5.2, Table 6](https://arxiv.org/html/2609.29166v2#S5.SS2.SSS1.p1.1))
- **RACaP** · B → B · RACaP 按共同失败原因修改工具和路由。URAI 固定工具，无法衡量改写工具的价值。 (2026-12-29 · 触发项 2609.39018 · [§§3.4–3.5, 4.2–4.3, 5, Table 1](https://arxiv.org/html/2609.29394v1#S3.SS4.p1.1))
- **RLE-Bench** · S → S · RLE-Bench 保留 S，在固定时限和隐藏扰动下比较开发结果。已知动力学下的闭环证书提供了另一种范围较窄的验收目标。 RLE-Bench 对开发和独立留出分开计分，保留 S。接入新进程后还缺少独立验收结果。 (2026-12-29 · 触发项 2612.41600 roboagentlab-platform · [§§3.3, 4.3, 5, Fig. 5](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1))
- **HexaAnything** · C → C · HexaAnything 仅在五个留出种子验证修改后的折衣工具。URAI 的切换实验没有扩大折衣样本。 (2026-12-29 · 触发项 2609.39018 · [§§5.2, 6.3, Table 5, Fig. 8, §8.3](https://arxiv.org/html/2609.35432v1#S6.SS3.p2.1))
- **URAI** · B → B · 报错建议测试没有固定同一套工具再比较在线与预写程序。URAI 仍补充这项对照。 HWM-0 在策略外补规划，URAI 比较同组工具的调用时机，保留后者的留出布局结果。 交换积木同样主导了留出集上的在线优势。两项用不同基准和策略，不能合并为一个效应。 URAI 保留 B。留出对照去掉一题就反向，位移试验只测两项积木任务。它补充了在线重规划的适用条件，覆盖面仍小于系统性框架对照。 (2026-12-29 · 触发项 2609.39018 2612.24933 goal4manip-r2 recovery-feedback-rule · [v2 §4.1 Tables 1 and 3, §§C.1, D.1 and D.3 Table 7, §5.](https://arxiv.org/html/2609.39018v2#S4.T3))
- **RoboRSI** · A → A · RoboRSI 保留 A，600 对起点直接检验技能组合。本项只针对特定机构，控制器重复使用配置，公开资料缺少逐起点结果。 (2026-12-29 · 触发项 franka-rsi-v91 · [§4.5 Fig. 10 and Tables 1, 5. episode_gate.py lines 116–181](https://arxiv.org/html/2610.12424v1#S4.SS5.SSS3.p2.1))
- **RoboCombine** · A → A · RoboCombine 给定切换条件，能分辨交接后失败，保留 A。HWM-0 在少量选定任务上同时改变指令和切换。 URAI 的换布局比较显示收益集中在交换积木。RoboCombine 仍能分离切换提示给定后遗留的控制困难。 (2026-12-29 · 触发项 2609.39018 2612.24933 · [§§3.2, 4.2, 5.2–5.3, Tables 2–3, Apps. C.4 and D.1. README lines 285–297 and handoff_eval/hse.py lines 125–207](https://arxiv.org/html/2610.15425v1#S5.T2))
- **Smoothness audit** · B → B · 维持 B，撤回原有的损害判断。更正实验仍集中在 Can 的混合轨迹池和一种接触划分。判断评测设置如何改变筛选结论，优先读 CuraEval。 更正记录支撑本次 B 级复评，原先的 24% 来自实现错误。 (2026-12-29 · 触发项 2610.17427 smoothness-seeds · [§3.3, §§5–7, Tables 1–2 and 6–9, metrics.py lines 97–201, scores_mg.csv and both training tables](https://arxiv.org/html/2610.17427v2#S3.T1))
- **The Bitter Lesson** · B → B · 原始六任务结果仍适用。二次分析指出外推到更多任务时排序证据变弱，未加入新的真机测试。 (2026-12-29 · 触发项 robot-leaderboard-noise · [§§3, 5, Figs. 5–6](https://arxiv.org/html/2610.25287v2#S5.p2.1))
- **CuraEval** · A → A · CuraEval 使用相同种子实际重评后，原先的优势反转，因此保留 A。这项分析估计换题会怎样影响结论把握度，尚缺独立新题组。 CuraEval 仍提供跨验收设置的对照。目标图对照揭示任务影响，只有一个训练种子。 CuraEval 保留 A，直接比较相同训练种子换验收设置时的排序。平滑度审计更正的是旋转表示错误，两类偏差需要分别排查。 (2026-12-29 · 触发项 2610.17427 goal4manip-r2 robot-leaderboard-noise · [§§3.2, 4.1–4.5, Table 1, §5, re-evaluation and comparison scripts](https://arxiv.org/html/2610.38221v1#S4.SS5))
- **RSIJudge** · S → S · RSIJudge 固定预算后单独改变验收条件可见性，保留 S。ActBridge 展示一次审查同时清除多项信息后的差距。 RSIJudge 保留 S，同批轨迹重评曾使排名反转。ImiAgent 指出模仿约束的缺口，过程检查只公布抽查标记。 RSIJudge 单独改变验收信息的可见性。OpenETA-RL 的提示已披露部分内容，不能据此推翻受控结果。 (2026-12-29 · 触发项 2612.41945 actbridge-review openeta-rl · [§§3.1–3.4, 4.2, 5, Table 1, Fig. 5](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1))
- **A2-MEAS** · B → B · A2-MEAS 测冻结策略的隐动作纠正。URAI 在工具层决策，未检验相同纠正机制。 (2026-12-29 · 触发项 2609.39018 · [§§2.1, 2.4, 6.3, Table 13, Fig. 14, §7.3](https://arxiv.org/html/2611.09124v1#S6.SS3.p1.1))
- **AMP1** · A → A · AMP1 保留 A，在 42 项任务上分开比较纯笔记和代码加笔记。本篇五项对照同时改变两类记录。 (2026-12-29 · 触发项 2612.41662 · [§§2C, 4E, Fig. 4F–N](https://arxiv.org/html/2611.09892v4#S2.SS3.SSS0.Px1.p2.1))
- **Embodied First Exam** · S → S · Embodied First Exam 直接改变状态读取和重置权限。新接口说明能读什么，还没测对应增益，保留 S。 (2026-12-29 · 触发项 roboagentlab-platform · [§§2.1, 3.2, Fig. 11(a), Appendix G, Table 5](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1))
- **PEAR** · A → A · PEAR 固定场景和起点后改变任务。指令澄清实验没有重测这种任务迁移，保留 A。 (2026-12-29 · 触发项 openeta-rl · [§§3–5, Fig. 4b](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1))
- **RUIBench** · A → A · RUIBench 跨模型比较 13 种接口，保留 A。VegaRUA 细看一个工具中多项改动的交互。 RUIBench 保留 A，覆盖十三种接口并分智能体报告结果。Hypa 补充感知和代码权限改变时的耗时对照，本轮未核到独立逐局记录。 RUIBench 保留 A，覆盖 13 种接口和独立停止检查。行为树实验专门检验一个仿真世界中的组合限制。 (2026-12-29 · 触发项 2607.12220 hy4-hypa vegarua · [§§4.1–4.2, 5.1–5.2, Table 3](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1))
- **RoboClock** · A → A · RoboClock 保留 A，跨任务区分物理完成、按时完成和推理开销。Prefetch-ReGround 补充一种分层控制器在何时能从提前规划中获益。 (2026-12-29 · 触发项 2612.41960 · [§§3.1, 4.1–4.3, 5–7, Tables 5, 9, Figs. 3, 5](https://arxiv.org/html/2611.32233v1#S5.T5))
- **X-Harness** · S → S · X-Harness 对照开发期与运行期的多种做法，保留 S。DRUA 补充一次代码搜索中的连续采纳记录。 X-Harness 保留 S，在 4,025 种配置中改变模型与决策频率。URAI 补充未预告物理扰动，触发对照仅限两题。 (2026-12-29 · 触发项 2609.39018 drua · [§3.2, §5.3, Fig. 8](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1))
- **PCW** · S → S · PCW 保留 S，对已完成子目标施加干扰，单独开关预测检查。TRIAD 补充了能拒绝无效动作的仿真器中按交互计的过程指标。 (2026-12-29 · 触发项 2612.41839 · [§§3.4, 4.3, Figs. 3–5, Table S4](https://arxiv.org/pdf/2611.36808v1#page=8))
- **RoboAgentLab** · B → B · RoboAgentLab 保留 B。新集成澄清工具权限，尚未验证对策略开发的收益。 (2026-12-29 · 触发项 roboagentlab-platform · [§6 p.34, Fig.13 p.35, App. B.1–B.3 pp.76–77 · 908d969e8 vs 04b86412e · HF 4583ac36 / 878e701a · roboagentlab-zh.md](https://arxiv.org/pdf/2611.39431v1#page=77))
- **Grounded RSI** · A → A · Grounded RSI 保留 A，实际检验了修改提案流程后多次开发的效果和安全回退。Synthoid 展示了交付程序的审查方法，对应的跨环境迁移实验仍待验证。 (2026-12-29 · 触发项 2612.41881 · [§§8.1–8.4, 9.1, Tables 5–6](https://arxiv.org/html/2611.39595v2#S8.T5.2.8))
- **RoboVerify** · B → B · RoboVerify 比较接管时怎样选动作。RecoveryLadder 在接管之后延迟判分，未比较同批候选，保留 B。 (2026-12-29 · 触发项 recovery-ladder · [§3.3, Fig. 2, §§5.1, 6, Fig. 8](https://arxiv.org/html/2611.40769v3#S6.SS0.SSS0.Px3.p1.1))
- **Fast-RUA** · B → B · Fast-RUA 原始五项真机任务仍有独立价值。交换场景在训练中出现过，不能推出全新布局上的真机救援率。 (2026-12-29 · 触发项 recovery-ladder · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **RoboRAS** · A → A · RoboRAS 保留 A，已将标定得到的变化范围用到真机抓取验证。WareVerse 检验的是重建仿真中的交互预测。 (2026-12-29 · 触发项 2612.41737 · [v3 §§3.1–3.2, Eqs. 3–8, Tables 2–3, prior SAEP implementation check at af4e386d1](https://arxiv.org/html/2612.12589v3#S3.SS2))
- **StED** · S → S · StED 保留 S，在匹配交互次数下比较独立采样和状态分叉。DexWAR 用分支学习接触动作评分，未单独隔离分叉与评分器各自贡献。 (2026-12-29 · 触发项 2612.41909 · [§§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1))
- **Robota-RSI** · B → B · Robota-RSI 在配对开发局上统计修复与退步。工具接入记录未给出对应成败变化。 (2026-12-29 · 触发项 roboagentlab-platform · [§§2, 4.2, Table 2](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1))
- **RoboExam** · A → A · RoboExam 保留 A，直接测试给出准确预演后机器人决策是否改善。本篇分离了干预权限对预测的作用，还没有测量控制收益。 (2026-12-29 · 触发项 2612.41623 · [§§4, 5.4, Table 2, App. E.2](https://arxiv.org/html/2612.15228v1#S5.SS4.SSS0.Px3.p1.1))
- **Thinker-RSI** · C → C · Thinker-RSI 保留 C，它在通过物理验收后按关节指令突变标记复查片段，未隔离筛选收益。修订审计使用另一种姿态表示和筛选规则。 (2026-12-29 · 触发项 2610.17427 · [v4 §§3.3.2, 4.2, Eqs. 5–7, Table 2](https://arxiv.org/html/2612.18668v4#S3.SS3.SSS2.Px1.p1.2))
- **Planner context** · B → B · Planner context 检验训练文字和部署输入错配，Goal4Manip 补上视觉目标的空白对照。两者各自保留。 (2026-12-29 · 触发项 goal4manip-r2 · [§§4–5, Tables 3, 4a, 36](https://arxiv.org/pdf/2612.23105v1#page=12))
- **Think SteerACT Verify** · B → B · Think SteerACT Verify 直接关闭历史信息并测动态退步。HINT 解释失败分母，两者的检验互补。 (2026-12-29 · 触发项 2609.02653 · [§§III-B–E and IV-A, C, Tables II–III](https://arxiv.org/html/2612.24688v2#S4.SS3))
- **RUABench** · S → S · RUABench 用 73 种配置对照时钟，保留 S。公开轨迹可定位失分回合，但推理服务也有多处变化。 RUABench 的多配置时钟实验保留 S。单起点试验补充了记录实际控制者的必要性。 (2026-12-29 · 触发项 native-rua-robodojo-clock rua-factorybench · [v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13](https://arxiv.org/html/2612.25287v2#S5.T2))
- **Deployed code** · C → C · Deployed code 仍提供 21 种组合共用预编译程序的规划耗时。URAI 的 45 分钟预算无法验证单次规划耗时。 (2026-12-29 · 触发项 2609.39018 · [§§IV-A–B, V-A–B, V-D](https://arxiv.org/html/2612.26639v1#S5.SS1.p4.1))
- **Native-RUA** · B → B · Native-RUA 原文仍负责解释几何锚点。计时实验保留该模块，无法估计其贡献。 Native-RUA 保留 B。轨迹记录一个权重版本的计时，未单独改变空间记忆。 (2026-12-29 · 触发项 native-rua-dojo-rollouts native-rua-robodojo-clock · [§3.1, Table 3, §6, App. C.1](https://arxiv.org/html/2612.28879v1#S4.SS2.SSS2.Px1.p1.1))
- **TouchICL** · A → A · TouchICL 逐版本复用 120 个留出起点，保留 A。接口测试没有重跑技能库。 (2026-12-29 · 触发项 roboagentlab-platform · [§§3–4, Fig. 5, Tables 1, 5–6, App. B.4 and release CSV](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1))
- **ETA0** · B → B · ETA0 仍保留小规模真机位移验证。本次对照改变行动前的信息量。 (2026-12-29 · 触发项 openeta-rl · [Tables 3 and 6, §§2.1, 4.1 and 5.3–5.4](https://arxiv.org/html/2612.40976v1#S5.SS4.p1.1))
- **GroundedRUA** · A → A · GroundedRUA 在多项 BEHAVIOR 任务核对动作实际效果，保留 A。错误提示只覆盖特定生成障碍。 (2026-12-29 · 触发项 recovery-feedback-rule · [§§2.2–2.3, 3.1–3.5, 5, Tables 1–3 and Appendix A.2 plus episode table for instances 301, 306 and 308](https://arxiv.org/html/2612.41331v1#S3.T3))
- **RUA-R1** · A → A · RUA-R1 控制训练轮数并统计实际留存批次。OpenETA-RL 的评测指令改写没有控制训练数据组成，保留 RUA-R1 的 A。 (2026-12-29 · 触发项 openeta-rl · [§§3.4, 4, 5.1, 5.3, 5.6, Tables 3–5, 8–10 and Figure 11 RLinf buffer 979–1049, RPent evaluation manifest 1–35.](https://arxiv.org/html/2612.41437v1#S5.T4))
- **DeployBench (Factory)** · A → A · DeployBench 保留 A，跟踪整张工单最后保住的产出和生产率。JoyBench 补充家庭任务的判分与权重核对，两者系统与计量单位不同。 (2026-12-29 · 触发项 2612.41875 · [YAM-5 /9 · Setup, Time limits, Scoring, Scope · 165 replay rows · protocol.py 21–124 · audit/deploybench-results.txt](https://robotdeploybench.org/protocol.html#scoring))
- **DRUA** · B → B · 保留成功工作流与失败诊断的五任务实验，没有重测 DRUA 的组合迁移。 机械保护开关直接比较同一控制器，DRUA 记录整版程序的采纳，两者均保留 B。 保留 B。连续采纳与迁移回落值得跟踪，每任务五局不足以判断长期趋势。 工单改版补充同起点的控制权限对照，没有连续开发代次或迁移检验。 (2026-12-29 · 触发项 2612.41662 drua franka-rsi-v91 rua-factorybench · [Second RoboCasa run, generations 8 and 9 and the separate first-round transfer panel](https://github.com/SMU-DIGA/drua/blob/5c19895e9921db994a44846b9105d615a395ee7e/data.json))
- **Franka RSI v7.2** · B → B · Franka v7.2 比较同一批 96 个留出配置的控制器。连续代次的迁移成绩只在另一套任务上测得。 (2026-12-29 · 触发项 drua · [v72-20261228-0036. Report lines 7–11, 21–41, 47–71, 123–140 and 153–155. Candidate selection lines 67–102, strict scoring lines 88–118 and paired bootstrap lines 8–48.](https://github.com/rocos-sia/code-policy/blob/1f6563d1863fab3ea534a67c1d6a5b4bd5c13d97/docs/RSI_V7_2_REPORT.md#L47-L71))
- **Goal4Manip** · B → B · DexWAR 在部署前调整冻结策略输出。目标图控制改变训练信号，两项分别记录任务差异。 保留 B。无目标图对照强化了任务依赖性结论，仍需多次训练验证。 URAI 的留出对照同样需要逐项检查贡献。它没有复现目标图训练，保留后者的无目标图基线。 (2026-12-29 · 触发项 2609.39018 2612.41909 goal4manip-r2 · [Epoch 5 against no-goal controls, episodes.csv, replacement layouts and training alignment](https://github.com/yaoxinglin6/Goal4Manip/blob/85a90bd298f50fb0bee66cd4a145e30577b261d1/results/r2_5ep/README.md#L24-L32))
- **mini-RUA** · A → A · mini-RUA 每组对照有 1,600 个留出配对起点并统计成败翻转，保留 A。Pi-RUA 覆盖面更广，单项样本较少。 mini-RUA 的 1,600 个配对起点可逐一核查成败变化，仍是比较不同框架的首选。 (2026-12-29 · 触发项 drua pi-rua · [Release comparison lines 8–76, 16,000 LIBERO episode rows, earlier finish-check comparisons rows 2–8](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76))
- **OpenETA-RL** · B → B · 代码审查揭示开发期布局依赖，OpenETA-RL 仍需单独核对提示中提前披露的信息。 保留 B。提示词实验证明有信息重叠，暂未隔离验收权限的作用。 工作进程新增控制器读取能力，未改变 OpenETA-RL 已发布的提示实验。 (2026-12-29 · 触发项 actbridge-review openeta-rl roboagentlab-platform · [Prompt and verifier comparison, pages 7 and 17, fullbench438 and ood72 seed lists](https://github.com/OpenMOSS/OpenETA-RL/blob/7d96f70e14e59f7b34f420428b0a0ff8d8c0147c/assets/ETA0-RL.pdf#page=7))
- **OraSim** · B → B · OraSim 的分任务表仍有汇总差异。目标图对照不验证它的汇总方式。 (2026-12-29 · 触发项 goal4manip-r2 · [RoboTwin README lines 7–61, 75–78 and 102–124, summary.py lines 8–21, worker.py lines 60–102, seed manifests. Prior LIBERO-MAX lines 47–59 and RoboCasa lines 1–31.](https://github.com/yunbeiz/OraSim/blob/025add4400ecd62e43cdffa57d729c11cbff2846/benchmarks/robotwin/README.md#L7-L61))
- **Rehearse-4B** · B → B · Rehearse-4B 在共用起点上分解新增成功与退步。目标图对照新增一次布局替换的提醒。 Rehearse-4B 保留 B。日志核实了已有配对结果所用训练计划。 (2026-12-29 · 触发项 goal4manip-r2 rehearse-4b-training · [Training data card 154–174 and 232–248, model card 40–65, two 2,000-start tables and evaluation rows](https://huggingface.co/datasets/zcheng256/Rehearse-4B-Data/blob/487dafd74032baa849eced35c4a51f57eb723c2d/README.md#L232-L248))
- **robocoder** · B → B · robocoder 已显示开发种子通过后仍会在留出布局失败。代次汇总未提供更多独立开发重复。 (2026-12-29 · 触发项 drua · [README lines 7–14, 26–36 and 58–67, FEATURES task ladder, archived development index and current gate.](https://github.com/jdoseph/robocoder/blob/bf34d873710789b7d140b7527abbe60ce3b8538e/README.md#L58-L67))
- **RUA-FactoryBench** · B → B · 传送带计时记录没有独立的快控授权分组。工厂评测仍负责区分实际按停者。 松爪后复判与工单送达后检查申报均显示首次达标的局限。后者仍需额外记录控制权。 工厂试验改变了接口和反馈。DRUA 记录跨代采纳，两者都无法隔离单一改动的贡献。 保留 B。新接口下的重试结果替代了旧版现状，单起点不能隔离原因。 (2026-12-29 · 触发项 drua native-rua-robodojo-clock recovery-ladder rua-factorybench · [D01 pilot report, 36 cells, stop actor and deadline compliance](https://github.com/terrense/aubo-rua-mujoco-bench/blob/bf92ee495e1fc8ef8c648b1c599b1abe1a0e1c67/docs/pilot.md#L7-L40))
- **RUA Leaderboard · RoboDojo** · B → B · 原有榜单复算对齐两个不同模型的 2,073 个起点。新对照固定模型名称并更换服务，保留两种比较。 RoboDojo 榜单在不同模型间核对布局重叠。目标图对照把同一检查用于同模型的两种训练设定。 (2026-12-29 · 触发项 goal4manip-r2 native-rua-robodojo-clock · [Both protocol notes, README 94–102, two 2,100-row CSVs, PyRUA submission and results.jsonl](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/data/robodojo/agents.json))
- **RUA-RSI** · S → S · RUA-RSI 以共同时间预算比较预演和在线控制。DRUA 的新任务快照没有对齐同等预算，保留 S。 (2026-12-29 · 触发项 drua · [27 December PDF pp. 5–7, Tables 1, 4, 6 and A1–A4, A6. Updated related work pp. 1 and 10. Prior continual.py 120–139.](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/5db2c9110bfa2d45ad565d6824f2f15307d2d221/assets/RUA-RSI.pdf#page=5))
- **S²Ctrl** · A → A · S²Ctrl 在一万个配对起点上同时核算挽回和损失，保留 A。RecoveryLadder 增加松手检查，智能体对照只覆盖部分失败，且缺一种扰动条件。 S²Ctrl 保留 A，按配对起点统计门控如何改变挽回与损失。HINT 揭示干预会暴露更多后段错误，单组样本仍小。 (2026-12-29 · 触发项 2609.02653 recovery-ladder · [Paired results and ablation lines 32–61. Live option lines 135–147. Controller lines 158–173, 231–234, 352–411 and 524–545. Paired counting lines 30–55.](https://github.com/Chujie-Wang/S2Ctrl/blob/6b6dfd3dffac3b6e9b29c07a3b64283a6149d94c/README.md#L32-L61))
- **SGR-WAM** · B → B · SGR-WAM 固定漏抓继续追踪是否稳定提起。工单中按键与送达分开记，不能替代抓取结果。 (2026-12-29 · 触发项 rua-factorybench · [Step 4800. Native layouts 3–5 lines 3–20, training replay lines 24–49 and matched misses lines 69–88. Public guarded results, native and probes fields.](https://github.com/AlanLiangC/SGR-WAM/blob/33152c58ebe381a123873f190c5ab420802d0e2e/docs/results.md#L69-L88))
- **Telos** · B → B · Telos 直接控制仿真步数比较技能与原子动作。DRUA 的采纳记录未测这种预算替换。 (2026-12-29 · 触发项 drua · [Matched training report lines 3–19, MATCHED.md allocation and amendment, seeds 100–145.](https://github.com/RezusDarsus/Telos/blob/edef57c116e12383d95abe20c9a43c17fe8ea75f/results/matched-training/REPORT.md#L3-L19))
- **xembench** · B → B · xembench 核查新增示范是否重复。评测时替换布局并未更改训练数据去重结论。 (2026-12-29 · 触发项 goal4manip-r2 · [README lines 114–184, transfer_matrix.csv and summary.md, collector seed and duplicate checks](https://github.com/Janga786/xembench/blob/915a50bdd16b519bb3abe76448e90e27c3fe92d7/README.md#L114-L136))

### 本轮关联范围

- **Native-RUA · RoboDojo clocks** (native-rua-robodojo-clock) · 复评 2612.25287, 2612.28879, rua-factorybench, rua-leaderboard-robodojo　所有成败翻转都集中在三项任务。直接拿暂停组全套均值比较，看不出哪些操作可能已错过时机。 RUABench 用 73 种配置对照时钟，保留 S。公开轨迹可定位失分回合，但推理服务也有多处变化。 原有榜单复算对齐两个不同模型的 2,073 个起点。新对照固定模型名称并更换服务，保留两种比较。 Native-RUA 原文仍负责解释几何锚点。计时实验保留该模块，无法估计其贡献。 传送带计时记录没有独立的快控授权分组。工厂评测仍负责区分实际按停者。
  - 补查线索　ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **VegaRUA** (vegarua) · 复评 2611.31115　两版的图片增益相差 11.67 个百分点，作者按任务估计的 95% 区间为 3.65 至 20.52。评测需要记录工具允许智能体如何使用所见证据。 RUIBench 跨模型比较 13 种接口，保留 A。VegaRUA 细看一个工具中多项改动的交互。
  - 补查线索　X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), FineVLA (2605.27284, B), ETA (2608.03924, B), Thea (2608.11246, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **ActBridge · code review** (actbridge-review) · 复评 2611.08318, openeta-rl　解释合规成绩需要同时核对运行期能读什么、开发期用哪些布局调过技能。 RSIJudge 固定预算后单独改变验收条件可见性，保留 S。ActBridge 展示一次审查同时清除多项信息后的差距。 代码审查揭示开发期布局依赖，OpenETA-RL 仍需单独核对提示中提前披露的信息。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Recovery feedback · 8B** (recovery-feedback-rule) · 复评 2609.39018, 2612.41331　原版和微调版在官方起点均为 39/40。定向设置障碍能暴露总分掩盖的失败，也能检验成本很低的替代干预。 GroundedRUA 在多项 BEHAVIOR 任务核对动作实际效果，保留 A。错误提示只覆盖特定生成障碍。 报错建议测试没有固定同一套工具再比较在线与预写程序。URAI 仍补充这项对照。
  - 补查线索　PCW (2611.36808, S), Smoke Before Fire (2612.24820, S), Zetta ζ (2608.16590, A), Judgment-in-the-Loop (2611.30188, A), AirDive (airdive-look-again, A), AgentChord (2605.11951, B), Spotter (2609.36808, B), Recova (2610.01178, B), Diagnosis-Guided Adaptive Recovery (2611.04226, B), Tripwire (2611.27182, B), Skeptic (2611.33560, B), ActiveMoMa (2612.03729, B), Trajectory diagnosis (2612.05648, B), SEER (2612.09158, B), PhysSelf (2612.14455, B), LabFixer (2612.16223, B), ReCaP (2612.17848, B), Recovery practice (2612.18043, B), PLAMI (2612.19034, B), Online grading (2612.24607, B), Fast monitoring (2612.26338, B), EndoNav-RSI (2612.33033, B), TreeHarness (2612.34417, B), Cracking mobile control (2610.19600, C), Agent on Guard (2611.30101, C), Task recovery (2612.06597, C), ReScope-H (2612.23704, C)
- **HWM-0** (2612.24933) · 复评 2609.39018, 2610.15425　将控制策略与改写指令的决策分开，才能量出策略还需要多少上层规划。 RoboCombine 给定切换条件，能分辨交接后失败，保留 A。HWM-0 在少量选定任务上同时改变指令和切换。 HWM-0 在策略外补规划，URAI 比较同组工具的调用时机，保留后者的留出布局结果。
  - 补查线索　X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), RUIBench (2611.31115, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), FineVLA (2605.27284, B), RoboDojo (2607.04434, B), ETA (2608.03924, B), Thea (2608.11246, B), InstructMove (2608.22990, B), Astra trials (2609.24170, B), HarnessPAI (2609.29166, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **Pi-RUA** (pi-rua) · 复评 mini-rua　两个调用竞争同一条返回值时保留归属歧义，可避免把日志错配算成智能体失误。 mini-RUA 每组对照有 1,600 个留出配对起点并统计成败翻转，保留 A。Pi-RUA 覆盖面更广，单项样本较少。
  - 补查线索　X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), RUIBench (2611.31115, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), FineVLA (2605.27284, B), ETA (2608.03924, B), Thea (2608.11246, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **Hypa** (hy4-hypa) · 复评 2611.31115　几何信息不足时，智能体可能多交互几轮来维持成功率。比较接口时应固定时限，分开统计完成率和代价。 RUIBench 保留 A，覆盖十三种接口并分智能体报告结果。Hypa 补充感知和代码权限改变时的耗时对照，本轮未核到独立逐局记录。
  - 补查线索　X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), FineVLA (2605.27284, B), ETA (2608.03924, B), Thea (2608.11246, B), Astra trials (2609.24170, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **Prefetch-ReGround** (2612.41960) · 复评 2609.02653, 2611.32233　提前规划能省等待时间，缓存坐标也会过时。代码分别处理计划延迟送达、刷新坐标时的停顿和动作推理完成前的等待。 RoboClock 保留 A，跨任务区分物理完成、按时完成和推理开销。Prefetch-ReGround 补充一种分层控制器在何时能从提前规划中获益。 预取结果依赖规划耗时，HINT 的接触统计则取决于到达该阶段的次数，不能相互替代。
  - 补查线索　RUABench (2612.25287, S), ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), Hi Robot (2502.19417, B), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), SmolVLA deployment (2609.14146, B), Spotter (2609.36808, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), VLA orchestration study (2606.10267, C), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Astra×RoboMME (2612.26742, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **DexWAR** (2612.41909) · 复评 2612.12927, goal4manip-r2　仿真恢复状态和观测历史，改变动作采样，固定后续策略。结果有好有坏的分支教模型排序，结果相同仍能训练评分。部署时学习模型直接修正 16 条指令，无需再跑物理仿真分支。 StED 保留 S，在匹配交互次数下比较独立采样和状态分叉。DexWAR 用分支学习接触动作评分，未单独隔离分叉与评分器各自贡献。 DexWAR 在部署前调整冻结策略输出。目标图控制改变训练信号，两项分别记录任务差异。
  - 补查线索　Agentic Data Curation (2612.06252, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexTutor (dextutor-study, B), Push2D quality study (push2d-quality, B), Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **TRIAD** (2612.41839) · 复评 2611.36808　靠重试完成任务会掩盖初始计划的问题。把被拒或无效的交互也记下来，才能解释多完成两项任务的代价。 PCW 保留 S，对已完成子目标施加干扰，单独开关预测检查。TRIAD 补充了能拒绝无效动作的仿真器中按交互计的过程指标。
  - 补查线索　VerifLM (2611.03268, A), Hill climbing (2612.05579, A), VAP-TAMP (2604.26988, B), World Action Agent (2609.29964, B), World In-Context Learning (2611.12885, B), WASD (2612.02446, B), Rehearsal (2612.04330, B), MXI SimWorld (2612.04911, B), Digital twin (2612.12095, B), Bri4Dge (2612.19475, B), ARISE (2612.24235, B), RehearseBot (2612.24939, B), Belief-grounded reasoning (2612.37187, B), LightManip-0 (lightmanip-0, B), Trial-and-error planning (2602.21198, C), GAVEL (2609.19315, C), TAMPAgent (2611.03584, C), ReasonGrasp (2612.16436, C), Visual Thought (2612.19032, C)
- **RecoveryLadder** (recovery-ladder) · 复评 2611.40769, 2612.06021, rua-factorybench, s2ctrl　物理快照可能缺少控制目标和夹爪指令。回放此前的动作可以保留这些信息，再从同一接管点检查首次达标和松手后的结果。 S²Ctrl 在一万个配对起点上同时核算挽回和损失，保留 A。RecoveryLadder 增加松手检查，智能体对照只覆盖部分失败，且缺一种扰动条件。 RoboVerify 比较接管时怎样选动作。RecoveryLadder 在接管之后延迟判分，未比较同批候选，保留 B。 Fast-RUA 原始五项真机任务仍有独立价值。交换场景在训练中出现过，不能推出全新布局上的真机救援率。 松爪后复判与工单送达后检查申报均显示首次达标的局限。后者仍需额外记录控制权。
  - 补查线索　VASO (2606.05395, B), SocialVLA (2610.02360, B), LEASH (2611.14115, B), MARGIN (2611.32093, B), Boundary-aware policies (2611.32238, B), LEAP (2611.36564, B), ANCHOR (2612.02981, B), PhysicalHarm (2612.10080, B), CaP-Safe (2612.13899, B), PLAMI (2612.19034, B), Bayesian-RUA (2612.22791, B), FleetAlign (2612.23083, B), Embodied refusal (2612.31228, B), SafeLIBERO · AEGIS audit (safelibero-aegis-audit, B), SafeGate (2604.05427, C), DESPITE (2604.18463, C), RoboAbstention (2605.20544, C), SafeHarness (2609.20822, C), ArmedAgent (2611.11438, C), Agent on Guard (2611.30101, C), RAMP (2612.25795, C)
- **Robot leaderboard noise** (robot-leaderboard-noise) · 复评 2610.25287, 2610.38221　追加试验前先说明要回答的问题。固定题目上谁更好，换一批题后差距还能否保持，需要分别报告不确定性。 CuraEval 使用相同种子实际重评后，原先的优势反转，因此保留 A。这项分析估计换题会怎样影响结论把握度，尚缺独立新题组。 原始六任务结果仍适用。二次分析指出外推到更多任务时排序证据变弱，未加入新的真机测试。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Uni-MemRSI** (2612.41662) · 复评 2611.09892, drua　成功流程不被后一次失败覆盖，位姿按新场景重新绑定。主实验 1,700 局汇总成功率 92.35%，四类能力等权为 93.15%。这两种均值都不能直接衡量记忆增益。 AMP1 保留 A，在 42 项任务上分开比较纯笔记和代码加笔记。本篇五项对照同时改变两类记录。 保留成功工作流与失败诊断的五任务实验，没有重测 DRUA 的组合迁移。
  - 补查线索　RUA-Forget (2612.41181, A), DIME (2608.04933, B), AGM (2608.29537, B), 2AM (2609.11308, B), Astra trials (2609.24170, B), Harness distillation (2609.33378, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), EmbodiedEvo (2610.18867, B), CarryOn (2610.21453, B), HexaShell v4 (2610.23479, B), SimplEvo (2611.11509, B), EvoTER (2611.27797, B), RoboLiveMem (2611.30047, B), RegHarness (2611.33739, B), SEEK (2611.33915, B), TouchMem (2612.01109, B), EmbodiEvo (2612.03276, B), CARE-VLA (2612.05148, B), SnowBall (2612.05284, B), Fast-RUA (2612.06021, B), BennuFork (2612.07080, B), R²SI (2612.11024, B), Safety memory (2612.16165, B), Self-demonstration (2612.20074, B), Memory evaluation (2612.21549, B), Sustained tasks (2612.21816, B), Mind the Cache (2612.24836, B), MOSAIC (2612.27226, B), Lessons, Not Gradients (2612.27860, B), HERON-WorldRUA (2612.29099, B), Continual RUA (2612.31068, B), NeSyKC (2612.32773, B), EmbodiMind (2612.33875, B), SIMON (2612.35514, B), Obs2Act (2612.40783, B), Seasoned Place (2612.41439, B), Fast-RUA memory (fast-rua-memory, B), STACK · RoArm (stack-roarm, B), Uni-MemRSI (uni-memrsi, B), Uzumaki (uzumaki, B), RoboHarness · frozen VLA (2603.24060, C), SpaceMind (2604.14399, C), HoloAgent-0 (2606.23565, C), Harness VLA (2607.08448, C), ABot-AgentOS (2607.10350, C), PRACTICE (2608.30760, C), Agent as Policy (2609.12541, C), World state (2609.23841, C), RoboHarn-Evo (2609.37583, C), Plan First, Act Later (2610.29329, C), SOLVE (2611.34750, C), DrillMem (2612.06747, C), Social Harness (2612.08766, C), Emerge-ICL (2612.22199, C), Astra×RoboMME (2612.26742, C), Act to See (2612.27082, C), RUA Sim Cockpit · Grasping (cockpit-fragile-grasp, C), Qwen · Robot history (qwen-robot-history-sweep, C)
- **ImiAgent** (2612.41945) · 复评 2611.08318　仿真可分别判断交接时牌面是否始终隐藏、终态是否完成。要求模仿特定做法时，还应单独检验动作策略。 RSIJudge 保留 S，同批轨迹重评曾使排名反转。ImiAgent 指出模仿约束的缺口，过程检查只公布抽查标记。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), URAI (2609.39018, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), PyRUA-Lean (2610.01939, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Who Improves the Robot? (2610.18842, B), EmbodiedEvo (2610.18867, B), Realtime-Bench (2610.22155, B), HexaShell v4 (2610.23479, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), RoboHarn-Evo (2609.37583, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), Uni-Robot-Agent (2611.01560, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **LyapEvolve** (2612.41600) · 复评 2609.34210　数值反例引导系数调整，档案库把诊断结果交给下一轮提案。将搜索与获证耗时分报，避免高估完整研发流程的提速。 RLE-Bench 保留 S，在固定时限和隐藏扰动下比较开发结果。已知动力学下的闭环证书提供了另一种范围较窄的验收目标。
  - 补查线索　EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **Franka RSI v9.1** (franka-rsi-v91) · 复评 2610.12424, drua　局部修复可消除目标接触异常，另一个阶段仍会失败。验收需同时看故障阶段和整局，多个版本共享配置时应按配置汇总。 RoboRSI 保留 A，600 对起点直接检验技能组合。本项只针对特定机构，控制器重复使用配置，公开资料缺少逐起点结果。 机械保护开关直接比较同一控制器，DRUA 记录整版程序的采纳，两者均保留 B。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Contract-grounded BTs** (2607.12220) · 复评 2611.31115　检查行为树只调用可用技能，仍无法保证它能顺利跑完。仿真将无效树、运行中失败和完成后目标不符分开判断。 RUIBench 保留 A，覆盖 13 种接口和独立停止检查。行为树实验专门检验一个仿真世界中的组合限制。
  - 补查线索　X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), RoboClaw (2603.11558, B), FineVLA (2605.27284, B), ETA (2608.03924, B), Thea (2608.11246, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **Synthoid · Verifiable Experience** (2612.41881) · 复评 2611.39595　任务通过且有调用记录，程序仍可能忽略传感器输出。改变测量值后回放，可以检查动作是否跟着变。 Grounded RSI 保留 A，实际检验了修改提案流程后多次开发的效果和安全回退。Synthoid 展示了交付程序的审查方法，对应的跨环境迁移实验仍待验证。
  - 补查线索　ASPIRE (2607.00272, S), EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), PyRUA-Coder 1.0 (2612.17172, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), WorldComposer (2604.15805, B), ENPIRE (2606.19980, B), RoboDojo (2607.04434, B), Agentic Real2Sim (2607.19190, B), AgenticRobotics (2608.07555, B), ARSTAG (2609.24563, B), FIND (2609.32069, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), Real2Worlds2Real (2611.31098, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), Fast-RUA (2612.06021, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), FlashRUA (2612.13580, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), StreamRUA (2612.26902, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **WareVerse** (2612.41737) · 复评 2612.12589　推不动箱子，可能是估重有误，也可能是电机出力不足。联合拟合需要把力矩、指令位置和实际运动对应起来。 RoboRAS 保留 A，已将标定得到的变化范围用到真机抓取验证。WareVerse 检验的是重建仿真中的交互预测。
  - 补查线索　RoboSimReady (2612.00957, S), Video2World (2610.04432, A), YUBI-Real2Sim (2610.17521, A), RoboCodeVerse (2612.10470, A), Narcissus (2612.26114, A), VibeArena (2612.32424, A), Virtual Hand (2612.40013, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), VLK (2606.30645, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), F4R (2609.35575, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), USDCraft (2610.11322, B), Artisan (2610.13947, B), RoboSimStudio (2610.18835, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RoboUniverse-10K (2611.31002, B), Real2Worlds2Real (2611.31098, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), SimNet++ (2612.13621, B), DemoEvo (2612.19550, B), CAESR-Bench (2612.19738, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ExecWorld (2612.31059, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), Raiden (2612.36361, B), From Parts to Sim (2612.39800, B), LitchiCore (2612.40699, B), MoRA-World (2612.40964, B), LabReplica (labreplica, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Benchmark v1 (real2sim-benchmark-v1, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **JoyBench 1.0** (2612.41875) · 复评 deploybench　评测器区分物理成功、过程得分和证据缺失。终局重查必须保持的早期条件，可发现后续动作破坏先前成果。 DeployBench 保留 A，跟踪整张工单最后保住的产出和生产率。JoyBench 补充家庭任务的判分与权重核对，两者系统与计量单位不同。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **3DProgramWorld** (2612.41623) · 复评 2612.15228　从同一恢复场景分别执行原动作与改动动作，智能体能以原记录为基准学习两种执行结果的差异。 RoboExam 保留 A，直接测试给出准确预演后机器人决策是否改善。本篇分离了干预权限对预测的作用，还没有测量控制收益。
  - 补查线索　RoboSimReady (2612.00957, S), Video2World (2610.04432, A), YUBI-Real2Sim (2610.17521, A), RoboCodeVerse (2612.10470, A), Narcissus (2612.26114, A), VibeArena (2612.32424, A), Virtual Hand (2612.40013, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), F4R (2609.35575, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), USDCraft (2610.11322, B), Artisan (2610.13947, B), RoboSimStudio (2610.18835, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RoboUniverse-10K (2611.31002, B), Real2Worlds2Real (2611.31098, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), SimNet++ (2612.13621, B), DemoEvo (2612.19550, B), CAESR-Bench (2612.19738, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ExecWorld (2612.31059, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), Raiden (2612.36361, B), From Parts to Sim (2612.39800, B), LitchiCore (2612.40699, B), MoRA-World (2612.40964, B), LabReplica (labreplica, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Benchmark v1 (real2sim-benchmark-v1, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **Goal4Manip** (goal4manip-r2) · 复评 2609.39018, 2610.38221, 2612.23105, goal4manip-r2, orasim, rehearse-4b, rua-leaderboard-robodojo, xembench　保留 B。无目标图对照强化了任务依赖性结论，仍需多次训练验证。 Planner context 检验训练文字和部署输入错配，Goal4Manip 补上视觉目标的空白对照。两者各自保留。 CuraEval 仍提供跨验收设置的对照。目标图对照揭示任务影响，只有一个训练种子。 OraSim 的分任务表仍有汇总差异。目标图对照不验证它的汇总方式。 Rehearse-4B 在共用起点上分解新增成功与退步。目标图对照新增一次布局替换的提醒。 RoboDojo 榜单在不同模型间核对布局重叠。目标图对照把同一检查用于同模型的两种训练设定。 xembench 核查新增示范是否重复。评测时替换布局并未更改训练数据去重结论。 交换积木同样主导了留出集上的在线优势。两项用不同基准和策略，不能合并为一个效应。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexTutor (dextutor-study, B), Push2D quality study (push2d-quality, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), VLA Praxis (vla-praxis-replay, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **OpenETA-RL** (openeta-rl) · 复评 2611.08318, 2611.18562, 2612.40976, 2612.41437, openeta-rl　保留 B。提示词实验证明有信息重叠，暂未隔离验收权限的作用。 ETA0 仍保留小规模真机位移验证。本次对照改变行动前的信息量。 RSIJudge 单独改变验收信息的可见性。OpenETA-RL 的提示已披露部分内容，不能据此推翻受控结果。 PEAR 固定场景和起点后改变任务。指令澄清实验没有重测这种任务迁移，保留 A。 RUA-R1 控制训练轮数并统计实际留存批次。OpenETA-RL 的评测指令改写没有控制训练数据组成，保留 RUA-R1 的 A。
  - 补查线索　PRIME (2612.33800, S), World-model RL (2612.35592, S), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), Robota-PD (robota-pd, B), Simple-RUA (simple-rua-rupo, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **DRUA** (drua) · 复评 2611.34778, drua, franka-rsi-v72, mini-rua, robocoder, rua-factorybench, rua-rsi, telos-skill-budget　保留 B。连续采纳与迁移回落值得跟踪，每任务五局不足以判断长期趋势。 X-Harness 对照开发期与运行期的多种做法，保留 S。DRUA 补充一次代码搜索中的连续采纳记录。 Franka v7.2 比较同一批 96 个留出配置的控制器。连续代次的迁移成绩只在另一套任务上测得。 mini-RUA 的 1,600 个配对起点可逐一核查成败变化，仍是比较不同框架的首选。 robocoder 已显示开发种子通过后仍会在留出布局失败。代次汇总未提供更多独立开发重复。 工厂试验改变了接口和反馈。DRUA 记录跨代采纳，两者都无法隔离单一改动的贡献。 RUA-RSI 以共同时间预算比较预演和在线控制。DRUA 的新任务快照没有对齐同等预算，保留 S。 Telos 直接控制仿真步数比较技能与原子动作。DRUA 的采纳记录未测这种预算替换。
  - 补查线索　EdgeRunner (2612.29497, S), Litchi (2612.38163, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), Primitive simulation models (applied-primitive-simulation, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **Smoothness audit** (2610.17427) · 复评 2604.23000, 2610.17427, 2610.38221, 2612.18668　维持 B，撤回原有的损害判断。更正实验仍集中在 Can 的混合轨迹池和一种接触划分。判断评测设置如何改变筛选结论，优先读 CuraEval。 RINSE 保留 B，提供真机成功示范间筛选的证据。修订审计撤回了混合轨迹池中有害的说法，仍不能替代原来的 xArm 条件。 CuraEval 保留 A，直接比较相同训练种子换验收设置时的排序。平滑度审计更正的是旋转表示错误，两类偏差需要分别排查。 Thinker-RSI 保留 C，它在通过物理验收后按关节指令突变标记复查片段，未隔离筛选收益。修订审计使用另一种姿态表示和筛选规则。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Human2Sim · Persim Labs (human2sim-persim, C)
- **URAI** (2609.39018) · 复评 2609.29166, 2609.29394, 2609.35432, 2609.39018, 2610.15425, 2611.09124, 2611.34778, 2612.26639, goal4manip-r2　URAI 保留 B。留出对照去掉一题就反向，位移试验只测两项积木任务。它补充了在线重规划的适用条件，覆盖面仍小于系统性框架对照。 X-Harness 保留 S，在 4,025 种配置中改变模型与决策频率。URAI 补充未预告物理扰动，触发对照仅限两题。 URAI 的换布局比较显示收益集中在交换积木。RoboCombine 仍能分离切换提示给定后遗留的控制困难。 HarnessPAI 测多起点程序演化。URAI 固定工具后改变运行期决策方式，保留两项专门对照。 RACaP 按共同失败原因修改工具和路由。URAI 固定工具，无法衡量改写工具的价值。 HexaAnything 仅在五个留出种子验证修改后的折衣工具。URAI 的切换实验没有扩大折衣样本。 A2-MEAS 测冻结策略的隐动作纠正。URAI 在工具层决策，未检验相同纠正机制。 Deployed code 仍提供 21 种组合共用预编译程序的规划耗时。URAI 的 45 分钟预算无法验证单次规划耗时。 URAI 的留出对照同样需要逐项检查贡献。它没有复现目标图训练，保留后者的无目标图基线。
  - 补查线索　ASPIRE (2607.00272, S), SimuGuard (2610.41857, S), InSight (2606.24884, A), AMP1 (2611.09892, A), RUIBench (2611.31115, A), SCALPEL (2612.23648, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), CaP-X (2603.22435, B), FineVLA (2605.27284, B), RATs (2606.19419, B), ENPIRE (2606.19980, B), RoboDojo (2607.04434, B), ETA (2608.03924, B), Thea (2608.11246, B), Astra trials (2609.24170, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), Grid · Agentic Robotics (2611.18359, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), EvoMisty (2611.31341, B), RoboAgentLab (2611.39431, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), BennuFork (2612.07080, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), EmbodiMind (2612.33875, B), Anatomy of Embodied Agent Harnesses (2612.33998, B), FoCo-WAM (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), Uni-MemRSI (uni-memrsi, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), RHO (2606.16458, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), Ultrasound phantom (2612.37225, C), World2Code (world2code, C)
- **HINT** (2609.02653) · 复评 2609.02653, 2609.10522, 2612.24688, s2ctrl　HINT 维持 B。第五版澄清接触失败的解读，表格数字未变，仍缺相同接触状态下隔离底层控制的对照。 S²Ctrl 保留 A，按配对起点统计门控如何改变挽回与损失。HINT 揭示干预会暴露更多后段错误，单组样本仍小。 Show-Harness 的斜向合并只在少量摆盘任务节约步数。HINT 增补的分阶段分母没有扩大其覆盖。 Think SteerACT Verify 直接关闭历史信息并测动态退步。HINT 解释失败分母，两者的检验互补。
  - 补查线索　RUABench (2612.25287, S), ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), Hi Robot (2502.19417, B), Agentic Robot (2505.23450, B), SwitchVLA (2506.03574, B), LIBERO-CF (2602.17659, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), 2AM (2609.11308, B), SmolVLA deployment (2609.14146, B), Astra transfer (2609.38537, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), InteractVLA (2611.22584, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RoboAgentLab (2611.39431, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), VLA orchestration study (2606.10267, C), Harness VLA (2607.08448, C), Agent as Policy (2609.12541, C), FastHarness (2610.31427, C), REA (2610.42053, C), Next-Manip (2611.32533, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **RUA-FactoryBench** (rua-factorybench) · 复评 2612.25287, drua, rua-factorybench, sgr-wam　保留 B。新接口下的重试结果替代了旧版现状，单起点不能隔离原因。 RUABench 的多配置时钟实验保留 S。单起点试验补充了记录实际控制者的必要性。 工单改版补充同起点的控制权限对照，没有连续开发代次或迁移检验。 SGR-WAM 固定漏抓继续追踪是否稳定提起。工单中按键与送达分开记，不能替代抓取结果。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), RUA-Arena (rua-arena, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Native-RUA · RoboDojo traces** (native-rua-dojo-rollouts) · 复评 2612.28879　传送带匹配 00 号布局首次调用耗时 15.197 秒，仿真按原目标走了 380 步。整局有 158 个动作步，另计 6,890 个等待步。 Native-RUA 保留 B。轨迹记录一个权重版本的计时，未单独改变空间记忆。
- **RoboAgentLab · Platform** (roboagentlab-platform) · 复评 2609.34210, 2611.12177, 2611.39431, 2612.13193, 2612.37035, openeta-rl　LIBERO 工作进程挂载 SPAR 目标运动和 ETA0 测量、目标调用，两者逐步读取传感器流未提供的控制器状态。 RoboAgentLab 保留 B。新集成澄清工具权限，尚未验证对策略开发的收益。 RLE-Bench 对开发和独立留出分开计分，保留 S。接入新进程后还缺少独立验收结果。 Embodied First Exam 直接改变状态读取和重置权限。新接口说明能读什么，还没测对应增益，保留 S。 Robota-RSI 在配对开发局上统计修复与退步。工具接入记录未给出对应成败变化。 TouchICL 逐版本复用 120 个留出起点，保留 A。接口测试没有重跑技能库。 工作进程新增控制器读取能力，未改变 OpenETA-RL 已发布的提示实验。
- **Rehearse-4B · training records** (rehearse-4b-training) · 复评 rehearse-4b　公开训练日志包含 32 步语言更新、64 步视觉更新和 2,560 步视觉监督训练，与配置一致。 Rehearse-4B 保留 B。日志核实了已有配对结果所用训练计划。
- **Smoothness audit · seed scores** (smoothness-seeds) · 复评 2610.17427　更正后的 TED 十次运行平均峰值成功率为 36.6%。24.0% 的旧记录现名 ted_rotvec。两组随机半量为 36.0% 和 38.0%，全量 40.6% 的记录另存一表。 更正记录支撑本次 B 级复评，原先的 24% 来自实现错误。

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

### 论文 · 28

- 新增 · B · L3 · [Native-RUA · RoboDojo clocks](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/results.jsonl)
- 新增 · B · L3 · [VegaRUA](https://github.com/modaxiansheng/VegaRUA/blob/6ac1bc9b7e1a66933e3af7a180b90b1c3e575fe9/README.md#L7-L23)
- 新增 · B · L3 · [ActBridge · code review](https://github.com/yaowu-ai/actbridge-robodojo-submission/blob/9cc47a6394a4fe8d8d32246639494f6d0c6603d5/README.md#L20-L46)
- 新增 · B · L3 · [Recovery feedback · 8B](https://github.com/YanK1n9/robot-agent-runtime/blob/6f233c6d3a09837a2550c9203c7a2eb6eab7e375/README.md#L88-L106)
- 新增 · B · L2 · [HWM-0](https://arxiv.org/abs/2612.24933v1)
- 新增 · B · L3 · [Pi-RUA](https://github.com/hku-sail/Pi-RUA/blob/3825a2fda5a1926358fad7dcdbb21857f9a01d95/README.md#L64-L75)
- 新增 · B · L2 · [Hypa](https://hy.tencent.com/research/hypa?langVersion=zh)
- 新增 · B · L3 · [Prefetch-ReGround](https://arxiv.org/abs/2612.41960v1)
- 新增 · B · L2 · [DexWAR](https://arxiv.org/abs/2612.41909v1)
- 新增 · B · L2 · [TRIAD](https://arxiv.org/abs/2612.41839v1)
- 新增 · B · L3 · [RecoveryLadder](https://github.com/JerryPlain/RecoveryLadder/blob/7e0f39d75549b88b8a761b2e4a605c10f73b6e4f/README.md#L99-L165)
- 新增 · B · L3 · [Robot leaderboard noise](https://github.com/nagpalkrishna5/robot-leaderboard-noise/blob/890de9ecca7b900408bdb97716e9ea815e6763e7/README.md)
- 新增 · B · L2 · [Uni-MemRSI](https://arxiv.org/abs/2612.41662v1)
- 新增 · B · L2 · [ImiAgent](https://arxiv.org/abs/2612.41945v1)
- 新增 · B · L2 · [LyapEvolve](https://arxiv.org/abs/2612.41600v1)
- 新增 · B · L3 · [Franka RSI v9.1](https://github.com/rocos-sia/code-policy/blob/d70c640b09974dbfbd29a284cfc8d660168b43e6/docs/RSI_V9_1_REPORT.md#L155-L180)
- 新增 · B · L2 · [Contract-grounded BTs](https://arxiv.org/abs/2607.12220v2)
- 新增 · B · L2 · [Synthoid · Verifiable Experience](https://arxiv.org/abs/2612.41881v1)
- 新增 · B · L2 · [WareVerse](https://arxiv.org/abs/2612.41737v1)
- 新增 · B · L2 · [JoyBench 1.0](https://arxiv.org/abs/2612.41875v1)
- 新增 · B · L2 · [3DProgramWorld](https://arxiv.org/abs/2612.41623v1)
- 修订 · B · L3 · [Goal4Manip](https://github.com/yaoxinglin6/Goal4Manip/blob/85a90bd298f50fb0bee66cd4a145e30577b261d1/results/r2_5ep/README.md#L24-L32)
- 修订 · B · L3 · [OpenETA-RL](https://github.com/OpenMOSS/OpenETA-RL/blob/7d96f70e14e59f7b34f420428b0a0ff8d8c0147c/assets/ETA0-RL.pdf#page=7)
- 修订 · B · L3 · [DRUA](https://github.com/SMU-DIGA/drua/blob/5c19895e9921db994a44846b9105d615a395ee7e/data.json)
- 修订 · B · L3 · [Smoothness audit](https://arxiv.org/abs/2610.17427v2)
- 修订 · B · L2 · [URAI](https://arxiv.org/abs/2609.39018v2)
- 修订 · B · L2 · [HINT](https://arxiv.org/abs/2609.02653v5)
- 修订 · B · L3 · [RUA-FactoryBench](https://github.com/terrense/aubo-rua-mujoco-bench/blob/bf92ee495e1fc8ef8c648b1c599b1abe1a0e1c67/docs/pilot.md#L7-L40)

### 其他资料 · 4

- 新增 · 关联至 Native-RUA · [Native-RUA · RoboDojo traces](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/submission.json)
- 修订 · 关联至 RoboAgentLab · [RoboAgentLab · Platform](https://github.com/RoboAgentLab/RoboAgentLab/blob/4e2a2512bad624a7cec81d8aa80ad648ac7e910c/services/pi_embodied_services/robots/libero/msp_hooks.py#L15-L35)
- 新增 · 关联至 Rehearse-4B · [Rehearse-4B · training records](https://github.com/JayCheng113/Rehearse-4B/blob/eff4afd4db99b7f1550f2d7240a4f85505df7d97/dataset/records/training.csv)
- 修订 · 关联至 Smoothness audit · [Smoothness audit · seed scores](https://github.com/imjbassi/smoothness-metric-audit/blob/db6aee396f5a9900552aef9d3e29485bdb63ed09/results/train_results_all.csv)
