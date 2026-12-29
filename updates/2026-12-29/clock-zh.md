# Native-RUA 发出第一条指令前，传送带上的物体走了多远？

在 RoboDojo 的同一批 250 个样本上，推理时暂停仿真，Native-RUA-9B 成功 144 次。按实时规则评测，成功 93 次。两项传送带任务合计从 33 次成功降到 0 次，麻将和井字棋则每一局的成败都没变。

[实时评测规则](https://github.com/Littleor/RUA-Leaderboards/blob/1ea8baa3f7315fc296bb963b4e51b778ef9dbf02/submission/robodojo-realtime/SUBMIT.md#L9-L50) · [暂停组结果](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-eval-results/blob/816638bb4afd85d5fbbda2127d93aae8a3a9e491/results.jsonl) · [实时组结果](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/results.jsonl) · [逐局复算](audit/README.md)

## 哪些布局的结果变了？

暂停组共 2,100 局。我们按样本编号找到了实时组全部 250 局的对应记录，并与两张榜单逐局核对成败。每个布局每组各有一次结果。每项任务抽查一对，两组记录的刚体名称、初始位姿和速度都完全一致。其余 245 对的初始状态未逐一检查。

| 任务（各 50 个布局） | 暂停组成功 | 实时组成功 | 仅暂停组成功 | 仅实时组成功 |
| --- | --- | --- | --- | --- |
| 传送带上匹配抓取 | 25 | 0 | 25 | 0 |
| 按图从传送带抓取 | 8 | 0 | 8 | 0 |
| 模仿分拣顺序 | 29 | 11 | 20 | 2 |
| 麻将开杠 | 50 | 50 | 0 | 0 |
| 井字棋 | 32 | 32 | 0 | 0 |
| 合计 | 144 | 93 | 53 | 2 |

成功率从 **57.6% 降到 37.2%**。净少 51 次成功，实际有 53 局从成功变为失败，另有两局反过来，都出现在模仿分拣顺序任务，布局编号为 39 和 40。

## 动作计数还在第零步时，场景里发生了什么？

按[计时代码](https://github.com/Littleor/RUA-Leaderboards/blob/1ea8baa3f7315fc296bb963b4e51b778ef9dbf02/submission/robodojo-realtime/realtime.py#L59-L88)，仿真先暂停并测量等待时间。收到回复后，仿真器保持上一条控制指令，把等待时间按每秒 25 个控制步换算，向上取整后补跑相应步数，再执行回复。这些步会写入状态记录，但不消耗智能体的动作步数预算。

[传送带匹配抓取 00](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/traces/match_and_pick_from_conveyor-00.json) 的首轮等待记录为 **15.197 秒**。仿真补跑 380 步，相当于 15.20 秒。[位置记录](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/states/match_and_pick_from_conveyor-00.npz)显示，传送带上的五个物体沿 x 轴移动了 1.21 至 1.52 米，此时动作计数仍是零。第二轮，程序在宽 640 像素的图像上取坐标 (642, 196)，触发越界错误。最终这局达到 80 轮上限。

[按图抓取 04](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/traces/pick_from_conveyor_by_image-04.json) 首轮等待 25.723 秒。仿真补跑 644 步，[篮子的 x 坐标](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/states/pick_from_conveyor_by_image-04.npz)从 −0.203 米变为 1.574 米。程序又执行了 8 个动作步，随后报告找不到篮子。这两局在暂停组都成功了。长时间等待也有成功的例子，[麻将 00](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/traces/make_kong-00.json) 首轮等了 12.375 秒，仍然顺利开杠。

## 有多少差距能归因于时钟？

作者报告两组用了同一份冻结模型。[暂停组](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-eval-results/blob/816638bb4afd85d5fbbda2127d93aae8a3a9e491/submission.json) 多局共享 BF16 推理服务。[实时组](https://huggingface.co/datasets/Good-Fellow/nativerua-9b-robodojo-realtime-eval-results/blob/211a45c5b047ca7c77712aa313811125b00aeb26/submission.json) 每局独占四张 GPU，采用 FP8 推理和 MTP-3 推测解码。智能体代码版本也变了，单局实际用时上限从 30 分钟增至 60 分钟。

状态记录能核实仿真按所报等待时间推进了多少步。记录里缺少独立时间戳，无法直接测出从相机采集画面到机器人实际响应的延迟。要单独测出时钟的影响，可以固定推理配置、代码、预算和初始状态，分别跑两种模式。逐条记录模型所用画面的采集时刻、指令到达时刻和机器人开始响应的时刻。
