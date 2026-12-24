# 机器人研发沙箱该测什么？

智能体开发机器人技能时，有三类差异容易被平均分盖住。重新开发一次，可能写出完全不同的程序。检测到异常后接管，可能破坏原本会成功的动作。换一套仿真配置，连怎样才算成功都可能改变。这轮复核的 44 份资料里，有实验分别测出了这些差异。

[BiGym 2.0 表 II](https://arxiv.org/html/2610.07594v3#S4.T2) · [44 项逐条判断](audit/independent/review.tsv) · [复算记录](audit/independent/README.md)

## 开发和执行都要重复

BiGym 2.0 给编程智能体一段示范视频和 101,000 步环境预算，每次复位扣 200 步。九项 G1 任务中，Opus 和 Astra 都为每项任务独立开发三次。交付后冻结程序，执行时不再调用模型。我们把[逐局记录](https://huggingface.co/datasets/SWIRL-Lab/bigym2-agent-rollouts/blob/d996b62535e008cf7a5f77d3899082ae652eed02/manifest.csv)中的 5,400 个结果和 54 份程序逐一核对。

| 装杯任务 | 第一版 | 第二版 | 第三版 |
| --- | --- | --- | --- |
| Opus | 83/100 | 1/100 | 1/100 |
| Astra | 18/100 | 16/100 | 30/100 |

只测 Opus 第一次写出的程序，会得到 83% 的成功率。要决定以后能不能把研发工作交给它，还要看它多大概率能再次写出这样的程序。每次开发的结果应单独保留。20 项任务合计提供 1,200 条示范。另一份七种智能体的索引记录了 420 次开发，其中十次没能产出可评分的程序。

[DexTutor](https://dextutor.github.io/#results) 还测了第三件事。66 项任务有 58 项找到解，只有 27 份程序在十个新布局中至少通过九个。每项给五条示范时，29 项任务上的学生表现无法确认智能体示范优于人工。另一组实验每种来源给 50 条示范，四项任务中，智能体示范让学生首次达到 90% 成功率所需的强化学习步数平均减少 44.44%。我们按每条曲线首次达标的检查点复算，每条曲线只训练了一次。

## 保留一个继续执行的对照

[AirDive](https://github.com/modaxiansheng/AirDive/blob/ebd3febfe902e318a051bef63944667a312badcb/docs/paper/AirDive-TR.pdf#page=37) 从两种夹爪信号意见不一致的 40 次抬升出发。继续执行成功 29 次，启用立即重试规则成功 9 次。原本会成功的有 20 次被破坏，没有一次失败被挽回。换成人工制造的三次漏抓，重试在 220 步内救回一次，在 300 步内救回两次。故障怎么选，会影响是否应该重试的结论。

[OmniDive](https://dex-gem.ai/blog/omnidive-full-duplex-inference/#step-boundary-cancellation-full-noise-cold-replacement) 在扰动后更快替换动作，开发任务的完成数从 27/80 升到 38/80，留出任务却从 23/80 变成 22/80。另一组 [Qwen4 回放](https://github.com/siddhartha-yz/RUA-research/blob/e089a95f044e28a613e9a4193092d6667098e3ec/results/qwen4-rolling/tempo/grace.md) 固定模型决策，只改变送达时间。132 对回放中，12 秒内完成的从 92 次升到 118 次。放宽到 20 秒，两组分别完成 121 和 122 次。

## 检查成功的含义

[Embodied Bench](https://github.com/SII-ZhangYiFei/embodied-bench-mujoco/blob/41966b6c623aa53077974a3365ea6abdc2757f97/docs/physics/scale/all.md) 每种仿真配置各测 61,000 次。换成参考配置后，任务成功数从 28,007 降到 27,479。如果还要求全程接触重叠不超过 5 毫米、接触对作用力不超过 500 牛，合格的成功数就从 13,251 升到 24,981。两套配置同时改了多个参数。这两个阈值用于仿真诊断，尚未通过真机标定。

[Robot Success Audit](https://github.com/oniani1/robot-success-audit/blob/8ea4998a70c662ad84290b3831125e6153621c85/basketball/paired-test/learning/README.md) 里的篮球任务，按曾经得分判定，两组策略各 500 次里通过 475 和 476 次。要求球从中心附近无接触穿筐，两组通过 0 和 344 次。只看最后一步得分，又变成 357 和 0 次。保留动作过程，才有可能区分这些结果。

## 把验收延伸到交付端

[Demo2Sim2Target](https://github.com/Wen-HanHsieh/agentic-real2sim2real-dex/blob/583237a6471b98412c5b2b6efff130737e4e2c70/data/site_data.json) 中，一份插头控制策略在自己的仿真器上通过最终复测 63/64。把同一策略包提交到目标端两次，分别通过 4/8 和 1/8。目标端也是仿真器，初态不同，开发时还能收到反馈。数据能说明两端存在差距，不能单独解释差距来自哪里。

[EmbodiInfer](https://github.com/BUAA-CI-LAB/EmbodiInfer/blob/3de90b810a0c1ae1b84ea9e8d3a726f8073c490f/docs/proposals/0008-kernel-tuning.md) 把这个问题延伸到推理系统。智能体为六类算子写出八个获采纳的内核，逐项相加预计能节省约 300 毫秒。Jetson AGX Orin 上回放观测，整套策略平均推理时间从 610.8 降到 515.0 毫秒，实省 95.8 毫秒。闭环执行收益还要另测。

[评级和证据边界](audit/independent/README.md) · [旧工作复评](audit/independent/peers.tsv)
