# 机器人 Agent 练习后，怎样验证它真的进步了？

[English](evening.md)

12 月 22 日晚间增补，截止 20:40:29（UTC+8）。与[当天首轮收录](brief-zh.md)相比，新增 20 篇论文、11 项关联资料，更新 4 篇论文和 2 项资料。其中 Robota-SD 已在当天首轮收录，按同日规则合并。[本次清单](evening-intake.tsv) · [中英文评审](paper-reviews.tsv) · [复评记录](reassessments.tsv)

**最值得增加的是两种互补的评测。** 用固定留出集比较练习前后真实增加的能力。再针对冻结程序主动寻找它在什么条件下会失败。前者回答平均收益，后者揭示固定题库没有覆盖的错误。

## RUA-Arena 从 A 升到 S

[新版论文表 D.1](https://raw.githubusercontent.com/xwzhang221/rua-arena/42e5565ae62327be43706b46c65e5e6e03dbf797/website/static/paper/RUA-Arena.pdf#page=17)补齐了同一框架零练习的对照。新增的 546 次评测含开发条件。下表只取 GPT-6.3 Astra 的六个任务族，每族六个留出条件。标准考试每回合最多 35 条末端指令、720 秒。练习达到条件可以提前结束。[数据](https://github.com/xwzhang221/rua-arena/blob/42e5565ae62327be43706b46c65e5e6e03dbf797/results/ablations_table5.json) · [独立汇总](audit/evening-github.txt)

| 留出测试 | 单臂 / 18 | 双臂 / 18 | 总计 / 36 |
|---|---:|---:|---:|
| 无状态基线 | 4 | 0 | 4 |
| EmbodiedEvo，零练习 | 13 | 3 | 16 |
| EmbodiedEvo，最多练 6 次后冻结 | 11 | 11 | 22 |
| RPent，零练习 | 10 | 4 | 14 |
| RPent，最多练 6 次后冻结 | 14 | 9 | 23 |

从无状态基线直接比较到练习后，EmbodiedEvo 多完成 18 例。其中 12 例的净差在零练习时已经出现。同框架内，练习后单臂净少 2 例，双臂净多 8 例。允许测试时继续改写或重试的两个条件分别达到 28/36、29/36，要和冻结交付分列。

这些结果只覆盖 30 个任务族中的六个、一个模型、每条件一个布局。开发算力没有配平。把练习上限提高到 10 次时，EmbodiedEvo 为 19/36，不能据此选出最优练习次数，也不能证明学习方法本身已递归改进。

## RoboNemesis 首次定为 S

[RoboNemesis](https://arxiv.org/html/2612.35259v1#S5.T1)冻结程序，测试者读代码后在合法参数范围内改变初态。候选不能有物体重叠，目标也不能一开始就满足。发现失败后，用同一机器人、动力学和时限下的参考程序或独立求解者证明任务可以完成。

从表 I 分别按编程模型和框架汇总，两个分组都得到 490 个满分程序。其中 124 个经两名测试者搜索均未发现失败，**366 个至少出现一次经验证的失败**。每名测试者各搜五轮，每轮最多 60 个合法实例。[复算结果](audit/evening-tables.txt)

74.7% 是在上述搜索预算内暴露问题的程序比例。正常运行时每回合的失败率需要另测。失败实例换到其他编程模型写的满分程序上，论文报告的迁移率仅 10%。只积累一个通用困难集，可能遗漏新版程序特有的错误。

这项研究限于可读真值状态的仿真程序。与等成本随机采样比较、把失败再用于训练、视觉和真机验证都在[计划实验](https://arxiv.org/html/2612.35259v1#S6)里。S 的依据是它揭示了静态满分的盲区。

## 对仿真平台的增量

以下是根据论文提出的平台建议。原有场景、策略训练、渲染和批量执行都能继续用。

| 方向 | 哪个证据改变了判断 | 建议 |
|---|---|---|
| Sim Infra | [MoMaInf](https://arxiv.org/html/2612.35350v1#S3.F12) 用固定响应策略在一张 RTX 4090 D 上跑 64 个世界，仿真总吞吐为单世界的 10.16 倍。另一项测试从 64 增至 96，渲染帧率提高，单回合中位耗时也增加。 | 共享资产和模型权重时，隔离每个世界的时钟、交互历史和判分状态。把训练吞吐与一次开发试验要等多久分开测。 |
| Sim Infra | [Hidden Solver Dependencies](https://arxiv.org/html/2612.32182v1#S4.T2) 冻结 16 个抽屉程序，接口不变，只换逆解次目标。320 对运行从 265 次成功降至 152 次，逐例损失 126 次、挽回 13 次。 | 除场景版本外，保留开发与验收时的求解器配置、首次不同的回复和后续轨迹。其他求解器更改的影响较小，不能一概而论。 |
| SDG | [Datum](https://arxiv.org/html/2612.35146v1#S4.SS4.p6.1) 在 20 次 RL 更新后把开炉灶从 8/20 提高到 16/20。去掉全部旋钮示范，更新前后均为 0/20。 | 对始终没有成功样本的技能先比较补示范和增加探索。记录哪些状态有过第一次有效交互。此处仅验证了一种技能和固定预算。 |
| SDG | [PARIS](https://arxiv.org/html/2612.34830v1#S4.T1) 在训练中按需接管，只保留真正执行的动作前缀。四项真机插接各测 50 次，撤掉教师后成功 197/200，人工纠正和无纠正分别为 199/200 与 150/200。 | 同时保存请求纠正、接管、实际执行和交还的时刻。对交付策略另做无教师验收。 |
| Evaluation | [LiveRUA 表 10](https://arxiv.org/html/2612.34811v1#A1.T10) 的目标移动对照中，语义监测与二元停止转发相比从 45 到 65 次成功，共 120 对。八项未见任务中都成功 10/24，各有三次独有成功。 | 把中断、改令后完成和迁移分开验收。真机 90/90 只代表中断成功。 |

[MoMaInf 第四节](https://arxiv.org/html/2612.35350v1#S4)把程序造景、事件标注、并行训练和验收串在一起。根据跨任务失败自主决定下一轮造什么场景仍是提案。要测这一步的价值，可以固定训练预算，把失败驱动的造景和随机扩容放到独立任务上比较。

## 几处会影响解读的修订

- [StreamRUA v2 表 5B](https://arxiv.org/html/2612.26902v2#S4.T5) 的低思考档下，阻塞无监控、阻塞加监控和流式的改令到首次纠正运动分别为 8.09、1.17 和 1.26 秒。原先引用的 0.41 秒使用关闭思考档。该项保留 A。另见 [AsyncRUA 表 6](https://arxiv.org/html/2612.35234v1#A4.T6)，2,000 个配对起点上，异步执行回合均时从 11.47 降到 7.92 秒，同时有 12 次退步、9 次改善，计时排除了渲染与通信。
- [HINT v4](https://arxiv.org/html/2609.02653v4#S4.T5) 从 C 升 B。每个动作段重新定位与事件更新加追踪，在拼词上分别为 141.6 秒、1/10 和 87.5 秒、3/10。新对照有用，样本仍小。AtomHarness v2 的更名和成本说明没有改变原有接管消融，维持 C。
- [SIMON](https://arxiv.org/pdf/2612.35514v1#page=8) 真机茶罐任务空上下文 5/10，使用仿真经验与技能后 9/10。后者含一次人工判定通过。对照记录中的估计坐标不足以确认初态配对，现场还可以继续改代码。[逐例复算](audit/simon-results.txt)
- [Robota-SD](https://github.com/robota-ai/robota-sd/blob/75249af12c4cfaf60a6d7f49e49856586636f1c0/index.html#L301-L336) 把自复训的 PEAR Stage 1 从 18.95% 修为 17.53%。原始 PEAR 的 73.60% 和 Lite 的 72.73% 未变。Ultrafast-Embodied 网页仅改致谢，仍有 [453/500 和 447/500 的差异](runtime-zh.md)。
- [ShareRUA](audit/sharerua-results.txt) 的 444 条部分完成记录里有 37 条只有分数。另一组 10,480 条仿真成功候选中，6,240 条来自收集划分，不能直接用作独立验收。
- [ARC-AGI-3D 的 RUA SDK](https://github.com/Tulirous/ARC-AGI-3D/blob/ddd32f1e7bc39b398ee7247b9696855aa75cd640/docs/rua.md)作为代码补录。开发包有 48 回合，正式协议另跑 96 回合。页面沿用历史成绩。两者都要和论文的 24 对记忆迁移测试分开。

## 检索与复算范围

- 常规增量从 15:33 开始。筛选时间截止 20:40:29（UTC+8），各公开页面随后抓取。[arXiv 十个分类与九组请求](evening-arxiv-scope.tsv)去重后有 [598 条候选](evening-arxiv-screen.tsv)，含分类页交叉收录和既有条目。日期指首次提交或修订，新索引中的论文不一定在这五小时内首发。
- [520 个旧 arXiv 编号](evening-versions.tsv)逐一查最新版本。510 个版本一致，3 个更新进图，7 个此前已有版本差异。核对这七项的对应表格或正文后保留原取证版本，包含 R²SI 的 68.09 和 68.11 对照、COHERE 的原始结果。其余 7 篇旧报告不使用 arXiv 编号。
- [Awesome-RUA](evening-awesome-delta.tsv)从 251 增至 289 项。38 个增量中，14 个已有，19 个入库，另 5 个见[筛选说明](evening-screening.tsv)。另补读此前记下的 [OPAL](https://arxiv.org/pdf/2612.22083v1#page=9)。[项目与目录证据](evening-scope.tsv)
- [GitHub](evening-repo-scope.tsv)覆盖 316 个仓库地址和 9 个附加分支，21 个地址有[提交变化](evening-changed-repos.tsv)，另有 [1 条发布](evening-releases.tsv)。[50 次检索](evening-github-search.tsv)每次最多 100 项，去重 878 个仓库，8 次达到截断条件。4 个地址返回 404，2 个返回 409。[关键文件时间](evening-file-history.tsv)
- [Hugging Face](evening-hf-scope.tsv) 的 378 组查询得到 [24 个窗口内候选](evening-hf-screen.tsv)。[公开站点与博客](evening-social-scope.tsv)有独立记录。X API 返回 402，未覆盖完整时间线。代码、网页和数据沿用同一工作的主节点。
- 可在仓库根目录运行 [原文表格](audit/evening-tables.py)、[GitHub 数据](audit/evening-github.py)、[SIMON](audit/simon-audit.py)、[ShareRUA](audit/check-sharerua.py) 复算。表格复算需要 lxml，ShareRUA 复算需要 PyArrow。四项合计校验 33 份公开输入，未重跑模型或机器人。另有[补充源码](audit/evening-github-sources.tsv)、[SDK 与资产验收](audit/evening-extra-sources.tsv)、[双语综述](audit/tingde-inputs.tsv)的版本和哈希。
