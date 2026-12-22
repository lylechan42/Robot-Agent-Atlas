# RoboRAS 如何从真机标定推导出域随机化分布？

RoboRAS 将标定误差投影到仿真器可以调整的参数上。在作者的双臂抓放实验中，投影后的配置成功 88/100 次，直接保留协方差的配置成功 76/100 次。两组同时改变了分布中心、协方差和相机残差，单独改变相关性的效果仍待验证。

[English](roboras.md) · 2026-12-23 · Sim Infra / SDG · [论文 v2](https://arxiv.org/html/2612.12589v2) · [官方项目](https://roboparty.github.io/RoboRAS/) · [代码快照](https://github.com/Roboparty/RoboRAS/tree/af4e386d1d536855fa72247562b06811b9031a9d) · [复算材料](audit/roboras/)

**RoboRAS 把标定结果变成了一个可采样的机器人模型。** 标定给出当前这台机器人最可能的参数，也估计哪些误差仍分不清、会一起变化。投影时再问，在任务常用的姿态上，仿真器能调的几个参数怎样组合，才能尽量重现这些误差对末端和相机的影响？

它回答的是 **DR 的中心、宽度、相关性从哪里来**。这套分布有适用范围，和哪台机器人、哪次安装、哪些动作、哪个仿真模型绑定。要估计整个机群的制造差异，仍需跨设备观测。

**评级 A/L3。** 我们核了原文、公开实现、参数文件和采样结果。独立运行了协方差估计、合成投影和真实配置下的采样器，未重采硬件、启动完整仿真或重训策略。跨三种本体的是标定实验，真机迁移只测了双臂 Piper 的 ACT 抓放。

## 1　从读数到采样，一共做了哪几件事

| 阶段 | 输入 | 产物 | 检查问题 |
|---|---|---|---|
| 标定 | 多个姿态的关节读数、图像角点、指尖标记与控制记录 | 本体、相机和控制器的估计值 | 同一条指令，真机和仿真的末端、画面相差多少？ |
| 不确定性估计 | 同一姿态内和不同姿态间的残差 | 参数协方差、相机共享偏差和留出尺度 | 数据真能把这些误差分开吗？ |
| 等效投影 SAEP | 参数估计、协方差、工作区和模拟器可调项 | 可调参数的中心、联合协方差与剩余相机偏差 | 仿真没有对应参数时，怎样还原它的影响？ |
| 采样和验收 | 固定版本的机器人包和分布配置 | 每回合一份参数，并关联动作、观测与结果 | 采到什么、实际写入什么、真机是否因此受益？ |

### 先分清最可能的值和估计误差

[论文 §3.1](https://arxiv.org/html/2612.12589v2#S3.SS1)将几何与动态辨识分开。静态部分用鲁棒拟合求一组最能解释观测的参数，同时用先验约束那些只靠图像难以辨识的方向。[Piper 测量模型](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/ras/robots/piper/calibration/measurement.py#L20-L56)按配置取命令或原始关节角，考虑关节接近方向、安装和标定板偏差。[指尖标记](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/piper/calib/solve_joint_markers.py#L216-L262)先在训练数据上确定，再固定到留出数据。论文给出 Huber 处理异常角点的形式，具体 Piper 路径也使用 [soft-L1](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/ras/robots/piper/calibration/measurement.py#L120-L167)。

**为什么普通最小二乘容易把 DR 估得太窄？** 同一姿态下，整幅画面的角点可能一起偏。多看一个角点会增加像素信息，对消除那次姿态的共同偏差却帮助有限。把这些角点当成完全独立的证据，会低估不确定性。

[实现](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/core/manifold_core.py#L626-L763)先从角点残差估计每个姿态共有的刚体偏移，再扣除像素测量噪声本来就会造成的变化，估计相机偏差协方差。记为 Σ_b。论文式 (3) 把它带回参数协方差。

```text
每个姿态的观测误差协方差   Cᵢ = Rᵢ + Xᵢ Σ_b Xᵢᵀ
拟合的局部信息             A  = Σᵢ Jᵢᵀ Ωᵢ Jᵢ + P₀
观测误差对拟合的影响       B  = Σᵢ Jᵢᵀ Ωᵢ Cᵢ Ωᵢ Jᵢ
包含先验不确定性的协方差   V  = A⁻¹ (B + P₀) A⁻ᵀ
```

J 表示改变机器人参数会怎样改变观测，X 表示共同位姿偏差会怎样移动同组角点。R 是像素噪声，Ω 是拟合权重，P₀ 是先验信息。日常漂移检查的[另一段实现](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/daily_check/calib_cov.py#L7-L16)使用不加 P₀ 到中间项的估计，适用目的不同。

**我们做了一个控制变量检查。** 用上游数值函数，在一个合成线性问题中固定每轴 768 个读数。把姿态数从 12 增至 192，每个姿态的重复次数从 64 降为 4。假设读数独立，两种配置估计方差都为 0.001302。考虑共享偏差，两者是 0.084635 和 0.006510，相差约 13 倍。它说明独立姿态的作用，具体倍数只适用于[这个合成问题](audit/roboras/covariance-audit.py)。

### 用没参与拟合的姿态检查范围

作者检查标定预测在留出姿态上能覆盖多少真实偏差。[实现](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/core/manifold_core.py#L766-L876)利用姿态之间的差异检查偏差尺度，计算保守上界 κ，最低取 1。论文将校准过的偏差方差带回参数协方差。该尺度与后面控制采样幅度的 γ 用途不同。

按[表 2](https://arxiv.org/html/2612.12589v2#S4.T2)给出的分母和一位小数百分比，四组覆盖数可反推为 125/137、58/59、32/33 和 21/24。合并约为 **236/253（93.3%）**，独立噪声对照约为 **1/253（0.4%）**。这里看的是名义 90% 预测区域的实际覆盖。各组本体与观测类型不同，不能用这个数表示任务成功率。[复算](audit/roboras/covariance-results.txt)

## 2　为什么 73 维标定最后只采 16 维

[论文 §3.2](https://arxiv.org/html/2612.12589v2#S3.SS2)与[随附的 Piper 配置](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/packages/rp121-calib1204/fast/package/config/dr_main5_config.json)需要分两步看。

| 每臂的参数 | 维数 | 怎么处理 |
|---|---:|---|
| 标定板与两轮采集的安装偏移 | 12 + 12 | 先把平均安装偏移并入腕部安装，再消去只属于采集过程的量。均值和协方差一起变换。 |
| 基座位姿、J2–J5 零位、腕相机安装 | 6 + 4 + 6 | 这 16 维可直接写入仿真，记为 θ。 |
| 连杆、重力项、回差、相机内参 | 18 + 2 + 6 + 7 | 这套仿真配置固定了这 33 维，记为 ψ。估计它们偏离仿真设定时造成的影响。 |

于是 **73 → 49 → 16**。论文表 3 用原始维数和最终维数简写。[Piper 投影脚本](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/rpw1/s2r_fold/s2r_fold_piper.py#L9-L28)展示了消去标定辅助量的路径。采样器另外给每个腕相机加六维残差，不能把它再算成六个可调本体参数。

### 投影匹配的是位姿误差

设 ψ 在仿真里固定为 ψₛ。标定给出的平均差为 μψ，论文定义为 ψ̂ − ψₛ。对于工作区中的一个姿态，Gθ 和 Gψ 描述这两组参数的微小变化会怎样改变所关心的位姿。把不同姿态放在一起，求一个矩阵 K，让可调参数产生的效果尽量接近不可调参数的效果。

```text
K = argmin_K  Σᵢ ‖Gθ,ᵢ K − Gψ,ᵢ‖²_W
中心修正     shift = K μψ
投影后均值   θ̂_eff = θ̂ + shift
投影后协方差 Σ_eff = [I  K] V_(θ,ψ) [I  K]ᵀ
剩余误差     E = Gψ − Gθ K
```

这一步保留了 θ 与 ψ 之间的交叉协方差。某些偏差会相互补偿，另一些会放大。只取原协方差左上角的 16 × 16 子矩阵会漏掉这两种效应。实际可调参数还会受工作区影响。配置的诊断信息记录了每臂 100 个姿态，覆盖接近、抓取、提升、转移和松开等八个阶段。

[通用投影函数](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/core/manifold_core.py#L886-L975)返回完整映射，在整理好的坐标下相当于 `[I K]`。配置里的 K 只保存右侧的 16 × 33 块。我们用合成的 49 维问题，独立堆叠加权最小二乘方程，核对映射、均值、协方差与残差正交性，均通过。反转这组姿态的权重后，K 的相对变化约 8.36%。这是对工作区依赖性的检查，不能拿来估计某台真机的变化幅度。

**投影吸收不掉的部分怎么办？** 论文把相机剩余误差的二阶矩算入额外偏差。该二阶矩包含残差均值的影响。刚体约束下不能单独注入的末端残差仍留在迁移误差里。通用函数的 `cov_rem_param_ws` 只含协方差传播项，不能直接当完整的相机残差。公开配置也分别列出了 `Sigma_rem` 和 `Sigma_rem_cov_part`。

## 3　公开采样器实际抽到了什么

[CalibDR16.sample](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/packages/rp121-calib1204/fast/package/code/calib_dr16_r6.py#L74-L94)给每只手臂分配独立的随机数流。默认 G5 在每个回合开始时抽一次，回合内保持一致。输入是相对于当前标定包的增量，因此代码里只加 shift，不能再把整组 θ̂ 加第二遍。

```text
z₁₆, z₆  为两组独立标准正态向量
δθ  = shift + γ · chol(Σ_eff) · z₁₆
b   = chol(κ² Σ_b + Σ_rem) · z₆
基座新位姿      = pose(δθ[0:6]) × 原基座位姿
关节新零位      = 原零位 + δθ[6:10]
腕相机新安装    = 原安装 × pose(δθ[10:16]) × pose(b)
```

chol 是把协方差分解为三角矩阵的运算，乘上它就能让各维按预期一起变化。旋转向量用弧度，平移用米。左右臂分别联合采样，不能据此断言保留了两臂之间的相关性。[参数写入位置](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/packages/rp121-calib1204/fast/package/code/calib_dr16_r6.py#L97-L119)固定了左右乘顺序。

### 把方差抄对，仍可能把相机误差采错

我们用官方配置抽了 **每臂 20,000 次**。左侧 κ 为 1.37，右侧为 1。两臂都能从 K 和配置中的 μψ 恢复 shift，从偏差与残差恢复相机协方差。把 γ 从 1 改为 2，几何扰动相对中心的偏离加倍，额外相机残差保持不变。[脚本](audit/roboras/saep-check.py) · [输出](audit/roboras/saep-results.txt)

| 核查量 | 左臂 | 右臂 |
|---|---:|---:|
| 几何样本协方差相对配置误差（Frobenius 范数） | 1.27% | 1.67% |
| 腕安装绕 y 轴旋转与沿 x 轴平移的目标相关系数 | −0.759 | −0.827 |
| 同一对参数的样本相关系数 | −0.756 | −0.825 |
| G5 中 J2 零位的标准差 | 5.25 mrad | 7.00 mrad |
| 腕安装沿 z 轴的中心修正 | +3.49 mm | +2.77 mm |

取光轴上距离 0.5 米的点，只看安装误差的一阶横向分量 `δx ≈ δtx + 0.5 × δry`。左臂保留相关项时标准差为 **0.925 mm**，清零相关项、保留各自方差后为 **1.881 mm**。负相关抵消了一部分位移。这是我们用公开协方差算的局部几何示例，不含额外相机偏差、机器人运动或接触，没有执行抓取。

### 哪些量仍需另定

- **动态模型。** 论文按控制周期枚举时延，在每个时延下拟合连续参数，再按轨迹段做分块删一法估计协方差。[实现](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/mj_code/saep_dr.py#L109-L154)支持每臂 30 × 30 联合协方差，或六个关节各一块 5 × 5 协方差。正值在对数空间扰动，时延[舍入到仿真步长](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/mj_code/saep_dr.py#L301-L336)。用合成输入确认了这条分支和 4 ms 网格。
- **默认配置。** 随附的 JSON 没有 `dynamic` 和 `head_camera.cov_b`。在本次调用的 [SAEP 采样路径](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/mj_code/saep_dr.py#L189-L231)中，它们保持点估计，没有额外后验扰动。这里说的是公开示例，未核到论文五组训练当时的完整配置。
- **外观和任务。** [外观随机化](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/mj_code/appearance_dr.py)单独处理纹理、杂物和灯光。任务初态、抓取对象、接触材料和工作区权重也不能仅靠本体标定决定。
- **γ 的选择。** 作者在特定分布与成功率形状假设下推导下界，选择 γ = 1。[§6](https://arxiv.org/html/2612.12589v2#S6)仍将真机多尺度扫描、动态消融和更紧公差任务列为后续工作。不能把 1 当作所有任务上已验证的最优解。

## 4　真机证据和复现边界

[图 1d](https://arxiv.org/pdf/2612.12589v2#page=1)与[§4.2](https://arxiv.org/html/2612.12589v2#S4.SS2)给出 Piper 抓放每组 100 次的作者结果。五组含义按[采集代码](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/README.md#L30-L49)解释。

| 方案 | 公开配置如何设定 | 真机成功 |
|---|---|---:|
| G1 | 不加标定扰动 | 74/100 |
| G2 | 把读数当独立证据得到的较窄分布 | 73/100 |
| G3 | 手工独立均匀分布，基座与腕安装各轴 ±2°、±5 mm，J2–J5 各 ±1° | 59/100 |
| G4 | 直接保留 16 维协方差，另加校准相机偏差 | 76/100 |
| G5 | 等效投影修正中心与协方差，相机再加投影残差 | **88/100** |

G5 比 G1 高 14 个百分点，比 G4 高 12 个百分点。**G4 本身也有相关性。** 从 G4 到 G5 同时改变中心、协方差和相机残差，这 12 个百分点无法单独归因给某个因素。零样本迁移仍需真机标定数据，原文没有把训练前的真机采集成本变为零。

### 从新机器能否重新生成同样的分布？

公开材料能验证的部分包括[同指令回放](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/piper/verify/README.md#L1-L10)、通用的协方差估计与投影函数、已经算好的分布及其采样和内存写入。[场景构造](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/mj_code/reach_g5/compose_reach.py#L179-L205)读取标定包，把抽样值写入后再建立关节坐标。物理阶段[读取回合记录](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/mj_code/run_r6_mujoco.py#L195-L214)，渲染阶段[复用相机配置](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/mj_code/render_isaac_r6_61.py#L296-L332)。

目前缺三类证据。

1. **原始观测与中间量。** 没有完整真机原始采集、用于工作区计算的全部参考轨迹、原始 49 维协方差及重建本示例 JSON 的完整流程。诊断存档可核验输出，无法从真机角点独立重算 G5 的全部 16 × 16 协方差。Piper 示例脚本用留出姿态，配置记录的是瓶子入筐任务参考轨迹，两者的查询集也不能混用。
2. **版本与中心。** 在配置里，直接用 `psi_hat - psi_s` 与保存的 `mu_psi` 比，左臂有 24 个分量不一致、右臂 22 个，涉及连杆、内参和左臂重力项。若直接用字面差值重算，基座绕 y 的中心修正分别相差约 4.35、7.55 mrad。[发布清单](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/packages/rp121-calib1204/fast/package/release-manifest.json#L367-L376)记录了标定重绑，诊断与[运行时包](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/packages/rp121-calib1204/fast/package/scene/calibration/runtime_model.json)的模型标签也不同。可能存在分量筛选或重新定中心，现有证据不能判定成因或据此认定训练有误。
3. **整条流水线。** 独立的 [c2_dr.py](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/c2_dr.py#L31-L46)读取同目录的 `dr_main5.json`，这份快照没有该文件。此次使用随包配置和实际采集路径的 `CalibDR16`。另在本机 Bash 中复现了[启动脚本](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/dr_collect/run_collect.sh#L162-L176)的变量问题，`GROUPS` 未按预期传出 G5。[入口检查](audit/roboras/entry-results.txt)只测了参数传递，没有执行 GPU 采集。官方说明还需另备 OpenUSD 场景资产。代码采用 [RoboRAS Non-Commercial Research License](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/LICENSE)，本次只发布独立审计脚本与汇总。

日常的[漂移检查](https://github.com/Roboparty/RoboRAS/blob/af4e386d1d536855fa72247562b06811b9031a9d/daily_check/daily_check.py#L4-L31)另有用途。它能帮助判断当前安装是否偏离旧标定，单次快检通过并不保证旧 DR 仍覆盖新工位的动作和硬件。

## 5　查漏后，至少有四种把真机反馈用于仿真的方法

先读 RoboRAS、RF-DROPO 和苹果采摘这三篇。它们分别从标定残差、轨迹观测似然和多次辨识结果得到训练分布。后两篇的结果还说明，训练更快和真机成功率提高是两种不同的收益。

| 工作 | 真实观测如何进入模型 | 新证据与限制 |
|---|---|---|
| [RF-DROPO](https://arxiv.org/html/2612.34831v1#A8.T7) · A | 从相同初态回放动作前缀，按轨迹观测的似然拟合五个独立截断高斯，覆盖软体材料、摩擦与质量 | 五条示范各自辨识并训练一项策略，各测五次。软臂推块 20 mm 容差下 13/25，无 DR 1/25，均匀 DR 0/25。两项策略持续偏离。 |
| [Apple Picking](https://arxiv.org/html/2612.03552v1#S6.SS1.p2.1) · A | 九种仿枝各辨识三次。合并 27 个分布的组内协方差和组间均值差异，在九维 95% 椭球内均匀采样并截断 | PPO 达到模拟验证 90% 的平均训练步数从 1,580 万降到 510 万。22 种磁吸仿枝配置上成功率 71% 对 70%，脱离时间中位数 1.22 对 2.70 秒。未测真实果园。 |
| [Neural Fidelity Calibration](https://arxiv.org/html/2611.28274v1#S5.T2) · B | 从异常轨迹窗口联合推断物理参数、未建模动力学与地形感知残差，再微调策略 | 损坏轮轴的移动机器人在三种野外地形上，直接微调、只校物理、加入残差分别为 26%、52%、70%。室内四种情形各方法都达 100%。 |
| [ASBI](https://arxiv.org/html/2510.15331v1#S6.F16) · B | 让模拟器选择预计更有信息的下一次倾倒实验，回到真机更新八维后验 | 改善珠子和碎石的深度图重叠，未验证用这套后验训练策略的收益。 |
| [RebarSim](https://arxiv.org/html/2609.20477v1#S3.SS3.p5.1) 与 [FrankaTwin](https://github.com/tsrobcvai/frankatwin/blob/acf16009c09c99c9a2bb86050b57eb248982ba9f/docs/sysid.md#L107-L168) · B | 真机辨识提供中心，摩擦、等效惯量与阻抗增益仍用人工 ±20% | 两种训练范围内设计共 137/150 次真机成功。另在相同预算补高频数据后，留出关节 RMSE 降 37.2%，末端 RMSE 却升 9.1%。 |
| [Swim2Real](https://arxiv.org/html/2603.20827v2#S5.T2) · B | VLM 看运动差异提出参数方向，仿真缩步验收，最后输出点估计 | 15 组初值、同为 40 次仿真，较 Vid2Sid 少约 59% 提案，最终误差反而高 7.8 mm。没有据此推导 DR。 |
| [Genie Sim Benchmark](https://arxiv.org/html/2611.15020v1#A2.p2.1) · A | 校验运动响应、物品接触与策略得分，检查物理参数能否跨引擎沿用 | 14 组任务分数误差中 8 组缩小、5 组不变、1 组增大。作者报告 MAE 0.0554 → 0.0443，按表格舍入值复算为 0.0557 → 0.0443。 |
| [X2Real](https://arxiv.org/html/2609.27449v3#S4.SS1.SSS2) · A | 同步指令回放拟合 PD 增益，再对照真实任务 | 同一策略在五项普通操作中的仿真真机成功率相关为 0.96，加入三项精细任务后降至 0.74。这无法说明多个策略的排名是否可信。 |

[同题表格复算](audit/roboras/dr-peer-tables.txt) · [FrankaTwin 留出验证](audit/roboras/frankatwin-check.txt)

## 6　对仿真平台的建议

**首先让一份 DR 分布能被重建、检查和替换。** 每次保存策略和场景时，同时保存本体基线、标定观测版本、采集会话与留出划分、工作区样本和权重、参数顺序、坐标与单位、协方差、采样种子及实际写入值。

| 方向 | 已有能力能复用 | 增量需求 |
|---|---|---|
| Sim Infra | 机器人模型加载、物理步进、控制回放 | 明确哪些参数能调、哪些固定、哪些残差另注入。版本切换后核对基线和中心，读回实际写入值。在未见姿态、速度和增益上比较末端与接触。 |
| SDG | 视觉渲染、并行采集、教师策略与蒸馏 | 每回合抽取一套内部相容的本体参数，和光照、纹理、物体材质分组保存。保留失败样本和采样来源，允许逐项重放。 |
| Evaluation | 固定初态、任务成功率与回归集 | 分开报告留出观测覆盖、同指令轨迹误差、策略真实收益。比较同边际不同相关性，并在另一工位重复，检查分布与工作区的绑定。 |

最有信息量的下一项实验是**只改变相关性**。配对固定相同初态、训练步数、策略、均值、每维标准差和相机额外噪声。对照完整 Σ_eff 与仅保留对角线，再分别去掉中心修正和相机残差。在新姿态和新本体上同时测几何误差、抓取失败与完整任务成功。这个方案是我们的建议，尚未执行。

RDA 可以提出下一批要测的姿态或分布，评测方用留出观测决定是否接纳。RUA 运行中发现的异常也能成为新的校准线索。RoboRAS 本身提供标定与数据生成方法，论文没有演示通用 Agent 自主完成上述开发循环，也未证明跨轮自我改进。

---

**检索与复评。** 截至 2026-12-23 01:00:05（UTC+8）。[19 个查询与参考文献追踪](audit/roboras/dr-peer-scope.tsv)覆盖 [41 个编号](audit/roboras/dr-peer-screen.tsv)，取回 26 份全文。另查[九组 GitHub 和九组 Hugging Face 检索](audit/roboras/ras-project-search.tsv)，其中一组 GitHub 请求返回 403。[项目证据](audit/roboras/ras-project-screen.tsv)保留可核来源和取舍。搜索受索引、返回上限和公开资料范围影响。

本专题新增 9 篇论文和 2 项代码资料。RoboRAS、RF-DROPO、Apple Picking、Genie Sim、X2Real 进入 A，另四篇列 B。复核 [12 篇旧作原文](audit/roboras/prior-evidence.tsv)，评级均保持。Narcissus 保留任务接触校准的证据，Demo2Eval 有独立的仿真时钟对照，CUE 直接测主动选择下一次动作，均未被本批替代。见[当日简报](brief-zh.md)、[变更清单](mapping.tsv)与[复算说明](audit/roboras/README.md)。
