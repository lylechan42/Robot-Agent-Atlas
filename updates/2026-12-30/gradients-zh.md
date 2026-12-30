# 接触梯度到底省了多少训练成本？

训练灵巧手时，第一次得到可用策略要多久，和完整训练要花多少算力，是两个不同的问题。Toccata 用同一组实验给出了两种答案。

[项目页](https://toccata-dex.github.io/) · [论文表 I–III](https://arxiv.org/html/2612.06199v4#S4.T1) · [复算结果](audit/sandbox/gradient.txt) · [核查方法](audit/sandbox/README.md)

## 仿真能教会策略什么？

把人手动作映射到机器人手上，手指可能穿过物体，也可能根本没有施够力。手指还没碰到物体时，稍微移动手指，物体往往纹丝不动。刚接触时，细微调整又可能把支撑物体的手指换掉。两种情况都让策略很难从物体运动中判断该怎么调。

Toccata 从参考动作沿途已经稳定下来的状态出发，分段练习。Toccata-WM 学习预测物体受到的接触力与力矩，再用物理方程算出运动。Toccata-Sim 直接对改造过的 NablaEngine 求导，逐个样本限制极端梯度。

| 训练方法 | 跟踪成功率 | GPU 小时 |
|---|---:|---:|
| 物理仿真中训练 PPO | 46.4% | 28.2 |
| 学到的世界模型中训练 PPO | 32.9% | 17.2 |
| Toccata-WM | 52.1% | 15.1 |
| Toccata-Sim | 50.2% | 12.6 |

测试用的是物体移动幅度最大的 50 条双手**训练动作**，从第一帧开始，随机改变物理条件。同样用学到的世界模型，靠采样回报训练 PPO 与通过模型反传梯度，跟踪成功率相差 19.2 个百分点。

## 28 倍和 2.14 倍都从哪里来？

另取 20 条训练动作，Toccata-WM 第一次达到 DexMimic 的最终成功率用了 0.80 GPU 小时，DexMimic 自己达到该水平用了 22.3 GPU 小时，相差 27.9 倍。两边都完整跑完，分别是 10.8 与 23.1 GPU 小时，相差 2.14 倍。扩大到 1,425 条动作后，完整训练的成本相差 5.22 倍，未见物体的成功率分别为 19.9% 和 20.3%。

真机另取十条动作，各开环回放三遍，三十次都没掉物。实物偏离计划后策略能否根据反馈纠正，仍需要闭环实验。

## 怎么验证梯度有用？

[NablaEngine](https://arxiv.org/html/2612.14423v1#S3.T4) 把足部接触调硬，单步导数仍准，多步参数辨识误差却从不到 0.2% 升到 44%。[∇Mimic](https://arxiv.org/html/2610.41654v2#S7.SS2) 沿建议的方向走一步，在参考模拟器里量实际收益。[∇PO](https://arxiv.org/html/2611.39503v1#A6.T29) 固定前向动力学，单独改反向计算。

对 Robotics Sandbox，可以分三步验收。先对照数值导数，再测更新一步有没有改善，最后冻结策略，从动作开头完整重跑。[DexRetargetBench](https://github.com/DexRetargetBench/h2r-bench/blob/6adda6248e9ba84608a59bcb3aaec35b12774b46/docs/evaluation/protocol.md#conditions) 把方法自行提交的回放与统一物理环境中的控制器重跑分开，适合借鉴这一设计。

[Simify 如何复验方案](search-zh.md) · [Raiden 能否选对真机策略](raiden-zh.md) · [DeployBench 如何计算产出](orders-zh.md)
