# Robot Agent Atlas · 阅读清单 · 2026-12-25

[研究简报](../updates/README.md) · [判断记录](decisions.tsv) · [阅读规则](../AGENTS.md)

共 804 篇论文及报告，276 项关联资料，0 篇论文尚无分级记录。

S 30 · A 180 · B 432 · C 162

本轮 171 条增量中，0 条待判断或复核，其中论文 0 篇。

- S 超出建议预算 10 项。复查同题工作是否仍值得独立阅读。
- A 超出建议预算 120 项。复查同题工作是否仍值得独立阅读。
- B 超出建议预算 282 项。复查同题工作是否仍值得独立阅读。

## 关联复评

评级变化 217 篇，复评维持 488 篇，待处理 0 项。

- **Robotic Programmer** · C → B · 视频合成程序经下游执行验证，可作固定技能接口的数据基线。 (2026-12-25 · 触发项 @scope · [§§III-B, IV-A1, Table I, Fig. 4](https://arxiv.org/html/2501.04268v1#S3.T1.1.4))
- **Hi Robot** · C → B · 同数据盲测中途澄清与排除指令，为合成对话监督提供独立对照。 Hi Robot 用合成互动研究对话规划器如何处理排除条件。NegaAlign 测试已提供排除配对的动作策略，未覆盖对话与澄清。 (2026-12-25 · 触发项 2610.11952 @scope · [§§4.3, 5.2–5.4, Figs. 7–8](https://arxiv.org/html/2502.19417v2#S4.SS3.p1.1))
- **Agentic Robot** · C → B · 长任务对复核周期敏感，短任务差异小，调度基线应按时长拆分。 (2026-12-25 · 触发项 @scope · [§§2.4, 3.1, 3.4, Fig. 4](https://arxiv.org/html/2505.23450v2#S3.SS4.p2.1))
- **CUPID** · A → B · 重心偏移改变两种推箱示范的价值，选数据要先明确目标偏移。 (2026-12-25 · 触发项 @scope · [§5, §§6.1–6.3, Fig. 4b, §§7.2 and 9, App. B.3](https://arxiv.org/html/2506.19121v2#S6.SS2))
- **Soft-body Real2Sim-Eval** · B → A · 策略相关性提高仍有大量回放判错，软体仿真应分别验收排名和单例一致性。 (2026-12-25 · 触发项 @scope · [§§III–IV, Tables I and VIII, Appendix B.2](https://arxiv.org/html/2511.04665v2#S4.T1))
- **FAEA** · C → B · 无关提示增加开支却少解三例，评估知识迁移应加入无关经验对照。 (2026-12-25 · 触发项 @scope · [§§II, III-C, Table VI](https://arxiv.org/html/2601.20334v2#S3.SS3.SSS0.Px2.p1.1))
- **SERP** · C → B · 分开消融推理与梯度更新，实机优势集中于窄通道，宜按通行余量分组。 (2026-12-25 · 触发项 @scope · [§§III–IV, V-A, V-C, Tables II, IV](https://arxiv.org/html/2603.02772v2#S5.SS1.p4.1))
- **Sim–real co-training** · B → A · 固定配比后对齐可帮忙也可有害，合成数据配比应和对齐方法联合评测。 (2026-12-25 · 触发项 @scope · [§4.2, Figs. 5, 7–8, §5.2, Table 2, Appendix D.6](https://arxiv.org/html/2604.13645v1#S4.T2))
- **VAP-TAMP** · C → B · 同场拆分前提检查和效果检查，故障注入偏向事后才显现的错误。 (2026-12-25 · 触发项 @scope · [§§IV-C, V-B, Tables II–III](https://arxiv.org/html/2604.26988v1#S5.T3.4.2))
- **AgentChord** · C → B · 真机重复扰动检验预编恢复分支，托盘任务持平提示复合故障仍需单测。 (2026-12-25 · 触发项 @scope · [§§III-C–D, IV-A, IV-C, V, Table II](https://arxiv.org/html/2605.11951v1#S4.T2.2.1.9))
- **Guava** · B → A · 中途注入故障再蒸馏主要改善未见任务，已见推篮退化要求保留回归集。 (2026-12-25 · 触发项 @scope · [§§2.2–2.3, 3.2, 3.4, Table 2](https://arxiv.org/html/2606.18363v3#S3.SS2.p4.1))
- **RATs** · B → A · 固定执行器对照主动、随机与不练习，可判断算力应投向何种练习。 (2026-12-25 · 触发项 @scope · [§§3.2–3.4, 4.3–4.4, Tables 3–4](https://arxiv.org/html/2606.19419v1#S4.SS4.p1.1))
- **ENPIRE** · S → A · 实机并发缩短调通时间也增加资源消耗，给出真机研发排程的关键对照。 (2026-12-25 · 触发项 @scope · [§§2.1–2.2, 3.1–3.3, 4, Fig. 7](https://arxiv.org/html/2606.19980v2#S3.SS1.SSS0.Px1.p1.1))
- **GaP** · C → B · 逐版用新实例筛退化后再比吞吐，适合评估仿真内程序优化。 (2026-12-25 · 触发项 @scope · [§§4.2, 5.6, Fig. 3, Table 3](https://arxiv.org/html/2607.05369v3#S5.T3.4.1.3))
- **Cortex** · C → B · 同一执行器交给人和模型指挥，能估长任务调度差距，仍依赖底层微调。 (2026-12-25 · 触发项 @scope · [§§3.4, 4.3, Table 3](https://arxiv.org/html/2607.05377v1#S4.T3.2.5))
- **REAL** · C → B · 上层探索与询问可经统一接口迁至真机，底层微调须另计。 (2026-12-25 · 触发项 @scope · [§§4.2–4.3, 5.3, Table 2, §6](https://arxiv.org/html/2607.13653v2#S5.T2.6.5))
- **Physical Agency** · C → B · 广泛真机对照支持组合规划与策略，简单抓放接近饱和，需分难度报告。 (2026-12-25 · 触发项 @scope · [§§3.4–3.5, 4, 5.2, Table 3](https://arxiv.org/html/2607.21725v1#S5.T3.1.1.10))
- **MMPF** · A → B · 人工错标场景下纠正标签优于删样，整任务上的自然噪声仍需另测。 (2026-12-25 · 触发项 @scope · [§§III, IV-A–B, D–G, Tables III–IV and VII, §V](https://arxiv.org/html/2608.07895v1#S4.T7))
- **Thea** · C → B · 所有误判都指向成功，均衡样本说明应单列错误放行，部署频率仍未知。 (2026-12-25 · 触发项 @scope · [§§4.2, 5.3, Fig. 9](https://arxiv.org/html/2608.11246v1#S5.SS3.p2.1))
- **SHAPER** · C → B · 固定执行与规划后测技能改写，任务形式和目标同时变化仍难迁移。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.1–4.2, Tables 1–2, §4.4](https://arxiv.org/html/2608.11350v2#S4.SS2.SSS0.Px1.p1.1))
- **BATON** · B → A · 固定探索后删去交接条件，阶段分掩盖整链退化，技能库应保存入口条件。 BATON 在 26 项任务上检验智能体记忆中的交接条件。Foresight Residual RL 在一条固定序列上改变控制器训练方式，保留两者的独立证据。 (2026-12-25 · 触发项 2607.16506 @scope · [§§3.3, 4.1, 4.3, Table 3](https://arxiv.org/html/2608.16889v3#S4.T3.2.3))
- **AGM** · C → B · 误拒放置会导致重复投放，按可撤回性设阈值比统一门槛更有依据。 (2026-12-25 · 触发项 @scope · [§§3.3–3.4, 4.4, Table 3](https://arxiv.org/html/2608.29537v2#S4.T3))
- **EmbodiedSkills** · C → B · 同状态分支训练只多完成八条整链，应核算实际到达干预点的比例。 (2026-12-25 · 触发项 @scope · [§§3.4, 5.4, 6, Table 6](https://arxiv.org/html/2609.01281v2#S5.T6))
- **2AM** · C → B · 完整历史相同，二维指点优于详述目标，换接口仍需重训动作模型。 (2026-12-25 · 触发项 @scope · [§§3.3, 5.2, Table 1](https://arxiv.org/html/2609.11308v3#S5.T1.10.8))
- **SmolVLA deployment** · A → B · 文本宽度改变空间任务表现却几乎不改尾延迟，导出验收应包括闭环测试。 (2026-12-25 · 触发项 @scope · [§§II–IV, Tables II–VI](https://arxiv.org/html/2609.14146v2#S3.T5))
- **ARSTAG** · C → B · 固定训练预算后随机化只在执行扰动下获益，数据验收应分扰动类型。 (2026-12-25 · 触发项 @scope · [§§III-A–D, IV-C, Table II](https://arxiv.org/html/2609.24563v1#S4.SS3.p1.1))
- **EmbodiedSWE** · A → B · 智能体扩增提高留出评分，取灯泡的部分进展仍需和完整取下分开。 EmbodiedSWE 改变解法和场景增广，DexTutor 另测示范来源，学生训练协议不同。 (2026-12-25 · 触发项 @scope dextutor-study · [§§4.1–4.3, Tables 1–2, 22](https://arxiv.org/html/2609.27308v2#S4.T1.2.8))
- **X2Real** · A → B · 加入精细操作后相关性下降，单策略跨任务拟合无法检验多策略排名。 (2026-12-25 · 触发项 @scope · [§§3.2.3, 4.1.1–4.1.2, Eqs. 12–14, Figs. 18–21](https://arxiv.org/html/2609.27449v3#S4.SS1.SSS2))
- **RegenHarness** · C → B · 环线起点已满足终点容差，独立验收还要检查是否真正出发。 (2026-12-25 · 触发项 @scope · [§4.4, §§6.5–6.6](https://arxiv.org/html/2609.27612v1#S6.SS6.p1.1))
- **RACaP** · C → B · 冻结后更换本体与控制后端表现下滑，应把直接迁移与再开发分报。 (2026-12-25 · 触发项 @scope · [§§3.4–3.5, 4.2–4.3, 5, Table 1](https://arxiv.org/html/2609.29394v1#S3.SS4.p1.1))
- **World Action Agent** · C → B · 对照空库、种子库和修订库，能区分经验积累和首次示范的贡献。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.1–4.3, Table 1](https://arxiv.org/html/2609.29964v1#S4.SS3.p1.1))
- **RAPID** · C → A · 同加合成场景后两套程序表现方向相反，扩增前应联测技能表示与验收。 (2026-12-25 · 触发项 @scope · [§§V-A–C, VI-A–B, Table II](https://arxiv.org/html/2609.30249v1#S6.SS2.p1.1))
- **FIND** · B → A · 按近期失败安排可衔接真机任务，独立复验提升且量出人工复位负担。 (2026-12-25 · 触发项 @scope · [§§III-B–C, IV-B, V, Fig. 3, Table II](https://arxiv.org/html/2609.32069v2#S4.SS2.SSS0.Px3.p1.1))
- **CodeActionBench** · C → B · 隐藏判分器区分误报完成和未表态，固定场景也能检验停止协议。 (2026-12-25 · 触发项 @scope · [§§3.4–3.5, 4.4, Table 2, §5](https://arxiv.org/html/2609.33807v1#S4.T2.4.1))
- **DexAgent** · C → B · 从人类视频一路测到真机闭环，接触失败揭示仿真筛选的缺口。 Human2Sim 同样用视频重定向，但一次完整测试无法替代 DexAgent 多任务试验，也没有隔离工具库的贡献。 (2026-12-25 · 触发项 @scope human2sim-persim · [§§III-A, III-E, V-B, VI, Tables III–IV](https://arxiv.org/html/2609.35318v2#S4.T4.4.1.4))
- **Spotter** · C → B · 并行监督缩短成功回合用时，完整效率比较还需计入失败回合。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.4, Fig. 6, §5](https://arxiv.org/html/2609.36808v2#S4.SS4.p1.1))
- **Encore** · C → B · 增加示范改善总体表现却拖累插管，示范数量应按任务曲线选取。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.5, Table 2](https://arxiv.org/html/2609.37359v1#S4.SS5.p2.1))
- **Harness evolution study** · A → B · 无条件采纳会使训练分后期回落，只保留历史最佳也缺独立验证。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.3, Fig. 3](https://arxiv.org/html/2609.39304v4#S4.SS3.SSS0.Px1.p1.1))
- **LIBERO-Agent** · C → B · 同初态连续三次验收揭示稳定识别与稳定完成的差距。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.1–4.2, Table 1](https://arxiv.org/html/2609.39507v1#S4.SS2.SSS0.Px1.p1.1))
- **CUA-Speedrun** · B → C · 桌面读写加快但整轮变慢提供计时反例，仍缺物理动作链路。 (2026-12-25 · 触发项 @scope · [§§2.1–2.3, Fig. 5, Tables 1, 4 and 7](https://arxiv.org/html/2609.40284v1#S3.F5))
- **NEEDLEWORK** · A → B · 固定合成连接数后核验仍有益，持续接触场景的轨迹拼接仍待检验。 (2026-12-25 · 触发项 @scope · [§§3.2–3.4, 4.1–4.6, Figs. 4, 7, 12, App. A.2](https://arxiv.org/html/2610.02339v2#S4.F12))
- **Skill2Real** · C → A · 固定模型和接口后，任务组合层让真机抽屉从零到半数成功，局部技能仍不足。 Skill2Real 对照不同技能接口的真机结果。Versal 的单次桌面整理计时无法替代该对照。 Skill2Real 固定调用模型和接口检验技能组合。SkilledVLA 同时改变调用方与参数格式，仍需保留前者的控制实验。 (2026-12-25 · 触发项 2611.41634 @scope versal · [§§3.1–3.4, 4.4, 5.2, Table 1](https://arxiv.org/pdf/2610.02788v2#page=8))
- **RobotUse** · C → B · 移除抓取工具后两系统退化不同，可用缺工具测试区分依赖程度。 (2026-12-25 · 触发项 @scope · [§5.2, Fig. 5](https://arxiv.org/html/2610.04929v2#S5.SS2.SSS0.Px2.p1.1))
- **EmbodiedSmith** · B → A · 固定示范时长下混合布局改善随机测试却损害简单任务，直接影响采样配比。 相同的示范时长下，调整布局比例对简单场景和随机场景有相反影响。FOCUS 没有单独测量筛掉遮挡样本后困难布局的覆盖。覆盖和有效性都值得控制，CAST 还加入了目标域标签，不能直接估计布局比例效应。 (2026-12-25 · 触发项 2506.19121 2603.11634 2607.06442 2610.38221 2611.05368 2612.01738 2612.29411 @scope focus-task-results · [§§4.2–4.3, Tables 3–4](https://arxiv.org/html/2610.07969v1#S4.T4))
- **RoboRender** · A → B · 同一动作多生成外观仍落后于扩大开门轨迹池，接触几何还需复查。 RoboRender 测生成视频训练的机器人策略能否迁移。画面和仿真轨迹一致仍不能说明下游收益。 (2026-12-25 · 触发项 2612.03471 @scope · [§§III-C, V-A–B, Table III and Fig. 8, pp. 6–8](https://arxiv.org/pdf/2610.09254v1#page=7))
- **RobotWorld** · C → B · 持续悬停和松手后支撑能复用为时序验收，单次运行不宜排模型。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.3, 5.1–5.2, Fig. 7](https://arxiv.org/html/2610.10409v1#S5.SS3.p1.1))
- **Agentic RSR** · C → B · 逐项配对揭示仿真通过后的迁移率会掩盖前期失败，应并报全体结果。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.4, Table 4](https://arxiv.org/html/2610.10479v2#S4.SS4.p4.1))
- **EmbodiedRSI** · C → B · 仿真改进迁至微调底座后真机均值上升，眼镜抓取退步要求逐项回归。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.3, Table 3](https://arxiv.org/html/2610.10498v2#S4.SS3.p3.1))
- **Fly-by-Code** · C → B · 主动诊断比只读日志减少误报，仍有超时未表态，声明精度须单列。 (2026-12-25 · 触发项 @scope · [§§3, 4.1–4.2, 6, Table 1](https://arxiv.org/html/2610.12549v1#S4.T1.2.1.3))
- **EmbodiedCLBench** · C → B · 上下文学习与技能库排名随执行框架翻转，组合迁移需跨框架验证。 (2026-12-25 · 触发项 @scope · [§§3.4, 4.1–4.2, Table 1, §5.4](https://arxiv.org/html/2610.13021v1#S4.T1.4.1))
- **EndoForge** · A → B · 台架迭代支持保留失败样本，人工批准和提示变化限制了自主研发结论。 (2026-12-25 · 触发项 @scope · [Results, Table 1, Figs. 3–6, Discussion](https://arxiv.org/html/2610.13376v2#Sx2.T1))
- **BT-Agent** · A → B · 同一住宅内文本筛选能缩小候选范围，行为树仍需进入物理环境验收。 (2026-12-25 · 触发项 @scope · [§3.2, §5.3, Fig. 4](https://arxiv.org/html/2610.13862v1#S5.SS3.SSS1.p2.1))
- **VLM manipulation memory** · C → B · 配对观测改动在两模型上收益相差悬殊，记忆测试要控制采帧和末态说明。 (2026-12-25 · 触发项 @scope · [§§3, 6–7, Table 4](https://arxiv.org/html/2610.17350v2#S6.T4.2.5))
- **Smoothness audit** · A → B · 混有失败的轨迹池中平滑度筛选落后于随机，成功示范池还需单独检验。 (2026-12-25 · 触发项 @scope · [§§4–5, Tables 3–5, train_results_all.csv](https://arxiv.org/html/2610.17427v1#S5.T3))
- **SEAR** · B → A · 相同预算下分离长会话和跨题继承，能排除把更多调试时间算成演化收益。 (2026-12-25 · 触发项 @scope · [§§2.4, 3.1–3.2, Table 5](https://arxiv.org/html/2610.18792v2#S3.SS1.p4.1))
- **Who Improves the Robot?** · B → A · 明确如何对照新旧学习流程，为递归自改进主张提供可检验的门槛。 (2026-12-25 · 触发项 @scope · [§§2.1, 2.3, 6.2, Definition 2, Fig. 3](https://arxiv.org/html/2610.18842v1#Thmdefinition2))
- **AutoRSR** · B → A · 等量合成示范明显落后，扩量才接近遥操，估算替代成本必须看学习曲线。 (2026-12-25 · 触发项 @scope · [§§III-C–D, IV-A–D, Tables I–V, VII–VIII](https://arxiv.org/html/2610.20336v1#S4.T1))
- **RAX** · A → B · 并行开发缩短吐司任务耗时，完整成功和部分评分却指向不同结论。 (2026-12-25 · 触发项 @scope · [§§3.3–3.5, 5.3.1, Table 7](https://arxiv.org/html/2610.22496v1#S5.SS3.SSS1.p1.1))
- **HexaShell v4** · A → B · 丢抓中断配合训练改善已见任务，八项未见任务不足以确认迁移收益。 HexaShell 比较已训和留出任务上的学习迁移。RoboDive v2 把它当作运行基线，改变调度和推理强度。 AgentDexter 的工具配置改变，不能借其汇总成绩重新估计 HexaShell 的训练迁移效果。 HexaShell 的迁移结果与两段成功动作日志检验的问题不同。v2 和 v3 同时改变模型和布局数，也不能直接比较。 (2026-12-25 · 触发项 @scope agentdexter robodive-v2-hexashell robodive-v3-motion-gaps · [§3, §4.8, Tables 6–8](https://arxiv.org/html/2610.23479v4#S4.SS8.p5.1))
- **FlashRT-PAI** · A → B · 分支可恢复兼容的推理上下文，新画面仍要重算，两条路径应分开计时。 (2026-12-25 · 触发项 @scope · [§§4.1–4.5, Tables 4, 6–7, App. A.2, Tables 10–12](https://arxiv.org/html/2610.24349v2#S4.T6))
- **The Bitter Lesson** · C → B · 计入动作与思考后的真机吞吐可指导部署，每小时产出和单项成本需分看。 (2026-12-25 · 触发项 @scope · [§§3, 5, Figs. 5–6](https://arxiv.org/html/2610.25287v2#S5.p2.1))
- **CTR** · A → B · 过早伸入柜门暴露时序约束的作用，复用生成流程还需人工设定和复核。 (2026-12-25 · 触发项 @scope · [§§4.1–4.3, 5.2–5.5, Tables 1–5, Apps. F–G, Tables 13–14](https://arxiv.org/html/2610.26507v3#S5.T1))
- **PhysRSI-Eval** · C → B · 冻结工作区再增原始记录未见明显收益，适合检验保留何种经验。 PhysRSI-Eval 改变交付给未见布局的资料。Real2SimLab 核验相同交付物重跑能否一致。 (2026-12-25 · 触发项 2611.34849 @scope · [§§3.2, 6.2, 7, Table 9](https://arxiv.org/html/2610.26848v1#S6.SS2.p1.1))
- **RobotAgentBench** · A → B · 五项任务的平均排序能作初步参照，只有一个编程智能体无法比较框架迁移。 (2026-12-25 · 触发项 @scope · [§§2.2, 3.4, Table 3](https://arxiv.org/html/2610.34649v1#S3.T3.7.1.3))
- **OmniBrain-0** · C → B · 同一外部模型接入经验库后跨三套件获益，可单测检索权限。 (2026-12-25 · 触发项 @scope · [§§5.2, 6.3, Fig. 11, §7](https://arxiv.org/html/2610.36013v1#S6.SS3.SSS0.Px3.p1.1))
- **RoboAuto** · A → B · 开发期可留出试验检验抓取假设，诊断和阶段搜索的贡献尚未拆开。 (2026-12-25 · 触发项 @scope · [§3.3, §4.2, Apps A.2, A.4, Tables 2, 9, 12, Fig. 14](https://arxiv.org/html/2610.36533v1#A2.T9))
- **TinyAstral** · C → B · 固定样本后去除推理字段在三套测试都退步，适合指导蒸馏数据保留。 (2026-12-25 · 触发项 @scope · [§§3.3–3.4, 4.4](https://arxiv.org/html/2610.41216v2#S3.SS3.SSS0.Px1.p1.1))
- **VLALagBench** · A → B · 异步高频更新优于低频零延迟，测量时延代价要固定反馈频率。 VLALagBench 改变移动盘子任务的更新频率。OmniDive 在同频下改变动作索引，两者揭示了不同的时序故障。 VLALagBench 在移动盘子上改变注入延迟和更新频率。SwiftRTC 在真机传送带上观察到延迟相近、目标跳变不同的情况。两组实验互补，均未单独分离延迟效应。 更改瓶子入桶的评分规则会影响缓存策略排名。VLALagBench 直接干预推理延迟和更新频率。 (2026-12-25 · 触发项 2609.37771 2612.39884 @scope omnidive-streaming repo-omnidive · [§§3.5–3.6, 4.1–4.4, Fig. 8b, App. D Table 6](https://arxiv.org/html/2611.03103v2#S4.SS3.p4.1))
- **VerifLM** · B → A · 同一真机任务对比单模型与多参数验证，支持将参数不确定性纳入动作筛选。 (2026-12-25 · 触发项 @scope · [§§IV-F–G, V, Table VI](https://arxiv.org/html/2611.03268v1#S5.SS5.p2.1))
- **ARP-Agent** · A → B · 减慢规划同时拉长计划年龄并减少调用，难单独估计陈旧计划的代价。 ARP-Agent 在 RoboLab 主动改变规划延迟。新记录量化了等待成本，未控制延迟和物理配置，仍需保留前者的实验。 (2026-12-25 · 触发项 @scope openrobotharness-robolab120 · [§§3.2, 4.3, 4.7, Table 6 and Appendix D.2](https://arxiv.org/html/2611.05155v2#S4.T6))
- **GUILD** · A → B · 按估值分配补采可指导遥操排期，但仍要预留目标示范和人工成本。 (2026-12-25 · 触发项 @scope · [§§4.1–4.2, 5.1, Fig. 3, Apps. B.2 and E](https://arxiv.org/html/2611.05368v1#S5.F3))
- **HITCH** · C → A · 少量同题轨迹提升本套成绩却损害留出任务，示范配比须看跨套回归。 (2026-12-25 · 触发项 @scope · [§§III-B–E, IV-A, IV-C–D, V, Table II](https://arxiv.org/html/2611.08039v1#S4.T2.2.5))
- **RoboARCade** · C → B · 纯文本修订接近成功示范得分，误报仍在，复用评测须保留停止检查。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.3, Table 2](https://arxiv.org/html/2611.08209v2#S4.SS3.p1.1))
- **A2-MEAS** · C → B · 局部恢复与整题完成排名相反，评纠错要追踪触发样本直至终局。 (2026-12-25 · 触发项 @scope · [§§2.1, 2.4, 6.3, Table 13, Fig. 14, §7.3](https://arxiv.org/html/2611.09124v1#S6.SS3.p1.1))
- **AMP1** · B → A · 只留笔记已接近完整练习收益，检验代码记忆应纳入文字对照。 (2026-12-25 · 触发项 @scope · [§§2C, 4E, Fig. 4F–N](https://arxiv.org/html/2611.09892v4#S2.SS3.SSS0.Px1.p2.1))
- **SimplEvo** · C → B · 同一场景链中记忆收益依动作接口而变，视觉回放甚至拖累策略组。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 5.1–5.2, Table 5](https://arxiv.org/html/2611.11509v1#S5.SS1.SSS0.Px1.p1.1))
- **RAIL** · A → B · 编码器更新方式影响师生差距，仿真表征对齐结果仍缺实机操作对照。 (2026-12-25 · 触发项 @scope · [§§3.4, 5.1–5.3, 6, App. D.3, Table 2 and released QuarterCheetah code](https://arxiv.org/html/2611.12251v1#S5.T2))
- **Genie Sim Benchmark** · A → B · 海绵参数跨引擎后举升失败，单条真机轨迹适合排查接触误差。 (2026-12-25 · 触发项 @scope · [§§II-C–E, IV-B, Tables B1–B2, D3 and D9, Fig. 7](https://arxiv.org/html/2611.15020v1#A2.p2.1))
- **JustRUA** · B → C · 保留历史与截短动作提供设计线索，沿用筛选集限制独立验证。 JustRUA 保留 C。它同时改变了动作截断与历史保留。Qwen 对照固定短时限、改变历史内容，没有整局成功可用于排序。 (2026-12-25 · 触发项 @scope qwen-robot-history-sweep · [§§2.4, 3.4, 8](https://arxiv.org/html/2611.16009v1#S3.SS4.p2.1))
- **Agentic-Teacher** · B → A · 从学生失败处生成接管数据优于全程代码示范，直接改变采样起点。 Agentic-Teacher 对照在失败处接管和全程示范。DexTutor 比较操作员与程序的数据来源。 按来源分配预算与挑选学生失败后缀是两项决策，尚无同一总预算下的联合比较。 v3 更正八项 LIBERO 分数，均分从 87.8% 改为 89.8%。基座沿用采集回合，不能当成相同留出初态。保留 A 的依据是微调组等量数据下 89.8% 对 76.0%。 (2026-12-25 · 触发项 2611.17394 2612.39999 @scope dextutor-study · [§§III-B–C, IV-A–D, V, Tables I–V, Fig. 4 and v2 Table I](https://arxiv.org/html/2611.17394v3#S4.T2))
- **SR-VLA** · B → A · 只追求最短等待损失成功率，观测复核挽回效果，提供可操作的异步执行对照。 (2026-12-25 · 触发项 @scope · [§§III–IV, Tables III–V, Fig. 6](https://arxiv.org/html/2611.22356v2#S4.SS3.p1.1))
- **AgenticTask** · B → A · 复合任务极少有连续执行证据，生成量与可执行任务量应分列。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.2–4.6, Tables 1–4, App. A](https://arxiv.org/html/2611.26046v3#S4.T1))
- **Reasoning on Call** · C → B · 在监控之外增加介入改善仿真与真机结果，触发事件贡献仍待拆分。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.4–4.5, Table 3, Fig. 6b](https://arxiv.org/html/2611.26341v2#S4.SS5.SSS0.Px2.p1.1))
- **EvoTER** · C → B · 仿真技能缩短真机首胜路径，插管总用量反升，需同步核算开发成本。 (2026-12-25 · 触发项 @scope · [§§III-C–D, IV-D, Table II](https://arxiv.org/html/2611.27797v1#S4.SS4.p3.1))
- **Judgment-in-the-Loop** · B → A · 等量接管片段优于整程示范片段，混入自身成功与回放可减轻旧能力损失。 Judgment-in-the-Loop 判断何时交给上层接管并如何复用干预片段。Cardea 在单个策略内部调节注意力，没有对照接管决策。 Versal 展示运行中接管。Judgment-in-the-Loop 还把干预用于下一轮微调，保留对后续策略的独立证据。 Judgment-in-the-Loop 还检验如何利用干预片段改进后续策略。Kairos 固定权重比较运行时监督，两种结果分别保留。 (2026-12-25 · 触发项 2612.00978 2612.27229 @scope versal · [§§3.4–3.6, 4.1, 4.4, Table 6](https://arxiv.org/html/2611.30188v2#S4.SS4.SSS0.Px1.p1.1))
- **RoboHarness-Zero** · C → A · 逐例核查救回与退步，固定重发也解开多例，接管收益需扣除重试作用。 RoboHarness-Zero 在 200 对 RoboCasa365 场景上测干预并对照重发指令。此处比较同一恢复状态的结局，缺少直接续跑对照。 (2026-12-25 · 触发项 @scope xr1-recovery-study · [§§3.5–3.7, 4.1, 4.5–4.6, Table 6](https://arxiv.org/html/2611.30550v1#S4.SS5.p2.1))
- **Robo-MOPD** · C → B · 专项教师蒸馏与在线强化学习跨基准胜负互换，训练路线须按域选取。 (2026-12-25 · 触发项 @scope · [§§3.2–3.4, 4.1–4.3, Table 1, Fig. 3](https://arxiv.org/html/2611.30997v3#S4.SS2.SSS0.Px2.p2.1))
- **RoboUniverse-10K** · S → A · 从视频建环境到工具轨迹训练给出规模化实例，单双臂落差仍大，缺少等成本来源对照。 视频重建后能否独立重置、验收并批量训练仍是独特证据。五次依次修改没有测试跨场景可靠性。 (2026-12-25 · 触发项 @scope human2sim-persim · [§§2.3, 3.1, 4.1–4.2, Fig. 9, Table 3](https://arxiv.org/html/2611.31002v1#S4.T3.6.1.3))
- **ReWeave** · C → B · 来源拟合下降而新任务均分上升，长程又退步，须按迁移目标选版本。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.1, 4.3, Table 3 (panel A, shared distillation)](https://arxiv.org/html/2611.31053v1#S4.SS3.p1.1))
- **ChronotopeGym** · B → C · 移动点击展示更新坐标的价值，任务特定规则未验证运动可行性。 (2026-12-25 · 触发项 @scope · [§§3–5, Fig. 1b and Table 1](https://arxiv.org/html/2611.31522v1#S5.T1))
- **OVOK** · B → C · 两个视频集的位姿估计落差提示域偏移，缺少在线执行验证。 (2026-12-25 · 触发项 @scope · [§§4.1–5.4, Table 1, Figs. 7–8, Apps A, C](https://arxiv.org/html/2611.32185v3#S5.T1))
- **SkillHarness** · C → B · 固定执行器后提交前复查大幅改善路线完成，真机规则另经人工修订。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.3, Fig. 2](https://arxiv.org/html/2611.32186v1#S4.SS3.SSS0.Px1.p1.1))
- **Atomic Policy** · C → B · 保留阶段检查后单独移除重规划，显示恢复价值随任务依赖变化。 (2026-12-25 · 触发项 @scope · [§§3, 4.3, Table 3](https://arxiv.org/html/2611.32813v1#S4.SS3.p2.1))
- **OmniAct** · A → B · 大规模本体库可参考双重留出设计，仿真和真机步数不同限制直接比较。 (2026-12-25 · 触发项 @scope · [§§2.3, 3.2–3.3, Tables 1, 3, 5, generator and policy source](https://arxiv.org/html/2611.33158v2#S2.SS3))
- **DemoFoundry** · C → B · 固定轨迹和训练设置后比较渲染器，真机收益可归于配对微调。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.3–4.5, Table 4, Fig. 7](https://arxiv.org/html/2611.34671v1#S4.SS4.SSS0.Px1.p1.1))
- **RoboEvo²** · B → A · 撤掉上层程序后仍测策略进步，能检验纠偏经验是否真正进入部署策略。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.1](https://arxiv.org/html/2611.34675v1#S4.SS1.p2.1))
- **PCW** · A → S · 用故障注入验证智能体编写的检查，再检测已达子目标失效并重做相关步骤。 PCW 在机器人运行时破坏已达成子目标，测试能否发现并恢复。软件测试失效与实际恢复的证据不同。 SimAudit 修正外部判分，PCW 检验智能体是否发现环境破坏并恢复。 (2026-12-25 · 触发项 2611.25179 2612.10354 @scope · [§§3.4, 4.3, Figs. 3–5, Table S4](https://arxiv.org/pdf/2611.36808v1#page=8))
- **Tactile oversight** · C → B · 触觉模式可编成局部反馈程序，跨传感器复用仅在仿真验证。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.1–4.4, Fig. 4, Table 3](https://arxiv.org/html/2611.38632v1#S4.SS2.SSS0.Px1.p1.1))
- **RoboVerify** · C → B · 固定候选数后几何复核仍提高恢复率，给定故障起点只测如何接管。 (2026-12-25 · 触发项 @scope · [§3.3, Fig. 2, §§5.1, 6, Fig. 8](https://arxiv.org/html/2611.40769v3#S6.SS0.SSS0.Px3.p1.1))
- **KARD** · A → B · 复核技能笔记有助接触操作，还需分开测试删除布局常数和保留检查方法。 KARD 已包含无跨局记忆的参赛版和复核技能实验。两组评测协议不同，应分别标注，共用已有评级。 (2026-12-25 · 触发项 @scope repo-knowinagent-uni-lite · [§§2, 5, 6.2–6.3, Table 8, App. A Fig. 10](https://arxiv.org/html/2612.01893v2#S6.T8))
- **GigaEvo** · C → A · 熟悉厨房仅换初态就少成功三十五次，程序验收须保留独立重置集。 (2026-12-25 · 触发项 @scope · [§§3.3–3.4, 4.2, Table 2](https://arxiv.org/html/2612.02290v2#S4.SS2.SSS0.Px2.p1.1))
- **WASD** · C → B · 冻结权重也能通过改未来表征纠错，固定台架和可暂停执行限制实时外推。 (2026-12-25 · 触发项 @scope · [§§4.1–4.2, 5.5, Table 6](https://arxiv.org/html/2612.02446v1#S5.SS5.p1.1))
- **ReSOAR** · C → B · 实测停机后仍滑行，断网还会漏信号，验收应记录实际停稳时刻。 (2026-12-25 · 触发项 @scope · [§3.2, §5](https://arxiv.org/html/2612.02952v2#S3.SS2.SSS6.p2.1))
- **ANCHOR** · C → B · 保留动作前检查仍难替代穿越后复核，带标注地图限定导航结论。 (2026-12-25 · 触发项 @scope · [§§III-E, IV-A, IV-D–E, Table V](https://arxiv.org/html/2612.02981v1#S4.SS1.p1.1))
- **EmbodiEvo** · C → B · 分别留出场景与模板验证状态图更新，双重变化仍需单独测试。 (2026-12-25 · 触发项 @scope · [§§3.2, 8.4, Table 7, §9](https://arxiv.org/html/2612.03276v1#S7.T7.5.5))
- **Apple Picking · Sys-ID DR** · A → B · 仿枝辨识节省训练步数并缩短脱离时间，选随机化范围仍缺果园对照。 (2026-12-25 · 触发项 @scope · [§§V-B, VI-A, VII, VIII-A/B/D, IX, Tables I–III, Fig. 6](https://arxiv.org/html/2612.03552v1#S6.SS1.p2.1))
- **PAT** · A → B · 固定编排器能评估按真实子目标微调的系统收益，底层独立能力尚未隔离。 PAT 维持 B。固定的编排器在评测时仍可调用工具，Agentic-Teacher 直接测试微调后的策略，并比较不同示范如何替换失败轨迹。 (2026-12-25 · 触发项 2611.17394 @scope · [§§3.2, 4.3, Fig. 3](https://arxiv.org/html/2612.04896v1#S4.SS3.SSS0.Px1.p1.1))
- **ManipISA** · B → C · 轴向指令与回执补充接口设计，跨论文成绩未配对重测。 (2026-12-25 · 触发项 @scope · [§3, Table 1, §6](https://arxiv.org/html/2612.05002v1#S4.SS2.SSS0.Px2.p1.1))
- **RoboIntervene** · A → B · 带交还条件的纠错分支可跨策略复用，跨平台挽救率差异限制直接迁移。 XR-1 的少量失败交还试验未配平剩余步数。RoboIntervene 的分叉条件对照仍有独立价值。 RoboIntervene 保存带交还条件的纠偏分支。AirDive 追踪未干预时本可完成的案例，未检验学回这些纠正的效果。 VersalScope 直接提供失败后的状态和纠正目标。RoboIntervene 另有何时归还控制的轨迹证据。 (2026-12-25 · 触发项 @scope repo-airdive versalscope xr1-recovery-study · [§§3–5, Figs. 4–5](https://arxiv.org/html/2612.05133v1#S5.p8.1))
- **CARE-VLA** · C → B · 只读经验库中纯文本已保留多数增益，为存储动作前后图像提供成本对照。 (2026-12-25 · 触发项 @scope · [§§3.4, 4.1–4.3, Table 1](https://arxiv.org/html/2612.05148v1#S4.SS2.SSS0.Px1.p1.1))
- **Hill climbing** · B → A · 短接管可低成本救回任务，另测等量替换示范却未提高学生表现。 (2026-12-25 · 触发项 @scope · [§§3–4, 5.2, Fig. 2, Tables 2–3](https://arxiv.org/html/2612.05579v1#S4.T3.6.4))
- **LoEI** · C → B · 同起点分叉与交错复测给出持续改进验收方案，审计只覆盖公开证据。 (2026-12-25 · 触发项 @scope · [§3.2, Fig. 2, Table 15](https://arxiv.org/html/2612.05701v2#S12.T15))
- **ADLIB** · C → B · 移除手部路径微调使成功率减半，值得区分快速修正与语言重规划。 (2026-12-25 · 触发项 @scope · [§§III–VI, Fig. 8c](https://arxiv.org/html/2612.05833v1#S5.SS5.p3.1))
- **Fast-RUA** · A → B · 共用工具方便比较真机执行，额外见过同构型轨迹限制了跨本体迁移结论。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **Agentic Policies** · C → B · 旋转中途越界逃过决策帧检查，安全验收需要覆盖动作全过程。 (2026-12-25 · 触发项 @scope · [§§5.1–5.2, Fig. 4, pp. 30–33](https://arxiv.org/pdf/2612.06301v1#page=30))
- **RSI survey** · B → C · 综述有助辨认自改进指标，学习程序的等预算比较仍是设想。 (2026-12-25 · 触发项 @scope · [§§II-A, VII-A–B, Table II](https://arxiv.org/html/2612.06775v1#S7.T2.2.2))
- **SpecMotion** · C → B · 同一求解器上的专家规格揭示生成瓶颈，有助拆开规划和执行误差。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.1–4.2, Table 1](https://arxiv.org/html/2612.06860v1#S4.SS2.p4.1))
- **Genie** · C → B · 检测时刻全对仍可能延迟数十秒，阶段切换须量动作生效时间。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.5, 5, Appendix F, Table F1](https://arxiv.org/html/2612.06958v1#A6.p3.1))
- **LiveWorldBench** · A → B · 变速阶梯可测试响应余量，汇总三类任务使机器人失败原因难以定位。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 5–6, Figs. 7–8 and public chart arrays rows and tempo.pooled](https://arxiv.org/html/2612.08593v1#S6.F8))
- **SteeringRSI** · C → B · 固定策略后仿真技能库仍改善真机叠杯，跨本体样本较小。 (2026-12-25 · 触发项 @scope · [§§III-A–D, IV-B, Table II](https://arxiv.org/html/2612.08756v1#S4.SS2.p4.1))
- **RoboEden** · C → B · 先在重建场景合练共享技能优于临场开发，成本比较须补场景重建。 (2026-12-25 · 触发项 @scope · [§§III-A–C, IV-C, IV-E, Table I, Fig. 5](https://arxiv.org/html/2612.08837v2#S4.SS3.p2.1))
- **LoopVLN** · C → B · 长路线显著受益于高层调度，调用开销随路程上升，需按长度核算。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4, Fig. 3](https://arxiv.org/html/2612.08956v1#S4.SS3.p3.1))
- **SEER** · C → B · 事件触发节省调用，多种子增益收缩且长链仍弱，需按链长复测。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.1–4.2, Tables 2, 4](https://arxiv.org/html/2612.09158v1#S4.SS2.p1.1))
- **SparseToBody** · C → B · 同一规格在四种人形本体编译运行，值得参考其接口，重载跟踪仍有滞后。 (2026-12-25 · 触发项 @scope · [§§3–4, Table III, §6](https://arxiv.org/html/2612.09664v1#S4.p3.1))
- **RoboShadow** · A → B · 大力按压后较少到达下一检查点，可用于筛查故障，配对观察尚难确定因果。 (2026-12-25 · 触发项 @scope · [§§3.4, 5.4, Fig. 10b](https://arxiv.org/html/2612.09980v1#S5.SS4.SSS0.Px2.p1.1))
- **DexRUA-Zero** · C → B · 配对仿真支持按物体坐标重建接触，真机验证换了本体。 (2026-12-25 · 触发项 @scope · [§§IV-A–C, VI-D–E, Tables I–II](https://arxiv.org/html/2612.10606v2#S6.SS4.p2.1))
- **Kinex** · C → A · 把同一份程序和说明冻结后交给四种新模型，各自均有收益，能独立验收经验库。 (2026-12-25 · 触发项 @scope · [§§3.3, 5.2–5.4, Figs. 8, 11, 14, Table 2, App. E.1](https://arxiv.org/html/2612.12448v1#S5.SS3.SSS0.Px3.p1.1))
- **Asynchronous execution energy** · B → A · 预注册真机配对显示异步与阻塞完成数相同，超时能耗改变节能判断。 (2026-12-25 · 触发项 @scope · [§§II–V, Study 3, Tables I–II, Fig. 3](https://arxiv.org/html/2612.12567v1#S4.T1))
- **Robota-RSI** · S → A · 技能库合并同时修好和破坏旧例，开发集回归有价值，留出收益由其他工作检验得更直接。 Robota-RSI 已展示技能修改后的配对退化。安全实验在不同程序和评分下补充独立接触违规记录。 Robota-RSI 改的是整套执行框架，在 340 个开发回合上对照。RoboRSI 在 600 对测试里开关组合技能。两者都能看到损失，改动对象和测试集不同。 (2026-12-25 · 触发项 2610.12424 @scope libero-safety-rsi-regression · [§§2, 4.2, Table 2](https://arxiv.org/html/2612.13193v1#S4.SS1.p1.1))
- **PRUDENT-Nav** · C → B · 单加验证提高导航成功却降低路径效率，组合收益应拆开核算。 (2026-12-25 · 触发项 @scope · [§§3.1–3.5, 4.1, 4.3, Table 3](https://arxiv.org/html/2612.14496v1#S4.T3.2.2))
- **RobotArena∞ 360** · A → B · 自动检查与人类偏好较一致，剔除无差别样本使平局场景仍需另测。 (2026-12-25 · 触发项 @scope · [§§3–4, Tables 6, 9–10, App. D, scoring/spec.py 227–295](https://arxiv.org/html/2612.15479v1#A4.T10))
- **Safety memory** · C → B · 少完成也能少违规，真机连续任务提示应同时核算安全完成。 (2026-12-25 · 触发项 @scope · [§§IV-B, V-A, V-C, Fig. 5](https://arxiv.org/html/2612.16165v1#S5.SS3.p2.1))
- **Emelia** · A → S · 训练引擎分数近似却跨引擎表现悬殊，过程筛查应进入自主扩充技能库的主循环。 生成轨迹的状态一致性仍需独立检验。训练引擎和另一个引擎的差距不能由像素或回放筛查代替。 (2026-12-25 · 触发项 2609.19600 2611.12251 2612.08489 2612.38769 @scope · [§§III-A, IV-A–D, Tables I–II, Fig. 5](https://arxiv.org/html/2612.16207v1#S4.SS2.p1.1))
- **LabFixer** · C → B · 只监控没有增益，加入定位纠偏才改善，检测有效性须另查几何误差。 (2026-12-25 · 触发项 @scope · [§§3.4, 4.3–4.5, Tables 4–5](https://arxiv.org/pdf/2612.16223v1#page=8))
- **PhAIL** · A → B · 按单位时间估计误差降幅排程可节省评测预算，跨站点需重估布场成本。 (2026-12-25 · 触发项 @scope · [§§2.2–2.3, 3.1, 3.4, Fig. 3a](https://arxiv.org/html/2612.16633v1#S3.F3))
- **LoopROS** · C → B · 四组消融分清逻辑与轨迹修正的互补性，仍须计入示范来源。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.2–4.3, Table 2](https://arxiv.org/html/2612.16642v1#S4.T2.5.15))
- **ALTER** · B → A · 四次编辑揭示保旧与学新的代价，最佳一次会掩盖新任务损失。 (2026-12-25 · 触发项 @scope · [§§III-B–C, IV-A–C, Table II](https://arxiv.org/html/2612.16706v1#S4.T2.2.4))
- **REVEAL** · C → B · 等待推理时固定减速胜过学习减速，加入关节修正后才领先。 (2026-12-25 · 触发项 @scope · [§§3.5, 4.1, 4.3, Table 2](https://arxiv.org/html/2612.16866v1#S4.T2.3.2))
- **OpenSauce** · B → A · 九对迁移和单一技能跨题复用得出不同结论。八套适配器已核查，仍缺独立的技能选择验证。 OpenSauce 检验跨任务提供参考技能是否会帮倒忙。OCE 测的是需求改变后沿用程序能省多少开发成本，负迁移证据仍有独立价值。 (2026-12-25 · 触发项 2612.40243 @scope · [§§3.2–3.5, 4.1–4.2, 4.5.3, Tables 2, 7, 15, App. F.2 · Environment MCP V1.0, VALIDATION.json](https://arxiv.org/html/2612.17072v2#S4.T7))
- **PyRUA-Coder 1.0** · S → A · 相同轨迹保留推理注释有用，直接支持标注取舍，尚未隔离代码动作接口的作用。 排行榜共享起点能比较错误分布，无法独立测出保留推理标注的训练收益。 原始 2,000 局能区分终止与得分，但未控制训练配方，保留原消融的 A。 (2026-12-25 · 触发项 @scope pyrua-coder-libero-rows rua-leaderboard-libero · [§4.2, Fig. 6, Table 4, §4.3](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1))
- **The Vase Test** · A → B · 刻意奖励捷径可测试禁令效果，损坏减少还伴随更多放弃。 The Vase Test 在无法达标时考察明令禁止捷径的作用。BypassBench 改变动作策略收到的描述，未重测上层智能体面对的激励。 (2026-12-25 · 触发项 2612.01192 @scope · [§§2, 3.1–3.2, Table 2, §7](https://arxiv.org/html/2612.17223v1#S3.T2.4.4))
- **Astra baseline** · B → C · 通用接口补充早期基线，得分与成功率分母有别，难归因系统差异。 (2026-12-25 · 触发项 @scope · [§§3–4, 6](https://arxiv.org/html/2612.17522v1#S4.SS0.SSS0.Px2.p1.1))
- **ReCaP** · B → A · 配对故障注入区分从头重试和中途回交，后者依赖明确阶段接口。 (2026-12-25 · 触发项 @scope · [§III-A, §IV, §V-B, Fig. 4](https://arxiv.org/html/2612.17848v1#S5.SS2.p2.1))
- **SAFARI** · C → B · 三千回合拆出目标复看和前沿掩码的不同影响，停止误判仍需独测。 (2026-12-25 · 触发项 @scope · [§§3.2–3.4, 4.1, 4.3, Table 2](https://arxiv.org/html/2612.18237v2#S3.T3.fig1.1.5))
- **DemoEvo** · B → A · 冻结程序再替换真值位姿暴露视觉损失，针对视觉重写只挽回部分表现。 (2026-12-25 · 触发项 @scope · [§§4.2–4.4, 6.2, 7, Table 1](https://arxiv.org/html/2612.19550v2#S6.SS2.SSS0.Px3.p1.1))
- **POGD** · A → B · 额外视角可教腕部相机策略何时观察，采用前需预算人工标注观察时机。 (2026-12-25 · 触发项 @scope · [§§3–4, Tables 1, 3–4, §7.5](https://arxiv.org/html/2612.19612v1#S4.T3))
- **AGenCode** · C → A · 同观测同训练实例下冻结代码胜过闭环策略，值得并列测试两种技能开发路线。 (2026-12-25 · 触发项 @scope · [§§IV-A–B, V-A, V-E, VI, Table II](https://arxiv.org/html/2612.20951v1#S5.SS1.p2.1))
- **Sustained tasks** · C → B · 保持恢复技能不变，中途观测改善配送，适合设计事件监控实验。 (2026-12-25 · 触发项 @scope · [§§III-D, IV-D, Table IV](https://arxiv.org/html/2612.21816v1#S4.SS4.SSS0.Px2.p4.1))
- **Auto-Insert** · C → B · 堵转与咬合电流相似，试提提供独立验收信号，开发仍需人工复位。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.2, Fig. 6, Table 4](https://arxiv.org/html/2612.22108v1#S4.SS2.SSSx3.p1.1))
- **Planner context** · S → A · 同一示范换成实际规划上下文对部分学生有效，跨套件收益不稳定。 示范错标和上下文缺失能损害动作。真实规划器输出与理想指令的配对训练仍是独立问题。 Planner context 固定动作示范，比较规划器文本和仿真标签。本组实验同时涉及输入表示和示范增广，且没有在线规划器，能补充覆盖差异，无法分离规划反馈的收益。 Planner context 测训练文本和部署指令的匹配。冻结模型重试不能回答用哪种文本训练更好。 (2026-12-25 · 触发项 2608.07895 2610.21251 2612.08887 @scope rua-harness-layouts · [§§4–5, Tables 3, 4a, 36](https://arxiv.org/pdf/2612.23105v1#page=12))
- **ARISE** · C → B · 去掉轨迹预演降低仿真成功率，动态任务还需把观测过期计入代价。 (2026-12-25 · 触发项 @scope · [§III-B, §V-D, Table II, §§V-E, VI](https://arxiv.org/html/2612.24235v1#S5.SS4.p1.1))
- **Mind the Cache** · C → B · 匹配真机示范后比较缓存引导，两个双臂任务均需专门微调。 (2026-12-25 · 触发项 @scope · [§§4.3–4.4, Figs. 3–4](https://arxiv.org/pdf/2612.24836v1#page=10))
- **RehearseBot** · A → B · 静态场景排练减少违规但堆叠退步，部署到动态环境仍需计入等待。 (2026-12-25 · 触发项 @scope · [§§3.3–3.4, 4.1, 4.5, Tables 2–3](https://arxiv.org/html/2612.24939v1#S4.SS5.p2.1))
- **NavMoments** · C → B · 离线仿真与实录排名大致一致，边界识别例外，闭环仍需另测。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.5, 5, App. S7.4](https://arxiv.org/html/2612.25045v2#S4.SS5.p1.1))
- **RoboRSIBench** · A → B · 前置练习提高进度却未带来整单成功，比较迁移还要计入累计练习预算。 (2026-12-25 · 触发项 @scope · [§4.2, §§5.2, 5.5, Table 10](https://arxiv.org/html/2612.25122v1#S5.SS5.p3.1))
- **SkillGEM** · C → A · 单件衣物练习后冻结技能库，再测七件新衣，验证经验跨物体复用。 (2026-12-25 · 触发项 @scope · [§§3.3–3.4, 4.2, 4.4, Fig. 8, Table 1](https://arxiv.org/html/2612.25417v1#S4.SS2.SSS0.Px2.p1.1))
- **RoboQuiz 1.0** · B → A · 三款执行模型共同参与接口开发，冻结后在新任务上都有收益，接口可独立验收。 (2026-12-25 · 触发项 @scope · [§§5.1–5.3, Table 12](https://arxiv.org/html/2612.25717v1#S5.T12.9.12))
- **3DSceneBench** · A → B · 生成场景先核对测试物体是否齐全，才能把失分归因于接触物理。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.3, 5.2, Fig. 5](https://arxiv.org/html/2612.25847v1#S5.SS2.p1.1))
- **LIBERO-Belt** · B → A · 固定延迟下动作块长度决定是否反复保持末动作，比较策略须记录队列耗尽。 (2026-12-25 · 触发项 @scope · [§§3.2–3.4, 5.2, 5.5, 5.7, Tables C1, G1, Fig. 4](https://arxiv.org/html/2612.25945v1#A7.T1))
- **FourSight** · A → B · 侧向插销可优先标注共同失败状态，跨任务分配专家调用的收益尚不确定。 (2026-12-25 · 触发项 @scope · [§§2–4.4, Tables 1–3, App. D Table 5](https://arxiv.org/html/2612.25992v1#S4.T3))
- **LLM²RBTP** · C → B · 故意制造状态竞态验证原子替换，硬件仍须分报验收、提交和完成。 (2026-12-25 · 触发项 @scope · [§IV-C–D, §§VI-D–E, Tables VII–VIII](https://arxiv.org/html/2612.26157v1#S6.T8.2))
- **RoboRookie** · C → B · 提供目标数与位姿消除误报，搜索验收应分别控制数量和定位信息。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.2–4.4, 5.3, Table 4](https://arxiv.org/html/2612.26252v2#S5.SS3.SSS0.Px2.p1.1))
- **TwinTrial** · A → S · 五种世界模型的逐例一致率均低于真机复测，诊断单次失败前要先测两者。 同一策略包在两个仿真器得分不同，未配对单次初态，无法取代 TwinTrial 的逐例真机复测。 TwinTrial 用 419 次真机试验校验学习型评估器。Everett 检查回放能否保留模型自身的预测。分支完全可重复时，物理判定仍可能出错。 TwinTrial 保持 S。它比较真机重复执行和策略闭环控制，检验的分歧来源与固定动作后只变视频生成种子不同。 (2026-12-25 · 触发项 2612.39173 2612.40198 @scope demo2sim2target-plug · [§§3.3, 4.1–4.4, Table 3, Apps S4–S6](https://arxiv.org/html/2612.26425v1#S4.T3))
- **GigaBrain-R0** · C → B · 真机复位耗时计入失败尝试，判奖误报需另算，便于估计无人采集成本。 (2026-12-25 · 触发项 @scope · [§3.2, §§4.2–4.3, Table 2](https://arxiv.org/html/2612.26856v1#S4.T2.5.5))
- **ToyBlocks** · S → A · 固定预算下显式假设有助技能说明迁移，缺示例时优势消失，结论取决于试验起点。 (2026-12-25 · 触发项 @scope · [§9.3, Fig. 15, App. I.4, Table 17](https://arxiv.org/html/2612.27334v1#A9.T17.3.3))
- **COOK-E** · C → B · 推理变慢可能减少对人的阻挡，协作评测须拆开团队效率与机器人贡献。 (2026-12-25 · 触发项 @scope · [§§3.2–3.4, 4.2, 4.4, Table 3](https://arxiv.org/html/2612.27404v1#S4.SS4.p1.1))
- **ATHENA** · C → B · 固定工具逐项替换真值，识别导航瓶颈在感知，最短路径未带来收益。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.1, 4.3, Table 5](https://arxiv.org/html/2612.27944v2#S4.T5.8.3))
- **Ego2Robot** · B → A · 示范修正改善有效完成，继续扩量时末端误差下降却未带动通过数。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.6–4.7, Table 3](https://arxiv.org/html/2612.28251v1#S4.SS6.p3.1))
- **Act, Observe, Evolve** · A → B · 变形物建模可复用真机动作回放，一轮反馈尚难判断反复修订的收益。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.2–4.3, Fig. 5, Table 5](https://arxiv.org/html/2612.28265v1#S4.SS3.p1.1))
- **ReSoccer** · A → B · 带球任务继承轨迹优于继承权重，旧环境数据也有效，可减少重采。 (2026-12-25 · 触发项 @scope · [§§IV-A–B, V-E, VI, Table II](https://arxiv.org/html/2612.28589v1#S5.T2.5.1.4))
- **Metamorphysics** · A → B · 主动展示姿态改善零件配准，搜索耗时限制了闭环插入中的使用。 (2026-12-25 · 触发项 @scope · [§§VII-A, VIII, hypotheses H1–H2](https://arxiv.org/html/2612.29337v1#S7.SS1.p6.1))
- **Phase-Frame-Object** · B → A · 真机记录可核查被拒案例并重绑复测，筛查应同时报告覆盖率与条件风险。 (2026-12-25 · 触发项 @scope · [§§VI-B, VII-A, VII-E–F, VIII-A, Table VIII](https://arxiv.org/html/2612.29549v1#S7.T8))
- **InterHarness** · A → B · 手部穿透率可筛查合成动作，外力辅助和刚性随手限制了学习价值判断。 (2026-12-25 · 触发项 @scope · [§§3.1–3.4, 4.1–4.5, 5, Tables 2, 4, Fig. 6](https://arxiv.org/html/2612.29980v1#S4.T4))
- **DexSkydive** · A → B · 转笔实验支持委托快速曲线控制，结果依赖冻结残差策略和单一手笔组合。 DexSkydive 研究连续转笔控制和监视器。AgentDexter 在另一组物体上比较离散姿态选择和规划。 (2026-12-25 · 触发项 @scope agentdexter agentdexter-report · [§§3.3–3.4, 4.1–4.3, Tables 1, 2, 6](https://arxiv.org/html/2612.30130v1#S4.T1))
- **CyberStudio** · B → C · 按证据缺口调度的方案列明排队复位成本，尚无集群对照结果。 (2026-12-25 · 触发项 @scope · [Table 5, §§8.1–8.2, 9.2, 9.5, App. G.3](https://arxiv.org/html/2612.30179v1#S5.T5))
- **RDUA** · A → S · 让智能体联合搜索机械臂构型和控制程序可扩大可达范围，需同时检验运动规划。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.1–4.3, 5, Tables 2–5](https://arxiv.org/html/2612.30328v1#S4.T2))
- **AeroDive** · B → C · 单地图空中导航补充多视角案例，航线引导差异妨碍横比。 (2026-12-25 · 触发项 @scope · [§§3–4, Table 1, Apps. A, D](https://arxiv.org/html/2612.30655v1#S3.T1))
- **AuroRUA** · A → B · 快照回放和反思各有增益，决定是否加第二轮仍缺等算力对照。 (2026-12-25 · 触发项 @scope · [§§III-C, IV-A, IV-D–E, Tables III–IV, VII–VIII, Fig. 3](https://arxiv.org/html/2612.31345v1#S3.T3))
- **MXI-RoboICL** · B → C · 少量布局的示范帧收益集中于一例，投影工具贡献尚难分离。 (2026-12-25 · 触发项 @scope · [§§3–6, Tables 1–3, App. B Table 4](https://arxiv.org/html/2612.31854v1#S5.T1))
- **CodeMotion** · A → B · 学生频繁停到超时提示应检查静止帧，接触处理也改变使切换规则难以单独评估。 CodeMotion 在生成时就把动作切换绑定到学生可见的事件。FOCUS 能筛出线索不足的示范，无法单独解释 CodeMotion 同时修改接触处理带来的收益。停顿裁剪和双臂重排都支持检查阶段切换，但没有拆开原研究同时修改的接触逻辑。 (2026-12-25 · 触发项 2502.08623 2503.03707 2604.23000 2606.15587 2610.26507 2611.22388 2612.10781 2612.19612 2612.29411 @scope · [§§3.2–3.3, 4–5, Tables 1–2](https://arxiv.org/html/2612.32134v1#S5.SS2.p1.1))
- **Demo2Eval** · S → A · 异步仿真只纠正一项任务的两策略排序，值得校准时钟，尚难据此选用智能体。 示范中的停顿与推理期间物理推进会分别改变结果。仿真与真机配对计时仍有独立价值。 (2026-12-25 · 触发项 2612.01738 2612.10781 @scope · [§§III-C, IV-C–D, Tables III–IV](https://arxiv.org/html/2612.33436v1#S4.T4))
- **Embodied Studio** · A → B · 转速变体可揭示模型弱点，推理期间暂停物理使它难以检验实时追踪。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.1, 4.5, 6.2, 8.1, Table 4](https://arxiv.org/html/2612.33569v1#S4.T4))
- **VLM reward judges** · B → A · 匹配初始错误率的随机评委揭示检出率下降有别的解释，改变奖励投机判据。 (2026-12-25 · 触发项 @scope · [§§3, 5–7, Figs. 4, 24](https://arxiv.org/html/2612.33811v1#S6.SS2.p2.1))
- **Anatomy of Embodied Agent Harnesses** · A → B · 评测矩阵能查出恢复测试缺口，接口分级本身无法替开发者选择控制层次。 (2026-12-25 · 触发项 @scope · [§3, Table 1, §§6.1–6.3, Table 3, §7.2 (pp. 32–39, 42). Companion evaluation.md, lines 78–289](https://arxiv.org/pdf/2612.33998v1#page=42))
- **EmbodiGrade** · B → C · 职业场景题补充仿真难度分层，时钟规则限制真机能力推断。 (2026-12-25 · 触发项 @scope · [§§3.1–3.4, 4.1, Table 2](https://arxiv.org/html/2612.34004v1#S4.T2))
- **CoSiT** · A → B · 真机动作段数能比较预演工具的试验负担，单次开发难估算含复位的总节省。 CoSiT 改变实机动作段数。重复生成四次固定动作视频无法估计节省多少真机试验。 (2026-12-25 · 触发项 2612.39173 @scope · [§§4.3, 5.3, Table 2, Apps A and F. Public real_robot.csv and results README](https://arxiv.org/html/2612.34071v1#S5.T2))
- **LLScenes** · B → C · 人工审核的场景可供几何重建参考，动力学和关节标注仍不足。 (2026-12-25 · 触发项 @scope · [§§3.1–4.4, Fig. 5 and §5](https://arxiv.org/html/2612.34577v1#S4.SS3))
- **RF-DROPO** · A → B · 软臂辨识的优势受初态和容差影响，采用前要检查重复定位条件。 (2026-12-25 · 触发项 @scope · [§§4.2–4.3, 5.4, 6.2, Figs. 16–18, Appendix H Table 7](https://arxiv.org/html/2612.34831v1#A8.T7))
- **AALS-1T** · B → C · 转桌案例同时更换示范和课程，无法判断哪项减少调用。 (2026-12-25 · 触发项 @scope · [§§II, III-A–F, IV-A–C, V, Tables I–IV](https://arxiv.org/html/2612.35284v1#S4.T3))
- **Project MoMaInf** · A → B · 并发提高总吞吐却可能延长回合，规划容量还需接入真实模型负载。 Project MoMaInf 改变世界数量并报告峰值显存。SkyGen 同时改变延迟和队列容量，不能改写前者的规模测试。 (2026-12-25 · 触发项 @scope skygen-latency-sweep · [§§1–4, §5.1, Figs. 11–16, App. D](https://arxiv.org/html/2612.35350v1#S3.F12))
- **SIMON** · A → B · 茶罐任务提示仿真经验可供真机调用，持续学习和起点差异限制归因。 (2026-12-25 · 触发项 @scope · [§§III–VI, Fig. 7, Table IV, Apps. F–H, pp. 33–34](https://arxiv.org/pdf/2612.35514v1#page=8))
- **World-model RL** · A → S · 智能体从视频构造练习任务，世界模型内训练改善真机表现，扩量时需逐项查回退。 (2026-12-25 · 触发项 @scope · [§§6–7, Fig. 10, Table 5, Appendix C.2–3, Table 6 pp. 30–36 and Fig. 6b](https://arxiv.org/pdf/2612.35592v2#page=30))
- **HiPhys-RSI** · A → B · 隐藏测试揭示目标搜索退步，工具和调度同时修改难以定位应保留的版本。 (2026-12-25 · 触发项 @scope · [§§4.1–4.6, 6.1–6.6, Figs. 2–6](https://arxiv.org/html/2612.35965v1#S6.SS3.p1.1))
- **LongRua-Mech** · A → B · 评测器提前关闭端口造成自判样本偏差，估算准确率需让成功回合继续运行。 LongRua-Mech 研究评测器何时关闭动作端口。SE3 只给真机结束代码，缺少对应原话，仍需检验评测器提前终止造成的观测偏差。 (2026-12-25 · 触发项 @scope se3-robodojo-real-astra · [§§2–4, Table 2, §4.6, Appendix A, evidence/verify.py](https://arxiv.org/html/2612.36158v1#S4.SS6.p1.1))
- **Raiden** · S → A · 真机配对和学生训练都有实证，只有一种智能体和一项学生任务，暂限于验证路径。 (2026-12-25 · 触发项 @scope · [§§4–8, Figs. 3–4, raiden_sim/policy/episode.py](https://arxiv.org/html/2612.36361v1#S7.SS2.p3.1))
- **VSAP** · A → B · 扰动观测器改善动态跟踪，真值关键点和零延迟限制与学习策略的对照。 (2026-12-25 · 触发项 @scope · [§§3.2–3.5, 4.1–4.3, Table 1b, §5](https://arxiv.org/html/2612.36946v1#S4.SS2.p1.1))
- **Ultrasound phantom** · B → C · 单个静态体模只支持流程可行性，重复试验仍受同一几何限制。 (2026-12-25 · 触发项 @scope · [§§II–IV, Tables IV and XI](https://arxiv.org/html/2612.37225v1#S3.SS6.SSS1.p1.1))
- **AgenDexGrasp** · A → B · 抓取程序跨手臂迁移要单列额外适配试验，其他操作仍依赖各自程序。 (2026-12-25 · 触发项 @scope · [§§III-B, IV-C–E, Tables III–IV](https://arxiv.org/html/2612.37328v2#S4.SS3.SSS0.Px1.p2.1))
- **BoTBench** · A → B · 障碍任务逐轮波动可用于设计复测，选出的版本还缺独立检验。 BoTBench 逐轮调整障碍任务。BiGym 独立开发三次，测到的波动与沿用旧程序的变化不同。 (2026-12-25 · 触发项 2610.07594 @scope · [§§III–VI and Figs. 4 and 7, paper p. 5](https://arxiv.org/html/2612.37604v1#S5.F7))
- **DexGauge** · A → B · 重罐任务走完阶段仍可能用力过大，触觉验收阈值尚需实机校准。 (2026-12-25 · 触发项 @scope · [§§5–6.1.3, Table 6, pp. 7–10, 14–15, 20](https://arxiv.org/pdf/2612.38303v1#page=15))
- **WorldRUA** · S → A · 局部预演缩短仿真耗时并改善表现，真机样本和简化接触仍限制替代完整仿真的判断。 PFO 给出了被拒轨迹的实测结果，WorldRUA 则研究执行中何时停下补看，两个判断的时机不同。 WorldRUA 在执行前显式预演并恢复局部场景。Cardea 在训练时用物理仿真，部署时只调模型内部的权重，不能替代动作预演的对照。 (2026-12-25 · 触发项 2612.27229 2612.29549 @scope · [§§3.2–3.5, 4.2–4.3, Tables 2–3, Apps C, E–F. Runtime program.py 27–83](https://arxiv.org/html/2612.38306v1#S4.T2))
- **JevBot** · A → B · 四种物体抓取提供适配基线，单次请求时延难代表整套操作时间。 (2026-12-25 · 触发项 @scope · [§§4.1–4.2, 4.5–4.6, Tables 1, 6–7, Fig. 5](https://arxiv.org/html/2612.38446v1#S4.F5))
- **Robo-Pi** · A → B · 减少输入词元却延长请求等待，选机器人编码框架时应分别测量两项成本。 Robo-Pi 的 180 题对照包含 BiGym 任务，仍须单独检验其框架改变对总开销的影响。 (2026-12-25 · 触发项 2610.07594 @scope · [§§3–4, Tables 4–5, Fig. 8. replay.py 37–102](https://arxiv.org/html/2612.38661v1#S4.T5))
- **Agent-guided RL** · A → B · 动作建议能提高困难任务的每步成功产出，核算训练速度还缺诊断开销。 (2026-12-25 · 触发项 @scope · [§§3.1–4.2, Fig. 2, Tables 2, 7–8](https://arxiv.org/html/2612.38679v1#S4.T2))
- **Fast-CogNav** · B → C · 导航计算提速补充边缘部署案例，预知路线的真机组难作对照。 (2026-12-25 · 触发项 @scope · [§IV-E, Tables V–VII, §V](https://arxiv.org/html/2612.38771v1#S4.T6))
- **LATCH** · A → B · 连接器预设故障可用于扩充恢复数据，尚难判断屏蔽规则的独立作用。 负载覆盖和慢速示范能改善恢复，未独立测试保留失败观测但屏蔽错误动作标签的作用。 (2026-12-25 · 触发项 2606.15587 2612.32913 @scope · [§§III-C3, IV-B2, IV-C2, V, Fig. 7, Table III](https://arxiv.org/html/2612.38887v1#S4.F7))
- **RoboWeave** · A → B · 实际切换技能的得失相抵，验收新规则时要记录是否触发并逐例比较。 (2026-12-25 · 触发项 @scope · [§§IV-C–D, V Q2–5, Tables I–III](https://arxiv.org/html/2612.38929v1#S5.T1))
- **SKIM** · A → B · 跨套件成功数变化相反，只统计共同成功回合会漏掉高成本失败。 (2026-12-25 · 触发项 @scope · [§§III–IV, Tables I, IV, VI–VII](https://arxiv.org/html/2612.39037v1#S2.T1))
- **Multivac-RSI** · A → B · 固定执行框架便于跟踪权重迭代，缺少等预算基线限制了选版判断。 (2026-12-25 · 触发项 @scope · [§§2.1–2.3, 3.4, Tables 7–8. RoboCasa VLA configuration 210–231](https://arxiv.org/html/2612.39353v1#S3.SS4.p1.fig1))
- **The Harness** · A → B · 完整版复用经验后得失近乎相抵，评估记忆复用需匹配起始能力和布局。 (2026-12-25 · 触发项 @scope · [§4.6, Table 10, App. O. self_improve.py 95–149, 228–249](https://arxiv.org/html/2612.39739v1#S4.T10))
- **FlashCUA** · B → C · 短回合点击展示快速交互，硬件差异和物理执行缺口限制机器人推论。 (2026-12-25 · 触发项 @scope · [Results, Fig. 9, Behavior Prompting, Live session lines 521–554 and design notes 149–167](https://cmu-l3.github.io/blog/2026/flashcua/#results-cuaspeedrun))
- **Human2Sim · Persim Labs** · B → C · 各阶段单次实演且同步改轨迹，末轮零错只适合说明开发流程。 (2026-12-25 · 触发项 @scope · [Human2Sim, Closing the loop, Figs. 1–2](https://persimlabs.ai/blog/announcement/#human2sim-env))
- **Leap OS Preview** · A → B · 已持杯状态适合调绕行阈值，部署判断仍取决于随机布局的全程表现。 (2026-12-25 · 触发项 @scope · [Report §§2–5, limits. Hang Mugs route lines 12–31, 103–143. RoboDojo summary rows 35–36](https://worldleap-ai.github.io/Leap-OS-Preview/#workflow))
- **RUA-Arena** · S → A · 练习预算在单双臂上效果分化，消融只覆盖单个模型和六类任务。 (2026-12-25 · 触发项 @scope · [§§3–5, Table D.1 and paired practice exports](https://arxiv.org/html/2612.37516v2#A4.T1))
- **SuperSONIC** · B → C · 接口演示展示全身技能如何接入，任务不同，无法比较两种接口。 SuperSONIC 展示真机全身控制，RoboDojo 缺失的仿真记录不能用来比较其接口。 (2026-12-25 · 触发项 @scope robodojo-22x50 · [§§6, 7.3.1, 7.4, Table 7, Fig. 39](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=44))
- **TensorAxiom** · A → B · 分项误差支持物理预测选型，接入控制后是否改善操作仍缺单独验证。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.2–4.3, 5.2–5.3, 6.2 · benchmarks JSON](https://research.tensorworld.com/blog/tensoraxiom?lang=en#applications-industry-level-precision))
- **TensorOrbit** · S → A · 学习式仿真支持程序开发，实机结果值得跟进，预算和完整修改历史尚未公开。 (2026-12-25 · 触发项 @scope · [§§2.1–3.4, 4.2, 5.1 · zipper and tissue replay records · four learning conditions](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-follow-the-learning-process))
- **DemInf** · B → B · 刻意掺入低质示范可测筛选收益，可预测停顿仍会误导排序。 (2026-12-25 · 触发项 @scope · [§§V–VI-D, Fig. 9, §VII-A and App. F](https://arxiv.org/html/2502.08623v3#S6.F9))
- **EmbodiedBench** · C → C · 去除检测框令两模型退步，基础子集可提示视觉输入对齐要求。 (2026-12-25 · 触发项 @scope · [§§4.3, 5.4, Fig. 5(b)](https://arxiv.org/html/2502.09560v3#S5.SS4.p3.1))
- **Demo-SCORE** · A → A · 成功抓姿也会遮挡学生视野，筛选示范时可用学生回合识别难学的动作。 (2026-12-25 · 触发项 @scope · [§§IV, V-A–D, Tables I and III, Apps. A-A, A-F](https://arxiv.org/html/2503.03707v2#S5.T3))
- **DataMIL** · B → B · 目标示范引导切片筛选略胜行为检索，单项退化和筛选开销影响取舍。 (2026-12-25 · 触发项 @scope · [§§4.2–5.1, App. C.7 Table 1, Apps. F.2 and G](https://arxiv.org/html/2505.09603v2#A3.T1))
- **RoboCerebra** · C → C · 定期复核在混合条件小幅获益，完整可见时没有稳定优势。 (2026-12-25 · 触发项 @scope · [§§4.2, 5.2, Table 3](https://arxiv.org/html/2506.06677v2#S5.T3.p1.1.1))
- **Robot autonomy review** · C → C · 按模型职责区分四种集成方式，缺相同任务的架构对照。 (2026-12-25 · 触发项 @scope · [§III, Table I, §VI](https://arxiv.org/html/2508.05294v4#S3.p2.1))
- **ASBI** · B → B · 颗粒倾倒可用后验采样校准深度图，操作策略收益仍待验证。 (2026-12-25 · 触发项 @scope · [§§4.1–4.3, 6–7, Figs. 15–16](https://arxiv.org/html/2510.15331v1#S6.F16))
- **ALRM** · C → C · 占位姿态下只验参数格式，耗时差异可参考，抓取质量无从判断。 (2026-12-25 · 触发项 @scope · [§§III-B, V-C, VI-A, Table III](https://arxiv.org/html/2601.19510v2#S6.SS1.p2.1))
- **PLanAR** · C → C · 人工移走水果揭示过时抓取状态，单一扰动难估普遍恢复能力。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.3, Fig. 6a](https://arxiv.org/html/2602.01662v4#S3.SS1.p1.1))
- **Agentic robot control** · C → C · 充电目标随运行变化暴露终止条件歧义，未比较各目标代价。 (2026-12-25 · 触发项 @scope · [§§3, 6–7](https://arxiv.org/html/2602.13081v1#S6.SSx2.SSSx6.p2.1))
- **CLASH** · B → B · 短时撞击可单独校准响应，实物路线结果支持按事件修正物理。 (2026-12-25 · 触发项 @scope · [§§III–IV, Fig. 3, Table VII](https://arxiv.org/html/2602.18707v2#S4.T7))
- **Trial-and-error planning** · C → C · 放进任意格和放对指定格差距明显，适合作意图判定的例证。 (2026-12-25 · 触发项 @scope · [§§3.1–3.2, 5, Table 4, Appendix Q](https://arxiv.org/html/2602.21198v3#S5.T5.fig1.1.2))
- **Embodied robot cognition** · C → C · 入柜成功才测换物，调用减少仍难说明记忆改善连续任务。 (2026-12-25 · 触发项 @scope · [§III-C, §§IV-A, IV-D, Figs. 4–5](https://arxiv.org/html/2603.03148v1#S4.F4.sf3))
- **Act-Observe-Rewrite** · C → C · 修好投影约定仍留下碰撞，单场景调试尚难指导通用修复流程。 (2026-12-25 · 触发项 @scope · [§§4–5, 6.2–6.3, 8, Tables 2–3](https://arxiv.org/html/2603.04466v1#S6.SS2.SSS0.Px1.p6.1))
- **Quality over Quantity** · B → B · 混合成败数据时筛选预算过小会丢失收益，已知成功数限制外推。 (2026-12-25 · 触发项 @scope · [§§IV-B, V-A–B, V-D–E, Fig. 2 and Table III](https://arxiv.org/html/2603.09056v1#S5.T3))
- **RoboClaw** · B → B · 逆向复位减少采集人力，物体倒下仍要另备恢复技能。 自动复位能扩展采集次数，但相机能否看到操作者线索仍独立于复位成功率。 (2026-12-25 · 触发项 2611.22388 @scope · [§§3.2, 4.2, 4.4, Tables 2–3](https://arxiv.org/html/2603.11558v3#S3.T3.2.2))
- **FAKTUAL** · B → B · 筛选放笔数据有益，开门却略逊随机，图文分歧要求逐项核算。 (2026-12-25 · 触发项 @scope · [Fig. 6, §8, Apps. G.3 and H.2, Table 5, pp. 7, 9, 34–35](https://arxiv.org/pdf/2603.11634v2#page=7))
- **MolmoB0T** · B → B · 固定轨迹量后物体扩类的真机收益早饱和，场景数需独立扫参。 (2026-12-25 · 触发项 @scope · [§5.3, Fig. 5 and Appendix C.6](https://arxiv.org/html/2603.16861v3#S5.SS3.p5.1))
- **Swim2Real** · B → B · 标定调用次数和轨迹误差存在取舍，只估单组参数，不能据此设计随机分布。 (2026-12-25 · 触发项 @scope · [v2 §§III-B–D, IV, V-A–E, VI-A, Tables II–III and V, Fig. 8](https://arxiv.org/html/2603.20827v2#S5.T2))
- **CaP-X** · B → B · 代码策略可从真值训练转到真机叠块，迁移依赖共用工具接口。 代码接口提供可验证奖励，DiscoDemo 比较成功数据多样性，未复测同一组代码策略。 BiGym 的工具比较还改变图像和状态权限，CaP-X 的代码训练对照仍需独立解读。 (2026-12-25 · 触发项 2610.07594 2610.32093 @scope · [§§2.1, 5, Table 4](https://arxiv.org/html/2603.22435v2#S5.T4.6.1.4))
- **RoboHarness · frozen VLA** · C → C · 视觉干预与成败检索共同改善杂乱场景，记忆独立作用仍难判断。 (2026-12-25 · 触发项 @scope · [§§III-A, III-C–D, IV-A–B](https://arxiv.org/html/2603.24060v3#S4.SS2.SSS1.p1.1))
- **ROSClaw** · C → C · 日志可追踪尝试与执行差异，拦截比例只表明防护触发频次。 (2026-12-25 · 触发项 @scope · [§§3.1, 5.6](https://arxiv.org/html/2603.26997v1#S5.SS6.p1.1))
- **SafeGate** · C → C · 危险模板检验出手前授权，后续执行偏差不在该测试范围。 (2026-12-25 · 触发项 @scope · [§4.2, Table I, §6.1](https://arxiv.org/html/2604.05427v1#S5.T1))
- **ABot-Claw** · C → C · 异构机器人示例展示进度反馈用法，缺少关闭反馈后的恢复对照。 (2026-12-25 · 触发项 @scope · [§§2.4, 4.1–4.4, Fig. 7](https://arxiv.org/html/2604.10096v2#S4.SS1.p1.1))
- **SpaceMind** · C → C · 共享工作区同时出现收益和退步，偏选低分案例且缺少冻结验收。 (2026-12-25 · 触发项 @scope · [§§3.5, 4.4–4.5, Tables 6–7](https://arxiv.org/html/2604.14399v1#S4.T6.2.1.3))
- **DESPITE** · C → C · 冗余动作会扰乱危险判断，符号任务只覆盖规划环节。 (2026-12-25 · 触发项 @scope · [Fig. 4d, §2](https://arxiv.org/html/2604.18463v2#S1.SS3.p6.1))
- **RINSE** · B → B · 成功示范中筛选推块有益，抓放持平，混入失败还需检查漏抓。 (2026-12-25 · 触发项 @scope · [§§III–V, Tables II–IV, Appendix c](https://arxiv.org/html/2604.23000v1#S4.T3))
- **EmbodiSkill** · C → C · 细化技能编辑的增益随编辑模型收缩，文本环境难预测机器人收益。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.3, Table 3](https://arxiv.org/html/2605.10332v2#S4.SS3.SSS0.Px1.p2.1))
- **RoboMemArena** · B → B · 关键帧支持长程记忆，五帧基线与不限长记忆库还需等容量比较。 (2026-12-25 · 触发项 @scope · [§§3.3–3.4, 4, 5.3, Tables 2–3](https://arxiv.org/html/2605.10921v2#S5.T2.6.1.14))
- **Premover** · B → B · 提前移动缩短执行时间，改口场景必须验证新目标仍可达。 (2026-12-25 · 触发项 @scope · [§§3–4, Table 1 and Fig. 4](https://arxiv.org/html/2605.12160v2#S4.T1))
- **RoboAbstention** · C → C · 只测应拒请求难估正常请求被误拒的代价，需保留有效指令对照。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.4, Table 3, §5](https://arxiv.org/html/2605.20544v1#S4.SS4.p1.1))
- **Embodied Tool Protocol** · C → C · 开放工具后操作耗时反增，漏调频繁提示应检查工具选择。 (2026-12-25 · 触发项 @scope · [§3.1, §§4.4–4.5, Table 4, Fig. 5](https://arxiv.org/html/2605.26637v1#S4.T4.5.1.6))
- **PhAIL · Time to success** · B → B · 相对人工吞吐与先完工概率给出不同排名，选指标须明确超时处理。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.1–4.3, 5.1–5.3, 6, Tables 2–4](https://arxiv.org/html/2605.29710v1#S5.SS3))
- **PerceptTwin** · C → C · 重建场景反馈改善模型内计划，独立真机验收仍缺失。 (2026-12-25 · 触发项 @scope · [§§IV-B, V-C, Fig. 8](https://arxiv.org/html/2606.04226v1#S5.SS3.SSS1.p1.1))
- **VASO** · B → B · 形式验证能反馈到技能开发，命题与实际物理状态的映射尚未独立验证。 (2026-12-25 · 触发项 @scope · [§§4–5, Fig. 6, §7](https://arxiv.org/html/2606.05395v1#S5.SS0.SSS0.Px3.p1.1))
- **Structural defect audit** · B → B · 已知污染下平滑筛选会退步，简化动力学和种子波动限制外推。 (2026-12-25 · 触发项 @scope · [§§III–VI, Table IV](https://arxiv.org/html/2606.05588v1#S4.T4))
- **vla.cpp** · B → B · 等待容忍度和重新观测频率给出不同信号，两组模型和任务不能直接合并。 (2026-12-25 · 触发项 @scope · [§§III-E, IV-D, IV-G, V, Fig. 5, Table VIII](https://arxiv.org/html/2606.08094v2#S4.T8))
- **HARBOR** · A → A · 经验移除和可执行验收揭示研发阶段自报通过的风险，整套训练作业仍须复验。 (2026-12-25 · 触发项 @scope · [§§3, 4.3, 5, Table 3](https://arxiv.org/html/2606.08610v1#S4.T3.6.1.8))
- **Robot middleware** · C → C · 中间件准入与撤销可供设计参考，配置样例没有实测保障。 (2026-12-25 · 触发项 @scope · [§§4–5, Listing 1](https://arxiv.org/html/2606.09416v1#S4.p6.1))
- **Curation metric audit** · B → B · 缺陷识别与学习收益排序相悖，样本构成存疑，适合复核筛选指标。 (2026-12-25 · 触发项 @scope · [§§III-B, IV–VI, Table II, run_curation_eval.py lines 34–39 and seed rates](https://arxiv.org/html/2606.10229v1#S5.T2))
- **VLA orchestration study** · C → C · 三项静态任务可比较分层方案，实时调度已有更直接的时钟对照。 (2026-12-25 · 触发项 @scope · [§4.8, Table 2, §5](https://arxiv.org/html/2606.10267v2#S4.T2.2.3))
- **STAIR** · A → A · 相同示范数下加入纠偏比单纯减速更有效，采集规范可保留纠正动作。 (2026-12-25 · 触发项 @scope · [§§4.1–4.2, 6 and App. A.3, Table 7](https://arxiv.org/html/2606.15587v3#A1.T7))
- **RHO** · C → C · 多文件策略搜索开销更高，代数与热启动不同使目录效果难辨。 RHO 的多代代码库搜索与一次受限会话的冷启动开发预算不同。 (2026-12-25 · 触发项 2610.07594 @scope · [§§3.1–3.2, 4.3, Table 3](https://arxiv.org/html/2606.16458v1#S4.SS3.p2.1))
- **FlashRT · Execution-State Capsules** · B → B · 完整状态可恢复离线动作，场景变化后的物理续执行仍待验证。 (2026-12-25 · 触发项 @scope · [§§6, 7.2, 7.4, 8, Tables 5, 8, Fig. 3](https://arxiv.org/html/2606.20537v1#S7.SS4.SSS0.Px3.p1.1))
- **HoloAgent-0** · C → C · 导航系统改动多项模块，到达距离指标难判断后续操作是否可做。 (2026-12-25 · 触发项 @scope · [§3.3, Fig. 3, §5.2, Tables 1–2](https://arxiv.org/html/2606.23565v1#S5.T1.6.8))
- **ABC-Sim** · B → B · 公开初态可复用，三任务平均相关性未验证单项排序。 (2026-12-25 · 触发项 @scope · [§4 and Fig. 9, sim_224 manifest, abc_sim/rendering/replay/renderer.py](https://arxiv.org/html/2606.27375v1#S4.p6.1))
- **VLK** · B → B · 拆分光照与相机扰动指导视觉随机化，验证范围限于仿真行走。 (2026-12-25 · 触发项 @scope · [§§3, 4.3–4.5, Table 2, Fig. 5](https://arxiv.org/html/2606.30645v1#S4.SS5))
- **ASPIRE** · S → S · 冻结模型、限制目标任务调试后，扩大来源任务仍改善表现，支持把技能库当作独立交付物。 BiGym 每次从空白项目开始开发，ASPIRE 直接检验跨任务的技能库积累。 安全回归只更换三个程序，不能重估 ASPIRE 跨来源任务的技能积累趋势。 ASPIRE 用留出任务衡量技能库规模效应，OCE 只给一份旧程序，测量的是修改成本。 RoboRSI 直接开关组合技能，未分离不同规模技能库的影响。ASPIRE 的规模对照依然关键。 (2026-12-25 · 触发项 2610.07594 2610.12424 2612.40243 @scope libero-safety-rsi-regression · [§§2.2–2.4, 3.5, 5, Tables 8–9](https://arxiv.org/html/2607.00272v2#A3.T8))
- **BIFROST** · B → B · 配对片段支持表征训练，接触后状态分叉限制逐帧对齐。 (2026-12-25 · 触发项 @scope · [§§III-C–E, IV-B, Table II, §V](https://arxiv.org/html/2607.01410v1#S4.T2))
- **Embodied.cpp** · B → B · 同样四位量化对策略损失不同，后端选型需逐模型复跑闭环。 (2026-12-25 · 触发项 @scope · [§3.2, §4, Fig. 2, Tables 3–4](https://arxiv.org/html/2607.02501v3#S4.T3))
- **Semantic handoff failures** · B → B · 串接状态比示范快照更容易暴露交接失败，判分方法同时变化限制归因。 (2026-12-25 · 触发项 @scope · [§§IV-A–D, V-B, Tables I–III](https://arxiv.org/html/2607.06256v2#S4.SS4.p1.1))
- **SIEVE** · B → B · 同样保留一半数据时优于随机，筛选成本和分任务收益仍要另算。 (2026-12-25 · 触发项 @scope · [Table 1, Tables 2–4, primitive discovery and exposure allocation](https://arxiv.org/html/2607.06442v1#Sx3.T1))
- **Multi-robot manipulation** · B → B · 真机堆块重规划全部触发却仅半数成功，恢复需验物理终态。 (2026-12-25 · 触发项 @scope · [§§III-D, IV-C–D, Tables III–IV](https://arxiv.org/html/2607.06990v1#S4.T3.4.4))
- **Harness VLA** · C → C · 相对物体记录技能可供复用，工具耗时与规划耗时难比较。 (2026-12-25 · 触发项 @scope · [§§2.2, 4.1, Table 7](https://arxiv.org/html/2607.08448v5#S4.SS1.SSS0.Px1.p1.1))
- **ABot-AgentOS** · C → C · 整体复测淘汰三项局部改进，撤销经验仍限于问答系统。 (2026-12-25 · 触发项 @scope · [§9, Tables 8–9](https://arxiv.org/html/2607.10350v3#S9.T8))
- **VIA** · C → C · 虚拟夹爪展示图形界面的可行性，准静态小样本不足以说明动态性能。 (2026-12-25 · 触发项 @scope · [§§3.1–3.2, 4.3, Table 3](https://arxiv.org/html/2607.11119v2#S4.SS3.p3.1))
- **EagleVLA** · B → B · 单改调度即可缩短系统反应，单次推理耗时和实际停稳仍要另计。 (2026-12-25 · 触发项 @scope · [§§4–5, Tables 3–4](https://arxiv.org/html/2607.12659v7#S5.T4))
- **Reflex** · B → B · 直接异步在动态恢复上落后同步，真机分母存疑限制差异解释。 (2026-12-25 · 触发项 @scope · [§§3, 4.2, 4.4, Table 2, App. D](https://arxiv.org/html/2607.14695v2#S4.T2))
- **PhyAgentOS** · C → C · 首次失败后重试带来小幅收益，额外执行机会不足以证明经验保留。 (2026-12-25 · 触发项 @scope · [§§4.2–4.3, 5.2.1, Table 4, §6.2](https://arxiv.org/html/2607.16636v1#S5.SS2.SSS1.p3.1))
- **RoboHarness memory** · B → B · 异构技能交接能跑通长任务，在线改路由和策略使记忆的贡献难分。 (2026-12-25 · 触发项 @scope · [§§4.3–4.4, 6–8, Figs. 3b, 5](https://arxiv.org/html/2607.18060v3#S6.p4.1))
- **Agentic Real2Sim** · B → B · 回放筛选有助扩充重建场景，宽松判分仍难辨识接触参数。 Agentic Real2Sim 比较数百次重建回放。C17 补充单例接触干预，无法估计总体准确率。 Agentic Real2Sim 保留 B。它用真实 DROID 录像和回放评审验证重建。LIBERO 对照使用仿真输入，测量借助特权信息重建后目标判定的变化。 Agentic Real2Sim 以回放检验 DROID 场景。Cardea 只在一个重建工作台比较策略，未给出独立的重建精度，无法更新迁移判断。 Agentic Real2Sim 对照 DROID 原始交互。CAESR 增加换输入后的隐藏响应，数据和判据不同。 Agentic Real2Sim 保留更大规模的刚体回放证据。DiagGen 的场景展示同时换了资产和仿真器，无法区分各自贡献，保留原评级。 (2026-12-25 · 触发项 2609.23103 2612.19738 2612.27229 @scope libero40-reconstruction-replay real2sim-c17-contact · [§§III-A, IV-A–B, V](https://arxiv.org/html/2607.19190v5#S4.SS2.SSS0.Px1.p1.1))
- **CFNBC** · B → B · 小预算下多种漂移优于最大漂移，窗口选择还要对照随机扩量。 (2026-12-25 · 触发项 @scope · [§§III–V, Tables II and IV](https://arxiv.org/html/2607.27261v1#A4.T4))
- **ETA** · B → B · 保留工具预算仍出现手册负迁移，经验发布前应分别验证源复现和留出布局。 ETA0 在保留接口时改变模型权重。ETA 的成功经验复用实验检验了另一种改进来源。 (2026-12-25 · 触发项 2612.40976 @scope · [§§6.2–6.4, Table 6, §8](https://arxiv.org/html/2608.03924v1#S6.T6.6.4))
- **DIME** · B → B · 世界记忆收益随环境改变，单独使用时还需核查任务记忆依赖。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.5, Table 5](https://arxiv.org/html/2608.04933v2#S4.T5.5.9))
- **AgenticRobotics** · B → B · 换种子复测后检查点差距消失，提示选优后另做独立复测。 (2026-12-25 · 触发项 @scope · [§§3–5, checkpoint audit](https://arxiv.org/html/2608.07555v2#S5.SS0.SSS0.Px4.p1.1))
- **ReflexBench** · B → B · 滚动球拦截中推理频率改变同步异步优劣，注入延迟仍需实时时钟复核。 (2026-12-25 · 触发项 @scope · [§§III-C and V, Figs. 4–5, Tables I and IV](https://arxiv.org/html/2608.14379v1#S5.F4))
- **Zetta ζ** · A → A · 常驻进程和合批提升吞吐，继续加并发却显著增加单回合等待。 (2026-12-25 · 触发项 @scope · [§3.3, §4.6, Figs. 14–15](https://arxiv.org/html/2608.16590v1#S4.SS6.SSS0.Px2.p1.1))
- **VLCP** · C → C · 抓空后的重新提起说明能局部纠错，但观测含真值，验收止于提起。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.1, 4.5, Table 2](https://arxiv.org/html/2608.16978v1#S4.SS5.p2.1))
- **Teach and Grow** · C → C · 保存和重载验证技能可用，六次试验重复旧状态，迁移证据有限。 (2026-12-25 · 触发项 @scope · [§§III-B–C, V, VI-D, Table III](https://arxiv.org/html/2608.17209v3#S5.T3.2.4))
- **FlashVLA** · B → B · 稳态推理加速可配合同步成功率复核，真实并发还需动态测试。 (2026-12-25 · 触发项 @scope · [§§4.3–4.5, Fig. 4, Table 5](https://arxiv.org/html/2608.27384v1#S4.T5))
- **PRACTICE** · C → C · 蒸馏编辑器时技能卡数量同步增加，难判收益来自质量还是容量。 (2026-12-25 · 触发项 @scope · [§§3.2, 3.4, 4.3, Table 3](https://arxiv.org/html/2608.30760v1#S4.SS3.SSS0.Px2.p1.1))
- **HINT** · B → B · 事件触发更新与持续跟踪可缩短拼词耗时，两者贡献尚难拆分。 (2026-12-25 · 触发项 @scope · [v4 §§III–V, Tables I, V–VI](https://arxiv.org/html/2609.02653v4#S4.T5))
- **R2S-Eval** · B → B · 多模型实测差距小但两域独立训练，判分均值也需复算。 (2026-12-25 · 触发项 @scope · [§§III–IV, Tables I–IV and Algorithm 1](https://arxiv.org/html/2609.03276v1#S4.T2))
- **Show-Harness** · C → C · 合并平移减少决策步数，平行夹爪试验对最终成功改善有限。 (2026-12-25 · 触发项 @scope · [§3.2, §5.3.1, §6](https://arxiv.org/html/2609.10522v1#S3.SS2.p1.1))
- **Agent as Policy** · C → C · 程序和参数复用节省同题开销，每版三次复测难判断迁移。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.3, Fig. 3](https://arxiv.org/html/2609.12541v4#S4.SS3.p2.1))
- **GAVEL** · C → C · 符号执行器支持前提推演，难评接触误差下是否仍能预先修补。 (2026-12-25 · 触发项 @scope · [§§IV-E–F, V-A–B, Table I](https://arxiv.org/html/2609.19315v1#S5.SS5.p3.1))
- **WorldContact** · B → B · 提袋示范扩量有真机收益，筛选、数量和接触建模贡献仍混在一起。 (2026-12-25 · 触发项 @scope · [§§III-D, IV-A–E, V, Table I, Fig. 6 and policy appendix](https://arxiv.org/html/2609.19600v1#S5))
- **RebarSim** · B → B · 插筋任务给出辨识后随机化实例，未见规格仍缺真机复测。 (2026-12-25 · 触发项 @scope · [§§III-C–E, IV, Tables II–III, FrankaTwin docs/sysid.md L108–167](https://arxiv.org/html/2609.20477v1#S3.SS3.p5.1))
- **SafeHarness** · C → C · 仿真中成功与避碰同时改善，完整方案对照与两项实测难隔离规划贡献。 (2026-12-25 · 触发项 @scope · [§3.2, §§4.1, 4.3](https://arxiv.org/html/2609.20822v2#S4.SS3.p3.1))
- **RoboDawn** · C → C · 首条示范带来主要增益，后续样本价值递减仍限单模型消融。 (2026-12-25 · 触发项 @scope · [§3, Table 3c, §5](https://arxiv.org/html/2609.22966v1#S4.SS1.SSS1.Px1.p1.1))
- **World state** · C → C · 共用航线时增加推理器收益有限，落地后处理尚未考验实时决策。 (2026-12-25 · 触发项 @scope · [§§III-B–C, IV-A, V, Fig. 3](https://arxiv.org/html/2609.23841v2#S4.SS1.SSS0.Px8.p1.1))
- **Astra trials** · B → B · 大量统一末端动作试验保留早期参照，跨本体迁移需另测。 RoboDojo 提供早期运行基线，视频遮蔽实验使用不同任务，无法直接改写这条基线。 42 项任务的 Astra 基准样本不同，不能填补这 22 项中的缺分。 Astra 早期试验保留 B。原文 22.48% 为计入两项专项重测后的五类等权成功率。动作接口一致，等待逻辑、提示和调用上限仍有差异。 原版 Astra 用 2,100 局且部分任务重测。Versal 对照只取三个布局，不能从两篇分数估算 Astra 的版本变化。 历史 Astra 评测含专门重测的任务。原始基准界定任务和能力维度，不能替后来的重测作裁断。 (2026-12-25 · 触发项 2607.04434 2612.08887 @scope epoch-robodojo-audit robodojo-22x50 versal · [§§3–4, Table 1, §7](https://arxiv.org/html/2609.24170v3#S7.p1.1))
- **HarnessPAI** · B → B · 开发种子混入评测，程序演化应单列未参与搜索的初态成绩。 (2026-12-25 · 触发项 @scope · [§§5.1–5.2, Table 6](https://arxiv.org/html/2609.29166v2#S5.SS2.SSS1.p1.1))
- **Robo-Harness K1** · C → C · 加入查询与回执后配对子集改善，标定深度也变动，无法单归因历史。 (2026-12-25 · 触发项 @scope · [§3, §§4.1–4.2, §5](https://arxiv.org/html/2609.29389v2#S4.SS2.p1.1))
- **Coding agents for TAMP** · B → B · 固定预算重复合成后冻结复测，可区分程序开发波动与动力学难度。 (2026-12-25 · 触发项 @scope · [§§II-C, III-A, IV-A–B, VI, Tables I–II](https://arxiv.org/html/2609.30233v1#S4.SS2.p1.1))
- **123 Rounds** · S → S · 局部修改持续获批仍无法开完冰箱，迫使技能演化同时检查下游可达性和整局表现。 123 Rounds 记录 57 项修改通过后冰箱任务仍为 0/486。LoopRUA 统计的是另一项有人工指导任务中的否决数，无法据此断定冰箱失败原因或整局验收能挽回多少次。 (2026-12-25 · 触发项 @scope looprua-phyrc · [§§2–3, 6–7, Figs. 1, 5, Table 5](https://arxiv.org/pdf/2609.31760v1#page=18))
- **RoboFoundry** · C → C · 转移题在更新期获益较大，尚缺冻结后独立测试衡量经验复用。 (2026-12-25 · 触发项 @scope · [§2.3, §3.2, Tables 2–3](https://arxiv.org/html/2609.32862v1#S3.T4.fig1.3.3))
- **Harness distillation** · B → B · 同组留出实例上手册先伤后益，经验修订应以接收模型复测。 (2026-12-25 · 触发项 @scope · [§3.3, §4.3, Fig. 5](https://arxiv.org/html/2609.33378v1#S4.SS3.p1.1))
- **RLE-Bench** · S → S · 把研发环境与独立隐藏验收分开暴露大幅落差，改变应当如何评估开发型智能体。 RLE-Bench 保留独立隐藏验收，插头实验在开发期间返回目标反馈，两者检验不同的隔离条件。 RLE-Bench 仍提供跨任务的隐藏验收对照，BiGym 补充固定全身控制器下重复冷启动开发的变异。 (2026-12-25 · 触发项 2610.07594 @scope demo2sim2target-plug github-wen-hanhsieh-agentic-real2sim2real-dex · [§§3.3, 4.3, 5, Fig. 5](https://arxiv.org/html/2609.34210v2#S4.SS3.p2.1))
- **HexaAnything** · C → C · 小样本无特权复测可参考，开发借助关键点且另一任务退化。 (2026-12-25 · 触发项 @scope · [§§5.2, 6.3, Table 5, Fig. 8, §8.3](https://arxiv.org/html/2609.35432v1#S6.SS3.p2.1))
- **F4R** · A → A · 等预算下针对已知故障随机化胜过广撒样本，为真机失败后定向补采提供依据。 (2026-12-25 · 触发项 @scope · [§§3.2–4.7, Tables 1, 2, 4–5, Fig. 4](https://arxiv.org/html/2609.35575v3#S4.SS2))
- **RoboHarn-Evo** · C → C · 技能索引改善套件内表现，六项测试未覆盖跨套件复用。 (2026-12-25 · 触发项 @scope · [§§4.2–4.3, 5.1, Table 1](https://arxiv.org/html/2609.37583v2#S5.SS1.p1.1))
- **RoboSkill** · C → C · 汇总技能后真机成功略升但用时增加，仅计成功时长难判吞吐。 (2026-12-25 · 触发项 @scope · [§§3.2, 3.4, 4.5, Table 8, §6.4](https://arxiv.org/html/2609.37810v1#S4.SS5.SSS0.Px2.p1.1))
- **MotorMind** · C → C · 移动物体考验异步监控，缺少关闭监控的同扰动对照。 (2026-12-25 · 触发项 @scope · [§§3.4, 5, Table 6](https://arxiv.org/html/2609.38078v1#S5.T7.2.5))
- **PneuTac** · B → B · 等量增强下触觉仿真有益，开关任务仍值得对照追加真机示范。 PneuTac 固定扩增条数的触觉比较仍有价值。提袋扩量与负载变化无法拆出触觉渲染效应。 (2026-12-25 · 触发项 2609.19600 2612.32913 @scope · [§§III-C, IV-C, V-B–C, Fig. 2, Table III](https://arxiv.org/html/2609.38418v1#S5.T3))
- **Astra transfer** · B → B · 动作修订优于两种单独控制的进度分，比较时须计入辅助示范。 (2026-12-25 · 触发项 @scope · [§4.1, Table 3](https://arxiv.org/html/2609.38537v1#S4.SS1.p3.1))
- **SimEX** · S → S · 在真机失败状态上用近似仿真筛选修补方案，为有限真机预算提供另一种分配方式。 (2026-12-25 · 触发项 @scope · [§§2.2–2.4, 3.1–3.3, Table 1](https://arxiv.org/html/2609.38982v1#S3.SS3.p2.1))
- **URAI** · B → B · 共用后端支持工具化控制，专门为倒球开发的工具影响通用收益估计。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.1, Table 1](https://arxiv.org/html/2609.39018v1#S4.SS1.p1.1))
- **ASENA** · C → C · 带真值反馈的笔记更新改善重复路线，起点不变限制新路线推断。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.3, 5, Fig. 4](https://arxiv.org/html/2609.39207v2#S3.F4))
- **NavHarness** · C → C · 前视导航真机试验展示可行性，局部目标与复核作用未拆开。 (2026-12-25 · 触发项 @scope · [§§3.2–3.5, 4.4–4.5, Table 3](https://arxiv.org/html/2609.39915v1#S4.SS5.p2.1))
- **DynaHarness** · C → C · 抽屉定向增幅远超整套改善，起点为开发中间版，难估完整收益。 (2026-12-25 · 触发项 @scope · [§3.3, §4.6, Fig. 8c](https://arxiv.org/html/2609.40306v1#S4.SS6.p2.1))
- **Embodied Agent Arena** · C → C · 修好越界框提高重叠均值仍无一达标，九例只够提示指标分歧。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.4, Table A34](https://arxiv.org/html/2610.00854v3#S4.SS4.p2.1))
- **Recova** · A → A · 逐步加入训练和在线恢复，能分开估计两类真机收益，采集干预率另按重试口径解读。 (2026-12-25 · 触发项 @scope · [§§3.1–3.4, 4.2, Table 3, Fig. 4](https://arxiv.org/html/2610.01178v1#S4.SS2.SSS0.Px2.p1.1))
- **PyRUA-Lean** · B → B · 配对任务检验程序化反馈选择，比较增幅须区分相对与绝对差。 PyRUA-Lean 对照反馈工具的可用性，AirDive 在告警分歧后比较是否重试，介入点不同。 (2026-12-25 · 触发项 @scope repo-airdive · [§§3.4–3.5, Table 2, §6](https://arxiv.org/html/2610.01939v2#S3.SS5.p1.1))
- **RPG** · B → B · 配对特权轨迹有助诊断真机失败，整套系统的增益难归给重建精度。 (2026-12-25 · 触发项 @scope · [§§III-B–D, IV-E, Table V, Appendix A](https://arxiv.org/html/2610.02204v2#S4.SS5.p4.1))
- **SocialVLA** · B → B · 检测、融合和本体停止耗时必须分看，单人实验无法估算恢复可靠性。 SocialVLA 保持 B。它用真机测得从人的反应到停稳的延迟，补足语言叫停试验，但只留出一名参与者。 (2026-12-25 · 触发项 2611.28803 @scope · [§§III-G–H, IV, V-B, Table II and VII](https://arxiv.org/html/2610.02360v1#S5.T2))
- **OpenRUA** · A → A · 文档和可改脚本构成可用基线，增加专用工具前可先测通用工作区。 OpenRUA 研究机器人接口权限，审计中评分规则和任务专用设置造成的偏差不能归因于接口。 (2026-12-25 · 触发项 @scope epoch-robodojo-audit · [§3, Table 1, §5](https://arxiv.org/html/2610.02459v1#S4.SS2.p2.1))
- **WAMJET** · A → A · 开发智能体独立优化已节省大量时间，评估专用指导应以它为基线。 (2026-12-25 · 触发项 @scope · [§§IV-B–C, V-A–E, VI, Tables II–V, Fig. 3](https://arxiv.org/html/2610.03797v3#S5.T2))
- **Video2World** · A → A · 互换重建世界和动作使不少成功失效，交叉验收能发现相互补偿的错误。 (2026-12-25 · 触发项 @scope · [§§3.3, 10.1, Tables A13, A15, §13](https://arxiv.org/html/2610.04432v3#S10.T15.4.3))
- **Robo-COP** · B → B · 验收后更新优于固定日程，多个新起点仍不足以估计学习流程波动。 (2026-12-25 · 触发项 @scope · [§§3, 4.1–4.2, Fig. 5](https://arxiv.org/html/2610.09228v1#S4.SS2.SSS0.Px1.p1.1))
- **RoboQuest** · B → B · 遮挡锁链后有模型靠更多试探维持成绩，评测需同时计交互次数。 (2026-12-25 · 触发项 @scope · [§§3.1, 5, Table 5](https://arxiv.org/html/2610.10388v2#S5.SS2.SSS0.Px4.p1.1))
- **USDCraft** · A → A · 两套管线仿真开抽屉同为满分，真机差距说明资产验收要追踪学生迁移。 USDCraft 保留 A。它对照两条资产流程在同一任务上训练出的策略。From Parts to Sim 在资产指标上比较生成器，只报告了自家生成数据的策略迁移效果。 (2026-12-25 · 触发项 2612.39800 @scope · [§§3–4, Table 4 and App. E](https://arxiv.org/html/2610.11322v1#S4.T4))
- **SuperNav** · C → C · 进度管理仅在导航消融中小幅获益，真机结果合并了其他组件。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.4–4.5, 5, Tables 5–6](https://arxiv.org/html/2610.12126v2#S4.SS4.SSS3.p1.1))
- **COAP** · C → C · 大量布局提供逐任务调试基线，未隔离有状态程序的贡献。 (2026-12-25 · 触发项 @scope · [§§3.4, 4.1–4.2, Table 2](https://arxiv.org/html/2610.12369v1#S4.SS2.p1.1))
- **SpatialHarness** · A → A · 持续推进的仿真场景经真机观测纠偏后直控改善，值得单测在线同步价值。 SpatialHarness 保留 A。它随执行更新仿真场景供智能体查询。Virtual Hand 改变固定策略的视觉和动作参考系，再用仿真消融单独检验重绘的作用。 (2026-12-25 · 触发项 2612.40013 @scope · [§§3.2–3.3, 4.1, 4.3, Table 3](https://arxiv.org/html/2610.12457v2#S4.SS3.p3.1))
- **RoboHarness code** · B → B · 跨域训练能改善接线得分，换工具时本体固定，接口迁移仍有边界。 (2026-12-25 · 触发项 @scope · [§§4–5.2, Fig. 9d–e](https://arxiv.org/html/2610.14018v3#S5.SS2.SSS0.Px3.p1.1))
- **ProWorld** · B → B · 加入失败录像略提高仿真真机相关性，仍需拆查视频判分影响。 ProWorld 对照加入失败数据后的真机相关性。新版没有加入可替代这组对照的结果。 (2026-12-25 · 触发项 2612.39173 @scope · [§§3.4, 4.1–4.2, Fig. 6, App. A.5](https://arxiv.org/html/2610.15294v1#S4.F6))
- **Embodied Skill Bench** · C → C · 同一技能包缩小模型差距，多阶段任务仍持平偏低，仅测一个种子。 (2026-12-25 · 触发项 @scope · [§§4.1, 4.3, 5.2, Table 1](https://arxiv.org/html/2610.16238v1#S5.SS2.SSS0.Px1.p1.1))
- **LIBERO-Industry** · A → A · 对比初态揭示有效槽位几乎没有增长，防止把已有工件当作机器人产出。 LIBERO-Industry 检查初态已有工件，X5 检查物体移动后仍未松手的误报。 LIBERO-Industry 区分初始库存与任务得分。本次审计在不同策略和目标下补充接触与重置敏感性证据。 (2026-12-25 · 触发项 @scope embodied-bench-calibration embodied-bench-contact-audit x5-tabletop-audit · [§§3.4–3.5, 4.1–4.4, Table 3, Fig. 4, Apps. C.2, E.4](https://arxiv.org/html/2610.16782v2#S4.SS2.p1.1))
- **Navigation beyond reach** · B → B · 交互效果加入地图更新改善导航，人工开门须与自主抵达分列。 (2026-12-25 · 触发项 @scope · [§§4.2–4.3, 5.3–5.5, Table 4](https://arxiv.org/html/2610.17089v1#S5.SS3.SSS0.Px3.p1.1))
- **Orchestra** · B → B · 多帧历史改善阶段切换时机，长链完成还依赖策略输入改动。 (2026-12-25 · 触发项 @scope · [§§3.2, 5.3–5.4, Fig. 3, Table 2](https://arxiv.org/html/2610.18352v2#S5.SS4.p3.1))
- **EmbodiedEvo** · B → B · 同一探索史整理后省下推理词元，配对结果仍未确认成功率收益。 EmbodiedEvo 冻结前期获得的技能和经验后做配对测试。STACK 多数空库开局，主要检验当场开发能力，仍需保留前者的迁移对照。 (2026-12-25 · 触发项 @scope stack-roarm · [§§3.4, 4.1, 4.5–4.6, Fig. 11, Table 8, Appendix E](https://arxiv.org/html/2610.18867v2#S4.SS5.p3.1))
- **ChunkAct** · B → B · 纯脚本已能完成过半任务，评价在线推理需分离动作块贡献。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.1–4.3, Tables 1–2](https://arxiv.org/html/2610.18874v1#S4.SS2.p1.1))
- **Cracking mobile control** · C → C · 同题新布局验证移动操作改进，底盘调整的独立收益仍限开发集。 (2026-12-25 · 触发项 @scope · [§§4.2, 5, 6.1–6.3, Table 1](https://arxiv.org/html/2610.19600v1#S6.T1))
- **Agent survey** · C → C · 同题复用与新任务迁移分类清楚，原始预算各异限制横比。 (2026-12-25 · 触发项 @scope · [§6.3, Table 13, §7.4, Table 18, §8.1](https://arxiv.org/html/2610.20442v2#S7.T18.4.4))
- **AdaRSI** · A → A · 分阶段改调用和权重能定位训练需求，洗水果的退步说明还要逐任务验收。 (2026-12-25 · 触发项 @scope · [§§4.1–4.3, 5.3, Tables 4–5](https://arxiv.org/html/2610.20474v2#S5.SS3.SSS0.Px3.p1.1))
- **CarryOn** · B → B · 过滤显著降低违规却几乎未增加安全完成，需并报两项指标。 (2026-12-25 · 触发项 @scope · [§3.3, §4.2, Table 3](https://arxiv.org/html/2610.21453v1#S4.SS2.p2.1))
- **Realtime-Bench** · B → B · 切换仿真时钟会反转多思考的收益，网页实验可指导计时对照。 (2026-12-25 · 触发项 @scope · [§§3.2, 4–6, Fig. 6, Appendix A.2](https://arxiv.org/html/2610.22155v5#S6.F6))
- **InstAgent** · C → C · 行为树更新改善既有协作任务，未换机器人组合检验技能复用。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.1–4.2, §5](https://arxiv.org/html/2610.23098v1#S4.SS2.p2.1))
- **CoEvolve** · C → C · 搬运进度掩盖支撑恶化，快照回滚和少量布局限制真机恢复推断。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.2, 4.5, Table 3, Fig. 4, §6](https://arxiv.org/html/2610.23288v2#S4.T3.2.3))
- **Self-Building Labs** · C → C · 设备扩展完成一次真机演示，多工位协同仍停留在仿真。 (2026-12-25 · 触发项 @scope · [§§2.1, 2.6–2.7, 3, Figs. 8–9](https://arxiv.org/html/2610.23826v3#S2.SS6.p3.1))
- **LIBERO-Dynamic** · A → A · 队列不断供后继续加长动作段反而掉分，调度要兼顾反馈更新频率。 (2026-12-25 · 触发项 @scope · [§§3, 4.2, 5, Fig. 4, App. A](https://arxiv.org/html/2610.24579v1#S4.SS2.p3.1))
- **Compile Once, Run Cheap** · B → B · 继承前版已解释大部分修补收益，额外反馈价值需更多独立开发链。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 7.4, Tables 6–7, §9](https://arxiv.org/html/2610.25114v1#S7.SS4.p3.1))
- **Embodied Playground** · C → C · 第二次尝试扩大通过覆盖，固定种子与特权输入不足以证明学习。 (2026-12-25 · 触发项 @scope · [§§5.2, 6.1–6.2, Table 5](https://arxiv.org/html/2610.27039v2#S6.T5.4.2))
- **Tactile-ETA** · C → C · 小样本示范同步带入动作和视觉，无法单独衡量触觉经验价值。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.3, 4.5, Table 2, Fig. 6](https://arxiv.org/html/2610.27613v1#S5))
- **Direct control** · C → C · 相机参数与深度可作输入对照，真值深度高估风险尚待实测。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.4.1, Table 1](https://arxiv.org/html/2610.28259v1#S4.T1.6.1.2))
- **AgenticRoboRL** · B → B · 重采轨迹可训练代码规划器，两端特权状态限制视觉部署推断。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.4, Table 3](https://arxiv.org/html/2610.28589v2#S4.SS4.SSS0.Px2.p1.1))
- **Plan First, Act Later** · C → C · 两阶段训练改善流式任务执行，更新频率只分析四项，调度依据有限。 (2026-12-25 · 触发项 @scope · [§§4.2–4.3, 5.2, Tables 1–2](https://arxiv.org/html/2610.29329v1#S5.SS2.p2.1))
- **Self-evolving VLM harness** · C → C · 真机记忆任务表现可参考，见错后改提示使冻结盲测结论不成立。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.2, Fig. 3](https://arxiv.org/html/2610.29560v2#S4.SS2.SSS0.Px2.p1.1))
- **TARSphere** · C → C · 辅助工具提高两组表现，协作差距保持不变，单模型限制解释。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.3.2, Table 4](https://arxiv.org/html/2610.30043v1#S4.T4.10.1.7))
- **LIBERO-10 frontier models** · C → C · 推理强度增加后两模型趋势相反，初态有限且开销不同。 (2026-12-25 · 触发项 @scope · [§§2.2–2.3, 3.1–3.2, Fig. 6](https://arxiv.org/html/2610.30051v1#S3.SS2.p3.1))
- **PAPAV** · C → C · 基准盘点显示过程诊断稀少，未检验独立验证器能否减少共同漏判。 (2026-12-25 · 触发项 @scope · [§§2.4, 3.5, 4.4–4.6, Fig. 10](https://arxiv.org/html/2610.30108v1#S4.SS4.p1.1))
- **FastHarness** · C → C · 复核耗时沿记忆链下降，布局变化与跨文对照限制归因。 (2026-12-25 · 触发项 @scope · [§§4.1, 5.1–5.3, Fig. 4b](https://arxiv.org/html/2610.31427v1#S5.SS2.p3.1))
- **DiscoDemo** · A → A · 等量成功示范下专家多样性提高真机成功数，生成器应主动寻找不同解法。 (2026-12-25 · 触发项 @scope · [§§3.2–3.4, 4.1–4.5, App. F.1 Tables 7–8](https://arxiv.org/html/2610.32093v1#A6.T7))
- **EmbodiedLab** · B → B · 替换为必成功动作可定位操作瓶颈，实际工具升级收益还需实测。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.1, 4.3, Table 3](https://arxiv.org/html/2610.35385v2#S4.SS3.p7.1))
- **ZAP** · B → B · 后期挖掘的成功轨迹更有效，样本量和难例覆盖也随轮次增加。 (2026-12-25 · 触发项 @scope · [§3, §4.5, Table 4](https://arxiv.org/html/2610.35817v3#S4.SS5.p1.1))
- **CuraEval** · A → A · 更换检查点和评测采样后筛选优势消失，比较数据方案需先统一评测。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.1–4.5, Table 1, §5, re-evaluation and comparison scripts](https://arxiv.org/html/2610.38221v1#S4.SS5))
- **EvoLife** · C → C · 复访可沿用问路记录，真值向导的帮助难外推到普通人指路。 (2026-12-25 · 触发项 @scope · [§§3.4–3.5, 4.3, Table 5](https://arxiv.org/html/2610.39446v1#S4.SS3.p1.1))
- **Gym-Anything** · B → B · 礼盒任务证实生成环境可训练学生，整套任务的可学性尚未验证。 (2026-12-25 · 触发项 @scope · [§§3–4, 6.2–6.4, Figs. 4, 6–7](https://arxiv.org/html/2610.40565v1#S6.SS3.SSS0.Px5.p1.1))
- **CaPtain** · B → B · 同批轨迹加入主动结束条件后得分下降，训练验收应单列停止判断。 (2026-12-25 · 触发项 @scope · [§3, §4.1, Fig. 2](https://arxiv.org/html/2610.40799v3#S4.SS1.p1.1))
- **BioAgent** · C → C · 执行完全部调用仍可能终验失败，该对照只衡量开发后的恢复。 (2026-12-25 · 触发项 @scope · [§§III-C, IV-E, Table V](https://arxiv.org/html/2610.41383v1#S4.T5.2.10))
- **REA** · C → C · 异步切换改善放置却留下抓取失败，分日小样本限制归因。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.9, Fig. 8](https://arxiv.org/html/2610.42053v1#S4.SS9.p1.1))
- **RoboArchitect** · B → B · 框架可能绕过冻结策略并记住复位周期，改进归因需追踪调用。 (2026-12-25 · 触发项 @scope · [§§3, 4.1–4.4, Tables 1, 3](https://arxiv.org/html/2610.42141v1#S4.T1.20.4))
- **Auriga** · B → B · 预览和回执有助完成动作，程序正常退出仍可能掩盖运动中止。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.1, 6.4, Table 10](https://arxiv.org/html/2611.01112v1#S6.SS4.p6.1))
- **Uni-Robot-Agent** · C → C · 统一反馈的基线有参考价值，每任务两种布局限制横向排名。 (2026-12-25 · 触发项 @scope · [§§2–3, Table 1](https://arxiv.org/html/2611.01560v2#S3.SS1.SSS2.p1.1))
- **RoboColosseum** · B → B · 可用来分配昂贵的真机对战，排序参照仍来自同一份样本。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.5–4.6, Figs. 10–11, §5](https://arxiv.org/html/2611.02497v1#S4.SS5.SSS0.Px2.p1.1))
- **CUE** · B → B · 主动击球可定位拟合薄弱区，先验不同限制对选点策略的判断。 (2026-12-25 · 触发项 @scope · [§2, Fig. 1](https://arxiv.org/html/2611.02691v1#S2.SS0.SSS0.Px1.p1.1))
- **TAMPAgent** · C → C · 障碍物重排展示信念更新的用途，动作域和测试场景都较窄。 (2026-12-25 · 触发项 @scope · [§§3.1, 4, 7, Fig. 7](https://arxiv.org/html/2611.03584v1#S4.p4.1))
- **Diagnosis-Guided Adaptive Recovery** · A → A · 路径受阻时局部重试常失败，按诊断切换到重规划可用额外时间换取成功。 (2026-12-25 · 触发项 @scope · [§§III–VI, Tables I–V, v1 App. B Table S6](https://arxiv.org/html/2611.04226v2#S5.T2))
- **PyRUA-DataFarm** · A → A · 等量示范下实拍图像重绘改善真机表现，低价生成方案还要验关节速度。 等量示范下真实渲染仍是有用对照，AutoRSR 的扩大规模和 CAST 的目标回放引入额外预算。 (2026-12-25 · 触发项 2610.20336 2612.01738 @scope · [§§4.3–4.6, 5, 6.1–6.2, Fig. 4, Table 4](https://arxiv.org/html/2611.05320v1#S6.SS1.p1.1))
- **VLA inference bottlenecks** · B → B · 不同主机上的优化排序可反转，内核选择需按部署平台实测。 (2026-12-25 · 触发项 @scope · [§§3.1, 5.2–5.3, 6, Apps. C, G–H](https://arxiv.org/html/2611.06710v1#S5.SS3.p1.1))
- **Code-as-Policy retry study** · A → A · 错配标签也能挽回大量失败，评估诊断器时应加入固定提示和错配提示。 (2026-12-25 · 触发项 @scope · [§§3.1–4.5, Table 2, Apps A.1, C.2–3](https://arxiv.org/html/2611.06863v1#S4.T2))
- **RSIJudge** · S → S · 同批轨迹更换验收口径后优劣倒转，开发者可见反馈和最终裁判必须分开。 RSIJudge 检验开发者接触判据后是否仍满足原本意图。篮球实验直接核查模仿学习后的物理事件，两个阶段需分别评估。 RSIJudge 比较机器人开发时判据可见性。Nanolize 测软件验收能否发现功能缺失，反馈权限不同，无法重估公开机器人判据的影响。 SimAudit 在同一次展开上换判据。RSIJudge 改变开发者看到的判据，重放条件与训练条件必须分开。 RoboDojo 定义原始得分与进度。RSIJudge 研究公开判据后是否出现投机，仍需额外验收。 (2026-12-25 · 触发项 2607.04434 2611.25179 2612.10354 @scope dunk-test-audit · [§§3.1–3.4, 4.2, 5, Table 1, Fig. 5](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1))
- **Flex-RSI** · B → B · 同预算下联合改执行器与改进器有益，仍需拆测改进器自身贡献。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 5.4, Table 8](https://arxiv.org/html/2611.08946v1#S3.SS3.p1.1))
- **Skills and curriculum** · A → A · 多次独立开发支持按语义技能反馈，齿轮和注射器反例提示应按任务选粒度。 (2026-12-25 · 触发项 @scope · [§§4, 5.3–5.4, Table 2, Fig. 10](https://arxiv.org/html/2611.09030v1#S5.T2.6.1.3))
- **Computer-use generalists** · C → C · 软件任务中两种接口各有胜负，尚缺机器人接触与时延代价。 (2026-12-25 · 触发项 @scope · [§§2.1, 3.2, Table 2](https://arxiv.org/html/2611.09847v1#S3.SS2.p3.1))
- **ReSkill** · B → B · 胜差小时复跑争议布局有助采纳决策，函数重用仍需能力回归。 (2026-12-25 · 触发项 @scope · [§§2.4–2.5, 3.5](https://arxiv.org/html/2611.10510v2#S2.SS4.p3.1))
- **ArmedAgent** · C → C · 危险尝试与实际后果分开有价值，单次真机试验难估风险频率。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.1–4.2](https://arxiv.org/html/2611.11438v1#S3.SS1.SSS1.p2.2))
- **Flip Anything** · C → C · 翻转策略随回放扩展，反复调试同批物体使泛化证据偏弱。 (2026-12-25 · 触发项 @scope · [§§2–3, Figs. 2, 5](https://arxiv.org/html/2611.11941v1#S3.p1.1))
- **Embodied First Exam** · S → S · 配对任务中试错权限带来的增益超过单给真值，沙箱权限应成为评测自变量。 Embodied First Exam 直接改变特权状态与重置权限。BiGym 固定冷启动预算，不能拆开这两类权限。 (2026-12-25 · 触发项 2610.07594 @scope · [§§2.1, 3.2, Fig. 11(a), Appendix G, Table 5](https://arxiv.org/html/2611.12177v1#S3.SS2.p3.1))
- **World In-Context Learning** · B → B · 单次示范改变排练收益方向，十项仿真任务尚不能确定跨场景的启动条件。 (2026-12-25 · 触发项 @scope · [§§4.2–4.3, 5.1, 5.4, Table 2](https://arxiv.org/pdf/2611.12885v1#page=11))
- **RoboACE** · B → B · 扰动套件拉开整套系统差距，课程与执行框架贡献尚需拆测。 (2026-12-25 · 触发项 @scope · [§§4.1, 4.3, Fig. 3](https://arxiv.org/html/2611.13034v1#S4.SS3.p2.1))
- **LEASH** · B → B · 逐次授权降低模拟伤害，验收还要检查安全完成与后续操作。 LEASH 研究权限检查。AEGIS 的独立评测过滤末端动作，干预位置和违规判定都不同。 (2026-12-25 · 触发项 @scope physical-ai-safety safelibero-aegis-audit · [§§3.3, 4, 5.2, Table 2](https://arxiv.org/html/2611.14115v1#S5.SS2.p1.1))
- **H2E** · B → B · 蒸馏后学生更会停止却更少到达目标，导航训练需分离两类标签。 (2026-12-25 · 触发项 @scope · [v5 §§4.1–4.6, Tables 4–8, §5](https://arxiv.org/html/2611.16246v5#S4.T8))
- **Reins · real arms** · C → C · 猜中位置可能掩盖跟踪失败，延迟观察与少量人工判分限制比较。 (2026-12-25 · 触发项 @scope · [§§2–4, Fig. 2b](https://arxiv.org/html/2611.16632v1#S3.p2.1))
- **ACE-CaP-0** · A → A · 插头抓取失败暴露固定仿真流程的风险，值得让智能体按需选择片段和初态。 (2026-12-25 · 触发项 @scope · [§§2.2, 3.3, Fig. 4](https://arxiv.org/pdf/2611.16872v1#page=5))
- **ESI** · C → C · 回退动作模型影响最大，后续实现的回退实验难隔离技能库价值。 (2026-12-25 · 触发项 @scope · [§§3.1, 6.1, 6.5, Table 3](https://arxiv.org/html/2611.18176v2#S6.SS5.p1.1))
- **Grid · Agentic Robotics** · A → A · 将受理、动作结束、效果和意图区分开，为设计执行回执和独立验收提供框架。 (2026-12-25 · 触发项 @scope · [§2 Fig. 5, §§3.3, 4.3](https://arxiv.org/html/2611.18359v3#S4.SS3.SSS0.Px5.p1.1))
- **PEAR** · S → S · 相同初态换任务仍能执行，推动对比直接训练推理模型与依赖固定技能的路线。 PEAR 保留固定起点切换任务的对照。Simple-RUA 在已知任务上更换起点，使用的工具接口也不同。 更新后的 PEAR 复现对照区分了训练预算和权重来源。它没有重新检验同初态换任务。 PEAR 从同一起点更换任务，ECT 保留原指令改变抓取路径，检验不同的捷径。 PEAR 固定起点换指令。ETA0 保持指令，在执行中移动物体。两者工具和评测预算也不同。 (2026-12-25 · 触发项 2609.39971 2612.40976 @scope robota-sd simple-rua-rupo · [§§3–5, Fig. 4b](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1))
- **ForceHarness** · B → B · 真机力控工具显著改善接触任务，需拆分力读数与自动终止原语。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 5.1, Table 3](https://arxiv.org/html/2611.21099v1#S5.SS1.SSS0.Px2.p1.1))
- **Physical-world testing** · C → C · 按执行层级整理测试来源，转述对照同时改了动作和停止条件。 (2026-12-25 · 触发项 @scope · [§§2.3–2.4, 3.1, Table 4](https://arxiv.org/html/2611.22291v1#S3.SS1.SSS4.p3.1))
- **Hidden Variables in Robot Data** · A → A · 操作者预知位置会掩盖搜索需求，示范应保留学生能观察到的选臂依据。 (2026-12-25 · 触发项 @scope · [§4.1, Fig. 12, Table 6](https://arxiv.org/html/2611.22388v1#S4.T6))
- **InteractVLA** · B → B · 目标位姿引导改善真机倒水得分，独立策略更快，需同时计时。 (2026-12-25 · 触发项 @scope · [§§2.1–2.3, 3.3, Table 6](https://arxiv.org/html/2611.22584v1#S3.T6.8.1.5))
- **A²-VLA** · B → B · 仿真修正工具接触部位改善真机表现，人工引导仍暴露策略瓶颈。 (2026-12-25 · 触发项 @scope · [§§4.4, 5.1–5.2, Table 3, §6](https://arxiv.org/html/2611.25656v2#S5.SS2.SSS0.Px2.p1.1))
- **EmbodyAgent** · C → C · 同一程序接口贯穿训练阶段，单次训练与单套任务难分各阶段贡献。 (2026-12-25 · 触发项 @scope · [§§3–6, Table 1](https://arxiv.org/html/2611.26196v1#S5.I1.i3.p1.1))
- **UniCraft** · B → B · 同序经验在两模型上迁移方向相反，技能和调度仍同时变化。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.2–4.3, Table 1, Fig. 4](https://arxiv.org/html/2611.26376v1#S4.SS3.p2.1))
- **AgentRoboCritic** · B → B · 记录每步意图有助动作归因，参照同一意图的人标限制外推。 (2026-12-25 · 触发项 @scope · [§§3.2, 5, Table 1](https://arxiv.org/html/2611.26613v1#S5.T1.6.4))
- **Tripwire** · A → A · 现场改写中断逻辑与固定版本直接对照，说明安全验收需要同时统计停机与完成。 Tripwire 保持 A。它比较受扰后的中断逻辑，HARP-Bench 更换策略训练数据，显示有人协助与物体被占用的迁移效果不同。 (2026-12-25 · 触发项 2611.11123 @scope · [§3, §4.4, Table 2](https://arxiv.org/html/2611.27182v4#S4.SS4.SSS0.Px1.p1.1))
- **NavRSI** · B → B · 设计器可用诊断而导航器不可见，后续五轮停滞限定持续改进预期。 (2026-12-25 · 触发项 @scope · [§§3.2–3.4, 4.3, Tables 7–9](https://arxiv.org/html/2611.27499v1#S4.SS3.SSS0.Px1.p1.1))
- **Embodied-Harness** · C → C · 空间题和长程题差距提示分项报告，两组难点不同难归因反思。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.1–4.2, Tables 2–3](https://arxiv.org/html/2611.27689v2#S4.SS2.p3.1))
- **Neural Fidelity Calibration** · B → B · 受损轮轴的户外测试区分物理校准与残差收益，室内满分掩盖差距。 (2026-12-25 · 触发项 @scope · [§§IV-A–D, VI–VII, Table II, Fig. 3](https://arxiv.org/html/2611.28274v1#S5.T2))
- **NightWatch** · B → B · 下发前复查减少动态目标错配，收益随模型变化且仅用截图验证。 (2026-12-25 · 触发项 @scope · [§4 Tables 1 and 4, loop.py lines 820–857](https://arxiv.org/html/2611.28947v1#S4.T4.4))
- **Contact Harness** · B → B · 隐藏力读数与移除柔顺控制效果有别，可指导接触反馈接口设计。 (2026-12-25 · 触发项 @scope · [§§4.2–4.3, Tables 1, 5, App. H](https://arxiv.org/pdf/2611.29377v1#page=9))
- **SuperNav-1.5** · C → C · 跨会话换起点仍搜索同物体，支持熟悉场景记忆这一窄用法。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.4, 6.3, Table 5](https://arxiv.org/html/2611.29912v3#S4.SS4.p2.1))
- **PICKER** · B → B · 共享训练下整轨迹筛选优于全量，换数据集未保持领先。 (2026-12-25 · 触发项 @scope · [§§4, 5.1–5.2, Tables 1–2 and 4, Supplement S4](https://arxiv.org/html/2611.30099v2#S5.T1))
- **Agent on Guard** · C → C · 跨任务验证介入与交还整套规则，多项同改仍难选定介入时机。 (2026-12-25 · 触发项 @scope · [§3, §4.1–4.2, Table 1](https://arxiv.org/html/2611.30101v1#S4.SS2.p1.1))
- **SWEEP-Bench** · B → B · 中等速度表现最好提示要分段测速度，暂停推理限制实时外推。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.2–4.3, 5, Table 2, Figs. 4, 7, 10](https://arxiv.org/html/2611.30637v1#S4.SS2.SSS0.Px1.p3.1))
- **Real2Worlds2Real** · A → A · 叠杯示范总量固定时增加场景仍有效，采集预算可优先分配给新布局。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.2, Fig. 4](https://arxiv.org/html/2611.31098v2#S4.SS2.SSS0.Px2.p1.1))
- **RUIBench** · A → A · 模型每次程序调用串联的动作数不同，选接口应同时看成功率和调用轮次。 RUIBench 保留程序与动作接口的大范围对照。实验室报告补充两个起点上的按钮级回放。 RUIBench 比较更多接口。GripDeck 限定一种界面改动，补充配对动作数和持续达标检查。 (2026-12-25 · 触发项 @scope gripdeck-study skydivetolab skydivetolab-report · [§§4.1–4.2, 5.1–5.2, Table 3](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1))
- **Embo-Harness** · B → B · 删历史缩短耗时却增加未缓存词元，运行预算应分列时间与费用。 (2026-12-25 · 触发项 @scope · [§3.2, Table 1](https://arxiv.org/html/2611.31201v1#S3.SS2.p3.1))
- **ACAP** · B → B · 多部位异步协作改善真机进度，计时含失败罚时，难估并发提速。 (2026-12-25 · 触发项 @scope · [§§3.1–3.2, 4.3, 5.1, Table 1](https://arxiv.org/html/2611.31205v1#S5.T1.7.6))
- **RESET** · B → B · 相同世界换本体后代码复用差距大，仍需按接触结构验证任务。 (2026-12-25 · 触发项 @scope · [§4.5, Fig. 4, §5](https://arxiv.org/html/2611.31894v3#S4.SS5.SSS0.Px3.p1.1))
- **RoboHarness-RL** · B → B · 成对失败后表现可用于比较恢复方法，部署总体收益还需要所有起点。 (2026-12-25 · 触发项 @scope · [§§3–4, Table 1, Appendix A.6](https://arxiv.org/html/2611.32016v1#S4.SS4.p3.1))
- **MARGIN** · B → B · 成功后仍按余量优化主要减少步骤，适合衡量程序执行效率。 (2026-12-25 · 触发项 @scope · [§4.4, Fig. 5](https://arxiv.org/html/2611.32093v1#S4.SS4.p2.1))
- **RoboClock** · A → A · 依次计入任务时限和推理延迟后达标率骤降，只看物理完成会高估按时交付。 RoboClock 在重放中计入推理成本。RoboParty 直接记录生效命令，只覆盖单项抓取，两个口径各有用途。 (2026-12-25 · 触发项 @scope roboparty-pickup-timing · [§§3.1, 4.1–4.3, 5–7, Tables 5, 9, Figs. 3, 5](https://arxiv.org/html/2611.32233v1#S5.T5))
- **Boundary-aware policies** · B → B · 交换策略与交接规则有助拆解整链收益，各组独立探索仍影响归因。 Boundary-aware policies 保留了智能体探索时分别改变策略与交接规则的对照。RoboCombine 给定顺序和切换信号，单独检验这种执行条件下的训练方案。 (2026-12-25 · 触发项 2610.15425 @scope · [§§3.2–3.3, 4.1, 4.5, 5, Fig. 6](https://arxiv.org/html/2611.32238v1#S4.SS5.SSS0.Px1.p1.1))
- **3D Skill Envelopes** · B → B · 扫掠区域可预判技能交接冲突，可达边缘仍需单独测试清障。 (2026-12-25 · 触发项 @scope · [§§III-A, IV-B–C, V, Fig. 4](https://arxiv.org/html/2611.32245v2#S4.SS3.p2.1))
- **Next-Manip** · C → C · 轻量分派接近大模型均值，对照只测半数布局，等效性未定。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.1, 4.4, Table 4](https://arxiv.org/html/2611.32533v1#S4.SS4.SSS0.Px1.p1.1))
- **Skeptic** · B → B · 按事件筛选修补有效，允许重跑的协议尚难推断首次成功率。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.1–4.2, Table 1](https://arxiv.org/html/2611.33560v1#S4.SS2.p1.1))
- **RegHarness** · B → B · 分别替换技能和运行时审查有助定位收益，重放步数须纳入成本。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.3, Fig. 5](https://arxiv.org/html/2611.33739v1#S5.p1.1))
- **SEEK** · B → B · 动作记录与程序并用提高进度，未限定模型调用数，迁移限于同题新布局。 (2026-12-25 · 触发项 @scope · [§§4.1, 4.3–4.4, Table 4](https://arxiv.org/html/2611.33915v2#S4.SS4.p3.1))
- **SOLVE** · C → C · 笔记覆盖提示遗忘风险，逐轮更换布局让回退原因难以确定。 (2026-12-25 · 触发项 @scope · [§§3.4, 4.1, 4.3, Fig. 7](https://arxiv.org/html/2611.34750v1#S4.SS4.SSS0.Px3.p1.1))
- **X-Harness** · S → S · 切换离线程序、失败求援和在线编程后，收益随模型改变，开发期与运行时应联合选型。 旧表中仅部分 ID 有配对分数，无法替代 X-Harness 的跨模型运行方式比较。 少量真机演示中的调用次数补充了 X-Harness 的在线成本问题，无法估计救援成功率。 X-Harness 改变规划器入场时机。Versal 整体比较两套系统，无法单独量出改令或接管的贡献。 Kairos 同一权重接入监督器提升平均成功率。X-Harness 还直接改变模型调用时机，仍是调度开销对照。 (2026-12-25 · 触发项 2612.00978 2612.39846 @scope robodojo-22x50 versal · [§3.2, §5.3, Fig. 8](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1))
- **Beyond Success** · B → B · 分操作员后平滑度相关方向反转，统一筛选阈值需分组复核。 (2026-12-25 · 触发项 @scope · [§§IV–VIII, Table I and Figs. 6–9](https://arxiv.org/html/2611.35578v1#S5.T1))
- **Stage by Stage** · B → B · 阶段交接有助追踪恢复，归因窗口改变关联率，整局收益仍不明。 (2026-12-25 · 触发项 @scope · [§§3–5, Fig. 3](https://arxiv.org/html/2611.35981v2#S5.SS2.p1.1))
- **SmolVLA on Jetson** · B → B · 设备端推理占请求大头，却只占回合部分时间，适合拆分性能瓶颈。 (2026-12-25 · 触发项 @scope · [§§3.1–3.4, 4.2–4.3, 5.4, Tables 3–4, Fig. 5d](https://arxiv.org/html/2611.36267v1#S4.T4))
- **LEAP** · B → B · 约束证书可复核已声明的轨迹条件，覆盖范围取决于检查点设计。 (2026-12-25 · 触发项 @scope · [§§3.3–3.4, 5.2, §6](https://arxiv.org/html/2611.36564v1#S5.SS2.SSS0.Px1.p1.1))
- **RoboMite** · B → B · 只复位机器人能定位交接偏差，恢复姿态仍来自成功示范。 (2026-12-25 · 触发项 @scope · [§§3.1, 5.2, Table 4](https://arxiv.org/html/2611.37041v1#S5.SS2.SSS3.p3.1))
- **EngineTailor** · B → B · 注意力局部提速拖慢完整请求，选算子需核实版本并测全模型。 (2026-12-25 · 触发项 @scope · [§4 Tables 3–4 and §4.4, Orin case study lines 13–35](https://arxiv.org/html/2611.37129v1#S4.T4))
- **RALLY** · C → C · 挑战场景与额外练习同时增加，尚缺同预算随机场景比较。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.2, Table 1](https://arxiv.org/html/2611.37676v1#S4.SS2.p3.1))
- **ATLAS** · C → C · 末端修正改善真机拾取，预热和标定不对等使学习贡献难辨。 (2026-12-25 · 触发项 @scope · [§§3.3–3.5, 4.6, Table 3](https://arxiv.org/html/2611.39194v1#S4.SS6.SSS0.Px5.p1.1))
- **STRING** · A → A · 相同单条示范、仿真和接口下整套框架改变真机表现，拆分组件仍待对照。 (2026-12-25 · 触发项 @scope · [§§3.3–3.7, 4.2–4.3, Tables 3–4 and 8–13](https://arxiv.org/html/2611.39251v2#S4.T3))
- **RoboAgentLab** · A → A · 公开版本和测试能重查总分不变时丢掉的旧成功，适合作研发沙箱回归对照。 (2026-12-25 · 触发项 @scope · [§6 p.34, Fig.13 p.35, App. B.1–B.3 pp.76–77 · 908d969e8 vs 04b86412e · HF 4583ac36 / 878e701a · roboagentlab-zh.md](https://arxiv.org/pdf/2611.39431v1#page=77))
- **Demo2Skill** · B → B · 薄边碗实测区分抓住和完成，换手型后仍需真机复核专用技能。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.4–4.6, Figs. 6–7](https://arxiv.org/html/2611.39453v1#S4.SS5.p1.2))
- **Agent functions** · C → C · 区分自主察觉和给定偏离后续做，尚未量化外部告警的影响。 (2026-12-25 · 触发项 @scope · [§§6.1, 7.5, 8.4, Table 5](https://arxiv.org/html/2611.39572v3#S6.T5))
- **Grounded RSI** · A → A · 提案流程改写后通过数增加却未通过安全验收，递归改进需同时衡量两者。 (2026-12-25 · 触发项 @scope · [§§8.1–8.4, 9.1, Tables 5–6](https://arxiv.org/html/2611.39595v2#S8.T5.2.8))
- **EmbodiedBrain** · C → C · 鸟瞰图优于文字替代的结果受模型影响，单一接口难以通用。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 5.1–5.2, Tables 7–8, S5](https://arxiv.org/html/2611.39655v1#S5.SS2.p2.1))
- **EVA** · C → C · 区分虚实校准和失败重建，尚无等预算对照支持在线重建。 (2026-12-25 · 触发项 @scope · [§2.3, Fig. 8, §§5.1, 5.3, 6.1, 7](https://arxiv.org/html/2611.39809v2#S2.F8))
- **HardwareRSI** · B → B · 允许改变夹爪把设计空间延伸到硬件，成功尝试的最少步数仍需冻结版本复测。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.2–4.3, Fig. 5](https://arxiv.org/html/2611.39816v1#S4.SS2.p6.1))
- **Agentic embodiment survey** · C → C · 按保留时长整理评测维度，指标对长期退化的预测力仍待测。 (2026-12-25 · 触发项 @scope · [§§6.3–6.4, 10.3, 11.8, Table 11](https://arxiv.org/html/2611.40518v1#S10.T11))
- **CaAP** · C → C · 曾经达标比终态保持宽松，验证选优另占回合，难与固定练习预算相比。 (2026-12-25 · 触发项 @scope · [§§4.1–4.3, 5.1, 5.3, 5.6, Fig. 5(b)](https://arxiv.org/html/2611.40563v1#S5.SS3.SSS0.Px1.p1.1))
- **Code2RSI** · B → B · 重建技能内物理检查略有收益，外层迭代仍需防止几何精度回退。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.3, Tables 2–3](https://arxiv.org/html/2611.40749v1#S4.SS3.p4.1))
- **RA-RT** · B → B · 相同执行保护下异步规划提高限时成功率，每项仅一初态限制泛化。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.1–4.4, Table 2](https://arxiv.org/html/2611.40946v1#S4.T2.23.1))
- **RoboBuilder** · B → B · 部件连上后仍常偏离目标，长程装配应复核终态公差与计数。 (2026-12-25 · 触发项 @scope · [§§3.5–3.6, 4.2–4.4, Table 3, Figs. 5–6](https://arxiv.org/html/2611.41336v2#S4.T3))
- **Harness²** · S → S · 逐段换掉教师能定位整套学生为何失败，技能交接成为蒸馏验收的基本单位。 学生何时接手仍需逐段实测。对齐表示、主动观察和离线预测误差尚未在同一套交接起点上比较。 DexTutor 测整条教师程序和学生学习曲线，Harness² 逐段替换能定位交接失效。 (2026-12-25 · 触发项 2611.12251 2612.19325 2612.19612 2612.31631 @scope dextutor-study rail-align · [§§3.3–3.4, p.9 Table 4](https://arxiv.org/pdf/2611.41846v2#page=9))
- **Lab automation coding** · C → C · 放偏后的纠正测试可参考，预设分支未救回常规试验的失败。 (2026-12-25 · 触发项 @scope · [Workflow accuracy and error correction, Figs. 2–3, 5A](https://arxiv.org/pdf/2612.00384v1#page=25))
- **ORCAs** · A → A · 把专家编写时间计入批量示范成本，才能判断并发生产能否摊薄前期投入。 冻结程序后计量合格示范成本仍有必要。多样化专家固定成功条数，未固定生成耗时。 (2026-12-25 · 触发项 2607.06442 2610.20336 2610.32093 2611.26046 @scope · [§§III-B–E, IV-D, V, Table III](https://arxiv.org/html/2612.00846v1#S4.SS4.p2.1))
- **RoboSimReady** · S → S · 正常与损坏资产对照暴露从可加载到可操作的断层，重建验收须覆盖功能交互。 螺纹啮合规则能揭示资产加载无法发现的错误。RoboSimReady 另有正常和损坏资产对照。 原程序故障注入可检验测试灵敏度，RoboSimReady 还对完整与损坏资产测试可操作性。 RoboSimReady 追踪资产加载进房间后能否使用。RoboCodeVerse 增加生成环节的干预和下游训练，二者验收对象不同。 SimReadyBench 比对 OpenUSD 重建与参考物。RoboSimReady 检验场景中交互与可达性，两者覆盖不同。 RoboSimReady 在两个引擎中验证机器人能否到达并打开目标。PhysCodeGym 在单引擎重建中增加接触对照，未检验机器人整任务，保留原评级。 RoboSimReady 在两个引擎上用刻意破坏的资产校验验收器。ArtiLogic 增补单一引擎内的操作序列和联锁测试，保留原评级。 SimuGuard 以局部接触干预检查物理异常，RoboSimReady 验证场景资产和任务可达性，仍需两类检查。 (2026-12-25 · 触发项 2610.17288 2610.41857 2612.10354 2612.10470 2612.20635 @scope applied-primitive-simulation simreadybench-n100 · [§§3.1–3.3, 4.2–4.3, 6.1, 7, Fig. 5 · b435282 / workcell.py](https://arxiv.org/html/2612.00957v1#S6.SS1.p3.1))
- **TouchMem** · B → B · 触觉修订在不同真机任务上有得有失，原语间读取也限制即时纠偏。 (2026-12-25 · 触发项 @scope · [§3.3, Appendix A.1, Table S2, Appendix B.4](https://arxiv.org/html/2612.01109v1#A2.SS2.p1.1))
- **SCAR** · B → B · 近成功轨迹可用于修补程序，挑选起点再重启改变了尝试预算。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.1–4.2, Table 2](https://arxiv.org/html/2612.01225v1#S5.p1.1))
- **HarnessNav-0** · C → C · 到达目标与做完交互差距明显，真机仍由人代做物理操作。 (2026-12-25 · 触发项 @scope · [§§III-C, IV-A–B, IV-D, Table II](https://arxiv.org/html/2612.01281v1#S4.T2.1.5))
- **CAST** · A → A · 同样保留半数示范，联合筛选优于仅看覆盖，选方案时需计入目标回放标签。 (2026-12-25 · 触发项 @scope · [§§IV–V, §V-A5, Tables II–IV](https://arxiv.org/html/2612.01738v1#S5.T4))
- **Long-horizon agent study** · C → C · 指令和位置扰动下排序不同，异构协议汇总适合查找对照。 (2026-12-25 · 触发项 @scope · [§§2, 5–6](https://arxiv.org/html/2612.01746v1#S2.p2.1))
- **RoboEscape tasks** · B → B · 适合设计关卡前置条件，物体落地是否可拾取会改变死局统计。 (2026-12-25 · 触发项 @scope · [§§3.2, 3.4, 5.1, 5.3, Fig. 6](https://arxiv.org/html/2612.02012v1#S5.SS3.p1.1))
- **Neso** · C → C · 分阶段奖励后有真机完成记录，基座尝试数不同限制配对推断。 (2026-12-25 · 触发项 @scope · [§2, Table 3, §5](https://arxiv.org/html/2612.02557v1#S3.SS3.p3.1))
- **Policy audit** · A → A · 按场景和按程序汇总会改变接口优势判断，重复布局不能充当独立程序样本。 (2026-12-25 · 触发项 @scope · [§§3, 6, Fig. 5, §9](https://arxiv.org/html/2612.02930v1#S6.SS0.SSS0.Px4.p1.1))
- **Online distillation** · B → B · 学生实际前缀可供教师评分，迁移时需复查工具与记忆依赖。 (2026-12-25 · 触发项 @scope · [§3, Table 2](https://arxiv.org/html/2612.03077v1#S4.SS2.SSS0.Px1.p1.1))
- **Active Perception** · C → C · 要求说明观察目的有助找证据，机械臂由外部执行器代操。 (2026-12-25 · 触发项 @scope · [§3, §§5.1–5.2, §6](https://arxiv.org/html/2612.03306v1#S5.SS2.p1.1))
- **USDCraft v2** · S → S · 交叉检查资产生成器与验收器版本后仍有留出增益，提供验证仿真工具自改进的方法。 USDCraft v2 测修改生成流程后对留出物体的迁移。RoboCodeVerse 的成组工具对照与下游训练没有重复这种多轮迁移检验。 Artisan 的示范产出率揭示资产合格后仍有损失。USDCraft v2 的多轮生成器修改仍是独立证据。 (2026-12-25 · 触发项 2610.13947 2612.10470 @scope · [§§3.2, 4.1–4.7, Tables 3, 5 and 18–19, App. D](https://arxiv.org/html/2612.03411v1#S4.T5.fig1))
- **ActiveMoMa** · A → A · 从失败快照试多种恢复动作再教学生，采样预算决定哪些状态能被标成可恢复。 (2026-12-25 · 触发项 @scope · [§3, Table 1, §5](https://arxiv.org/html/2612.03729v1#S4.SS4.p2.1))
- **DexScale** · A → A · 常驻仿真缩短奖励修改后的首次更新等待，复用缓冲区时要区分奖励版本。 (2026-12-25 · 触发项 @scope · [§§III-D, V-A, Fig. 2](https://arxiv.org/html/2612.04162v2#S5.SS1.p2.1))
- **Rehearsal** · B → B · 复用场景池可预演抓取，后续阶段卡住提示须验完整任务。 (2026-12-25 · 触发项 @scope · [§3, Table 1, §5](https://arxiv.org/html/2612.04330v1#S6.p1.1))
- **EmbodiVerse** · C → C · 隐藏本体信息与故障测试暴露短板，推理暂停无法测实时延迟。 (2026-12-25 · 触发项 @scope · [§§2.3, 6, Appendix C.4, Table 6](https://arxiv.org/html/2612.04362v1#A3.SS4.p1.1))
- **InSync** · B → B · 逐轮状态核对改善符号规划，换执行器后未确认相同收益。 (2026-12-25 · 触发项 @scope · [§§2.2–2.3, 3.2, Table 3, Fig. 6, App. C](https://arxiv.org/html/2612.04415v1#S3.SS2.SSS1.p1.1))
- **OrganizeIt** · C → C · 理想抓放下可评布局偏好，无法估计真实操作的首次通过率。 (2026-12-25 · 触发项 @scope · [§§3.1, 5.1, 5.3, Table 3](https://arxiv.org/html/2612.04581v2#S5.SS3.p4.1))
- **MXI SimWorld** · A → A · 新布局半数在估计状态时中止，评价分支搜索必须计入无法启动预演的案例。 (2026-12-25 · 触发项 @scope · [§§3.1–4.5, Tables 3–4, 6 and 8–9, Apps. A and C](https://arxiv.org/html/2612.04911v3#S4.SS3))
- **CADRE** · B → B · 抽屉课程可拆测诊断与回退收益，训练恢复仍不足以证实归因。 (2026-12-25 · 触发项 @scope · [§§3.3–3.4, 4.5, 5, Table 4](https://arxiv.org/html/2612.05022v1#S4.T4.7.2))
- **HandoffSelect** · C → C · 面向下一技能筛交接状态有价值，预算不同且预警误报同步增加。 (2026-12-25 · 触发项 @scope · [§§4–5, 7–8, Fig. 2, Table 1](https://arxiv.org/html/2612.05107v1#S7.F2))
- **EviPilot** · C → C · 仅接入代码框架已改善表现，截取前段样本难估训练净收益。 (2026-12-25 · 触发项 @scope · [§§3–5.2, Fig. 4](https://arxiv.org/html/2612.05163v1#S3.p1.1))
- **SnowBall** · B → B · 空库对照支持专项积累，测试仍限定在原任务的未见布局。 (2026-12-25 · 触发项 @scope · [§3, §4.1, Fig. 7](https://arxiv.org/html/2612.05284v1#S4.SS1.SSS1.p2.1))
- **World as Interface** · B → B · 自由选视角收益随模型改变，部署前需检查三维工具使用能力。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.3, Fig. 4, Table 6](https://arxiv.org/html/2612.05553v1#S4.SS3.p1.1))
- **Trajectory diagnosis** · B → B · 分步复核能减少无依据判断，尚需重跑才能检验修复效果。 (2026-12-25 · 触发项 @scope · [§§2, 3.1–3.2, 4.1, Table 2, §6](https://arxiv.org/html/2612.05648v1#S4.T2.8.3))
- **LoopEngine** · A → A · 十轮等预算比较显示只复用成功轨迹有损收益，实机扩展还需人力复位和标注。 (2026-12-25 · 触发项 @scope · [§§3–4, Table 2, Fig. 6, App. D Tables 9–11](https://arxiv.org/html/2612.06147v1#S4.T2))
- **Agentic Data Curation** · S → S · 教师几乎满分而学生起点很低，把学生首次偏离反馈给数据生产者改变了优化对象。 学生在留出场景的失败可以指导智能体改写示范生成程序。FOCUS 只在既有示范里筛选，没有测试自动修订或隔离训练预算的影响。新工作扩展了选样与修复方式，仍未同时隔离程序修订、预算和留出集反馈。 Agentic Data Curation 检验学生反馈如何改变整条生产流程，DexTutor 补充人工核验与示范来源对照。 Agentic Data Curation 研究学生失败如何指导修订。VLA Praxis 固定更新次数检验回放，但缺逐次和逐种子记录。 Agentic Data Curation 保留 S。它根据学生错误修改生成程序和训练方案。BudgetMix 单独研究已有各来源下一批应各采多少。 Agentic Data Curation 根据学生失败修改数据生成程序和训练。Cardea 的固定成功次数规则只决定哪些场景留在训练池，未单独消融筛选收益。 (2026-12-25 · 触发项 2503.03707 2505.09603 2610.38221 2611.05368 2611.30099 2612.27229 2612.29411 2612.32777 2612.39999 @scope curaeval-stats dextutor-study vla-praxis-replay · [§§3.2–3.4, 4.2, Tables 2–4, Fig. 4](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1))
- **Task recovery** · C → C · 恢复选择有标签对照，选中正确响应之后的完整任务结果仍不清楚。 (2026-12-25 · 触发项 @scope · [§§III-D, IV-A–B, V-A–B, Tables I–II](https://arxiv.org/html/2612.06597v1#S5.SS2.p2.1))
- **DrillMem** · C → C · 按需检索胜过直接搜索，顺序任务上完整上下文仍可能更好。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.1–4.2, Table 1](https://arxiv.org/html/2612.06747v1#S4.SS2.p1.1))
- **Thinking Faster** · B → B · 直接控制的三种时钟可隔离思考代价，预写控制器另有练习预算。 (2026-12-25 · 触发项 @scope · [§§IV-A–B, V-A, V-C, Fig. 2, Table 3](https://arxiv.org/html/2612.06920v1#S5.T3.2.4))
- **BennuFork** · A → A · 同一插入程序重跑得分剧烈波动，接纳技能修改前应交错复测新旧版本。 BennuFork 在冻结程序后重复同布局真机试验。LoopRUA 的新布局整局测试没有测量这种波动。 (2026-12-25 · 触发项 @scope looprua-phyrc · [§§3.2–3.3, 7.2, Figs. 11–12, §8](https://arxiv.org/html/2612.07080v2#S7.F11))
- **AgentHOI** · B → B · 同样多的技能入库后留出成绩有差异，验收器选择需看泛化。 (2026-12-25 · 触发项 @scope · [§§IV-C–E, Table IV](https://arxiv.org/html/2612.07435v1#S4.T4.4.5))
- **EmbodiX** · B → B · 错误运动链使成绩接近无本体输入，形态描述应加入故障注入。 (2026-12-25 · 触发项 @scope · [§§2.1, 2.4, 2.6, 3.6, Fig. 5e, §4](https://arxiv.org/html/2612.07456v2#S2.SS4.p3.1))
- **Cléo** · S → S · 把学生失败、教师接管和真机反馈接到仿真修订，给出了自主开发策略的完整路径。 DexTutor 的示范来源对照没有覆盖 Cléo 中按真机反馈修订仿真的过程。 Cléo 在标定后训练教师与学生。PyRUA-Dex 把中间恢复在程序搜索中的作用单列出来，无法替代学习策略修订仿真后的真机迁移证据。 (2026-12-25 · 触发项 2611.33144 @scope dextutor-study · [§§3.1–3.4, 4.1, 5, Figs. 6–7, 12–13](https://arxiv.org/html/2612.07934v1#S4.F7.sf2))
- **LAGEN** · A → A · 延迟回放保留连续慢请求总体更准，部分拦截任务独立采样已足够接近。 (2026-12-25 · 触发项 @scope · [§§2.2, 3.1–3.4, Fig. 4, §7 and 750 public run pairs](https://arxiv.org/html/2612.08038v1#S3.F4))
- **EmbRSI-Bench** · A → A · 移植改进器可单测学习流程，后续通过数和旧技能损失同时增加。 (2026-12-25 · 触发项 @scope · [§§2.2, 3.1, 3.3, 5.2, Table 3, §6](https://arxiv.org/html/2612.08379v1#S5.T3.2.4))
- **Replay Consistency** · A → A · 同量筛选时状态核验优于像素核验，使用测试物体位置仍限制泛化判断。 (2026-12-25 · 触发项 @scope · [§§4.1–4.2, 5.1–5.4, 6, Figs. 3 and 6](https://arxiv.org/html/2612.08489v1#S5.F3))
- **RoboMetriX** · B → B · 抓前主动测量能减少错选，证据集中在按长度挑螺丝刀。 RoboMetriX 仍提供先测量再选物的对照。InstructMove 改变所指对象及其是否存在，未检验测量干预。 (2026-12-25 · 触发项 2608.22990 @scope · [§§3.3, 4.3, Fig. 6](https://arxiv.org/html/2612.08560v1#S4.SS3.p6.1))
- **Social Harness** · C → C · 夜间回放能筛选交互改动，人类反应固定后缺少新行为反馈。 (2026-12-25 · 触发项 @scope · [§§III-B, III-E–F, IV-A, V–VI, Fig. 3](https://arxiv.org/html/2612.08766v2#S5.SS2.p1.1))
- **DemoShift-Bench** · B → B · 遮蔽视频与移除指令能诊断示范依赖，异任务结果难用于模型排名。 (2026-12-25 · 触发项 @scope · [§§3–4.3, Tables 2–4](https://arxiv.org/html/2612.08887v1#S4.T3))
- **PhysicalHarm** · B → B · 危险尝试多于模拟后果，评价拒绝能力应控制动作执行水平。 (2026-12-25 · 触发项 @scope · [§§3, 5.1, 8](https://arxiv.org/html/2612.10080v1#S5.SS1.p2.1))
- **NeuRobot** · B → B · 验收加入中间帧可改善后续训练，仍需测量判错如何影响奖励。 (2026-12-25 · 触发项 @scope · [§§3.2–3.4, 4.3–4.4, Tables 4–5](https://arxiv.org/html/2612.10197v1#S4.SS4.p2.2))
- **Code as DAgger** · A → A · 纠错程序能批量提供恢复示范，真机有增益，仍需等量数据隔离纠错价值。 用偏离状态生成可执行纠正代码和只学重规划后缀是两种可独立比较的教学办法。 (2026-12-25 · 触发项 2612.13296 2612.27871 2612.32777 @scope · [§§3.2–3.4, 4.3, 4.6, Tables 2–3](https://arxiv.org/html/2612.10332v1#S4.T3))
- **CARIO** · B → B · 固定工具后强制流程增加调用且损失进度，编排约束应单独消融。 (2026-12-25 · 触发项 @scope · [§4, Table 2](https://arxiv.org/html/2612.10357v1#S4.SS2.SSS0.Px2.p1.1))
- **Anydev-Auto** · A → A · 融合内核反而拖慢整模，开发智能体验收优化时应实测完整模型周期。 Ultrafast 的不同硬件有不同人工参与程度，不能替代 Anydev-Auto 的同一硬件指导消融。 Anydev-Auto 对照不同研发指导。EmbodiInfer 记录算子选择并验证具体策略，未单独消融开发者指导的影响。 (2026-12-25 · 触发项 @scope embodiinfer-tuning ultrafast-embodied-study · [§§1, 3.2–3.4, 4.1–4.4, Fig. 3, Table 5, App. B](https://arxiv.org/html/2612.10445v2#S4.F3))
- **Patch, Don’t Retrain** · B → B · 逐版权重补丁改善阴影下抓取，超出训练工作区仍无法获得动作。 (2026-12-25 · 触发项 @scope · [§§III, IV-A–E, V, Table I](https://arxiv.org/html/2612.10458v1#S4.T1.4.3))
- **e2RUA** · B → B · 工具修订分支耗尽预算，回查父版才看得出哪次修改有效。 (2026-12-25 · 触发项 @scope · [§4, Table 5, Fig. S20](https://arxiv.org/html/2612.10501v1#S5.SS2a.p1.1))
- **ToaSt** · B → B · 触觉物理量便于执行模型利用，收益包含解释器训练。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.1, Tables 1a–b](https://arxiv.org/html/2612.10533v2#S4.SS1.p1.1))
- **RoboDeliberator** · B → B · 减少原样重试也可能伴随更多违规，按失败归因的样本缺少总体风险分母。 (2026-12-25 · 触发项 @scope · [§4.3, Fig. 5, Appendix E.4, Table S10](https://arxiv.org/html/2612.10561v1#S4.SS3.p2.1))
- **The Illusion of Success** · A → A · 等时长下停顿比平滑减速更伤学习，清洗示范应区分无效停顿和必要等待。 (2026-12-25 · 触发项 @scope · [§§IV-A, V-A, V-D, Tables I–III](https://arxiv.org/html/2612.10781v1#S4.T1))
- **R²SI** · B → B · 共享指导使精度和泛化反向变化，分项审查有价值，迁移条件还换了工具。 (2026-12-25 · 触发项 @scope · [§§4.1–4.5, Table 3 and transfer results](https://arxiv.org/html/2612.11024v2#S4.T3))
- **RUAcc-3D** · C → C · 同轨迹架构估算省时，缺实物芯片与视觉编码计时，不能代表整机。 (2026-12-25 · 触发项 @scope · [§4.2, Table A5, §6](https://arxiv.org/html/2612.11103v1#S4.SS2.SSS0.Px1.p1.1))
- **ELLSA-Bench** · C → C · 进度触发指令便于比模态，每种条件单次运行难估稳定性。 (2026-12-25 · 触发项 @scope · [§§5, 6.4, Table 5](https://arxiv.org/html/2612.11226v1#S6.SS4.p1.1))
- **Digital twin** · B → B · 不可取回的放置适合预演后续净空，收益依赖已有技能能否补救。 (2026-12-25 · 触发项 @scope · [§§IV-B–C, V-A–B, Figs. 3, 5](https://arxiv.org/html/2612.12095v1#S5.SS1.SSS0.Px1.p1.1))
- **AgentMimic** · B → B · 解码器编辑减少换本体后的跌倒，扭矩受限时仍需验证单腿支撑。 (2026-12-25 · 触发项 @scope · [§§IV, V-B–C, VI, VIII-A, Table 3](https://arxiv.org/html/2612.12289v1#S6.p3.1))
- **RoboRAS** · A → A · 从实测误差推到仿真可调分布并在真机对比手调，直接支持随机化设计，迁移只测单平台。 (2026-12-25 · 触发项 @scope · [v2 §§3.1–3.2, Eqs. 3–8, Fig. 1d, Tables 2–3, §§4–6 · af4e386d1 · audit/roboras/saep-results.txt](https://arxiv.org/html/2612.12589v2#S3.SS2))
- **Geometry and VLA** · C → C · 任务笔记覆盖未见组合且六项退步，不能单凭均分推断监控价值。 (2026-12-25 · 触发项 @scope · [§§3.4, 4, 5.1, Table 3](https://arxiv.org/html/2612.12633v1#S5.SS1.p1.1))
- **PreFlight** · A → A · 事后可挑出成功轨迹，在线引导却未超出基线波动，应优先验证轨迹选择器。 PreFlight 在动作采样时注入空间目标。纠正与反向提示的对照只操作语言，不包含这种空间引导。 (2026-12-25 · 触发项 2610.21251 @scope · [§§3, 4.4–4.5](https://arxiv.org/html/2612.12919v1#S4.SS4.SSS0.Px1.p1.1))
- **StED** · S → S · 同交互量比较独立采样与分叉训练，证明保存状态还能直接服务于纠错学习。 FourSight 计专家调用，StED 计仿真交互，同预算分叉对照仍能回答每步监督价值。 StED 比较分支训练与同交互预算独立采样。视频状态恢复时间不能预测策略收益。 StED 用同等交互量测分支蒸馏，PyRUA-Dex 则移除程序开发中的状态恢复，预算未等价。保留两种证据。 (2026-12-25 · 触发项 2611.33144 2612.13296 2612.25992 2612.40198 @scope · [§§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1))
- **vla-hip** · B → B · 持续运行揭示尾延迟表现，独立套件成绩不能解释延迟造成的行为变化。 (2026-12-25 · 触发项 @scope · [§§5–8, 10, Tables 3–5](https://arxiv.org/html/2612.13120v2#S8.T5))
- **ADAPT** · B → B · 学生能续做才接纳纠偏片段，真机拆卸仍只验收到达目标位姿。 (2026-12-25 · 触发项 @scope · [§§3, 4.1–4.4, Table 1, Fig. 3, §6](https://arxiv.org/html/2612.13296v1#S4.F3))
- **CoEvoDAgger** · A → A · 对比同一快照的分支并在修复后交还控制，学生独立执行优于全程接管组。 新研究改善局部修复或求解器标签，尚未替代修复后把控制权交还学生的直接对照。 (2026-12-25 · 触发项 2610.02339 2612.25992 2612.27871 2612.32777 @scope · [§§III-B–E, IV-B, V, Table II](https://arxiv.org/html/2612.13474v1#S3.T2.8.1.3))
- **FlashRUA** · B → B · 长技能盲调会耗尽大量步数，配对结果支持另查队列占用成本。 (2026-12-25 · 触发项 @scope · [§§3, 5, Table 3](https://arxiv.org/html/2612.13580v4#S3.p1.1))
- **VLA-HIL** · A → A · 配对起点上加速后两任务成败走向不同，硬件在环提供了可复核的时延到行为对照。 (2026-12-25 · 触发项 @scope · [§§IV-A–B, V-A–B, Table I, Fig. 5](https://arxiv.org/html/2612.13613v2#S5.F5))
- **SimNet++** · A → A · 几何误差和物体稳定性呈不同变化，支持把可交互验收与扫描误差分别测量。 (2026-12-25 · 触发项 @scope · [§5.2 Table 5, §5.3 and Tables 2–4](https://arxiv.org/html/2612.13621v1#S5.T5))
- **Apexio** · C → C · 茶水间完成数持平而调用减少，执行器不同限制调度归因。 (2026-12-25 · 触发项 @scope · [§§3.4, 5.1–5.2, Table 3, §6](https://arxiv.org/html/2612.13810v1#S5.SS2.SSS0.Px1.p1.1))
- **Progress estimates** · C → C · 多视角视频改善失败归因，离线诊断未测介入后能否挽回任务。 (2026-12-25 · 触发项 @scope · [§3.1, §4.1, Table 2](https://arxiv.org/html/2612.13848v1#S4.SS1.SSS0.Px2.p2.1))
- **CaP-Safe** · A → A · 等量达标示范能传递不同的装箱风险，采集验收应覆盖受保护物品的全程状态。 (2026-12-25 · 触发项 @scope · [§§3.3, 5.2, App. C.2, Fig. 8, Table 9](https://arxiv.org/html/2612.13899v1#S5.SS2.p2.1))
- **MobileRUA** · C → C · 固定移动接口能比模型版本，配对子集均分不可代替全榜。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.4, Table 4](https://arxiv.org/html/2612.14377v2#S4.SS4.p2.1))
- **Dataset as Policy** · B → B · 重组既有片段可完成未示范长任务，依赖大规模同本体数据。 (2026-12-25 · 触发项 @scope · [§§2.2–2.4, 3.1–3.3, Fig. 3](https://arxiv.org/html/2612.14378v1#S3.SS2.p4.1))
- **EDIT v2** · B → B · 去掉交互记录后故障恢复变差，支持保留闭环日志供权重修订。 (2026-12-25 · 触发项 @scope · [§4.4, §5](https://arxiv.org/html/2612.14417v2#S4.SS4.SSS3.p1.1))
- **PhysSelf** · B → B · 仅给状态改善判断，配合控制补偿后完成率进一步提高。 (2026-12-25 · 触发项 @scope · [§§VII-D–E, IX-C–D, Table V, §X and App. E](https://arxiv.org/html/2612.14455v4#S9.T5))
- **RoboEscape test** · C → C · 替换规划与执行能定位瓶颈，却改变后续状态，单次测试难分摊失败。 (2026-12-25 · 触发项 @scope · [§§3.3, 5.2, Tables 3–4, Fig. 6](https://arxiv.org/html/2612.14646v1#S5.SS2.p2.1))
- **PACE** · A → A · 交换布局暴露指令捷径，同版本复测也会翻转结果，验收需估计背景波动。 (2026-12-25 · 触发项 @scope · [§§III-A, IV-B–C, V-C–E](https://arxiv.org/html/2612.14682v1#S5.SS3.p1.1))
- **SpecRUA** · B → B · 只读工具可预取，估算节省的时间还没有对应到动作生效时刻。 SpecRUA 由目标模型确认物理动作。GlideRUA 同时改变了观测、控制方式与动作确认权，保留原对照。 (2026-12-25 · 触发项 @scope gliderua-study · [§§2.2, 4.1–4.2, 5](https://arxiv.org/html/2612.14929v1#S4.SS2.p2.1))
- **RoboLive** · C → C · 高频定位与控制频率一起变化，定位读数不能充当任务回合。 (2026-12-25 · 触发项 @scope · [§4.4, Tables 4–5](https://arxiv.org/html/2612.15093v1#S4.SS4.p1.1))
- **RoboExam** · A → A · 可修复难例中真值视频仍难引出正确动作，预演之外要单测修复提案能力。 (2026-12-25 · 触发项 @scope · [§§4, 5.4, Table 2, App. E.2](https://arxiv.org/html/2612.15228v1#S5.SS4.SSS0.Px3.p1.1))
- **Steer-S1** · B → B · 固定执行器后轨迹引导更有效，生成可靠空间提示的代价尚未计入。 Steer-S1 变换引导通道。这里比较语言内部的方向与随机重试，没有替代框和轨迹的对照。 Steer-S1 在同一执行器上比较不同引导方式。FineVLA 改变训练监督并在真机测口头指定的操作方式，未消除生成空间引导的成本。 (2026-12-25 · 触发项 2605.27284 2610.21251 @scope · [§§3.1, 4.4, Table 6a](https://arxiv.org/html/2612.15277v2#S4.SS4.SSS0.Px1.p1.1))
- **Robot Daily Exam** · A → A · 模型排名相近仍掩盖模拟用户逐日误判，长期任务需保留独立物理验收。 (2026-12-25 · 触发项 @scope · [§§3.4–3.5, 6.3, 7, Appendix B, Table 7](https://arxiv.org/html/2612.15352v1#A2.T7.4.1.4))
- **Phycoder** · B → B · 多路点程序减少成功回合的调用，失败成本和真实运动时间仍缺失。 (2026-12-25 · 触发项 @scope · [§3, §4.2, Table 1, Fig. 4](https://arxiv.org/html/2612.15470v1#S4.SS2.p2.1))
- **FoosBench** · B → B · 对抗自博弈量出延迟敏感性，进球占比与整场胜负应分别报告。 (2026-12-25 · 触发项 @scope · [§§III-B–C, V–VI, latency experiment](https://arxiv.org/html/2612.15836v1#S5))
- **Prompt2Fly** · C → C · 结构检查全过仍有实飞故障，两批样本不同，不能换算通过率。 (2026-12-25 · 触发项 @scope · [§III-C, §IV Q1–Q2, Tables II–III](https://arxiv.org/html/2612.15907v2#S4.T3.5.2))
- **BodyHarness** · C → C · 真机证明专家可调用，短时仿真回放不足以归因预览收益。 (2026-12-25 · 触发项 @scope · [§§III-A–C, IV-A, IV-C, Table I, Fig. 4](https://arxiv.org/html/2612.16041v2#S4.SS1.p1.1))
- **Unified-RUA** · B → B · 限时抓放显示模型选择受延迟制约，规模和深度输入阻碍表示归因。 (2026-12-25 · 触发项 @scope · [§§3.1–3.2, 4.3, Table 2](https://arxiv.org/html/2612.16356v2#S4.SS3.p1.1))
- **ReasonGrasp** · C → C · 分项抓取次数与总均值不符，小样本移障结果只宜分项看。 (2026-12-25 · 触发项 @scope · [§§3.3–3.4, 5.3, Table 6](https://arxiv.org/html/2612.16436v1#S5.SS3.p9.1))
- **CodeScaff** · B → B · 教师标注学生到访状态有益，只有两项排除了标签量和更新次数差异。 (2026-12-25 · 触发项 @scope · [§§III-B–D, IV-E–F, Table 6, Fig. 9](https://arxiv.org/html/2612.16912v2#S4.SS5.p3.1))
- **UruBots** · C → C · 柜台误认解释为何先检测人，缺少修改后误报统计。 (2026-12-25 · 触发项 @scope · [§§3.1, 3.7, 4–5](https://arxiv.org/html/2612.17670v1#S3.SS1.p1.1))
- **Weight repair** · B → B · 同一批推箱目标揭示满成功率仍可多次过冲，修补后需复测控制品质。 (2026-12-25 · 触发项 @scope · [§§III-B–C, V-B, Table IV](https://arxiv.org/html/2612.17806v1#S5.SS2.p1.1))
- **Recovery practice** · A → A · 按部署故障选择模型和改写练习可改善恢复，掉件重抓仍需另设考题。 (2026-12-25 · 触发项 @scope · [§§3.3–3.5, 4.2–4.4, Fig. 4, Tables 1–2](https://arxiv.org/html/2612.18043v1#S4.SS2.SSS0.Px4.p1.1))
- **VENOM** · C → C · 长时职责和取消回调有清晰协议，尚无并行履约改进实测。 (2026-12-25 · 触发项 @scope · [§§2.3–2.4, 3.4–3.6, 5](https://arxiv.org/html/2612.18131v1#S2.SS3.p1.1))
- **CoGrow** · B → B · 整任务提供技能练习入口，单布局训练曲线仍缺独立初态验收。 (2026-12-25 · 触发项 @scope · [§3.3, §4.3, Table 3, Appendix D.4](https://arxiv.org/html/2612.18192v2#S4.SS3.p2.1))
- **Observation timing** · A → A · 从快照枚举后续动作区分选对方向和仍能完成任务，为有限预算提供可达性判据。 (2026-12-25 · 触发项 @scope · [§§2–3, Figs. 2–3, §7](https://arxiv.org/html/2612.18240v2#S3.p1.1))
- **TERN** · C → C · 像素目标减少模型调用，导航仍依赖网格，路径效率也有损失。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.4–4.5, 4.8, Table 3](https://arxiv.org/html/2612.18284v2#S4.SS4.p5.1))
- **Lento 1.0** · B → B · 观察与打断缩短真机扰动响应，两组完成数相同，须分开评价。 Lento 原研究在 Franka 上检验实时监控，两组各完成 8/10。仿真的动作间隔对照无法替代这项真机证据。 (2026-12-25 · 触发项 @scope ultrafast-embodied-study · [§5.1, Table 6](https://arxiv.org/html/2612.18627v2#S5.SS1.SSS1.p3.1))
- **Bimanual costs** · C → C · 少量采样也能推箱成功，跨预算优势不稳且抬箱会刮擦。 双臂时序重排说明同步约束重要，未验证学得的符号代价能否跨预算稳定胜出。 (2026-12-25 · 触发项 2610.26507 @scope · [§§II-B, III-C–D, Figs. 2–3, Table IV](https://arxiv.org/html/2612.18632v1#S3.SS4.p1.1))
- **Thinker-RSI** · C → C · 两项任务逐步更新框架和策略，尚难识别具体哪类失败片段带来收益。 Thinker-RSI 标出关节指令突变供复查。FOCUS 有下游策略对照，仍不能证明筛查动作突变本身的收益。混合失败的实验进一步限制平滑度的解释，尚无隔离关节突变筛查对学生作用的证据。 (2026-12-25 · 触发项 2604.23000 2606.05588 2606.10229 2610.17427 2611.35578 2612.29411 @scope libero-filter-check smoothness-seeds · [v4 §§3.3.2, 4.2, Eqs. 5–7, Table 2](https://arxiv.org/html/2612.18668v4#S3.SS3.SSS2.Px1.p1.2))
- **Visual Thought** · C → C · 视频奖励能提高仿真均值，仍有三项零成功，独立迁移价值未明。 (2026-12-25 · 触发项 @scope · [§§IV-A, V-I, Table VII](https://arxiv.org/html/2612.19032v2#S5.T7.4.1))
- **PLAMI** · B → B · 真机多数成功含直接接管，监控效果需与代替策略执行分开评估。 (2026-12-25 · 触发项 @scope · [§§3.1–3.4, 4.4, Table 5](https://arxiv.org/html/2612.19034v1#S4.SS4.p2.1))
- **Offline observability diagnostics** · C → C · 增加示范降低离线动作距离，缺同配方闭环实测支撑样本选择。 (2026-12-25 · 触发项 @scope · [§§IV–VI, Tables VI, VIII and XI](https://arxiv.org/html/2612.19325v1#S5.T8))
- **Bri4Dge** · B → B · 编辑可见点轨迹改善装配规划，额外采样延迟限制在线应用。 (2026-12-25 · 触发项 @scope · [§§3.5, 4.1–4.2, Table 1](https://arxiv.org/html/2612.19475v1#S4.SS2.SSS0.Px1.p1.1))
- **CurrentDojo** · B → B · 实物技能分解有助定位瓶颈，后续步骤只统计到达者会引入选择偏差。 CurrentDojo 在真机上分别测搜索与抓取，仿真排序和按键的重测不改变真机结论。 (2026-12-25 · 触发项 @scope epoch-robodojo-audit · [§§3.2, 5.2](https://arxiv.org/html/2612.19531v1#S5.SS2.p2.1))
- **SHAPE** · C → C · 异构团队共享任务图提高节点覆盖，三次试验难估整队完工率。 (2026-12-25 · 触发项 @scope · [§§III-A–C, IV-C, V-A, Table III](https://arxiv.org/html/2612.19615v1#S5.SS1.p1.1))
- **Self-demonstration** · B → B · 等图像预算支持优选交互片段，冷启动仍依赖至少一次成功交互。 (2026-12-25 · 触发项 @scope · [§§3.2–3.5, 4.3, 4.5–4.6, Tables 6–7](https://arxiv.org/html/2612.20074v1#S4.T6.9.2))
- **Active perception** · B → B · 理想视角量化主动观察潜力，尚欠相机移动和遮挡成本。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.2, Table 1](https://arxiv.org/html/2612.20083v1#S4.SS2.p1.1))
- **Nav-RUA** · C → C · 保留地图净增四次成功，另有十二例仅清空时成功，多项配置不同。 (2026-12-25 · 触发项 @scope · [§§4.1–4.2, 5.5, Table 7](https://arxiv.org/html/2612.20497v1#S5.T7))
- **APXInf-RACE** · C → C · 边云协作减少线上调用，逐任务离线调参成本未计入总账。 APXInf-RACE 在 LIBERO-Pro 上优化云边路由。GR00T 移植测量本地执行，无法解释路由收益。 (2026-12-25 · 触发项 @scope apxinf-gr00t-study · [§§3.2, 6.1–6.2, 8](https://arxiv.org/html/2612.20788v1#S6.SS2.p1.1))
- **RTGR** · B → B · 一次手把手示教能跨抽屉布局复用，仍需把人在场的成本计入比较。 (2026-12-25 · 触发项 @scope · [§§3.2–3.4, 4.1–4.4, Tables 2–3](https://arxiv.org/html/2612.20904v1#S4.T3))
- **WorldEdit** · B → B · 从头训练的等步数对照限制权重修补的优势，价值集中在较早达标。 (2026-12-25 · 触发项 @scope · [§§3.5–3.9, 4.2, 8, Tables 1, 3](https://arxiv.org/html/2612.21440v1#S3.F2))
- **Memory evaluation** · B → B · 等注入预算下文字与图谱差距未明，程序记忆落后值得复查。 MOSAIC 换入标注历史，评估模型如何利用过去画面。长期任务间记忆复用仍需独立比较。 (2026-12-25 · 触发项 2612.27226 @scope · [§§III-C, V-A, VI-A, Table I](https://arxiv.org/html/2612.21549v1#S6.T1.4.2))
- **VGMP** · B → B · 配对初态显示几何输入利于两类规划，仍需标定相机和固定技能。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.3, 5.1–5.2, Table 2](https://arxiv.org/html/2612.21781v1#S5.SS2.p1.1))
- **Conditional teaching** · B → B · 教师接管后从头重放可核查修复，逐轮增长仍混入新增示范。 Conditional teaching 从头回放修补程序，仍能检验修复前缀能否重现。新版覆盖率只说明能否接管。 (2026-12-25 · 触发项 2611.17394 @scope · [§4, Fig. 7, §6](https://arxiv.org/html/2612.21809v1#S6.p1.1))
- **Small models** · C → C · 小模型调用更快，配方也改变，未分离规模和端到端延迟。 TurboRUA 维持 C。新表中仅 RL 通过 176 个编号，仅 SFT 通过 128 个。每个编号各测一次，也没有配对耗时，仍无法分离训练因素和速度影响。 (2026-12-25 · 触发项 @scope rua-leaderboard-libero · [§4, §5.5, Table 4](https://arxiv.org/html/2612.21840v1#S5.SS5.p2.1))
- **InSpatio-R2S2R** · B → B · 同物体真机抓放接近遥操表现，成本比较须分列算力与人工。 (2026-12-25 · 触发项 @scope · [§§3.3–3.4, 4.5, 5.1, Table 4](https://arxiv.org/html/2612.21930v1#S4.T4.7.3))
- **OPAL for VLA** · A → A · 简单学习率选择胜过默认自动调参，比较后训练流程应同时核算搜索成本。 (2026-12-25 · 触发项 @scope · [§§3–5, 9, Table 3, pp. 5–11, 20](https://arxiv.org/pdf/2612.22083v1#page=9))
- **Emerge-Harness** · B → B · 冻结共享骨干后局部适配效果不均，须按视角和布局分查退化。 (2026-12-25 · 触发项 @scope · [§§2, 5.2, Table 1](https://arxiv.org/html/2612.22178v1#S5.SS2.SSS0.Px1.p3.1))
- **Emerge-ICL** · C → C · 相同初态下同时改变预览和审查，不能据此单选预览机制。 (2026-12-25 · 触发项 @scope · [§4.3, Tables 4–5](https://arxiv.org/html/2612.22199v1#S4.SS5.p1.1))
- **Uni-MapX** · B → B · 共用度量地图支持高精度操作，剔除不稳起点后难估全量可靠性。 (2026-12-25 · 触发项 @scope · [v3 §4.1–4.2, Table 1, Appendix A](https://arxiv.org/html/2612.22483v3#S4.SS2.p1.1))
- **Control design** · C → C · 留出代价支持控制器比较，诊断权限和可调变量不同，难判搜索效率。 (2026-12-25 · 触发项 @scope · [§§4.1–4.2, 5.1.1, Table 3, §6](https://arxiv.org/html/2612.22550v1#S5.SS1.SSS1.p2.1))
- **FRAME** · C → C · 两台机器人共享事实找齐目标，同一办公室难测跨场景协调。 (2026-12-25 · 触发项 @scope · [§§III-C–D, IV-B, Table II](https://arxiv.org/html/2612.22655v1#S4.SS2.p1.1))
- **LinkAgent 1.0** · C → C · 回执与环境互证伴随对话和规划改动，难独立评估双重验收。 (2026-12-25 · 触发项 @scope · [§§5.3, 6.3, Table 8](https://arxiv.org/html/2612.22771v1#S6.T8.4.9))
- **Bayesian-RUA** · B → B · 配对扰动揭示后验重试既救回也丢失案例，适合校准深度噪声。 (2026-12-25 · 触发项 @scope · [§3, §4.4, Table 3](https://arxiv.org/html/2612.22791v1#S4.T3.10.1.3))
- **PRIORA** · C → C · 两项收纳任务贡献大部分增益，整体均值难代表动作先验的普适性。 (2026-12-25 · 触发项 @scope · [§§3.4, 4.2, 5](https://arxiv.org/html/2612.22936v1#S4.SS2.p2.1))
- **Native control** · B → B · 分列训练布局与留出布局可核查原生控制，尚缺新任务迁移。 Native control 保留 B。原研究明确留出 RoboDojo 布局，本次核查的是发布的 LIBERO 模型。决策轮数上限不足以解释两组得分差异。 榜单与本轮 SPAR 复核共享 2,000 局，未增加第二次复现实验。 (2026-12-25 · 触发项 @scope rua-leaderboard-libero spar-libero-independent · [v2 §§5.1, 5.6, App. F, Tables 6–7, 10, 13](https://arxiv.org/html/2612.22941v2#A6.T13))
- **AtomHarness** · C → C · 两套任务接管收益差异明显，检查点与动作粒度同时改变。 (2026-12-25 · 触发项 @scope · [v2 §§4–7, Tables 3–4](https://arxiv.org/html/2612.22959v2#S5.T4))
- **FleetAlign** · B → B · 多层物流调度降低失败程度，部分回合的调用总时长难估现场吞吐。 (2026-12-25 · 触发项 @scope · [v2 §§4–5, App. B, Tables 2, 7–8](https://arxiv.org/html/2612.23083v2#S4.T2))
- **AGCCD** · B → B · 夹爪与控制器协同设计需复核卡死应力，初筛通过仍可能超限。 (2026-12-25 · 触发项 @scope · [§§IV-B–D, VI–VIII, Fig. 4](https://arxiv.org/html/2612.23116v1#S6.F4))
- **CapabilityBench** · C → C · 上下文压缩在两场景效果反向，文本环境隔离了感知控制误差。 (2026-12-25 · 触发项 @scope · [§4.3, §5.2, Table 5](https://arxiv.org/html/2612.23203v1#S5.T5.2.1.5))
- **SCALPEL** · A → A · 重建技能入口并局部验收可节省修订时间，少数漏判仍需全程复测。 (2026-12-25 · 触发项 @scope · [§§3.1–3.3, 4.3, Table 3](https://arxiv.org/html/2612.23648v1#S4.SS3.SSS0.Px2.p1.1))
- **ReScope-H** · C → C · 限制修复范围减少调用，固定初态单次测试未确认成功率优势。 (2026-12-25 · 触发项 @scope · [§§4.3–4.4, 5, Table 2](https://arxiv.org/html/2612.23704v1#S5.SS2.p3.1))
- **INVAR** · A → A · 同状态视觉配对在扰动仿真中打平、真机拉开差距，直接影响视觉随机化的验收。 同状态渲染既能训练不变性也能挑敏感窗口。后者只做仿真，未替代跨真机的编码器评测。 INVAR 在训练时配对干净与扰动画面，虚拟手在推理时调整视图与动作。部署成本尚无直接比较。 (2026-12-25 · 触发项 2607.27261 2612.38769 2612.40013 @scope · [§§3–5, Tables 1, 5–7, 13, Appendices A and B.2](https://arxiv.org/html/2612.23888v1#S4.T1))
- **UW-Evolve** · A → A · 移除验收损害跟船表现，移除改进器自我修订却未降分，可据此区分递归收益。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.1, 4.3, Table 3, Fig. 4c](https://arxiv.org/html/2612.23990v1#S3.T3.5.1))
- **Mobile transfer** · C → C · 跨环境方位预测排名翻转，训练差异和标定假设阻碍控制推断。 (2026-12-25 · 触发项 @scope · [§§5.1–5.3, Table 1](https://arxiv.org/html/2612.24470v1#S5.T1.2.3))
- **SynREACH** · B → B · 接触掩码与部位分类偏好不同表示，留出物体仍配已知本体。 (2026-12-25 · 触发项 @scope · [§§III, IV, VI-C, Table III, public contact_data file index](https://arxiv.org/html/2612.24500v1#S6.T3))
- **Online grading** · A → A · 降低监测频率后表现低于固定计时，部署在线判分器前要测实际采样频率。 (2026-12-25 · 触发项 @scope · [§§3.1, 4.5, Tables 7–8, §5](https://arxiv.org/html/2612.24607v1#S4.T8))
- **CHIMERA** · C → C · 家具完整装配受益于分阶段组合，技能靠预选且验收贡献未拆分。 (2026-12-25 · 触发项 @scope · [§§III-A–B, IV-A, Table III](https://arxiv.org/html/2612.24612v1#S4.p1.1))
- **Think SteerACT Verify** · B → B · 策略历史在动态场景更重要，单次调用时间遗漏规划和验证。 Think SteerACT Verify 单独移除策略历史。RoboLumine 同时改变多项输入，无法单独归因于记忆。 (2026-12-25 · 触发项 @scope robolumine-robustness · [§§III-B–E and IV-A, C, Tables II–III](https://arxiv.org/html/2612.24688v2#S4.SS3))
- **Smoke Before Fire** · S → S · 在同一报警点比较接管与继续，能分别数出挽回和损失，改变干预成效的判定方式。 Smoke Before Fire 在 200 个起点统计救回与损失。AirDive 筛选告警分歧，在相同抬升状态重放多种处置。两项实验回答不同的干预问题。 (2026-12-25 · 触发项 @scope airdive-look-again repo-airdive · [v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17](https://arxiv.org/html/2612.24820v3#S4.T3))
- **RUABench** · S → S · 固定执行框架只让物理继续运行就改变整局成绩，时钟语义直接决定评测结论。 RUABench 在多个模型控制的任务中测量连续时钟效应。RT-AgentBench 用脚本控制单独检验扰动相位。 (2026-12-25 · 触发项 @scope rt-agentbench-timing · [v2 §§5.1–5.3, 6.1, App. C.3, Tables 2, 13](https://arxiv.org/html/2612.25287v2#S5.T2))
- **Clutter audit** · B → B · 杂乱场景抓住与无碰撞取出差距大，分阶段验收比单次抓取更有用。 (2026-12-25 · 触发项 @scope · [§§2.1, 3.5, Table 5](https://arxiv.org/html/2612.25782v1#S3.I4.i2.p1.1))
- **RAMP** · C → C · 风险卡优于原始历史，预置隐患与静态真机观测限制自主避险推断。 (2026-12-25 · 触发项 @scope · [§§III-A, IV-A, IV-C, IV-E, V](https://arxiv.org/html/2612.25795v1#S4.SS3.p2.1))
- **Narcissus** · A → A · 摆块仿真全过仍会真机全败，接触校准后要用冻结流程验收未见布局。 从基元迁到网格保留仿真内对照，实机校准仍须独立检验。 Narcissus 依据实机回放校准接触。大样本模拟诊断仍缺对应的真机力测量。 Narcissus 以真机接触回放校准。LIBERO 的 12 次成败互换揭示仿真重建误差，仍没有真机接触对照。 (2026-12-25 · 触发项 @scope applied-primitive-simulation embodied-bench-calibration libero40-reconstruction-replay · [§§2.1, 2.5, 4.5–4.6, Tables 4–5](https://arxiv.org/html/2612.26114v1#S4.T4.2.3))
- **Fast monitoring** · B → B · 按阶段监控能检测异常，窗口召回还需配对干预后任务结果。 (2026-12-25 · 触发项 @scope · [§§4.5, 5.4, 6, Table 6](https://arxiv.org/html/2612.26338v1#S5.SS4.p2.1))
- **XR-Harness** · C → C · 换底座模型后的分数更新有参考性，接口本身缺乏独立消融。 (2026-12-25 · 触发项 @scope · [v2 §4.1, Tables 4–5](https://arxiv.org/html/2612.26417v2#S4.T4))
- **Deployed code** · C → C · 整程规划降低请求耗时，单轮异常处理仍难估计部署恢复率。 (2026-12-25 · 触发项 @scope · [§§IV-A–B, V-A–B, V-D](https://arxiv.org/html/2612.26639v1#S5.SS1.p4.1))
- **Astra×RoboMME** · C → C · 委托监控只比较九个共同成功回合的耗时，另一次失败未计时。 (2026-12-25 · 触发项 @scope · [§§3.3–3.4, 5.2–5.3, Table 3](https://arxiv.org/html/2612.26742v1#S5.SS2.SSS0.Px1.p1.1))
- **Healthcare teams** · C → C · 仅检查语法与安全调用存在，无法判定运动中是否真正制止危险。 (2026-12-25 · 触发项 @scope · [Software Environment & Dependencies, Programmatic Compliance and Safety Metrics, Table 1](https://arxiv.org/html/2612.26796v1#Sx2.SSx3.p1.1))
- **StreamRUA** · A → A · 固定思考档时监测已缩短首次纠正等待，评估流式增益要保留监测对照。 StreamRUA 在十次改令中比较看门狗和推理强度。Mosi-AI 从语音起点计时，控制路径不同，不能直接比较秒数。 StreamRUA 研究重规划时机，Robodive 固定循环后改变交接和提示内容，不能替代前者。 (2026-12-25 · 触发项 @scope mosi-spoken-corrections repo-skydive-streamrua robodive-handover · [v2 §§3–5, Tables 3–6, App. A Table 9](https://arxiv.org/html/2612.26902v2#S4.T5))
- **Act to See** · C → C · 短推能探测关节轴，固定视角和目测开度限制了抽屉验收价值。 (2026-12-25 · 触发项 @scope · [§§IV-D, V-D, VI, Fig. 4](https://arxiv.org/html/2612.27082v1#S5.F4))
- **COHERE** · A → A · 执行与复位交替支撑长时真机采集，新智能体复用冻结库可检验改进能否留存。 (2026-12-25 · 触发项 @scope · [§§III-C–E, IV-A–B, V, Fig. 2](https://arxiv.org/html/2612.27471v2#S4.SS1.p1.1))
- **Lessons, Not Gradients** · B → B · 冻结文字经验主要提高长程进度，整任务完成增幅有限。 Lessons, Not Gradients 在新种子上使用冻结的文字经验。六对同时改变控力接口的试验无法判定纯文字经验能否迁移到接触控制。 (2026-12-25 · 触发项 @scope cockpit-fragile-grasp · [§§3.2–3.3, 4.1–4.4, 5, Table 1](https://arxiv.org/html/2612.27860v1#S4.SS3.p1.1))
- **PVD** · B → B · 训练与部署同减求解步数后蒸馏排名反转，低预算结果尚需多种子复测。 (2026-12-25 · 触发项 @scope · [§§3–4.4, Tables 1–3, §5](https://arxiv.org/html/2612.27871v1#S4.T1))
- **VLA-DPS** · B → B · 稳定输出间隔可估算流水线吞吐，动作生效和任务收益还需单测。 (2026-12-25 · 触发项 @scope · [§§IV–V, Table III](https://arxiv.org/html/2612.28082v1#S4.T3))
- **Spatial memory** · C → C · 几何记忆的消融提醒路径效率和成功率可能反向，证据局限于导航。 (2026-12-25 · 触发项 @scope · [§§3.2–3.4, 4.3, Tables 3–4](https://arxiv.org/html/2612.28129v1#S4.SS3.SSS1.p1.1))
- **SuperServo** · B → B · 规划耗时和实时改道碰撞暴露轨迹压缩的局限，需更大配对试验。 (2026-12-25 · 触发项 @scope · [v2 §§4, 5.3–5.4, 6, Table 1](https://arxiv.org/html/2612.28275v2#S5.T1))
- **GrimoDex** · B → B · 冻结后无需读取探索记忆即可抗扰，逐任务开发限制跨手型推断。 GrimoDex 同样交付可执行程序，四种通道上的最终结果无法单独识别中间状态恢复带来的收益。 (2026-12-25 · 触发项 2611.33144 @scope · [§§3.1–3.3, 4.1–4.4, 5, Table 1](https://arxiv.org/html/2612.28344v1#S4.SS4.p1.1))
- **RAC-Nav** · A → A · 异步缓冲在行人中降低安全到达率，独立避碰层的收益取决于接触判据。 (2026-12-25 · 触发项 @scope · [§§5.2–5.3, Table 4, Fig. 9](https://arxiv.org/pdf/2612.28726v1#page=19))
- **ARC-AGI-3D** · B → B · 重置场景后保留经验可得也可失，需逐题记录正负迁移。 (2026-12-25 · 触发项 @scope · [§4.5, Table 3, §5](https://arxiv.org/html/2612.28817v1#S4.SS5.p2.2))
- **Native-RUA** · B → B · 三维锚点支撑任务内的多轮编程，当前证据不能说明经验跨任务保留。 (2026-12-25 · 触发项 @scope · [§3.1, Table 3, §6, App. C.1](https://arxiv.org/html/2612.28879v1#S4.SS2.SSS2.Px1.p1.1))
- **PEAR-Go** · A → A · 示范可只用于构造练习起点，比较训练效率仍需对齐硬件和截断长度。 PEAR-Go 研究如何使用示范提供起点。新版蒸馏对照不能区分起点采样的作用。 新表重现同批 1,530 次成功，训练与评测起点有重叠，未提供新的留出检验。 补录图像来自回放，不可视作新的闭环策略试验，按示范选择起点的对照仍有效。 PEAR-Go 用示范选择练习起点。Cardea 按组内成败保留起点，但没有固定总采样量与随机池对照，两种选择方法尚无法排序。 (2026-12-25 · 触发项 2612.27229 @scope pear-go-libero-rollouts robota-sd rua-leaderboard-libero · [§§3.1, 4.2, Fig. 7, Appendix B.3 · 2b632a8 / episodes.py](https://arxiv.org/html/2612.29072v1#S4.SS2.p1.1))
- **HERON-WorldRUA** · B → B · 运动预检改善无提示执行，接触后滑移仍需在线观察。 (2026-12-25 · 触发项 @scope · [§§4.1, 5.3, Table 3](https://arxiv.org/html/2612.29099v1#S5.SS1.p1.1))
- **Incomplete maps** · C → C · 迷宫与办公室胜负相反，三处固定起终点只够举出反例。 (2026-12-25 · 触发项 @scope · [§§II-B–C, III, Table I](https://arxiv.org/html/2612.29172v1#S3.T1.4.5))
- **TENET** · A → A · 首尾都成功仍会掩盖中间回退，技能发布要检验逐版保护规则。 TENET 仍能区分程序版本更迭中的短期回退与最终回退。配对机器人数据则量化单次替换控制器后丢失了哪些起点上的成功。 (2026-12-25 · 触发项 2604.26689 @scope · [§2.4, Fig. 6](https://arxiv.org/html/2612.29296v1#S2.SS4.p9.1))
- **WISP** · B → B · 少量试跑即可交付手部控制器，分解测试遗漏对准到旋转的衔接。 (2026-12-25 · 触发项 @scope · [§§IV-A–B, V-B, Table II](https://arxiv.org/html/2612.29333v1#S5.SS2.SSS2.p1.1))
- **FOCUS** · A → A · 保留相同比例时历史帧优于随机筛选，为数据质检提供了额外相机之外的方案。 (2026-12-25 · 触发项 @scope · [§§4.1–4.4, 5.1–5.5, Fig. 4b, §6, App. A.1–A.3. Project task plots, lines 1009–1059](https://arxiv.org/html/2612.29411v2#S5.F4))
- **EdgeRunner** · S → S · 同样开发时限下先探索再决定哪些阶段训练，改变了智能体分配编程和学习工作的方式。 (2026-12-25 · 触发项 @scope · [§§IV-B–D, V-A–C, VI, Tables I–IV](https://arxiv.org/html/2612.29497v1#S4.T2))
- **RelVerify** · B → B · 关系检查比固定顺序少误报，真值输入和未测恢复限定适用范围。 (2026-12-25 · 触发项 @scope · [Simulation evaluation setup, Figs. 2, 5, Table 1](https://arxiv.org/html/2612.30140v1#Sx5.SSx1.p1.1))
- **AstraBrain-Agent** · B → B · 决策历史能减少自手势误认，口头回应仍需核查取消是否送达。 (2026-12-25 · 触发项 @scope · [§§3.1–3.2, 6.1–6.4, 7.2–7.3, Tables 4–7](https://arxiv.org/html/2612.30173v1#S6.SS3))
- **WorldWalker** · A → A · 极少数慢回合拖累同步采样，跨更新续跑可提速，学习效果需另测。 (2026-12-25 · 触发项 @scope · [§§4.1–4.3, 5.1–5.4, Apps. A.1–A.2, B.4, Tables 1, 4, 8, Fig. 24](https://arxiv.org/html/2612.30215v1#A2.T8))
- **Etak** · B → B · 删去同组中间检查对导航器影响悬殊，检查成本应随底座评估。 (2026-12-25 · 触发项 @scope · [v2 §§7.1, 7.3, 7.5–7.8, Table 1 and Fig. 9](https://arxiv.org/html/2612.30218v2#S7.SS7.p1.1))
- **LOGIC** · A → A · 同预算下几何分支优于重复采样，可优先投入候选构造再评估追加搜索。 (2026-12-25 · 触发项 @scope · [§§4–5, Tables 1, 3, 9–10, 12–13, Apps. D.3, F.1–F.6](https://arxiv.org/html/2612.30258v2#S5.T3))
- **Near-miss judges** · A → A · 用临界失败替换明显失败就削弱评分器，挑选验收器时应加入边界案例。 (2026-12-25 · 触发项 @scope · [§§3–6, 8, Tables 1–2, 27–28, 30, 36, Apps. H, J](https://arxiv.org/html/2612.30279v1#S5.T2.fig1))
- **Executable but Not Composable** · A → A · 删去已完成指令可救回放置，接力验收还需检查后续步骤能否按序执行。 Executable but Not Composable 保持 A。它固定中间状态和动作噪声，分离阶段衔接时的指令效应。LightManip 变化的是整项任务的计划细节。 RoboCombine 保留前一阶段造成的状态变化。已有研究固定手持状态比较后续行为，定位的问题不同。 Executable but Not Composable 固定物理状态和采样噪声检验计划文本。Causeway 在切换目标后引导机械臂回到接手区域，检验了另一类障碍。 Executable but Not Composable 保持 A。它固定交接状态与采样噪声再改计划上下文，InSight 增加训练后评估原语能否停准和复用。 (2026-12-25 · 触发项 2606.24884 2609.30913 2610.15425 @scope lightmanip-0 · [§§2.3, 3.2, 4.2–4.3, Tables 3, 7–8, App. C.2, Table S12](https://arxiv.org/html/2612.30380v1#A3.T12))
- **ManiCycle** · A → A · 共同留出起点和随机补示范对照可检验多轮研发收益，单种修改贡献仍需拆分。 (2026-12-25 · 触发项 @scope · [§§III-D, IV-A–C, Table II, Figs. 2–3](https://arxiv.org/html/2612.30834v1#S4.SS2.p2.1))
- **ExecWorld** · A → A · 任务反馈改善可执行性却扩大几何误差，重建验收应独立测量保真度。 生成场景保存率与回放成功率的落差加强了功能验收的理由，原有同场景反馈消融仍不可替代。 ExecWorld 维持 A。它改变建场修复时的执行反馈。新研究改变重建输入并检验冻结计划，未回答反馈能否改善未见交互。 (2026-12-25 · 触发项 2611.26046 2612.39846 @scope · [§§2–4, Tables 1–3](https://arxiv.org/html/2612.31059v1#S4.T3))
- **Continual RUA** · A → A · 连续任务中事件通知省回复却增加路程，加入证据记忆后才同时改善，能指导记忆设计。 (2026-12-25 · 触发项 @scope · [§§4.1–4.3, 5, Tables 1–2](https://arxiv.org/html/2612.31068v1#S4.T2))
- **Embodied refusal** · B → B · 模糊观测改变筛选任务上的拒绝行为，实际后果仍需独立判定。 新结果计入执行步长和碰撞，授权拒绝的观测与接口对照仍需另读。 (2026-12-25 · 触发项 @scope physical-ai-safety · [§§3.1, 4.1–4.2, Fig. 2](https://arxiv.org/html/2612.31228v1#S4.SS2.p1.1))
- **ResetBot** · A → A · 受力复位改变训练样本效率，复位库需要和控制方式一起验证。 (2026-12-25 · 触发项 @scope · [§§IV–VI, Figs. 4, 7](https://arxiv.org/html/2612.31359v1#S5.SS2.p3.1))
- **CORES** · A → A · 只改变控制频率就能大幅改变迁移效果，合成本体库应将频率和形态分开采样。 CORES 采样多种生成本体。ZETA 直接替换目标本体数据，检验另一种依赖。 (2026-12-25 · 触发项 2609.02546 @scope · [§§III-A–C and IV-A–C, Figs. 4, 6, 8, author figure data](https://arxiv.org/html/2612.31577v1#S4.SS2))
- **Robot epiplexity** · B → B · 动作分箱随模型规模变，打乱标签仍见同峰，尚难指导闭环采样精度。 (2026-12-25 · 触发项 @scope · [§§4.1–4.2, 5.1–5.5, Table 1, Figs. 1–2](https://arxiv.org/html/2612.31631v1#S5.T1))
- **Hidden Solver Dependencies** · A → A · 冻结抽屉程序仍随逆解次目标更换而失效，复现实验要记录求解器配置。 Hidden Solver Dependencies 固定生成程序再改变逆解器行为，追查结果分歧。PhysCodeBench 更换引擎并适配代码生成，无法单独识别求解器效应，保留原评级。 固定动作局部修改碰撞响应，与程序冻结后换逆解次目标引发的分歧来源不同。 (2026-12-25 · 触发项 2604.23580 2610.41857 @scope · [§§III–V, Tables II–III, Fig. 4](https://arxiv.org/html/2612.32182v1#S4.T2))
- **EvoDex** · B → B · 接触推理收益随模型显著变化，仿真消融尚缺真机对应组。 (2026-12-25 · 触发项 @scope · [§§III–IV, Tables I, IV–V, Fig. 7](https://arxiv.org/html/2612.32395v1#S4.T5))
- **DuplexCUA-Bench** · B → B · 近似的语音静默耗时掩盖停止任务差距，网页规则只覆盖界面效果。 DuplexCUA-Bench 检查收到停止请求后，语音和界面操作是否停止。InteractionGym 提供生成示范时对事件可见性和仿真延迟的控制。机械臂脚本无法衡量部署后智能体的停止表现。 (2026-12-25 · 触发项 2612.40251 @scope · [§§4–5, Table 3 and Table 15, repository stop rule lines 120–167](https://arxiv.org/html/2612.32416v2#S4.SS2))
- **VibeArena** · A → A · 冻结控制器可检验生成器改进，分母纳入加载失败，学生学习收益仍待验证。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.2, 4.4–4.5, Tables 5–6, Apps. A.5, D.5](https://arxiv.org/html/2612.32424v1#S4.F7.fig1))
- **SlotWorld** · B → B · 真机对战支持物体级模拟，编码器差异和额外训练尚未配平。 (2026-12-25 · 触发项 @scope · [§§4.2–4.3, Table 2, Apps G, K](https://arxiv.org/html/2612.32619v1#S4.T2))
- **Counterfactual recoverability** · A → A · 考虑解码时间后提前选动作的优势大幅缩小，判断可恢复性要计入等待。 可恢复性实验测改令后还剩多少动作余量。MOSAIC 检验请求到来前的证据能否保留下来。 Counterfactual recoverability 研究已知未来会给出指令时的等待代价。空指令和不可执行请求没有这项保证，需另测是否该启动。 ReSteer 按切换时刻评新任务，仍需用相同剩余预算分离指令延迟和物理可达性损失。 Counterfactual recoverability 保持 A。它在目标尚未揭示时从同状态比较早期动作，SwitchVLA 则在明确目标的执行中按物理阶段改令。 (2026-12-25 · 触发项 2506.03574 2603.17300 2610.41609 2612.27226 @scope · [§§IV–VII, Tables VI, VIII, XI and §V replay audit](https://arxiv.org/html/2612.32650v1#S6.T6))
- **WBC-Agent** · B → B · 按按钮任务暴露蒸馏损失，真机只展示感知程序，逐段定位可参考 Harness²。 (2026-12-25 · 触发项 @scope · [§§III–IV, Table II, Fig. 4](https://arxiv.org/html/2612.32725v1#S3.T2))
- **NeSyKC** · B → B · 编译与规则泛化可分项消融，跨本体实机案例只说明传递机制。 (2026-12-25 · 触发项 @scope · [§§4–6, Fig. 5, Tables 1–3](https://arxiv.org/html/2612.32773v1#S5.T2))
- **Targeted Trajectory Repair** · A → A · 等量轨迹训练下定向修复在真机领先，选择生成器时还应比较修复成本。 (2026-12-25 · 触发项 @scope · [§§3–4, Tables 2–3 and App. A](https://arxiv.org/html/2612.32777v1#Sx4.T3))
- **InfiniRUA** · B → B · 相对扁平调度，配对起点完成更多但每小时完成更少，长时运行应并报两种口径。 (2026-12-25 · 触发项 @scope · [§§4–5, 7, Table 1, App. C Table 5](https://arxiv.org/html/2612.32891v1#S4.T1))
- **TSAF** · S → S · 慢速推理在暂停仿真中产出动态任务示范，学生在真机连续执行，重新划分了两者的实时要求。 (2026-12-25 · 触发项 @scope · [§§III-B–E, IV-B–C, V-A–B, Table I](https://arxiv.org/html/2612.32909v2#S5.T1))
- **Hidden force regimes** · A → A · 少量高阻示范改变中阻表现，采集应覆盖隐藏阻力并控制拉动时长。 (2026-12-25 · 触发项 @scope · [§§IV, V-B–C, VI, Fig. 5 and Table III](https://arxiv.org/html/2612.32913v1#S5.F5))
- **Free-RUA** · B → B · 局部点云可在部分底座追平完整系统，几何基线需逐模型比较。 (2026-12-25 · 触发项 @scope · [§§III, IV-A–D, Tables I–III](https://arxiv.org/html/2612.32974v1#S4.T3))
- **EndoNav-RSI** · B → B · 六次认可交接均由超时触发，适合查验决策分支，台架和未配对条件限制外推。 (2026-12-25 · 触发项 @scope · [§§III-D, IV, Tables I–III](https://arxiv.org/html/2612.33033v1#S4.T1))
- **ScenePress** · B → B · 负载转移后还要检查复位重叠，筛到单间实验室后只能判断个别资产。 (2026-12-25 · 触发项 @scope · [§4.5, App. D.4, load transfer audit](https://arxiv.org/html/2612.33100v1#A4.SS4.p5.p1.2))
- **CHEF** · A → A · 等提案数的随机搜索给出保留旧任务的直接对照，新任务的增益仍不确定。 (2026-12-25 · 触发项 @scope · [§§IV–V, VI-A, VI-D, VI-G, Tables II–III](https://arxiv.org/html/2612.33472v1#S6.T2))
- **PRIME** · S → S · 训练更新量不变时增加程序环境改善两套迁移，把环境供给变成可检验的训练变量。 (2026-12-25 · 触发项 @scope · [§§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1))
- **EmbodiMind** · B → B · 冻结技能并清空笔记可测未见组合，多项同步改动使更新机制难归因。 (2026-12-25 · 触发项 @scope · [§§2.3–2.5, 3.1–3.2, Fig. 3, Table 1](https://arxiv.org/html/2612.33875v1#S3.T1))
- **DRIBench** · B → B · 单独与协作执行时策略排名反转，固定伙伴限定了可推广范围。 (2026-12-25 · 触发项 @scope · [§§4, 5.1–5.3, Tables 3–4](https://arxiv.org/html/2612.34176v1#S5.T3))
- **EIH** · B → B · 现场中断脚本检验能否发出修正，对照缺取消能力，难比停止延迟。 (2026-12-25 · 触发项 @scope · [§§V-B–C, Tables I–II](https://arxiv.org/html/2612.34237v1#S5.T1))
- **RING-Nav** · B → B · 冻结经验图后直接用历史得分选路优于仅提示，采集史仍有差异。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.3, App. A.1, Tables 6–7](https://arxiv.org/html/2612.34244v1#A1.T6))
- **Rehearsal · Saros** · A → A · 预测指标领先的世界模型训练出的策略反而较弱，选模型要比较下游学习收益。 (2026-12-25 · 触发项 @scope · [§§4.1, 5, 6.2.4, 6.4–5, Tables 1, 3, 5](https://arxiv.org/html/2612.34257v1#S6.T3))
- **TreeHarness** · A → A · 分开开放读档和真值验收揭示搜索优势来源，无读档时还要检验经验匹配。 (2026-12-25 · 触发项 @scope · [§§3–4, Tables 1–3, App. A](https://arxiv.org/html/2612.34417v2#S4.T1))
- **Unisis** · B → B · 逐步对照揭示动作裁剪对记录的影响，尚未追踪到训练数据和控制器输出。 (2026-12-25 · 触发项 @scope · [§§5.1, 6.1, 7.3–7.4, 8, pp. 6, 8, 11–12](https://arxiv.org/pdf/2612.34431v1#page=11))
- **LiveRUA** · A → A · 目标移动时监测增益集中在已见任务，真机中断后仍要验收新目标是否完成。 空字符串输入测启动抑制，LiveRUA 测的是执行中的改令响应，控制时刻不同。 旧目标继续完成是未停手的证据。LiveRUA 对照多类动态事件和响应机制，不能据此推断所有实时改令都会失败。 (2026-12-25 · 触发项 2610.41609 2611.28803 @scope · [§§3–5, Tables 3–5, App. A Tables 10–12](https://arxiv.org/html/2612.34811v1#A1.T10))
- **PARIS** · A → A · 撤去教师后从完整初态检验插接，能把学生学会纠正与当场获救分开。 PARIS 在真机插接中检验训练期纠正。理想深度下的近距离复查没有回答接触失误如何恢复、撤掉教师后表现如何。 (2026-12-25 · 触发项 2610.41844 @scope · [§§3.2–3.6, 4.1–4.6, Tables 1–4, App. A.1](https://arxiv.org/html/2612.34830v1#S4.T1))
- **FoCo-WAM** · A → A · 预测接触能改善受力任务却损害自由空间搭块，应按交互类型选择预演信号。 (2026-12-25 · 触发项 @scope · [§§3–5, Tables 1–3, App. B](https://arxiv.org/html/2612.34891v1#S4.T3))
- **LabAtlas** · B → B · 实验操作合格后仍会漏读数，科学任务需独立验收观测是否齐全。 (2026-12-25 · 触发项 @scope · [§§2–3, 5, Table 1, Figs. 6–7](https://arxiv.org/html/2612.35038v1#S3.F7))
- **Cross-Embodiment Agent** · B → B · 多基准回执中大量效果未知，提交、已知效果和任务通过须分开统计。 跨本体智能体评测保留各套件协议。VersalScope 用共享任务检验同一策略，未测自主宣告完成。 (2026-12-25 · 触发项 @scope versalscope · [§§3–5, Tables 2–4, §5.5](https://arxiv.org/html/2612.35138v1#S5.SS3.p2.1))
- **Datum** · A → A · 去掉旋钮示范后在线更新未补回该技能，追加强化学习前要查基础动作覆盖。 (2026-12-25 · 触发项 @scope · [§§3, 4.2–4.4, 6, Fig. 7, App. F Table 13](https://arxiv.org/html/2612.35146v1#S4.SS4.p6.1))
- **HoloAgent-1 report** · B → B · 同一执行模型加入智能体后维度均分提升，比较时需保留原权重。 (2026-12-25 · 触发项 @scope · [§§3–6, §6.3, Tables 4–5](https://arxiv.org/html/2612.35204v1#S6.T4))
- **Embodied Agents of Chaos** · B → B · 实物违规案例可扩充压力测试，参与者自选场景限制发生率推断。 (2026-12-25 · 触发项 @scope · [§§3–6, §3.9, §4, §6](https://arxiv.org/html/2612.35217v1#S4.p1.1))
- **AsyncRUA** · A → A · 配对起点揭示异步提速时成功和失败相互抵消，选调度器要查逐例变化。 AsyncRUA 在 2,000 个配对起点上比较同步与异步执行。Qwen4 回放在另一组任务和时钟下分离决定送达时间的作用。 (2026-12-25 · 触发项 @scope qwen4-decision-timing · [§§3–5, Tables 1–4, App. D Tables 6–7](https://arxiv.org/html/2612.35234v1#A4.T6))
- **RoboNemesis** · S → S · 大量满分程序在合法变体下失败，固定测试集之后还需要主动寻找反例。 (2026-12-25 · 触发项 @scope · [§§III–VI, Table I, Figs. 3–4](https://arxiv.org/html/2612.35259v1#S5.T1))
- **RoboVIF** · B → B · 识别视频顺序和执行之间存在落差，控制器带来的收益依赖具体任务。 (2026-12-25 · 触发项 @scope · [§§2–5, §4.2, Table 4](https://arxiv.org/html/2612.35352v1#S4.T4))
- **DexWLA** · B → B · 定时推偏拼块可复测恢复能力，语音判断耗时另需配合制动测量。 (2026-12-25 · 触发项 @scope · [§5.5, Figs. 16–18, Apps. F, H](https://arxiv.org/html/2612.35449v1#S5.F18))
- **MiniSkydive** · B → B · 传送带与综合排名相反，浏览器负载还会改变物理时钟。 (2026-12-25 · 触发项 @scope · [§§3–5, Tables 4, 6 and 9, arena robot simulation.js lines 302–366](https://arxiv.org/html/2612.35593v1#A2.T9))
- **HomeBody** · B → B · 地图和记忆合用改善多物品放置，导航接口变化妨碍单独归因。 (2026-12-25 · 触发项 @scope · [§§IV-A, IV-D, V, Figs. 6–7](https://arxiv.org/html/2612.36163v1#S4.SS1.p3.1))
- **Visual reward audit** · A → A · 相同排序的视觉奖励产生不同学习曲线，选奖励应比较固定预算下的训练表现。 (2026-12-25 · 触发项 @scope · [§§3–4, Fig. 2, Apps. B–D](https://arxiv.org/html/2612.36350v1#S4.SS2.p3.1))
- **ForceDuplex** · A → A · 同一场景语言下允许随时改令提高完成率，测停机仍需记录真实运动终止时刻。 (2026-12-25 · 触发项 @scope · [Table I, §§VII–IX](https://arxiv.org/html/2612.36391v1#S8.SS1.p2.1))
- **FlashRobo** · B → B · 推理预算改变与同规模模型的胜负，思考提速应与机器人耗时分列。 (2026-12-25 · 触发项 @scope · [Table 2, Fig. 6, §§3–5, trainer/length_reward.py](https://arxiv.org/html/2612.36461v1#S3.T2))
- **Demonstration repair** · A → A · 等量比较中修复示范优于直接筛除，为保留困难状态提供了训练依据。 扰动下的物理稳定性和学生能否看到关键线索是两个问题。等量 531 条示范的对照仍支持比较修复和筛除。动作回放、标签纠正与局部重写补充了故障类型，等量物理修复仍直接检验保留困难状态的价值。 (2026-12-25 · 触发项 2506.19121 2603.09056 2606.10229 2610.02339 2610.38221 2612.08489 2612.10781 2612.29411 2612.32777 @scope focus-task-results push2d-quality push2d-seeds · [§§5.4–5.6, Tables 3–4, Figs. 5–6](https://arxiv.org/html/2612.36489v1#S5.SS6.SSS0.Px1.p2.1))
- **TempoPlan** · B → B · 冻结程序仍能响应新测量，任务等权结果不足以推算首次调通成本。 (2026-12-25 · 触发项 @scope · [§§3.2, 4.1–4.2, Table 1, docs/TEST_BATCHES.md](https://arxiv.org/html/2612.36513v1#S4.SS1.SSS0.Px4.p1.1))
- **CoMeBench** · B → B · 总分相近的策略在记忆子集表现悬殊，回合内历史需独立测量。 (2026-12-25 · 触发项 @scope · [Table 2, §§5.1–5.3](https://arxiv.org/html/2612.36576v1#S5.SS2.p1.1))
- **Skydive-Neo** · B → B · 工具启动明显提前，十二题通过数未变，是检验加速口径的跨域对照。 (2026-12-25 · 触发项 @scope · [§4.2, Tables 3–4 and Fig. 6](https://arxiv.org/html/2612.36607v1#S4.T4))
- **TouchICL** · S → S · 在相同留出场景逐版追踪修复和退步，发现持续演化会丢掉首轮收益。 (2026-12-25 · 触发项 @scope · [§§3–4, Fig. 5, Tables 1, 5–6, App. B.4 and release CSV](https://arxiv.org/html/2612.37035v1#S4.SS4.p7.1))
- **Belief-grounded reasoning** · B → B · 错误质心提示比不提示更差，可用于检验接触决策对先验的依赖。 (2026-12-25 · 触发项 @scope · [Figs. 2–4, pp. 4–5 and 14–15, Figure 3e and 3g CSV files](https://arxiv.org/pdf/2612.37187v1#page=5))
- **Talk2Switch** · A → A · 改令后抵达新目标仍可能违反保留条件，验收应核对完整指令。 Talk2Switch 保持 A。它还检查哪些效果要保留或撤销，ReSteer 验收新目标并按切换时刻比较。 (2026-12-25 · 触发项 2603.17300 @scope · [§§3–4, Tables 1–5 and published Goal-Switch rows](https://arxiv.org/html/2612.37610v2#S3.T1))
- **PipeKV** · B → B · 缓存刷新同时影响尾延迟和视角鲁棒性，真机对照仍混有其他改动。 (2026-12-25 · 触发项 @scope · [§§4.2–4.6, Fig. 3 and Tables 3–5](https://arxiv.org/html/2612.37657v1#S4.T5))
- **WAM-Guard** · B → B · 成败互换多于净变化，适合校验报警稳定性，干预效果仍未知。 WAM-Guard 改变采样噪声后，200 个起点中有 13% 的结果翻转。Cardea 组内固定该噪声，改动门控。前者仍能检验监测信号对噪声有多敏感。 (2026-12-25 · 触发项 2612.27229 @scope · [§§III–V, VII.1, IX, Tables III–IV](https://arxiv.org/html/2612.38068v1#S5.T3))
- **Litchi** · S → S · 缺少物理能力时智能体能扩展求解器，仿真平台自身进入研发循环，物理审核仍需人。 Litchi 研究由智能体开发求解器并由人审核物理行为，解析啮合规则提供特定任务的低成本对照。 Nanolize 先验证测试能否发现功能消失。Litchi 仍需要面向新求解器的物理约束和下游运行。 Litchi 研究何时需要新求解器及历史实现的复用。WorldSolver 测独立求解器，没有机器人策略迁移对照。 ChronoAgentic 按成本安排检查。视频裁判不能替代 Litchi 扩展仿真器后的下游测试。 Text2Sim 评审基于已有工具生成的仿真。其加权打分没有解决 Litchi 中新增求解器的验证问题。 Litchi 验证求解器复用和真机迁移。GPUPhysBench 只检验指定数值步骤，未测跨任务复用，保留 Litchi 原评级。 步长收敛和画面对齐可作为诊断，不能证明物理参数正确，仍需 Litchi 的下游测试。 (2026-12-25 · 触发项 2605.14398 2609.35639 2609.36593 2610.08720 2612.10354 @scope applied-primitive-simulation nano-code2video · [§§3.1, 5–6, 8, Fig. 10, pp. 11–12](https://arxiv.org/pdf/2612.38163v1#page=11))
- **Code of Conduct** · B → B · 规则改写几乎遍及路线，新增与丢失的安全到达却接近抵消。 (2026-12-25 · 触发项 @scope · [§§3.5–3.6, 5.5–5.7, Fig. 10, App. E.2](https://arxiv.org/html/2612.38342v1#S5.F10))
- **Role-VOI** · B → B · 仓库检查覆盖率会削弱角色提示收益，指标还同时要求记忆命中和计划正确。 (2026-12-25 · 触发项 @scope · [§§V–VII, VI-B, VI-E, App. B.6](https://arxiv.org/html/2612.38641v1#S6.SS2))
- **Action-risk halting** · B → B · 动态场景可按动作风险提前结束推理，静态对照支持保留直接观测。 (2026-12-25 · 触发项 @scope · [§§5.1, 5.6–5.7, Tables 3–4](https://arxiv.org/html/2612.38688v1#S5.T3))
- **ReCycle** · B → B · 仿真视频训练改善咖啡任务却损及抽屉，数据收益应分任务复验。 (2026-12-25 · 触发项 @scope · [§§3, 4.1–4.7, Tables 3, 7](https://arxiv.org/html/2612.38769v1#S4.T4.fig1))
- **IFRoboEval** · A → A · 反转指令后很少正确切换分支，基础任务达标之外还要成对检验指令遵循。 IFRoboEval 已测分支反转。VersalScope 另有跨本体共享任务和预置恢复状态。两者的双向通过标准不同。 IFRoboEval 改变要求。同义改写检验要求不变时的行为稳定性。 IFRoboEval 仍提供成对反转和完整合规检验。LIBERO-CF 补充原训练任务的得分，未要求执行相同的条件分支。 (2026-12-25 · 触发项 2602.17659 2610.16242 @scope versalscope · [§§3.2–4.5, Tables 1–2, Fig. 4, Apps D–E](https://arxiv.org/html/2612.38776v1#S4.SS4))
- **MARPLE** · B → B · 短草稿加快生成且仿真成功率持平，计时仍缺感知和动作。 (2026-12-25 · 触发项 @scope · [§§3.3, 4.4, 6, Table 4](https://arxiv.org/html/2612.39169v1#S4.T4))
- **DreamTamer** · B → B · 多次生成检验录像判分稳定性，固定动作回放未覆盖闭环反馈。 Everett 能隔离恢复误差，DreamTamer 从同一初态换种子检查预测可靠性。两个误差来源要分开。 新版增加署名，提取正文和表格一致。128 条记录的重复预测证据维持 B。 (2026-12-25 · 触发项 2612.39173 2612.40198 @scope · [§§3.2, 4.3, Table 5, App. A.1 and v1 Table 5](https://arxiv.org/html/2612.39173v2#S4.T5))
- **OpenXNav** · B → B · 固定模型与控制器后异步导航减少等待，可单测调度收益。 (2026-12-25 · 触发项 @scope · [§2.4, timing and Fig. 4](https://arxiv.org/html/2612.39195v1#S2.F4))
- **SPM-Nav** · B → B · 区域连通比回访记忆更影响导航，跨部署保留知识仍待测。 (2026-12-25 · 触发项 @scope · [§4, Tables 2–3](https://arxiv.org/html/2612.39390v1#S4.T2))
- **AsyncRoboSim** · A → A · 两项任务中异步仿真更贴近真机排名，预测绝对成功率仍需另行校准。 (2026-12-25 · 触发项 @scope · [§§3–4, Tables 1, 5–6, pp. 5 and 15](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15))
- **DeployBench (Factory)** · A → A · 整单全部失败后还能按停滞和保留成品区分系统，提供长流程评测的关键口径。 (2026-12-25 · 触发项 @scope · [YAM-5 /9 · Setup, Time limits, Scoring, Scope · 165 replay rows · protocol.py 21–124 · audit/deploybench-results.txt](https://robotdeploybench.org/protocol.html#scoring))
- **Novares packing trial** · B → B · 工位记录区分抓取次数、可重试失手与来料产出，适合定义生产指标。 (2026-12-25 · 触发项 @scope · [Bleu Robotics · pp. 4–5, 65 and 97 min runs · Nov 20 web update · audit/novares-results.txt](https://cdn.sanity.io/files/l9x4wu2r/production/e3b0e9b42673c15f1bd7e300e400697b28d38690.pdf#page=4))
- **Push2D quality study** · B → B · 碰巧成功与抖动后纠正的学习效果悬殊，筛选需看动作过程。 (2026-12-25 · 触发项 @scope · [Technical report v2.2.0, §§2–5, Tables 1 and 3 and results.csv](https://github.com/imjbassi/demo-quality-robustness/blob/56b60669833433a036cc016f2e2515777878fcb4/paper.tex#L254-L379))
- **RoboDeploy-0** · A → A · 异步仿真使平均分更接近真机，多数单项误差不变，应逐模型逐任务查偏差。 (2026-12-25 · 触发项 @scope · [How we tested · Results · Comparing LLM Agents across environments · Comparing the two simulation clocks · audit/robodeploy-results.txt](https://www.midcentury.xyz/blog/robodeploy-0#comparing-llm-agents-across-environments))
- **Robota-PD** · B → B · 思考量可用于估算推理开销，样例缺少同步计量的真实动作时延。 Robota-PD 保留 B。更名和权重标注没有补齐同感知接口消融或物理时延测量。 (2026-12-25 · 触发项 @scope robota-sd · [Project page, Fast and Lite panels, assets/data/case.js, LIBERO-Spatial task 6 trial 15](https://raw.githubusercontent.com/robota-ai/robota-pd/4fc59eb55be1b7404a601c3160be0ebe2454b9bf/index.html))
- **RUA-RSI** · S → S · 自建预演和跨题继承各有对照，可分辨当场多试与下次沿用经验的收益。 (2026-12-25 · 触发项 @scope · [§§3–4, Tables 1, 4, 6, A1–A4, A6, continual.py 120–139](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/0d30f568e84af1542268a4f5fbc9ab0508e8a00a/assets/RUA-RSI.pdf#page=5))
- **PhysicalRSI 1.0** · C → C · 官网区分开发曲线与榜单终点，尚缺同预算继承对照。 (2026-12-25 · 触发项 @scope · [Self-harness principle, Task-level official results, Evolution, Data & source records](https://mmlab.hk/research/PhysicalRSI))
- **Uni-MemRSI** · B → B · 固定预算下有任务受益，正文和表格的无记忆基线冲突，保留分项证据。 (2026-12-25 · 触发项 @scope · [pp. 7–8, Tables 1–3, pp. 13–15, Appendix A](https://raw.githubusercontent.com/upstream001/Uni-MemRSI-page/0aae327ab18685dbd34d2bad9f95ebc977693903/static/pdfs/Unix_Technical_Report.pdf#page=8))
- **World2Code** · C → C · 图像编码在对齐任务上有潜力，普通抓放持平，每格只有五次。 (2026-12-25 · 触发项 @scope · [§§4.1–4.3, Tables 1–2, §5](https://zhangcxlvii.github.io/robot-manipulation-without-visual-tokens/assets/Robot_Manipulation_without_Visual_Tokens_git.pdf#page=6))
- **Peak / Dusk** · A → A · 扩大搜索会放大低频验收的盲点，需用全频接触记录复核候选。 (2026-12-25 · 触发项 @scope · [Fig. 3A–D, Appendix D.A, p. 25](https://zenodo.org/records/25214329/files/main_arxiv3.pdf#page=25))
- **StreamingRUA** · A → A · 改变物理时钟能让同样正确的方向决策从全败到全胜，接触消融还暴露时序混杂。 (2026-12-25 · 触发项 @scope · [Table 1, §7, Fig. 5, prior Zenodo 25306657 Fig. 8](https://arxiv.org/html/2612.37232v1#S1.T1))

### 本轮关联范围

- **FOCUS** (2612.29411) · 复评 2610.07969, 2612.06252, 2612.18668, 2612.32134, 2612.36489　对照生成时的可见线索、物理修复和学生反馈。另查布局覆盖与关节指令筛选，区分对可观测性的直接证据和其他质量指标。补查原文八项参照和直接替代方案，比较当前观测、姿态选择以及协议敏感性。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **FOCUS · per-task success rates** (focus-task-results) · 复评 2610.07969, 2612.36489　逐任务结果显示平均值会掩盖退化。复查等量示范修复与不同布局混合的对照，检查删样本可能损失的覆盖。
- **Human2Sim · Persim Labs** (human2sim-persim) · 复评 2609.35318, 2611.31002　核查从视频重建环境、动作重定向和真机分阶段修改分别有何证据。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **AgenticTask** (2611.26046) · 复评 2612.00846, 2612.31059　区分保存、功能可用和实际产出训练轨迹的分母。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **AutoRSR** (2610.20336) · 复评 2611.05320, 2612.00846　固定条数与扩大采样的结果不同，复查相机渲染与生成成本。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), OmniAct (2611.33158, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **WorldContact** (2609.19600) · 复评 2609.38418, 2612.16207　回放筛查和动力学扩增同时改变，复查等量和跨引擎证据。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **MMPF** (2608.07895) · 复评 2612.23105　纠正错标与匹配部署时规划器的措辞涉及不同误差。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **NEEDLEWORK** (2610.02339) · 复评 2612.13474, 2612.36489　比较离线拼接的局部可达性、物理修复与接管后的接续。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CTR** (2610.26507) · 复评 2612.18632, 2612.32134　检查时序依赖、可见触发事件和双臂控制代价之间的边界。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Robot epiplexity** (2612.31631) · 复评 2611.41846　用逐阶段闭环测试对照动作可预测性和部署可学性。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Targeted Trajectory Repair** (2612.32777) · 复评 2612.06252, 2612.10332, 2612.13474, 2612.36489　比较失败状态来源、前缀用途、重规划控制权和最终学生验收。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **STAIR** (2606.15587) · 复评 2612.32134, 2612.38887　区分有用的减速、无意停顿和受控恢复偏差。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **PVD** (2612.27871) · 复评 2612.10332, 2612.13474　对照学生访问的物理状态与去噪求解器状态上的两类纠正标签。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Phase-Frame-Object** (2612.29549) · 复评 2612.38306　检查拒绝哪些候选以及被拒项是否也有物理结果。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **DemoShift-Bench** (2612.08887) · 复评 2609.24170, 2612.23105　对照指令与视频依赖，检查不同评测套件能否共用基线。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **ReCycle** (2612.38769) · 复评 2612.16207, 2612.23888　比较动力学覆盖、视觉不变性和跨引擎转移。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **The Illusion of Success** (2612.10781) · 复评 2612.32134, 2612.33436, 2612.36489　检查数据中的停顿与部署时钟的区别，并核对学生退化是否可逆。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Hidden Variables in Robot Data** (2611.22388) · 复评 2603.11558, 2612.32134　复查人为信息优势与自动采集时的可见线索。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **RAIL** (2611.12251) · 复评 2611.41846, 2612.16207　核对教师可模仿性、对齐梯度和技能交接损失。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **POGD** (2612.19612) · 复评 2611.41846, 2612.32134　比较主动找视角、教师蒸馏和学生可见的动作触发条件。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CAST** (2612.01738) · 复评 2610.07969, 2611.05320, 2612.33436　目标回放校准与行为覆盖联合优化，重查采样比例、真机预算和计时。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Replay Consistency** (2612.08489) · 复评 2612.16207, 2612.36489　检查状态回放能否覆盖物体错误、接触异常与学生收益。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **DiscoDemo** (2610.32093) · 复评 2603.22435, 2612.00846　复查程序专家与多样化强化学习专家在固定成功条数下的比较。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CFNBC** (2607.27261) · 复评 2612.23888　同状态重渲染用于挑选敏感状态或学习不变性，核查标签有效性。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Hidden force regimes** (2612.32913) · 复评 2609.38418, 2612.38887　检查负载覆盖、触觉输入和纠偏监督的增量是否可分离。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **GUILD** (2611.05368) · 复评 2610.07969, 2612.06252　对照把反馈用于选择采什么、修改生成器还是改变布局比例。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **FourSight** (2612.25992) · 复评 2612.12927, 2612.13474　按分支、专家与总交互预算核对学生状态上的恢复监督。
  - 补查线索　Agentic Data Curation (2612.06252, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **ADAPT** (2612.13296) · 复评 2612.10332, 2612.12927　比较选择接续偏好、生成纠正程序和估计动作价值的不同终点。
  - 补查线索　Agentic Data Curation (2612.06252, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **DemInf** (2502.08623) · 复评 2612.32134　高可预测性也可能奖励停顿，核对学生是否看得到切换条件。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Demo-SCORE** (2503.03707) · 复评 2612.06252, 2612.32134　对照学生反馈驱动已有数据筛选与修改生成器。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CUPID** (2506.19121) · 复评 2610.07969, 2612.36489　部署偏移下重新评估碰巧成功、动作变化与覆盖的价值。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **DataMIL** (2505.09603) · 复评 2612.06252　检查目标示范损失与留出任务真正成功的距离。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **PICKER** (2611.30099) · 复评 2612.06252　对照低成本的前向筛选与实际学生试验，分开计算两类预算。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Quality over Quantity** (2603.09056) · 复评 2612.36489　比较按验证集挑选和修复物理脆弱示范对困难样本覆盖的影响。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **CuraEval** (2610.38221) · 复评 2610.07969, 2612.06252, 2612.36489　核查随机子集、全量训练、固定检查点和重复使用验证反馈。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Structural defect audit** (2606.05588) · 复评 2612.18668　用受控的提前松手对照关节突变标记能否发现结构错误。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Curation metric audit** (2606.10229) · 复评 2612.18668, 2612.36489　核对评分指标与下游成功排名分离以及实验总数不一致的影响。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **RINSE** (2604.23000) · 复评 2612.18668, 2612.32134　比较平滑度与停顿，以及是否事先排除失败。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Smoothness audit** (2610.17427) · 复评 2612.18668　成功和失败混合时，复查动作平滑性筛选的适用条件。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Push2D quality study** (push2d-quality) · 复评 2612.36489　核对偶然成功和带纠偏轨迹的差异能否跨任务成立。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Beyond Success** (2611.35578) · 复评 2612.18668　运动质量分组相关仍不足以给出筛选后的学生成功率。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **SIEVE** (2607.06442) · 复评 2610.07969, 2612.00846　复查动作切换和布局多样性的训练收益。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Offline observability diagnostics** (2612.19325) · 复评 2611.41846　离线误差只作诊断，和闭环交接对照。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **FAKTUAL** (2603.11634) · 复评 2610.07969　比较轨迹多样性和场景多样性的独立影响。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **LIBERO · filter and seed results** (libero-filter-check) · 复评 2612.18668　按脚本配置与逐种子汇总复查筛选指标的证据边界。
- **Smoothness audit · seed scores** (smoothness-seeds) · 复评 2612.18668　两组随机对照均为半量，不能当作全量参照。
- **Push2D · controlled corruptions** (push2d-seeds) · 复评 2612.36489　排除重复的零污染对照后重算十个配对种子。
- **CuraEval · comparison script** (curaeval-stats) · 复评 2612.06252　核对等量和全量两组假设与留出集复用的判断。
- **RAIL · encoder gradient control** (rail-align) · 复评 2611.41846　代码仅覆盖一个环境，不能替代机械臂技能交接实验。
- **SkyGen latency sweep** (skygen-latency-sweep) · 复评 2612.35350　注入的延迟改变了两种配置的快慢顺序。日志可以分开统计尝试布局与验收通过的布局。 Project MoMaInf 改变世界数量并报告峰值显存。SkyGen 同时改变延迟和队列容量，不能改写前者的规模测试。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **RUA Sim Cockpit · Grasping** (cockpit-fragile-grasp) · 复评 2612.27860　这组配对仿真揭示了一项混杂因素。加载经验既改变了提示，也改变了可调用动作。 Lessons, Not Gradients 在新种子上使用冻结的文字经验。六对同时改变控力接口的试验无法判定纯文字经验能否迁移到接触控制。
  - 补查线索　Continual RUA (2612.31068, A), SIMON (2612.35514, A), DIME (2608.04933, B), Harness distillation (2609.33378, B), EmbodiedEvo (2610.18867, B), CarryOn (2610.21453, B), RegHarness (2611.33739, B), SEEK (2611.33915, B), TouchMem (2612.01109, B), SnowBall (2612.05284, B), Self-demonstration (2612.20074, B), Memory evaluation (2612.21549, B), NeSyKC (2612.32773, B), EmbodiMind (2612.33875, B), Uni-MemRSI (uni-memrsi, B), RoboHarness · frozen VLA (2603.24060, C), SpaceMind (2604.14399, C), HoloAgent-0 (2606.23565, C), ABot-AgentOS (2607.10350, C), AGM (2608.29537, C), PRACTICE (2608.30760, C), 2AM (2609.11308, C), World state (2609.23841, C), RoboHarn-Evo (2609.37583, C), Plan First, Act Later (2610.29329, C), SimplEvo (2611.11509, C), EvoTER (2611.27797, C), EmbodiEvo (2612.03276, C), CARE-VLA (2612.05148, C), DrillMem (2612.06747, C), Social Harness (2612.08766, C), Safety memory (2612.16165, C), Sustained tasks (2612.21816, C), Emerge-ICL (2612.22199, C), Mind the Cache (2612.24836, C), Astra×RoboMME (2612.26742, C), Act to See (2612.27082, C)
- **OpenRobotHarness · RoboLab** (openrobotharness-robolab120) · 复评 2611.05155　逐局记录把重复成功率和实际耗时联系起来。重算原生分数时必须使用评测器对成功回合的计分规则。 ARP-Agent 在 RoboLab 主动改变规划延迟。新记录量化了等待成本，未控制延迟和物理配置，仍需保留前者的实验。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **STACK · RoArm** (stack-roarm) · 复评 2610.18867　真机记录可以区分当场编写技能和继承已有技能库。 EmbodiedEvo 冻结前期获得的技能和经验后做配对测试。STACK 多数空库开局，主要检验当场开发能力，仍需保留前者的迁移对照。
  - 补查线索　Continual RUA (2612.31068, A), SIMON (2612.35514, A), DIME (2608.04933, B), Harness distillation (2609.33378, B), CarryOn (2610.21453, B), RegHarness (2611.33739, B), SEEK (2611.33915, B), TouchMem (2612.01109, B), SnowBall (2612.05284, B), Self-demonstration (2612.20074, B), Memory evaluation (2612.21549, B), Lessons, Not Gradients (2612.27860, B), NeSyKC (2612.32773, B), EmbodiMind (2612.33875, B), Uni-MemRSI (uni-memrsi, B), RoboHarness · frozen VLA (2603.24060, C), SpaceMind (2604.14399, C), HoloAgent-0 (2606.23565, C), ABot-AgentOS (2607.10350, C), AGM (2608.29537, C), PRACTICE (2608.30760, C), 2AM (2609.11308, C), World state (2609.23841, C), RoboHarn-Evo (2609.37583, C), Plan First, Act Later (2610.29329, C), SimplEvo (2611.11509, C), EvoTER (2611.27797, C), EmbodiEvo (2612.03276, C), CARE-VLA (2612.05148, C), DrillMem (2612.06747, C), Social Harness (2612.08766, C), Safety memory (2612.16165, C), Sustained tasks (2612.21816, C), Emerge-ICL (2612.22199, C), Mind the Cache (2612.24836, C), Astra×RoboMME (2612.26742, C), Act to See (2612.27082, C)
- **SE3 RoboDojo Real** (se3-robodojo-real-astra) · 复评 2612.36158　真机记录量化了停止原因与终态验收之间两种方向的偏差。 LongRua-Mech 研究评测器何时关闭动作端口。SE3 只给真机结束代码，缺少对应原话，仍需检验评测器提前终止造成的观测偏差。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **OmniDive · Streaming** (omnidive-streaming) · 复评 2611.03103　同频率的两种流式执行产生悬殊结果。另一组留出实验显示，响应更快也可能没有改善恢复能力。 VLALagBench 改变移动盘子任务的更新频率。OmniDive 在同频下改变动作索引，两者揭示了不同的时序故障。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **RoboDive v2 · HexaShell** (robodive-v2-hexashell) · 复评 2610.23479　作者分列了各模式独有的成功数，并在双方都成功的起点比较时间，便于判断提速是否增加任务完成。 HexaShell 比较已训和留出任务上的学习迁移。RoboDive v2 把它当作运行基线，改变调度和推理强度。
  - 补查线索　X-Harness (2611.34778, S), OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), RUIBench (2611.31115, A), FoCo-WAM (2612.34891, A), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), RoboHarness-Zero (2611.30550, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **AirDive** (airdive-look-again) · 复评 2612.24820　从同一抓取状态继续执行，能区分保护已有成功和救回失败。人工注入的故障和自然告警支持不同处置。 Smoke Before Fire 在 200 个起点统计救回与损失。AirDive 筛选告警分歧，在相同抬升状态重放多种处置。两项实验回答不同的干预问题。
  - 补查线索　Zetta ζ (2608.16590, A), Recova (2610.01178, A), Diagnosis-Guided Adaptive Recovery (2611.04226, A), Tripwire (2611.27182, A), PCW (2611.36808, A), ActiveMoMa (2612.03729, A), Recovery practice (2612.18043, A), Online grading (2612.24607, A), StreamRUA (2612.26902, A), TreeHarness (2612.34417, A), PyRUA-Lean (2610.01939, B), Judgment-in-the-Loop (2611.30188, B), Skeptic (2611.33560, B), Trajectory diagnosis (2612.05648, B), PhysSelf (2612.14455, B), SpecRUA (2612.14929, B), ReCaP (2612.17848, B), PLAMI (2612.19034, B), Fast monitoring (2612.26338, B), EndoNav-RSI (2612.33033, B), AgentChord (2605.11951, C), RoboFoundry (2609.32862, C), Spotter (2609.36808, C), Cracking mobile control (2610.19600, C), LIBERO-10 frontier models (2610.30051, C), Agent on Guard (2611.30101, C), Task recovery (2612.06597, C), SEER (2612.09158, C), LabFixer (2612.16223, C), ReScope-H (2612.23704, C)
- **RoboParty · Action timing** (roboparty-pickup-timing) · 复评 2611.32233　日志可以追踪请求、有效回复和实际执行。仿真接近实时运行，但机械臂大部分时间保持原姿态。 RoboClock 在重放中计入推理成本。RoboParty 直接记录生效命令，只覆盖单项抓取，两个口径各有用途。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **JevStream-RUA** (mosi-spoken-corrections) · 复评 2612.26902　配对实验在完成数相同的情况下，分开测量语音识别、命令就绪、控制生效和确认转向。 StreamRUA 在十次改令中比较看门狗和推理强度。Mosi-AI 从语音起点计时，控制路径不同，不能直接比较秒数。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Demo2Sim2Target** (demo2sim2target-plug) · 复评 2609.34210, 2612.26425　按交付包对齐两个仿真器，发现换本地初态重测仍暴露不了的失败。 RLE-Bench 保留独立隐藏验收，插头实验在开发期间返回目标反馈，两者检验不同的隔离条件。 同一策略包在两个仿真器得分不同，未配对单次初态，无法取代 TwinTrial 的逐例真机复测。
  - 补查线索　123 Rounds (2609.31760, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **OpenDCAI Robodive** (robodive-handover) · 复评 2612.26902　相同总分下的成败互换，能检验动作交接究竟帮助了哪些任务。 StreamRUA 研究重规划时机，Robodive 固定循环后改变交接和提示内容，不能替代前者。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **X5 Tabletop audit** (x5-tabletop-audit) · 复评 2610.16782　同一记录同时保留开度与接触状态，能找出只按开度判定的误报。 LIBERO-Industry 检查初态已有工件，X5 检查物体移动后仍未松手的误报。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **BiGym 2.0** (2610.07594) · 复评 2603.22435, 2606.16458, 2607.00272, 2609.34210, 2611.12177, 2612.37604, 2612.38661　独立重复开发把产出好程序的概率与冻结后执行的可靠性分开。 RLE-Bench 仍提供跨任务的隐藏验收对照，BiGym 补充固定全身控制器下重复冷启动开发的变异。 BiGym 每次从空白项目开始开发，ASPIRE 直接检验跨任务的技能库积累。 BiGym 的工具比较还改变图像和状态权限，CaP-X 的代码训练对照仍需独立解读。 RHO 的多代代码库搜索与一次受限会话的冷启动开发预算不同。 Embodied First Exam 直接改变特权状态与重置权限。BiGym 固定冷启动预算，不能拆开这两类权限。 BoTBench 逐轮调整障碍任务。BiGym 独立开发三次，测到的波动与沿用旧程序的变化不同。 Robo-Pi 的 180 题对照包含 BiGym 任务，仍须单独检验其框架改变对总开销的影响。
  - 补查线索　123 Rounds (2609.31760, S), RSIJudge (2611.08318, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **DexTutor** (dextutor-study) · 复评 2609.27308, 2611.17394, 2611.41846, 2612.06252, 2612.07934　分别验收判据是否可信、教师是否稳健，以及学生从示范中能学到多少。 Agentic Data Curation 检验学生反馈如何改变整条生产流程，DexTutor 补充人工核验与示范来源对照。 DexTutor 的示范来源对照没有覆盖 Cléo 中按真机反馈修订仿真的过程。 DexTutor 测整条教师程序和学生学习曲线，Harness² 逐段替换能定位交接失效。 EmbodiedSWE 改变解法和场景增广，DexTutor 另测示范来源，学生训练协议不同。 Agentic-Teacher 对照在失败处接管和全程示范。DexTutor 比较操作员与程序的数据来源。
  - 补查线索　StED (2612.12927, S), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Primitive simulation models** (applied-primitive-simulation) · 复评 2612.00957, 2612.26114, 2612.38163　对接触密集任务，可把啮合条件做成可测的专用约束，减少稠密求解开销。 Litchi 研究由智能体开发求解器并由人审核物理行为，解析啮合规则提供特定任务的低成本对照。 螺纹啮合规则能揭示资产加载无法发现的错误。RoboSimReady 另有正常和损坏资产对照。 从基元迁到网格保留仿真内对照，实机校准仍须独立检验。
  - 补查线索　ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), WorldRUA (2612.38306, S), RUA-RSI (rua-rsi, S), TensorOrbit (tensororbit, S), WAMJET (2610.03797, A), EndoForge (2610.13376, A), BT-Agent (2610.13862, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), Multivac-RSI (2612.39353, A), Leap OS Preview (leap-os, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), OVOK (2611.32185, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **SkydivetoLab · Paired trials** (skydivetolab-report) · 复评 2611.31115　逐条记录可分开检查技能选择、按钮定位和控制器执行。 RUIBench 保留程序与动作接口的大范围对照。实验室报告补充两个起点上的按钮级回放。
  - 补查线索　X-Harness (2611.34778, S), OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), FoCo-WAM (2612.34891, A), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), RoboHarness-Zero (2611.30550, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **Simple-RUA** (simple-rua-rupo) · 复评 2611.18562　工具调用训练方案和评分代码说明稳定性检查会改变多少得分。 PEAR 保留固定起点切换任务的对照。Simple-RUA 在已知任务上更换起点，使用的工具接口也不同。
  - 补查线索　PyRUA-Coder 1.0 (2612.17172, S), PRIME (2612.33800, S), HARBOR (2606.08610, A), DexScale (2612.04162, A), PACE (2612.14682, A), ReSoccer (2612.28589, A), PEAR-Go (2612.29072, A), AuroRUA (2612.31345, A), ResetBot (2612.31359, A), CHEF (2612.33472, A), PARIS (2612.34830, A), Datum (2612.35146, A), World-model RL (2612.35592, A), Sim–real co-training (2604.13645, B), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), UniCraft (2611.26376, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), InSync (2612.04415, B), CADRE (2612.05022, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), FlashRobo (2612.36461, B), Robota-PD (robota-pd, B), TinyAstral (2610.41216, C), EmbodyAgent (2611.26196, C), Robo-MOPD (2611.30997, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C), GigaBrain-R0 (2612.26856, C)
- **RoboLumine · Robustness** (robolumine-robustness) · 复评 2612.24688　配对记录显示明显的视角优势，但单改控制增益时排序反转。 Think SteerACT Verify 单独移除策略历史。RoboLumine 同时改变多项输入，无法单独归因于记忆。
  - 补查线索　Grid · Agentic Robotics (2611.18359, A), RoboAgentLab (2611.39431, A), Anatomy of Embodied Agent Harnesses (2612.33998, A), Robo-Pi (2612.38661, A), SKIM (2612.39037, A), Who Improves the Robot? (2610.18842, B), RSI survey (2612.06775, B), MiniSkydive (2612.35593, B), Agentic Robot (2505.23450, C), Robot autonomy review (2508.05294, C), ALRM (2601.19510, C), Agentic robot control (2602.13081, C), Embodied robot cognition (2603.03148, C), Robot middleware (2606.09416, C), Agent survey (2610.20442, C), The Bitter Lesson (2610.25287, C), PAPAV (2610.30108, C), Physical-world testing (2611.22291, C), Agent functions (2611.39572, C), EVA (2611.39809, C), Agentic embodiment survey (2611.40518, C), Long-horizon agent study (2612.01746, C), LoEI (2612.05701, C), Agentic Policies (2612.06301, C)
- **AgentDexter** (agentdexter-report) · 复评 2612.30130　姿态和规划器两组独立对照能定位收益出现在哪一环。 DexSkydive 研究连续转笔控制和监视器。AgentDexter 在另一组物体上比较离散姿态选择和规划。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **RT-AgentBench** (rt-agentbench-timing) · 复评 2612.25287　最终全部完成时，监督器的采样相位仍会改变限时排序。 RUABench 在多个模型控制的任务中测量连续时钟效应。RT-AgentBench 用脚本控制单独检验扰动相位。
  - 补查线索　TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **LIBERO-Safety RSI** (libero-safety-rsi-regression) · 复评 2607.00272, 2612.13193　逐例转移表能发现安全完成次数增加时同时出现的新违规。 Robota-RSI 已展示技能修改后的配对退化。安全实验在不同程序和评分下补充独立接触违规记录。 安全回归只更换三个程序，不能重估 ASPIRE 跨来源任务的技能积累趋势。
  - 补查线索　AdaRSI (2610.20474, A), RAX (2610.22496, A), Grounded RSI (2611.39595, A), KARD (2612.01893, A), SCALPEL (2612.23648, A), UW-Evolve (2612.23990, A), RoboWeave (2612.38929, A), The Harness (2612.39739, A), RATs (2606.19419, B), Robo-COP (2610.09228, B), RoboArchitect (2610.42141, B), ReSkill (2611.10510, B), RoboACE (2611.13034, B), RoboEvo² (2611.34675, B), SCAR (2612.01225, B), NeuRobot (2612.10197, B), R²SI (2612.11024, B), OpenSauce (2612.17072, B), CoGrow (2612.18192, B), Code of Conduct (2612.38342, B), Role-VOI (2612.38641, B), SPM-Nav (2612.39390, B), EmbodiSkill (2605.10332, C), SHAPER (2608.11350, C), RegenHarness (2609.27612, C), RACaP (2609.29394, C), RoboFoundry (2609.32862, C), RoboSkill (2609.37810, C), EmbodiedRSI (2610.10498, C), CoEvolve (2610.23288, C), Self-evolving VLM harness (2610.29560, C), BioAgent (2610.41383, C), ESI (2611.18176, C), Embodied-Harness (2611.27689, C), ReWeave (2611.31053, C), RALLY (2611.37676, C), GigaEvo (2612.02290, C), Genie (2612.06958, C), SteeringRSI (2612.08756, C), RoboEden (2612.08837, C), Kinex (2612.12448, C), LoopROS (2612.16642, C), Thinker-RSI (2612.18668, C), SkillGEM (2612.25417, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **Real2Sim Solver · C17** (real2sim-c17-contact) · 复评 2607.19190　关闭碰撞的对照直接说明任意接触指标如何误判失败的交互。 Agentic Real2Sim 比较数百次重建回放。C17 补充单例接触干预，无法估计总体准确率。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Raiden (2612.36361, S), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **VLA Praxis** (vla-praxis-replay) · 复评 2612.06252　等预算实验把旧技能保留与当前开发分布上的表现分开。 Agentic Data Curation 研究学生失败如何指导修订。VLA Praxis 固定更新次数检验回放，但缺逐次和逐种子记录。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Qwen4 timing study** (qwen4-decision-timing) · 复评 2612.35234　相同决定搭配两种送达时间，可区分超时和决策错误。延长时限后优势几乎消失。 AsyncRUA 在 2,000 个配对起点上比较同步与异步执行。Qwen4 回放在另一组任务和时钟下分离决定送达时间的作用。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Embodied Bench MuJoCo** (embodied-bench-contact-audit) · 复评 2610.16782　配对结果说明仿真改动可能使任务得分下降，同时让更多成功轨迹通过接触检查。 LIBERO-Industry 区分初始库存与任务得分。本次审计在不同策略和目标下补充接触与重置敏感性证据。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Robot Success Audit** (dunk-test-audit) · 复评 2611.08318　配对训练结果显示，累计回报和末步得分都可能偏向没有完成物理事件的策略。 RSIJudge 检验开发者接触判据后是否仍满足原本意图。篮球实验直接核查模仿学习后的物理事件，两个阶段需分别评估。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **GlideRUA** (gliderua-study) · 复评 2612.14929　逐回合记录能定位实际发生抢占的任务，便于检验抢占究竟贡献了多少收益。 SpecRUA 由目标模型确认物理动作。GlideRUA 同时改变了观测、控制方式与动作确认权，保留原对照。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **GripDeck** (gripdeck-study) · 复评 2611.31115　冻结接口的配对实验区分了动作减少和仍不确定的任务收益，回放还能检查达标后是否失效。 RUIBench 比较更多接口。GripDeck 限定一种界面改动，补充配对动作数和持续达标检查。
  - 补查线索　X-Harness (2611.34778, S), OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), FoCo-WAM (2612.34891, A), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), RoboHarness-Zero (2611.30550, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **XR-1 recovery** (xr1-recovery-study) · 复评 2611.30550, 2612.05133　同一恢复状态的两种结局揭示，部分记为策略接管成功的案例在交接时已接近完成。 RoboHarness-Zero 在 200 对 RoboCasa365 场景上测干预并对照重发指令。此处比较同一恢复状态的结局，缺少直接续跑对照。 XR-1 的少量失败交还试验未配平剩余步数。RoboIntervene 的分叉条件对照仍有独立价值。
  - 补查线索　X-Harness (2611.34778, S), OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), RUIBench (2611.31115, A), FoCo-WAM (2612.34891, A), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **SafeLIBERO · AEGIS audit** (safelibero-aegis-audit) · 复评 2611.14115　独立移植覆盖 13 个策略，能直接检验更新执行步长记录后结论如何变化。 LEASH 研究权限检查。AEGIS 的独立评测过滤末端动作，干预位置和违规判定都不同。
  - 补查线索　CaP-Safe (2612.13899, A), VASO (2606.05395, B), SocialVLA (2610.02360, B), MARGIN (2611.32093, B), LEAP (2611.36564, B), PhysicalHarm (2612.10080, B), Bayesian-RUA (2612.22791, B), FleetAlign (2612.23083, B), Embodied refusal (2612.31228, B), SafeGate (2604.05427, C), DESPITE (2604.18463, C), RoboAbstention (2605.20544, C), SafeHarness (2609.20822, C), ArmedAgent (2611.11438, C), RoboVerify (2611.40769, C), ANCHOR (2612.02981, C), RAMP (2612.25795, C)
- **Ultrafast-Embodied** (ultrafast-embodied-study) · 复评 2612.10445, 2612.18627　分段计时能区分推理节省与动作间隔。数值检查失败提供了检验无损声明的反例。 Lento 原研究在 Franka 上检验实时监控，两组各完成 8/10。仿真的动作间隔对照无法替代这项真机证据。 Ultrafast 的不同硬件有不同人工参与程度，不能替代 Anydev-Auto 的同一硬件指导消融。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **ApxInf · GR00T** (apxinf-gr00t-study) · 复评 2612.20788　跨设备与精度的矩阵可作背景参考，汇总成功数无法判断哪些轨迹受影响。 APXInf-RACE 在 LIBERO-Pro 上优化云边路由。GR00T 移植测量本地执行，无法解释路由收益。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), AtomHarness (2612.22959, C)
- **EmbodiInfer · Kernel tuning** (embodiinfer-tuning) · 复评 2612.10445　八项可追溯的内核改动连接了智能体提案和整模型实测，揭示逐算子收益相加为何会高估提速。 Anydev-Auto 对照不同研发指导。EmbodiInfer 记录算子选择并验证具体策略，未单独消融开发者指导的影响。
  - 补查线索　ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), Litchi (2612.38163, S), WorldRUA (2612.38306, S), RUA-RSI (rua-rsi, S), TensorOrbit (tensororbit, S), WAMJET (2610.03797, A), EndoForge (2610.13376, A), BT-Agent (2610.13862, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), Multivac-RSI (2612.39353, A), Leap OS Preview (leap-os, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), OVOK (2611.32185, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **OmniDive** (repo-omnidive) · 复评 2611.03103　同频率的两种流式执行产生悬殊结果。另一组留出实验显示，响应更快也可能没有改善恢复能力。 VLALagBench 改变移动盘子任务的更新频率。OmniDive 在同频下改变动作索引，两者揭示了不同的时序故障。
- **AirDive · RGB-D** (repo-airdive) · 复评 2610.01939, 2612.05133, 2612.24820　从同一抓取状态继续执行，能区分保护已有成功和救回失败。人工注入的故障和自然告警支持不同处置。 Smoke Before Fire 在 200 个起点统计救回与损失。AirDive 筛选告警分歧，在相同抬升状态重放多种处置。两项实验回答不同的干预问题。 PyRUA-Lean 对照反馈工具的可用性，AirDive 在告警分歧后比较是否重试，介入点不同。 RoboIntervene 保存带交还条件的纠偏分支。AirDive 追踪未干预时本可完成的案例，未检验学回这些纠正的效果。
- **KnowinAgent-Uni Lite** (repo-knowinagent-uni-lite) · 复评 2612.01893　KARD 第二版明确标出了参赛智能体，并列出两种均值。将实现挂到既有论文即可。 KARD 已包含无跨局记忆的参赛版和复核技能实验。两组评测协议不同，应分别标注，共用已有评级。
- **Skydive StreamRUA** (repo-skydive-streamrua) · 复评 2612.26902　配对实验在完成数相同的情况下，分开测量语音识别、命令就绪、控制生效和确认转向。 StreamRUA 在十次改令中比较看门狗和推理强度。Mosi-AI 从语音起点计时，控制路径不同，不能直接比较秒数。
- **agentic-real2sim2real-dex** (github-wen-hanhsieh-agentic-real2sim2real-dex) · 复评 2609.34210　按交付包对齐两个仿真器，发现换本地初态重测仍暴露不了的失败。 RLE-Bench 保留独立隐藏验收，插头实验在开发期间返回目标反馈，两者检验不同的隔离条件。
- **SkydivetoLab** (skydivetolab) · 复评 2611.31115　逐条记录可分开检查技能选择、按钮定位和控制器执行。 RUIBench 保留程序与动作接口的大范围对照。实验室报告补充两个起点上的按钮级回放。
- **RoboDojo 22×50** (robodojo-22x50) · 复评 2609.24170, 2611.34778, supersonic-2026　旧复算仍有参考价值，现阶段无法从原表核查为独立研究。 42 项任务的 Astra 基准样本不同，不能填补这 22 项中的缺分。 旧表中仅部分 ID 有配对分数，无法替代 X-Harness 的跨模型运行方式比较。 SuperSONIC 展示真机全身控制，RoboDojo 缺失的仿真记录不能用来比较其接口。
- **AgentDexter** (agentdexter) · 复评 2610.23479, 2612.30130　姿态和规划器两组独立对照能定位收益出现在哪一环。 DexSkydive 研究连续转笔控制和监视器。AgentDexter 在另一组物体上比较离散姿态选择和规划。 AgentDexter 的工具配置改变，不能借其汇总成绩重新估计 HexaShell 的训练迁移效果。
- **Embodied Bench · Reset** (embodied-bench-calibration) · 复评 2610.16782, 2612.26114　配对结果说明仿真改动可能使任务得分下降，同时让更多成功轨迹通过接触检查。 LIBERO-Industry 区分初始库存与任务得分。本次审计在不同策略和目标下补充接触与重置敏感性证据。 Narcissus 依据实机回放校准接触。大样本模拟诊断仍缺对应的真机力测量。
- **Robota-SD · Earlier name** (robota-sd) · 复评 2611.18562, 2612.29072, robota-pd　将旧名和旧表挂回已有的 Robota-PD 评审。旧项目页已返回 404。 Robota-PD 保留 B。更名和权重标注没有补齐同感知接口消融或物理时延测量。 更新后的 PEAR 复现对照区分了训练预算和权重来源。它没有重新检验同初态换任务。 PEAR-Go 研究如何使用示范提供起点。新版蒸馏对照不能区分起点采样的作用。
- **Physical AI Safety · AEGIS** (physical-ai-safety) · 复评 2611.14115, 2612.31228　独立移植覆盖 13 个策略，能直接检验更新执行步长记录后结论如何变化。 LEASH 研究权限检查。AEGIS 的独立评测过滤末端动作，干预位置和违规判定都不同。 新结果计入执行步长和碰撞，授权拒绝的观测与接口对照仍需另读。
- **OCE** (2612.40243) · 复评 2607.00272, 2612.17072　复用的主要证据是节约开发成本。六次修订合计 855.3 秒，从头开发需 1,265.0 秒，两组最终只差一次成功。 OpenSauce 检验跨任务提供参考技能是否会帮倒忙。OCE 测的是需求改变后沿用程序能省多少开发成本，负迁移证据仍有独立价值。 ASPIRE 用留出任务衡量技能库规模效应，OCE 只给一份旧程序，测量的是修改成本。
  - 补查线索　ENPIRE (2606.19980, S), 123 Rounds (2609.31760, S), SimEX (2609.38982, S), Embodied First Exam (2611.12177, S), PEAR (2611.18562, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), EdgeRunner (2612.29497, S), Litchi (2612.38163, S), WorldRUA (2612.38306, S), RUA-RSI (rua-rsi, S), TensorOrbit (tensororbit, S), OpenRUA (2610.02459, A), WAMJET (2610.03797, A), EndoForge (2610.13376, A), BT-Agent (2610.13862, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), Grid · Agentic Robotics (2611.18359, A), RoboAgentLab (2611.39431, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), Multivac-RSI (2612.39353, A), Leap OS Preview (leap-os, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), SEAR (2610.18792, B), Compile Once, Run Cheap (2610.25114, B), ZAP (2610.35817, B), OVOK (2611.32185, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), SuperServo (2612.28275, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), SuperSONIC (supersonic-2026, B), RHO (2606.16458, C), VIA (2607.11119, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Kinex (2612.12448, C), Control design (2612.22550, C), SkillGEM (2612.25417, C)
- **Spatial Coding First Exam** (2612.39846) · 复评 2611.34778, 2612.31059　回放被拒的计划可以发现，重建方式改变了规划验收结果，实际执行却都能完成。 ExecWorld 维持 A。它改变建场修复时的执行反馈。新研究改变重建输入并检验冻结计划，未回答反馈能否改善未见交互。 少量真机演示中的调用次数补充了 X-Harness 的在线成本问题，无法估计救援成功率。
  - 补查线索　OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), RUIBench (2611.31115, A), FoCo-WAM (2612.34891, A), Agentic Real2Sim (2607.19190, B), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), ARSTAG (2609.24563, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), RoboHarness-Zero (2611.30550, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **BudgetMix** (2612.39999) · 复评 2611.17394, 2612.06252　目标不同，最省示范的采集方案也会变。评估时要同时记录全任务达标成本和预算用尽后的最大缺口。 Agentic Data Curation 保留 S。它根据学生错误修改生成程序和训练方案。BudgetMix 单独研究已有各来源下一批应各采多少。 按来源分配预算与挑选学生失败后缀是两项决策，尚无同一总预算下的联合比较。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **SwiftRTC** (2612.39884) · 复评 2611.03103　真机对照把动作连续性、时延和移动物体搬运联系起来。两种延迟接近的方式在切换跳变和成功次数上仍有差异。 VLALagBench 在移动盘子上改变注入延迟和更新频率。SwiftRTC 在真机传送带上观察到延迟相近、目标跳变不同的情况。两组实验互补，均未单独分离延迟效应。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Everett** (2612.40198) · 复评 2612.12927, 2612.26425, 2612.39173　同动作重放提供了对照，可以量化恢复起点的误差会造成多大的表观动作差异。 TwinTrial 用 419 次真机试验校验学习型评估器。Everett 检查回放能否保留模型自身的预测。分支完全可重复时，物理判定仍可能出错。 StED 比较分支训练与同交互预算独立采样。视频状态恢复时间不能预测策略收益。 Everett 能隔离恢复误差，DreamTamer 从同一初态换种子检查预测可靠性。两个误差来源要分开。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Virtual Hand** (2612.40013) · 复评 2610.12457, 2612.23888　在动作映射相同的条件下，策略看到的机械臂姿态决定了补偿能否生效。仿真器还可以在部署时为策略生成观测。 SpatialHarness 保留 A。它随执行更新仿真场景供智能体查询。Virtual Hand 改变固定策略的视觉和动作参考系，再用仿真消融单独检验重绘的作用。 INVAR 在训练时配对干净与扰动画面，虚拟手在推理时调整视图与动作。部署成本尚无直接比较。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Raiden (2612.36361, S), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), MolmoB0T (2603.16861, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), RebarSim (2609.20477, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **From Parts to Sim** (2612.39800) · 复评 2610.11322　把几何部件和刚体连杆分开，即使资产全部能加载，也能检查关节建模误差。真机结果进一步衡量生成数据的迁移效果。 USDCraft 保留 A。它对照两条资产流程在同一任务上训练出的策略。From Parts to Sim 在资产指标上比较生成器，只报告了自家生成数据的策略迁移效果。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Raiden (2612.36361, S), F4R (2609.35575, A), Video2World (2610.04432, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **InteractionGym** (2612.40251) · 复评 2612.32416　代码展示如何用未说完的请求构造监督样本，并把示范要求的响应时限与实际响应时间分开。 DuplexCUA-Bench 检查收到停止请求后，语音和界面操作是否停止。InteractionGym 提供生成示范时对事件可见性和仿真延迟的控制。机械臂脚本无法衡量部署后智能体的停止表现。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **Agentic-Teacher** (2611.17394) · 复评 2611.17394, 2612.04896, 2612.21809　新版明确了两种示范的训练预算，新增覆盖数据让人能区分可修复失败和最终入训样本。 PAT 维持 B。固定的编排器在评测时仍可调用工具，Agentic-Teacher 直接测试微调后的策略，并比较不同示范如何替换失败轨迹。 v3 更正八项 LIBERO 分数，均分从 87.8% 改为 89.8%。基座沿用采集回合，不能当成相同留出初态。保留 A 的依据是微调组等量数据下 89.8% 对 76.0%。 Conditional teaching 从头回放修补程序，仍能检验修复前缀能否重现。新版覆盖率只说明能否接管。
  - 补查线索　ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), Recova (2610.01178, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), RoboClaw (2603.11558, B), MolmoB0T (2603.16861, B), CaP-X (2603.22435, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Ego2Robot (2612.28251, B), Act-Observe-Rewrite (2603.04466, C), Harness VLA (2607.08448, C), Agent as Policy (2609.12541, C), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **DreamTamer** (2612.39173) · 复评 2610.15294, 2612.26425, 2612.34071, 2612.39173　反复预测能揭示结果波动，四次判断一致也可能全错。 TwinTrial 保持 S。它比较真机重复执行和策略闭环控制，检验的分歧来源与固定动作后只变视频生成种子不同。 新版增加署名，提取正文和表格一致。128 条记录的重复预测证据维持 B。 ProWorld 对照加入失败数据后的真机相关性。新版没有加入可替代这组对照的结果。 CoSiT 改变实机动作段数。重复生成四次固定动作视频无法估计节省多少真机试验。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **PyRUA-Dex** (2611.33144) · 复评 2612.07934, 2612.12927, 2612.28344　允许智能体保存并恢复中间状态，会改变它在一次研发中能攻克哪些阶段。验收用冻结程序从头跑整局。沙箱的状态恢复能力由此成为可直接做消融的研究变量。 Cléo 在标定后训练教师与学生。PyRUA-Dex 把中间恢复在程序搜索中的作用单列出来，无法替代学习策略修订仿真后的真机迁移证据。 StED 用同等交互量测分支蒸馏，PyRUA-Dex 则移除程序开发中的状态恢复，预算未等价。保留两种证据。 GrimoDex 同样交付可执行程序，四种通道上的最终结果无法单独识别中间状态恢复带来的收益。
  - 补查线索　ENPIRE (2606.19980, S), SimEX (2609.38982, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), EdgeRunner (2612.29497, S), Litchi (2612.38163, S), WorldRUA (2612.38306, S), RUA-RSI (rua-rsi, S), TensorOrbit (tensororbit, S), EmbodiedSWE (2609.27308, A), WAMJET (2610.03797, A), EndoForge (2610.13376, A), BT-Agent (2610.13862, A), RAX (2610.22496, A), RoboAuto (2610.36533, A), PyRUA-DataFarm (2611.05320, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), BennuFork (2612.07080, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), RDUA (2612.30328, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), Multivac-RSI (2612.39353, A), Leap OS Preview (leap-os, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), AgenticRobotics (2608.07555, B), R2S-Eval (2609.03276, B), FIND (2609.32069, B), Astra transfer (2609.38537, B), PyRUA-Lean (2610.01939, B), Compile Once, Run Cheap (2610.25114, B), OVOK (2611.32185, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), AGCCD (2612.23116, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Agent as Policy (2609.12541, C), RAPID (2609.30249, C), Skill2Real (2610.02788, C), Self-Building Labs (2610.23826, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C)
- **RoboRSI** (2610.12424) · 复评 2607.00272, 2612.13193　论文分别统计新增成功和丢失的成功。公开的跨任务验收函数按使用过该技能的任务比较成功数，数量持平仍可能掩盖成败互换。 Robota-RSI 改的是整套执行框架，在 340 个开发回合上对照。RoboRSI 在 600 对测试里开关组合技能。两者都能看到损失，改动对象和测试集不同。 RoboRSI 直接开关组合技能，未分离不同规模技能库的影响。ASPIRE 的规模对照依然关键。
  - 补查线索　ENPIRE (2606.19980, S), AdaRSI (2610.20474, A), RAX (2610.22496, A), Grounded RSI (2611.39595, A), KARD (2612.01893, A), SCALPEL (2612.23648, A), UW-Evolve (2612.23990, A), RoboWeave (2612.38929, A), The Harness (2612.39739, A), CaP-X (2603.22435, B), RATs (2606.19419, B), RoboHarness memory (2607.18060, B), ETA (2608.03924, B), Robo-COP (2610.09228, B), RoboArchitect (2610.42141, B), ReSkill (2611.10510, B), RoboACE (2611.13034, B), RoboEvo² (2611.34675, B), SCAR (2612.01225, B), NeuRobot (2612.10197, B), R²SI (2612.11024, B), OpenSauce (2612.17072, B), CoGrow (2612.18192, B), Code of Conduct (2612.38342, B), Role-VOI (2612.38641, B), SPM-Nav (2612.39390, B), RoboHarness · frozen VLA (2603.24060, C), EmbodiSkill (2605.10332, C), SHAPER (2608.11350, C), RegenHarness (2609.27612, C), RACaP (2609.29394, C), RoboFoundry (2609.32862, C), RoboSkill (2609.37810, C), EmbodiedRSI (2610.10498, C), CoEvolve (2610.23288, C), Self-evolving VLM harness (2610.29560, C), BioAgent (2610.41383, C), ESI (2611.18176, C), Embodied-Harness (2611.27689, C), ReWeave (2611.31053, C), RALLY (2611.37676, C), GigaEvo (2612.02290, C), Genie (2612.06958, C), SteeringRSI (2612.08756, C), RoboEden (2612.08837, C), Kinex (2612.12448, C), LoopROS (2612.16642, C), Thinker-RSI (2612.18668, C), SkillGEM (2612.25417, C), PhysicalRSI 1.0 (source-physicalrsi-1-0-recursive-self-harn, C)
- **SketchMate** (2610.41844) · 复评 2612.34830　几何无干涉的方案在接触后也可能失败。分开记录两类结果，才能看出近距离复查改善了哪一步。 PARIS 在真机插接中检验训练期纠正。理想深度下的近距离复查没有回答接触失误如何恢复、撤掉教师后表现如何。
  - 补查线索　X-Harness (2611.34778, S), OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), RUIBench (2611.31115, A), FoCo-WAM (2612.34891, A), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), RoboHarness-Zero (2611.30550, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **LoopRUA · PhyRC** (looprua-phyrc) · 复评 2609.31760, 2612.07080　作者统计了低成本筛查与新布局整局验收意见相反的案例，并把冻结程序交给外部裁判。 123 Rounds 记录 57 项修改通过后冰箱任务仍为 0/486。LoopRUA 统计的是另一项有人工指导任务中的否决数，无法据此断定冰箱失败原因或整局验收能挽回多少次。 BennuFork 在冻结程序后重复同布局真机试验。LoopRUA 的新布局整局测试没有测量这种波动。
  - 补查线索　ENPIRE (2606.19980, S), SimEX (2609.38982, S), Harness² (2611.41846, S), USDCraft v2 (2612.03411, S), Cléo (2612.07934, S), Robota-RSI (2612.13193, S), PyRUA-Coder 1.0 (2612.17172, S), RUABench (2612.25287, S), EdgeRunner (2612.29497, S), Litchi (2612.38163, S), WorldRUA (2612.38306, S), RUA-Arena (rua-arena, S), RUA-RSI (rua-rsi, S), TensorOrbit (tensororbit, S), EmbodiedSWE (2609.27308, A), OpenRUA (2610.02459, A), WAMJET (2610.03797, A), EndoForge (2610.13376, A), BT-Agent (2610.13862, A), RAX (2610.22496, A), RoboAuto (2610.36533, A), Code-as-Policy retry study (2611.06863, A), ACE-CaP-0 (2611.16872, A), Anydev-Auto (2612.10445, A), OPAL for VLA (2612.22083, A), COHERE (2612.27471, A), LOGIC (2612.30258, A), RDUA (2612.30328, A), HiPhys-RSI (2612.35965, A), VSAP (2612.36946, A), AgenDexGrasp (2612.37328, A), BoTBench (2612.37604, A), Multivac-RSI (2612.39353, A), Leap OS Preview (leap-os, A), RoboClaw (2603.11558, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Compile Once, Run Cheap (2610.25114, B), CaPtain (2610.40799, B), AMP1 (2611.09892, B), OVOK (2611.32185, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), SpecRUA (2612.14929, B), AGCCD (2612.23116, B), GrimoDex (2612.28344, B), CyberStudio (2612.30179, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), AALS-1T (2612.35284, B), RHO (2606.16458, C), Skill2Real (2610.02788, C), COAP (2610.12369, C), Self-Building Labs (2610.23826, C), Uni-Robot-Agent (2611.01560, C), Physical-world testing (2611.22291, C), Lab automation coding (2612.00384, C), GigaEvo (2612.02290, C), Control design (2612.22550, C)
- **RoboDive v3** (robodive-v3-motion-gaps) · 复评 2610.23479　代码和逐次事件能分开核算等待视觉选择完成的时间与两段动作之间的间隔。 HexaShell 的迁移结果与两段成功动作日志检验的问题不同。v2 和 v3 同时改变模型和布局数，也不能直接比较。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **RUA Harness · Layouts** (rua-harness-layouts) · 复评 2612.23105　示范迁移后相近的总分掩盖了任务覆盖差异，换位测试暴露了常规起点难以发现的失败。 Planner context 固定动作示范，比较规划器文本和仿真标签。本组实验同时涉及输入表示和示范增广，且没有在线规划器，能补充覆盖差异，无法分离规划反馈的收益。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **LIBERO 40 · Reconstruction** (libero40-reconstruction-replay) · 复评 2607.19190, 2612.26114　复位通过后，同一动作的接触结果仍会双向翻转。逐任务记录能区分视频证据不足和物理回放失配。 Agentic Real2Sim 保留 B。它用真实 DROID 录像和回放评审验证重建。LIBERO 对照使用仿真输入，测量借助特权信息重建后目标判定的变化。 Narcissus 以真机接触回放校准。LIBERO 的 12 次成败互换揭示仿真重建误差，仍没有真机接触对照。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Raiden (2612.36361, S), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **SPAR · LIBERO recheck** (spar-libero-independent) · 复评 2612.22941　第三方逐局记录让人能算出，论文与默认评测器的决策轮数差异实际影响了几次成功。 Native control 保留 B。原研究明确留出 RoboDojo 布局，本次核查的是发布的 LIBERO 模型。决策轮数上限不足以解释两组得分差异。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Qwen · Robot history** (qwen-robot-history-sweep) · 复评 2611.16009　这组对照揭示了诊断指标的局限。重复动作减少、发生抓取的回合变多，完整任务仍全部失败。 JustRUA 保留 C。它同时改变了动作截断与历史保留。Qwen 对照固定短时限、改变历史内容，没有整局成功可用于排序。
  - 补查线索　Continual RUA (2612.31068, A), SIMON (2612.35514, A), DIME (2608.04933, B), Harness distillation (2609.33378, B), EmbodiedEvo (2610.18867, B), CarryOn (2610.21453, B), RegHarness (2611.33739, B), SEEK (2611.33915, B), TouchMem (2612.01109, B), SnowBall (2612.05284, B), Self-demonstration (2612.20074, B), Memory evaluation (2612.21549, B), Lessons, Not Gradients (2612.27860, B), NeSyKC (2612.32773, B), EmbodiMind (2612.33875, B), Uni-MemRSI (uni-memrsi, B), RoboHarness · frozen VLA (2603.24060, C), SpaceMind (2604.14399, C), HoloAgent-0 (2606.23565, C), ABot-AgentOS (2607.10350, C), AGM (2608.29537, C), PRACTICE (2608.30760, C), 2AM (2609.11308, C), World state (2609.23841, C), RoboHarn-Evo (2609.37583, C), Plan First, Act Later (2610.29329, C), SimplEvo (2611.11509, C), EvoTER (2611.27797, C), EmbodiEvo (2612.03276, C), CARE-VLA (2612.05148, C), DrillMem (2612.06747, C), Social Harness (2612.08766, C), Safety memory (2612.16165, C), Sustained tasks (2612.21816, C), Emerge-ICL (2612.22199, C), Mind the Cache (2612.24836, C), Astra×RoboMME (2612.26742, C), Act to See (2612.27082, C)
- **RUA Leaderboard · LIBERO** (rua-leaderboard-libero) · 复评 2612.17172, 2612.21840, 2612.22941, 2612.29072　逐样本公开记录让人能追查总分接近时哪些布局的结果不同，还能把退出码与仿真判定对照。 TurboRUA 维持 C。新表中仅 RL 通过 176 个编号，仅 SFT 通过 128 个。每个编号各测一次，也没有配对耗时，仍无法分离训练因素和速度影响。 排行榜共享起点能比较错误分布，无法独立测出保留推理标注的训练收益。 新表重现同批 1,530 次成功，训练与评测起点有重叠，未提供新的留出检验。 榜单与本轮 SPAR 复核共享 2,000 局，未增加第二次复现实验。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Epoch AI · RoboDojo audit** (epoch-robodojo-audit) · 复评 2609.24170, 2610.02459, 2612.19531　逐任务反例与排名反转共同揭示了评测协议变化对智能体比较的影响。 Astra 早期试验保留 B。原文 22.48% 为计入两项专项重测后的五类等权成功率。动作接口一致，等待逻辑、提示和调用上限仍有差异。 OpenRUA 研究机器人接口权限，审计中评分规则和任务专用设置造成的偏差不能归因于接口。 CurrentDojo 在真机上分别测搜索与抓取，仿真排序和按键的重测不改变真机结论。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **LightManip-0** (lightmanip-0) · 复评 2612.30380　固定权重后仍能看到平均分掩盖的单项退化。报告还说明了异步训练中未完成的采样组如何继续使用旧策略。 Executable but Not Composable 保持 A。它固定中间状态和动作噪声，分离阶段衔接时的指令效应。LightManip 变化的是整项任务的计划细节。
  - 补查线索　MXI SimWorld (2612.04911, A), RehearseBot (2612.24939, A), VerifLM (2611.03268, B), World In-Context Learning (2611.12885, B), Rehearsal (2612.04330, B), Hill climbing (2612.05579, B), Digital twin (2612.12095, B), Bri4Dge (2612.19475, B), Belief-grounded reasoning (2612.37187, B), Trial-and-error planning (2602.21198, C), VAP-TAMP (2604.26988, C), GAVEL (2609.19315, C), World Action Agent (2609.29964, C), TAMPAgent (2611.03584, C), WASD (2612.02446, C), ReasonGrasp (2612.16436, C), Visual Thought (2612.19032, C), ARISE (2612.24235, C)
- **RoboRSI · Admission checks** (roborsi-episode-gates) · 复评 无　原任务至少成功一次，且成功数不低于旧版。共享技能检查默认另选两个调用过该技能的任务。 只核验本轮 RoboRSI 的验收逻辑，旧作沿主条目复评。
- **InteractionGym · LIBERO timeline** (interactiongym-arm) · 复评 无　两种模式都回放 17 次移动和一次停止，动作到达时间预先写在脚本里。 只核验本轮 InteractionGym 的脚本时间线，与旧作的比较见主条目。
- **PyRUA-Coder · LIBERO outcomes** (pyrua-coder-libero-rows) · 复评 2612.17172　在 2,000 条记录中，67 次 finish 终止没有成功，23 次触及步数上限却成功。 原始 2,000 局能区分终止与得分，但未控制训练配方，保留原消融的 A。
- **PEAR-Go · LIBERO rollouts** (pear-go-libero-rollouts) · 复评 2612.29072　按提交记录复算，2,000 局成功 1,530 次，与论文一致。 补录图像来自回放，不可视作新的闭环策略试验，按示范选择起点的对照仍有效。
- **Cardea** (2612.27229) · 复评 2607.19190, 2611.30188, 2612.06252, 2612.29072, 2612.38068, 2612.38306　同一起点跑八局，固定指令和扩散噪声，改变门控探索。成功二至六次的候选场景留池。这个训练设计可借鉴，现有对照无法估算筛选本身的贡献。 WAM-Guard 改变采样噪声后，200 个起点中有 13% 的结果翻转。Cardea 组内固定该噪声，改动门控。前者仍能检验监测信号对噪声有多敏感。 Judgment-in-the-Loop 判断何时交给上层接管并如何复用干预片段。Cardea 在单个策略内部调节注意力，没有对照接管决策。 Agentic Data Curation 根据学生失败修改数据生成程序和训练。Cardea 的固定成功次数规则只决定哪些场景留在训练池，未单独消融筛选收益。 WorldRUA 在执行前显式预演并恢复局部场景。Cardea 在训练时用物理仿真，部署时只调模型内部的权重，不能替代动作预演的对照。 Agentic Real2Sim 以回放检验 DROID 场景。Cardea 只在一个重建工作台比较策略，未给出独立的重建精度，无法更新迁移判断。 PEAR-Go 用示范选择练习起点。Cardea 按组内成败保留起点，但没有固定总采样量与随机池对照，两种选择方法尚无法排序。
  - 补查线索　StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Cardea · Scene selection** (cardea-grpo-scenes) · 复评 无　配套代码只核对本次补录的 Cardea。场景、接管和真机对照见论文复评。
- **Nanolize** (2612.10354) · 复评 2611.08318, 2611.36808, 2612.00957, 2612.38163　在原程序逐项禁用功能，先测验收器能否发现缺失。隐藏的必过与必败样例检查运行器，判定绑定被测版本。 RSIJudge 比较机器人开发时判据可见性。Nanolize 测软件验收能否发现功能缺失，反馈权限不同，无法重估公开机器人判据的影响。 Nanolize 先验证测试能否发现功能消失。Litchi 仍需要面向新求解器的物理约束和下游运行。 原程序故障注入可检验测试灵敏度，RoboSimReady 还对完整与损坏资产测试可操作性。 PCW 在机器人运行时破坏已达成子目标，测试能否发现并恢复。软件测试失效与实际恢复的证据不同。 Epoch 的任务反例能揭示判分器漏检。Nanolize 则在冻结验收前对每项功能做破坏测试。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **RoboCodeVerse** (2612.10470) · 复评 2612.00957, 2612.03411　在 60 个合格资产上，验收器对四类严重故障全部报出，却只报出 31.7% 的凸包合并问题，原样复制重测也拒绝 11.7%。故障注入要配合原样对照。 RoboSimReady 追踪资产加载进房间后能否使用。RoboCodeVerse 增加生成环节的干预和下游训练，二者验收对象不同。 USDCraft v2 测修改生成流程后对留出物体的迁移。RoboCodeVerse 的成组工具对照与下游训练没有重复这种多轮迁移检验。 From Parts to Sim 仍提供真机迁移证据。RoboCodeVerse 的新对照分离资产生成工具包的影响，跨引擎结果仅覆盖已通过的交互。
  - 补查线索　RoboUniverse-10K (2611.31002, S), Raiden (2612.36361, S), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **CAESR-Bench** (2612.19738) · 复评 2607.19190　仿真题将六个公开演示排除在评分之外。另用六个常规和六个挑战控制程序对照隐藏数值，重点计入表现最差的四分之一观测单元。 Agentic Real2Sim 对照 DROID 原始交互。CAESR 增加换输入后的隐藏响应，数据和判据不同。
  - 补查线索　RLE-Bench (2609.34210, S), Embodied First Exam (2611.12177, S), RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Raiden (2612.36361, S), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), HexaShell v4 (2610.23479, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), PneuTac (2609.38418, B), RPG (2610.02204, B), SEAR (2610.18792, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), HexaAnything (2609.35432, C), Agentic RSR (2610.10479, C)
- **WorldSolver** (2610.08720) · 复评 2612.38163　管道膨胀看似合理，节点力平衡仍可能出错。连续轨迹残差能揭示抽帧观察遗漏的错误。 Litchi 研究何时需要新求解器及历史实现的复用。WorldSolver 测独立求解器，没有机器人策略迁移对照。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **PhysVideo** (2612.03471) · 复评 2610.09254　渲染后重新测加速度、周期和回弹比例，可以检验交付画面是否保留仿真的运动。 RoboRender 测生成视频训练的机器人策略能否迁移。画面和仿真轨迹一致仍不能说明下游收益。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Real2SimLab** (2611.34849) · 复评 2610.26848　两种重跑检查有助于区分开发环境依赖和输出随机性，物理准确性仍要另测。 PhysRSI-Eval 改变交付给未见布局的资料。Real2SimLab 核验相同交付物重跑能否一致。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Raiden (2612.36361, S), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **ChronoAgentic** (2605.14398) · 复评 2612.38163　先做无渲染物理检查，失败可提前终止。通过后再依次查静帧和视频，在不同成本下定位问题。 ChronoAgentic 按成本安排检查。视频裁判不能替代 Litchi 扩展仿真器后的下游测试。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Text2Sim** (2609.36593) · 复评 2612.38163　只读评审可要求返修，也可因证据不足保留判断，让开发过程能辨认尚无结论的案例。 Text2Sim 评审基于已有工具生成的仿真。其加权打分没有解决 Litchi 中新增求解器的验证问题。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **SimReadyBench** (simreadybench-n100) · 复评 2612.00957　46 项强制规范全过时，重建关节仍可能与参考物差距很大。各项得分应同时报出测量覆盖数。 SimReadyBench 比对 OpenUSD 重建与参考物。RoboSimReady 检验场景中交互与可达性，两者覆盖不同。
  - 补查线索　RoboUniverse-10K (2611.31002, S), Raiden (2612.36361, S), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **GPUPhysBench** (2609.35639) · 复评 2612.38163　用正常舍入差异和人为错误校验容差，再逐次检查碰撞时刻，能发现整体误差掩盖的漏碰。 Litchi 验证求解器复用和真机迁移。GPUPhysBench 只检验指定数值步骤，未测跨任务复用，保留 Litchi 原评级。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **PhysCodeGym** (2610.17288) · 复评 2612.00957　让物体碰到原轨迹避开的障碍，可检验画面里的几何体是否影响运动。配对对照还能证明探针有能力测出缺失的响应。 RoboSimReady 在两个引擎中验证机器人能否到达并打开目标。PhysCodeGym 在单引擎重建中增加接触对照，未检验机器人整任务，保留原评级。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **PhysCodeBench** (2604.23580) · 复评 2612.32182　将专家断言与场景程序分别移植，才能测量跨引擎后物理行为保留多少。现有数据尚不足以算出这一比例。 Hidden Solver Dependencies 固定生成程序再改变逆解器行为，追查结果分歧。PhysCodeBench 更换引擎并适配代码生成，无法单独识别求解器效应，保留原评级。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ArtiLogic** (2612.20635) · 复评 2612.00957　根据说明书制定的测试在构建前冻结，构建者看不到完整测试。咖啡机程序给出了预期输出，但显示屏被窗口遮挡，画面仍是黑的。 RoboSimReady 在两个引擎上用刻意破坏的资产校验验收器。ArtiLogic 增补单一引擎内的操作序列和联锁测试，保留原评级。
  - 补查线索　RoboUniverse-10K (2611.31002, S), Raiden (2612.36361, S), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **Artisan** (2610.13947) · 复评 2612.03411　合理的机构也可能让示范迁移失败。原示范按滑动按钮开壶盖，生成的铰接按钮需要不同的操作。 From Parts to Sim 仍能对照匹配关节误差并提供真机测试。Artisan 补充仿真中从物理可行到成功采集的损失，保留原评级。 Artisan 的示范产出率揭示资产合格后仍有损失。USDCraft v2 的多轮生成器修改仍是独立证据。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Raiden (2612.36361, S), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **DiagGen** (2609.23103) · 复评 2607.19190　智能体选点抓取，观察位移和释放后的响应，再把故障交给分割、材质推断或网格处理环节。动态测试发现了静态分数漏掉的退步。 Agentic Real2Sim 保留更大规模的刚体回放证据。DiagGen 的场景展示同时换了资产和仿真器，无法区分各自贡献，保留原评级。
  - 补查线索　RoboUniverse-10K (2611.31002, S), RoboSimReady (2612.00957, S), Raiden (2612.36361, S), F4R (2609.35575, A), Video2World (2610.04432, A), USDCraft (2610.11322, A), Real2Worlds2Real (2611.31098, A), SimNet++ (2612.13621, A), 3DSceneBench (2612.25847, A), Narcissus (2612.26114, A), Act, Observe, Evolve (2612.28265, A), Metamorphysics (2612.29337, A), ExecWorld (2612.31059, A), VibeArena (2612.32424, A), CoSiT (2612.34071, A), TensorAxiom (tensoraxiom, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RESET (2611.31894, B), Code2RSI (2611.40749, B), DemoEvo (2612.19550, B), InSpatio-R2S2R (2612.21930, B), ScenePress (2612.33100, B), LLScenes (2612.34577, B), PerceptTwin (2606.04226, C), Agentic RSR (2610.10479, C)
- **SimAudit** (2611.25179) · 复评 2611.08318, 2611.36808　自动构造的反例可用于判分器回归测试。对同一批延长执行的轨迹双重判分，能看出哪些缺陷影响实际运行的策略。 Epoch 的名次变化涉及重跑规则和评测配置。SimAudit 对延长执行的同一批轨迹双重判分后排名未变。两项审计各涉及 11 个 RoboDojo 任务，任务集合是否相同仍待核对。 SimAudit 在同一次展开上换判据。RSIJudge 改变开发者看到的判据，重放条件与训练条件必须分开。 SimAudit 修正外部判分，PCW 检验智能体是否发现环境破坏并恢复。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Faster and Better?** (2609.37771) · 复评 2611.03103　一处补足过程要求，一处放宽多余条件，都能逆转单项任务中加速方案的表面优势，可直接指导推理引擎的回归测试。 Ultrafast-Embodied 保留了含相机采集的等待时间和数值检查证据。π₀.₅ 审计提示应复核任务收益，未直接测试 Lento 或 GR00T 的运行时。 更改瓶子入桶的评分规则会影响缓存策略排名。VLALagBench 直接干预推理延迟和更新频率。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **SimuGuard** (2610.41857) · 复评 2612.00957, 2612.32182　同一物理异常既可能制造成功，也可能导致失败。局部干预、无异常对照和修复后重新闭环三组证据说明，评测平台需要能把物理误差与策略误差分开。 MuJoCo 审计大规模测量重置、控制与接触改动的共同影响。SimuGuard 用录制输入单独追溯 PhysX 碰撞检测错误。两种证据都支持在任务得分外复核接触质量。 SimuGuard 以局部接触干预检查物理异常，RoboSimReady 验证场景资产和任务可达性，仍需两类检查。 固定动作局部修改碰撞响应，与程序冻结后换逆解次目标引发的分歧来源不同。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), HexaShell v4 (2610.23479, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), URAI (2609.39018, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), HexaAnything (2609.35432, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Nano Code2Video** (nano-code2video) · 复评 2612.38163　后续实现增加仿真检查，和论文的软件重写实验分开记录。 步长收敛和画面对齐可作为诊断，不能证明物理参数正确，仍需 Litchi 的下游测试。
- **Versal** (versal) · 复评 2609.24170, 2610.02788, 2611.30188, 2611.34778　规划器可让语言策略执行常规动作，持续监控进度，必要时直接接管。系统级对照中最明确的变化是减少调用，整局净增六次成功。 X-Harness 改变规划器入场时机。Versal 整体比较两套系统，无法单独量出改令或接管的贡献。 原版 Astra 用 2,100 局且部分任务重测。Versal 对照只取三个布局，不能从两篇分数估算 Astra 的版本变化。 Versal 展示运行中接管。Judgment-in-the-Loop 还把干预用于下一轮微调，保留对后续策略的独立证据。 Skill2Real 对照不同技能接口的真机结果。Versal 的单次桌面整理计时无法替代该对照。
  - 补查线索　PEAR (2611.18562, S), OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), RUIBench (2611.31115, A), FoCo-WAM (2612.34891, A), MolmoB0T (2603.16861, B), ABC-Sim (2606.27375, B), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), Hi Robot (2502.19417, C), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), RoboHarness-Zero (2611.30550, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **VersalScope** (versalscope) · 复评 2612.05133, 2612.35138, 2612.38776　评测把动作方式与完成结果分开，并在三个本体上复测共享任务。物体到位不足以判断策略到底用了什么工具。 IFRoboEval 已测分支反转。VersalScope 另有跨本体共享任务和预置恢复状态。两者的双向通过标准不同。 VersalScope 直接提供失败后的状态和纠正目标。RoboIntervene 另有何时归还控制的轨迹证据。 跨本体智能体评测保留各套件协议。VersalScope 用共享任务检验同一策略，未测自主宣告完成。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **How-level instructions** (2610.21251) · 复评 2612.12919, 2612.15277, 2612.23105　反向纠正检验恢复是否依赖建议内容。只看改令后成功的次数，无法判断策略有没有听懂。 Steer-S1 变换引导通道。这里比较语言内部的方向与随机重试，没有替代框和轨迹的对照。 PreFlight 在动作采样时注入空间目标。纠正与反向提示的对照只操作语言，不包含这种空间引导。 Planner context 测训练文本和部署指令的匹配。冻结模型重试不能回答用哪种文本训练更好。
  - 补查线索　X-Harness (2611.34778, S), OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), RUIBench (2611.31115, A), FoCo-WAM (2612.34891, A), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), Hi Robot (2502.19417, C), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), RoboHarness-Zero (2611.30550, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **ECT** (2609.39971) · 复评 2611.18562　保持指令不变而改变所需动作，可以检查策略是否仅凭文字复用熟悉路径。大部分改善来自布局覆盖。 PEAR 从同一起点更换任务，ECT 保留原指令改变抓取路径，检验不同的捷径。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **Same Goal, Different Words** (2610.16242) · 复评 2612.38776　同义改写后仍应做到，继续执行后还要保持。应把实际移动对象与位置关系一起记录。 IFRoboEval 改变要求。同义改写检验要求不变时的行为稳定性。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ZETA** (2609.02546) · 复评 2612.31577　本体是否见过、任务是否见过需要分开记录。熟悉硬件上的新任务也可能被称为零样本。 CORES 采样多种生成本体。ZETA 直接替换目标本体数据，检验另一种依赖。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **RoboDojo** (2607.04434) · 复评 2609.24170, 2611.08318　这是两组精简或改编评测的原始协议。原版把完成率与部分进度分开，每项任务分配的起点也更多。 历史 Astra 评测含专门重测的任务。原始基准界定任务和能力维度，不能替后来的重测作裁断。 RoboDojo 定义原始得分与进度。RSIJudge 研究公开判据后是否出现投机，仍需额外验收。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **ETA0** (2612.40976) · 复评 2608.03924, 2611.18562　实验把没有新指令的恢复与照着纠正指令执行分开。既要记录首次错误动作，也要记录最终恢复。 PEAR 固定起点换指令。ETA0 保持指令，在执行中移动物体。两者工具和评测预算也不同。 ETA0 在保留接口时改变模型权重。ETA 的成功经验复用实验检验了另一种改进来源。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ABC-Sim (2606.27375, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Tactile-ETA (2610.27613, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **MOSAIC** (2612.27226) · 复评 2612.21549, 2612.32650　目标在观测之后才给出时，改变交给技能的历史能区分没找到信息和没用好信息。 可恢复性实验测改令后还剩多少动作余量。MOSAIC 检验请求到来前的证据能否保留下来。 MOSAIC 换入标注历史，评估模型如何利用过去画面。长期任务间记忆复用仍需独立比较。
  - 补查线索　Continual RUA (2612.31068, A), SIMON (2612.35514, A), RoboMemArena (2605.10921, B), DIME (2608.04933, B), Harness distillation (2609.33378, B), EmbodiedEvo (2610.18867, B), CarryOn (2610.21453, B), RegHarness (2611.33739, B), SEEK (2611.33915, B), TouchMem (2612.01109, B), SnowBall (2612.05284, B), Self-demonstration (2612.20074, B), Lessons, Not Gradients (2612.27860, B), NeSyKC (2612.32773, B), EmbodiMind (2612.33875, B), Uni-MemRSI (uni-memrsi, B), RoboHarness · frozen VLA (2603.24060, C), SpaceMind (2604.14399, C), HoloAgent-0 (2606.23565, C), ABot-AgentOS (2607.10350, C), AGM (2608.29537, C), PRACTICE (2608.30760, C), 2AM (2609.11308, C), World state (2609.23841, C), RoboHarn-Evo (2609.37583, C), Plan First, Act Later (2610.29329, C), SimplEvo (2611.11509, C), EvoTER (2611.27797, C), EmbodiEvo (2612.03276, C), CARE-VLA (2612.05148, C), DrillMem (2612.06747, C), Social Harness (2612.08766, C), Safety memory (2612.16165, C), Sustained tasks (2612.21816, C), Emerge-ICL (2612.22199, C), Mind the Cache (2612.24836, C), Astra×RoboMME (2612.26742, C), Act to See (2612.27082, C)
- **Kairos 3.2** (2612.00978) · 复评 2611.30188, 2611.34778　这里固定执行策略，比较有无监督器。Versal 则固定上层模型，比较有无执行策略。两组对照分别回答协作两侧的增益。 Judgment-in-the-Loop 还检验如何利用干预片段改进后续策略。Kairos 固定权重比较运行时监督，两种结果分别保留。 Kairos 同一权重接入监督器提升平均成功率。X-Harness 还直接改变模型调用时机，仍是调度开销对照。
  - 补查线索　PEAR (2611.18562, S), Recova (2610.01178, A), OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), RUIBench (2611.31115, A), FoCo-WAM (2612.34891, A), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), AgenticRoboRL (2610.28589, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), Harness VLA (2607.08448, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), Spotter (2609.36808, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), Direct control (2610.28259, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), RoboHarness-Zero (2611.30550, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **InstructMove** (2608.22990) · 复评 2612.08560　在同一场景分别改换目标和移除有效指令，可以区分选错目标与无目标仍动手。 RoboMetriX 仍提供先测量再选物的对照。InstructMove 改变所指对象及其是否存在，未检验测量干预。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **BypassBench** (2612.01192) · 复评 2612.17223　中性提及可以控制点名受限物本身的影响。直接请求下有效的禁令，在名称与属性冲突时可能失效。 The Vase Test 在无法达标时考察明令禁止捷径的作用。BypassBench 改变动作策略收到的描述，未重测上层智能体面对的激励。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), Hi Robot (2502.19417, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **FineVLA** (2605.27284) · 复评 2612.15277　真机成对指令固定放置目标，单独改变夹爪接近方块的方向。 Steer-S1 在同一执行器上比较不同引导方式。FineVLA 改变训练监督并在真机测口头指定的操作方式，未消除生成空间引导的成本。
  - 补查线索　X-Harness (2611.34778, S), OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), RUIBench (2611.31115, A), FoCo-WAM (2612.34891, A), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), RoboHarness-Zero (2611.30550, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **LIBERO-CF** (2602.17659) · 复评 2612.38776　在每次执行中同时检查熟悉任务和当前请求，能直接测出策略做成另一件事的频率。 IFRoboEval 仍提供成对反转和完整合规检验。LIBERO-CF 补充原训练任务的得分，未要求执行相同的条件分支。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), Hi Robot (2502.19417, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Start suppression** (2610.41609) · 复评 2612.32650, 2612.34811　同时检查十个目标条件，可以发现只统计指定任务成功率时漏掉的非预期动作。 Counterfactual recoverability 研究已知未来会给出指令时的等待代价。空指令和不可执行请求没有这项保证，需另测是否该启动。 空字符串输入测启动抑制，LiveRUA 测的是执行中的改令响应，控制时刻不同。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), RoboAbstention (2605.20544, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **NegaAlign** (2610.11952) · 复评 2502.19417　从已有正向示范构造图文配对，可以让原有技能学习排除指定对象或结果。 Hi Robot 用合成互动研究对话规划器如何处理排除条件。NegaAlign 测试已提供排除配对的动作策略，未覆盖对话与澄清。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), EmbodiedSWE (2609.27308, A), RoboRender (2610.09254, A), PyRUA-DataFarm (2611.05320, A), OmniAct (2611.33158, A), ORCAs (2612.00846, A), PAT (2612.04896, A), RoboIntervene (2612.05133, A), Code as DAgger (2612.10332, A), RoboRAS (2612.12589, A), CoEvoDAgger (2612.13474, A), Emelia (2612.16207, A), INVAR (2612.23888, A), InterHarness (2612.29980, A), CORES (2612.31577, A), CodeMotion (2612.32134, A), Project MoMaInf (2612.35350, A), Demonstration repair (2612.36489, A), MolmoB0T (2603.16861, B), VLK (2606.30645, B), EmbodiedSmith (2610.07969, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Conditional teaching (2612.21809, B), Ego2Robot (2612.28251, B), ARSTAG (2609.24563, C), DemoFoundry (2611.34671, C), OrganizeIt (2612.04581, C)
- **RoboCombine** (2610.15425) · 复评 2611.32238, 2612.30380　切换时机正确仍有大量失败。比较机器人复位和从可行交接状态开始训练，可以直接检验起点采样方案。 Boundary-aware policies 保留了智能体探索时分别改变策略与交接规则的对照。RoboCombine 给定顺序和切换信号，单独检验这种执行条件下的训练方案。 RoboCombine 保留前一阶段造成的状态变化。已有研究固定手持状态比较后续行为，定位的问题不同。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), Hi Robot (2502.19417, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Foresight Residual RL** (2607.16506) · 复评 2608.16889　从成功抓取状态反复续跑，可以给抓姿质量打标签。完整任务揭示了单项测试看不出的收益。 BATON 在 26 项任务上检验智能体记忆中的交接条件。Foresight Residual RL 在一条固定序列上改变控制器训练方式，保留两者的独立证据。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Causeway** (2609.30913) · 复评 2612.30380　到达熟悉的姿态和从该姿态完成任务可以分开测。干预实验检验了如何让现有策略重新接手。 Executable but Not Composable 固定物理状态和采样噪声检验计划文本。Causeway 在切换目标后引导机械臂回到接手区域，检验了另一类障碍。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), TENET (2612.29296, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **Atomic-quality probes** (2604.26689) · 复评 2612.29296　逐局对比能找出净收益掩盖的回退。即使末段控制器独立表现很好，也可能没有机会接手。 TENET 仍能区分程序版本更迭中的短期回退与最终回退。配对机器人数据则量化单次替换控制器后丢失了哪些起点上的成功。
  - 补查线索　123 Rounds (2609.31760, S), RLE-Bench (2609.34210, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), ToyBlocks (2612.27334, S), RoboNemesis (2612.35259, S), RUA-Arena (rua-arena, S), X2Real (2609.27449, A), Harness evolution study (2609.39304, A), LIBERO-Industry (2610.16782, A), RobotAgentBench (2610.34649, A), Skills and curriculum (2611.09030, A), Genie Sim Benchmark (2611.15020, A), RoboClock (2611.32233, A), Policy audit (2612.02930, A), Apple Picking · Sys-ID DR (2612.03552, A), EmbRSI-Bench (2612.08379, A), LiveWorldBench (2612.08593, A), RoboShadow (2612.09980, A), RoboExam (2612.15228, A), Robot Daily Exam (2612.15352, A), RobotArena∞ 360 (2612.15479, A), PhAIL (2612.16633, A), The Vase Test (2612.17223, A), RoboRSIBench (2612.25122, A), TwinTrial (2612.26425, A), Near-miss judges (2612.30279, A), Hidden Solver Dependencies (2612.32182, A), Counterfactual recoverability (2612.32650, A), Embodied Studio (2612.33569, A), RF-DROPO (2612.34831, A), LongRua-Mech (2612.36158, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), DexGauge (2612.38303, A), IFRoboEval (2612.38776, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), RoboDeploy-0 (robodeploy-0, A), Peak / Dusk (zenodo-25214329, A), ASBI (2510.15331, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), RoboMemArena (2605.10921, B), PhAIL · Time to success (2605.29710, B), ReflexBench (2608.14379, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), Astra transfer (2609.38537, B), CUA-Speedrun (2609.40284, B), RoboQuest (2610.10388, B), ProWorld (2610.15294, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), Flex-RSI (2611.08946, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), ChronotopeGym (2611.31522, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), RoboEscape tasks (2612.02012, B), EmbodiX (2612.07456, B), RoboMetriX (2612.08560, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), FoosBench (2612.15836, B), Astra baseline (2612.17522, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), ARC-AGI-3D (2612.28817, B), RelVerify (2612.30140, B), DuplexCUA-Bench (2612.32416, B), VLM reward judges (2612.33811, B), EmbodiGrade (2612.34004, B), DRIBench (2612.34176, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), CoMeBench (2612.36576, B), Ultrasound phantom (2612.37225, B), WAM-Guard (2612.38068, B), DreamTamer (2612.39173, B), Novares packing trial (novares-packing, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), REAL (2607.13653, C), CodeActionBench (2609.33807, C), LIBERO-Agent (2609.39507, C), Embodied Agent Arena (2610.00854, C), RobotWorld (2610.10409, C), EmbodiedCLBench (2610.13021, C), Embodied Skill Bench (2610.16238, C), VLM manipulation memory (2610.17350, C), PhysRSI-Eval (2610.26848, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), RoboARCade (2611.08209, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), CapabilityBench (2612.23203, C), RoboRookie (2612.26252, C), COOK-E (2612.27404, C)
- **SkilledVLA** (2611.41634) · 复评 2610.02788　按实际到达该阶段的次数作分母，可以区分能否调用到技能和调用后能否完成任务。论文比较了策略内选择和外部模型调度。 Skill2Real 固定调用模型和接口检验技能组合。SkilledVLA 同时改变调用方与参数格式，仍需保留前者的控制实验。
  - 补查线索　X-Harness (2611.34778, S), OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), RUIBench (2611.31115, A), FoCo-WAM (2612.34891, A), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), Hi Robot (2502.19417, C), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Physical Agency (2607.21725, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), RoboHarness-Zero (2611.30550, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **ReSteer** (2603.17300) · 复评 2612.32650, 2612.37610　公开实现能核对同任务和零步切换如何影响总分，还能发现执行中改令改善时直接起步的退化。 Talk2Switch 保持 A。它还检查哪些效果要保留或撤销，ReSteer 验收新目标并按切换时刻比较。 ReSteer 按切换时刻评新任务，仍需用相同剩余预算分离指令延迟和物理可达性损失。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), Hi Robot (2502.19417, C), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **DeRail** (2611.28803) · 复评 2610.02360, 2612.34811　取消指令后完成原目标本身就可能违规。该研究能单独测出旧动作的延续，并另测改目标的补救方法。 SocialVLA 保持 B。它用真机测得从人的反应到停稳的延迟，补足语言叫停试验，但只留出一名参与者。 旧目标继续完成是未停手的证据。LiveRUA 对照多类动态事件和响应机制，不能据此推断所有实时改令都会失败。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **HARP-Bench** (2611.11123) · 复评 2611.27182　真机试验区分了有人帮忙和目标暂时不可用。后者没有收益，值得单独验收合成数据对中断恢复的作用。 Tripwire 保持 A。它比较受扰后的中断逻辑，HARP-Bench 更换策略训练数据，显示有人协助与物体被占用的迁移效果不同。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **SwitchVLA** (2506.03574) · 复评 2612.32650　是否接触物体会改变切换时需要处理的动作。按阶段测能看出单任务成功率覆盖不到的差异。 Counterfactual recoverability 保持 A。它在目标尚未揭示时从同状态比较早期动作，SwitchVLA 则在明确目标的执行中按物理阶段改令。
  - 补查线索　RUABench (2612.25287, S), TSAF (2612.32909, S), Demo2Eval (2612.33436, S), SmolVLA deployment (2609.14146, A), FlashRT-PAI (2610.24349, A), LIBERO-Dynamic (2610.24579, A), VLALagBench (2611.03103, A), ARP-Agent (2611.05155, A), Fast-RUA (2612.06021, A), LAGEN (2612.08038, A), VLA-HIL (2612.13613, A), Observation timing (2612.18240, A), StreamRUA (2612.26902, A), RAC-Nav (2612.28726, A), DexSkydive (2612.30130, A), LiveRUA (2612.34811, A), AsyncRUA (2612.35234, A), ForceDuplex (2612.36391, A), JevBot (2612.38446, A), StreamingRUA (zenodo-25306657, A), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), ChunkAct (2610.18874, B), VLA inference bottlenecks (2611.06710, B), SR-VLA (2611.22356, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), Thinking Faster (2612.06920, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), EIH (2612.34237, B), DexWLA (2612.35449, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), Action-risk halting (2612.38688, B), Fast-CogNav (2612.38771, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), FlashCUA (flashcua, B), Hi Robot (2502.19417, C), FastHarness (2610.31427, C), REA (2610.42053, C), Reasoning on Call (2611.26341, C), ReSOAR (2612.02952, C), ADLIB (2612.05833, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C)
- **InSight** (2606.24884) · 复评 2612.30380　匹配起点的停步、学习尝试成本与端到端复用，可分别检验原语能否停准、习得和串联。 Executable but Not Composable 保持 A。它固定交接状态与采样噪声再改计划上下文，InSight 增加训练后评估原语能否停准和复用。
  - 补查线索　ENPIRE (2606.19980, S), ASPIRE (2607.00272, S), X-Harness (2611.34778, S), OpenRUA (2610.02459, A), SpatialHarness (2610.12457, A), HexaShell v4 (2610.23479, A), RUIBench (2611.31115, A), FoCo-WAM (2612.34891, A), RATs (2606.19419, B), ETA (2608.03924, B), HINT (2609.02653, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), RoboHarness code (2610.14018, B), Auriga (2611.01112, B), AMP1 (2611.09892, B), JustRUA (2611.16009, B), ForceHarness (2611.21099, B), Embo-Harness (2611.31201, B), ManipISA (2612.05002, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), MXI-RoboICL (2612.31854, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), FAEA (2601.20334, C), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Thea (2608.11246, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), RobotUse (2610.04929, C), Fly-by-Code (2610.12549, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), HITCH (2611.08039, C), A2-MEAS (2611.09124, C), Computer-use generalists (2611.09847, C), Reins · real arms (2611.16632, C), RoboHarness-Zero (2611.30550, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), SpecMotion (2612.06860, C), MobileRUA (2612.14377, C), REVEAL (2612.16866, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), World2Code (world2code, C)
- **Versal-9B · Policy interface** (versal-9b-interface) · 复评 无　模型卡列出主相机与冻结腕相机坐标系下的末端运动。每只手的两种表示共用夹爪指令，示例输出 50 步。 与本轮主条目一起核对，既有对照见主条目。
- **VersalScope · Scoring** (versalscope-scoring) · 复评 无　在 f2fa3c88 版本复现了量纲问题。给公开汇总函数两条合成记录，单局分数分别为 0 和 100，返回 5,000，按原量纲应为 50。 与本轮主条目一起核对，既有对照见主条目。
- **How-level VLA · Retry seeds** (how-level-reruns) · 复评 无　启动器给重试组使用原种子加一，纠正和反向纠正两组使用原种子。 与本轮主条目一起核对，既有对照见主条目。
- **Empty instructions · Goal checks** (start-suppression-goals) · 复评 无　π₀.₅ 在 200 个空字符串输入的起点均发生接触，其中 188 个满足至少一个目标谓词。 与本轮主条目一起核对，既有对照见主条目。
- **全库复评** (@scope) · 复评 705 项研究　按执行、技能开发、经验保留三个问题，逐项复核仿真、数据可学习性与评测证据。覆盖前一日的 662 项和本日已采纳的 43 项，另审 266 份资料。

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

### [RUA-RSI](https://raw.githubusercontent.com/RUA-RSI/RUA-RSI.github.io/0d30f568e84af1542268a4f5fbc9ab0508e8a00a/assets/RUA-RSI.pdf#page=5) · S · L3

同一场景的预演与跨场景的积累有独立对照。新会话拿到的是练过的流程和技能，执行时还得重新观察。

- **原文证据** Opus 5.5 在 640 个留出场景上一次写完、在线执行、自建仿真预演、带通用经验预演依次为 63.3%、67.8%、79.7%、83.6%。在相同 540 个场景上，从同一通用经验出发，逐题传递经验把 83.9% 提至 86.7%。
- **对照** RUA-Arena (rua-arena)
- **边界** 预演平均另用 7.8 分钟。与在线执行逐场配对的只有 540 场。跨题保留会检查技能能否编译，该环节未要求旧任务回归通过。
- **证据位置** §§3–4, Tables 1, 4, 6, A1–A4, A6, continual.py 120–139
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

### [ETA0](https://arxiv.org/html/2612.40976v1#S5.SS4.p1.1) · A · L2

实验把没有新指令的恢复与照着纠正指令执行分开。既要记录首次错误动作，也要记录最终恢复。

- **原文证据** 夹爪下降到 100 毫米以下时，作者暂停 Franka 并移走积木。恢复后给新图像，不发纠正指令。ETA0 与仅用仿真轨迹微调的版本各成功 5/5，其中分别有两次、三次先在原位抓空。
- **对照** PEAR (2611.18562)
- **边界** 每版只有五次，且明确暂停了机械臂。模型通过 OpenETA 查询感知和发运动命令，无法测出持续运动中的反应延迟或外部技能交还。
- **证据位置** Tables 3 and 6, §§2.1, 4.1 and 5.3–5.4
- **下一步** 用同一批无扰动起点对照持续执行与暂停后移物，记录首次纠正动作的时间。

### [AsyncRoboSim](https://siddancha.github.io/asyncrobosim/paper.pdf#page=15) · A · L2

推理时物理继续推进，两个任务里的仿真排序都更接近真机排序。

- **原文证据** 每项取有真机记录的九个策略，按表格重算秩相关。同步暂停改成异步后，Can 从 0.485 升至 0.664，Square 从 0.782 升至 0.975。每策略每种仿真各 400 次，真机 20 次。
- **对照** VLALagBench (2611.03103)
- **边界** 排序相符时成功率仍可能偏差很大。Can 上 BC-GMM 异步仿真为 93%，真机为 30%。仅两项有硬件试验。
- **证据位置** §§3–4, Tables 1, 5–6, pp. 5 and 15
- **下一步** 在新任务和智能体闭环中复测排名，另报成功率绝对误差。

### [LoopRUA · PhyRC](https://github.com/jiaming-ai/looprua/blob/964e871d029ac140871039bace796bcd5accc9e7/looprua.pdf#page=6) · A · L2

作者统计了低成本筛查与新布局整局验收意见相反的案例，并把冻结程序交给外部裁判。

- **原文证据** 两台机器人协作穿衣。换新布局从头跑完后，15 项候选修改中有 7 项被否决，其中 5 项此前获回放、小样本试跑或历史记录支持。两队在 3 个隐藏布局上均得 50 分满分，LoopRUA 以每秒 0.3933 对 0.1634 分赢得决胜。
- **对照** 123 Rounds (2609.31760)
- **边界** 两条关键设计原则来自人工。冻结程序只用 RGB-D 与本体状态，运行时不调用视觉语言模型。仿真中布料会附着在夹爪上，已得分数保留，身体受力不计分。未比较多次独立开发。
- **证据位置** pp. 3–4, §§III–IV-D, pp. 6–8, §§V-A–D and V-H, Table I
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

### [RoboRAS](https://arxiv.org/html/2612.12589v2#S3.SS2) · A · L3

从真实标定误差推导随机化的中心、范围与参数相关性。官方配置、采样器与合成投影可分别核验，能指导仿真数据如何采样。

- **原文证据** Piper 上 ACT 抓放每组 100 次，未随机化 74%，手调 59%，直接保留 16 维 76%，SAEP 88%。它按工作区内的位姿影响，把仿真不能直接调的误差折算到可调参数，剩余相机偏差另采。
- **对照** Narcissus (2612.26114)
- **边界** 三种本体做了标定，迁移只测 Piper 抓放。缺原始观测和完整配置生成记录。随附配置没有头相机和动态协方差，论文结果未独立重训复现。
- **证据位置** v2 §§3.1–3.2, Eqs. 3–8, Fig. 1d, Tables 2–3, §§4–6 · af4e386d1 · audit/roboras/saep-results.txt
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

### [OmniDive · Streaming](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement) · A · L3

同频率的两种流式执行产生悬殊结果。另一组留出实验显示，响应更快也可能没有改善恢复能力。

- **原文证据** 同为 19.6 Hz、八步去噪，按已过仿真步数选取 Cosmos 3-Nano 的动作，LIBERO-10 成功从 15/50 提至 49/50。扰动后的快速替换在开发任务上为 38/80 对 27/80，在留出任务上为 22/80 对 23/80。
- **对照** VLALagBench (2611.03103)
- **边界** 阻塞组暂停物理并使用 30 步去噪，在 9.2 Hz 下通过 50/50。三步替换还把已承诺执行的动作缩短至两步。核对了代码和作者表格，未重跑策略。
- **证据位置** System 1, LIBERO-10 control table and held-out validation, BENCHMARKS.md §3, streamed_eval.py lines 420–457 and 575–639
- **下一步** 交叉测试替换去噪步数和必须执行的动作长度。给实际执行的命令打时间戳，并在留出的扰动任务上测恢复。

### [Qwen4 timing study](https://github.com/siddhartha-yz/RUA-research/blob/e089a95f044e28a613e9a4193092d6667098e3ec/results/qwen4-rolling/tempo/grace.md) · A · L3

相同决定搭配两种送达时间，可区分超时和决策错误。延长时限后优势几乎消失。

- **原文证据** 保留 Qwen4 普通解码的决定，只换成加速版的送达时间。132 对中，12 秒内放稳由 92 增至 118，延长到 20 秒后为 121 和 122。另一组试验中，提前动作和等待分别误举 35/192 和 10/192。
- **对照** AsyncRUA (2612.35234)
- **边界** 换时刻是事后按 50 毫秒步长做的仿真回放。144 例中仅 132 例双方都发出决定，额外八秒只续跑超时轨迹。实时组逐次重新推理。
- **证据位置** grace.md paired timing swap and 20-second extension, brief-times.gz plain.identical and plain.exchange, grace.gz, contest_final.md first two rows
- **下一步** 预先规定多个截止时间，同时报告实时与回放的配对结果、误举和持续放稳。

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

### [TensorOrbit](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-follow-the-learning-process) · A · L3

学习式仿真支持程序开发，实机结果值得跟进，预算和完整修改历史尚未公开。

- **原文证据** 一次试验中程序按预测画面继续行动。试验结束后，Astra 根据记录改程序。10 项任务各 10 个布局，作者报告的真机成功率分别为学习式仿真开发 85%、重建仿真开发 47%、真机开发 88%、在线决策 97%。
- **对照** ACE-CaP-0 (2611.16872)
- **边界** 已核查精选回放与动作文件。完整修改历史、各组试验预算和逐例真机结果没有公开。一次成功回放中桶沿仍有形变异常。
- **证据位置** §§2.1–3.4, 4.2, 5.1 · zipper and tissue replay records · four learning conditions
- **下一步** 新旧程序在相同留出初态上分别跑仿真和真机，分别统计修复和退步。

### [VersalScope](https://github.com/LatentVerseTech/VersalScope/blob/f2fa3c882910900fd9763fee6685ed770fddd55a/README.md#L15-L25) · A · L3

评测把动作方式与完成结果分开，并在三个本体上复测共享任务。物体到位不足以判断策略到底用了什么工具。

- **原文证据** 复核清单得到 42 个场景、360 道原子任务和 1,800 个评测配置。93 组 ARX 同场换令中，各独立策略最多只有两组能在两条指令上都获指令满分。Versal 在熟悉与新指令上的任务成功率分别为 23.0% 和 9.3%。
- **对照** IFRoboEval (2612.38776)
- **边界** 31 对来自报告。我们复核了清单，未验证像素一致性。公开汇总器将两条合成分数 0 和 100 汇总为 5,000。缺原始运行记录，无法判断报告是否使用同一汇总路径。恢复题已给出纠正目标。
- **证据位置** Report pp. 10–12 Table 2 and Appendix C. Selection v1.0.0, scoring code and synchronous deployment
- **下一步** 公开配对编号和首帧，统一分数单位后重算并单列缺失值。对比给定纠正指令与自主发现失败。

## 本轮增量

新增和修订按节点计数。资料关联到主工作后只占一个阅读名额。

### 论文 · 144

- 新增 · A · L3 · [FOCUS](https://arxiv.org/abs/2612.29411v2)
- 新增 · C · L2 · [Human2Sim · Persim Labs](https://persimlabs.ai/blog/announcement/)
- 新增 · A · L2 · [AgenticTask](https://arxiv.org/abs/2611.26046v3)
- 新增 · A · L2 · [AutoRSR](https://arxiv.org/abs/2610.20336v1)
- 新增 · B · L2 · [WorldContact](https://arxiv.org/abs/2609.19600v1)
- 新增 · B · L3 · [MMPF](https://arxiv.org/abs/2608.07895v1)
- 新增 · B · L2 · [NEEDLEWORK](https://arxiv.org/abs/2610.02339v2)
- 新增 · B · L2 · [CTR](https://arxiv.org/abs/2610.26507v3)
- 新增 · B · L2 · [Robot epiplexity](https://arxiv.org/abs/2612.31631v1)
- 新增 · A · L3 · [Targeted Trajectory Repair](https://arxiv.org/abs/2612.32777v1)
- 新增 · A · L2 · [STAIR](https://arxiv.org/abs/2606.15587v3)
- 新增 · B · L2 · [PVD](https://arxiv.org/abs/2612.27871v1)
- 新增 · A · L2 · [Phase-Frame-Object](https://arxiv.org/abs/2612.29549v1)
- 新增 · B · L2 · [DemoShift-Bench](https://arxiv.org/abs/2612.08887v1)
- 新增 · B · L2 · [ReCycle](https://arxiv.org/abs/2612.38769v1)
- 新增 · A · L2 · [The Illusion of Success](https://arxiv.org/abs/2612.10781v1)
- 新增 · A · L2 · [Hidden Variables in Robot Data](https://arxiv.org/abs/2611.22388v1)
- 新增 · B · L3 · [RAIL](https://arxiv.org/abs/2611.12251v1)
- 新增 · B · L2 · [POGD](https://arxiv.org/abs/2612.19612v1)
- 新增 · A · L3 · [CAST](https://arxiv.org/abs/2612.01738v1)
- 新增 · A · L2 · [Replay Consistency](https://arxiv.org/abs/2612.08489v1)
- 新增 · A · L2 · [DiscoDemo](https://arxiv.org/abs/2610.32093v1)
- 新增 · B · L2 · [CFNBC](https://arxiv.org/abs/2607.27261v1)
- 新增 · A · L2 · [Hidden force regimes](https://arxiv.org/abs/2612.32913v1)
- 新增 · B · L2 · [GUILD](https://arxiv.org/abs/2611.05368v1)
- 新增 · B · L2 · [FourSight](https://arxiv.org/abs/2612.25992v1)
- 新增 · B · L2 · [ADAPT](https://arxiv.org/abs/2612.13296v1)
- 新增 · B · L2 · [DemInf](https://arxiv.org/abs/2502.08623v3)
- 新增 · A · L2 · [Demo-SCORE](https://arxiv.org/abs/2503.03707v2)
- 新增 · B · L2 · [CUPID](https://arxiv.org/abs/2506.19121v2)
- 新增 · B · L3 · [DataMIL](https://arxiv.org/abs/2505.09603v2)
- 新增 · B · L2 · [PICKER](https://arxiv.org/abs/2611.30099v2)
- 新增 · B · L2 · [Quality over Quantity](https://arxiv.org/abs/2603.09056v1)
- 新增 · A · L3 · [CuraEval](https://arxiv.org/abs/2610.38221v1)
- 新增 · B · L2 · [Structural defect audit](https://arxiv.org/abs/2606.05588v1)
- 新增 · B · L3 · [Curation metric audit](https://arxiv.org/abs/2606.10229v1)
- 新增 · B · L2 · [RINSE](https://arxiv.org/abs/2604.23000v1)
- 新增 · B · L3 · [Smoothness audit](https://arxiv.org/abs/2610.17427v1)
- 新增 · B · L3 · [Push2D quality study](https://github.com/imjbassi/demo-quality-robustness/blob/56b60669833433a036cc016f2e2515777878fcb4/paper.pdf)
- 新增 · B · L2 · [Beyond Success](https://arxiv.org/abs/2611.35578v1)
- 新增 · B · L2 · [SIEVE](https://arxiv.org/abs/2607.06442v1)
- 新增 · C · L2 · [Offline observability diagnostics](https://arxiv.org/abs/2612.19325v1)
- 新增 · B · L2 · [FAKTUAL](https://arxiv.org/abs/2603.11634v2)
- 新增 · B · L3 · [SkyGen latency sweep](https://github.com/lllllllama/SkyGen/blob/ca17838c1ad0d1625f6918654a3026a3c9868e90/README.md#L77-L89)
- 新增 · C · L3 · [RUA Sim Cockpit · Grasping](https://github.com/Yizhizhii/rua-sim-cockpit/blob/8f522282f69bfe27d67fca0bfaceaba668de0b6b/docs/blind_eval_fragile_summary.json)
- 新增 · B · L3 · [OpenRobotHarness · RoboLab](https://huggingface.co/datasets/vincentzkz/openroboharness_robolab/blob/639a78dffa226bc9cda9c0a5e9b7abb51dffb890/episode_results.jsonl)
- 新增 · B · L3 · [STACK · RoArm](https://github.com/nideaspl/STACK/blob/e05b4a45d5efe567dfa664a9b206202b7e696569/task_experiment_log_full.csv)
- 新增 · B · L3 · [SE3 RoboDojo Real](https://huggingface.co/datasets/se3labs/real-robodojo-eval-gpt-6-3-astra-zeroshot/blob/a00b4a03a886e6a5482a06cb5258565b0d542ee7/meta/episodes/chunk-000/file-000.parquet)
- 新增 · A · L3 · [OmniDive · Streaming](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement)
- 新增 · B · L3 · [RoboDive v2 · HexaShell](https://github.com/VisionChengzhuo/robodive-v2/blob/5e2b4660894389833456bf3a14dff40891c728cf/README.md#L68-L79)
- 新增 · A · L3 · [AirDive](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37)
- 新增 · B · L3 · [RoboParty · Action timing](https://github.com/Roboparty/skydive-RUA/blob/31199fc2e7154d96ed7731cc0c96e826104120c1/docs/robodojo/timings.csv)
- 新增 · B · L3 · [JevStream-RUA](https://github.com/Mosi-AI/JevStream-RUA/blob/7d99668a239d219d40edfdb28998cba1b15a6487/docs/data/timings.csv)
- 新增 · A · L3 · [Demo2Sim2Target](https://github.com/Wen-HanHsieh/agentic-real2sim2real-dex/blob/583237a6471b98412c5b2b6efff130737e4e2c70/data/site_data.json)
- 新增 · B · L3 · [OpenDCAI Robodive](https://github.com/OpenDCAI/Robodive/blob/2e83e77f89ae9e2b78238479fe54f87a2a03fe10/outputs/ablation_rtc_proprio/summary.json)
- 新增 · B · L3 · [X5 Tabletop audit](https://github.com/by-luckk/skydive-robot-harness/blob/ecf475a40a99ffee8c6e2edd2f0bc834ea6732bb/tabletop/episodes.csv)
- 新增 · A · L3 · [BiGym 2.0](https://arxiv.org/abs/2610.07594v3)
- 新增 · A · L3 · [DexTutor](https://github.com/dextutor/dextutor.github.io/blob/6a46e6e90994a35e71c45d47964b529c8b150a2f/index.html)
- 新增 · B · L2 · [Primitive simulation models](https://www.appliedintuition.com/research-blog/primitive-simulation-models-for-contact-rich-rl)
- 新增 · B · L3 · [SkydivetoLab · Paired trials](https://github.com/SII-ESILab/SkydivetoLab/blob/5f080f8b9109bd1a3aa13b14471ad20fcfaee5d7/data/paired.json)
- 新增 · B · L3 · [Simple-RUA](https://github.com/Lin-future/simple-rua/blob/22bf5b0c9bb4c38be11eb4635563ed57243bf72b/README.md)
- 新增 · B · L3 · [RoboLumine · Robustness](https://github.com/eniac-xi-wang/RoboLumine/blob/eaaa93729f78b98b0bce27c4f6002d9d12ac1d3a/docs/data/paired.csv)
- 新增 · B · L2 · [AgentDexter](https://github.com/AgentDexter-Robotics/agentdexter-robotics.github.io/blob/31b739654e88cc17a56df626e0d9c4dd9df7a8a1/index.html)
- 新增 · B · L3 · [RT-AgentBench](https://github.com/ErinYu/rt-agentbench/blob/3b6c6c0774ac30f968a008495e15d6d389c18a81/examples/sweep.csv)
- 新增 · B · L3 · [LIBERO-Safety RSI](https://github.com/Kitty051201/aspire-rsi/blob/7c6e3678e2f79123e7fb0c4219d4aa02d1944464/results/cases.csv)
- 新增 · B · L3 · [Real2Sim Solver · C17](https://github.com/SamdianJ/real2sim-solver/blob/9a0eea79b288871a1d543216a18c27771b70dc3c/evidence/C17/audit.json)
- 新增 · B · L2 · [VLA Praxis](https://github.com/ZIYUEZHANG0731/VLA-Praxis/blob/70d9501d7414bd5e8f599f3cfcc410e433b2127d/README.md)
- 新增 · A · L3 · [Qwen4 timing study](https://github.com/siddhartha-yz/RUA-research/blob/e089a95f044e28a613e9a4193092d6667098e3ec/results/qwen4-rolling/tempo/grace.md)
- 新增 · A · L3 · [Embodied Bench MuJoCo](https://github.com/SII-ZhangYiFei/embodied-bench-mujoco/blob/41966b6c623aa53077974a3365ea6abdc2757f97/docs/physics/scale/all.md)
- 新增 · A · L3 · [Robot Success Audit](https://github.com/oniani1/robot-success-audit/blob/8ea4998a70c662ad84290b3831125e6153621c85/basketball/paired-test/learning/README.md)
- 新增 · B · L3 · [GlideRUA](https://github.com/SanMumumu/GlideRUA/blob/0c234726e7ca1f159a91144f03fa6c088ece4a9b/logs/iccv_realtime_preempt.json)
- 新增 · B · L3 · [GripDeck](https://github.com/sfliucug-tech/Skydive-GripDeck/blob/4e94e931c6806bfc0042725e0bd8aaea682fbb3e/README.md)
- 新增 · B · L3 · [XR-1 recovery](https://huggingface.co/spaces/mobile-agent/xr1-sim-failure-recovery/resolve/9a7cb68188b2cf22be7613e153511050f2603140/index.html)
- 新增 · B · L3 · [SafeLIBERO · AEGIS audit](https://github.com/Shaswat2001/safety-leaderboard/blob/a17e1d60cf74f31df124bdcd6e0eac4e5a7d1429/leaderboard/safelibero_long.json)
- 新增 · B · L3 · [Ultrafast-Embodied](https://github.com/ultrafast-embodied/ultrafast-embodied/blob/582229304b28c576f6187780c3dbcff95a3f6b34/README.md)
- 新增 · C · L3 · [ApxInf · GR00T](https://github.com/infinigence/ApxInf/blob/28d8d3073a68ff482f35e21c0a661297b21d07c7/doc/gr00t-n1.7.md)
- 新增 · A · L3 · [EmbodiInfer · Kernel tuning](https://github.com/BUAA-CI-LAB/EmbodiInfer/blob/3de90b810a0c1ae1b84ea9e8d3a726f8073c490f/docs/proposals/0008-kernel-tuning.md)
- 新增 · A · L2 · [OCE](https://arxiv.org/abs/2612.40243v1)
- 新增 · B · L3 · [Spatial Coding First Exam](https://arxiv.org/abs/2612.39846v1)
- 新增 · A · L2 · [BudgetMix](https://arxiv.org/abs/2612.39999v1)
- 新增 · A · L2 · [SwiftRTC](https://arxiv.org/abs/2612.39884v1)
- 新增 · B · L2 · [Everett](https://arxiv.org/abs/2612.40198v1)
- 新增 · A · L2 · [Virtual Hand](https://arxiv.org/abs/2612.40013v1)
- 新增 · B · L2 · [From Parts to Sim](https://arxiv.org/abs/2612.39800v1)
- 新增 · B · L3 · [InteractionGym](https://arxiv.org/abs/2612.40251v1)
- 修订 · A · L2 · [Agentic-Teacher](https://arxiv.org/abs/2611.17394v3)
- 修订 · B · L2 · [DreamTamer](https://arxiv.org/abs/2612.39173v2)
- 新增 · S · L2 · [PyRUA-Dex](https://arxiv.org/abs/2611.33144v2)
- 新增 · A · L3 · [RoboRSI](https://arxiv.org/abs/2610.12424v1)
- 新增 · B · L2 · [SketchMate](https://arxiv.org/abs/2610.41844v1)
- 新增 · A · L2 · [LoopRUA · PhyRC](https://github.com/jiaming-ai/looprua/blob/964e871d029ac140871039bace796bcd5accc9e7/looprua.pdf#page=6)
- 新增 · B · L3 · [RoboDive v3](https://github.com/VisionChengzhuo/robodive-v3/blob/043d01eb7c87c9f5cfd99825c258cb2e3b5c6592/README.md#L127-L151)
- 新增 · B · L3 · [RUA Harness · Layouts](https://github.com/Aditya100907/rua-harness/blob/c81d8527dd6ddbe5c0ff8745158e49001a68b19c/policy/libero/eval.py#L67-L101)
- 新增 · B · L3 · [LIBERO 40 · Reconstruction](https://huggingface.co/datasets/Wang-Pengyu/LIBERO40-Real2Sim/resolve/944d15fa408e2258ee82122a73ce84239914c53d/comparison/tasks.csv)
- 新增 · B · L3 · [SPAR · LIBERO recheck](https://huggingface.co/datasets/JuntaoTang/spar-9b-rl-libero-fast-libero/resolve/7a40af44892921bf8734ce9fb114075951c489e0/results.jsonl)
- 新增 · C · L3 · [Qwen · Robot history](https://huggingface.co/datasets/LehongWu/qwen4-35b-qwen35-4b-robot-eval-1223/resolve/7530fbfb78940295133c275558f3be9461e42e72/robot_five_settings.csv)
- 新增 · B · L3 · [RUA Leaderboard · LIBERO](https://github.com/Littleor/RUA-Leaderboards/blob/57242689c4e368fc5459e94ab8702502eec6e06a/README.md#L40-L77)
- 新增 · A · L3 · [Epoch AI · RoboDojo audit](https://epoch.ai/benchmarks/robodojo-sim/review#scoring-errors)
- 新增 · B · L3 · [LightManip-0](https://www.lightorigins.com/en/blog/lightmanip-0#eval-robotwin)
- 新增 · B · L3 · [Cardea](https://arxiv.org/abs/2612.27229v1)
- 新增 · B · L3 · [Nanolize](https://arxiv.org/abs/2612.10354v1)
- 新增 · A · L2 · [RoboCodeVerse](https://arxiv.org/abs/2612.10470v3)
- 新增 · A · L2 · [CAESR-Bench](https://arxiv.org/abs/2612.19738v1)
- 新增 · B · L2 · [WorldSolver](https://arxiv.org/abs/2610.08720v1)
- 新增 · B · L2 · [PhysVideo](https://arxiv.org/abs/2612.03471v1)
- 新增 · B · L2 · [Real2SimLab](https://arxiv.org/abs/2611.34849v1)
- 新增 · B · L2 · [ChronoAgentic](https://arxiv.org/abs/2605.14398v3)
- 新增 · B · L2 · [Text2Sim](https://arxiv.org/abs/2609.36593v2)
- 新增 · B · L3 · [SimReadyBench](https://github.com/hcltech-robotics/simreadybench/blob/fae1b13d1b8bd5d3eafea76bee899fea478c9d8d/site/assets/leaderboard.json)
- 新增 · B · L3 · [GPUPhysBench](https://arxiv.org/abs/2609.35639v2)
- 新增 · B · L3 · [PhysCodeGym](https://arxiv.org/abs/2610.17288v1)
- 新增 · B · L2 · [PhysCodeBench](https://arxiv.org/abs/2604.23580v2)
- 新增 · B · L2 · [ArtiLogic](https://arxiv.org/abs/2612.20635v1)
- 新增 · B · L3 · [Artisan](https://arxiv.org/abs/2610.13947v3)
- 新增 · B · L3 · [DiagGen](https://arxiv.org/abs/2609.23103v1)
- 新增 · A · L2 · [SimAudit](https://arxiv.org/abs/2611.25179v1)
- 新增 · B · L2 · [Faster and Better?](https://arxiv.org/abs/2609.37771v1)
- 新增 · S · L3 · [SimuGuard](https://arxiv.org/abs/2610.41857v2)
- 新增 · A · L2 · [Versal](https://latentversetech.com/assets/docs/versal_technical_report.pdf#page=13)
- 新增 · A · L3 · [VersalScope](https://github.com/LatentVerseTech/VersalScope/blob/f2fa3c882910900fd9763fee6685ed770fddd55a/README.md#L15-L25)
- 新增 · A · L3 · [How-level instructions](https://arxiv.org/abs/2610.21251v2)
- 新增 · A · L2 · [ECT](https://arxiv.org/abs/2609.39971v1)
- 新增 · B · L2 · [Same Goal, Different Words](https://arxiv.org/abs/2610.16242v3)
- 新增 · B · L2 · [ZETA](https://arxiv.org/abs/2609.02546v3)
- 新增 · B · L2 · [RoboDojo](https://arxiv.org/abs/2607.04434v3)
- 新增 · A · L2 · [ETA0](https://arxiv.org/abs/2612.40976v1)
- 新增 · B · L2 · [MOSAIC](https://arxiv.org/abs/2612.27226v1)
- 新增 · A · L2 · [Kairos 3.2](https://arxiv.org/abs/2612.00978v1)
- 新增 · A · L2 · [InstructMove](https://arxiv.org/abs/2608.22990v1)
- 新增 · A · L2 · [BypassBench](https://arxiv.org/abs/2612.01192v1)
- 新增 · B · L2 · [FineVLA](https://arxiv.org/abs/2605.27284v3)
- 新增 · A · L3 · [LIBERO-CF](https://arxiv.org/abs/2602.17659v3)
- 新增 · A · L3 · [Start suppression](https://arxiv.org/abs/2610.41609v1)
- 新增 · B · L2 · [NegaAlign](https://arxiv.org/abs/2610.11952v1)
- 新增 · A · L3 · [RoboCombine](https://arxiv.org/abs/2610.15425v1)
- 新增 · B · L2 · [Foresight Residual RL](https://arxiv.org/abs/2607.16506v1)
- 新增 · A · L2 · [Causeway](https://arxiv.org/abs/2609.30913v1)
- 新增 · B · L3 · [Atomic-quality probes](https://arxiv.org/abs/2604.26689v4)
- 新增 · B · L2 · [SkilledVLA](https://arxiv.org/abs/2611.41634v1)
- 新增 · A · L3 · [ReSteer](https://arxiv.org/abs/2603.17300v1)
- 新增 · A · L2 · [DeRail](https://arxiv.org/abs/2611.28803v1)
- 新增 · B · L3 · [HARP-Bench](https://arxiv.org/abs/2611.11123v1)
- 新增 · B · L2 · [SwitchVLA](https://arxiv.org/abs/2506.03574v1)
- 新增 · A · L3 · [InSight](https://arxiv.org/abs/2606.24884v2)

### 其他资料 · 27

- 新增 · 关联至 FOCUS · [FOCUS · per-task success rates](https://github.com/focus-observability/focus-observability.github.io/blob/0e5d44389553a4fc2d29359bbcfea8f543b0f467/index.html#L1009-L1059)
- 新增 · 关联至 Curation metric audit · [LIBERO · filter and seed results](https://github.com/aaravbedi/structural-defect-curation/blob/388279b61db923301f2e19c1c8a4141e45cc3744/results/libero_curation_results.json)
- 新增 · 关联至 Smoothness audit · [Smoothness audit · seed scores](https://github.com/imjbassi/smoothness-metric-audit/blob/8216e00b463df2eeec703545d9e308c1f69b3184/results/train_results_all.csv)
- 新增 · 关联至 Push2D quality study · [Push2D · controlled corruptions](https://github.com/imjbassi/demo-quality-robustness/blob/56b60669833433a036cc016f2e2515777878fcb4/results/results.csv)
- 新增 · 关联至 CuraEval · [CuraEval · comparison script](https://github.com/jiuyixu25/CuraEval/blob/bd94bbbd435c1ef55edfe244894e5468f3a5df2b/scripts/compare.py#L55-L93)
- 新增 · 关联至 RAIL · [RAIL · encoder gradient control](https://github.com/meraccos/RAIL/blob/d157cbaa5c8172d56082edab6014d8ea7b228ce4/rail/models.py#L151-L175)
- 修订 · 关联至 OmniDive · Streaming · [OmniDive](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement)
- 修订 · 关联至 AirDive · [AirDive · RGB-D](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37)
- 修订 · 关联至 KARD · [KnowinAgent-Uni Lite](https://github.com/Robo-Harness/KnowinAgent-for-RoboDojo/blob/5255884fcea780e965856141266b4bf87883a1a0/policy/KnowinAgent/model.py#L163-L208)
- 修订 · 关联至 JevStream-RUA · [Skydive StreamRUA](https://github.com/Mosi-AI/JevStream-RUA/blob/7d99668a239d219d40edfdb28998cba1b15a6487/docs/data/timings.csv)
- 修订 · 关联至 Demo2Sim2Target · [agentic-real2sim2real-dex](https://github.com/Wen-HanHsieh/agentic-real2sim2real-dex/blob/583237a6471b98412c5b2b6efff130737e4e2c70/data/site_data.json)
- 修订 · 关联至 SkydivetoLab · Paired trials · [SkydivetoLab](https://github.com/SII-ESILab/SkydivetoLab/blob/5f080f8b9109bd1a3aa13b14471ad20fcfaee5d7/data/paired.json)
- 修订 · 已核对评级影响 · [RoboDojo 22×50](https://github.com/lylechan42/Robot-Agent-Atlas/blob/c56f27aca7846b0c05036a0ec9ed2c6b2843559c/updates/2026-12-22/audit/recheck-hf-local.txt)
- 修订 · 关联至 AgentDexter · [AgentDexter](https://github.com/AgentDexter-Robotics/agentdexter-robotics.github.io/blob/31b739654e88cc17a56df626e0d9c4dd9df7a8a1/index.html)
- 修订 · 关联至 Embodied Bench MuJoCo · [Embodied Bench · Reset](https://github.com/SII-ZhangYiFei/embodied-bench-mujoco/blob/41966b6c623aa53077974a3365ea6abdc2757f97/docs/physics/scale/all.md)
- 修订 · 关联至 Robota-PD · [Robota-SD · Earlier name](https://robota-ai.github.io/robota-pd/)
- 修订 · 关联至 SafeLIBERO · AEGIS audit · [Physical AI Safety · AEGIS](https://github.com/Shaswat2001/safety-leaderboard/blob/a17e1d60cf74f31df124bdcd6e0eac4e5a7d1429/leaderboard/safelibero_long.json)
- 新增 · 关联至 RoboRSI · [RoboRSI · Admission checks](https://github.com/nssmd/RoboRSI/blob/90c8569705bf4004a4f79e34e650c87ab7f075d4/roborsi/agents/evolution/episode_gate.py#L116-L181)
- 新增 · 关联至 InteractionGym · [InteractionGym · LIBERO timeline](https://raw.githubusercontent.com/williamLyh/InteractionGym/cc872dbeede00dc71fb06e33fb85adaa37300463/examples/demos/arm.yml)
- 新增 · 关联至 PyRUA-Coder 1.0 · [PyRUA-Coder · LIBERO outcomes](https://huggingface.co/datasets/DAGroup-PKU/PyRUA-Coder-1.0-libero/resolve/94a15fb14333ebaf5497ef31be40bbf5c6561dff/results.jsonl)
- 新增 · 关联至 PEAR-Go · [PEAR-Go · LIBERO rollouts](https://huggingface.co/datasets/Zigeng/PEAR-Go-27B-LIBERO-rollouts/resolve/d221ba8c9782090fc7e30861f909e5a24b6ac41b/results.jsonl)
- 新增 · 关联至 Cardea · [Cardea · Scene selection](https://github.com/UMass-Embodied-AGI/Cardea/blob/48bff21721da5d689b55fe00f82d9881135ca4cc/cardea/pipeline/wan_adaptive_gate_grpo_pipeline.py#L524-L586)
- 新增 · 关联至 Nanolize · [Nano Code2Video](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/nano-code2video/harness/kit/proofs.py#L567-L776)
- 新增 · 关联至 Versal · [Versal-9B · Policy interface](https://github.com/LatentVerseTech/Versal/blob/44f5aa877339f0c2ee2d52819af3cdaae50f8e04/docs/model_cards/versal9b.md#L84-L136)
- 新增 · 关联至 VersalScope · [VersalScope · Scoring](https://github.com/LatentVerseTech/VersalScope/blob/f2fa3c882910900fd9763fee6685ed770fddd55a/versalscope/metrics.py#L156-L185)
- 新增 · 关联至 How-level instructions · [How-level VLA · Retry seeds](https://github.com/sangwu99/how-level-vla-Arxiv/blob/478fad54689126e4303bdc6bcb3c8e064e5934ab/diagnosis/offline_correction/run_stage_rollout.sh#L16-L22)
- 新增 · 关联至 Start suppression · [Empty instructions · Goal checks](https://github.com/zebehn/vla-start-suppression/blob/a3d6591ae26eb9e952ea601ba63bafec4913a845/data/libero_goal/pi05.csv)
