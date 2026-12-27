# 拿了满分，机器人就完成任务了吗？

PyRUA-Coder 在 RoboLab 跑了 1,200 局，828 局进度满分，771 局完成任务。要解释相差的 57 局，需要一起看任务规则、机器人执行过程和停止原因。

[逐局结果](https://huggingface.co/datasets/DAGroup-PKU/PyRUA-Coder-1.0-robolab-eval-results/blob/0e54af6c012e5d2db3cb5ae47030576b659269c4/results.jsonl) · [RoboLab 计分规则](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/submission/robolab/SUBMIT.md#L64-L69) · [核查记录](audit/README.md)

## 进度和成功分别测了什么？

RoboLab 规定，整局成功给 1 分，失败时记录子任务进度。这批结果中，57 局失败时进度已经是 1。其中 20 局超时，19 局由智能体调用结束，18 局用完了调用预算。全部回合的平均进度是 0.770，成功率是 64.25%。

[取电钻](https://github.com/NVlabs/RoboLab/blob/dc3383888b7279b4256312268a35a5f9046c44d3/robolab/tasks/benchmark/pick_drill.py#L17-L40)这道题占了其中十局。唯一计分的子任务检查夹爪是否接触电钻。[整局成功判据](https://github.com/NVlabs/RoboLab/blob/dc3383888b7279b4256312268a35a5f9046c44d3/robolab/core/task/conditionals.py#L216-L257)还要求同时满足离桌 3 厘米的条件。逐一核查十份状态记录，末帧进度全部是 1，整局却一次都没通过。

这解释了为什么取电钻时两项指标可以不同。其余 47 局涉及其他任务，还要分别检查。电钻的十次尝试也都从同一个场景开始，只换采样种子，测到的是这个场景下发挥稳不稳。

## 计分和运动控制一起改了，怎么判断哪里起了作用？

12 月 27 日，[VersalScope 更新了公开代码](https://github.com/LatentVerseTech/VersalScope/commit/3e8ffcc278303b252aceadc5029bf10d943aca79)。我用上次相同的两条模拟记录复测了新旧版本。两条指令分数分别为 0 和 100，其中一局物理成功。

| 指标 | 旧版 | 新版 |
| --- | --- | --- |
| 两条模拟记录的指令遵循均分 | 5,000 | 50 |
| 两条模拟记录的物理成功率 | 50% | 50% |
| 作者公布的 Versal 在 ARX 上的成功率 | 16.1% | 19.0% |
| 其中新指令的成功率 | 9.3% | 9.3% |

前两行是本次复算，后两行来自作者的[旧表](https://github.com/LatentVerseTech/VersalScope/blob/07d7b5608d0437d36503d9a160427a5b3e70d6d7/README.md#L30-L54)和[新表](https://github.com/LatentVerseTech/VersalScope/blob/3e8ffcc278303b252aceadc5029bf10d943aca79/README.md#L30-L54)。公开计分器的单位问题已经修复。同一次提交还改了逆运动学的数值精度。任务清单没变，但缺少两版逐局日志，物理成功率为什么变化仍无法归因。另一个 Astra 调用 Versal 的整局实验仍为 51/126。

仿真可以把两个问题拆开。先拿相同的历史轨迹，用两版判据分别打分。再固定判据，从相同起点重新执行两版运动控制代码。后一步才能看到机器人动作和接触结果是否改变。

## 同样是 2,100 局，测的是同一批起点吗？

[RoboDojo 榜单](https://github.com/Littleor/RUA-Leaderboards/blob/5a4718d24ec1c6316778b06f1eb6d239507bfd55/data/robodojo/agents.json)上，PyRUA-Coder 和 SPAR 都提交了 2,100 局。按任务配置和布局编号对齐，只有 2,073 个编号相同。

| 共同编号上的结果 | 布局数 |
| --- | --- |
| 两者都成功 | 215 |
| 只有 PyRUA-Coder 成功 | 467 |
| 只有 SPAR 成功 | 73 |
| 两者都失败 | 1,318 |

[PyRUA 提交说明](https://huggingface.co/datasets/DAGroup-PKU/PyRUA-Coder-1.0-robodojo/blob/b41918e49da9635b95c7d54260c6b0a3ef468d54/submission.json)披露，监督训练见过的起点成功 554/920，留出起点成功 146/1,180。整批 700 次成功可以复算，但逐局文件缺少训练归属，无法据此筛出双方共同未见的起点。双方硬件、工具和终止协议也不同。

## 训练之后，哪些局变好了？

[Rehearse-4B](https://huggingface.co/datasets/zcheng256/Rehearse-4B-Data/blob/487dafd74032baa849eced35c4a51f57eb723c2d/README.md#L232-L248) 提供了完整配对。最后的监督训练预算相同，实验组额外增加 64 步视觉训练。2,000 个 LIBERO 起点中，成功数从 1,708 升至 1,743。净增 35 局，实际有 164 局由败转胜、129 局由胜转败。每组只测了一个模型版本，尚无法排除训练波动。

对评测平台，最有用的增量是给每一局保留起点编号、训练时是否见过、子任务进度、终局判据和停止原因。这样才能分辨，是评分修正了、试题变了，还是策略学会了新任务又丢掉了旧能力。

[复算输出](audit/outcomes.txt) · [逐项评审](audit/review.tsv) · [English](verdict.md)
