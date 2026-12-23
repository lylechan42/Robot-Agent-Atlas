# 智能体能在世界模型里调好机器人程序吗？

TensorOrbit 让开发智能体在上真机之前就能试程序、看结果、改代码。判断这种仿真有没有用，最值得问的是，仿真让开发者保留的那些改动，有多少到了真机上也值得保留？

2026 年 12 月 23 日 · [TensorOrbit 第 3 节](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution) · [TensorAxiom 第 4 节](https://research.tensorworld.com/blog/tensoraxiom?lang=en#applications-industry-level-precision) · [English](orbit.md) · [核查记录](audit/orbit/README.md)

## 谁在什么时候做决定？

**一次试验里，控制程序决定下一步怎么动。** 一张照片或一段视频提供场景初态。TensorOrbit 把观测编码成内部表示。开发智能体 Astra 拿到任务目标和初始观测，写出程序。程序每次给出一小段末端轨迹，规定夹爪的位置、朝向和开合随时间怎样变化。TensorOrbit 预测动作发生后的画面，程序据此决定接着抓、调整还是停下。[官方演示](https://research.tensorworld.com/blog/tensororbit?lang=en#fine-grained-action-control)展示了正面和两只手腕的同步视角。按作者描述，这个过程由神经网络完成，无需显式重建场景和调用数值求解器。

**两次试验之间，Astra 决定改哪段程序。** 它回看记录，找到动作和预期效果开始偏离的地方。下一版可以修改接近角度、视觉阈值、成功判据或失败后的动作。这里的开发智能体就是 RDA。它交付的是一段能反复执行的感知、规划和控制程序。运行时的 RUA 可以再调用这段程序。部署时还要调用多少次大模型，原文没有逐次披露。

[第 3.1 节](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-follow-the-learning-process)提到一次试验可以超过 20 个动作段。每段都需要程序和模拟器交互。即使第 3 节概述里也提到了超过 20 轮迭代，仍不能推出每个任务都改了 20 多版代码。

## Astra 具体改了什么？

[拉链演示记录](https://tensorworld-blog.cdn.bcebos.com/blog/_files/content/orbit/v1.0/3417cf210e1897f9cbb8f95e88b29367123e9326/assets/development-v27/zipper/console.json?v=183ddaf5f808)分成四段，前三段都标了没抓住。最重要的变化发生在第四段。机器人先短拉一下，确认拉头相对袋子移动了，再继续长拉。

| 版本 | 程序的变化 | 从画面能判断什么 |
| --- | --- | --- |
| 第一版 | 接近拉片，闭合夹爪 | 手退开了，拉头还在原地 |
| 第二版 | 闭合前用腕相机对准，抓空后限定重试次数 | 对准后仍没能抓牢 |
| 第三版 | 重新张开，换手腕角度再对准 | 片段能看到换角度，没展示随后稳定抓住 |
| 第四版 | 先验抓取，另一只手固定袋角，短拉后检查相对位移 | 拉链两边分开，可以继续拉 |

回放里能看到读取观测、下发动作、保存和载入版本、保留程序等操作。它们说明了开发过程。网站没有提供可执行的完整控制器，也没有说明能否从同一个中间物理状态精确恢复。

[抽纸入桶记录](https://tensorworld-blog.cdn.bcebos.com/blog/_files/content/orbit/v1.0/3417cf210e1897f9cbb8f95e88b29367123e9326/assets/development-v27/tissue/demo.json?v=de4f74e22005)揭示了另一个问题。开发者怎么知道刚改的代码真的起作用了？有一段只生成了计划，没有执行。另一段加了前置检查，等桶放稳、夹爪松开、另一只手撤开，才允许运送纸巾。之后又发现，只看夹点是否在桶内，会漏掉纸边还搭在外面的情况。于是程序改为检查整张纸的投影轮廓。

这次检查在先前画面上取了 27 个采样点，确实检出了越界。记录没有证明紧接着的回放用了这次修改。最后一段显示双手离开后纸巾留在桶内，标记为成功。它回放的是固定的放置和撤手序列，第 13–15 秒桶沿还出现了变薄、分叉的异常。**任务完成和仿真可信，需要各自的证据。**

[真机片段索引](https://tensorworld-blog.cdn.bcebos.com/blog/_files/content/orbit/v1.0/3417cf210e1897f9cbb8f95e88b29367123e9326/assets/development-v27/real-tests-data.json?v=59340d2ea01c)给拉链和抽纸各提供了一对改前、改后视频。作者说明同一对使用相同起始姿态和固定相机。这些片段不能还原全部开发试验。

## 真机结果能说明多少？

[四组实验](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-compare-four-learning-conditions)均使用 GPT-6.2 Astra，10 项任务，每项 10 个布局。同一任务的目标和成功条件一致。表中的成功率全部来自真机。

| 工作方式 | 环境准备和程序迭代 | 真机执行一次 | 真机成功率 |
| --- | --- | --- | --- |
| Astra 在真机上边做边决定 | 无预先开发 | 约 12 分钟 | 97% |
| 重建场景，在传统仿真里改程序 | 约 3.5 小时 | 约 3 分钟 | 47% |
| 直接用真机改程序 | 数天 | 约 3 分钟 | 88% |
| 全程在 TensorOrbit 里改程序 | 约 2 小时 | 约 3 分钟 | 85% |

最值得比较的是两组在仿真里开发的程序，上真机后相差 **38 个百分点**。作者称差距在可变形物体上最大。重建组还要估计和调整场景参数。具体求解器、等额试验预算、开发布局与测试布局如何隔离、逐例成败表都没有披露。这个差值只能描述本次两套完整流程的表现。

三组预先开发的程序执行一次都约三分钟。把十二分钟缩到三分钟的收益全部归给 TensorOrbit，会漏掉提前编程带来的影响。在线组的成功率仍然最高。真机开发的数天是一个人用一台机器人做完十项任务的总耗时，两种仿真允许多个任务并行。仅凭这张表算不出部署多少次才能收回开发成本。

[另一个 30 项任务的展示](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-inspect-successes-and-failures)中，作者让超过 100 个智能体并行尝试，在同一任务内共享已验证的发现。展示数量不能当作 30 次全成功。另据[跨本体实验](https://research.tensorworld.com/blog/tensororbit?lang=en#policy-evolution-cross-embodiment)，UR 和天机臂都没有出现在世界模型的训练数据里，两者共用世界模型，Astra 为它们分别写了程序。若要声称开发智能体会越做越好，还需要在新任务上比较保留与清空旧经验的效果。

## TensorAxiom 在哪里起作用？

TensorWorld [明确说 TensorAxiom 是支撑 TensorOrbit 的技术之一](https://research.tensorworld.com/blog/tensoraxiom?lang=en#shared-research-agenda)。作者没有公开它在训练、推理或两者中如何接入，也没有单独移除它重跑真机对照。现在无法把 85% 的结果分摊给这个模块。

[TensorAxiom 的输入](https://research.tensorworld.com/blog/tensoraxiom?lang=en#prompting-tensoraxiom)包括几何网格、各点的物理条件，以及代表某类物理规律的可学习标记。团队称预训练覆盖八类方程、超过一百万种几何和一亿条样本。不同下游任务仍需分别微调。

复算[官网 12 个领域的 30 行数据](https://research.tensorworld.com/blog/tensoraxiom?lang=en#applications-industry-level-precision)，TensorAxiom 的相对 L2 误差每行都是最低。先逐项计算相对从头训练的降幅，再取中位数，得到 **39.3%**。与机器人直接相关的两项测量如下。

| 预测对象 | 从头训练 | GeoPT | TensorAxiom |
| --- | --- | --- | --- |
| PET-Grasp 瓶身等效应力 | 0.1192 | 0.0832 | 0.0626 |
| RoboCFD-4D 前三帧流体速度 | 0.1176 | 0.1128 | 0.0949 |

这些数值没有回答瓶子会不会滑脱、程序能否救回抓取。在[独立的设计实验](https://research.tensorworld.com/blog/tensoraxiom?lang=en#closed-loop-ai-designer)中，Astra 选定允许修改的部位，优化器调整形状，根据预测物理场计算目标值。Astra 每隔几轮检查设计，再修改 CAD 程序。作者在 CAD 就绪后优化了十项设计，其中三项制造了实物进行验证。这个循环改进的是零件几何。

## 怎样验证仿真反馈值不值得用？

**允许开发智能体单独做诊断实验。** [RoboAuto](https://arxiv.org/html/2610.36533v1#A2.T9) 除了写交付程序，还能编写一次性的短程序，试抬一下物体就能验证抓取假设。诊断也计入总试验预算。LIBERO-PRO Long 上冻结程序后，RoboAuto 平均成功率为 73.4%，ASPIRE 为 30.8%。两组有多项差异。要分离诊断实验的价值，可以固定预算，只改变能否另写测试程序。

**排除多试几次和通用提示的贡献。** [一项代码重试实验](https://arxiv.org/html/2611.06863v1#S4.T2)对 252 次初始失败最多再试五次。无提示重写挽回 68.3%，按故障类型给建议挽回 85.3%，固定任务提示也挽回 86.1%。两项主任务均可读取状态。接下来的对照可以固定提示、重试次数和推理预算，只换成真实记录、打乱的记录或不给记录。

**直接检验该不该保留改动。** [TwinTrial](https://arxiv.org/html/2612.26425v1#S4.T3) 中，五个世界模型的闭环逐次判断与真机一致率为 47.5%–52.3%，真机重复试验之间为 71.4%。[Rehearsal](https://arxiv.org/html/2612.34257v1#S6.T3) 发现四项预测指标都更好的模型，训练出的策略成功率反而更低，分别为 50.72% 和 54.08%。两篇都没有测过 TensorOrbit。

我们建议把修改前后的程序都冻结。选择开发者没见过的同一批初态，在仿真和真机上各跑两版，真机做重复试验。用独立标准分别记录救回的失败、丢掉的成功和物理异常。最值得看的两个结果是，仿真建议保留的改动有多少在真机上有益，仿真又错杀了多少有用的改动。

重置环境、运行程序、独立判分都能复用。真正要补的是把一次修改所依据的观测、实际运行的程序版本和独立复测结果连起来。诊断试验和可用于训练的示范也应分开保存，让后来的人能从完整的成败记录中重新检验这个判断。
