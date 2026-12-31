# SPARTA 怎样决定下一批仿真该跑什么？

SPARTA 把大部分训练预算给当前策略有时成功、有时失败的起点。作者公开了计费图表，可以核对宣传中的成本比到底比较了什么。

[Magenta Labs 技术报告](https://sparta.blog/#rl-policy-1) · [作者原帖](https://x.com/xiuyu_l/status/2138412880374665321) · [数据复算](audit/check_public.txt) · [核查记录](audit/README.md)

## 全败的任务，以后还要重试吗？

模型从 Qwen4-35B-A3B 出发，在保持上下文的 Python 会话中写代码控制机器人。每组固定 MuJoCo 任务、布局和种子，独立尝试八次。验收器只报成败。全成或全败时，组内没有相对优劣可学。

连续三组 0/8 后降低采样优先级。之后只要探测到一次成功，就可以重新重点练习。连续两次全胜且近期估计成功率足够高，也可以少跑。在别的任务上学到技能后，旧任务的难度会变，所以还要定期回测。公开结果评估的是整套训练方法，尚未隔离调度本身节省的算力。

## 得分、成功率和费用分开看

在 Isaac Sim 的 42 项 RoboDojo 任务上，作者报告五维得分 52.14，成功率 47.18%。允许尝试 16 次时，pass@16 为 71.42%。这三个指标回答不同问题。

| 公开图表中的配置 | 五维得分 | 计费次数 | 每次美元 |
|---|---:|---:|---:|
| SPARTA 低推理档 | 42.80 | 420 | 0.1245 |
| SPARTA 最高推理档 | 52.14 | 418 | 0.3466 |
| GPT-6 Astra | 50.76 | 416 | 5.3194 |

后两行的单次费用相差 15.35 倍。两套执行框架和计费样本数不同。单张 RTX 5090 的本地推理和五项真机任务中的 37/50 成功是另外的结果。真机缺少同条件基座对照。作者计划后续开放模型与代码。

## 起点配对以后，还要看它是否参加过训练

我们另行配对了 Fast-RUA 的 [SFT 版](https://huggingface.co/datasets/0o0yrl/fast-rua-27b-sft-libero-eval-results)和 [RL 版](https://huggingface.co/datasets/0o0yrl/fast-rua-27b-rl-libero-eval-results)提交。两版都成功 1,500 次，仅 RL 成功 279 次，仅 SFT 成功 16 次，都失败 205 次。所有 2,000 个编号都在 [RL 训练配置](https://github.com/roboterax/Fast-RUA/blob/5c2f02c3d39a2fb89b7c31e9df61e7ded58ababc/src/fast_rua/envs/rua_harness/configs/libero_all_train.json)的可选范围内。每个起点实际被用过几次未知。

建议仿真平台按起点分开记录是否允许训练、是否实际采样、是否留作独立评测。这份配置只能回答第一项。
