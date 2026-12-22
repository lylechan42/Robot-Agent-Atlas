# 2026 年 12 月 22 日 · 让 Agent 改造仿真，下一轮能学得更好吗？

[English](brief.md)

**这轮研究分别验证了两个方向，还缺一次把两者连起来的对照。** Agent 可以改进造景程序。机器人也能从更多种仿真任务中学到可迁移的能力。要证明递归自我改进（RSI），还得检验 Agent 亲手改过的训练流程能否让下一轮学习更有效。

**[机器人实验平台专题](roboagentlab-zh.md)** 核对 RoboAgentLab 平台和两个数据集。后续代码已支持同状态试演和版本对照。我们跑了快照与验收实验，发现回归总分持平仍会丢掉旧成功。原文仍为 v1，本次因补充证据从 B/L2 升至 A/L3。

**[晚间增补](evening-zh.md)** 聚焦练习和独立验收。RoboNemesis 新入 S，RUA-Arena 从 A 升 S，HINT 从 C 升 B。另有 [MoMaInf](https://arxiv.org/html/2612.35350v1#S4) 将跨任务表现用于下一轮造景的设想，尚缺外循环效果对照。

同日另做了[推理提速专题](runtime-zh.md)，核对 Ultrafast-Embodied 的计时、数值误差和任务结果，补录 19 篇论文与 10 项资料。全日合计新增 70 篇论文，修订 11 篇，新增 37 项资料，更新 10 项资料。[本轮清单](mapping.tsv) · [中英文评级理由](paper-reviews.tsv) · [102 篇旧作复评](reassessments.tsv)

## 先读三篇

| 论文 | 改变了哪个判断 | 证据边界 |
|---|---|---|
| [PRIME](https://arxiv.org/html/2612.33800v1#S4.SS3.p2.1) · S | 固定 100 次 RL 更新，训练环境从 32 增至 128、512 个，27B 模型在未用于训练的 LIBERO 上成功率从 30.7% 升至 41.5%、56.5%，RoboCasa 上从 16.7% 升至 30.2%、33.3%。 | 编程 Agent 创建程序化环境，人审核任务和判据。训练剔除全成或全败的组，实际尝试总数未配平。两项测试都放宽了控制步数。 |
| [TSAF](https://arxiv.org/html/2612.32909v1#S5.T1) · S | 慢模型推理时暂停物理，执行时才推进。每项收集 20 条成功示范再扩到 1,000 条。PiPER 上三项动态任务各 20 次，直接控制均未成功，学生分别完成 15、13、9 次。 | 教师每次决策中位耗时 5.6 秒。部署时还替换背景，去掉这一步后接弹跳球降到 0/20。暂停条件适合采集示范，在线控制要另测。 |
| [Demo2Eval](https://arxiv.org/html/2612.33436v1#S4.T4) · S | 评测时保持物理推进，五项 YAM 任务上两种策略的仿真与真机成功率平均绝对误差从 11.44 降至 8.64 个百分点。 | 每格 30 次真机、每种仿真模式 100 次。十格中四格误差变大。两种策略在各任务内的排序仅投币一项纠正。 |

## 哪个环节还缺证据

**Agent for Simulation。** [VibeArena](https://arxiv.org/html/2612.32424v1#S4.F7.fig1) 把造景失败写回生成规则和检查顺序。冻结控制器，在 30 个留出请求上各测 10 个配对初态，开门取物从 40% 升到 53%，生成和加载失败也计入。它测到了环境改变后同一控制器的表现。没有训练第二代控制器。

**Simulation for Agent。** PRIME 增加环境种类并测了下游学习。[EmbodiedSmith](https://arxiv.org/html/2610.07969v1#S4.T4) 的补录给出反例。总示范量同为 20 小时，把一半固定布局换成随机布局后，π₀.₅ 在随机测试上从 7.2% 升至 40.2%，在简单测试上从 61.2% 降至 50.8%。只汇报平均数会漏掉原有能力的退步。

**RSI。** 按 [Who Improves the Robot?](https://arxiv.org/html/2610.18842v1#Thmdefinition2) 的严格判据，建议将同一版 Agent、相同历史经验和相同预算交给两套训练流程。一套固定原来的任务生成器，另一套使用 Agent 根据前轮失败自主修订的版本。两边都训练新策略，交给独立且冻结的测试集验收，并在后续多轮复测。记录新任务收益、旧任务损失、人工干预和总试错成本。[Grounded RSI](https://arxiv.org/html/2611.39595v2#S8.T5.2.8) 已经改过提案流程，但合并三次运行后通过数从 138/297 变成 214/297 的同时，不安全回合也从零增至两次，未通过预设条件。

## 对仿真平台的影响

| 方向 | 可以复用 | 需要补的能力与证据 |
|---|---|---|
| Sim Infra | 并行环境、随机化、保存状态与轨迹回放 | 分别控制物理时钟、会话和记忆的重置。记录其中哪些在恢复后延续。[Continual RUA](https://arxiv.org/html/2612.31068v1#S4.T2) 的八任务序列保持现场状态，[InfiniRUA](https://arxiv.org/html/2612.32891v1#S4.T1) 连续服务十小时但每项重置，两种测试测的是不同能力。 |
| SDG | 示范采集、扩增、蒸馏 | 追溯失败前缀、恢复分支和学生实际看见的信号。[AuroRUA](https://arxiv.org/html/2612.31345v1#S3.T3) 从失误前的快照重采样。[CodeMotion](https://arxiv.org/html/2612.32134v1#S5.SS2.p1.1) 在一次改版中同时改了切换信号和接触处理，学生在搬篮任务从 6/30 到 30/30。不能把增益全归给去掉停顿。 |
| Evaluation | 成功判据、场景种子与版本回归 | 记录谁能读档、谁能看真值、谁完成恢复后的剩余步骤。[TreeHarness](https://arxiv.org/html/2612.34417v1#S4.T1) 同一冻结策略在 1,500 个实例中，不读档搜索为 78.7%，开放读档为 90.6%，再开放真值验收为 99.6%。三种权限应分列。 |

**可独立检查的反例。** [Real2Sim Solver C17](https://github.com/SamdianJ/real2sim-solver/tree/9a0eea79b288871a1d543216a18c27771b70dc3c/evidence/C17) 禁用手指与杯子碰撞后，通用触碰与手套信号的 F1 仍为 0.970，两只杯子的搬运帧均归零。[篮球判分审计](https://github.com/oniani1/robot-success-audit/tree/8ea4998a70c662ad84290b3831125e6153621c85/basketball/paired-test/learning) 中，两组示范训练出的策略各测 500 次，原生得分为 475 和 476 次，实际穿圈为零和 475 次。两组都应保留目标特定的物理检查。[复算记录](audit/check-deltas.log)

## 评级变化

102 篇复评中，原有 S 18、A 35、B 29、C 20。六篇上调，96 篇维持。另有 70 篇第一次定级，其中 S 4、A 27、B 39。[每项增量影响了谁](impact.tsv) · [历次评级](rating-history.tsv)

| 工作 | 变化 | 依据 |
|---|---|---|
| [RoboAgentLab](roboagentlab-zh.md) | B → A | 试演、版本验收和两套交互记录支持核查平台边界。研发片段无法直接还原补丁与独立测试的关联。 |
| [RUA-Arena](evening-zh.md) | A → S | 新的 546 次消融评测补上同框架零练习。EmbodiedEvo 从 16/36 升至 22/36，单臂净少 2，双臂净多 8。 |
| [HINT v4](https://arxiv.org/html/2609.02653v4#S4.T5) | C → B | 新增语义重算频率与视觉跟踪对照。拼词的两种设置为 141.6 秒、1/10 和 87.5 秒、3/10。 |
| [Smoke Before Fire v2](https://arxiv.org/html/2612.24820v2#S4.T3) | A → S | v1 聚焦四项任务中触发报警的 66 例。v2 纳入 LIBERO-10 全部 200 个初态，统一 520 步。37 次接管挽回 12 例、损失 2 例，155/200 升至 165/200。等待模型期间暂停物理。相对 SAFE-MLP 的 3 点优势区间跨零。 |
| [FleetAlign v2](https://arxiv.org/html/2612.23083v2#S4.T2) | C → B | 物流主对照扩至 20 回合，另在五回合列出规划开销。失败程度下降伴随更多规划调用，累计延迟不能直接当成任务耗时。 |
| [SuperServo v2](https://arxiv.org/html/2612.28275v2#S5.T1) | C → B | 同时给出实际运动时间、含规划总时间和终态误差。四个加速案例各一次，尚不足以预测稳定成功率。 |

[RUABench v2](https://arxiv.org/html/2612.25287v2#S5.T2) 维持 S。RPent 下 GPT-6.3 Astra 相比 6.2 的子任务均分优势，暂停时为 23.14 分，实时为 0.61 分。两者实时整任务成功率分别为 1.64% 和 1.46%。这组数据区分了等待期间物理是否推进，无法证明所有模型在实时任务上的顺序。

全库现有 S 27、A 96、B 194、C 230。前三档分别超过建议上限 7、36、44 篇。RoboAgentLab 的可执行验收实验补足了概念综述没有覆盖的环节，保留在 A。晚间保留主动反例搜索和同框架零练习对照，两者分别衡量程序脆弱性与学习收益。版本回归、数据冷启动和接触预演也有独立对照。保留独立比较了环境规模、教师时钟、真机排序和接管净收益的 S 级工作。A/B 中的任务生成、复位、持续记忆、动作权限和安全归因仍有不同对照。推理专题中，开发过程、缓存恢复、输入截断、时钟与板卡的验证各有独立证据。在下次月度校准中，优先重读同一底座和相近任务的接口研究，合并可互相替代的阅读建议。

## 复算和待核事项

- [Demo2Eval 复算](audit/demo2eval.py) 使用表 IV 公布的百分比，另从每格 30 次真机反推整数。两种口径给出同样的 2.8 个百分点改善。十格合并的 Spearman 为 0.804 → 0.957，逐任务排序为 4/5 → 5/5。[逐格结果](audit/demo2eval.txt)
- [Smoke Before Fire 复算](audit/check_smoke.py) 输入 v2 的 arXiv HTML，按表 16 逐任务相加。配对得失 12 比 2，相对不接管的精确双侧检验 p=0.01294。这两项 L3 只指表格复核，均未重跑模型或仿真。[统计结果](audit/smoke.txt)
- [Robota-SD](https://robota-ai.github.io/robota-sd/) 将同一初态的师生表现用于训练。作者给出的 LIBERO 四套低推理档成功率从 13.3% 升至 46.3%。[公开曲线](https://github.com/robota-ai/robota-sd/tree/e76761d7418f8cea0e7d605806d00588dc84342e/assets/data) 可复核训练前后思考词元变化，不能独立复现整体分数，按关联资料收录。
- [Skydive-GripDeck](https://github.com/sfliucug-tech/Skydive-GripDeck/tree/4e94e931c6806bfc0042725e0bd8aaea682fbb3e) 的 84 对留出初态中，点击与按钮各有 74、70 次达到初始条件，延长半秒检查降至 64、60 次。[配对复算](audit/grip-audit.log)
- [XR-1 恢复](https://huggingface.co/spaces/mobile-agent/xr1-sim-failure-recovery/blob/9a7cb68188b2cf22be7613e153511050f2603140/index.html#L227) 从 11 个挑出的失败中交还策略 7 例，之后 6 例成功，其中四例只剩 1、8、21、33 步。[HexaShell](https://huggingface.co/datasets/jungwook2358/hexashell-gpt-1k-canonical-v3-2-sft/blob/759d349cbdde31d31b5e17bd893c9f3dec696d95/report/selection.csv) 的 1,000 个成功种子中有 170 个改写候选进入复验，98 个通过全部筛选，缺学生训练对照。[数据复算](audit/recheck-hf-local.txt)
- [代码复算脚本](audit/check-deltas.py) 和 [GripDeck 脚本](audit/grip-audit.py) 使用 17 个固定输入。[数据复算脚本](audit/recheck-hf.py) 另核对 39 个输入，需 PyArrow。输入版本与摘要见 [GitHub](audit/github-inputs.tsv) 和 [HF 等公开记录](audit/inputs-hf.tsv)，GripDeck 的两个摘要内置于脚本。

## 检索边界

- 23:11:54（UTC+8）截止的 [RoboAgentLab 定向复评](roboagentlab-zh.md)新增三项资料，回查九篇旧作，补录 167 条原文引用。核对两版代码与默认表的所有交互行，未重跑论文任务或下载全量媒体。见[固定输入与汇总复算](audit/roboagentlab/)。

[推理专题](runtime-zh.md)按新加坡时间 12 月 22 日 16:01 截止，向前追溯基线、公开代码和原始实验。[晚间检索](evening-zh.md)更新至 20:40:29。下列统计只描述首轮检索。

首轮增量窗口为新加坡时间 2026 年 12 月 21 日 11:15 至 22 日 15:33。arXiv API 于 15:34–15:36 读取，按提交和修订时间截断。服务器当时的分类页标注 12 月 21 日。首轮新入库包括 29 篇首版日期在 12 月 18–21 日的论文和两篇十月补录，首次入库时间与首发时间分开记录。

- 检索 [arXiv 十个分类和六组接口请求](arxiv-scope.tsv)，筛选后有 [516 条记录](arxiv-screen.tsv)，其中 90 条版本标识已见于上批检索。另核对 [Awesome-RUA](https://hushuguo.github.io/Awesome-RUA/)。[全日 81 篇新增或修订原文的版本及摘要值](evidence.tsv) 和 [本轮核实的引文定位](citations-checked.tsv) 可回查。未将仅更新致谢、链接或舍入数值的版本列成新成果。[AutoRSI](https://arxiv.org/abs/2612.34776) 的驾驶日志重排涉及候选数量变化，未给出机器人研发流程在匹配预算下的递归提升，本轮未收录。
- [GitHub 追踪](repo-scope.tsv) 覆盖 271 个地址和 9 个额外分支，53 个仓库有[提交变化](changed-repos.tsv)，另见 [7 条发布记录](releases.tsv)。3 个地址返回 404，2 个返回 409。[40 组检索](github-search.tsv) 每组最多 100 条，去重 1,178 个仓库，未逐行审计全部提交。
- [Hugging Face](hf-scope.tsv) 对模型、数据集和 Spaces 共发起 306 次查询，窗口内按类型和 ID 去重 [67 项](hf-screen.tsv)。两项 Hennmmo 索引、一个封存集和一个 401 模型仍待核，未按完整证据入库。[X 和站点检索](social-scope.tsv) 中 X API 返回 402，公开索引无法替代完整时间线。项目页和技术博客只按可追溯的版本或实验入库。
