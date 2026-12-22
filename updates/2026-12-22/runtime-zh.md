# 推理快了，机器人能更早改动作吗？

[English](runtime.md)

**Ultrafast-Embodied 最有价值的地方，是能把同一段等待拆开看。** 在 Lento 上，每个动作间隔里 Planner 平均省下约 636 ms，两个动作之间的总等待省下约 816 ms。机械臂运动时间还在计时范围之外。对仿真平台最有用的验收，是看新指令赶上了哪些原本会错过的动作，以及哪些原本能完成的任务反而失败了。

[打开中文图谱](../../research-graph-zh.html) 后切到全库，搜 `Ultrafast-Embodied`。它是与 Lento 关联的第三方代码项目，另有到 FlashRT 基线的直接连线。默认 S/A 视图可先读 [VLALagBench](https://arxiv.org/html/2611.03103v2#S4.SS3.p4.1)、[WAMJET](https://arxiv.org/html/2610.03797v3#S5.T2) 和 [Anydev-Auto](https://arxiv.org/html/2612.10445v2#S4.F3)。

## 一套系统，三个分母

[作者的计时说明](https://github.com/ultrafast-embodied/ultrafast-embodied/blob/582229304b28c576f6187780c3dbcff95a3f6b34/RUA/Lento-1.0/benchmarks/README.md#2-timing)给出 Lento 1.0 的比较条件。两端都用 8 张 A800 80 GB、BF16、TP8、双相机和异步 Observer，在 LIBERO-10 每项各跑 5 个配对起点，共 100 回合。下表从项目页与仓库分别复算。[计算过程](audit/ultrafast-audit.py) · [11 份固定输入](audit/ultrafast-inputs.tsv) · [输出](audit/ultrafast-results.txt)

| 计时范围 | 官方 vLLM → Ultrafast | 怎么读 |
|---|---|---|
| 每个间隔中的 Planner prefill + decode | 884.9 → 248.4 ms，**3.56×** | [网页分项均值](https://github.com/ultrafast-embodied/ultrafast-embodied.github.io/blob/c75cf0ad799874f5db5228f52993cf95062ed921/index.html#L5047-L5096)相加。Preview 趁等待 Observer 时提前算前缀，正式请求要做的工作变少。不能把收益都归给算子。 |
| 上一段运动最后一次 step 返回至下一段第一次 step 调用 | 1594.5 → 778.1 ms，**2.05×** | 含相机采集，排除运动。[各任务均值按间隔数加权](https://github.com/ultrafast-embodied/ultrafast-embodied/blob/582229304b28c576f6187780c3dbcff95a3f6b34/RUA/Lento-1.0/benchmarks/results/a800/action_gaps.csv)，两端分别为 2,202、1,985 个间隔。起点配对，间隔数量不同。 |
| 另一组 step-v1 归档 | 前五次重规划 1769.1 → 731.2 ms，**2.42×**。完整回合平均 107.36 → 60.31 s，**1.78×** | [任务 0、seed 0 的三对运行](https://github.com/ultrafast-embodied/ultrafast-embodied/tree/582229304b28c576f6187780c3dbcff95a3f6b34/RUA/Lento-1.0/benchmarks/results/a800/step-v1)，六次都成功。不能外推到 100 回合。 |

网页另报[按正式 Planner 请求统计的解码时间](https://github.com/ultrafast-embodied/ultrafast-embodied.github.io/blob/c75cf0ad799874f5db5228f52993cf95062ed921/index.html#L2756-L2761)为 602.91 → 172.45 ms，即 3.50×。全量动作间隔 P90 为 2591.9 → 1173.0 ms，来自网页汇总。缺少 100 回合的完整逐间隔原始记录，无法独立重建尾部和配对得失。

[Lento 原文表 6](https://arxiv.org/html/2612.18627v2#S5.T6)在 Franka 真机上比较开关运动中监测与中断，两组都使用 RUAInfer。含网络的单动作中位延迟从 2.03 降至 1.74 秒，整回合平均从 88.3 降至 78.9 秒，均成功 8/10。这个对照回答监测有没有帮助，不能用来预测更换引擎的真机收益。

## GR00T 的三种验收各自说明什么

- **测速。** RTX 5090、GR00T N1.7、两张 256² 图、四步去噪。从 CPU 已有输入到 CPU 收到解码动作，[适配过的 FlashRT NVFP4](https://github.com/ultrafast-embodied/ultrafast-embodied/blob/582229304b28c576f6187780c3dbcff95a3f6b34/VLA/GR00T-N1.7/RTX-5090/baselines/flashrt/THIRD_PARTY.md) 和优化版分别为 11.6412、4.7207 ms（2.47×）。GPU 模型部分为 7.8968、4.6281 ms（1.71×）。[README 的计时协议](https://github.com/ultrafast-embodied/ultrafast-embodied/blob/582229304b28c576f6187780c3dbcff95a3f6b34/docs/benchmark.md#1-vla)对 149、155 两种长度等权，各取三个进程 P50 的中位数，单进程预热 30 次、计时 200 次。
- **动作误差。** [与 BF16 Eager 的留帧检查](https://github.com/ultrafast-embodied/ultrafast-embodied/blob/582229304b28c576f6187780c3dbcff95a3f6b34/docs/correctness.md)要求相对误差 ≤ 0.05、最大绝对误差 ≤ 0.10、RMSE ≤ 0.025。复算 15/20 帧同时满足，整项未通过。无法据此宣称无损，也无法从五帧误差推出五次任务失败。
- **任务结果。** [仓库逐例文件](https://github.com/ultrafast-embodied/ultrafast-embodied/blob/582229304b28c576f6187780c3dbcff95a3f6b34/VLA/GR00T-N1.7/docs/results/5090/libero10.json)为 447/500。[项目页](https://github.com/ultrafast-embodied/ultrafast-embodied.github.io/blob/c75cf0ad799874f5db5228f52993cf95062ed921/index.html#L2594)写优化版 453/500，FlashRT 450/500。未找到能把两处结果对齐到同一批运行的记录，不能从两处各取一个数作差。

另把仓库 4090 和 5090 的优化版按任务、回合编号、seed 对齐。模型与 LIBERO 版本相同，上限 520 步，每 8 步重规划。总成功数仅从 448 变成 447，**31 次由失败转成功，32 次由成功转失败**。硬件和实现同时改变，编号相同也不能保证随机噪声和物理轨迹完全相同。这组数据说明为什么回归报告应列出两种变化。更直接的同题证据来自 [SmolVLA 的独立配对集](https://arxiv.org/html/2609.14146v2#S3.T5)，LIBERO-Object 的 300 个短指令回合上 PyTorch 与宽度 16 的 ONNX 成功 220、222 次，逐例有 36 次改善、34 次退步。[复算](audit/smolvla-audit.txt)

## 哪些工作补上了缺口

| 需要隔离的因素 | 直接证据 | 能支持的判断 |
|---|---|---|
| 刷新频率与等待 | [VLALagBench](https://arxiv.org/html/2611.03103v2#S4.SS3.p4.1) 固定 π₀.₅，盘子以 0.125 m/s 移动。零延迟每五步更新成功 103/200，有 50 ms 延迟每步更新为 140/200。 | 更频繁的观测能抵消一部分等待。两个条件同时改变，不能推出增加延迟有益。 |
| 精度与真实运行速度 | 同卡 RTX PRO 4500 上 FlashRT 的 BF16 换为 NVFP4，模型中位数 38.0 → 20.8 ms。暂停物理时成功 1768 → 1637 / 2400。两端同加 100 或 200 ms 时为 3066 → 3008 / 4800。[汇总复算](audit/clock-results.txt) | 两套对照都压住了时间差。前者差 −5.46 个百分点，后者差 −1.21 点、论文区间跨零。还要让两端按各自真实耗时推进物理才能衡量净收益。 |
| 队列与预算 | [LIBERO-Dynamic](https://arxiv.org/html/2610.24579v1#S4.SS2.p3.1) 固定 147 ms，K 从 6 到 16 都不断供，成功率由 48.4% 降至 39.3%。[RUAInfer](https://github.com/RLinf/RUAInfer/tree/9ce3a5c019e31e929b23b445cf0327cb09f309a6/benchmarks/results/e2e) 同一批 120 回合按 600、1000、2000 步分别成功 9、19、37 次。 | 断供消失后仍可能执行旧动作。RUAInfer 只取 L1、轨迹 00。另组低速三种子 Lento 59/120、PEAR 44/120，同时换了模型与系统。 |
| 预测与检查 | [SR-VLA](https://arxiv.org/html/2611.22356v2#S4.SS3.p1.1) 在动作段交界处只预测需等 2.74 ms，成功率 87.3%。加观测检查和缓存修补后等 47.95 ms，成功率 96.9%。 | 更短的等待可能来自少做一次检查。应保留扰动后的恢复测例。 |
| 引擎与整轮吞吐 | [EmbodiInfer](https://github.com/BUAA-CI-LAB/EmbodiInfer/blob/3de90b810a0c1ae1b84ea9e8d3a726f8073c490f/docs/en/benchmark.md) 在 H200 上把批量八的去噪从 44.5 降到 23.5 ms。另测四张 H200、八个环境的 LIBERO PPO，整轮中位数 14.7 → 14.5 秒，作者认为在噪声内。 | 开发 Agent 要同时测仿真步进、CPU 和传输。单段提速未必增加每小时可完成的实验数。 |

## Coding Agent 做了哪一段研发

[Ultrafast 项目页](https://github.com/ultrafast-embodied/ultrafast-embodied.github.io/blob/c75cf0ad799874f5db5228f52993cf95062ed921/index.html#L3420-L3435)把 4090 标为全自动、6–12 小时，把 5090 标为有人参与。[开发时间线](https://github.com/ultrafast-embodied/ultrafast-embodied.github.io/blob/c75cf0ad799874f5db5228f52993cf95062ed921/index.html#L3649-L3667)写了局部融合、人工复查、模型交接与后续调优。公开仓库在核查时只看到一次初始提交。它能支持“Agent 参与了推理栈开发”，不足以核实任意模型都能在一两天内自动交付。

[WAMJET 表 II](https://arxiv.org/html/2610.03797v3#S5.T2)更接近检验开发框架本身。H100 上 LingBot-VA 热推理从原始 5323.6 ms 降至 534.9 ms，约 9.95×。同一 GPT-6-astra 独立优化已到 966.7 ms，指导相对这个基线的收益约 **1.81×**。逐格研发成本未披露。[代码](https://github.com/liulixinkerry/WAMJET/tree/673018c91f9fce81a22aa80a4ea7c92d6c734d00)检查缓存重复输入和配对得失，未公开该表全部回合。

[Anydev-Auto 图 3](https://arxiv.org/html/2612.10445v2#S4.F3)固定起始 FlashRT、Claude Code 和 Opus 5.5。Thor 上 LingBot-VA 无指导、早期规则、改进后规则分别为 2976.67、2588.36、1313.80 ms。另一次融合少发 4,320 个内核，整模型却慢了 257 ms。测速用的指导由工程师迭代 19 版。Agent 自改验收规则的证据止于 8 例离线回放，纠正两个漏判、保留六个正确判断，仍有人审核。要验证自演化，还需要在独立验收下证明改过的方法让下一轮开发也受益。

## 对仿真平台的增量判断

已有场景、重置、传感器、训练和评测可以复用。更多并行回合增加的是用量。值得单独建设的是**让开发 Agent 可以反复修改运行时，又能独立判断这些修改有没有改善机器人行为**。

1. **Sim Infra 保留两种可比的时间条件。** 固定模型、硬件、起点和扰动。精度与后端分开切换。先固定仿真延迟换后端，测输入、精度和状态差异。再按各自实测延迟让物理连续推进，测实际收益。从相机采集、所用帧、推理、下发一直记录到动作生效与结束。分支重放还要保存推理缓存、队列和在途请求。[FlashRT 的恢复测试](https://arxiv.org/html/2610.24349v2#S4.T6)仅覆盖兼容状态。
2. **Evaluation 独立验收。** 分开报告 P50、P90、P99、指令过期、取消至实际停下的时间、恢复、任务耗时和成功率。锁定留出起点，报告改善与退步各多少。开发侧另记每个候选的数值检查、真实总耗时、人工介入和废弃尝试。
3. **SDG 留下发生分歧的片段。** 回收同一初态下只有一个版本成功的轨迹，保留原始帧、时间、动作和判据。先区分输入截断、时序和任务失败，再决定哪些片段适合训练。最终验收集单独保留。这是平台建议，本批未验证它能增加训练收益。

## 收录与复评

截至 2026-12-22 16:01（UTC+8）定向补查。[19 篇论文及 10 项资料](mapping.tsv)写入当天批次，论文均为早期补录，7 A、12 B。A 中两篇测开发过程，另五篇分别验证动态队列、运行状态、输入截断、观测时效和硬件在环。B 保留不同的计时边界、平台和失败条件。涉及 16 篇旧作，11 篇当天已复评，5 篇新进入复评。专项未新增调级。[逐篇理由](reassessments.tsv)

已有的 [Fast-RUA](https://arxiv.org/html/2612.06021v3)测后训练，[StreamRUA](https://arxiv.org/html/2612.26902v1#S4.T3)测改令响应，[RUABench](https://arxiv.org/html/2612.25287v2#S5.T2)测物理不停时的整任务完成率，三个对照仍需分别保留。Lento 维持 B/L2。RUAInfer 为配套系统，Ultrafast 是第三方实现。对应记录的复算深度不延伸到原文的真机实验。

- [引擎与基线](runtime-scope.tsv) · [Coding Agent、arXiv 与博客](agent-scope.tsv) · [时钟检索线索](clock-queries.tsv) · [筛选边界](clock-scope.tsv)。检索有分页上限，未遍历所有仓库。[X 原帖](https://x.com/A_Suozhang98/status/2135081478346404203)的公开嵌入页只返回开头，X API 返回 402。文中的 3.56× 来自项目页数据。见[项目来源和逐项收录理由](runtime-projects.tsv)。
- [ultrafast-bench](https://github.com/ultrafast-bench/ultrafast-bench/tree/386cc8265c97b4a910caaf94bc313f7ede6aea7a) 与 [Zoo 轨迹](https://github.com/ultrafast-bench/ultrafast-zoo/tree/493102c5b770bd7dc09ed57dd263bad7b8563492/trajectories)是通用语言模型开发资料，不能当作 GR00T 的开发记录。[另一套同名 FlashRT](https://arxiv.org/abs/2607.18171v2) 缺少机器人实验。[OPAL](https://arxiv.org/abs/2612.22083v1) 仅作为后训练线索，三者都未单独收录。
- 可在仓库根目录运行 [Ultrafast](audit/ultrafast-audit.py)、[时钟和频率](audit/check-clocks.py)、[SmolVLA](audit/smolvla-audit.py)、[推理基线](audit/check-runtime.py) 的 Python 脚本。四组共校验 41 份公开输入的 SHA-256，分别复算已发布的逐例结果或汇总表，未运行模型或真机。[WAMJET 源文件哈希](audit/wamjet-inputs.tsv)单列。
