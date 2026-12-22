# RoboAgentLab 能让机器人 Agent 独立完成哪些实验？

在 RoboAgentLab 的版本验收实验中，旧程序只通过第一题，新程序只通过第二题。两者都得 1/2 分，验收器放行了新版本。评估技能是否保留下来，需要逐题追踪新解决的问题和再次出现的失败。

[English](roboagentlab.md) · 2026-12-22 · 机器人实验平台专题 · [主论文](https://arxiv.org/pdf/2611.39431v1#page=76) · [平台实现](https://github.com/RoboAgentLab/RoboAgentLab/tree/04b86412e49c328f32eebdb9eb12f864c5c4c7fe) · [Policy 数据](https://huggingface.co/datasets/RoboAgentLab/pi-embodied-policy-interactions/tree/4583ac365593717672beb551d4783c9fa9a812de) · [R&D 数据](https://huggingface.co/datasets/RoboAgentLab/pi-embodied-rd-interactions/tree/878e701a3b5270b0f5d2b9bbb322ce16acc0abb6) · [复算材料](audit/roboagentlab/)

**B/L2 → A/L3。** RoboAgentLab 最值得借鉴的设计，是让 Agent 可以从同一状态试几种做法，或者交出一个改过的版本，让平台比较新旧结果。前者帮机器人完成这一次任务，后者帮研发者决定下一次该用哪个版本。两者对仿真的要求不同。

| 要回答的问题 | 平台已经能做什么 | 还缺哪项证据 |
|---|---|---|
| **RUA** 这一步怎么做？ | 部分模拟器能试演程序，再回到原状态执行。 | Agent 试了几次，是否看过模拟器的成功信号，最后在真实执行路径上发生了什么。 |
| **RDA** 改完工具、奖励或策略，下一次会更好吗？ | 可以生成任务、训练小型策略，把新旧版本送入相同测试。 | 开发时没见过的初态、独立维护的判据，以及逐例得失。 |
| **Self-evolution** 上轮经验以后还有用吗？ | 可以记录记忆、修订版本、后续使用情况。 | 固定预算，拿走保留的经验再跑一组，对比新任务收益与旧任务损失。 |

**为什么升 A，为什么停在 A？** [Grid](https://arxiv.org/html/2611.18359v3#S4) 解释了如何区分动作结束和用户意图达成。RoboAgentLab 提供了可以动手验证这些边界的实现，值得作为平台设计参考。我们核对了两版代码和两套数据，也单独运行了快照与版本验收模块。公开记录仍不能从某次机器人失败，一路追到研发修改、独立测试和后续部署收益。论文没有更新版本，这次改的是阅读优先级。

## 先区分三个时间点

| 证据 | 可以下的结论 |
|---|---|
| 两套公开交互数据 | 是筛选出的交互片段，默认表没有记录代码基线。不能把当前代码倒推成采集现场。 |
| [论文指定的 908d969e8](https://github.com/RoboAgentLab/RoboAgentLab/tree/908d969e8368dd909f24bf1373d45d0edd74e033) | 可以核对工具、代码执行、轨迹采集和记忆复用。论文实测了其中的 ManiSkill 路径。 |
| [12 月 22 日的 04b86412e](https://github.com/RoboAgentLab/RoboAgentLab/tree/04b86412e49c328f32eebdb9eb12f864c5c4c7fe) | 这时已有代码试演、任务生成、奖励搜索和修订验收。[版本清单](audit/roboagentlab/platform-audit.tsv) 对照了 52 个文件，30 个在早期版本不存在。 |

当前仓库为 121 个模块标注了状态，60 个标为已有，57 个部分实现，4 个计划中。28 份外部工作声明中，9 份列出 18 个复现目标，14 个尚未运行，4 个受阻。这是[注册表](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/src/infra/modules/registry.json)的覆盖程度，不能拿它当作通过了多少项实验。

## 1　运行时能试什么

[平台](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/README.md#L37-L56)把「谁做决定」和「能发什么动作」分开。Pi 负责对话、工具调用和会话，机器人扩展按清单把请求交给后端服务。一个规划器可以逐次发动作（A1）、调用已有工具（A2），也可以提交一段程序（A3）。同一个动作接口还能换规划器或用脚本回放。比较模型前要先固定它能看到和能调用的东西。

[论文 §6 和附录 B](https://arxiv.org/pdf/2611.39431v1#page=76) 用 GPT-6 Astra 高推理档控制 Panda。ManiSkill 3.0.1、SAPIEN 3.0.3、L40S，每次最多 40 轮、900 秒。抓取、推动、堆叠各用种子 0–2，每个组合每种配置只跑一次。**两组各 9/9**。两组都看到双视角 RGB、本体状态和成功信号，代码组还拿到深度、相机标定与绝对位姿控制。由此可见两条路径都能跑通，无法单独量出写代码的收益。

后续 [A3 试演](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/src/modes/code/index.ts#L138-L147) 默认关闭，每回合最多开放 64 次。后端在进程内保存状态，执行候选程序，再[恢复现场](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/services/pi_embodied_services/utils/code_exec.py#L1408-L1443)。我们在 LIBERO、MetaWorld 和 robosuite 的环境服务里找到接线。论文使用的 ManiSkill 路径不能直接套用这个结论。

**试演给了谁额外信息？** [作者的 MetaWorld 工程测试](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/docs/modules-and-papers.md#L1878-L1896)在 reach-wall-v3 的相同十个种子上运行两个预写程序，单独执行分别成功 6 次、9 次。允许最多两次试演，照模拟器的成功标记选程序，成功 10 次。没有模型参与。这个结果量到的是允许看答案再选一次的价值。

**我们独立检查了什么？** [快照实验](audit/roboagentlab/snapshot-check.py)调用上游的 [MuJoCo 状态恢复函数](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/services/pi_embodied_services/utils/sim_snapshot.py#L221-L268)。方块与地面接触后存档，分别向右、向左、再向右施力，每次恢复后执行 100 步。四档力下，两次向右的时间、位置、速度与接触数逐步一致。把摩擦系数从 0.25 换成 0.75 再恢复，8 N 下的末端位移从 11.20 cm 变成 1.30 cm。摩擦系数在这套快照的保存范围之外。[结果](audit/roboagentlab/snapshot-results.txt)只验证该模块在这个场景中的行为。

恢复还要分清边界。[批量评测](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/docs/durable-eval.md#L21-L34)遇到中断会沿用有效结果，缺结果的回合从头执行。[持久化策略原型](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/docs/durable-policy.md#L60-L85)另存决策历史，不能自动恢复物理进度。运行生成代码所需的系统权限隔离也要由[宿主环境](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/README.md#L92-L100)提供。三者各自解决不同问题。

## 2　开发期能验收什么

**Agent for Simulation** 体现在 Agent 能改动实验环境及判据。[任务生成器](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/services/pi_embodied_services/rl/gen_task.py#L347-L434)允许同时提交任务、专家程序和检查函数。平台在相同种子下复演专家动作，再测随机动作。默认两组各 10 次，专家至少通过 8 次、随机最多通过 2 次才能准入。环境原生结果另记。一个过于宽松的检查函数可能被筛掉，任务描述与检查函数也可能一起写偏。

**Simulation for Agent** 体现在仿真能比较 Agent 交付的候选方案。[奖励搜索](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/src/scripts/reward-loop.mjs#L196-L305)接收模型或文件提案，用自定义奖励训练，再在[父进程](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/services/pi_embodied_services/rl/isolated.py#L257-L331)按环境原生成功或回报评估。评测种子与训练错开，反复据此挑选奖励后，这批种子就参与了开发。[参考 PPO](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/services/pi_embodied_services/rl/ppo.py#L1-L11)面向单个小型 Gymnasium 环境。这里能借鉴的是训练和验收的分工。

**把两条线接上，还得决定哪些修改值得保留。** [版本记录](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/src/infra/records.ts)保存候选产物与来源，[验收逻辑](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/src/infra/gate.ts#L584-L665)能按父版本、候选版本和独立指定的回归集作比较。通过后可沿[记录](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/src/infra/gate.ts#L710-L758)追到选用版本。门槛可以配置，另有人工或免评路径。仅看到 accepted 不能判断用过哪种验收。

我们向真实报告生成和验收代码输入[合成记录](audit/roboagentlab/gate-check.mjs)。比较两个记忆版本，主测试固定从 1/2 提高到 2/2，要求提高 50 个百分点。下表只改变回归测试和运行条件，没有跑 LIBERO 策略。

| 回归集两道题或运行条件 | [实际决策](audit/roboagentlab/gate-results.txt) |
|---|---|
| 原来只会第一题，现在仍只会第一题 | 通过 |
| 原来只会第一题，现在只会第二题 | **也通过**。两次都是 1/2 |
| 原来两题都会，现在只会第二题 | 拒绝 |
| 换回合目录、换模型、出现环境错误，分别测试 | 三次都暂停裁决 |
| 保持回合目录不变，只改结果中的 seed 字段 | 通过。[普通目录导入](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/src/infra/eval-report.ts#L163-L201)按相对路径识别回合 |

这个版本按回归集总分判断是否退化。若旧能力必须保住，还要单列「修好了谁、弄坏了谁」。[Robota-RSI 表 2](https://arxiv.org/html/2612.13193v1#S4)恰有这种证据，340 个配对开发回合中修好 67 个，丢失 30 个。至于能否迁移，建议沿用 [RLE-Bench](https://arxiv.org/html/2609.34210v2#S3.SS3) 的做法，冻结开发产物后送入由验收方独立管理的环境。

### 目前能叫自演化吗？

[论文附录 B.3](https://arxiv.org/pdf/2611.39431v1#page=77)记录了三种强度不同的结果。

- 一条 PushCube 经验被后续五次运行读到，没做移除经验的对照。
- 一段 PickCube 工具序列在来源种子成功，迁到另两个种子只成功一个。
- Coding Agent 修正了空记忆库时的提示。11 个针对性测试从 6 个通过到全部通过，后续四个回合完成且没再误查记忆文件。外部 Coding Agent 审核了补丁。这证明一项具体修复有效。

要进一步主张递归自我改进（RSI），还要证明上轮修改提高了**下一轮学习或开发的能力**。可给原版与改版相同的新任务、尝试次数和算力，比较取得相同留出成绩所需的试验数，并复测旧任务。修改、存档和重复调用本身回答不了这个问题。

## 3　两套数据能回答什么

我们读了两个固定版本的全部默认表，按同轮调用 ID 对齐请求与返回。两者的单位都是筛选出的交互轮次（`selected_turn`）。一次交互里可以有很多次工具调用，甚至出现多个任务描述。默认表的工具定义都没有记录，但消息保留了大量实际调用。

| 独立复算 | [Policy](https://huggingface.co/datasets/RoboAgentLab/pi-embodied-policy-interactions/tree/4583ac365593717672beb551d4783c9fa9a812de) | [R&D](https://huggingface.co/datasets/RoboAgentLab/pi-embodied-rd-interactions/tree/878e701a3b5270b0f5d2b9bbb322ce16acc0abb6) |
|---|---:|---:|
| 交互轮次 | 904 | 2,396 |
| 有记录的不同会话 ID | 877 | 155，另 7 行缺 ID |
| 工具调用 / 能在本轮配到回复 | 33,766 / 33,760 | 42,870 / 42,767 |
| 有图像引用的行 / 不同文件路径 | 848 / 44,135 | 184 / 388 |
| 顶层结果为 unknown | 904 | 2,396 |

### Policy 可研究「怎样做决定」，还缺「决定对应哪些动作」

[Policy 复算](audit/roboagentlab/policy-results.txt)中有 22,674 次 act、2,530 次 move_delta 和 1,642 次 run_code。493 行共含 524 次 finish。只取能同时读到结构化请求和环境判分的 37 个回复，其中 13 次明确报成功，7 次被环境认可，6 次被否决。其余请求是 done 或 failure。这个小子集说明双方可能意见不同，不能外推为整库误报率。其他文本回复也可能包含结果。

[七份 LeRobot 导出](https://huggingface.co/datasets/RoboAgentLab/pi-embodied-policy-interactions/tree/4583ac365593717672beb551d4783c9fa9a812de/lerobot)各有一个回合，共 1,699 帧，横跨五种环境，采样率 5–25 Hz，动作维度 4–16。RoboTwin 的两份 XPolicy 数据是同一回合的关节和末端表示。按源回合 ID 计一次后是 **6 个回合、1,581 帧**。[精确关联检查](audit/roboagentlab/policy-linkage.txt)发现，关联表只有列名，六个源 ID 在默认表的标识、消息及来源字段里均未命中。不能把这六个回合配给 904 行，也无法据此还原论文的 18 次运行。

[作者的采集日志](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/docs/audit/verify2/lanes/L2.md#L62-L67)还解释了两份导出的来源。A8 的 85 帧和 E3 的 82 帧来自用物体真值安排航点的脚本。A8 同批次另一次模型尝试失败，148 次 move_delta 没有进入成功导出。可以用成功动作训练模仿策略，估计 Agent 成功率时却必须找回失败尝试，并标明谁控制了机器人。

这个区别也体现在代码中。[执行数据导出](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/services/pi_embodied_services/flywheel/export.py#L127-L170)截取成功前缀，[规划器数据导出](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/services/pi_embodied_services/flywheel/planner_export.py#L818-L842)有独立的筛选规则。另一条[学生模型转换路径](https://github.com/RoboAgentLab/RoboAgentLab/blob/04b86412e49c328f32eebdb9eb12f864c5c4c7fe/packages/embodied/src/modes/finetuned/sessions_to_sft.ts#L96-L104)检查自报成功与执行错误，没有核对环境成功。不能据此推定公开表使用过该转换器。SDG 应保留筛选规则和判定来源。

### R&D 可研究「怎么调试」，还缺「改动产生了什么结果」

[R&D 复算](audit/roboagentlab/rd-results.txt)里，1,448 行包含工具调用。其中 182 行有明确编辑工具，76 行在编辑回复后又出现带测试关键词的命令。找到命令和返回只能确认交互发生。2,396 行里的仓库、起始提交、补丁、测试结果四个结构化字段全部为空，无法批量复原修改、核验通过或判断是否合入。四份历史归档与默认表的 ID 和来源哈希吻合，不重复计数。

**最大的抽样风险是同一会话反复出现。** 一个会话贡献 1,918 行（80.1%）和 28,645 次调用。我们额外做了[切分诊断](audit/roboagentlab/cross-results.txt)，按行 ID 的 SHA-256 排序，留出约 20%。R&D 留出的 479 行中，有 450 行的同来源会话也出现在其余数据中。Policy 对应为 8/181。这是我们构造的诊断，两库只发布了 train。

按会话切分后仍需去重。R&D 中有 3 组共 48 行的消息全文跨不同非空会话 ID 完全相同。两库还有 7 个相同的「来源、会话」组合，涉及 Policy 11 行和 R&D 10 行。两库有 4 个按哈希命名的图像文件同名，行 ID、非空轮次 ID 与来源内容哈希没有交集。会话相同只提示可能相关，不能据此配出一次「执行失败 → 改代码 → 复测」的实验。

## 4　仿真平台最值得补的是哪一层

我的优先级是**先让一次开发改动能被第三方重测，再扩大自动试错规模**。如果只能先做一项，就让评测方能接收冻结产物，独立还原初态，输出逐例得失。这样 Agent 开发的技能、生成的任务、收集的数据才有一致的比较依据。

| 方向 | 原有能力可复用 | 增量需求 |
|---|---|---|
| Sim Infra | 仿真步进、重置、并行调度、物理状态读写 | 分支试演时固定资产、物理参数、随机性和任务计数器，显式记下可见真值和试演成本。把批任务续跑、会话恢复、物理恢复分开。 |
| SDG | 轨迹记录、成功筛选、训练格式导出 | 将每次决策关联到实际执行的动作区间。记录控制方、教师权限、停止原因和淘汰的失败轨迹。开发数据还要关联基线、补丁和训练产物。 |
| Evaluation | 成功判据、固定测试集、批量打分 | 开发与验收分离，核验初态与环境配置。分别记录自报、环境判定和用户目标，逐例报告新增成功、丢失成功和完整任务结果。 |

**下一项最有区分力的实验**是重测论文那次空记忆库修复。把原版、修复版交给同一独立评测器，在空库与已有有效记忆两种条件下使用相同的留出初态。一起看无效查询次数、有效记忆是否仍被利用、端到端耗时与任务成功。若只减少空查，就只能认定节省了调用开销。

---

**范围。** 截至 2026-12-22 23:11:54（UTC+8），定向核查[项目主页](https://roboagentlab.github.io/)、论文 v1、两个固定提交与两个 HF 快照。补回参考文献中 167 条库内引用，148 条按编号、19 条按完整题名定位，[页码](citations-checked.tsv)与编者对照分开。局部实验只验证快照和合成验收行为。没有重跑论文的模型、完整机器人任务或训练，也没有下载全部图片和视频。图像统计只检查引用和清单。脚本只发布汇总值，详见[复算说明](audit/roboagentlab/README.md)。
