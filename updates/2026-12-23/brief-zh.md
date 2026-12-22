# DeployBench 如何验收工业工单？

DeployBench 的 165 次公开试验中，9 次留下合格件，没有一次完成整张工单。按工件计分能看出不同系统的进度差异。推理时仿真暂停，因此还需要在时钟持续推进的条件下复测产能。

[English](brief.md) · 2026-12-23 · 工业评测 · [官网榜单](https://robotdeploybench.org/) · [评分协议](https://robotdeploybench.org/protocol.html) · [固定版代码](https://github.com/robotdeploybench/deploybench/tree/ec655214f80273fed32f7e6d9e24009c2787bba3) · [数据集](https://huggingface.co/collections/murobotics/deploybench-expert-dataset-v1-6b22dada06fe4207fd9f5344) · [复算说明](audit/README.md)

**同日增补 · [RoboRAS 和真实标定驱动的域随机化](roboras-zh.md)**。在两臂各 2 万次抽样的基础上，核对从标定、等效投影到仿真写入的链路。专题新增 9 篇论文、2 项代码，复评 12 篇旧作。两次专题合并后共新增 18 篇论文及报告、4 项关联资料，复评 23 篇旧作，均维持原级。

**DeployBench 最有用的设计，是把验收从「做过一个动作」推进到「工单结束时，还有多少件合格」。** 这让我们在所有系统整单成功率都为零时，仍然能比较它们完成了多少，区分掉件、停滞和不可恢复的失败。要估计真实班次产能，还需要把推理时间、来料节拍、复位和人工接管算进去。

本次收录为 **A/L3，项目技术报告**。直接核了评分实现和逐回合公开结果。部分计分逻辑另做了独立实验。每任务只测三个公开种子，模拟器在推理时暂停，不足以用榜单选生产线上的模型。没有给 S。

推荐先读三项。看[DeployBench 的计分器](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/evaluation/protocol.py#L21-L124)理解合格件如何保留。看 [RoboClock 表 5](https://arxiv.org/html/2611.32233v1#S5.T5)理解推理耗时如何进入物理过程。再看 [RoboDeploy-0](https://www.midcentury.xyz/blog/robodeploy-0#comparing-llm-agents-across-environments)判断这些改动在什么工位上更接近真机。

## 1　官网的 9.3%、0% 和 0.914% 分别在说什么

[165 条公开结果](https://robotdeploybench.org/#replay)覆盖 11 套系统、5 种工单、3 个配对种子（0、1、3），每格一次。另有 15 次共享脚本专家参考。校准用种子 8、9，不进榜。下表由网页内嵌的 `trials` 逐条计算，没有根据榜单的舍入值反推。

| 系统 | 装箱合格件（种子 0 / 1 / 3） | 螺丝合格件（种子 0 / 1 / 3） | 五任务平均完成度 | 完整工单 |
|---|---|---|---:|---:|
| Gemini 4 Neon | 5 / 6 / 3 | 0 / 0 / 2 | 9.26% | 0/15 |
| GPT-6.3 Astra | 6 / 4 / 2 | 0 / 1 / 0 | 7.41% | 0/15 |
| Opus 5.5 | 0 / 0 / 0 | 0 / 0 / 1 | 0.74% | 0/15 |
| 其余 8 套系统 | 全零 | 全零 | 各 0% | 合计 0/120 |

其余三种工单没有一件最终合格。只有 **9/165** 个回合取得非零产出。[逐格数据](audit/deploybench-cells.tsv) · [完整复算](audit/deploybench-results.txt)

- **平均完成度 CR** 是官网主榜。每回合算最终合格件占工单目标的比例，先对种子平均，再对任务等权平均。Neon 的装箱占 14/36，螺丝占 2/27，其他三项为零，五项平均为 9.26%。只看种子 0 则 Astra 10.00%，Neon 8.33%，顺序相反。
- **整单成功率 TSR** 还要求全部通过验收。最后一件是否放稳、松手后能否保持都可能影响结果。本次 165 次全部失败。
- **相对专家生产率 NT** 决定[代码里的技术排名](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/evaluation/export.py#L20-L103)。每回合先算每分钟合格件数。完成工单用实际完成时间，未完成一律按完整时限计算。每个任务以模型三次的平均产率除以对应专家三次的平均产率，最后五项等权，专家记为 100。

[作者公布](https://robotdeploybench.org/protocol.html#scoring) Neon 和 Astra 分别达到专家产率的 **0.914% 和 0.735%**。本轮所有工单都失败，故每项的计分时长固定为专家用时中位数的十倍。在这种条件下，同一任务内多快拿到这几件，并不会改变产率分数。只看 NT 也分不出同样交付五件的两个失败系统谁更早完成第五件。

**独立复算的边界。** 网页有模型最终件数、耗时、时限与停止原因，缺少完整的当批专家计分记录。用[源码中制定时限的 15 个专家时长](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/evaluation/design.py#L79-L96)代替当批参考，算得 0.9143% 和 0.7348%，与网页显示精度一致。源码明确区分这两组参考，因此这里只确认数值相容。

## 2　评测器实际检查了什么

[五种工单](https://robotdeploybench.org/protocol.html#orders)都使用 MuJoCo 中的双臂 YAM，20 Hz 控制。下表以实际受理条件为准。参考用时是有权看真值的脚本专家在三个起点的中位数。

| 工单 | 关键物理条件 | 参考用时 | 33 次中的非零回合 |
|---|---|---:|---:|
| 洋蓟上料 10 个 | 经过出口时，同一颗须茎朝下、对中、接触对应漏斗，并已松手 0.25 秒 | 95.75 s | 0 |
| 单层装箱 12 件 | 放平、长边对齐，角度偏差均不超过 12°，脱离接触 0.5 秒，整箱再稳定 2 秒 | 46.30 s | 6 |
| 按长度分拣 9 颗螺丝 | 进正确分格，脱离接触且速度低于 30 mm/s 达 0.3 秒 | 69.15 s | 3 |
| 10 根凸轮轴上输送带 | 每侧 5 根，过线时由托架两端支撑，检查位置、朝向与松手 | 101.10 s | 0 |
| 带夹具折 1 个盒子 | 检查锁壁、插舌、折角和离开夹具后的保持。局部折痕只作诊断 | 32.55 s | 0 |

**接受、保留和撤销。** 装箱或分拣时，后续动作把物品带出合格区域会丢分。过线型任务在规定事件上验收，并限制同一物品重复得分。[工单代码](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/evaluation/orders.py#L96-L137)读取每个任务自己的物理状态。装箱模式还会将[补货、返工和掉落回收](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/evaluation/orders.py#L47-L54)推迟到时限以外。

**停止的原因比平均时长更有解释力。** 142 次长时间没有刷新最好进度，15 次出现不可恢复失败（全在折盒），5 次连续 30 秒没有有效动作或进展，3 次耗尽总时限。空挥可以躲开短时静止检测，却无法推迟进度超时。必要的机器等待可以暂停两种停滞计时，总时限照常推进。有效物理失败记零或保留部分分，技术异常按[单独规则](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/evaluation/PROTOCOL.md#recovery-and-retries)处理。

### 我们直接运行了上游监测器

向固定版本的 `OrderMonitor` 输入合成的装箱状态。第一秒装入一件，手臂保持运动。进度窗口为 3 × 46.3 秒，总时限为 10 × 46.3 秒。

| 第一次得分后发生什么 | 实际停止 | 最终件数 | 计分用时 |
|---|---:|---:|---:|
| 一直保住一件 | 139.9 s | 1 | 463 s |
| 第 10 秒掉出 | 139.9 s | 0 | 463 s |
| 掉出后第 20 秒补回一件 | 139.9 s | 1 | 463 s |
| 第 30 秒达到两件 | 168.9 s | 2 | 463 s |

恢复可以挽回产出，只有合格件数超过历史最高值，进度窗口才会重置。我们还将 165 条公开终值传入原版 `outcome()`，核对完成度、计分时长和单位时间产出。全部一致。[测试脚本](audit/deploybench-monitor.py)和[结果](audit/deploybench-monitor.txt)只验证了计时和计分逻辑，没有重跑视觉模型、接触判据或原始机器人轨迹。

### 哪些条件限制了横向比较

1. **权限和接口。** [五个语言模型](https://robotdeploybench.org/protocol.html#prompts)每 40 个控制步决策一次，可用工具、工位信号和前两轮文字历史。Dream-1 与五个本地策略走各自的动作接口。四个 YAM 适配版来自社区，其中 LingBot 训练尚未结束。比较对象是整套系统。
2. **时钟。** 推理和网络等待时物理暂停。网页成本按实际仿真时长折算，分母又不同于 NT 的计分时长。模型每小时 API 成本无法直接推算工厂每件成本。
3. **开发与验收。** 这批公开种子参与过专家调试。项目组看过 Astra 的上料行为后修改判据，重跑了该项三个种子，保留其他任务兼容的结果。另有 Neon 和 Grok 各三次因技术中断从头重启。[公开说明](https://robotdeploybench.org/protocol.html#scope)将榜单定性为探索性结果。
4. **物理保真度。** [装箱场景](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/tasks/box_packing/README.md#L3-L25)有视频依据，也含估算的尺寸。[螺丝工位](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/tasks/screw_sorting/README.md#L24-L34)标明了推测的转移方向。复现一个工位的外观与证明其节拍、接触和判分能预测真机是两项工作。

## 3　30 小时专家数据能怎么用

[Expert Dataset v1](https://huggingface.co/collections/murobotics/deploybench-expert-dataset-v1-6b22dada06fe4207fd9f5344) 是脚本专家为学习提供的 LeRobot v3 训练集，使用 CC BY 4.0。榜单的 165 次模型尝试、当批 15 次专家参考、这里的 1,435 个训练回合各有不同用途。训练数据保留失败与恢复，不能把回合数当成成功示范数。

| 训练配置（链接指向固定版本） | 回合 | 控制步 | 单回合时长中位数 |
|---|---:|---:|---:|
| [洋蓟上料](https://huggingface.co/datasets/Autobrik/deploybench-artichoke-loading/tree/5dbd788b5f039d3c285757bc0d0bc30f785594a2) | 191 | 542,686 | 95.8 s |
| [折盒，无夹具](https://huggingface.co/datasets/Autobrik/deploybench-box-folding/tree/ac30bbfc5edafb80d9115894e09264931842d364) | 389 | 540,182 | 46.4 s |
| [折盒，有夹具](https://huggingface.co/datasets/Autobrik/deploybench-box-folding-jig/tree/20207bdbf89fa61fae6013ebd396b4274c135a4c) | 517 | 540,408 | 33.7 s |
| [装箱](https://huggingface.co/datasets/Autobrik/deploybench-box-packing/tree/d727921e986de33589568ed8a00610dd8984a5e7) | 91 | 544,609 | 189.9 s |
| [凸轮轴上料](https://huggingface.co/datasets/Autobrik/deploybench-camshaft-tending/tree/157358936b8e70b107024d8d0f128b456be9710a) | 100 | 540,000 | 180.0 s |
| [螺丝分拣](https://huggingface.co/datasets/Autobrik/deploybench-screw-sorting/tree/54f9bf261f403920abfadf13ea6a2bfed8cb486b) | 147 | 540,355 | 114.9 s |
| **合计** | **1,435** | **3,248,240** | **总时长 30.08 小时** |

我们检查了全部回合的元数据边界。每种配置抽首、中、末三个回合，共 59,537 步。另解码每种配置第一个回合的俯视和双腕视频，共 18 条、59,313 帧，检查时间戳与长度。[输入版本](audit/expert-inputs.tsv) · [复算结果](audit/expert-results.txt)

**训练前有四件事要对齐。**

- **抽样单位。** 每种配置约 5 小时。折盒有两种配置，占 906/1,435 个回合（63.1%），按控制步只占 33.3%。榜单把带夹具折盒作为五项之一，权重 20%。若希望训练覆盖工单，先分任务和夹具，再在组内抽轨迹。
- **动作接口。** 训练数据是 30 Hz、三路 320 × 240 RGB、14 维关节与夹爪状态、16 维双腕末端目标。每只手为 XYZ、WXYZ 四元数与夹爪指令。接入 20 Hz 工单时，需要核对坐标系、插值、控制器和接触时刻。用这些示范训练应单列成绩，不能沿用零样本榜单。
- **工单定义。** [原生装箱](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/tasks/box_packing/README.md#L3-L8)是 48 件，[原生螺丝分拣](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/tasks/screw_sorting/README.md#L3-L5)是 15 件。榜单分别为 12 件、9 件。三个装箱样本里每侧各有 24 次夹爪指令由非正变正，符合原生批量节奏。[这个计数](audit/expert-packing.txt)不能证明抓取成功。训练装箱中位时长 189.9 秒也不能和计分专家的 46.3 秒直接比。
- **验收证据。** 数据卡给出种子从 100 递增。公开训练表缺少逐回合的验收、终止原因和恢复记录。六张卡标注的采集提交 `7a8be939` 本次未能从公开仓库取回。当前[采集器](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/demonstrations/rollout.py#L73-L96)按任务使用事件或回合做分母，[核验程序](https://github.com/robotdeploybench/deploybench/blob/ec655214f80273fed32f7e6d9e24009c2787bba3/deploybench/demonstrations/verify.py#L36-L85)还会读额外的事件和特权状态文件。不能从公开训练帧复原全部计分结果，也不能认定当前程序就是当时的生成版本。

## 4　另外八项工作补上了哪些证据

| 研究 | 等级 | 对工单评测的补充 |
|---|---|---|
| [RoboClock](https://arxiv.org/html/2611.32233v1#S5.T5) | A | 60 个简单任务各 10 个种子，GPT-6 Astra 工具 Agent 的物理成功率为 22.8%，加时间要求后 19.0%，再计入推理延迟为 3.0%。17 个吞吐类任务在后两种条件下都没有整项达标。 |
| [RoboDeploy-0](https://www.midcentury.xyz/blog/robodeploy-0#comparing-llm-agents-across-environments) | A | 让同一批系统在真机、暂停仿真和连续仿真里执行，检验用仿真选型会选错哪些工位。 |
| [LIBERO-Industry](https://arxiv.org/html/2610.16782v2#S4.SS2.p1.1) | A | 36 个工况各 10 次，五种策略均未完成整单。π₀.₅ 的终态槽位有效率 12.5%，初始已有 12.31%。另算目标工件转移率仅 0.4%。必须逐件区分原有库存、新增与丢失。 |
| [LIBERO-Belt](https://arxiv.org/html/2612.25945v1#A7.T1) | B | 固定 320 ms 延迟，动作块从 10 步变为 25 步，保持末动作的步数占比从 73.4% 降到零，成功率从 31.9% 升到 77.5%。需要记录等待下一段动作时控制器做了什么。 |
| [SWEEP-Bench](https://arxiv.org/html/2611.30637v1#S4.SS2.SSS0.Px1.p3.1) | B | 80 项任务、13 档传送带速度，8 个模型中 6 个在中间速度最好。推理时暂停仿真，单改来料速度也能暴露问题。 |
| [PhAIL · Time to success](https://arxiv.org/html/2605.29710v1#S5.SS3) | B | 599 个真机策略回合与 396 个人工遥操作回合。按相对人工吞吐与先于人工完成的概率，ACT 分别排第三、第一。库里已有的 [PhAIL 调度研究](https://arxiv.org/html/2612.16633v1#S3.F3)另答如何分配有限测试时间。 |
| [RoboBuilder](https://arxiv.org/html/2611.41336v2#S4.T3) | B | 15 个长程装配中，7 个完成全部连接，只有 1 个所有部件都在 10 mm 公差内。[表 3 逐行复算](audit/robobuilder-table.txt)得 12 个达标部件，正文和合计行写 11，保留分歧。 |
| [Bleu Robotics · Novares](https://bleu-robotics.com/blog/novares-packing-1-hour-trial#results-of-a-1-hour-trial) | B | 65 分钟真机产线上，抓取 207/213 次成功，6 次失手有 5 次来得及重试，最终装入 206/207 件。按独立同分布二项假设，[双侧 95% 区间](audit/novares-results.txt)为 97.34%–99.99%。一次高良率尚不足以保证长期超过 99%。 |

### 最值得交叉验证的结论

**连续推进物理，平均更接近真机，但选型仍要看具体工位。** RoboDeploy-0 列出 20 个系统、计划 3,000 次试验。我们只对照三张表都有结果的 8 个语言模型 Agent × 5 个任务。未评分硬件结果沿用作者的零分处理。每格有效试次数未公布，不能把计划数当完成数。

| 根据[公开表格独立复算](audit/robodeploy-results.txt) | 暂停物理 | 连续物理 |
|---|---:|---:|
| 仿真任务均分（真机 18.75%） | 25.75% | 22.00% |
| 仿真均分减真机均分 | +7.00 个百分点 | +3.25 个百分点 |
| 40 格绝对误差的平均值 | 22.50 个百分点 | 20.25 个百分点 |
| 八个模型五任务均分与真机排名的 Spearman 相关 | 0.776 | 0.896 |

40 格中只有 **4 格更接近、34 格不变、2 格更远**。Fable 5.2 在转盘上真机 100%，暂停仿真 30%，连续仿真 0%。这与 [Demo2Eval](https://arxiv.org/html/2612.33436v1#S4.T4) 的观察相容，后者十格中也有四格在异步时误差增大。不同任务和模型的误差不能混成一个数字。

## 5　对仿真平台的建议

**优先把一次运行记录成可重新验收的工单。** 重放时应能回答第几件何时首次合格、后来是否失效、重试是否赶上最后窗口。这样，同一个回合既能查 Agent 的决策，也能复查验收规则。

| 平台 | 可以复用 | 值得补的能力 |
|---|---|---|
| Evaluation / Arena | 现有场景、固定起点、任务判据和回归测试 | 工件 ID 与验收事件，区分已在位、新增、撤销、重试和人工接管。分别报整单、最终合格件、实际占用时间、受罚计分时间。 |
| Sim Infra | 物理步进、状态保存、并行运行 | 将库存、节拍、传送带相位、验收计时器纳入初态。按协议切换暂停、补走实测延迟、连续推进。为接触阈值和工位尺寸注明观测来源及真机校准范围。 |
| SDG / GenManip | 示范采集、视觉和动作导出 | 给每段示范附工单版本、控制器、可用真值、物件事件、失败及恢复区间。分开训练用例、开发用例和评测方留出用例。 |

**建议先做一项可证伪的验证。** 固定工具接口、模型版本、零件和初态，换两种推理时钟，另在留出真机工位做对照。RUA 比较有效抓取与最终产出的差距。RDA 可以在开发种子上改控制程序，但提交后冻结程序和验收规则。只有当新版本在未见来料上交付更多合格件，且没有靠额外人工复位或延长时限，才算工单能力提高。以上是实验建议，尚未执行。

## 收录与查漏范围

截止 2026-12-23 00:38:42（UTC+8）。本节仅统计工业工单专题，补录 6 篇 arXiv 论文、2 份项目技术报告、1 份作者 PDF，另收评分代码和专家数据集。RoboClock 复用原有代码节点。没有把早期工作算成今日首发。新增 4 项 A、5 项 B，无原文修订。[变更清单](mapping.tsv) · [主来源与版本](evidence.tsv) · [引用定位](citations-checked.tsv)

- [20 组文献检索](deploybench-peer-scope.tsv)筛出 [42 个编号](deploybench-peer-screen.tsv)，调取其中 11 份全文。LABIT 经人工纠正后续测，更适合诊断组件，保留在线索表。另查官网及[九组 GitHub、十三组 Hugging Face 检索](projects-search.tsv)，结果受索引、关键词和单次返回上限影响。[项目筛选](projects-screen.tsv)中的 G1 Factory 有[九项单任务示范](audit/g1-collection.tsv)，未见连续工单对照，未单独加节点。
- [工业专题涉及的 13 篇旧作复评](reassessments.tsv)全部维持原级。[逐项触发理由](impact.tsv)与[原文抽查](peer-evidence.tsv)可回查。RUABench 保留同框架计时对照，Demo2Eval 提供有实际试次分母的真机对照，RoboAgentLab 验的是研发版本。三者都没有被新榜单替代。
- 全库 565 篇论文及报告、200 项关联资料。S 27、A 105、B 203、C 230。前三档高于建议上限 7、45、53 项。工业专题四个 A 各自回答最终产出、计时、真机一致性和初始库存问题。五个 B 保留动作供给、速度分布、计时口径、装配公差和工厂重试的独立证据。

[标定专题](roboras-zh.md)的五项 A 分别提供几何联合分布、软体轨迹辨识、跨样本物性差异、跨引擎校准和精细操作反例。四项 B 保留主动辨识、残差建模、参数提案和手工设定范围的独立对照。全日新增 A 9 项、B 9 项，无旧论文修订。
