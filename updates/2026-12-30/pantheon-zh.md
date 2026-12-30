# 擦完桌面，下一步还能挤出多少水？

Eric Li 在 Pantheon 发布的演示提出了一个值得仿真平台验证的问题。擦过台面后，工具吸收的水会不会改变下一次动作的结果？视频里能看见变化。确认这种变化能否延续到下一步，需要再做实验。

[餐桌原帖](https://x.com/ericli_/status/2130737962032017731) · [机房原帖](https://x.com/ericli_/status/2131808004307886342) · [实验室原帖](https://x.com/ericli_/status/2135032958772015216) · [核查记录](audit/creation/README.md)

## 作者实际披露了什么？

| 2026 年 | 作者自述 | 证据边界 |
|---|---|---|
| 12 月 9 日 | 与 Opus 用一上午在 Blender 搭了餐桌。 | 只有这条明确写了 Blender。 |
| 12 月 12 日 | 用两天搭建生成流程，其中机房约一天。主要使用 Opus 5.5 Medium，最后用 Astra 6.3 润色。 | [作者跟帖](https://x.com/ericli_/status/2131808096720998585)承认主板和周围机柜搭配不合理。没有提供目标场景扫描或重建误差。 |
| 12 月 21 日 | 作者称机械臂由策略驱动，后续状态由 MuJoCo 和自研求解器计算，团队计划内部用于在线强化学习。 | 未披露求解器实现、人和模型的开发分工、策略实际看到的画面和训练成绩。 |

Pantheon 引用了[机房](https://x.com/PantheonInc/status/2131815274399899910)和[实验室](https://x.com/PantheonInc/status/2135038192470327535)两条帖子。图谱用描述性标题合并为一个系列，团队转帖只作来源佐证。

## 怎么测一块海绵？

实验室视频约 1:15–1:45，擦拭材料局部染色，台面可见液迹减少。约 1:55–2:05，海绵受压后被提起，出现滴液。这些片段提示了值得测的量，无法据此确认两个镜头沿用同一份液体状态。

**建议做的实验。** 取干燥、部分含水和饱和三种初态，分别改变压缩量。测台面剩余水量、工具吸水量和释放后收集到的水量。吸水后保存状态，从这里分支，换不同压缩量重复挤压。用相同条件的真机曲线作对照。还要检查复位后含水状态是否清空、并行环境是否互不影响，以及控制策略实际能获得哪些传感器信息。

[Alloy 的公开实现](https://github.com/argonrobotics-ai/alloy/blob/2dd548c9bcbac5b42f0783c1352ccef47faa096d/alloy/coupling/liquid_cloth_absorb.py#L2-L22)可以拆解其中一环。显式启用布料吸水后，系统把自由粒子的质量转移给布料顶点，设有容量、吸收速率与可选的沿面扩散。海绵受压时能排出多少水仍需另测。[CoDimRecon 折纸对照](https://arxiv.org/html/2609.36024v3#S4.F5.fig3)则固定夹爪轨迹。松手一秒后，弹性对照的折角只剩 4.48 度，塑性模型仍有 114.97 度。两套设置都通过了基本物理检查。

## 是谁实现了物理行为？

[Litchi](https://arxiv.org/pdf/2612.38163v2#page=11) 对比是否允许智能体扩展求解器。[Alloy](https://arxiv.org/html/2611.16312v1#S4.T2) 测智能体能否用现成引擎写任务并训练策略。内置倒水任务通过 118/128，智能体新写的另一项倒水任务通过 256/256。两组任务和预算不同，各只训练一次，无法据此给两种开发方式排优劣。

我们另外检查了 Alloy 后续版本。十个合成标记点中有七个落在碗口水平半径内，点高出参考面 2 厘米或 50 厘米时，E15 的倒水终点检查都能通过。这里只测了一个[判定函数](https://github.com/argonrobotics-ai/alloy/blob/2dd548c9bcbac5b42f0783c1352ccef47faa096d/bench/newenv/checkers/cup_pour.py#L58-L70)。论文使用另一个 75% 的条件，本次没有模拟倒水或重新判定论文成绩。

[Steel](https://github.com/skild-ai/steel/blob/6386f2a0fb0006b2998a05e890b7140f75b079de/agents/workflows/validate-a-solver-change/README.md) 记录版本变更前后哪些场景退步。[NVIDIA 的物理调参流程](https://github.com/NVIDIA-Omniverse/usd-content-agents/blob/0709377ed35fb066361a0d6735d21984b885fe36/agentic/examples/physics/tire-bounce/README.md) 核对选中的资产是否来自验收过的那批参数。[Nano Code2Video](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/nano-code2video/harness/docs/PROOF.md) 核对最终画面里的运动和仿真状态。这些检查之外，还需要实测物理响应。

[生成的场景进入训练以后会怎样？](worlds-zh.md) · [检查器实测](audit/creation/checks_source.txt)
