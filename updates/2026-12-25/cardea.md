# Which starting states teach a robot when to trust its predictions?

Cardea uses simulation to find starting states where changing a decision can change the outcome. A group of trials can help train the current policy even when its starting state will be replaced. These are two separate choices.

[Paper, §4.3](https://arxiv.org/html/2612.27229v1#S4.SS3.SSS0.Px3.p1.2) · [Training code](https://github.com/UMass-Embodied-AGI/Cardea/blob/48bff21721da5d689b55fe00f82d9881135ca4cc/cardea/pipeline/wan_adaptive_gate_grpo_pipeline.py#L524-L586) · [Implementation audit](audit/cardea/README.md)

## What the policy learns

Fast-WAM predicts actions and future video together. The authors train a shared model at both extremes of attention to the future, freeze it and train a small gate per task. Before each block of actions the gate reads the current observation. It adjusts how strongly the action tokens read the predicted frames. The predicted video itself stays independent of that adjustment.

The robot receives a single training signal for the episode, success or failure. This makes the experimental controls important. [WAM-Guard](https://arxiv.org/html/2612.38068v1#S5.T3) reports 13% of outcomes flipped on 200 starts when only sampling noise changed. Cardea shares that noise within each group, along with the scene and instruction. It perturbs the gate across episodes and action blocks.

## One group, two decisions

The [default configuration](https://github.com/UMass-Embodied-AGI/Cardea/blob/48bff21721da5d689b55fe00f82d9881135ca4cc/configs/wan22_robotwin_gate_chunkwise_grpo_s32_r8_p2.yaml#L43-L109) maintains 32 starting states per task. Each sampled start supplies eight episodes.

| Successes in the group | Signal for this update | Future of an unapproved start |
| --- | --- | --- |
| 0 or 8 | All group advantages are zero | Replace |
| 1 or 7 | Successes and failures still differ | Replace |
| 2 to 6 | Successes and failures still differ | Keep |

A start that passes once keeps its slot. When all 32 slots have passed, the pool freezes. This rule should make comparisons more informative during training. The authors do not report a matched trial with random retention.

## What the numbers establish

[Table 2](https://arxiv.org/html/2612.27229v1#S4.T2) uses clean RoboTwin 2.0 scenes, with 64 validation scenes for checkpoint selection and another 100 test scenes per task. The fixed reference chooses the best of three settings on those test scenes. Cardea’s main row uses a three-evaluation average for selection.

| Task set | Fully open | Best fixed setting on test | Cardea |
| --- | --- | --- | --- |
| Seven difficult tasks | 59.7% | 61.3% | 63.8% |
| All 50 tasks | 78.3% | 80.1% | 81.5% |

With matched GPU hours on the seven tasks, continued supervised training scored 58.6% and flow RL with LoRA scored 62.1%. In a [separate ablation](https://arxiv.org/html/2612.27229v1#S5.T6) with 64 trials per task, a learned constant gate scored 61.1% against 64.5% for a state-dependent gate. Neither comparison isolates scene selection.

[Adapter Packing](https://arxiv.org/html/2612.27229v1#S5.T8) is the sole physical task. A coding agent helped rebuild the workbench from RGB images. With no attention to predicted video, full attention and adaptive attention, the respective counts were 40/100, 45/100 and 52/100 in simulation and 5/20, 6/20 and 9/20 on RealMan hardware. The paper supplies no independent calibration score. Inference cost remains close to the fully open model.

## Implication for a robotics sandbox

Expose environment seeds, diffusion noise and the variable being tested separately. Record outcomes before deciding which starts to reuse. Count the cost of rejected starts. Keep the acceptance set independent. A direct test would compare screened and random pools under equal simulation budgets across fresh training runs.

Cardea changes a skill policy during training. [WorldRUA](https://arxiv.org/html/2612.38306v1#S4.T2) rehearses actions during execution. These place different demands on simulation. Cardea’s deployed gate needs no live physics simulator.

[Six comparisons](audit/cardea/peers.tsv) · [中文](cardea-zh.md)
