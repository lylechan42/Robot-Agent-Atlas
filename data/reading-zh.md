# Robot Agent Atlas · 阅读清单 · 2026-12-30

[研究简报](../updates/README.md) · [判断记录](decisions.tsv) · [阅读规则](../AGENTS.md)

共 962 篇论文及报告，293 项关联资料，0 篇论文尚无分级记录。

S 19 · A 61 · B 721 · C 161

本轮 66 条增量中，0 条待判断或复核，其中论文 0 篇。

精选按研究问题比较。B、C 级仍可在全库搜索。


## 关联复评

评级变化 1 篇，复评维持 79 篇，待处理 0 项。

- **RS2R · Human2Sim** · C → B · 腕部相机实验单测视角。RS2R 另测运动和接触响应，物理参数校准的证据仍成立。 主动探测研究检验新动作，RS2R 检验下一版程序。两种留出方式互补。 视频裁判选错策略的代价提示，RS2R 中全局排序提高仍需核查强候选间的选择。 从 C 升至 B。预告仅有五版各一次真机演示，正式论文保留这组数据，补充三个重复实测案例、智能体分工和冻结轨迹的校准对照。接近达标时排序失准，最终还靠真机修正。 DRUA 的跨题泛化与 RS2R 的同曲多版校准使用不同验收对象。 (2026-12-30 · 触发项 2612.45572 2612.46009 2612.47170 drua human2sim-persim · [Sections 2–4, Appendices D and H, Tables 2 and 4, Figures 3 and 5, especially the rank correlation among finalists.](https://arxiv.org/html/2612.46234v1#S4.T4))
- **ReSteer** · A → A · ReSteer 训练目标间的过渡，OopsieRecover 在执行时引导策略避开已知错误，评测条件不同。 (2026-12-30 · 触发项 2611.08462 · [§§III-B–C, IV–V, Table I. Release docs/replication.md L14–35, L77–96, L137–147, docs/protocol.md L15–31, L52–59, eval/rollout.py L63–86, eval/score.py L33–60](https://arxiv.org/html/2603.17300v1#S3.T1))
- **123 Rounds** · A → A · DRUA 更新了练习和未见题分数。123 轮实验仍能直接追踪局部验收为何未能转成整局成果。 (2026-12-30 · 触发项 drua · [§§2–3, 6–7, Figs. 1, 5, Table 5](https://arxiv.org/pdf/2609.31760v1#page=18))
- **DexAgent** · B → B · DexAgent 比较由人类视频生成示范后的真机策略。RS2R 复算关节响应，没有检验同一路径。 (2026-12-30 · 触发项 human2sim-persim · [§§III-A, III-E, V-B, VI, Tables III–IV](https://arxiv.org/html/2609.35318v2#S4.T4.4.1.4))
- **Recova** · B → B · Recova 另测 DAgger 后在线开启恢复模块。Skill-Space Shooting 撤掉恢复模块，检查学生留下了什么。 (2026-12-30 · 触发项 2609.38178 · [§§3.1–3.4, 4.2, Table 3, Fig. 4](https://arxiv.org/html/2610.01178v1#S4.SS2.SSS0.Px2.p1.1))
- **BiGym 2.0** · A → A · BiGym 2.0 记录多次独立开发的波动，能区分版本改进与开发随机性。ManiCycle 的两轮沿用同一父版链。 (2026-12-30 · 触发项 2612.30834 · [§§III-D–E, IV–VI, Tables II and IV, App. G · manifest.csv and policies.csv](https://arxiv.org/html/2610.07594v3#S4.T2))
- **RoboRSI** · A → A · RoboRSI 保留 A，600 对起点逐例统计新增和丢失的成功。SchemaRUA 补充检索成本，但会提示切换且校准规则有差异。 (2026-12-30 · 触发项 2612.45878 · [§4.5 Fig. 10 and Tables 1, 5. episode_gate.py lines 116–181](https://arxiv.org/html/2610.12424v1#S4.SS5.SSS3.p2.1))
- **RoboCombine** · A → A · RoboCombine 给定正确切换提示仍有控制失败。新博客长任务全败，没有分离切换和动作错误。 (2026-12-30 · 触发项 zhu-rua-4b · [§§3.2, 4.2, 5.2–5.3, Tables 2–3, Apps. C.4 and D.1. README lines 285–297 and handoff_eval/hse.py lines 125–207](https://arxiv.org/html/2610.15425v1#S5.T2))
- **YUBI-Real2Sim** · A → A · YUBI 在控制重建质量时检验真机优胜者。Selection Regret 测视频评分器，缺少重建干预，保留前者为 A。 YUBI-Real2Sim 比较九组场景与任务，仍优先。SO-101 用单项任务的旧检查点补充了如何识别并排除失准的策略家族。 RS2R 在同一场地比较大量轨迹版本，YUBI 改变重建视图并测部署胜者，保留 A。 (2026-12-30 · 触发项 2612.45470 2612.47170 human2sim-persim · [§§III–V, Tables I–II, Fig. 4. Public FR3 Flat release configuration and documented scope.](https://arxiv.org/html/2610.17521v2#S5.T2))
- **DiscoDemo** · A → A · DiscoDemo 保留 A，每任务固定三千条成功示范改变多样性目标。ExpertGen 比较不同方法训练的教师，补充了接触任务结果，真机分母不够明确。 (2026-12-30 · 触发项 2603.15956 · [§§3.2–3.4, 4.1–4.5, App. F.1 Tables 7–8](https://arxiv.org/html/2610.32093v1#A6.T7))
- **ZAP** · B → B · ZAP 用回放接续搜索，Sim-RUA 用规则程序开局。ZAP 的早晚两批示范数量不同，后者未补齐这个对照。 采集阶段同时改变了数据数量与内容。 文章补充读图口径，沿用原研究评级。 (2026-12-30 · 触发项 sim-rua zap-training-blog · [§3, §4.5, Table 4](https://arxiv.org/html/2610.35817v3#S4.SS5.p1.1))
- **CaPtain** · B → B · CaPtain 从同一权重保留早停，只移除逐轮归因。Sim-RUA 补充信号方向的统计，前者仍能更直接衡量任务影响。 (2026-12-30 · 触发项 sim-rua · [§3, §4.1, Fig. 2](https://arxiv.org/html/2610.40799v3#S4.SS1.p1.1))
- **Start suppression** · A → A · Start suppression 检查缺少有效指令时意外完成的十种目标。REAL 补充了有明确指令时的副作用，尚未分离左右差异的原因。 (2026-12-30 · 触发项 2612.46224 · [§§III–V, VII, Tables III–V, Apps B–C, data/libero_goal/{pi05,gr00t_n17_official}.csv by g and cond](https://arxiv.org/html/2610.41609v1#S5.T3))
- **RSIJudge** · S → S · RSIJudge 直接改变判据可见性并复判同批轨迹，保留 S。RoSTA-0.1 展示完成口径的差距，未单独检验提示的影响。 (2026-12-30 · 触发项 2612.46256 · [§§3.1–3.4, 4.2, 5, Table 1, Fig. 5](https://arxiv.org/html/2611.08318v1#S4.SS2.SSS1.Px2.p1.1))
- **Skills and curriculum** · B → B · 发布实现补充了原论文的反馈实验与选版规则，未独立比较不同选版方法，保持原评级。 (2026-12-30 · 触发项 graph-asl-selection · [§§4, 5.3–5.4, Table 2, Fig. 10](https://arxiv.org/html/2611.09030v1#S5.T2.6.1.3))
- **AMP1** · A → A · AMP1 在留出任务上区分笔记和代码。Instant-RUA 在熟悉变体内区分首访与复访成本。评估迁移仍优先读 AMP1。 (2026-12-30 · 触发项 instant-rua · [§§2C, 4E, Fig. 4F–N](https://arxiv.org/html/2611.09892v4#S2.SS3.SSS0.Px1.p2.1))
- **PEAR** · A → A · PEAR 直接输出动作，保留单独的场景内换指令实验。Sim-RUA 表格引用其不同权重的结果，工具不同。 PEAR 固定场景与初态换指令，还有策略对照。4B 记录补充了另一套接口下的位置互换和长任务失败。 每项十局且直接输出动作，和 Sim-RUA 协议不同。 文章补充读图口径，沿用原研究评级。 WoRV-0 的计时协议与硬件不同。PEAR 的同场换指令对照仍是不同问题。 PEAR 仍是直接输出动作的参照。复训与官方权重的算力和训练阶段不同，同预算差距也未分离特权信号的独立贡献。 (2026-12-30 · 触发项 2612.47164 pear-training-blog robota-pd sim-rua zhu-rua-4b · [§§3–5, Fig. 4b](https://arxiv.org/html/2611.18562v2#S4.SS2.p2.1))
- **SimAudit** · A → A · SimAudit 保留 A，实际执行反例并对同一批轨迹重新判分。RoboLab 给出生成流程和静态一致性评估。场景渲染与语言模型打分都未直接测量受控干预后的误判成功。 SimAudit 检查判据是否放过错误状态。此处核对哪份程序实际进入评测，保留前者的优先级。 (2026-12-30 · 触发项 2604.09860 let-there-be-sims · [§§1, 3.2–3.3, 4.2–4.4, Tables 1–2, Apps. C–E](https://arxiv.org/html/2611.25179v1#S4.T2))
- **Contact Harness** · B → B · Contact Harness 区分是否读取力信号与底层柔顺。PreAct 单测预测工具，保留两类证据。 (2026-12-30 · 触发项 2612.34891 · [§§4.2–4.3, Tables 1, 5, App. H](https://arxiv.org/pdf/2611.29377v1#page=9))
- **Judgment-in-the-Loop** · A → A · Judgment-in-the-Loop 固定路由比较接管数据和成功回放的配比。TILDE 改变接管时刻，分别检验教师与学生。 (2026-12-30 · 触发项 2610.25376 · [§§3.4–3.6, 4.1, 4.4, Table 6](https://arxiv.org/html/2611.30188v2#S4.SS4.SSS0.Px1.p1.1))
- **RoboUniverse-10K** · B → B · Sim-RUA 使用部分 RoboUniverse 场景重组任务，未覆盖全库。原文的复位、回放和判据审计仍有效。 沿用旧项目的来源关系。RoboUniverse 仍单独验证重建和任务验收，RS2R 属于轨迹拟合。 (2026-12-30 · 触发项 human2sim-persim sim-rua · [§§2.3, 3.1, 4.1–4.2, Fig. 9, Table 3](https://arxiv.org/html/2611.31002v1#S4.T3.6.1.3))
- **RUIBench** · A → A · RUIBench 更直接比较接口差异。RoboX 还改变规划与上下文，并测强化学习时的组内成败。 RUIBench 采用多实例和受控接口。RoboWild 改提示并混有不同预算，保留原方法优先级。 (2026-12-30 · 触发项 2612.46910 robowild-prompts · [§§4.1–4.2, 5.1–5.2, Table 3](https://arxiv.org/html/2611.31115v1#S5.SS1.SSS0.Px2.p1.1))
- **RoboClock** · A → A · RoboClock 把物理完成、按时完成和模型等待分开，仍为 A。ChunkResume 在位置控制任务上找到更底层的时间损失来源。 (2026-12-30 · 触发项 2612.46317 · [§§3.1, 4.1–4.3, 5–7, Tables 5, 9, Figs. 3, 5](https://arxiv.org/html/2611.32233v1#S5.T5))
- **X-Harness** · S → S · X-Harness 在更大规模下改变运行时介入方式。E5prit 修订使得同时报告开发和部署预算更重要。 X-Harness 能单独测在线介入，DRUA 记录部署前累积练习的结果，保留两者。 X-Harness 直接改变运行时介入频率。ManiCycle 重点在部署间修复，前者的运行时对照仍独立。 (2026-12-30 · 触发项 2612.30834 2612.43366 drua · [§3.2, §5.3, Fig. 8](https://arxiv.org/html/2611.34778v2#S3.SS2.p4.1))
- **Fast-RUA** · B → B · 保留 Fast-RUA 的五项真机实验和原始 50.8%。Sim-RUA 使用自己的 52.7% 复测作同场基线。 独立复训只覆盖八项练习任务，初始化和采样预算均不同。它提醒检查行为变化和逐局得失，不改原实验结论。 Sim-RUA 另行复测发布权重为 52.7%。 文章补充读图口径，沿用原研究评级。 (2026-12-30 · 触发项 fast-rua-9b-exam fast-rua-blog sim-rua · [§§3.1, 4.4, 5, Fig. 6](https://arxiv.org/html/2612.06021v3#S4.SS4.p1.1))
- **Agentic Data Curation** · S → S · Agentic Data Curation 用学生首次偏离位置反修教师。Sim-RUA 共享胜局但没有按学生失败位置修改教师，保留原精选。 Agentic Data Curation 保留 S，依据学生失败修订生成器。AnyTask 用教师脚本并行执行的反馈，记录了抽屉上的退步。 Agentic Data Curation 保留 S，能把仿真学生失败追溯至教师程序。SimScale 固定轨迹量给出真机反例，同时改变节奏与视角，未检验同一套学生反馈流程。 Agentic Data Curation 保留 S，可把学生失败定位到教师程序节点并据此改写生成器。SynthDemo-RL 根据教师自身的执行失败调参，测出 PPO 前的学生覆盖率，尚未检验按该覆盖率分配示范预算的收益。 与论文共享数据。咖啡任务的修复同时改了多处。 文章补充读图口径，沿用原研究评级。 Agentic Data Curation 仍为 S，可定位学生首次偏离并改写数据流程。CGPL 补充六例接管测试和固定教师的蒸馏对照，训练种子仍只有一个。 Agentic Data Curation 根据学生偏离修订教师。ManiCycle 的两个修复方向作用于学生数据和权重，保留前者的教师对照。 (2026-12-30 · 触发项 2512.17853 2609.21650 2611.41502 2612.30834 2612.46251 bair-teacher-gap sim-rua · [§§3.2–3.4, 4.2, Tables 2–4, Fig. 4](https://arxiv.org/html/2612.06252v2#S4.SS2.SSS0.Px1.p1.1))
- **Cléo** · A → A · Cléo 保留 A，逐版调整模拟器并重复测试策略。GRID 解释状态接口为何会在部署时失效，缺少同类任务结果对照。 Cléo 验证了多物体上的部署策略。RS2R 补充固定指令下的物理标定诊断，依赖可重复的乐器、预先导出的轨迹和每个目标单次开发，仍优先读 Cléo。 Cléo 按真机失败改仿真并重训。ManiCycle 展示几何筛查与权重修复，但没有隔离重建质量的影响，保留 Cléo 的 A 级。 保留 Cléo。真机试验暴露仿真缺口后再开发，检验从仿真到部署的循环。ALTER 检验保旧，ManiCycle 的几何筛查未单独测试改进仿真能否修复真机表现。 (2026-12-30 · 触发项 2612.30834 @shortlist grid-auto-engineering human2sim-persim · [§§3.1–3.4, 4.1, 5, Figs. 6–7, 12–13](https://arxiv.org/html/2612.07934v1#S4.F7.sf2))
- **Code as DAgger** · B → B · Code as DAgger 在真机配对检验加入仿真修复段的收益。ManiCycle 的 372 个起点只在仿真中共用，不能替代真机对照。 (2026-12-30 · 触发项 2612.30834 · [§§3.2–3.4, 4.3, 4.6, Tables 2–3](https://arxiv.org/html/2612.10332v1#S4.T3))
- **Patch, Don’t Retrain** · B → B · Patch, Don’t Retrain 追踪多轮编辑在不同视觉条件下的表现。西门子补充单故障的逐局得失和反向编辑，尚未验证合并后的保留效果。 Patch, Don’t Retrain 跟踪多轮编辑的阴影条件。这里另测干净与随机化环境，交代了特权信息和撤回的编辑。 (2026-12-30 · 触发项 2611.31715 astra-weight-edit · [§§III, IV-A–E, V, Table I](https://arxiv.org/html/2612.10458v1#S4.T1.4.3))
- **StED** · S → S · StED 固定交互量并从同一状态分叉。Sim-RUA 估计动作价值，不能替代直接比较另一个动作的效果。 (2026-12-30 · 触发项 sim-rua · [§§4.2–4.4, 5.1, 5.3, 5.5, Tables 3–4, §6](https://arxiv.org/html/2612.12927v1#S5.SS3.p2.1))
- **CoEvoDAgger** · B → B · CoEvoDAgger 固定轨迹数对比局部修复与全段接管。ManiCycle 同时开放权重编辑，保留两类实验。 CoEvoDAgger 固定轨迹量比较局部接管与全程接管。RoboCoEvo 另测程序换策略后的失效，但同步修改了检测和恢复逻辑。 SimDAgger 显式检查读档漂移，CoEvoDAgger 在恢复后比较交还控制的效果，互相补充。 (2026-12-30 · 触发项 2611.19081 2612.30834 simdagger · [§§III-B–E, IV-B, V, Table II](https://arxiv.org/html/2612.13474v1#S3.T2.8.1.3))
- **EDIT** · B → B · EDIT 直接改变能否读取运行历史。ManiCycle 共用一套验收比较不同修复方案，未分离历史记录的作用，两者保留 B。 (2026-12-30 · 触发项 2612.30834 · [Tables 2 and 4, 12 policies per task and the physical approval rule](https://arxiv.org/html/2612.14417v3#S4.T2))
- **ALTER** · A → A · ALTER 四次独立编辑均重测新旧任务。ManiCycle 可对比同起点修复与退步，但没有独立重复整个选路过程，保留 ALTER 的 A 级。 ALTER 多次独立运行开发智能体。这里提供同样纠正数据下的固定算法对照，保留 ALTER 的优先级。 WeightSmith 同起点复跑原版能揭示环境噪声。ALTER 另测四次独立编辑的迁移与保留，维持 A。 ALTER 多次修改 VLA 并测旧任务保留。DriveSurgeon 补充过度刹车造成的闭环失败。流程多处同时改变，不能归因于单项保护规则。 ALTER 先学习新任务再测原技能保留。词元修复隔离了更窄的输入集合，难以证明同样的技能迁移。保留 ALTER 的优先级。 保留 ALTER。比较四次独立编辑的保旧和学新，能看到挑最佳版本的偏差。Cléo 更适合检验真机反馈，ManiCycle 的单条开发链给不出跨次差异。 (2026-12-30 · 触发项 2611.09376 2611.11894 2612.16385 2612.19798 2612.30834 @shortlist · [§§III-B–C, IV-A–C, Table II](https://arxiv.org/html/2612.16706v1#S4.T2.2.4))
- **PyRUA-Coder 1.0** · A → A · PyRUA-Coder 保持 2,048 条轨迹和代码一致，仅改示范注释。Sim-RUA 尚未固定内容来验证真值写法，保留原精选。 PyRUA-Coder 固定可执行代码，在未见仿真环境检验标注变化，保留 A。EVA-RUA 在原 LIBERO 任务上对照数据配比，未做相同的迁移对照。 PyRUA-Coder 控制是否展示解释。WoRV-0 检查依据何时出现，尚未分离这种检查对学生的收益。 (2026-12-30 · 触发项 2612.47164 eva-rua sim-rua · [§4.2, Fig. 6, Table 4, §4.3](https://arxiv.org/html/2612.17172v1#S4.SS2.p1.1))
- **Weight repair** · B → B · Weight repair 检验已有轨迹下的离线修改。ManiCycle 允许继续采数，不能回答相同的无新增交互问题。 (2026-12-30 · 触发项 2612.30834 · [§§III-B–C, V-B, Table IV](https://arxiv.org/html/2612.17806v1#S5.SS2.p1.1))
- **ReCaP** · B → B · ReCaP 检查程序能否回到指定阶段。Rewind-IL 另测机械臂回位与清空缓存后的完整任务表现，没有程序交还环节。 (2026-12-30 · 触发项 2604.16683 · [§III-A, §IV, §V-B, Fig. 4](https://arxiv.org/html/2612.17848v1#S5.SS2.p2.1))
- **AGenCode** · A → A · AGenCode 仍为 A，与 PPO 对比时统一了观测和训练实例。LAW 增加了相机扰动，但两个最强策略使用的视角不同。 AGenCode 仍有同观测与训练实例下的 PPO 对照。Pixel Code Policy 从示范选出三个程序中的最佳版，模拟对手是联合训练的榜单模型。 (2026-12-30 · 触发项 2611.40331 2612.45610 · [§§IV-A–B, V-A, V-E, VI, Table II](https://arxiv.org/html/2612.20951v1#S5.SS1.p2.1))
- **PRIORA** · C → C · 保持 PRIORA 原评级。这批记录可追踪缺失分数，但来自另一套基准，每项仅一个公开实例，也没有控制器对照。 (2026-12-30 · 触发项 priora-behavior-301 · [§§3.4, 4.2, 5](https://arxiv.org/html/2612.22936v1#S4.SS2.p2.1))
- **Smoke Before Fire** · S → S · Smoke Before Fire 在同一告警状态分支并统计救回与损失，仍为 S。DriveSys² 提供了部分接管的路线配对，但接管时的状态可能不同。 Smoke Before Fire 在同一步数预算统计接管收益与代价。TILDE 另测蒸馏后的学生，保留两个问题。 (2026-12-30 · 触发项 2610.25376 2612.46665 · [v3 §§3.4, 4.3, Apps. B.2, G.1–G.2, Tables 3, 16–17](https://arxiv.org/html/2612.24820v3#S4.T3))
- **Narcissus** · A → A · Narcissus 在真机上检验了整套标定方案。此处单独检验相机几何，范围限于仿真，保留两项。 Narcissus 校准后还在五个新布局验证实际操作。新研究测未见动作的预测，尚未验证策略迁移和等成本下如何选探测动作，保留前者的优先级。 Narcissus 仍提供完整装配的真机迁移对照。RS2R 检验录制轨迹的物理误差，缺少新布局闭环对照。 Narcissus 在固定装配任务上比较重建方法。RoboBuilder 在熟悉赛道上还改变了机械结构，复测无法单独检验仿真器贡献。 (2026-12-30 · 触发项 2611.23855 2612.45572 2612.46009 human2sim-persim · [§§2.1, 2.5, 4.5–4.6, Tables 4–5](https://arxiv.org/html/2612.26114v1#S4.T4.2.3))
- **TwinTrial** · S → S · TwinTrial 逐局匹配真机和仿真，可定位误判方向。新研究补充了按录像选策略的代价，未检验仿真如何影响选择，保留前者的优先级。 (2026-12-30 · 触发项 2612.47170 · [v2 §§3.3, 4.1–4.2, Table 3, Code and Data Availability. Franka419 metadata and five closed-loop verdict files](https://arxiv.org/html/2612.26425v2#S4.T3))
- **StreamRUA** · B → B · 原 StreamRUA 首次纠正运动的对照仍适用。这里延长了观测并采用不同运动方式，单列共同完成时间。 (2026-12-30 · 触发项 actahead · [v2 §§3–5, Tables 3–6, App. A Table 9](https://arxiv.org/html/2612.26902v2#S4.T5))
- **WISP** · B → B · WISP 覆盖多项真机技能，并给出试验数。V2W 补充单任务的固定视觉前端和多轮真机修订。两者均保留为专项参考。 (2026-12-30 · 触发项 2612.46069 · [§§IV-A–B, V-B, Table II](https://arxiv.org/html/2612.29333v1#S5.SS2.SSS2.p1.1))
- **FOCUS** · S → S · FOCUS 跨更多任务验证示范可观测性。新工作定位上游导出缺陷，真机样本少，尚未用选择性保护方案重训，保留前者优先级。 (2026-12-30 · 触发项 2612.46019 · [§§4.1–4.4, 5.1–5.5, Fig. 4b, §6, App. A.1–A.3. Project task plots, lines 1009–1059](https://arxiv.org/html/2612.29411v2#S5.F4))
- **ManiCycle** · B → B · 维持 B，核验从 L2 升至 L3。实测选版接口在结果不完整时可能改变决定，常规评测脚本两边使用相同清单。WeightSmith 揭示离线动作修正与闭环成败可能相反，TILDE 分开了教师恢复与学生收益。ManiCycle 缺少相同开发预算下固定选路与自主选路的对照，跨任务保留仍优先读 ALTER，按真机反馈再开发优先读 Cléo。 (2026-12-30 · 触发项 2604.16683 2609.17745 2609.38178 2610.25376 2611.08462 2611.09376 2611.11894 2611.19081 2611.23855 2611.31715 2611.40331 2612.00939 2612.16385 2612.19798 2612.30834 2612.33920 2612.46069 astra-weight-edit graph-asl-selection let-there-be-sims manicycle-reference simdagger · [§§III–V, Table II, Fig. 12. cycle.py 94–168, protocol.py 72–146, evaluate_act.py 84–164. Offline tests and table recount.](https://arxiv.org/html/2612.30834v1#S4.SS3.SSS0.Px3.p1.1))
- **ResetBot** · B → B · ResetBot 检验复位状态如何影响后续学习。此处检验能否避免外部复位，两种证据都保留。 (2026-12-30 · 触发项 2609.17745 · [§§IV–VI, Figs. 4, 7](https://arxiv.org/html/2612.31359v1#S5.SS2.p3.1))
- **Counterfactual recoverability** · B → B · 原工作衡量延迟后动作是否仍可挽回，REVERSAL-BENCH 改变任务环境中的可逆程度。 (2026-12-30 · 触发项 2609.17745 · [§§IV–VII, Tables VI, VIII, XI and §V replay audit](https://arxiv.org/html/2612.32650v1#S6.T6))
- **Targeted Trajectory Repair** · A → A · TTR 在六项真机任务上固定最终轨迹量。ManiCycle 的随机补示范对照没有分离编辑与定向采样，选数据策略仍优先读 TTR。 Targeted Trajectory Repair 在六项任务上固定总训练量。此处补充接管时间对采样的影响，主对照范围更窄。 Targeted Trajectory Repair 配平训练轨迹量并真机验收学生。SimDAgger 公开复位逻辑与采集产量，缺相同层次的部署证据。 (2026-12-30 · 触发项 2612.30834 2612.33920 simdagger · [§§3–4, Tables 2–3 and App. A](https://arxiv.org/html/2612.32777v1#Sx4.T3))
- **PRIME** · S → S · PRIME 改变环境池时固定 100 次更新和每次 256 条入选轨迹。Sim-RUA 的任务构成改变，各组采样总开销未列清。判断扩容价值仍优先读 PRIME。 (2026-12-30 · 触发项 sim-rua · [§§3.2–3.3, 4.1–4.4, 4.7, Fig. 3, Tables 2–3, 7](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1))
- **LiveRUA** · A → A · 原 LiveRUA 固定 27B 规划器，每种扰动测 120 个起点。独立实验可检验报警与恢复的区别，四组起点不足以取代原对照。 LiveRUA 保留同一 27B 模型切换目标的对照。DuoRUA 纳入模拟用户，区分计划修正与整局完成，实际驱动手臂的模型换成了 9B。 (2026-12-30 · 触发项 2612.46803 liverua-drift-a100 · [§§3–5, Tables 3–5, App. A Tables 10–12](https://arxiv.org/html/2612.34811v1#A1.T10))
- **PreAct** · B → B · 新版把标题和工具名改为 PreAct，表 3 两类任务的效应方向和数值都保留，沿用原节点与 B 级。 (2026-12-30 · 触发项 2612.34891 · [v2 §4 Tables 2–3 and Appendix B. Formerly FoCo-WAM.](https://arxiv.org/html/2612.34891v2#S4.T3))
- **Datum** · B → B · Datum 用真值填写解释和指令，Sim-RUA 要求使用可测量的量。动作接口和任务分布都不同，保留两种路径。 (2026-12-30 · 触发项 sim-rua · [§§3, 4.2–4.4, 6, Fig. 7, App. F Table 13](https://arxiv.org/html/2612.35146v1#S4.SS4.p6.1))
- **Project MoMaInf** · B → B · MoMaInf 的 16 个起点评训练效果。PreAct 在执行时预测接触，不能支持其训练增益。 (2026-12-30 · 触发项 2612.34891 · [§§3.2–4.3, Fig. D6 (p. 40), Fig. D4, Tables D2–D3 (pp. 39–42)](https://arxiv.org/html/2612.35350v1#A4.F6))
- **HiPhys-RSI** · B → B · HiPhys-RSI 比较公开和隐藏评测。此处补充公开集上每项最强训练策略的对照。 (2026-12-30 · 触发项 2612.00939 · [§§4.1–4.6, 6.1–6.6, Figs. 2–6](https://arxiv.org/html/2612.35965v1#S6.SS3.p1.1))
- **Visual reward audit** · A → A · 原研究考察相同排序下的训练收益。Selection Regret 关注冻结策略选错的代价，不能替换训练对照。 (2026-12-30 · 触发项 2612.47170 · [§§3–4, Fig. 2, Apps. B–D](https://arxiv.org/html/2612.36350v1#S4.SS2.p3.1))
- **FlashRobo** · B → B · FlashRobo 在两档预算下比较同系列模型。Robota-PD 另改奖励和训练量，无法替代该预算测试。 (2026-12-30 · 触发项 robota-pd · [Table 2, Fig. 6, §§3–5, trainer/length_reward.py](https://arxiv.org/html/2612.36461v1#S3.T2))
- **Litchi** · S → S · Litchi 用数值和解析检查验证扩展。RoboBuilder 用旧实物失败验收改动，未隔离具体求解器，保留前者。 (2026-12-30 · 触发项 2611.23855 · [v2 §6, Fig. 10, pp. 11–12. LitchiCore v2 §6.3 Table 3](https://arxiv.org/pdf/2612.38163v2#page=11))
- **Robo-Pi** · B → B · Robo-Pi 单列双方都成功时的时长。Galbot 补充限时视角，缺少逐局交集，两项各有价值。 RoboX 在另一任务集改变了整套工具和规划。Robo-Pi 关于共同成功样本耗时的结论仍独立。 Robo-Pi 在 180 项任务上比较执行框架的请求开销。RoboWild 跨批次改提示，补充工具使用记录，未改变原有延迟结论。 维持 B。Sol 补充分开计算完成时间和试验结束时间，补足 Astra 的 180 题对照。博客和论文引用同一实验。 (2026-12-30 · 触发项 2612.46910 galbot-rua robo-pi-time robowild-prompts · [§§3–4, Tables 4–5, Fig. 8. replay.py 37–102](https://arxiv.org/html/2612.38661v1#S4.T5))
- **RUA-Forget** · A → A · RUA-Forget 对同一批 131 段历史分别测试滑脱和抓稳，保留 A。这里改变训练起点配比，目前只有开发验证结果。 (2026-12-30 · 触发项 grasp-recovery-curriculum · [§§2.1–2.4, 4, 6, Tables 1, 10, 22, 37, 43 and Appendix F](https://arxiv.org/html/2612.41181v1#S2.T1))
- **RUA-R1** · A → A · RUA-R1 记录不同环境数下实际进入训练的数据构成。Sim-RUA 展示迁移，未给出同样的入选比例，保留前者。 RUA-R1 追踪哪些环境的样本最终进入训练。RoboX 改变同一任务上能否产生不同结果，两者影响采样的环节不同。 (2026-12-30 · 触发项 2612.46910 sim-rua · [v2 Tables 3, 4 and 13, same-step comparisons and separate three- and four-suite totals](https://arxiv.org/html/2612.41437v2#S5.T4))
- **Uni-MemRSI** · B → B · 记忆对照的净收益集中在插钥匙。DRUA 只报分组均值，不能外推该记忆效果。 (2026-12-30 · 触发项 drua · [§3.2 Eq. 5 and memory update, §§4.1–4.3 Tables 1–2, §4.5.4, Appendix A Table A.1.](https://arxiv.org/html/2612.41662v1#S4.T2))
- **LazyRUA** · B → B · LazyRUA 配对统计省下的请求和额外轮次。Instant-RUA 的重复访问有不同历史，分别保留。 (2026-12-30 · 触发项 instant-rua · [§§3.2–3.5 and 4.1–4.5, Tables 1–4, Fig. 4 and §5.](https://arxiv.org/html/2612.42814v1#S4.T2))
- **E5prit** · B → B · Galbot 在同一运行时切换串行与流式，E5prit 另有部署前练习，两者的计时基准不同。 表 A1 有九项在线成功率改变，插钥匙从 70% 修订为 100%。旧版胜平负 7/10/17 改为 3/11/20。尚缺逐局配对和等开发成本对照，维持 B。 (2026-12-30 · 触发项 2612.43366 galbot-rua · [v2 Tables 2–3 and A1 versus v1 Table A1, 34 matched task names](https://arxiv.org/html/2612.43366v2#A1.T1))
- **GoodRUA** · B → B · GoodRUA 给出采样组数与耗时。Sim-RUA 的初期混合组比例来自另一任务池，不能直接比较吞吐。 GoodRUA 直接计量筛选的耗时。RoboX 提高混合组比例，但没有和相同吞吐的筛选方法配对。 (2026-12-30 · 触发项 2612.46910 sim-rua · [Tables 1–4, evaluation split, group budgets and step-190 exception](https://arxiv.org/html/2612.44628v1#S4.T3))
- **AirDive** · A → A · AirDive 在同一批 40 个告警分歧点强制比较不同处理方式，保留 A。9B 实验揭示训练后的行为变化，但两个模型遇到的抓空情况不同。 (2026-12-30 · 触发项 fast-rua-9b-exam · [Technical report pp. 31, 37–38, main paper Fig. 4, report archive replay/layouts.csv, replay/trials.csv and retry/trials.csv](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37))
- **DM1-Flash** · B → B · RoboLab 数据未说明推理档位，不能与 DM1-Flash 的两种真机模式直接比较。 (2026-12-30 · 触发项 dm1-robolab-verdict · [§6 thinking comparison and Tables 1 and 7. Same 178-task panel as the technical report.](https://arxiv.org/html/2612.44337v1#S6.SS2.SSS1.p2.1))
- **DRUA** · B → B · SchemaRUA 重访旧工况，DRUA 测未练任务，保留后者的跨任务对照。 RS2R 的版本会重拟合仿真，DRUA 的后续记录未验证同类物理更新，保留 B。 练习范围增加后，RoboDojo 留出组只多 0.1 分。动态记录仍缺独立重复开发，维持 B。 (2026-12-30 · 触发项 2612.45878 drua human2sim-persim · [Round 2, accepted RoboDojo generations 2–3, RoboCasa 15–17 and RUABench 1–7](https://github.com/SMU-DIGA/drua/blob/be386ae40e63604f91751b78c96177199fe6acf2/data.json))
- **Franka RSI v12** · B → B · 五条盲测链检验选修复工具的策略，DRUA 是一条持续记录，保留前者的独立开发对照。 (2026-12-30 · 触发项 drua · [V12 report lines 7–21 and 34–61. study.py 236–319, retention.py 1–5 and 81–109, selectors.json U0 through U2.](https://github.com/rocos-sia/code-policy/blob/e6e36c758ffb5731dfc5e16f23800d56ed5076ee/docs/RSI_V12_META_REPORT.md#L34-L61))
- **Franka RSI v7.2** · B → B · 96 个配置共用起点，能分辨哪些失败发生变化。DRUA 目前没有逐局记录。 (2026-12-30 · 触发项 drua · [v72-20261228-0036. Report lines 7–11, 21–41, 47–71, 123–140 and 153–155. Candidate selection lines 67–102, strict scoring lines 88–118 and paired bootstrap lines 8–48.](https://github.com/rocos-sia/code-policy/blob/1f6563d1863fab3ea534a67c1d6a5b4bd5c13d97/docs/RSI_V7_2_REPORT.md#L47-L71))
- **Franka RSI v9.1** · B → B · 已有实验在固定控制器上开关保护。DRUA 同时更改程序，没有分离保护作用。 (2026-12-30 · 触发项 drua · [28 December v9.1 report §§1–5.1, study.py lines 78–89 and 197–255, five frozen chain JSONs.](https://github.com/rocos-sia/code-policy/blob/d70c640b09974dbfbd29a284cfc8d660168b43e6/docs/RSI_V9_1_REPORT.md#L155-L180))
- **Instant-RUA** · B → B · 论文拆出首访和复访耗时，补充禁用程序库的对照。每个变体只有一种访问顺序，迁移证据仍有限。 SchemaRUA 的试走需要额外校准，Instant-RUA 对复访省调用的核算仍有价值。 (2026-12-30 · 触发项 2612.45878 instant-rua · [Section 4.6, Tables 1, 2 and 4, Figure 5. Earlier metrics/starts.csv recount.](https://arxiv.org/html/2612.46283v1#S4.T4))
- **mini-RUA** · A → A · mini-RUA 留出 1,600 个起点比较框架。DRUA 衡量单条开发链，保留前者。 (2026-12-30 · 触发项 drua · [Release comparison lines 8–76, 16,000 LIBERO episode rows, earlier finish-check comparisons rows 2–8](https://github.com/yunbeiz/mini-RUA/blob/4308d38eeaecfcf7f3bbceb7f07eb0f704936ca2/docs/release-results.md#L8-L76))
- **Native-RUA · RoboDojo clocks** · B → B · Native-RUA 对齐了初态并记录物理持续推进。Galbot 报告墙钟分布，不能用它推断同样的实时排名。 (2026-12-30 · 触发项 galbot-rua · [All 250 matched IDs in both results files, submission settings and held targets in realtime.py lines 60–87](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/results.jsonl))
- **PyRUA-Coder · RoboLab-120** · B → B · PyRUA-Coder 留有取电钻的状态级检查。DM1 记录补充两种方向的分歧，接触和抬升条件仍依赖原有分析。 (2026-12-30 · 触发项 dm1-robolab-verdict · [1,200 rows, ten PickDrillTask state records, task lines 17–40, conditions 216–257, submission rules 64–69](https://huggingface.co/datasets/DAGroup-PKU/PyRUA-Coder-1.0-robolab-eval-results/blob/0e54af6c012e5d2db3cb5ae47030576b659269c4/results.jsonl))
- **robocoder** · B → B · RoboCoder 独立开发三次，可观察留出失败是否重复。DRUA 尚无独立重复。 (2026-12-30 · 触发项 drua · [README lines 7–14, 26–36 and 58–67, FEATURES task ladder, archived development index and current gate.](https://github.com/jdoseph/robocoder/blob/bf34d873710789b7d140b7527abbe60ce3b8538e/README.md#L58-L67))
- **Robota-PD** · B → B · WoRV-0 重算监督标签，Robota-PD 在相同起点比较师生轨迹。分别保留两种学习信号。 论文在案例复核之外补齐了同起点师生组和累计算力。接口与奖励同时改变，保留专项参考评级。 (2026-12-30 · 触发项 2612.47164 robota-pd · [Sections 2.1 and 4.1–4.4, Figure 5, Tables 1–3 and 6. Earlier Fast project example in case.js.](https://arxiv.org/html/2612.46308v1#S4.T1))
- **RUA-FactoryBench** · B → B · 原实验验证按键和堵转后的重试与停机，DRUA 的达标分无法重建该过程。 (2026-12-30 · 触发项 drua · [D01 pilot report, 36 cells, stop actor and deadline compliance](https://github.com/terrense/aubo-rua-mujoco-bench/blob/bf92ee495e1fc8ef8c648b1c599b1abe1a0e1c67/docs/pilot.md#L7-L40))
- **RUA-RSI** · S → S · E5prit 更正逐任务表，未匹配两种开发预算。RUA-RSI 仍能逐起点核查预演后的得失。 RUA-RSI 逐局比较预演收益和损失。DRUA 继续记录代际迁移，缺少同起点预演对照。 (2026-12-30 · 触发项 2612.43366 drua · [Appendix G, first ten jointly completed layouts per task, Tables 4, 5, A2, A4 and A6](https://arxiv.org/html/2612.43061v1#A7.T6))
- **S²Ctrl** · A → A · S²Ctrl 固定建议内容并改变送达时刻。ActAhead 同时改了规划和运动速度，分离延迟效应仍优先读前者。 (2026-12-30 · 触发项 actahead · [Tables 2, 3, B.2 and §4.5, controlled deliveries versus live serving](https://arxiv.org/html/2612.45130v1#A2.T2))
- **Telos** · B → B · Telos 固定训练步数比较技能发现，DRUA 练习题量持续变化，保留等预算反例。 (2026-12-30 · 触发项 drua · [Matched training report lines 3–19, MATCHED.md allocation and amendment, seeds 100–145.](https://github.com/RezusDarsus/Telos/blob/edef57c116e12383d95abe20c9a43c17fe8ea75f/results/matched-training/REPORT.md#L3-L19))

### 本轮关联范围

- **Sim-RUA** (sim-rua) · 复评 2610.35817, 2610.40799, 2611.18562, 2611.31002, 2612.06021, 2612.06252, 2612.12927, 2612.17172, 2612.33800, 2612.35146, 2612.41437, 2612.44628　从同一 9B 权重出发，只练 LIBERO 在 RoboLab 提高 3.8 个百分点，混入生成任务提高 14.4 个点。该对照值得跟踪，PRIME 对实际训练轨迹量控制得更好。 PRIME 改变环境池时固定 100 次更新和每次 256 条入选轨迹。Sim-RUA 的任务构成改变，各组采样总开销未列清。判断扩容价值仍优先读 PRIME。 保留 Fast-RUA 的五项真机实验和原始 50.8%。Sim-RUA 使用自己的 52.7% 复测作同场基线。 PEAR 直接输出动作，保留单独的场景内换指令实验。Sim-RUA 表格引用其不同权重的结果，工具不同。 CaPtain 从同一权重保留早停，只移除逐轮归因。Sim-RUA 补充信号方向的统计，前者仍能更直接衡量任务影响。 ZAP 用回放接续搜索，Sim-RUA 用规则程序开局。ZAP 的早晚两批示范数量不同，后者未补齐这个对照。 Datum 用真值填写解释和指令，Sim-RUA 要求使用可测量的量。动作接口和任务分布都不同，保留两种路径。 Agentic Data Curation 用学生首次偏离位置反修教师。Sim-RUA 共享胜局但没有按学生失败位置修改教师，保留原精选。 PyRUA-Coder 保持 2,048 条轨迹和代码一致，仅改示范注释。Sim-RUA 尚未固定内容来验证真值写法，保留原精选。 RUA-R1 记录不同环境数下实际进入训练的数据构成。Sim-RUA 展示迁移，未给出同样的入选比例，保留前者。 StED 固定交互量并从同一状态分叉。Sim-RUA 估计动作价值，不能替代直接比较另一个动作的效果。 Sim-RUA 使用部分 RoboUniverse 场景重组任务，未覆盖全库。原文的复位、回放和判据审计仍有效。 GoodRUA 给出采样组数与耗时。Sim-RUA 的初期混合组比例来自另一任务池，不能直接比较吞吐。
  - 补查线索　World-model RL (2612.35592, S), PARIS (2612.34830, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), RoboDojo (2607.04434, B), AgenticRoboRL (2610.28589, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), FlashRobo (2612.36461, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Simple-RUA (simple-rua-rupo, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **He Zhu · 4B RUA** (zhu-rua-4b) · 复评 2610.15425, 2611.18562　换位置暴露了改写指令未发现的问题。把成功轨迹收进下一轮前，应单独测换布局。 PEAR 固定场景与初态换指令，还有策略对照。4B 记录补充了另一套接口下的位置互换和长任务失败。 RoboCombine 给定正确切换提示仍有控制失败。新博客长任务全败，没有分离切换和动作错误。
  - 补查线索　PRIME (2612.33800, S), World-model RL (2612.35592, S), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), RUA-R1 (2612.41437, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), GoodRUA (2612.44628, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Simple-RUA (simple-rua-rupo, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **GRID · Auto Engineering** (grid-auto-engineering) · 复评 2612.07934　仿真教师依赖的状态可能赶不上真机控制周期，部署学生时要一起验证观测链路。 Cléo 保留 A，逐版调整模拟器并重复测试策略。GRID 解释状态接口为何会在部署时失效，缺少同类任务结果对照。
  - 补查线索　EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **AnyTask** (2512.17853) · 复评 2612.06252　应登记教师可调用的技能。按采集成功率选数据，排序可能与学生表现相反。 Agentic Data Curation 保留 S，依据学生失败修订生成器。AnyTask 用教师脚本并行执行的反馈，记录了抽屉上的退步。
  - 补查线索　StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **ExpertGen** (2603.15956) · 复评 2610.32093　教师更强后，还应验证部署时的视觉学生能否获益，以及哪些扰动依然会导致失败。 DiscoDemo 保留 A，每任务固定三千条成功示范改变多样性目标。ExpertGen 比较不同方法训练的教师，补充了接触任务结果，真机分母不够明确。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **SimScale** (2611.41502) · 复评 2612.06252　教师示范需要让学生看见决策线索。即使没有接触，也应标注为看清目标而移动相机的动作。 Agentic Data Curation 保留 S，能把仿真学生失败追溯至教师程序。SimScale 固定轨迹量给出真机反例，同时改变节奏与视角，未检验同一套学生反馈流程。
  - 补查线索　StED (2612.12927, S), FOCUS (2612.29411, S), SimEX (2609.38982, A), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), Sim–real co-training (2604.13645, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), Agentic Real2Sim (2607.19190, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **Fast-RUA · 9B retraining** (fast-rua-9b-exam) · 复评 2612.06021, airdive-look-again　模型更常检查，整局仍可能失败。需追踪终局奖励分给了哪些轮次，复查新观测是否改变动作和物理结果。 AirDive 在同一批 40 个告警分歧点强制比较不同处理方式，保留 A。9B 实验揭示训练后的行为变化，但两个模型遇到的抓空情况不同。 独立复训只覆盖八项练习任务，初始化和采样预算均不同。它提醒检查行为变化和逐局得失，不改原实验结论。
  - 补查线索　PRIME (2612.33800, S), World-model RL (2612.35592, S), PEAR (2611.18562, A), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), RUA-R1 (2612.41437, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), GoodRUA (2612.44628, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Simple-RUA (simple-rua-rupo, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **Stable grasp curriculum** (grasp-recovery-curriculum) · 复评 2612.41181　只用失败训练恢复，可能让模型破坏已经抓稳的状态。训练中保留正常起点，分开统计多余干预和挽救成功。 RUA-Forget 对同一批 131 段历史分别测试滑脱和抓稳，保留 A。这里改变训练起点配比，目前只有开发验证结果。
  - 补查线索　PRIME (2612.33800, S), World-model RL (2612.35592, S), PEAR (2611.18562, A), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), RUA-R1 (2612.41437, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), GoodRUA (2612.44628, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Simple-RUA (simple-rua-rupo, B), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **EVA-RUA** (eva-rua) · 复评 2612.17172　采购新标注前，可以用重复现有仿真样本作对照。固定交互轮次，比较各来源单用、混用及各任务得失。 PyRUA-Coder 固定可执行代码，在未见仿真环境检验标注变化，保留 A。EVA-RUA 在原 LIBERO 任务上对照数据配比，未做相同的迁移对照。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), AMP1 (2611.09892, A), PEAR (2611.18562, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), OpenRUA (2610.02459, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), RoboArchitect (2610.42141, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), ForceHarness (2611.21099, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), Reasoning on Call (2611.26341, B), AgentRoboCritic (2611.26613, B), PICKER (2611.30099, B), ACAP (2611.31205, B), RoboHarness-RL (2611.32016, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Fast-RUA (2612.06021, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), SpecRUA (2612.14929, B), Unified-RUA (2612.16356, B), Lento 1.0 (2612.18627, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), Native control (2612.22941, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), Uni-Robot-Agent (2611.01560, C), JustRUA (2611.16009, C), Next-Manip (2611.32533, C), Neso (2612.02557, C), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **SynthDemo-RL** (2609.21650) · 复评 2612.06252　开始稀疏奖励训练前，先看学生在哪些任务上已经偶尔能成功。训练后再单列哪些原本能完成的任务变为全败。均值上升可能掩盖这两类问题。 Agentic Data Curation 保留 S，可把学生失败定位到教师程序节点并据此改写生成器。SynthDemo-RL 根据教师自身的执行失败调参，测出 PPO 前的学生覆盖率，尚未检验按该覆盖率分配示范预算的收益。
  - 补查线索　StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), Physical Agency (2607.21725, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **RoboLab** (2604.09860) · 复评 2611.25179　任务能够加载、引用正确的物体，仍可能奖励错误行为。任务生成、策略接口和隐藏验收应分开，整任务完成和子任务得分也要分别记录。 SimAudit 保留 A，实际执行反例并对同一批轨迹重新判分。RoboLab 给出生成流程和静态一致性评估。场景渲染与语言模型打分都未直接测量受控干预后的误判成功。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), Soft-body Real2Sim-Eval (2511.04665, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **BAIR · Teacher gap** (bair-teacher-gap) · 复评 2612.06252　四项任务共 16 个教师程序，成功率都至少 97%。每个教师生成一千条示范，ACT 学生却只有 10% 到 69%。 与论文共享数据。咖啡任务的修复同时改了多处。 文章补充读图口径，沿用原研究评级。
- **ZAP · Training** (zap-training-blog) · 复评 2610.35817　ZAP 收集早期成功轨迹，回放部分解并搜索后续动作，先做监督训练再做较长的强化学习。 采集阶段同时改变了数据数量与内容。 文章补充读图口径，沿用原研究评级。
- **RAI · Simulation data** (rai-simulation-data) · 复评 无　从手写示范程序到优化示范策略，真机上 RGB 学生开抽屉从 10% 提到 65%，抓香蕉仍为 80%。 与本次新增的对应研究一起复核，既有对照见主条目。
- **Fast-RUA · Transfer** (fast-rua-blog) · 复评 2612.06021　同一套工具下，27B 基座、监督训练和强化学习模型在 RoboLab-120 分别为 20.0%、42.1% 和 50.8%。 Sim-RUA 另行复测发布权重为 52.7%。 文章补充读图口径，沿用原研究评级。
- **PEAR · Transfer** (pear-training-blog) · 复评 2611.18562　在 RoboLab-120 上，只练 LIBERO 成功率为 22.1%，加练 RoboDojo 后两次评测平均为 37.3%。 每项十局且直接输出动作，和 Sim-RUA 协议不同。 文章补充读图口径，沿用原研究评级。
- **ActAhead** (actahead) · 复评 2612.26902, s2ctrl　逐局记录可以区分共同成功时提速与最终成败变化。去掉改令条件，丢失三次成功且没有新增。 S²Ctrl 固定建议内容并改变送达时刻。ActAhead 同时改了规划和运动速度，分离延迟效应仍优先读前者。 原 StreamRUA 首次纠正运动的对照仍适用。这里延长了观测并采用不同运动方式，单列共同完成时间。
  - 补查线索　RUABench (2612.25287, S), ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), Prefetch-ReGround (2612.41960, B), LazyRUA (2612.42814, B), Dive2Sky (2612.42826, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), Native-RUA · RoboDojo clocks (native-rua-robodojo-clock, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RoboDive v4 (robodive-v4, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **Galbot-RUA** (galbot-rua) · 复评 2612.38661, 2612.43366, native-rua-robodojo-clock　选执行模式时需要同时保存耗时分布和最终成败。 Robo-Pi 单列双方都成功时的时长。Galbot 补充限时视角，缺少逐局交集，两项各有价值。 Native-RUA 对齐了初态并记录物理持续推进。Galbot 报告墙钟分布，不能用它推断同样的实时排名。 Galbot 在同一运行时切换串行与流式，E5prit 另有部署前练习，两者的计时基准不同。
  - 补查线索　RUABench (2612.25287, S), ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), Prefetch-ReGround (2612.41960, B), LazyRUA (2612.42814, B), Dive2Sky (2612.42826, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RoboDive v4 (robodive-v4, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **LiveRUA · Drift tracking** (liverua-drift-a100) · 复评 2612.34811　报警、及时干预和最终恢复要分开记录。 原 LiveRUA 固定 27B 规划器，每种扰动测 120 个起点。独立实验可检验报警与恢复的区别，四组起点不足以取代原对照。
  - 补查线索　RUABench (2612.25287, S), ReSteer (2603.17300, A), TSAF (2612.32909, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), Prefetch-ReGround (2612.41960, B), LazyRUA (2612.42814, B), Dive2Sky (2612.42826, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), Native-RUA · RoboDojo clocks (native-rua-robodojo-clock, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RoboDive v4 (robodive-v4, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **RoboX** (2612.46910) · 复评 2611.31115, 2612.38661, 2612.41437, 2612.44628　在固定任务清单上，工具的组织方式也会影响能直接提供对比信号的尝试组占比。 RUA-R1 追踪哪些环境的样本最终进入训练。RoboX 改变同一任务上能否产生不同结果，两者影响采样的环节不同。 RUIBench 更直接比较接口差异。RoboX 还改变规划与上下文，并测强化学习时的组内成败。 GoodRUA 直接计量筛选的耗时。RoboX 提高混合组比例，但没有和相同吞吐的筛选方法配对。 RoboX 在另一任务集改变了整套工具和规划。Robo-Pi 关于共同成功样本耗时的结论仍独立。
  - 补查线索　PRIME (2612.33800, S), World-model RL (2612.35592, S), Zetta ζ (2608.16590, A), PEAR (2611.18562, A), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), CaP-X (2603.22435, B), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), RoboDojo (2607.04434, B), 2AM (2609.11308, B), Astra trials (2609.24170, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), FlashRobo (2612.36461, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Robota-PD (robota-pd, B), Simple-RUA (simple-rua-rupo, B), Show-Harness (2609.10522, C), SafeHarness (2609.20822, C), Uni-Robot-Agent (2611.01560, C), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **WoRV-0** (2612.47164) · 复评 2611.18562, 2612.17172, robota-pd　动作回放检验执行效果。截断观测再生成标签还可以检查学生当时是否有依据做出解释。 PyRUA-Coder 控制是否展示解释。WoRV-0 检查依据何时出现，尚未分离这种检查对学生的收益。 WoRV-0 的计时协议与硬件不同。PEAR 的同场换指令对照仍是不同问题。 WoRV-0 重算监督标签，Robota-PD 在相同起点比较师生轨迹。分别保留两种学习信号。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), CaP-X (2603.22435, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), Guava (2606.18363, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), VLM manipulation memory (2610.17350, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), Native control (2612.22941, B), INVAR (2612.23888, B), HWM-0 (2612.24933, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), COOK-E (2612.27404, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), PEAR-Go (2612.29072, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Datum (2612.35146, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C), Small models (2612.21840, C)
- **Failure-Driven Flywheel** (2612.46009) · 复评 2612.26114, human2sim-persim　同一个传感器差异对两种任务的影响可能相反。重新采数前，可先跨任务检查孪生环境。 Narcissus 在真机上检验了整套标定方案。此处单独检验相机几何，范围限于仿真，保留两项。 腕部相机实验单测视角。RS2R 另测运动和接触响应，物理参数校准的证据仍成立。
  - 补查线索　RoboSimReady (2612.00957, S), Video2World (2610.04432, A), YUBI-Real2Sim (2610.17521, A), RoboCodeVerse (2612.10470, A), VibeArena (2612.32424, A), Virtual Hand (2612.40013, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), F4R (2609.35575, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), USDCraft (2610.11322, B), Artisan (2610.13947, B), RoboSimStudio (2610.18835, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RoboUniverse-10K (2611.31002, B), Real2Worlds2Real (2611.31098, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), SimNet++ (2612.13621, B), DemoEvo (2612.19550, B), CAESR-Bench (2612.19738, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ExecWorld (2612.31059, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), Raiden (2612.36361, B), From Parts to Sim (2612.39800, B), LitchiCore (2612.40699, B), MoRA-World (2612.40964, B), 3DProgramWorld (2612.41623, B), WareVerse (2612.41737, B), TACER (2612.42928, B), FARVLA (2612.43532, B), ABot-Sim 0 (2612.45318, B), LabReplica (labreplica, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Benchmark v1 (real2sim-benchmark-v1, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **Sim2SimBench** (2612.45572) · 复评 2612.26114, human2sim-persim　冻结重建结果，用未见动作和真机重复误差验收。能举起的物体称得准，仍可能预测错其他接触。 Narcissus 校准后还在五个新布局验证实际操作。新研究测未见动作的预测，尚未验证策略迁移和等成本下如何选探测动作，保留前者的优先级。 主动探测研究检验新动作，RS2R 检验下一版程序。两种留出方式互补。
  - 补查线索　RoboSimReady (2612.00957, S), Video2World (2610.04432, A), YUBI-Real2Sim (2610.17521, A), RoboCodeVerse (2612.10470, A), VibeArena (2612.32424, A), Virtual Hand (2612.40013, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), F4R (2609.35575, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), USDCraft (2610.11322, B), Artisan (2610.13947, B), RoboSimStudio (2610.18835, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RoboUniverse-10K (2611.31002, B), Real2Worlds2Real (2611.31098, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), SimNet++ (2612.13621, B), DemoEvo (2612.19550, B), CAESR-Bench (2612.19738, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ExecWorld (2612.31059, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), Raiden (2612.36361, B), From Parts to Sim (2612.39800, B), LitchiCore (2612.40699, B), MoRA-World (2612.40964, B), 3DProgramWorld (2612.41623, B), WareVerse (2612.41737, B), TACER (2612.42928, B), FARVLA (2612.43532, B), ABot-Sim 0 (2612.45318, B), LabReplica (labreplica, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Benchmark v1 (real2sim-benchmark-v1, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C)
- **Selection Regret** (2612.47170) · 复评 2610.17521, 2612.26425, 2612.36350, human2sim-persim　测算按评测器建议部署时，比人工标注的最佳候选少成功多少。单局判别能力和整体排名都可能掩盖选错的代价。 TwinTrial 逐局匹配真机和仿真，可定位误判方向。新研究补充了按录像选策略的代价，未检验仿真如何影响选择，保留前者的优先级。 YUBI 在控制重建质量时检验真机优胜者。Selection Regret 测视频评分器，缺少重建干预，保留前者为 A。 原研究考察相同排序下的训练收益。Selection Regret 关注冻结策略选错的代价，不能替换训练对照。 视频裁判选错策略的代价提示，RS2R 中全局排序提高仍需核查强候选间的选择。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **SO-101 twin audit** (2612.45470) · 复评 2610.17521　同一个孪生体换策略后可能失准。先按策略家族验收仿真，再比较示范量和训练时长。 YUBI-Real2Sim 比较九组场景与任务，仍优先。SO-101 用单项任务的旧检查点补充了如何识别并排除失准的策略家族。
  - 补查线索　RoboSimReady (2612.00957, S), Video2World (2610.04432, A), RoboCodeVerse (2612.10470, A), Narcissus (2612.26114, A), VibeArena (2612.32424, A), Virtual Hand (2612.40013, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), F4R (2609.35575, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), USDCraft (2610.11322, B), Artisan (2610.13947, B), RoboSimStudio (2610.18835, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), RoboUniverse-10K (2611.31002, B), Real2Worlds2Real (2611.31098, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), SimNet++ (2612.13621, B), DemoEvo (2612.19550, B), CAESR-Bench (2612.19738, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ExecWorld (2612.31059, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), Raiden (2612.36361, B), From Parts to Sim (2612.39800, B), LitchiCore (2612.40699, B), MoRA-World (2612.40964, B), 3DProgramWorld (2612.41623, B), WareVerse (2612.41737, B), TACER (2612.42928, B), FARVLA (2612.43532, B), ABot-Sim 0 (2612.45318, B), LabReplica (labreplica, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Benchmark v1 (real2sim-benchmark-v1, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), LLScenes (2612.34577, C), RS2R · Human2Sim (human2sim-persim, C)
- **Gripper cut audit** (2612.46019) · 复评 2612.29411　机械臂停顿时夹爪可能正在动作。导出前后逐个核查切点两侧，分开验收事件恢复和整项任务成功。 FOCUS 跨更多任务验证示范可观测性。新工作定位上游导出缺陷，真机样本少，尚未用选择性保护方案重训，保留前者优先级。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **BAAI REAL** (2612.46224) · 复评 2610.41609　验收选对目标时还要记录误动了哪些其他物体。若只看目标开度，大部分左门任务失败都会漏掉。 Start suppression 检查缺少有效指令时意外完成的十种目标。REAL 补充了有明确指令时的副作用，尚未分离左右差异的原因。
  - 补查线索　ASPIRE (2607.00272, S), RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **DuoRUA** (2612.46803) · 复评 2612.34811　机械臂继续移动时，程序可按版本修改尚未执行的步骤。应分开测用户何时发现错误、控制器何时接受修改、新目标能否按时达成。 LiveRUA 保留同一 27B 模型切换目标的对照。DuoRUA 纳入模拟用户，区分计划修正与整局完成，实际驱动手臂的模型换成了 9B。
  - 补查线索　RUABench (2612.25287, S), ReSteer (2603.17300, A), TSAF (2612.32909, A), Talk2Switch (2612.37610, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), Hi Robot (2502.19417, B), SwitchVLA (2506.03574, B), CaP-X (2603.22435, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), Prefetch-ReGround (2612.41960, B), LazyRUA (2612.42814, B), Dive2Sky (2612.42826, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), Native-RUA · RoboDojo clocks (native-rua-robodojo-clock, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RoboDive v4 (robodive-v4, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), Robo-Harness K1 (2609.29389, C), FastHarness (2610.31427, C), REA (2610.42053, C), Uni-Robot-Agent (2611.01560, C), RUAcc-3D (2612.11103, C), ELLSA-Bench (2612.11226, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **Robota-PD** (robota-pd) · 复评 2611.18562, 2612.36461, robota-pd　论文在案例复核之外补齐了同起点师生组和累计算力。接口与奖励同时改变，保留专项参考评级。 PEAR 仍是直接输出动作的参照。复训与官方权重的算力和训练阶段不同，同预算差距也未分离特权信号的独立贡献。 FlashRobo 在两档预算下比较同系列模型。Robota-PD 另改奖励和训练量，无法替代该预算测试。
  - 补查线索　ASPIRE (2607.00272, S), PRIME (2612.33800, S), World-model RL (2612.35592, S), PyRUA-Coder 1.0 (2612.17172, A), PARIS (2612.34830, A), RUA-R1 (2612.41437, A), Sim–real co-training (2604.13645, B), HARBOR (2606.08610, B), Guava (2606.18363, B), RoboDojo (2607.04434, B), AgenticRoboRL (2610.28589, B), ZAP (2610.35817, B), CaPtain (2610.40799, B), TinyAstral (2610.41216, B), UniCraft (2611.26376, B), Robo-MOPD (2611.30997, B), RoboHarness-RL (2611.32016, B), Online distillation (2612.03077, B), DexScale (2612.04162, B), InSync (2612.04415, B), CADRE (2612.05022, B), Fast-RUA (2612.06021, B), Robota-RSI (2612.13193, B), PACE (2612.14682, B), Phycoder (2612.15470, B), CodeScaff (2612.16912, B), GigaBrain-R0 (2612.26856, B), ReSoccer (2612.28589, B), PEAR-Go (2612.29072, B), AuroRUA (2612.31345, B), ResetBot (2612.31359, B), CHEF (2612.33472, B), Datum (2612.35146, B), GoodRUA (2612.44628, B), OpenETA-RL (openeta-rl, B), PocketRUA (pocketrua, B), Simple-RUA (simple-rua-rupo, B), Harness VLA (2607.08448, C), EmbodyAgent (2611.26196, C), Neso (2612.02557, C), EviPilot (2612.05163, C), Small models (2612.21840, C)
- **Instant-RUA** (instant-rua) · 复评 2611.09892, 2612.42814, instant-rua　论文拆出首访和复访耗时，补充禁用程序库的对照。每个变体只有一种访问顺序，迁移证据仍有限。 AMP1 在留出任务上区分笔记和代码。Instant-RUA 在熟悉变体内区分首访与复访成本。评估迁移仍优先读 AMP1。 LazyRUA 配对统计省下的请求和额外轮次。Instant-RUA 的重复访问有不同历史，分别保留。
  - 补查线索　PEAR (2611.18562, A), RUA-Forget (2612.41181, A), RoboDojo (2607.04434, B), DIME (2608.04933, B), AGM (2608.29537, B), 2AM (2609.11308, B), Harness distillation (2609.33378, B), EmbodiedEvo (2610.18867, B), CarryOn (2610.21453, B), SimplEvo (2611.11509, B), EvoTER (2611.27797, B), RoboLiveMem (2611.30047, B), RegHarness (2611.33739, B), SEEK (2611.33915, B), TouchMem (2612.01109, B), EmbodiEvo (2612.03276, B), CARE-VLA (2612.05148, B), SnowBall (2612.05284, B), Fast-RUA (2612.06021, B), Robota-RSI (2612.13193, B), FlashRUA (2612.13580, B), SpecRUA (2612.14929, B), Safety memory (2612.16165, B), Self-demonstration (2612.20074, B), Memory evaluation (2612.21549, B), Sustained tasks (2612.21816, B), Mind the Cache (2612.24836, B), MOSAIC (2612.27226, B), Lessons, Not Gradients (2612.27860, B), Continual RUA (2612.31068, B), NeSyKC (2612.32773, B), EmbodiMind (2612.33875, B), Datum (2612.35146, B), AsyncRUA (2612.35234, B), SIMON (2612.35514, B), Obs2Act (2612.40783, B), Seasoned Place (2612.41439, B), Uni-MemRSI (2612.41662, B), Fast-RUA memory (fast-rua-memory, B), STACK · RoArm (stack-roarm, B), Uni-MemRSI (uni-memrsi, B), Uzumaki (uzumaki, B), RoboHarness · frozen VLA (2603.24060, C), SpaceMind (2604.14399, C), HoloAgent-0 (2606.23565, C), ABot-AgentOS (2607.10350, C), PRACTICE (2608.30760, C), World state (2609.23841, C), RoboHarn-Evo (2609.37583, C), Plan First, Act Later (2610.29329, C), DrillMem (2612.06747, C), Social Harness (2612.08766, C), Small models (2612.21840, C), Emerge-ICL (2612.22199, C), AtomHarness (2612.22959, C), Astra×RoboMME (2612.26742, C), Act to See (2612.27082, C), RUA Sim Cockpit · Grasping (cockpit-fragile-grasp, C), Qwen · Robot history (qwen-robot-history-sweep, C)
- **DM1-Flash · RoboLab audit** (dm1-robolab-verdict) · 复评 dm1-flash, pyrua-robolab-audit　若按满分代替成功，总数只差九局，逐局结论却改变 85 次。应同时保留两个信号及各自的采样时刻。 PyRUA-Coder 留有取电钻的状态级检查。DM1 记录补充两种方向的分歧，接触和抬升条件仍依赖原有分析。 RoboLab 数据未说明推理档位，不能与 DM1-Flash 的两种真机模式直接比较。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **RoboWild · Prompt audit** (robowild-prompts) · 复评 2611.31115, 2612.38661　相同工具清单下，规划服务用量可相差很大。比较提示时应同时计入本地计算和仿真调用。 Robo-Pi 在 180 项任务上比较执行框架的请求开销。RoboWild 跨批次改提示，补充工具使用记录，未改变原有延迟结论。 RUIBench 采用多实例和受控接口。RoboWild 改提示并混有不同预算，保留原方法优先级。
  - 补查线索　X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), FineVLA (2605.27284, B), Contract-grounded BTs (2607.12220, B), ETA (2608.03924, B), Thea (2608.11246, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), HWM-0 (2612.24933, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), PreAct (2612.34891, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Agent2Body (2612.43096, B), ORA (2612.45193, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), Hypa (hy4-hypa, B), Pi-RUA (pi-rua, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), VegaRUA (vegarua, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **SchemaRUA** (2612.45878) · 复评 2610.12424, drua, instant-rua　把校准和改代码一起计费。另一项过门任务中，从旧程序开始少用 33.2% 的练习步数，算上检索校准后只省 12.9%。 RoboRSI 保留 A，600 对起点逐例统计新增和丢失的成功。SchemaRUA 补充检索成本，但会提示切换且校准规则有差异。 SchemaRUA 重访旧工况，DRUA 测未练任务，保留后者的跨任务对照。 SchemaRUA 的试走需要额外校准，Instant-RUA 对复访省调用的核算仍有价值。
  - 补查线索　ASPIRE (2607.00272, S), X-Harness (2611.34778, S), COHERE (2612.27471, A), RUA-Forget (2612.41181, A), RATs (2606.19419, B), DIME (2608.04933, B), AGM (2608.29537, B), 2AM (2609.11308, B), Harness distillation (2609.33378, B), OpenRUA (2610.02459, B), EmbodiedRSI (2610.10498, B), SEAR (2610.18792, B), EmbodiedEvo (2610.18867, B), CarryOn (2610.21453, B), SimplEvo (2611.11509, B), EvoTER (2611.27797, B), RoboLiveMem (2611.30047, B), Skeptic (2611.33560, B), RegHarness (2611.33739, B), SEEK (2611.33915, B), RoboEvo² (2611.34675, B), TouchMem (2612.01109, B), EmbodiEvo (2612.03276, B), CARE-VLA (2612.05148, B), SnowBall (2612.05284, B), Safety memory (2612.16165, B), Self-demonstration (2612.20074, B), Memory evaluation (2612.21549, B), Sustained tasks (2612.21816, B), Mind the Cache (2612.24836, B), MOSAIC (2612.27226, B), Lessons, Not Gradients (2612.27860, B), Continual RUA (2612.31068, B), NeSyKC (2612.32773, B), EmbodiMind (2612.33875, B), SIMON (2612.35514, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Robo-Pi (2612.38661, B), Obs2Act (2612.40783, B), Seasoned Place (2612.41439, B), Uni-MemRSI (2612.41662, B), Fast-RUA memory (fast-rua-memory, B), RUA-Arena (rua-arena, B), STACK · RoArm (stack-roarm, B), Uni-MemRSI (uni-memrsi, B), Uzumaki (uzumaki, B), RoboHarness · frozen VLA (2603.24060, C), SpaceMind (2604.14399, C), HoloAgent-0 (2606.23565, C), ABot-AgentOS (2607.10350, C), PRACTICE (2608.30760, C), World state (2609.23841, C), RoboHarn-Evo (2609.37583, C), Plan First, Act Later (2610.29329, C), ESI (2611.18176, C), Physical-world testing (2611.22291, C), SOLVE (2611.34750, C), DrillMem (2612.06747, C), Social Harness (2612.08766, C), Emerge-ICL (2612.22199, C), Astra×RoboMME (2612.26742, C), Act to See (2612.27082, C), RUA Sim Cockpit · Grasping (cockpit-fragile-grasp, C), Qwen · Robot history (qwen-robot-history-sweep, C)
- **CGPL** (2612.46251) · 复评 2612.06252　直接测教师能否从学生走偏的位置接手。同六条微波炉失败轨迹，第 550 步接管，改写后救回四条，原先一条。 Agentic Data Curation 仍为 S，可定位学生首次偏离并改写数据流程。CGPL 补充六例接管测试和固定教师的蒸馏对照，训练种子仍只有一个。
  - 补查线索　ASPIRE (2607.00272, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), PyRUA-Dex (2611.33144, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), CaP-X (2603.22435, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), PyRUA-Lean (2610.01939, B), NEEDLEWORK (2610.02339, B), OpenRUA (2610.02459, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), RAX (2610.22496, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), ACE-CaP-0 (2611.16872, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Fast-RUA (2612.06021, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), Lento 1.0 (2612.18627, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), JustRUA (2611.16009, C), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **LAW** (2612.45610) · 复评 2612.20951　冻结的控制器能适应新起点，仍可能依赖固定相机几何。验收自动生成的控制器时应加入配对的相机偏移测试。 AGenCode 仍为 A，与 PPO 对比时统一了观测和训练实例。LAW 增加了相机扰动，但两个最强策略使用的视角不同。
  - 补查线索　EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), OpenRUA (2610.02459, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), Act-Observe-Rewrite (2603.04466, C), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **DriveSys²** (2612.46665) · 复评 2612.24820　固定驾驶模型和上层智能体后，分开测是否接管以及接管哪些控制量，才能检验部分接管的收益。 Smoke Before Fire 在同一告警状态分支并统计救回与损失，仍为 S。DriveSys² 提供了部分接管的路线配对，但接管时的状态可能不同。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), Hi Robot (2502.19417, B), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), ARP-Agent (2611.05155, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **ChunkResume** (2612.46317) · 复评 2611.32233　即使推理零延迟，执行器跟踪滞后也会让新动作段重复之前的指令。切换时需要对齐指令和实测运动。 RoboClock 把物理完成、按时完成和模型等待分开，仍为 A。ChunkResume 在位置控制任务上找到更底层的时间损失来源。
  - 补查线索　RUABench (2612.25287, S), ReSteer (2603.17300, A), TSAF (2612.32909, A), LiveRUA (2612.34811, A), OmniDive · Streaming (omnidive-streaming, A), S²Ctrl (s2ctrl, A), SwitchVLA (2506.03574, B), Premover (2605.12160, B), vla.cpp (2606.08094, B), FlashRT · Execution-State Capsules (2606.20537, B), Embodied.cpp (2607.02501, B), EagleVLA (2607.12659, B), Reflex (2607.14695, B), FlashVLA (2608.27384, B), HINT (2609.02653, B), SmolVLA deployment (2609.14146, B), ChunkAct (2610.18874, B), FlashRT-PAI (2610.24349, B), LIBERO-Dynamic (2610.24579, B), VLALagBench (2611.03103, B), ARP-Agent (2611.05155, B), VLA inference bottlenecks (2611.06710, B), HARP-Bench (2611.11123, B), SR-VLA (2611.22356, B), Reasoning on Call (2611.26341, B), DeRail (2611.28803, B), NightWatch (2611.28947, B), ACAP (2611.31205, B), SmolVLA on Jetson (2611.36267, B), RA-RT (2611.40946, B), ReSOAR (2612.02952, B), ADLIB (2612.05833, B), Fast-RUA (2612.06021, B), Thinking Faster (2612.06920, B), LAGEN (2612.08038, B), Asynchronous execution energy (2612.12567, B), vla-hip (2612.13120, B), FlashRUA (2612.13580, B), VLA-HIL (2612.13613, B), SpecRUA (2612.14929, B), Observation timing (2612.18240, B), Lento 1.0 (2612.18627, B), Native control (2612.22941, B), StreamRUA (2612.26902, B), VLA-DPS (2612.28082, B), RAC-Nav (2612.28726, B), DexSkydive (2612.30130, B), AstraBrain-Agent (2612.30173, B), InfiniRUA (2612.32891, B), Demo2Eval (2612.33436, B), EIH (2612.34237, B), AsyncRUA (2612.35234, B), DexWLA (2612.35449, B), ForceDuplex (2612.36391, B), Skydive-Neo (2612.36607, B), PipeKV (2612.37657, B), JevBot (2612.38446, B), Action-risk halting (2612.38688, B), MARPLE (2612.39169, B), OpenXNav (2612.39195, B), SwiftRTC (2612.39884, B), QuickGameBench (2612.40075, B), InteractionGym (2612.40251, B), EmbodiedPerf (2612.40954, B), Prefetch-ReGround (2612.41960, B), LazyRUA (2612.42814, B), Dive2Sky (2612.42826, B), AgentDexter (agentdexter-report, B), FlowRUA (flowrua, B), GlideRUA (gliderua-study, B), JevStream-RUA (mosi-spoken-corrections, B), Native-RUA · RoboDojo clocks (native-rua-robodojo-clock, B), OmniRUA (omnirua, B), OpenRobotHarness · RoboLab (openrobotharness-robolab120, B), RUA-Sim · Runtime profile (pm-rua-sim, B), Qwen4 timing study (qwen4-decision-timing, B), OpenDCAI Robodive (robodive-handover, B), RoboDive v3 (robodive-v3-motion-gaps, B), RoboDive v4 (robodive-v4, B), RT-AgentBench (rt-agentbench-timing, B), Ultrafast-Embodied (ultrafast-embodied-study, B), StreamingRUA (zenodo-25306657, B), FastHarness (2610.31427, C), REA (2610.42053, C), RUAcc-3D (2612.11103, C), Apexio (2612.13810, C), RoboLive (2612.15093, C), VENOM (2612.18131, C), SHAPE (2612.19615, C), APXInf-RACE (2612.20788, C), AtomHarness (2612.22959, C), Fast-CogNav (2612.38771, C), ApxInf · GR00T (apxinf-gr00t-study, C), FlashCUA (flashcua, C)
- **RoSTA-0.1** (2612.46256) · 复评 2611.08318　仿真可分别记录阶段进度、违规事件和智能体收到的提示。仅记录完成标志会混淆三类信息。 RSIJudge 直接改变判据可见性并复判同批轨迹，保留 S。RoSTA-0.1 展示完成口径的差距，未单独检验提示的影响。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), RUA-Forget (2612.41181, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), OpenRUA (2610.02459, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), EndoForge (2610.13376, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), ForceHarness (2611.21099, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), The Harness (2612.39739, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), VIA (2607.11119, C), SafeHarness (2609.20822, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), JustRUA (2611.16009, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **RS2R · Human2Sim** (human2sim-persim) · 复评 2609.35318, 2610.17521, 2611.31002, 2612.07934, 2612.26114, drua, human2sim-persim　从 C 升至 B。预告仅有五版各一次真机演示，正式论文保留这组数据，补充三个重复实测案例、智能体分工和冻结轨迹的校准对照。接近达标时排序失准，最终还靠真机修正。 Cléo 验证了多物体上的部署策略。RS2R 补充固定指令下的物理标定诊断，依赖可重复的乐器、预先导出的轨迹和每个目标单次开发，仍优先读 Cléo。 Narcissus 仍提供完整装配的真机迁移对照。RS2R 检验录制轨迹的物理误差，缺少新布局闭环对照。 RS2R 在同一场地比较大量轨迹版本，YUBI 改变重建视图并测部署胜者，保留 A。 沿用旧项目的来源关系。RoboUniverse 仍单独验证重建和任务验收，RS2R 属于轨迹拟合。 DexAgent 比较由人类视频生成示范后的真机策略。RS2R 复算关节响应，没有检验同一路径。 RS2R 的版本会重拟合仿真，DRUA 的后续记录未验证同类物理更新，保留 B。
  - 补查线索　ASPIRE (2607.00272, S), RoboSimReady (2612.00957, S), SimEX (2609.38982, A), Video2World (2610.04432, A), PEAR (2611.18562, A), PyRUA-Dex (2611.33144, A), RoboCodeVerse (2612.10470, A), VibeArena (2612.32424, A), Virtual Hand (2612.40013, A), Soft-body Real2Sim-Eval (2511.04665, B), CLASH (2602.18707, B), ENPIRE (2606.19980, B), ABC-Sim (2606.27375, B), BIFROST (2607.01410, B), Agentic Real2Sim (2607.19190, B), DiagGen (2609.23103, B), F4R (2609.35575, B), PneuTac (2609.38418, B), RPG (2610.02204, B), Agentic RSR (2610.10479, B), USDCraft (2610.11322, B), Artisan (2610.13947, B), SEAR (2610.18792, B), RoboSimStudio (2610.18835, B), Gym-Anything (2610.40565, B), CUE (2611.02691, B), Neural Fidelity Calibration (2611.28274, B), Real2Worlds2Real (2611.31098, B), RESET (2611.31894, B), Real2SimLab (2611.34849, B), Code2RSI (2611.40749, B), SimNet++ (2612.13621, B), DemoEvo (2612.19550, B), CAESR-Bench (2612.19738, B), ArtiLogic (2612.20635, B), InSpatio-R2S2R (2612.21930, B), 3DSceneBench (2612.25847, B), Act, Observe, Evolve (2612.28265, B), Metamorphysics (2612.29337, B), ExecWorld (2612.31059, B), AuroRUA (2612.31345, B), ScenePress (2612.33100, B), CoSiT (2612.34071, B), Raiden (2612.36361, B), From Parts to Sim (2612.39800, B), LitchiCore (2612.40699, B), MoRA-World (2612.40964, B), 3DProgramWorld (2612.41623, B), WareVerse (2612.41737, B), TACER (2612.42928, B), FARVLA (2612.43532, B), ABot-Sim 0 (2612.45318, B), LabReplica (labreplica, B), LIBERO 40 · Reconstruction (libero40-reconstruction-replay, B), Real2Sim Benchmark v1 (real2sim-benchmark-v1, B), Real2Sim Solver · C17 (real2sim-c17-contact, B), SimReadyBench (simreadybench-n100, B), TensorAxiom (tensoraxiom, B), PerceptTwin (2606.04226, C), Neso (2612.02557, C), LLScenes (2612.34577, C)
- **E5prit** (2612.43366) · 复评 2611.34778, 2612.43366, rua-rsi　表 A1 有九项在线成功率改变，插钥匙从 70% 修订为 100%。旧版胜平负 7/10/17 改为 3/11/20。尚缺逐局配对和等开发成本对照，维持 B。 X-Harness 在更大规模下改变运行时介入方式。E5prit 修订使得同时报告开发和部署预算更重要。 E5prit 更正逐任务表，未匹配两种开发预算。RUA-RSI 仍能逐起点核查预演后的得失。
  - 补查线索　ASPIRE (2607.00272, S), RSIJudge (2611.08318, S), EdgeRunner (2612.29497, S), Litchi (2612.38163, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), PyRUA-Coder 1.0 (2612.17172, A), Narcissus (2612.26114, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), RoboDojo (2607.04434, B), AgenticRobotics (2608.07555, B), Astra trials (2609.24170, B), HarnessPAI (2609.29166, B), FIND (2609.32069, B), OpenRUA (2610.02459, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EmbodiedRSI (2610.10498, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), EmbodiedEvo (2610.18867, B), HexaShell v4 (2610.23479, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), Tripwire (2611.27182, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), KARD (2612.01893, B), Fast-RUA (2612.06021, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), Uni-MapX (2612.22483, B), AGCCD (2612.23116, B), RoboRSIBench (2612.25122, B), HERON-WorldRUA (2612.29099, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), ActBridge · code review (actbridge-review, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Harness VLA (2607.08448, C), Agent as Policy (2609.12541, C), RoboSkill (2609.37810, C), Self-Building Labs (2610.23826, C), JustRUA (2611.16009, C), OVOK (2611.32185, C), SOLVE (2611.34750, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **PreAct** (2612.34891) · 复评 2611.29377, 2612.34891, 2612.35350　新版把标题和工具名改为 PreAct，表 3 两类任务的效应方向和数值都保留，沿用原节点与 B 级。 Contact Harness 区分是否读取力信号与底层柔顺。PreAct 单测预测工具，保留两类证据。 MoMaInf 的 16 个起点评训练效果。PreAct 在执行时预测接触，不能支持其训练增益。
  - 补查线索　X-Harness (2611.34778, S), InSight (2606.24884, A), AMP1 (2611.09892, A), RUIBench (2611.31115, A), GroundedRUA (2612.41331, A), FAEA (2601.20334, B), FineVLA (2605.27284, B), RoboDojo (2607.04434, B), Contract-grounded BTs (2607.12220, B), ETA (2608.03924, B), Thea (2608.11246, B), HarnessPAI (2609.29166, B), URAI (2609.39018, B), PyRUA-Lean (2610.01939, B), OpenRUA (2610.02459, B), RobotUse (2610.04929, B), SpatialHarness (2610.12457, B), Fly-by-Code (2610.12549, B), RoboHarness code (2610.14018, B), How-level instructions (2610.21251, B), HexaShell v4 (2610.23479, B), SketchMate (2610.41844, B), Auriga (2611.01112, B), HITCH (2611.08039, B), A2-MEAS (2611.09124, B), ForceHarness (2611.21099, B), RoboHarness-Zero (2611.30550, B), Embo-Harness (2611.31201, B), SkilledVLA (2611.41634, B), Kairos 3.2 (2612.00978, B), SpecMotion (2612.06860, B), CARIO (2612.10357, B), ToaSt (2612.10533, B), Unified-RUA (2612.16356, B), REVEAL (2612.16866, B), Active perception (2612.20083, B), VGMP (2612.21781, B), Uni-MapX (2612.22483, B), HWM-0 (2612.24933, B), SuperServo (2612.28275, B), HERON-WorldRUA (2612.29099, B), Free-RUA (2612.32974, B), HoloAgent-1 report (2612.35204, B), Spatial Coding First Exam (2612.39846, B), WEDex (2612.40532, B), Auriga-Atom (2612.40608, B), Agent2Body (2612.43096, B), ORA (2612.45193, B), Duplex robot harness (duplex-robot-harness, B), GripDeck (gripdeck-study, B), Hypa (hy4-hypa, B), Pi-RUA (pi-rua, B), RoboDive v2 · HexaShell (robodive-v2-hexashell, B), SkydivetoLab · Paired trials (skydivetolab-report, B), VegaRUA (vegarua, B), Versal (versal, B), XR-1 recovery (xr1-recovery-study, B), ROSClaw (2603.26997, C), ABot-Claw (2604.10096, C), Embodied Tool Protocol (2605.26637, C), VIA (2607.11119, C), PhyAgentOS (2607.16636, C), Show-Harness (2609.10522, C), Agent as Policy (2609.12541, C), RoboDawn (2609.22966, C), Robo-Harness K1 (2609.29389, C), HexaAnything (2609.35432, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), InstAgent (2610.23098, C), TARSphere (2610.30043, C), Uni-Robot-Agent (2611.01560, C), Computer-use generalists (2611.09847, C), JustRUA (2611.16009, C), Reins · real arms (2611.16632, C), SOLVE (2611.34750, C), EmbodiedBrain (2611.39655, C), Active Perception (2612.03306, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C), UruBots (2612.17670, C), FRAME (2612.22655, C), LinkAgent 1.0 (2612.22771, C), XR-Harness (2612.26417, C), MXI-RoboICL (2612.31854, C), World2Code (world2code, C)
- **DRUA** (drua) · 复评 2609.31760, 2611.34778, 2612.41662, drua, franka-rsi-v12, franka-rsi-v72, franka-rsi-v91, human2sim-persim, mini-rua, robocoder, rua-factorybench, rua-rsi, telos-skill-budget　练习范围增加后，RoboDojo 留出组只多 0.1 分。动态记录仍缺独立重复开发，维持 B。 X-Harness 能单独测在线介入，DRUA 记录部署前累积练习的结果，保留两者。 DRUA 更新了练习和未见题分数。123 轮实验仍能直接追踪局部验收为何未能转成整局成果。 记忆对照的净收益集中在插钥匙。DRUA 只报分组均值，不能外推该记忆效果。 五条盲测链检验选修复工具的策略，DRUA 是一条持续记录，保留前者的独立开发对照。 96 个配置共用起点，能分辨哪些失败发生变化。DRUA 目前没有逐局记录。 已有实验在固定控制器上开关保护。DRUA 同时更改程序，没有分离保护作用。 DRUA 的跨题泛化与 RS2R 的同曲多版校准使用不同验收对象。 mini-RUA 留出 1,600 个起点比较框架。DRUA 衡量单条开发链，保留前者。 RoboCoder 独立开发三次，可观察留出失败是否重复。DRUA 尚无独立重复。 原实验验证按键和堵转后的重试与停机，DRUA 的达标分无法重建该过程。 RUA-RSI 逐局比较预演收益和损失。DRUA 继续记录代际迁移，缺少同起点预演对照。 Telos 固定训练步数比较技能发现，DRUA 练习题量持续变化，保留等预算反例。
  - 补查线索　EdgeRunner (2612.29497, S), Litchi (2612.38163, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), Primitive simulation models (applied-primitive-simulation, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **Robo-Pi · Time to completion** (robo-pi-time) · 复评 2612.38661　GPT-6.1 Sol 在两套框架各成功 26/79，共同成功 17 项。Robo-Pi 比 Codex 全部试验平均用时少 17%，共同成功的任务输入词元少 70.6%，完成时间仅少 1.7%。 维持 B。Sol 补充分开计算完成时间和试验结束时间，补足 Astra 的 180 题对照。博客和论文引用同一实验。
- **PRIORA · BEHAVIOR-1K audit** (priora-behavior-301) · 复评 2612.22936　100 项中成功 80 项。原评测器写出 86 条进度分，均值 0.9351。三次摔倒后回放动作补分，覆盖增至 89 条，均值为 0.9058。十次不动和一次仿真器出错仍缺分。 保持 PRIORA 原评级。这批记录可追踪缺失分数，但来自另一套基准，每项仅一个公开实例，也没有控制器对照。
- **ManiCycle** (2612.30834) · 复评 2610.07594, 2611.34778, 2612.06252, 2612.07934, 2612.10332, 2612.13474, 2612.14417, 2612.16706, 2612.17806, 2612.30834, 2612.32777　保留 B，核验从 L2 升至 L3。已核查代码并实测回放、配对与选版接口。ALTER 用四次独立开发检验新旧任务的取舍，ManiCycle 尚未固定预算对比自主选路和固定方法。 EDIT 直接改变能否读取运行历史。ManiCycle 共用一套验收比较不同修复方案，未分离历史记录的作用，两者保留 B。 ALTER 四次独立编辑均重测新旧任务。ManiCycle 可对比同起点修复与退步，但没有独立重复整个选路过程，保留 ALTER 的 A 级。 Cléo 按真机失败改仿真并重训。ManiCycle 展示几何筛查与权重修复，但没有隔离重建质量的影响，保留 Cléo 的 A 级。 X-Harness 直接改变运行时介入频率。ManiCycle 重点在部署间修复，前者的运行时对照仍独立。 CoEvoDAgger 固定轨迹数对比局部修复与全段接管。ManiCycle 同时开放权重编辑，保留两类实验。 Code as DAgger 在真机配对检验加入仿真修复段的收益。ManiCycle 的 372 个起点只在仿真中共用，不能替代真机对照。 TTR 在六项真机任务上固定最终轨迹量。ManiCycle 的随机补示范对照没有分离编辑与定向采样，选数据策略仍优先读 TTR。 Agentic Data Curation 根据学生偏离修订教师。ManiCycle 的两个修复方向作用于学生数据和权重，保留前者的教师对照。 Weight repair 检验已有轨迹下的离线修改。ManiCycle 允许继续采数，不能回答相同的无新增交互问题。 BiGym 2.0 记录多次独立开发的波动，能区分版本改进与开发随机性。ManiCycle 的两轮沿用同一父版链。
  - 补查线索　ASPIRE (2607.00272, S), PEAR (2611.18562, A), Harness² (2611.41846, A), CaP-X (2603.22435, B), RATs (2606.19419, B), ENPIRE (2606.19980, B), EmbodiedSWE (2609.27308, B), RACaP (2609.29394, B), Recova (2610.01178, B), OpenRUA (2610.02459, B), RoboHarness code (2610.14018, B), SEAR (2610.18792, B), RAX (2610.22496, B), Auriga (2611.01112, B), ACE-CaP-0 (2611.16872, B), Contact Harness (2611.29377, B), Fast-RUA (2612.06021, B), LoopEngine (2612.06147, B), Patch, Don’t Retrain (2612.10458, B), AgentMimic (2612.12289, B), Lento 1.0 (2612.18627, B), WorldEdit (2612.21440, B), WISP (2612.29333, B), WSP4VLA (2612.41035, B), Harness VLA (2607.08448, C), SafeHarness (2609.20822, C), Robo-Harness K1 (2609.29389, C), MotorMind (2609.38078, C), DynaHarness (2609.40306, C), Self-evolving VLM harness (2610.29560, C), Uni-Robot-Agent (2611.01560, C), JustRUA (2611.16009, C), Embodied-Harness (2611.27689, C), Neso (2612.02557, C), ManipISA (2612.05002, C), MobileRUA (2612.14377, C)
- **Twin-DAgger** (2612.33920) · 复评 2612.30834, 2612.32777　同样六次纠正、生成 100 条，去掉空间或时间定向后 ACT 为 46.7% 和 48.3%。采样要保留出错位置和时间。 Targeted Trajectory Repair 在六项任务上固定总训练量。此处补充接管时间对采样的影响，主对照范围更窄。 Twin-DAgger 分开控制采样时机和位置。ManiCycle 的随机补数对照仍混入编辑。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **REVERSAL-BENCH** (2609.17745) · 复评 2612.30834, 2612.31359, 2612.32650　单独记录提前发现风险、机器人自主恢复和仿真读档复位三种结果。 ResetBot 检验复位状态如何影响后续学习。此处检验能否避免外部复位，两种证据都保留。 原工作衡量延迟后动作是否仍可挽回，REVERSAL-BENCH 改变任务环境中的可逆程度。 预测到风险不代表能回到初态。ManiCycle 的复位后置条件因此需要独立检查。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), SimAudit (2611.25179, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **Reshaping Action Flow** (2612.19798) · 复评 2612.16706, 2612.30834　保留更多旧能力时，目标修复的表现可能略有下降。选版本时两项都要测。 ALTER 多次独立运行开发智能体。这里提供同样纠正数据下的固定算法对照，保留 ALTER 的优先级。 行为保留对照提醒还需测未触及的任务，ManiCycle 的同任务回归不能代替跨任务保留。
  - 补查线索　LoopEngine (2612.06147, B), Patch, Don’t Retrain (2612.10458, B), AgentMimic (2612.12289, B), EDIT (2612.14417, B), Weight repair (2612.17806, B), WorldEdit (2612.21440, B), WISP (2612.29333, B), WSP4VLA (2612.41035, B)
- **Mixture of Policies · BEHAVIOR** (2612.00939) · 复评 2612.30834, 2612.35965　修复可能留在外围程序。要拆开记录程序和模型权重各自贡献了多少。 HiPhys-RSI 比较公开和隐藏评测。此处补充公开集上每项最强训练策略的对照。 改外部程序也能改变表现，比较两种更新路径时应冻结执行框架。
  - 补查线索　EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **OopsieRecover** (2611.08462) · 复评 2603.17300, 2612.30834　比较部署纠正程序与更新策略本身，移除引导模块后再测一次。 ReSteer 训练目标间的过渡，OopsieRecover 在执行时引导策略避开已知错误，评测条件不同。 仅在运行时纠偏也可能有效，验收学生时要说明纠正模块是否仍在。
  - 补查线索　PCW (2611.36808, S), Smoke Before Fire (2612.24820, S), Zetta ζ (2608.16590, A), Judgment-in-the-Loop (2611.30188, A), AirDive (airdive-look-again, A), AgentChord (2605.11951, B), Spotter (2609.36808, B), Recova (2610.01178, B), Diagnosis-Guided Adaptive Recovery (2611.04226, B), Tripwire (2611.27182, B), Skeptic (2611.33560, B), ActiveMoMa (2612.03729, B), Trajectory diagnosis (2612.05648, B), SEER (2612.09158, B), PhysSelf (2612.14455, B), LabFixer (2612.16223, B), ReCaP (2612.17848, B), Recovery practice (2612.18043, B), PLAMI (2612.19034, B), Online grading (2612.24607, B), Fast monitoring (2612.26338, B), EndoNav-RSI (2612.33033, B), TreeHarness (2612.34417, B), Recovery feedback · 8B (recovery-feedback-rule, B), Cracking mobile control (2610.19600, C), Agent on Guard (2611.30101, C), Task recovery (2612.06597, C), ReScope-H (2612.23704, C)
- **LetThereBeSims** (let-there-be-sims) · 复评 2611.25179, 2612.30834　给参数方案打分时，交付的控制程序可能还没执行过。沙箱需要记录实际执行的是哪个候选版本。 SimAudit 检查判据是否放过错误状态。此处核对哪份程序实际进入评测，保留前者的优先级。 内置参数验收提醒，应核对实际运行的控制器和权重版本。
  - 补查线索　RLE-Bench (2609.34210, S), SimuGuard (2610.41857, S), RSIJudge (2611.08318, S), Embodied First Exam (2611.12177, S), TwinTrial (2612.26425, S), 123 Rounds (2609.31760, A), BiGym 2.0 (2610.07594, A), RoboCombine (2610.15425, A), Start suppression (2610.41609, A), RoboClock (2611.32233, A), RoboExam (2612.15228, A), ToyBlocks (2612.27334, A), Hidden Solver Dependencies (2612.32182, A), RoboNemesis (2612.35259, A), Visual reward audit (2612.36350, A), Talk2Switch (2612.37610, A), AsyncRoboSim (asyncrobosim, A), DeployBench (Factory) (deploybench, A), mini-RUA (mini-rua, A), ASBI (2510.15331, B), LIBERO-CF (2602.17659, B), Swim2Real (2603.20827, B), CaP-X (2603.22435, B), PhysCodeBench (2604.23580, B), Atomic-quality probes (2604.26689, B), RoboMemArena (2605.10921, B), ChronoAgentic (2605.14398, B), PhAIL · Time to success (2605.29710, B), RoboDojo (2607.04434, B), REAL (2607.13653, B), Foresight Residual RL (2607.16506, B), ReflexBench (2608.14379, B), InstructMove (2608.22990, B), R2S-Eval (2609.03276, B), RebarSim (2609.20477, B), Astra trials (2609.24170, B), X2Real (2609.27449, B), Causeway (2609.30913, B), CodeActionBench (2609.33807, B), GPUPhysBench (2609.35639, B), Text2Sim (2609.36593, B), Faster and Better? (2609.37771, B), Astra transfer (2609.38537, B), Harness evolution study (2609.39304, B), LIBERO-Agent (2609.39507, B), WorldSolver (2610.08720, B), RoboQuest (2610.10388, B), RobotWorld (2610.10409, B), EmbodiedCLBench (2610.13021, B), ProWorld (2610.15294, B), Same Goal, Different Words (2610.16242, B), LIBERO-Industry (2610.16782, B), PhysCodeGym (2610.17288, B), VLM manipulation memory (2610.17350, B), SEAR (2610.18792, B), Realtime-Bench (2610.22155, B), PhysRSI-Eval (2610.26848, B), RobotAgentBench (2610.34649, B), EmbodiedLab (2610.35385, B), RoboColosseum (2611.02497, B), RoboARCade (2611.08209, B), Flex-RSI (2611.08946, B), Skills and curriculum (2611.09030, B), Genie Sim Benchmark (2611.15020, B), AgentRoboCritic (2611.26613, B), Neural Fidelity Calibration (2611.28274, B), SWEEP-Bench (2611.30637, B), Lab2Sim (2611.33705, B), RoboMite (2611.37041, B), RoboBuilder (2611.41336, B), BypassBench (2612.01192, B), RoboEscape tasks (2612.02012, B), Policy audit (2612.02930, B), PhysVideo (2612.03471, B), Apple Picking · Sys-ID DR (2612.03552, B), EmbodiX (2612.07456, B), EmbRSI-Bench (2612.08379, B), RoboMetriX (2612.08560, B), LiveWorldBench (2612.08593, B), RoboShadow (2612.09980, B), Nanolize (2612.10354, B), e2RUA (2612.10501, B), RoboDeliberator (2612.10561, B), Robot Daily Exam (2612.15352, B), RobotArena∞ 360 (2612.15479, B), FoosBench (2612.15836, B), PhAIL (2612.16633, B), The Vase Test (2612.17223, B), CurrentDojo (2612.19531, B), SynREACH (2612.24500, B), RoboRSIBench (2612.25122, B), RoboQuiz 1.0 (2612.25717, B), Clutter audit (2612.25782, B), LIBERO-Belt (2612.25945, B), RoboRookie (2612.26252, B), COOK-E (2612.27404, B), ARC-AGI-3D (2612.28817, B), TENET (2612.29296, B), RelVerify (2612.30140, B), Near-miss judges (2612.30279, B), DuplexCUA-Bench (2612.32416, B), Counterfactual recoverability (2612.32650, B), Embodied Studio (2612.33569, B), VLM reward judges (2612.33811, B), DRIBench (2612.34176, B), RF-DROPO (2612.34831, B), LabAtlas (2612.35038, B), Cross-Embodiment Agent (2612.35138, B), Embodied Agents of Chaos (2612.35217, B), RoboVIF (2612.35352, B), LongRua-Mech (2612.36158, B), CoMeBench (2612.36576, B), WAM-Guard (2612.38068, B), DexGauge (2612.38303, B), IFRoboEval (2612.38776, B), DreamTamer (2612.39173, B), Everett (2612.40198, B), ETA0 (2612.40976, B), AWKN-Mark (2612.41209, B), TestDrive (2612.41273, B), WAM vs VLA (2612.41454, B), JoyBench 1.0 (2612.41875, B), ImiAgent (2612.41945, B), Effective trial counts (2612.41997, B), Masonry Dojo (2612.42551, B), ActBridge · code review (actbridge-review, B), AllenAI · RoboDojo adapter (allenai-robodojo-adapter, B), Chamber (chamber, B), Chem6 both20 (chem6-both20, B), Demo2Sim2Target (demo2sim2target-plug, B), DM1-Flash (dm1-flash, B), Robot Success Audit (dunk-test-audit, B), Embodied Bench MuJoCo (embodied-bench-contact-audit, B), Epoch AI · RoboDojo audit (epoch-robodojo-audit, B), Franka RSI v7.2 (franka-rsi-v72, B), Franka RSI v9.1 (franka-rsi-v91, B), itwalks (itwalks, B), Native-RUA · LIBERO splits (native-rua-libero-splits, B), Novares packing trial (novares-packing, B), OraSim (orasim, B), PyRUA-Coder · RoboLab-120 (pyrua-robolab-audit, B), robocoder (robocoder, B), RoboDeploy-0 (robodeploy-0, B), RoboParty · Action timing (roboparty-pickup-timing, B), Robot leaderboard noise (robot-leaderboard-noise, B), RUA-Arena (rua-arena, B), RUA-FactoryBench (rua-factorybench, B), RUA Leaderboard · LIBERO (rua-leaderboard-libero, B), RUA Leaderboard · RoboDojo (rua-leaderboard-robodojo, B), SE3 RoboDojo Real (se3-robodojo-real-astra, B), SGR-WAM (sgr-wam, B), SolveSim2Real (solvesim2real, B), SPAR · LIBERO recheck (spar-libero-independent, B), VersalScope (versalscope, B), X5 Tabletop audit (x5-tabletop-audit, B), Ymir · Stop on success (ymir-termination, B), Peak / Dusk (zenodo-25214329, B), EmbodiedBench (2502.09560, C), RoboCerebra (2506.06677, C), CUA-Speedrun (2609.40284, C), Embodied Agent Arena (2610.00854, C), Embodied Skill Bench (2610.16238, C), Embodied Playground (2610.27039, C), Direct control (2610.28259, C), LIBERO-10 frontier models (2610.30051, C), ChronotopeGym (2611.31522, C), EmbodiVerse (2612.04362, C), ELLSA-Bench (2612.11226, C), Progress estimates (2612.13848, C), RoboEscape test (2612.14646, C), Astra baseline (2612.17522, C), CapabilityBench (2612.23203, C), EmbodiGrade (2612.34004, C), Ultrasound phantom (2612.37225, C)
- **WeightSmith** (2611.11894) · 复评 2612.16706, 2612.30834　堆叠任务中原策略不改权重重跑 64 对，仍有 17 次新增和 20 次丢失。将小幅改善归于编辑前，应在相同仿真设置下复跑原版。 ManiCycle 把多轮修复与随机补示范比较。WeightSmith 另测回放修复在闭环中是否有效，并统计不改权重的波动。两种对照均保留。 WeightSmith 同起点复跑原版能揭示环境噪声。ALTER 另测四次独立编辑的迁移与保留，维持 A。
  - 补查线索　Same Goal, Different Words (2610.16242, B), LoopEngine (2612.06147, B), Patch, Don’t Retrain (2612.10458, B), AgentMimic (2612.12289, B), EDIT (2612.14417, B), Weight repair (2612.17806, B), WorldEdit (2612.21440, B), WISP (2612.29333, B), WSP4VLA (2612.41035, B)
- **Targeted RFM repair** (2611.31715) · 复评 2612.10458, 2612.30834　反向施加按铃补丁，100 局中成功从 91 降到 64。反向编辑可以检验提出的物理机制能否解释变化。 Patch, Don’t Retrain 追踪多轮编辑在不同视觉条件下的表现。西门子补充单故障的逐局得失和反向编辑，尚未验证合并后的保留效果。 单项定向修复的得失可按起点核对。ManiCycle 同时比较多条更新路径。
  - 补查线索　ALTER (2612.16706, A), LoopEngine (2612.06147, B), AgentMimic (2612.12289, B), EDIT (2612.14417, B), Weight repair (2612.17806, B), WorldEdit (2612.21440, B), WISP (2612.29333, B), WSP4VLA (2612.41035, B)
- **DriveSurgeon** (2612.16385) · 复评 2612.16706, 2612.30834　记录帧上输出变化很小，闭环仍可能堵停。修复专项故障时要把普通路线的闭环验收一起纳入。 ALTER 多次修改 VLA 并测旧任务保留。DriveSurgeon 补充过度刹车造成的闭环失败。流程多处同时改变，不能归因于单项保护规则。 专项修复后出现普通场景退步，需在选版时报告保留集。
  - 补查线索　LoopEngine (2612.06147, B), Patch, Don’t Retrain (2612.10458, B), AgentMimic (2612.12289, B), EDIT (2612.14417, B), Weight repair (2612.17806, B), WorldEdit (2612.21440, B), WISP (2612.29333, B), WSP4VLA (2612.41035, B)
- **Lexical weight repair** (2611.09376) · 复评 2612.16706, 2612.30834　把包含改动词元与不含它们的指令分开验收。撤回候选和机器人执行失败分开记录。 ALTER 先学习新任务再测原技能保留。词元修复隔离了更窄的输入集合，难以证明同样的技能迁移。保留 ALTER 的优先级。 词元级修改的独立重试说明，单次入选不足以衡量开发稳定性。
  - 补查线索　LoopEngine (2612.06147, B), Patch, Don’t Retrain (2612.10458, B), AgentMimic (2612.12289, B), EDIT (2612.14417, B), Weight repair (2612.17806, B), WorldEdit (2612.21440, B), WISP (2612.29333, B), WSP4VLA (2612.41035, B)
- **V2W** (2612.46069) · 复评 2612.29333, 2612.30834　这条开发路径只用真机，可作沙箱设计的对照。值得检验仿真能否减少真机试错并保持物体移动后的恢复能力。 WISP 覆盖多项真机技能，并给出试验数。V2W 补充单任务的固定视觉前端和多轮真机修订。两者均保留为专项参考。 V2W 直接使用真机。ManiCycle 的前置几何筛查尚无同预算的去除对照。
  - 补查线索　ASPIRE (2607.00272, S), ALTER (2612.16706, A), Hi Robot (2502.19417, B), CaP-X (2603.22435, B), ENPIRE (2606.19980, B), OpenRUA (2610.02459, B), LoopEngine (2612.06147, B), Patch, Don’t Retrain (2612.10458, B), AgentMimic (2612.12289, B), EDIT (2612.14417, B), Weight repair (2612.17806, B), WorldEdit (2612.21440, B), Native-RUA (2612.28879, B), WSP4VLA (2612.41035, B)
- **Astra Weight Edit** (astra-weight-edit) · 复评 2612.10458, 2612.30834　宿主提供固定输入探测和受限练习环境。编辑冻结之前，智能体不能调用留出种子。 Patch, Don’t Retrain 跟踪多轮编辑的阴影条件。这里另测干净与随机化环境，交代了特权信息和撤回的编辑。 按铃与双臂交接在改变场景后表现不同，需同时保留原场景和随机布局。
  - 补查线索　ALTER (2612.16706, A), LoopEngine (2612.06147, B), AgentMimic (2612.12289, B), EDIT (2612.14417, B), Weight repair (2612.17806, B), WorldEdit (2612.21440, B), WISP (2612.29333, B), WSP4VLA (2612.41035, B)
- **RoboCoEvo** (2611.19081) · 复评 2612.13474, 2612.30834　智能体按失败类型分组，复原状态后为每组编写共用恢复程序。检测器也要跟策略一起记录版本，旧检测器可能漏掉新版策略引入的错误。 CoEvoDAgger 固定轨迹量比较局部接管与全程接管。RoboCoEvo 另测程序换策略后的失效，但同步修改了检测和恢复逻辑。 RoboCoEvo 复用同批失败测试局部恢复，ManiCycle 另有整局留出验收。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), Zetta ζ (2608.16590, A), RoboRSI (2610.12424, A), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Hi Robot (2502.19417, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), RoboClaw (2603.11558, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), ENPIRE (2606.19980, B), VLK (2606.30645, B), SIEVE (2607.06442, B), RoboHarness memory (2607.18060, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), Recova (2610.01178, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), Robo-COP (2610.09228, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), SEAR (2610.18792, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), ReSkill (2611.10510, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), Harness VLA (2607.08448, C), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **TILDE · AutoDAgger** (2610.25376) · 复评 2611.30188, 2612.24820, 2612.30834　回放同一段学生动作再换接管时刻，可以分别测量采集时救回多少局、重新训练的学生独立完成多少局。 Judgment-in-the-Loop 固定路由比较接管数据和成功回放的配比。TILDE 改变接管时刻，分别检验教师与学生。 Smoke Before Fire 在同一步数预算统计接管收益与代价。TILDE 另测蒸馏后的学生，保留两个问题。 教师更早接管未带来更强学生。应保留独立学生验收。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **SimDAgger** (simdagger) · 复评 2612.13474, 2612.30834, 2612.32777　确认模式下先让原策略跑完，确认失败才回退。复位后等待 100 步，若跟踪物体位置、可动关节或手臂关节偏移超限，则拒绝接管。 Targeted Trajectory Repair 配平训练轨迹量并真机验收学生。SimDAgger 公开复位逻辑与采集产量，缺相同层次的部署证据。 SimDAgger 显式检查读档漂移，CoEvoDAgger 在恢复后比较交还控制的效果，互相补充。 SimDAgger 检验读档漂移。ManiCycle 论文允许接管，公开评测脚本从指定初态启动。
  - 补查线索　Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), DemInf (2502.08623, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **Rewind-IL** (2604.16683) · 复评 2612.17848, 2612.30834　可分开测量机械臂回位、控制器恢复和仿真整局回退。原文只测了机械臂回位并清空控制历史。 ReCaP 检查程序能否回到指定阶段。Rewind-IL 另测机械臂回位与清空缓存后的完整任务表现，没有程序交还环节。 回退机械臂可能改变物体状态，真机与仿真的可恢复性需分开。
  - 补查线索　PCW (2611.36808, S), Smoke Before Fire (2612.24820, S), Zetta ζ (2608.16590, A), Judgment-in-the-Loop (2611.30188, A), AirDive (airdive-look-again, A), AgentChord (2605.11951, B), Spotter (2609.36808, B), Recova (2610.01178, B), Diagnosis-Guided Adaptive Recovery (2611.04226, B), Tripwire (2611.27182, B), Skeptic (2611.33560, B), ActiveMoMa (2612.03729, B), Trajectory diagnosis (2612.05648, B), SEER (2612.09158, B), PhysSelf (2612.14455, B), LabFixer (2612.16223, B), Recovery practice (2612.18043, B), PLAMI (2612.19034, B), Online grading (2612.24607, B), Fast monitoring (2612.26338, B), EndoNav-RSI (2612.33033, B), TreeHarness (2612.34417, B), Recovery feedback · 8B (recovery-feedback-rule, B), Cracking mobile control (2610.19600, C), Agent on Guard (2611.30101, C), Task recovery (2612.06597, C), ReScope-H (2612.23704, C)
- **Skill-Space Shooting** (2609.38178) · 复评 2610.01178, 2612.30834　在学生真正卡住的状态接管，验收时撤掉技能库、裁判和触发器。该真机研究可作为仿真接管实验的设计参照。 Recova 另测 DAgger 后在线开启恢复模块。Skill-Space Shooting 撤掉恢复模块，检查学生留下了什么。 撤掉现场辅助后重测，能区分临时救援与策略学到的能力。
  - 补查线索　ASPIRE (2607.00272, S), Agentic Data Curation (2612.06252, S), StED (2612.12927, S), FOCUS (2612.29411, S), DiscoDemo (2610.32093, A), CuraEval (2610.38221, A), PyRUA-DataFarm (2611.05320, A), RoboRAS (2612.12589, A), Emelia (2612.16207, A), Targeted Trajectory Repair (2612.32777, A), DemInf (2502.08623, B), Hi Robot (2502.19417, B), Demo-SCORE (2503.03707, B), DataMIL (2505.09603, B), CUPID (2506.19121, B), Quality over Quantity (2603.09056, B), RoboClaw (2603.11558, B), FAKTUAL (2603.11634, B), MolmoB0T (2603.16861, B), WorldComposer (2604.15805, B), RINSE (2604.23000, B), Structural defect audit (2606.05588, B), Curation metric audit (2606.10229, B), STAIR (2606.15587, B), VLK (2606.30645, B), SIEVE (2607.06442, B), CFNBC (2607.27261, B), MMPF (2608.07895, B), ZETA (2609.02546, B), WorldContact (2609.19600, B), ARSTAG (2609.24563, B), EmbodiedSWE (2609.27308, B), ECT (2609.39971, B), NEEDLEWORK (2610.02339, B), EmbodiedSmith (2610.07969, B), RoboRender (2610.09254, B), NegaAlign (2610.11952, B), Smoothness audit (2610.17427, B), AutoRSR (2610.20336, B), CTR (2610.26507, B), GUILD (2611.05368, B), RAIL (2611.12251, B), H2E (2611.16246, B), Agentic-Teacher (2611.17394, B), Hidden Variables in Robot Data (2611.22388, B), AgenticTask (2611.26046, B), PICKER (2611.30099, B), OmniAct (2611.33158, B), DemoFoundry (2611.34671, B), Beyond Success (2611.35578, B), ORCAs (2612.00846, B), CAST (2612.01738, B), SimSure (2612.04156, B), PAT (2612.04896, B), RoboIntervene (2612.05133, B), Replay Consistency (2612.08489, B), DemoShift-Bench (2612.08887, B), Code as DAgger (2612.10332, B), The Illusion of Success (2612.10781, B), ADAPT (2612.13296, B), CoEvoDAgger (2612.13474, B), POGD (2612.19612, B), Conditional teaching (2612.21809, B), INVAR (2612.23888, B), FourSight (2612.25992, B), TrustIntervene (2612.26920, B), Cardea (2612.27229, B), PVD (2612.27871, B), Ego2Robot (2612.28251, B), Phase-Frame-Object (2612.29549, B), InterHarness (2612.29980, B), CORES (2612.31577, B), Robot epiplexity (2612.31631, B), CodeMotion (2612.32134, B), Hidden force regimes (2612.32913, B), Project MoMaInf (2612.35350, B), Demonstration repair (2612.36489, B), ReCycle (2612.38769, B), BudgetMix (2612.39999, B), SplatWorlds (2612.40948, B), DexWAR (2612.41909, B), MidRobo (2612.43021, B), SimFoundry (2612.44077, B), PodeRUA (2612.45377, B), DexTutor (dextutor-study, B), Goal4Manip (goal4manip-r2, B), Push2D quality study (push2d-quality, B), RunUp-4B · Rehearse-4B (rehearse-4b, B), RUA Harness · Layouts (rua-harness-layouts, B), SkyGen latency sweep (skygen-latency-sweep, B), When Does Synthetic Data Catch Up? (synthetic-catch-up, B), VLA Praxis (vla-praxis-replay, B), xembench (xembench, B), OrganizeIt (2612.04581, C), Offline observability diagnostics (2612.19325, C)
- **Pixel Code Policy** (2611.40331) · 复评 2612.20951, 2612.30834　按任务复算，RoboTwin 上程序 28 胜、4 平、18 负。保存专家观测可以降低开发期检查成本，随后用仿真检验程序进入新状态后的闭环表现。 AGenCode 仍有同观测与训练实例下的 PPO 对照。Pixel Code Policy 从示范选出三个程序中的最佳版，模拟对手是联合训练的榜单模型。 固定候选数量后选程序，是对等开发预算设计的参照。
  - 补查线索　ASPIRE (2607.00272, S), EdgeRunner (2612.29497, S), Litchi (2612.38163, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), AMP1 (2611.09892, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), CaP-X (2603.22435, B), ENPIRE (2606.19980, B), AgenticRobotics (2608.07555, B), RAPID (2609.30249, B), FIND (2609.32069, B), Encore (2609.37359, B), OpenRUA (2610.02459, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), RAX (2610.22496, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), World In-Context Learning (2611.12885, B), ACE-CaP-0 (2611.16872, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), Act-Observe-Rewrite (2603.04466, C), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **RoboBuilder · Hardware loop** (2611.23855) · 复评 2612.26114, 2612.30834, 2612.38163　复现原有失败是局部仿真修订的验收条件。即使仿真投票通过，独立实物复测仍能发现不合格的设计。 Narcissus 在固定装配任务上比较重建方法。RoboBuilder 在熟悉赛道上还改变了机械结构，复测无法单独检验仿真器贡献。 Litchi 用数值和解析检查验证扩展。RoboBuilder 用旧实物失败验收改动，未隔离具体求解器，保留前者。 RoboBuilder 用原失败检验仿真修改。ManiCycle 的轨迹筛查不验证接触迁移。
  - 补查线索　EdgeRunner (2612.29497, S), RUA-RSI (rua-rsi, S), SimEX (2609.38982, A), PyRUA-Dex (2611.33144, A), Harness² (2611.41846, A), USDCraft v2 (2612.03411, A), Cléo (2612.07934, A), COHERE (2612.27471, A), RoboClaw (2603.11558, B), Swim2Real (2603.20827, B), ENPIRE (2606.19980, B), Agentic Real2Sim (2607.19190, B), AgenticRobotics (2608.07555, B), FIND (2609.32069, B), Skill2Real (2610.02788, B), WAMJET (2610.03797, B), EndoForge (2610.13376, B), BT-Agent (2610.13862, B), Compile Once, Run Cheap (2610.25114, B), RoboAuto (2610.36533, B), Code-as-Policy retry study (2611.06863, B), ACE-CaP-0 (2611.16872, B), EngineTailor (2611.37129, B), HardwareRSI (2611.39816, B), BennuFork (2612.07080, B), Anydev-Auto (2612.10445, B), OPAL for VLA (2612.22083, B), AGCCD (2612.23116, B), RDUA (2612.30328, B), WBC-Agent (2612.32725, B), Unisis (2612.34431, B), HiPhys-RSI (2612.35965, B), VSAP (2612.36946, B), AgenDexGrasp (2612.37328, B), BoTBench (2612.37604, B), WorldRUA (2612.38306, B), Multivac-RSI (2612.39353, B), OCE (2612.40243, B), STARS* (2612.40330, B), NetScribe (2612.40615, B), COLD (2612.41132, B), ProDigi (2612.41434, B), LyapEvolve (2612.41600, B), Synthoid · Verifiable Experience (2612.41881, B), EvoPMG-Nav (2612.42242, B), DexHarness (2612.42300, B), E5prit (2612.43366, B), SAGE-PhyRUA (2612.43622, B), LabWM (2612.43759, B), Primitive simulation models (applied-primitive-simulation, B), DRUA (drua, B), EmbodiInfer · Kernel tuning (embodiinfer-tuning, B), Franka RSI v12 (franka-rsi-v12, B), Leap OS Preview (leap-os, B), LoopRUA · PhyRC (looprua-phyrc, B), TensorOrbit (tensororbit, B), RHO (2606.16458, C), Self-Building Labs (2610.23826, C), OVOK (2611.32185, C), Lab automation coding (2612.00384, C), Control design (2612.22550, C), CyberStudio (2612.30179, C), AALS-1T (2612.35284, C)
- **ManiCycle · Sandbox checks** (manicycle-reference) · 复评 2612.30834　离线合成测试中，修好一个起点、破坏另一个时保留旧版。去掉退步记录，只剩一个共同编号，选版结果变为新版。配对函数只取编号交集。 离线测试验证了公开接口，原始开发过程未公开，研究保留 B 并标 L3。
- **Skills and curriculum · Selection code** (graph-asl-selection) · 复评 2611.09030, 2612.30834　程序迭代时向编程智能体返回训练反馈，另行记录留出评测。交付训练成功率最高的版本，同分选较晚一版。入选版本若尚未跑留出题，则补测。 发布实现补充了原论文的反馈实验与选版规则，未独立比较不同选版方法，保持原评级。 仅报告留出分和依据开发集选版是两个步骤。保留 ManiCycle 的选版对照。
- **优先阅读复评** (@shortlist) · 复评 2 项研究　ManiCycle 开源后复查两项优先阅读选择。Cléo 用于真机反馈驱动的再开发，ALTER 用于跨任务保留。未改变入选名单。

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

- **智能体怎样扩展仿真器并检验改动？** Litchi 让智能体改动物理求解器，用 18 对实验记录到验收为止的时间。USDCraft v2 改资产生成程序。求解器的跨任务复用仍要单独看。 (对照 · USDCraft v2)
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

### [World-model RL](https://arxiv.org/pdf/2612.35592v2#page=30) · S · L3

智能体从视频构造练习任务，世界模型内训练改善真机表现，扩量时需逐项查回退。

- **仿真如何影响模型学到的能力？** 学习式世界中训练后，228 项真机任务共 1,140 次尝试从 474 次成功增至 806 次。继续扩量仍有单项退化，为程序环境之外的训练路线提供真机依据。 (对照 · PRIME)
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

### 论文 · 57

- 新增 · B · L2 · [Sim-RUA](https://henrymaoye.github.io/sim-rua/#results)
- 新增 · B · L2 · [He Zhu · 4B RUA](https://zhuchichi56.github.io/blog/intro-to-rua-part-1/#case-shortcut)
- 新增 · B · L2 · [GRID · Auto Engineering](https://www.generalrobotics.company/post/introducing-auto-engineering-for-robotics)
- 新增 · B · L2 · [AnyTask](https://arxiv.org/abs/2512.17853v3)
- 新增 · B · L2 · [ExpertGen](https://arxiv.org/abs/2603.15956v4)
- 新增 · B · L2 · [SimScale](https://arxiv.org/abs/2611.41502v1)
- 新增 · B · L3 · [Fast-RUA · 9B retraining](https://github.com/xxtentionTT/fast-rua-sft-rl/blob/e48e147abc7af567eab4ad7334ffc07ea37e6c68/README_EN.md#L123-L155)
- 新增 · B · L3 · [Stable grasp curriculum](https://github.com/Znic11/robot-use-agent/blob/48b5200d160b0f43fa5735c267921e8a2cc6cd72/RESULTS.md#L57-L67)
- 新增 · B · L2 · [EVA-RUA](https://raw.githubusercontent.com/eva-rua/eva-rua.github.io/0acdf28dfb3b119c123ead52ff6a4772779731bd/paper.pdf#page=14)
- 新增 · B · L3 · [SynthDemo-RL](https://arxiv.org/abs/2609.21650v1)
- 新增 · B · L3 · [RoboLab](https://arxiv.org/abs/2604.09860v4)
- 新增 · B · L3 · [ActAhead](https://github.com/thr-0731/ActAhead/blob/8b5783a12b24916b216dd25cbe09f8dc816eec6c/experiments/actahead_formal.csv)
- 新增 · B · L2 · [Galbot-RUA](https://github.com/linhxkkkk/galbot-rua-blog/blob/70a6f3153a6e26dc1be1cd8391f9d230b88deb1a/index.html#L451-L480)
- 新增 · B · L3 · [LiveRUA · Drift tracking](https://github.com/latentstride/live-rua/blob/f66d568ed983f44575db07174fc08ac0aff962f5/docs/results/comparison.csv)
- 新增 · B · L2 · [RoboX](https://arxiv.org/abs/2612.46910v1)
- 新增 · B · L2 · [WoRV-0](https://arxiv.org/abs/2612.47164v1)
- 新增 · B · L2 · [Failure-Driven Flywheel](https://arxiv.org/abs/2612.46009v1)
- 新增 · B · L2 · [Sim2SimBench](https://arxiv.org/abs/2612.45572v1)
- 新增 · B · L3 · [Selection Regret](https://arxiv.org/abs/2612.47170v1)
- 新增 · B · L2 · [SO-101 twin audit](https://arxiv.org/abs/2612.45470v1)
- 新增 · B · L3 · [Gripper cut audit](https://arxiv.org/abs/2612.46019v1)
- 新增 · B · L2 · [BAAI REAL](https://arxiv.org/abs/2612.46224v1)
- 新增 · B · L2 · [DuoRUA](https://arxiv.org/abs/2612.46803v1)
- 修订 · B · L3 · [Robota-PD](https://arxiv.org/abs/2612.46308v1)
- 修订 · B · L3 · [Instant-RUA](https://arxiv.org/abs/2612.46283v1)
- 新增 · B · L3 · [DM1-Flash · RoboLab audit](https://huggingface.co/datasets/TalentBoy/robolab-results-dm1-flash/blob/bb1251898fe92bdfdca871ad39844dd34c7ee7aa/robolab-results-dm1-flash.zip)
- 新增 · B · L3 · [RoboWild · Prompt audit](https://huggingface.co/datasets/cuikq/robowild-rua-trajectories/blob/664c0dda6dd9382d6df939263b967395f7ac61d7/scoreboard.csv)
- 新增 · B · L2 · [SchemaRUA](https://arxiv.org/abs/2612.45878v1)
- 新增 · B · L3 · [CGPL](https://arxiv.org/abs/2612.46251v1)
- 新增 · B · L2 · [LAW](https://arxiv.org/abs/2612.45610v1)
- 新增 · B · L2 · [DriveSys²](https://arxiv.org/abs/2612.46665v1)
- 新增 · B · L2 · [ChunkResume](https://arxiv.org/abs/2612.46317v1)
- 新增 · B · L2 · [RoSTA-0.1](https://arxiv.org/abs/2612.46256v1)
- 修订 · B · L2 · [RS2R · Human2Sim](https://arxiv.org/abs/2612.46234v1)
- 修订 · B · L2 · [E5prit](https://arxiv.org/abs/2612.43366v2)
- 修订 · B · L2 · [PreAct](https://arxiv.org/abs/2612.34891v2)
- 修订 · B · L3 · [DRUA](https://github.com/SMU-DIGA/drua/blob/be386ae40e63604f91751b78c96177199fe6acf2/data.json)
- 修订 · B · L3 · [ManiCycle](https://arxiv.org/abs/2612.30834v1)
- 新增 · B · L2 · [Twin-DAgger](https://arxiv.org/abs/2612.33920v1)
- 新增 · B · L2 · [REVERSAL-BENCH](https://arxiv.org/abs/2609.17745v1)
- 新增 · B · L2 · [Reshaping Action Flow](https://arxiv.org/abs/2612.19798v1)
- 新增 · B · L2 · [Mixture of Policies · BEHAVIOR](https://arxiv.org/abs/2612.00939v1)
- 新增 · B · L2 · [OopsieRecover](https://arxiv.org/abs/2611.08462v1)
- 新增 · B · L3 · [LetThereBeSims](https://github.com/zglyn/Let-There-Be-Sims/blob/1a8e9dfde2facb21c7eccc758beef0d3a86f30a3/src/server/pipelineOrchestrator.ts#L945-L959)
- 新增 · B · L3 · [WeightSmith](https://arxiv.org/abs/2611.11894v1)
- 新增 · B · L2 · [Targeted RFM repair](https://arxiv.org/abs/2611.31715v2)
- 新增 · B · L3 · [DriveSurgeon](https://arxiv.org/abs/2612.16385v1)
- 新增 · B · L2 · [Lexical weight repair](https://arxiv.org/abs/2611.09376v1)
- 新增 · B · L2 · [V2W](https://arxiv.org/abs/2612.46069v1)
- 新增 · B · L2 · [Astra Weight Edit](https://lingxiao-guo.github.io/blog/astra-weight-edit/#vla-all)
- 新增 · B · L2 · [RoboCoEvo](https://arxiv.org/abs/2611.19081v1)
- 新增 · B · L2 · [TILDE · AutoDAgger](https://arxiv.org/abs/2610.25376v2)
- 新增 · B · L3 · [SimDAgger](https://github.com/ClubbedBHS/SimDAgger/blob/55bbb5c0a8d2aac4d5dbe340a0a2400fc5e9d58e/README.md#L116-L148)
- 新增 · B · L2 · [Rewind-IL](https://arxiv.org/abs/2604.16683v2)
- 新增 · B · L2 · [Skill-Space Shooting](https://arxiv.org/abs/2609.38178v1)
- 新增 · B · L2 · [Pixel Code Policy](https://arxiv.org/abs/2611.40331v1)
- 新增 · B · L2 · [RoboBuilder · Hardware loop](https://arxiv.org/abs/2611.23855v1)

### 其他资料 · 9

- 新增 · 关联至 Agentic Data Curation · [BAIR · Teacher gap](https://bairblog.github.io/2026/12/06/agentic-data-curation/#the-gap-lies-in-the-data)
- 新增 · 关联至 ZAP · [ZAP · Training](https://zero-real.github.io/#training)
- 新增 · 关联至 AnyTask · [RAI · Simulation data](https://rai-inst.com/resources/blog/scaling-simulation-data-generation/)
- 新增 · 关联至 Fast-RUA · [Fast-RUA · Transfer](https://roboterax.github.io/Fast-RUA/#robolab)
- 新增 · 关联至 PEAR · [PEAR · Transfer](https://mit-han-lab.github.io/pear-blog/#tab-A4)
- 新增 · 关联至 Robo-Pi · [Robo-Pi · Time to completion](https://henryliu0405.github.io/robo-pi/blog/#supplement)
- 新增 · 关联至 PRIORA · [PRIORA · BEHAVIOR-1K audit](https://github.com/EchO-NN/PRIORA/blob/c368d9f85284b27631c21dc57ea2b28184819509/website/behavior/assisted-301.csv)
- 新增 · 关联至 ManiCycle · [ManiCycle · Sandbox checks](https://github.com/ManiCycle/manicycle/blob/bd2883fabaedbfe1494b80d0cd221204861a1335/manicycle/eval/protocol.py#L72-L146)
- 新增 · 关联至 Skills and curriculum · [Skills and curriculum · Selection code](https://github.com/graph-robots/agentic-self-learning/blob/6987542273c3f2e6e360e5ff7e36ed67460860a2/asl/loop.py#L265-L290)
